// Lo que se hace con el teclado no se anima: el CSS lee `data-entrada` y la
// transición entre páginas se salta. También cierra el menú al ir a un ancla.
export function alternarEntrada() {
  const raiz = document.documentElement;
  addEventListener("keydown", () => (raiz.dataset.entrada = "teclado"));
  addEventListener("pointerdown", () => (raiz.dataset.entrada = "puntero"));
  addEventListener("pageswap", (e) => {
    if (raiz.dataset.entrada === "teclado") e.viewTransition?.skipTransition();
  });

  const menu = document.getElementById("menu");
  menu.addEventListener("click", (e) => {
    if (e.target.closest("a") && menu.matches(":popover-open")) menu.hidePopover();
  });
}
