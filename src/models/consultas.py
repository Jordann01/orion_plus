from db_connection import get_connection

class Consultas:
    def __init__(self, id, id_paciente, id_medico, id_receta, fecha, comentarios):
        self.id = id
        self.id_paciente = id_paciente
        self.id_medico = id_medico
        self.id_receta = id_receta
        self.fecha = fecha
        self.comentarios = comentarios

    def guardar(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO CONSULTAS (id, id_paciente, id_medico, id_receta, fecha, comentarios)
            VALUES (:1, :2, :3, :4, :5, :6)
        """, (self.id, self.id_paciente, self.id_medico, self.id_receta, self.fecha, self.comentarios))
        conn.commit()
        cursor.close()
        conn.close()
