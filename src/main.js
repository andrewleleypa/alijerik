import { alternarEntrada } from "./entrada.js";

alternarEntrada();

const inicio = document.getElementById("hero");
const canvas = document.getElementById("hero-canvas");

const conexion = navigator.connection?.effectiveType ?? "";
const sinMovimiento = matchMedia("(prefers-reduced-motion: reduce)").matches;

function particulas() {
  if (matchMedia("(max-width: 820px)").matches) return 7000;
  return (navigator.deviceMemory ?? 4) <= 4 ? 12000 : 18000;
}

// Dónde queda el centro del agujero lo decide el CSS, que también coloca ahí la marca.
function centro() {
  const estilo = getComputedStyle(inicio);
  return {
    x: parseFloat(estilo.getPropertyValue("--x")),
    y: parseFloat(estilo.getPropertyValue("--y")),
  };
}

async function encenderCielo() {
  try {
    const { Hero } = await import("./hero/Hero.js");
    const cielo = new Hero(canvas, { particleCount: particulas(), centro, quieto: sinMovimiento });
    if (sinMovimiento) return;
    addEventListener("scroll", () => cielo.setBurst(scrollY / inicio.offsetHeight), { passive: true });
    new IntersectionObserver(([e]) => (e.isIntersecting ? cielo.seguir() : cielo.pausar())).observe(inicio);
  } catch (error) {
    console.error("[alijerik] sin WebGL", error);
    inicio.classList.add("inicio--quieto");
  }
}

if (conexion.includes("2g")) inicio.classList.add("inicio--quieto");
else encenderCielo();
