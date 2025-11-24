from db_connection import get_connection
from auth import hash_password

class Usuario:
    def __init__(self, id, nombre_usuario, clave, nombre, apellido, fecha_nacimiento, telefono, email, tipo):
        self.id = id
        self.nombre_usuario = nombre_usuario
        self.clave = hash_password(clave)
        self.nombre = nombre
        self.apellido = apellido
        self.fecha_nacimiento = fecha_nacimiento
        self.telefono = telefono
        self.email = email
        self.tipo = tipo

    def guardar(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO USUARIO (id, nombre_usuario, clave, nombre, apellido, fecha_nacimiento, telefono, email, tipo)
            VALUES (:1, :2, :3, :4, :5, :6, :7, :8, :9)
        """, (self.id, self.nombre_usuario, self.clave, self.nombre, self.apellido,
              self.fecha_nacimiento, self.telefono, self.email, self.tipo))
        conn.commit()
        cursor.close()
        conn.close()
