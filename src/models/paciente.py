from db_connection import get_connection

class Paciente:
    def __init__(self, id, comuna, fecha_primera_visita):
        self.id = id
        self.comuna = comuna
        self.fecha_primera_visita = fecha_primera_visita

    def guardar(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO PACIENTE (id, comuna, fecha_primera_visita)
            VALUES (:1, :2, :3)
        """, (
            self.id, self.comuna, self.fecha_primera_visita
        ))

        conn.commit()
        cursor.close()
        conn.close()
