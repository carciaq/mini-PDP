"""
Reglas de negocio:
1. Límite diario por corresponsal: acumulado + monto <= tope
2. Monto permitido por transacción: entre 10.000 y 1.000.000 
3. Horario de operación: 7:00 AM - 7:00 PM
4. Bloqueo temporal 10 min si hay 3 fallos consecutivos
5. Cierre automático después de 100 operaciones diarias
"""
from datetime import datetime, time, timedelta, timezone

# Constantes
MIN_RETIRO = 10000
MAX_RETIRO = 1000000
MAX_OPERACIONES = 100
MAX_INTENTOS_FALLIDOS = 3
MINUTOS_BLOQUEO = 10
ZONA_HORARIA = timezone(timedelta(hours=-5)) 


# Reglas de negocio

def validar_rango(monto: int) -> bool:
    return MIN_RETIRO <= monto <= MAX_RETIRO


def validar_horario() -> bool:
    now = datetime.now(ZONA_HORARIA)
    return time(7, 0) <= now.time() < time(19, 0)

def validar_cupo_corresponsal(monto: int, tope: int, acumulado: int) -> bool:
    return (acumulado + monto) <= tope

def validar_intentos_fallidos(n_fallos: int) -> bool:
    return n_fallos < MAX_INTENTOS_FALLIDOS

def validar_bloqueo_activo(bloqueado_hasta) -> bool:
    if bloqueado_hasta is None:
        return False
    now = datetime.now(ZONA_HORARIA)
    if bloqueado_hasta.tzinfo is None:
        bloqueado_hasta = bloqueado_hasta.replace(tzinfo=ZONA_HORARIA)
    return now < bloqueado_hasta

def validar_operaciones_diarias(operaciones: int) -> bool:
    return operaciones < MAX_OPERACIONES

#Tiempos de bloqueo 

def tiempo_bloqueo_temporal() -> datetime:
    return datetime.now(ZONA_HORARIA) + timedelta(minutes=MINUTOS_BLOQUEO)

def tiempo_bloqueo_diario() -> datetime:
    ahora   = datetime.now(ZONA_HORARIA)
    manana  = ahora.date() + timedelta(days=1)
    return datetime.combine(manana, time(7, 0), tzinfo=ZONA_HORARIA)
