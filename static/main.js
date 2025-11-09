document.addEventListener("DOMContentLoaded", async () => {
  // Cargar empleados de la BD
  const select = document.getElementById("empleadoSelect");
  const res = await fetch("/employees");
  const data = await res.json();

  data.employees.forEach(emp => {
    const opt = document.createElement("option");
    opt.value = emp.id;
    opt.textContent = `${emp.nombre} — ${emp.edad} años — €${emp.salario}`;
    select.appendChild(opt);
  });
});

// --- Predicción desde BD ---
document.getElementById("btnPredecirDB").addEventListener("click", async () => {
  const id = document.getElementById("empleadoSelect").value;
  if (!id) return alert("Selecciona un empleado primero.");

  mostrarCargando();

  const res = await fetch("/predict", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ id })
  });
  const data = await res.json();

  mostrarResultado(data);
});

// --- Predicción manual ---
document.getElementById("formEmpleado").addEventListener("submit", async e => {
  e.preventDefault();

  mostrarCargando();

  const empleado = {
    edad: parseInt(document.getElementById("edad").value),
    salario: parseFloat(document.getElementById("salario").value),
    años_empresa: parseInt(document.getElementById("años_empresa").value),
    satisfaccion: parseFloat(document.getElementById("satisfaccion").value),
    proyectos: parseInt(document.getElementById("proyectos").value),
    sobretiempo: parseFloat(document.getElementById("sobretiempo").value),
    evaluacion: parseFloat(document.getElementById("evaluacion").value)
  };

  const res = await fetch("/predict", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(empleado)
  });

  const data = await res.json();
  mostrarResultado(data);
});

// --- Mostrar carga ---
function mostrarCargando() {
  document.getElementById("formEmpleado").classList.add("oculto");
  document.getElementById("selectorEmpleado").classList.add("oculto");
  document.getElementById("resultado").classList.add("oculto");
  document.getElementById("loading").classList.remove("oculto");
}

// Variable global para el gráfico
window.rotChart = null;

// --- Mostrar resultado ---
function mostrarResultado(data) {
  document.getElementById("loading").classList.add("oculto");
  document.getElementById("resultado").classList.remove("oculto");

  const texto = document.getElementById("textoResultado");
  texto.innerText = `Probabilidad de rotación: ${(data.probabilidad * 100).toFixed(1)}% — ${data.rotacion}`;

  const color = data.rotacion === "ALTO" ? "#e74c3c" :
                data.rotacion === "MEDIO" ? "#f1c40f" : "#2ecc71";

  const porcentaje = data.probabilidad * 100;
  const restante = 100 - porcentaje;

  const ctx = document.getElementById("graficoRotacion").getContext("2d");

  // Si ya existe gráfico, actualizarlo
  if (window.rotChart) {
      window.rotChart.data.datasets[0].data = [porcentaje, restante];
      window.rotChart.data.datasets[0].backgroundColor = [color, "#ddd"];
      window.rotChart.update();
  } else {
      // Crear gráfico por primera vez
      window.rotChart = new Chart(ctx, {
        type: "doughnut",
        data: {
          labels: ["Rotación", "Permanencia"],
          datasets: [{
            data: [porcentaje, restante],
            backgroundColor: [color, "#ddd"],
          }]
        },
        options: {
          cutout: "70%",
          plugins: { legend: { display: true, position: "bottom" } }
        }
      });
  }
}

// --- Volver ---
document.getElementById("volverBtn").addEventListener("click", () => {
  document.getElementById("resultado").classList.add("oculto");
  document.getElementById("formEmpleado").classList.remove("oculto");
  document.getElementById("selectorEmpleado").classList.remove("oculto");
});