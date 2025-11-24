from db_connection import get_connection

conn = get_connection()
if conn:
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM USUARIO")
    resultados = cursor.fetchall()
    print(resultados)
    cursor.close()
    conn.close()
