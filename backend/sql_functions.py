import psycopg2 as pg
import os


CONNECTION_STRING = "postgresql://neondb_owner:npg_dGvK6T9WRtoC@ep-fancy-bonus-aqnivx8l-pooler.c-8.us-east-1.aws.neon.tech/paymentPlatform?sslmode=require&channel_binding=require"

# Conexión db
def connect_db():
    try:
        conn = pg.connect(CONNECTION_STRING)
        print("Conexión exitosa a la base de datos")
        return conn
    except Exception as e:
        print(f"Error conectando a la base de datos: {e}")
        return None


#Corresponsales 

def consultar_puntos(conn):
    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id_corresponsal, nombre, lugar, tope,
                       acumulado_diario, operaciones_diarias, n_fallos, bloqueado_hasta
                FROM Corresponsal
                ORDER BY id_corresponsal""")
            
            rows = cur.fetchall()
            return rows
    except Exception as e:
        print(f"Error al consultar puntos: {e}")
        return []


def consultar_bloqueo(id_corresponsal: int, conn):
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT bloqueado_hasta FROM Corresponsal WHERE id_corresponsal = %s",
                (id_corresponsal,))
            
            row = cur.fetchone()
            return row[0] if row else None
    except Exception as e:
        print(f"Error al consultar bloqueo: {e}")
        return None


def consultar_intentos_fallidos(id_corresponsal: int, conn) -> int:
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT n_fallos FROM Corresponsal WHERE id_corresponsal = %s",
                (id_corresponsal,))
            
            row = cur.fetchone()
            return row[0] if row else 0
    except Exception as e:
        print(f"Error al consultar intentos fallidos: {e}")
        return 0


def consultar_operaciones_diarias(id_corresponsal: int, conn) -> int:
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT operaciones_diarias FROM Corresponsal WHERE id_corresponsal = %s",
                (id_corresponsal,))
            
            row = cur.fetchone()
            return row[0] if row else 0
    except Exception as e:
        print(f"Error al consultar operaciones diarias: {e}")
        return 0


def consultar_acumulado_corresponsal(id_corresponsal: int, conn) -> int:
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT acumulado_diario FROM Corresponsal WHERE id_corresponsal = %s",
                (id_corresponsal,))
            
            row = cur.fetchone()
            return row[0] if row else 0
    except Exception as e:
        print(f"Error al consultar acumulado: {e}")
        return 0


def consultar_tope_corresponsal(id_corresponsal: int, conn) -> int:
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT tope FROM Corresponsal WHERE id_corresponsal = %s",
                (id_corresponsal,))
            
            row = cur.fetchone()
            return row[0] if row else 0
    except Exception as e:
        print(f"Error al consultar tope: {e}")
        return 0
    
def obtener_id_corresponsal(nombre: str, conn) -> int:
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id_corresponsal FROM Corresponsal WHERE LOWER(TRIM(nombre)) = LOWER(TRIM(%s))",
                (nombre,))
            
            row = cur.fetchone()
            return row[0] if row else None
    except Exception as e:
        print(f"Error al obtener id de corresponsal: {e}")
        return None


def bloquear_punto(id_corresponsal: int, bloqueado_hasta, conn) -> bool:
    try:
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE Corresponsal SET bloqueado_hasta = %s WHERE id_corresponsal = %s",
                (bloqueado_hasta, id_corresponsal))
            
        conn.commit()
        return True
    except Exception as e:
        print(f"Error al bloquear punto: {e}")
        conn.rollback()
        return False


def desbloquear_punto(id_corresponsal: int, conn) -> bool:
    try:
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE Corresponsal SET bloqueado_hasta = NULL, n_fallos = 0 WHERE id_corresponsal = %s",
                (id_corresponsal,))
            
        conn.commit()
        return True
    except Exception as e:
        print(f"Error al desbloquear punto: {e}")
        conn.rollback()
        return False


def aumentar_intentos_fallidos(id_corresponsal: int, conn) -> bool:
    try:
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE Corresponsal SET n_fallos = n_fallos + 1 WHERE id_corresponsal = %s",
                (id_corresponsal,))
            
        conn.commit()
        return True
    except Exception as e:
        print(f"Error al aumentar intentos fallidos: {e}")
        conn.rollback()
        return False


def resetear_fallos(id_corresponsal: int, conn) -> bool:
    try:
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE Corresponsal SET n_fallos = 0 WHERE id_corresponsal = %s",
                (id_corresponsal,)
            )
        conn.commit()
        return True
    except Exception as e:
        print(f"Error al resetear fallos: {e}")
        conn.rollback()
        return False


#Clientes

def validar_usuario(nombre: str, apellido: str, email: str, conn):
    try:
        with conn.cursor() as cur:
            cur.execute(
                """SELECT id_cliente FROM Cliente
                   WHERE LOWER(TRIM(nombre)) = LOWER(TRIM(%s))
                     AND LOWER(TRIM(apellido)) = LOWER(TRIM(%s))
                     AND LOWER(TRIM(email)) = LOWER(TRIM(%s))""",
                (nombre, apellido, email)
            )
            row = cur.fetchone()
            return row[0] if row else None
    except Exception as e:
        print(f"Error al validar usuario: {e}")
        return None

# Cuentas 

def validar_cuenta(cliente_id: int, numero_cuenta: str, contraseña: str, conn):
    """Devuelve el id_cuenta si la combinación es válida, None si no."""
    try:
        with conn.cursor() as cur:
            cur.execute(
                """SELECT id_cuenta FROM Cuenta
                   WHERE cliente_id = %s
                     AND LOWER(TRIM(numero_cuenta)) = LOWER(TRIM(%s))
                     AND contraseña = %s""",
                (cliente_id, numero_cuenta, contraseña)
            )
            row = cur.fetchone()
            return row[0] if row else None
    except Exception as e:
        print(f"Error al validar cuenta: {e}")
        return None


def consultar_saldo(id_cuenta: int, conn) -> int:
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT saldo FROM Cuenta WHERE id_cuenta = %s", (id_cuenta,))
            row = cur.fetchone()
            return row[0] if row else 0
    except Exception as e:
        print(f"Error al consultar saldo: {e}")
        return 0


# Retiros

def ejecutar_retiro(
    id_corresponsal: int,
    id_cuenta: int,
    id_cliente: int,
    monto: int,
    canal_atencion: str,
    conn ) -> bool:
    
    try:
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE Cuenta SET saldo = saldo - %s WHERE id_cuenta = %s AND saldo >= %s",
                (monto, id_cuenta, monto))
            if cur.rowcount == 0:
                raise ValueError("Saldo insuficiente al momento de ejecutar el retiro")

            cur.execute(
                """UPDATE Corresponsal
                   SET acumulado_diario = acumulado_diario + %s,
                       operaciones_diarias = operaciones_diarias + 1,
                       n_fallos = 0
                   WHERE id_corresponsal = %s""",
                (monto, id_corresponsal))

            cur.execute(
                """INSERT INTO Retiro (monto, fecha, cuenta_id, cliente_id, corresponsal_id, canal_atencion)
                   VALUES (%s, NOW(), %s, %s, %s, %s)""",
                (monto, id_cuenta, id_cliente, id_corresponsal, canal_atencion))

        conn.commit()
        return True
    
    except Exception as e:
        print(f"Error al ejecutar retiro: {e}")
        conn.rollback()
        return False


