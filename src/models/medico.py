from db_connection import get_connection

class Medico:
    def __init__(self, id, especialidad, horario_atencion, fecha_ingreso):
        self.id = id
        self.especialidad = especialidad
        self.horario_atencion = horario_atencion
        self.fecha_ingreso = fecha_ingreso

    def guardar(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO MEDICO (id, especialidad, horario_atencion, fecha_ingreso)
            VALUES (:1, :2, :3, :4)
        """, (
            self.id, self.especialidad, self.horario_atencion, self.fecha_ingreso
        ))

        conn.commit()
        cursor.close()
        conn.close()
