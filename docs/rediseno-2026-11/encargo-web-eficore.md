# Encargo: la página `/eficore/` con la identidad actual de la herramienta

Repo: la raíz de este repo (Vite; un push a `main` publica en producción). Archivo:
`eficore/index.html`, con su CSS dentro.

## El problema

La herramienta cambió de identidad: hoy es azul marino sobre gris claro, con paneles que flotan
sobre el lienzo y tema claro por defecto. La página pública sigue en café oscuro con terracota, y
sus capturas son de la interfaz anterior. Además, cinco de sus ocho secciones abren con la misma
forma (etiqueta, título, párrafo).

## Lee antes de escribir una línea

1. `CLAUDE.md` del repo y `docs/LENGUAJE-VISUAL.md`, completos.
2. `SKILL.md` de `formula-antislop` (carpeta de skills del usuario) y `references\trampas.md` de esa carpeta.
3. `SKILL.md` de `codigo-antislop` (carpeta de skills del usuario), solo «Modo ESCRIBIR».
4. `eficore/index.html`, completo.
5. Mira las capturas nuevas (abajo) para ver cómo es la herramienta hoy.

## Lo que no se toca

- El inicio con la animación de la taza: la primera sección, su `canvas`, sus textos, su cargador
  y `src/eficore/main.js`. Sigue oscuro.
- Las demás páginas del sitio, `vite.config.js` y las rutas legales.
- Los textos de contenido y los precios. Solo cambian los textos que este encargo nombra.
- Nada de librerías nuevas, ni de ilustración, ni JavaScript nuevo.

## Los colores y medidas nuevos (son los de la herramienta)

| Qué | Valor |
|---|---|
| Lienzo (fondo de la página debajo del inicio) | `#E4E5E2` |
| Panel (lo que flota encima) | `#FCFCFA` |
| Texto | `#12314F` |
| Texto secundario | `#3E5A76` |
| Primario (botones, enlaces, la banda) | `#1B4B7A` |
| Marca | `#C2410C`, solo en la taza y el logotipo. No se usa para texto ni botones |
| Radio de los paneles | `12px` |
| Sombra de los paneles | `0 2px 4px rgba(20,26,34,.06), 0 12px 28px rgba(20,26,34,.09)` |
| Títulos | Bricolage Grotesque, como hoy |
| Texto | la pila del sistema, como hoy |

Los paneles no llevan borde de 1px: se separan del lienzo por color y sombra. Define estos
valores como variables CSS nuevas y retira las viejas que queden sin uso.

## Las secciones, una por una

La página pasa de oscuro a claro justo debajo del inicio.

1. **Producto.** Un panel que sube y pisa el borde inferior del inicio (unos 70px), como los
   paneles de la herramienta. Sin etiqueta encima del título. Dos columnas desiguales: texto a un
   lado (la más angosta) y la captura de escritorio al otro, grande, saliéndose del panel por su
   borde exterior y recortada. La captura del teléfono se monta sobre una esquina de la de
   escritorio.
2. **«Orden, responsables y visibilidad».** Directo sobre el lienzo, sin panel. Dos columnas
   desiguales, invertidas respecto de la anterior: la captura de la nota interna a un lado, y al
   otro las cuatro ideas como una lista con su ícono Phosphor duotone, no como rejilla de cartas.
3. **Campañas.** La única sección a todo el ancho: una banda azul marino (`#1B4B7A` hacia
   `#12314F`) con texto claro. Sin etiqueta. La maqueta de chat se repinta con las burbujas y los
   colores de la herramienta. La nota de la Ley 81 queda como un aviso destacado dentro de la banda.
4. **En lugar del video:** una figura angosta con la captura en modo oscuro y este pie:
   «La misma bandeja en modo oscuro. Datos de demostración.» Quita del HTML la sección del video
   (el archivo de video se queda en `public/`).
5. **Tech Provider.** Deja de ser banda: una sección angosta (máximo 720px), solo texto, sin
   rejilla. Título, párrafo, los tres hechos como lista de definiciones y las pastillas de canales.
6. **Precios.** El único lugar con tarjetas: dos paneles; uno destacado con fondo azul marino y
   texto claro, el otro claro. El bloque de arranque y la nota de la tarifa de Meta, debajo.
