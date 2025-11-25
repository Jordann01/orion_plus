import oracledb

def get_connection():
    try:
        conn = oracledb.connect(
            user="ORION_PLUS",
            password="orionDB",
            dsn="localhost/XE"
        )
        print("Conexión exitosa a Oracle XE")
        return conn
    except Exception as e:
        print("Error de conexión:", e)
        return None
