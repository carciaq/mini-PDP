"""
API REST - Corresponsal Bancario: Registro de Retiros
Stack: FastAPI + PostgreSQL (psycopg2)
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import sql_functions
import services

app = FastAPI(title="Corresponsal Bancario API")

origins = ["http://localhost:5173"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Conexión db
database = sql_functions.connect_db()

# Modelo
class RetiroRequest(BaseModel):
    corresponsal: str 
    nombre: str 
    apellido: str 
    email: str 
    numero_cuenta: str 
    contraseña: str 
    monto: int 
    canal_atencion: str 

#Endpoint
@app.post("/retiros")
def realizar_retiro(req: RetiroRequest):
    
    print(f"Solicitud de retiro: {req.dict()}")

    # Verificar bloqueo del corresponsal 
    corresponsal_id = sql_functions.obtener_id_corresponsal(req.corresponsal, database)
    bloqueado_hasta = sql_functions.consultar_bloqueo(corresponsal_id, database)
    if services.validar_bloqueo_activo(bloqueado_hasta):
        raise HTTPException(
            status_code=403,
            detail=f"Corresponsal bloqueado temporalmente hasta {bloqueado_hasta}"
        )
    # Si el bloqueo expiró, desbloquear el punto
    if bloqueado_hasta is not None:
        sql_functions.desbloquear_punto(corresponsal_id, database)

    # Verificar intentos fallidos
    n_fallos = sql_functions.consultar_intentos_fallidos(corresponsal_id, database)
    if not services.validar_intentos_fallidos(n_fallos):
        sql_functions.bloquear_punto(
            corresponsal_id, services.tiempo_bloqueo_temporal(), database
        )
        raise HTTPException(
            status_code=403,
            detail=f"Corresponsal bloqueado por {services.MINUTOS_BLOQUEO} min tras {services.MAX_INTENTOS_FALLIDOS} fallos consecutivos"
        )

    # Validar horario de operación
    if not services.validar_horario():
        raise HTTPException(
            status_code=403,
            detail="Fuera del horario de operación (7:00 AM – 7:00 PM)"
        )

    # Validar rango del monto
    if not services.validar_rango(req.monto):
        sql_functions.aumentar_intentos_fallidos(corresponsal_id, database)
        raise HTTPException(
            status_code=400,
            detail=f"El monto debe estar entre ${services.MIN_RETIRO:,} y ${services.MAX_RETIRO:,} COP"
        )

    # Validar datos del usuario
    cliente_id = sql_functions.validar_usuario(req.nombre, req.apellido, req.email, database)
    if not cliente_id:
        sql_functions.aumentar_intentos_fallidos(corresponsal_id, database)
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    # Validar cuenta
    cuenta_id = sql_functions.validar_cuenta(
        cliente_id, req.numero_cuenta, req.contraseña, database
    )
    if not cuenta_id:
        sql_functions.aumentar_intentos_fallidos(corresponsal_id, database)
        raise HTTPException(status_code=404, detail="Cuenta no encontrada o credenciales incorrectas")

    # Validar saldo suficiente
    saldo = sql_functions.consultar_saldo(cuenta_id, database)
    if saldo < req.monto:
        sql_functions.aumentar_intentos_fallidos(corresponsal_id, database)
        raise HTTPException(
            status_code=400,
            detail=f"Saldo insuficiente. Saldo disponible: ${saldo:,} COP"
        )

    # Validar cupo del corresponsal
    acumulado = sql_functions.consultar_acumulado_corresponsal(corresponsal_id, database)
    tope = sql_functions.consultar_tope_corresponsal(corresponsal_id, database)
    print(f"tope: {tope}, acumulado: {acumulado}, monto: {req.monto}")
    if not services.validar_cupo_corresponsal(req.monto, tope, acumulado):
        raise HTTPException(
            status_code=400,
            detail=f"El retiro excede el tope diario del corresponsal (disponible: ${tope - acumulado:,} COP)"
        )

    # Validar operaciones diarias
    operaciones = sql_functions.consultar_operaciones_diarias(corresponsal_id, database)
    if not services.validar_operaciones_diarias(operaciones):
        sql_functions.bloquear_punto(
            corresponsal_id, services.tiempo_bloqueo_diario(), database
        )
        raise HTTPException(
            status_code=403,
            detail="Jornada cerrada: el corresponsal alcanzó el límite de 100 operaciones diarias"
        )

    # Ejecutar el retiro
    exito = sql_functions.ejecutar_retiro(
        id_corresponsal=corresponsal_id,
        id_cuenta=cuenta_id,
        id_cliente=cliente_id,
        monto=req.monto,
        canal_atencion=req.canal_atencion,
        conn=database
    )

    if not exito:
        raise HTTPException(status_code=500, detail="Error interno al procesar el retiro")

    return {
        "success": True,
        "message": "Retiro realizado con éxito",
        "monto": req.monto,
        "saldo_restante": saldo - req.monto
    }

