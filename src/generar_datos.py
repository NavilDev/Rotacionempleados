import os
import random
import pandas as pd
from faker import Faker
import numpy as np

fake = Faker()

def generar_empleado():
    """
    Genera un empleado ficticio con características realistas
    para rotación laboral.
    """
    edad = random.randint(20, 60)
    salario = round(random.uniform(20000, 120000), 2)
    años_empresa = random.randint(0, 15)
    satisfaccion = round(random.uniform(0, 1), 2)  # 0 = nada satisfecho, 1 = muy satisfecho
    proyectos = random.randint(1, 10)
    sobretiempo = round(random.uniform(0, 30), 1)  # horas extras mensuales
    evaluacion = round(random.uniform(1, 5), 1)    # evaluaciones anuales

    # --- Probabilidad de rotación ponderada ---
    prob = 0
    # Satisfacción baja aumenta riesgo
    prob += (0.5 - satisfaccion) * 0.2
    # Sueldo bajo aumenta riesgo
    prob += (60000 - salario) / 60000 * 0.5  # salarios <60k más riesgo
    # Sobretiempo excesivo
    prob += min(sobretiempo / 9, 1) * 0.6
    # Pocos años en la empresa
    prob += (2 - años_empresa) / 2 * 0.5 if años_empresa < 2 else 0
    # Evaluación baja
    prob += (3 - evaluacion) / 3 * 0.25 if evaluacion < 3 else 0
    # Aleatoriedad para simular imprevisibilidad
    prob += random.uniform(-0.05, 0.05)

    # Limitar entre 0 y 1
    prob = np.clip(prob, 0, 1)

    rotacion = 1 if random.random() < prob else 0

    return {
        "nombre": fake.name(),
        "edad": edad,
        "salario": salario,
        "años_empresa": años_empresa,
        "satisfaccion": satisfaccion,
        "proyectos": proyectos,
        "sobretiempo": sobretiempo,
        "evaluacion": evaluacion,
        "rotacion": rotacion
    }

def generar_dataset(n_empleados=500, ruta_salida=None):
    if ruta_salida is None:
        ruta_salida = os.path.join(os.getcwd(), "data", "empleados.csv")

    os.makedirs(os.path.dirname(ruta_salida), exist_ok=True)
    empleados = [generar_empleado() for _ in range(n_empleados)]
    df = pd.DataFrame(empleados)
    df.to_csv(ruta_salida, index=False, encoding='utf-8')
    print(f"✅ Dataset generado y guardado en: {os.path.abspath(ruta_salida)}")
    return df

if __name__ == "__main__":
    generar_dataset(500)