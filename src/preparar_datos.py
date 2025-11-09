import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

def preparar_datos(ruta_csv="data/empleados.csv"):
    """
    Carga el dataset, separa features de target, escalado de variables
    y división en train/test.
    """
    df = pd.read_csv(ruta_csv)
    print(f"✅ Dataset cargado: {df.shape[0]} registros, {df.shape[1]} columnas")

    # Variables numéricas a escalar
    features = ["edad", "salario", "años_empresa", "satisfaccion",
                "proyectos", "sobretiempo", "evaluacion"]
    X = df[features]
    y = df["rotacion"]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.2, random_state=42
    )

    print(f"✅ Datos divididos: {X_train.shape[0]} entrenamiento, {X_test.shape[0]} test")
    return X_train, X_test, y_train, y_test, scaler