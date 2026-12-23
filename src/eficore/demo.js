// La demostración vive entera en el HTML; aquí solo cambia quién atiende y qué se ve.
const MIA = "mia";

export function encenderDemo(demo) {
  const filas = [...demo.querySelectorAll(".fila")];
  const filtro = demo.querySelector(".demo__lista .pestanas");
  const vacia = demo.querySelector(".demo__vacia");
  const tomar = demo.querySelector(".demo__tomar");
  const redactar = demo.querySelector(".redactar");
  const texto = redactar.elements.texto;
  let fila = filas[0];

  const hiloDe = (f) => demo.querySelector(`#hilo-${f.dataset.hilo}`);
  const nombre = (f) => f.querySelector(".fila__nombre").textContent;

  function filtrar() {
    const ver = filtro.querySelector(":checked").value;
    const entra = (f, cual) => cual === "todas" || f.dataset.de === cual;
    for (const f of filas) f.parentElement.hidden = !entra(f, ver);
    for (const c of filtro.querySelectorAll("[data-cuenta]"))
      c.textContent = filas.filter((f) => entra(f, c.dataset.cuenta)).length;
    vacia.hidden = filas.some((f) => !f.parentElement.hidden);
  }

  function pintarPie() {
    const esMia = fila.dataset.de === MIA;
    tomar.hidden = esMia;
    redactar.hidden = !esMia;
  }

  function abrir(nueva) {
    hiloDe(fila).hidden = true;
    fila.removeAttribute("aria-current");
    fila = nueva;
    fila.setAttribute("aria-current", "true");
    const hilo = hiloDe(fila);
    hilo.hidden = false;
    hilo.classList.add("entra");
    demo.dataset.abierta = "";
    pintarPie();
    const mensajes = hilo.querySelector(".hilo__mensajes");
    mensajes.scrollTop = mensajes.scrollHeight;
  }

  function agregar(contenido, tipo) {
    const li = document.createElement("li");
    li.className = `burbuja burbuja--nueva burbuja--${tipo}`;
    li.textContent = contenido;
    const firma = document.createElement("small");
    firma.textContent = tipo === "nota" ? "Nota interna · Tú · ahora" : "Tú · ahora";
    li.append(firma);
    const mensajes = hiloDe(fila).querySelector(".hilo__mensajes");
    mensajes.append(li);
    mensajes.scrollTop = mensajes.scrollHeight;
  }

  demo.querySelector(".demo__filas").addEventListener("click", (e) => {
    const elegida = e.target.closest(".fila");
    if (elegida) abrir(elegida);
  });

  demo.querySelector(".demo__hilo").addEventListener("click", (e) => {
    if (!e.target.closest(".hilo__volver")) return;
    delete demo.dataset.abierta;
    fila.focus();
  });

  tomar.addEventListener("click", () => {
    const hilo = hiloDe(fila);
    fila.dataset.de = hilo.dataset.de = MIA;
    fila.querySelector("[data-responsable]").textContent = "Tú";
    hilo.querySelector(".hilo__estado").textContent = "Atiendes tú";
    filtrar();
    pintarPie();
    texto.focus({ preventScroll: true });
  });

  redactar.addEventListener("submit", (e) => {
    e.preventDefault();
    const contenido = texto.value.trim();
    if (!contenido) return;
    const tipo = redactar.elements.tipo.value;
    agregar(contenido, tipo);
    if (tipo === "equipo") {
      fila.querySelector(".fila__ultimo").textContent = `Tú: ${contenido}`;
      fila.querySelector("time").textContent = "ahora";
    }
    texto.value = "";
  });

  redactar.addEventListener("change", () => {
    texto.placeholder =
      redactar.elements.tipo.value === "nota" ? `Solo la ve tu equipo, no ${nombre(fila)}` : "Escribe la respuesta";
  });

  filtro.addEventListener("change", filtrar);
  pintarPie();
}
