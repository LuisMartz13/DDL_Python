import psycopg2

# Conexión a la base de datos
conn = psycopg2.connect(
    host="localhost",
    port="5432",
    database="postgres",   # base por defecto
    user="postgres",
    password="luisma123"        # misma que pusimos en Docker
)

cursor = conn.cursor()

# -----------------------------
# CREAR TABLAS
# -----------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS empleados (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL
);
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS departamentos (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL
);
""")

# -----------------------------
# DDL OPERACIONES
# -----------------------------

# 1. Agregar columnas nuevas
cursor.execute("ALTER TABLE empleados ADD COLUMN IF NOT EXISTS edad INT;")
cursor.execute("ALTER TABLE departamentos ADD COLUMN IF NOT EXISTS ubicacion VARCHAR(100);")

# 2. Renombrar columnas
cursor.execute("ALTER TABLE empleados RENAME COLUMN edad TO anios;")

# 3. Eliminar columnas
cursor.execute("ALTER TABLE departamentos DROP COLUMN IF EXISTS ubicacion;")

# 4. Agregar un CHECK
cursor.execute("ALTER TABLE empleados ADD CONSTRAINT chk_edad CHECK (anios >= 18);")

# 5. Eliminar una tabla
cursor.execute("DROP TABLE IF EXISTS departamentos;")

# Confirmar cambios
conn.commit()

print("Operaciones DDL realizadas correctamente.")

# Cerrar conexión
cursor.close()
conn.close()
