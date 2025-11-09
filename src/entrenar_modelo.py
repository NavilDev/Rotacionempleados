from sklearn.ensemble import RandomForestClassifier
from preparar_datos import preparar_datos
import joblib
import os

# === 1️⃣ Preparar datos ===
X_train, X_test, y_train, y_test, scaler = preparar_datos()

# === 2️⃣ Definir y entrenar modelo ===
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# === 3️⃣ Evaluar modelo ===
accuracy = model.score(X_test, y_test)
print(f"\n✅ Precisión en test: {accuracy:.4f}")

# === 4️⃣ Guardar modelo y scaler ===
os.makedirs("models", exist_ok=True)
joblib.dump(model, "models/modelo_rotacion.pkl")
joblib.dump(scaler, "models/scaler_rotacion.pkl")
print("✅ Modelo y scaler guardados en 'models/'")