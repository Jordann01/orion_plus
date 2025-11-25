from models.usuarios import Usuario
from db_connection import get_connection

# Registrar un usuario (ejemplo fijo)
usuario = Usuario(
    id=1,
    nombre_usuario="jordan01",
    clave="1234",
    nombre="Jordan",
    apellido="Ase",
    fecha_nacimiento="01/01/2000",
    telefono="123456789",
    email="jordan@example.com",
    tipo="ADMIN"
)

usuario.guardar()
print("Usuario guardado correctamente.")

# Mostrar usuarios guardados
conn = get_connection()
cursor = conn.cursor()
cursor.execute("SELECT id, nombre_usuario, tipo FROM USUARIO")

print("\nUsuarios en la base de datos:")
for fila in cursor:
    print(fila)

cursor.close()
conn.close()
