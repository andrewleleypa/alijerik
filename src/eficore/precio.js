const BASE = 39;
const CAMPANAS = 56;
const INCLUIDOS = 5;
const POR_PERSONA = 10;
const MAXIMO = 60;

// Cada cinco personas más cuestan lo mismo que el plan; sueltas, nunca más que ese paquete.
function mensualidad(personas, conCampanas) {
  const extra = Math.max(0, personas - INCLUIDOS);
  const paquetes = Math.floor(extra / INCLUIDOS) * BASE;
  const sueltas = Math.min((extra % INCLUIDOS) * POR_PERSONA, BASE);
  return BASE + paquetes + sueltas + (conCampanas ? CAMPANAS : 0);
}

export function encenderPrecio(plan) {
  const equipo = plan.querySelector(".equipo");
  const cuenta = equipo.querySelector("output");
  const campanas = equipo.querySelector("[data-campanas]");
  const [menos, mas] = equipo.querySelectorAll("[data-paso]");
  let personas = INCLUIDOS;

  function pintar() {
    cuenta.value = personas;
    menos.disabled = personas === 1;
    mas.disabled = personas === MAXIMO;
    plan.querySelector("[data-total]").textContent = `$${mensualidad(personas, campanas.checked)}`;
    const quienes = personas <= INCLUIDOS ? "incluye 5 usuarios" : `${personas} usuarios`;
    plan.querySelector("[data-incluye]").textContent = campanas.checked ? `${quienes}, con campañas` : quienes;
  }

  equipo.addEventListener("click", (e) => {
    const boton = e.target.closest("[data-paso]");
    if (!boton) return;
    personas += Number(boton.dataset.paso);
    pintar();
  });
  campanas.addEventListener("change", pintar);
  equipo.hidden = false;
  pintar();
}
