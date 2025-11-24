from db_connection import get_connection

class Agenda:
    def __init__(self, id, id_paciente, id_medico, fecha_consulta, estado):
        self.id = id
        self.id_paciente = id_paciente
        self.id_medico = id_medico
        self.fecha_consulta = fecha_consulta
        self.estado = estado

    def guardar(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO AGENDA (id, id_paciente, id_medico, fecha_consulta, estado)
            VALUES (:1, :2, :3, :4, :5)
        """, (self.id, self.id_paciente, self.id_medico, self.fecha_consulta, self.estado))
        conn.commit()
        cursor.close()
        conn.close()
