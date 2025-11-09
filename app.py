"""
app.py
------
Flask app que lista empleados y permite predicción usando modelo guardado.
"""

import os
import sqlite3
from flask import Flask, request, jsonify, render_template, g
from src.predecir_rotacion import predecir_rotacion  # usa joblib model/scaler

app = Flask(__name__, template_folder="templates", static_folder="static")

DB_PATH = os.path.join(os.getcwd(), "data", "employees.db")

# ---------- Helpers para DB ----------
def get_db():
    db = getattr(g, "_database", None)
    if db is None:
        db = g._database = sqlite3.connect(DB_PATH)
        db.row_factory = sqlite3.Row
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, "_database", None)
    if db is not None:
        db.close()

# ---------- Endpoints ----------
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/employees", methods=["GET"])
def list_employees():
    """
    Devuelve lista simple de empleados para poblar select en frontend.
    Limita a los primeros N para no sobrecargar.
    """
    limit = int(request.args.get("limit", 200))
    db = get_db()
    cur = db.execute("SELECT id, nombre, edad, salario FROM employees LIMIT ?", (limit,))
    rows = [dict(r) for r in cur.fetchall()]
    return jsonify({"employees": rows})

@app.route("/predict", methods=["POST"])
def predict():
    """
    Recibe JSON:
      - { "id": 123 }    -> toma datos desde DB para el id dado
      - o { "edad":.., "salario":.., ... } -> usa datos enviados
    Devuelve JSON con probabilidad y categoría.
    """
    data = request.get_json(force=True)

    # Si mandan id, traer de la BD
    if isinstance(data, dict) and "id" in data:
        emp_id = int(data["id"])
        db = get_db()
        cur = db.execute("SELECT * FROM employees WHERE id = ?", (emp_id,))
        row = cur.fetchone()
        if not row:
            return jsonify({"error": "Empleado no encontrado"}), 404

        # Mapear fila a diccionario con las claves que espera predecir
        nuevo_empleado = {
            "edad": row["edad"],
            "salario": row["salario"],
            "años_empresa": row["años_empresa"],
            "satisfaccion": row["satisfaccion"],
            "proyectos": row["proyectos"],
            "sobretiempo": row["sobretiempo"],
            "evaluacion": row["evaluacion"]
        }
    else:
        # Se envió un diccionario con los campos del empleado
        # Validar y convertir tipos mínimos
        try:
            nuevo_empleado = {
                "edad": int(data["edad"]),
                "salario": float(data["salario"]),
                "años_empresa": int(data["años_empresa"]) if "años_empresa" in data else int(data.get("años_empresa", 0)),
                "satisfaccion": float(data["satisfaccion"]),
                "proyectos": int(data["proyectos"]),
                "sobretiempo": float(data["sobretiempo"]),
                "evaluacion": float(data["evaluacion"])
            }
        except Exception as e:
            return jsonify({"error": f"Faltan campos o tipo incorrecto: {e}"}), 400

    # Llamar a la función que predice
    try:
        resultado = predecir_rotacion(nuevo_empleado)
        return jsonify(resultado)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    # Crear DB si no existe (opcional)
    if not os.path.exists(DB_PATH):
        print("DB no encontrada — genera la DB ejecutando src/db_init.py")
    app.run(debug=True, port=5000)