"""
predecir_rotacion.py
--------------------
Predicción de probabilidad de rotación de un empleado usando el modelo de ML.
"""

# dentro de predecir_rotacion.py (al inicio)
import os
import joblib
import pandas as pd

MODELS_DIR = os.path.join(os.getcwd(), "models")
model_path = os.path.join(MODELS_DIR, "modelo_rotacion.pkl")
scaler_path = os.path.join(MODELS_DIR, "scaler_rotacion.pkl")

if not os.path.exists(model_path) or not os.path.exists(scaler_path):
    raise FileNotFoundError("Modelo o scaler no encontrados en models/. Entrena el modelo primero.")

model = joblib.load(model_path)
scaler = joblib.load(scaler_path)

# === 1️⃣ Cargar modelo y scaler ===
MODELS_DIR = os.path.join(os.getcwd(), "models")
modelo_path = os.path.join(MODELS_DIR, "modelo_rotacion.pkl")
scaler_path = os.path.join(MODELS_DIR, "scaler_rotacion.pkl")

model = joblib.load(modelo_path)
scaler = joblib.load(scaler_path)

# Lista de features en el orden esperado
FEATURES = ["edad", "salario", "años_empresa", "satisfaccion",
            "proyectos", "sobretiempo", "evaluacion"]

def predecir_rotacion(nuevo_empleado: dict) -> dict:
    """
    Recibe un diccionario con los datos de un empleado y devuelve
    la probabilidad de rotación y su clasificación.
    """
    # Convertir a DataFrame
    df = pd.DataFrame([nuevo_empleado])
    
    # Asegurarnos de que tenga todas las columnas
    df = df[FEATURES]
    
    # Escalar
    df_scaled = scaler.transform(df)
    
    # Predecir probabilidad
    prob = model.predict_proba(df_scaled)[0][1]  # Probabilidad de rotación (1)
    
    # Clasificación simple
    if prob >= 0.7:
        rotacion = "ALTO"
    elif prob >= 0.4:
        rotacion = "MEDIO"
    else:
        rotacion = "BAJO"
    
    return {"probabilidad": float(prob), "rotacion": rotacion}

# === Test rápido ===
if __name__ == "__main__":
    empleado_demo = {
        "edad": 28,
        "salario": 20000,
        "años_empresa": 1,
        "satisfaccion": 3.3,
        "proyectos": 7,
        "sobretiempo": 0,
        "evaluacion": 4.5
    }
    resultado = predecir_rotacion(empleado_demo)
    print("Predicción del empleado demo:")
    print(resultado)