from db_connection import get_connection

class Recetas:
    def __init__(self, id, id_paciente, id_medico, descripcion):
        self.id = id
        self.id_paciente = id_paciente
        self.id_medico = id_medico
        self.descripcion = descripcion

    def guardar(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO RECETAS (id, id_paciente, id_medico, descripcion)
            VALUES (:1, :2, :3, :4)
        """, (self.id, self.id_paciente, self.id_medico, self.descripcion))
        conn.commit()
        cursor.close()
        conn.close()

