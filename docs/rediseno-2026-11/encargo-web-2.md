# Encargo 2: íconos propios y las otras páginas

Repo: la raíz de este repo (Vite). Rama: `feat/eficore-identidad-herramienta`, que ya existe y
ya tiene la página `/eficore/` rediseñada. Sigue en esa rama. Un push a `main` publica en
producción: `main` no se toca.

## Qué pasó antes

Otro agente rediseñó `eficore/index.html` con la identidad actual de la herramienta (lienzo gris
claro, paneles flotantes, azul marino). El dueño la aprobó con dos pedidos: íconos propios y
llevar el cambio a las otras páginas. De tres estilos de ícono eligió el **A, «mancha de café»**.

## Lee antes de escribir

1. `CLAUDE.md` del repo y `docs/LENGUAJE-VISUAL.md`, completos.
2. `SKILL.md` de `formula-antislop` (carpeta de skills del usuario) y su `references\trampas.md`.
3. `SKILL.md` de `codigo-antislop` (carpeta de skills del usuario), solo «Modo ESCRIBIR».
4. El encargo anterior, por sus reglas, colores y compuertas:
   `encargo-web-eficore.md` de la carpeta temporal de aquella sesión
5. `eficore/index.html` tal como está en la rama: es tu referencia de colores, paneles y ritmo.
6. La muestra de íconos, que trae el código SVG del estilo A:
   `...\scratchpad\web\muestra-iconos.html` y su captura `muestra-iconos.png` (misma carpeta).

## El estilo A, para que no se pierda

Detrás, una mancha irregular de color, como la que deja una taza, con borde desigual. Encima, el
dibujo a mano alzada, de pulso imperfecto: líneas que no cierran del todo, grosor que varía. Sobre
fondo claro el trazo es azul marino `#12314F`; sobre fondo oscuro o azul, claro. Cada ícono lleva
su propio color de mancha: terracota `#C2410C`, miel `#C98A12`, oliva `#6B7A2A`, azul `#1B4B7A` y
los dos tonos cálidos que ya trae la muestra; sobre fondo oscuro, sus versiones más claras. SVG en
línea, sin librerías ni JavaScript. Tiene que reconocerse a 48px.

Si necesitas un ícono que la muestra no trae (visto bueno, escudo, información, billetera,
audífonos, globo, o el que pida cada página), dibújalo en el mismo estilo. Los logotipos de
WhatsApp, Instagram y Messenger no se redibujan: son marcas.

## Parte 1 — `/eficore/`

Cambia todos los íconos de las listas por íconos del estilo A, cada uno con su color. Las
palomitas de las listas de precios pasan a ser un visto bueno a mano alzada, chico y sin mancha.
Nada más cambia en esa página.

## Parte 2 — `/eficore/alternativa-panamena/` y `/eficore/ley-81/`

Llévalas a la misma identidad que `/eficore/`: lienzo claro, paneles, azul marino, los mismos
valores. Aplica la fórmula: al menos tres secciones con silueta distinta, y que no respiren todas
igual. Sus cuadritos de ícono pasan al estilo A.

No cambian: los textos, las cifras, las preguntas frecuentes, el JSON-LD, el `h1`, la
`meta description` ni las rutas. Son páginas hechas para ser citadas: cero JavaScript y todo el
contenido en el HTML. Si usan una captura vieja de la herramienta y entre las nuevas de `public/`
(`eficore-bandeja-*.jpg`) hay una que pruebe el mismo argumento, cámbiala; si no la hay, deja la
vieja y repórtalo. No inventes capturas.

## Parte 3 — la portada `/`

La portada es de la empresa y **se queda en café oscuro**. Solo dos cambios: sus íconos pasan al
estilo A, con los colores claros que funcionan sobre fondo oscuro; y si muestra una captura vieja
de Eficore, la cambias por la nueva que corresponda. No toques su animación, sus textos ni su
paleta.

## Lo que no se toca

`/privacidad/`, `/condiciones/`, `/eliminacion-de-datos/`, `/jc`, las tarjetas, la página de la
fórmula anti-slop, `vite.config.js`, y la animación del inicio de `/eficore/` y de `/`.

## Compuertas, por cada página que toques

Con `npm run build` y `npx vite preview` (usa un puerto distinto del 4173, que está ocupado por
una vista previa que el dueño tiene abierta; no la apagues), y Chrome sin ventana:

1. Sin desplazamiento lateral a 1440px y a 390px.
2. Borde izquierdo real del texto a 390px de 20px o más, medido con `Range`.
3. Ningún contenido arranca en opacidad 0.
4. Con `prefers-reduced-motion` la página se ve completa.
5. Contraste con `scripts\medir-contraste-real.mjs` de `formula-antislop` (carpeta de skills del usuario):
   el peor par de lo que tocaste, 4.5 o más.
6. Tres siluetas distintas (en las dos de la parte 2); di cuáles.
7. Las diez rutas del sitio siguen cargando.

Cada medidor se prueba primero haciéndolo fallar a propósito. Capturas por tramos a 1440px y a
390px de cada página tocada, en `...\scratchpad\web\<nombre-de-la-pagina>\`. ÁBRELAS TODAS antes
de reportar: un ícono torpe, un texto encima de otro o una captura ilegible se arreglan antes, no
se reportan como hechos. Al terminar, vuelve a correr `npm run build` para que la vista previa
del puerto 4173 quede con lo último.

## Git

Un commit por página, acotado por ruta, en español, con el trailer
`Co-Authored-By: Claude <noreply@anthropic.com>`. Push de la rama. Español de Panamá, tú.

Al inicio de cada comando de PowerShell:
`$env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User')`

## Cuándo detenerte

Si cumplir algo exige cambiar un texto de contenido, una cifra, una pregunta frecuente o el
JSON-LD; si una compuerta no pasa y arreglarla toca una animación del inicio; o si el build falla
por algo que no es tuyo.

## Reporte final (máximo 250 palabras)

Hashes · por página, el número de cada compuerta · qué íconos dibujaste nuevos · capturas viejas
que quedaron y por qué · lo que no hiciste.
