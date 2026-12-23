# 0006 — El horizonte reemplaza al café, y el movimiento sale de siete valores

- **Estado:** decidido por JC el 2026-12-23; en la rama `feat/rediseno-tacto`, pendiente de su revisión para publicar
- **Decide:** JC (quitar la animación del café y rediseñar todo) · **Documenta:** agente de la sesión

## Contexto

`/eficore/` abría con una secuencia de latte art atada al scroll. JC la quitó porque confunde al
cliente potencial: se veía café antes de entender que se vende una bandeja de WhatsApp.

Medido antes de tocar nada:

| | Antes | Después |
|---|---|---|
| `/eficore/` al abrir (1440 px) | 6.20 MB, 182 peticiones | 0.11 MB, 10 peticiones |
| Duraciones distintas en las hojas de estilo | 18 | 4 |
| Páginas que piden la letra a Google | 10 | 0 |
| Letra más chica de la portada | 8.96 px | 14 px |

## Decisión

1. **Una sola idea visual: el horizonte.** Alijerik vive de noche, Eficore de día, y el borde entre
   los dos es un arco de luz que sale del aro de la marca. `data-luz="noche|dia"` cambia los colores
   de una página o de una sección.
2. **`/eficore/` abre con el producto.** La primera pantalla es una bandeja que se puede usar, y el
   precio se calcula ahí mismo.
3. **El movimiento sale del skill `tacto`**: cuatro duraciones y tres curvas en
   `src/estilos/base.css`, y ningún otro número en el código. El octavo valor del skill, el de
   mantener presionado, no se usa aquí. Lo que se hace con el teclado no se anima.
4. **Las rutas, los títulos, las descripciones y los textos legales no cambian.**

## Veredicto por interacción

| Interacción | Veredicto | Dónde |
|---|---|---|
| Crossfade | Entra | Cambio de conversación, modo claro y oscuro |
| Shared element | Entra | La bandeja de la portada a `/eficore/`; la tarjeta a `/jc/`; la cabecera |
| Skeleton handoff | Adaptada | Cajas de imagen reservadas; no hay cargas que esperar |
| Blur | Entra | Solo detrás de una captura ampliada |
| Button to progress | Adaptada | «Tomar conversación» pasa a «Atiendes tú», sin espera inventada |
| Tab pill glide | Entra | Filtros de la bandeja, WhatsApp o nota, tamaño del equipo en tarjetas |
| Origin-aware menu | Entra | Menú del teléfono |
| Toggle squash | Entra | Interruptores y casillas |
| Search expand, hold to confirm, liquid fill, velocity tilt, magnification, magnetic | No entran | No hay búsqueda, borrado ni arrastre |

## Alternativas descartadas

- **Dejar la secuencia más corta.** Sigue enseñando café antes que el producto.
- **Pasar todo a un solo fondo.** Alijerik y Eficore tienen identidades distintas que ya se usan en
  las tarjetas impresas y en la aplicación; el horizonte las une sin mezclarlas.
- **Desplazamiento suave a las anclas.** Tardaba 1.5 s en llegar a Precios desde el menú.

## Consecuencias

- La taza sigue siendo el logo de Eficore. Cambiarlo es otra decisión.
- Las transiciones entre páginas y los movimientos atados al scroll son mejora progresiva: donde el
  navegador no los trae, el cambio es inmediato y la página se lee completa.
- `gsap` y `lenis` salen del proyecto.
- La secuencia se recupera del historial: `git show d0806a4:public/eficore-seq/FUENTE.md`.

## Cómo verificar

```bash
npm run build && npx vite preview --port 4318 --strictPort
node scripts/verificar-rutas.mjs
MSYS_NO_PATHCONV=1 node scripts/medir-borde-texto.mjs / /eficore/ /tarjetas/
```