7. **Llamado final.** Angosto y centrado, con más aire arriba y abajo que las demás. Botón
   primario azul marino y botón secundario sin relleno.
8. **Pie.** Claro, con la taza en su color de marca.

Varía el espacio vertical y el ancho máximo entre secciones: no deben respirar todas igual. Quita
las etiquetas de encima de los títulos salvo en Precios.

Motivos de latte art (vapor, corazón, taza): en línea, trazo de 0.7 a 1.3px, color `#1B4B7A`,
opacidad entre .05 y .07, detrás del contenido y saliéndose del contenedor. En la banda azul, en
blanco con la misma opacidad.

## Imágenes

Las capturas nuevas ya están, revisadas una por una, en
`capturas2\` de la carpeta temporal de aquella sesión:
`bandeja-escritorio-claro.png` (1440×900), `bandeja-escritorio-oscuro.png` (1440×900) y
`bandeja-telefono-lista.png` (1170×2532; es 390×844 a escala 3). No uses `bandeja-telefono-hilo.png`.

Conviértelas a JPG de buena calidad y peso razonable y guárdalas en `public/` con
nombres nuevos (`eficore-bandeja-escritorio.jpg`, `eficore-bandeja-oscuro.jpg`,
`eficore-bandeja-telefono.jpg`). Para la sección 2 recorta de la de escritorio la zona del hilo
donde se ve la nota interna con la mención (`eficore-bandeja-nota.jpg`). No borres las capturas
viejas de `public/`: otras páginas pueden usarlas. Cada `<img>` con `width`, `height`,
`loading="lazy"` y un `alt` que describa lo que se ve. Pie de cada captura: «Captura real de la
plataforma. Datos de demostración.»

Abre cada imagen final y mírala antes de darla por buena.

## Dos arreglos de paso

- `meta description`: «Eficore: inbox de WhatsApp supervisable para equipos en Panamá. 5 usuarios
  por US$39 al mes, campañas con baja certificada y cumplimiento de la Ley 81.» Cuenta los
  caracteres: debe quedar entre 150 y 160; si no, ajústala sin cambiar los datos.
- Agrega JSON-LD `SoftwareApplication` y `BreadcrumbList`, con el nombre, la descripción y el
  precio que ya dice la página. No inventes datos ni agregues preguntas frecuentes.

## Compuertas: se miden, no se suponen

Levanta `npm run build` y `npx vite preview`, y con Chrome sin ventana comprueba y reporta el
número de cada una:

1. A 1440px y a 390px, la página no se desplaza de lado (`scrollWidth` igual a `clientWidth`).
2. A 390px, el borde izquierdo real del texto de cada sección está a 20px o más, medido con
   `Range`, no con la caja.
3. Ningún elemento con contenido arranca en opacidad 0; el piso es .3.
4. Con `prefers-reduced-motion`, la página se ve completa.
5. Contraste: corre `scripts\medir-contraste-real.mjs` de `formula-antislop` (carpeta de skills del usuario)
   sobre la página servida y reporta el peor par de texto y fondo. Texto normal: 4.5 o más.
6. Al menos tres secciones con silueta distinta; di cuáles.
7. Todas las rutas del sitio siguen cargando en la vista previa (no solo `/eficore/`).

Para cada medición, comprueba primero que el medidor sabe fallar: rómpelo a propósito una vez
(por ejemplo, un ancho fijo de 2000px) y mira que lo detecte.

Deja capturas de página completa a 1440px y a 390px en
`...\scratchpad\web\` (carpeta hermana de `capturas2`), y ábrelas.

## Git

Rama `feat/eficore-identidad-herramienta`, desde `main` al día. Commits acotados por ruta, mensaje
en español con el trailer `Co-Authored-By: Claude <noreply@anthropic.com>`. Sube la rama. No toques
`main`. Español de Panamá, tú, nunca voseo.

Al inicio de cada comando de PowerShell:
`$env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User')`

## Cuándo detenerte

Si para cumplir una sección habría que cambiar un texto de contenido o un precio; si una
compuerta no pasa y arreglarla exige tocar el inicio; o si el build falla por algo que no es tuyo.

## Reporte final (máximo 250 palabras)

Rama y hash · el número de cada compuerta · qué secciones cambiaron de silueta · rutas de las
capturas de página completa · lo que no hiciste y por qué · cualquier texto que tocaste.
