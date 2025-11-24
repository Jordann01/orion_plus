from models.paciente import Paciente
from models.medico import Medico
from models.insumos import Insumos
from models.recetas import Recetas
from models.consultas import Consultas
from models.agenda import Agenda

def main():
    print("Sistema Médico – Orion Plus")

    p = Paciente(
        1, "user1", "1234", "Juan", "Perez", "1999-01-01",
        "12345678", "juan@mail.com", "paciente", "Santiago", "2024-01-01"
    )
    p.guardar()

    m = Medico(
        2, "doc1", "abcd", "Ana", "Lopez", "1980-05-05",
        "987654321", "ana@mail.com", "medico", "Cardiología", "8-16", "2020-01-01"
    )
    m.guardar()

    print("Datos guardados correctamente")

if __name__ == "__main__":
    main()
