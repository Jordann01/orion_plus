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
        print("Error en conexión:", e)
        return None
