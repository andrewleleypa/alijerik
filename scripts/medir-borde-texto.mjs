/**
 * Mide el borde IZQUIERDO REAL del texto a 390px, con `Range` y no con la caja.
 * `getBoundingClientRect()` de un elemento incluye su propio padding: un pie de
 * foto con padding-left:20px reporta left:0 aunque su texto empiece en 20.
 * Uso: MSYS_NO_PATHCONV=1 node scripts/medir-borde-texto.mjs /ruta/ [/ruta/...]
 * (el MSYS_NO_PATHCONV es obligatorio en Git Bash: sin el, convierte /ruta/ en
 * una ruta de Windows y puppeteer falla con "Cannot navigate to invalid URL")
 */
import puppeteer from "puppeteer-core";

const CHROME = "C:/Program Files/Google/Chrome/Application/chrome.exe";
const BASE = process.env.BASE || "http://localhost:4318";
const rutas = process.argv.slice(2);
const MIN = 20;

const nav = await puppeteer.launch({ executablePath: CHROME, headless: "new", args: ["--no-sandbox"] });
let fallos = 0;

for (const ruta of rutas) {
  const pag = await nav.newPage();
  await pag.setViewport({ width: 390, height: 900 });
  await pag.goto(BASE + ruta, { waitUntil: "networkidle2" });

  const r = await pag.evaluate(() => {
    let peor = { x: Infinity, txt: "", tag: "" };
    const nodos = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    while (nodos.nextNode()) {
      const nodo = nodos.currentNode, el = nodo.parentElement;
      if (!nodo.data.trim() || el.closest("svg") || !el.checkVisibility({ visibilityProperty: true })) continue;
      const rg = document.createRange();
      rg.selectNodeContents(nodo);
      const caja = rg.getBoundingClientRect();
      /* Los rótulos solo para lector de pantalla miden 1 px. */
      if (caja.width <= 1 || el.getBoundingClientRect().width <= 1) continue;
      if (caja.left < peor.x) {
        peor = { x: Math.round(caja.left * 10) / 10, txt: nodo.data.trim().slice(0, 46), tag: el.tagName.toLowerCase() };
      }
    }
    return peor;
  });

  const ok = r.x >= MIN;
  if (!ok) fallos++;
  console.log(`${ok ? "OK  " : "MAL "} ${ruta.padEnd(32)} borde izq real: ${String(r.x).padStart(6)}px  <${r.tag}> "${r.txt}"`);
  await pag.close();
}

await nav.close();
console.log(fallos ? `\n${fallos} ruta(s) por debajo de ${MIN}px.` : `\nTodas por encima de ${MIN}px.`);
process.exit(fallos ? 1 : 0);
