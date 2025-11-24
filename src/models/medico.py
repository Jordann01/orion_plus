from models.usuario import Usuario
from db_connection import get_connection

class Medico(Usuario):
    def __init__(self, id, nombre_usuario, clave, nombre, apellido, fecha_nacimiento, telefono, email, tipo, especialidad, horario_atencion, fecha_ingreso):
        super().__init__(id, nombre_usuario, clave, nombre, apellido, fecha_nacimiento, telefono, email, tipo)
        self.especialidad = especialidad
        self.horario_atencion = horario_atencion
        self.fecha_ingreso = fecha_ingreso

    def guardar(self):
        super().guardar()
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO MEDICO (id, especialidad, horario_atencion, fecha_ingreso)
            VALUES (:1, :2, :3, :4)
        """, (self.id, self.especialidad, self.horario_atencion, self.fecha_ingreso))
        conn.commit()
        cursor.close()
        conn.close()
