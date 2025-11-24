from models.usuario import Usuario
from db_connection import get_connection

class Paciente(Usuario):
    def __init__(self, id, nombre_usuario, clave, nombre, apellido, fecha_nacimiento, telefono, email, tipo, comuna, fecha_primera_visita):
        super().__init__(id, nombre_usuario, clave, nombre, apellido, fecha_nacimiento, telefono, email, tipo)
        self.comuna = comuna
        self.fecha_primera_visita = fecha_primera_visita

    def guardar(self):
        super().guardar()
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO PACIENTE (id, comuna, fecha_primera_visita)
            VALUES (:1, :2, :3)
        """, (self.id, self.comuna, self.fecha_primera_visita))
        conn.commit()
        cursor.close()
        conn.close()
