"""
db_init.py
----------
Crea la base de datos SQLite en data/employees.db y la rellena a partir
de data/empleados.csv (si existe) o genera datos de ejemplo.

Ejecutar:
    python3 src/db_init.py
"""

import os
import csv
import sqlite3
from faker import Faker
import random

DB_PATH = os.path.join(os.getcwd(), "data", "employees.db")
CSV_PATH = os.path.join(os.getcwd(), "data", "empleados.csv")

fake = Faker()

def create_table(conn):
    conn.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT,
        edad INTEGER,
        salario REAL,
        años_empresa INTEGER,
        satisfaccion REAL,
        proyectos INTEGER,
        sobretiempo REAL,
        evaluacion REAL,
        rotacion INTEGER
    )
    """)
    conn.commit()

def seed_from_csv(conn, csv_path):
    with open(csv_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = []
        for r in reader:
            rows.append((
                r.get("nombre"),
                int(float(r.get("edad", 0))),
                float(r.get("salario", 0)),
                int(float(r.get("años_empresa", 0))),
                float(r.get("satisfaccion", 0)),
                int(float(r.get("proyectos", 0))),
                float(r.get("sobretiempo", 0)),
                float(r.get("evaluacion", 0)),
                int(float(r.get("rotacion", 0)))
            ))
    conn.executemany("""
        INSERT INTO employees (
            nombre, edad, salario, años_empresa, satisfaccion, proyectos, sobretiempo, evaluacion, rotacion
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, rows)
    conn.commit()

def seed_random(conn, n=200):
    rows = []
    for _ in range(n):
        edad = random.randint(20, 60)
        salario = round(random.uniform(20000, 120000), 2)
        años_empresa = random.randint(0, 15)
        satisfaccion = round(random.uniform(0, 1), 2)
        proyectos = random.randint(1, 10)
        sobretiempo = round(random.uniform(0, 20), 1)
        evaluacion = round(random.uniform(1, 5), 1)
        rotacion = 1 if (satisfaccion < 0.4 or (años_empresa < 2 and random.random() > 0.5)) else 0
        rows.append((
            fake.name(), edad, salario, años_empresa, satisfaccion,
            proyectos, sobretiempo, evaluacion, rotacion
        ))
    conn.executemany("""
        INSERT INTO employees (
            nombre, edad, salario, años_empresa, satisfaccion, proyectos, sobretiempo, evaluacion, rotacion
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, rows)
    conn.commit()

def main():
    os.makedirs("data", exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    create_table(conn)

    # Si existe CSV, usarlo; si no, generar datos
    if os.path.exists(CSV_PATH):
        print("Poblando base de datos desde CSV:", CSV_PATH)
        seed_from_csv(conn, CSV_PATH)
    else:
        print("CSV no encontrado. Generando datos aleatorios en la DB.")
        seed_random(conn, n=500)

    print("✅ Base de datos creada/actualizada:", DB_PATH)
    conn.close()

if __name__ == "__main__":
    main()