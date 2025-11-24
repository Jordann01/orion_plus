from db_connection import get_connection

class Insumos:
    def __init__(self, id, nombre, tipo, stock):
        self.id = id
        self.nombre = nombre
        self.tipo = tipo
        self.stock = stock

    def guardar(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO INSUMOS (id, nombre, tipo, stock)
            VALUES (:1, :2, :3, :4)
        """, (self.id, self.nombre, self.tipo, self.stock))
        conn.commit()
        cursor.close()
        conn.close()

