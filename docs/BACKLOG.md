# Backlog — sitio Alijerik

> Cosas decididas pero no construidas. Si algo entra aquí es porque ya se pensó
> y se difirió a propósito, no porque se olvidó.

---

## 0. 🔴 VIVO — las 4 capturas del producto están desactualizadas DESDE EL 2026-07-30

**No es un pendiente del futuro: la página está mostrando ahora mismo un producto que ya
no se ve así.** El 30-jul-2026 entró a producción de Eficore un cambio de paleta (commit
`31a3bcc`, ADR 0024 de ese repo): tres valores de texto que arreglan la jerarquía de
contraste. Las capturas se tomaron antes.

**Los cuatro archivos** (`public/` y `dist/`), los dos primeros referenciados desde
[`eficore/index.html`](../eficore/index.html):

| Archivo | Dónde se usa |
|---|---|
| `eficore-shot-desktop.jpg` | `/eficore/` |
| `eficore-shot-cel.jpg` | `/eficore/` |
| `eficore-shot-bandeja.jpg` | verificar en las páginas AEO |
| `eficore-shot-campana.jpg` | verificar en las páginas AEO |

**Por qué importa más que un detalle estético:** las capturas son el **movimiento 2** de
la fórmula (§1 del CLAUDE.md de este repo) — *prueba real por encima de ilustración*, y el
activo anti-IA más fuerte que hay. Una captura que no coincide con el producto deja de ser
prueba y pasa a ser un pasivo: el primer prospecto que abra la app y vea otra cosa pierde
exactamente la confianza que la captura venía a construir.

### Reparto del trabajo — acordado con JC el 2026-07-30

| Insumo | Quién | Nota |
|---|---|---|
| Las **4 capturas** | **El agente**, con una condición | El login de Eficore es OTP al correo de JC: **JC hace UN login** en el navegador que maneje el agente, y de ahí en adelante la sesión persiste y el agente navega y captura solo. |
| El **video** `public/eficore-demo.mp4` | **JC** | Es metraje de grabación de pantalla. El agente no puede grabarlo. |
| Tarjetas y rótulos (`video-cards/render.mjs`) | **El agente** | Son HTML renderizado con Chrome headless. No necesita login. |

### 🔴 De dónde se captura — regla dura, no negociable

**De TEST, nunca de producción.** Producción tiene pacientes reales de Nessalud, y §4 del
CLAUDE.md de este repo prohíbe datos de clientes reales sin excepción. TEST tiene el tenant
`acme` con 22 usuarios `@acme.test` y números marcados "(ficticio)" — datos sintéticos, que
es justo lo que la regla pide. **Y TEST ya sirve la paleta nueva**, así que no hay que
elegir entre seguro y actualizado.

Verificar la paleta que está sirviendo cada ambiente antes de capturar, para no repetir el
trabajo:

```bash
curl -s https://web-production-548e9e.up.railway.app/login | grep -o -- "--muted:#[0-9A-Fa-f]*"
# TEST debe dar #5A5348 (papel) y #A89C86 (espresso)
```

⚠️ **Ojo con la trampa del ambiente:** la PWA de TEST y la de producción son
indistinguibles en pantalla (documentado en el backlog de Eficore, §Ambientes — costó 40
minutos de falso incidente). Capturar desde el **navegador con la URL a la vista**, no
desde un ícono instalado.

### ⏰ Disparador

**Este ítem se cierra ANTES de la próxima publicación de `/eficore/`, cualquiera sea el
motivo** — no queda esperando a "cuando haya tiempo". Y si el pase de tratamiento visual
del ADR 0024 de Eficore avanza más (ritmo, tratamiento del mockup), **las capturas se
rehacen otra vez al final**: se toman una sola vez, al cierre, no en cada iteración.

### 🟡 Actualización 2026-08-05 — llegaron once capturas nuevas y el ítem SIGUE ABIERTO

JC entregó once capturas frescas (`~/capturas eficore nuevas`, tomadas el 4-ago desde el
tenant demo **ACME**, o sea de TEST y con datos sintéticos — la regla de arriba se
cumplió). **Solo dos eran publicables.** Las nueve descartadas están justificadas una por
una en `~/alijerik-comercial/activos/capturas/PROCEDENCIA.md` — leer ese archivo antes de
volver a revisarlas, no hay que rehacer el análisis.

**Lo que SÍ entró** (rama `feat/eficore-capturas-nuevas`, no son reemplazos de las cuatro
viejas sino piezas nuevas en otros sitios):

| Archivo | Ruta | Qué prueba |
|---|---|---|
| `eficore-shot-nota-interna.jpg` | `/eficore/` | La nota interna con mención `@` |
| `eficore-shot-entrar.jpg` | `/eficore/ley-81/` | Acceso sin contraseña compartida |

**Lo que falta para cerrar este §0 — y es concreto, no genérico:**

1. **Una bandeja de escritorio limpia.** La nueva (`031636`) es la única que muestra las
   etiquetas de **Instagram y Messenger** — el único soporte visual del reclamo omnicanal,
   que hoy vive solo como texto — pero trae a la vista `jasdñlfkajsdf`, un enlace a
   `claude.ai/code/artifact/...` y el nombre real de JC en cuatro variantes. **Vale la pena
   rehacerla:** sembrar 4–5 conversaciones con nombres de demostración y capturarla otra vez.
2. **Una de móvil que no sea del tenant real.** Las dos que llegaron (`mobile light` /
   `mobile dark`) son del tenant de **Alijerik en producción**: se lee el número real
   `6093-3039` y `Cerrada por JC (rocketmail)` siete veces, y toda la bandeja está cerrada
   — parece un buzón muerto. Se ve muy bien el modo claro/oscuro; el contenido es el
   problema, no la pantalla.
3. **Una de campañas con plantilla en español.** La versión nueva de la pantalla mejoró y
   ya no muestra el texto que estaba en voseo, pero la plantilla de ejemplo sigue siendo
   `jaspers_market_order_confirmation_v1 (en_US)`, con la vista previa en inglés hablando
   de *farm fresh groceries*.

⚠️ **Lo que NO se pudo verificar:** si las cuatro viejas son de verdad anteriores al cambio
de paleta del 30-jul. Se intentó muestreando el color del texto en el JPEG y **el método no
sirve** (dio 80.9 contra 82.7 de luminancia para dos versiones distintas): el antialiasing
y la compresión impiden que el píxel más oscuro llegue al color declarado. El camino bueno
es leerle el CSS al ambiente, como ya dice la sección de arriba.

---

## 0f. 🔁 El `lastmod` del sitemap se queda atrás en cada publicación (detectado 2026-08-06)

`public/sitemap.xml` decía **2026-07-26** para `/eficore/` cuando esa página se había
republicado el **2-ago** (arranque + banda Tech Provider) y otra vez el **6-ago** (capturas
nuevas). Google usa `lastmod` para decidir si vale la pena volver a rastrear: con la fecha
vieja le estamos diciendo *«no cambié»* justo cuando sí cambió. **Pesa más que pedir una
reindexación a mano**, que solo acelera lo que igual iba a pasar.

Se corrigieron las dos fechas el 6-ago. **La causa de fondo sigue viva: nadie toca el
sitemap al publicar.** Opciones, sin decidir:
- Generarlo en el build de Vite a partir de las entradas de `rollupOptions.input` + la fecha
  del último commit que tocó cada archivo (`git log -1 --format=%cs -- <ruta>`). Es la
  correcta y no se olvida nunca.
- O una línea en la lista de verificación de publicación. Depende de la disciplina, así que
  volverá a fallar.

Ojo con lo obvio que no es: **`changefreq` y `priority` los ignoran los buscadores desde hace
años.** Lo único que se lee de este archivo es `loc` y `lastmod`, así que la única parte que
hay que mantener honesta es la fecha.

---

## 0d. ✅ REESCRITA Y PUBLICADA el 2026-08-02 — `/tarjetas/` vende wallet y el pricing v3. Quedan CUATRO remanentes con reloj

La reescritura completa salió en `ed18a7f` (narrativa: `STATUS.md §2026-08-02`, decisión:
[ADR 0003](adr/0003-wallet-en-vez-de-pvc-y-pricing-por-asientos.md)). **JC publicó antes
de los dos prerequisitos originales, como decisión de mercado consciente** — por eso los
remanentes tienen fecha, no son "algún día":

1. 🔴 **Apple Developer Program ($99/año) — ESTA SEMANA.** La página ya promete Apple
   Wallet; cada día sin certificado es promesa sin proveedor. Inscripción individual
   (~48 h), NO como organización (pide D-U-N-S y demora). El generador de `.pkpass` ya
   existe en la rama `feat/tarjetas-wallet` esperando el certificado.
2. ⏰ **Correo de Google Wallet (acceso de publicación)** — solicitado 2-ago, promete
   2–3 días. **Si el 5-ago no llegó, JC contacta asistencia.** Hasta que apruebe: se
   vende, pero NO se entrega pase a cliente real (solo cuentas de prueba pueden
   guardarlo).
3. 📷 **La franja de prueba real quedó un paso atrás del producto**: muestra la tarjeta
   web y el QR, pero no el pase. Cuando muera el "[TEST ONLY]", captura del pase real
   en el teléfono de JC (regla §4: mirarla antes de publicar) y entra a la franja.
4. 🔁 **Reconciliar los DOS pipelines de wallet** que existen por sesiones paralelas del
   1-ago: `scripts/wallet/` en la rama `feat/tarjetas-wallet` (parametrizado por
   `tarjetas.json`, trae Apple `.pkpass` + Google, SIN firmar) y
   `tarjetas-clientes/scripts/wallet-pass.mjs` (Google fat JWT, FIRMADO y probado, datos
   de JC hardcodeados). Decidir cuál es el canónico al pagar Apple; el parametrizado
   lleva la delantera para multi-cliente.

Post-publicación pendiente de JC: **enviar `/tarjetas/` actualizada a Search Console**
(regla §3 del CLAUDE.md de este repo — ese paso lo hace JC).

---

## 0e. Badge "Meta Tech Provider" — NO EXISTE; el camino real es Meta Business Partner (lejos aún)

**Investigado en las fuentes oficiales de Meta el 2026-08-02** (páginas clave re-verificadas
con fetch en vivo ese mismo día). La pregunta nació construyendo la sección `#techprovider`
de `/eficore/`, con un PNG "Meta Tech Provider" bajado de internet sobre la mesa.

- **Meta NO emite badge, logo, listado ni material de marketing para "Tech Providers".**
  Es una designación técnica (la que Alijerik ya tiene). La tabla comparativa oficial
  los marca "Is a Meta Business Partner: **No**". El PNG de Downloads es, por
  definición, un invento de internet: **no usarlo nunca, en ninguna superficie.**
- **El único badge oficial es el de Meta Business Partner**, y solo en su nivel
  "Badged Partner" (el nivel "Member" no da insignia). La ruta desde donde está
  Alijerik: Tech Provider → upgrade a **"Tech Partner"** (App Dashboard → WhatsApp >
  Quickstart → Become a Partner) → solicitud a Meta Business Partners con la
  WhatsApp Specialty. Página oficial del upgrade:
  https://developers.facebook.com/documentation/business-messaging/whatsapp/solution-providers/upgrade-to-tech-partner
- **Umbrales del upgrade** (verificados en esa página): **≥10 clientes activos**
  (cada uno con ≥1 mensaje vía la app en 30 días), **≥2,500 mensajes diarios promedio**
  en 7 días (o ≥200 llamadas/día), **calidad ≥90%** del número. Y cumplirlos no
  garantiza la insignia: la solicitud de Meta Business Partner la evalúa Meta aparte.
  **Alijerik hoy: 2 clientes activos → esto no es un pendiente, es un DISPARADOR
  de crecimiento.** Reabrir cuando Eficore ronde 10 clientes activos.
- Dato del día: el Partner Directory público (facebook.com/business/partner-directory)
  devuelve **404** (verificado 2-ago), y las políticas del badge exigen que la insignia
  enlace al perfil en ese directorio — hasta el badge de MBP está cojo ahora mismo.
- **Lo que SÍ se publica sin licencia — y ya está publicado en `/eficore/`:** el claim
  en texto (uso nominativo). Prohibido sin aprobación de Meta: su logo, el de WhatsApp,
  la insignia MBP, o llamarse "partner/socio oficial de Meta".

**Diseño (recomendación registrada; el veredicto final es de JC):** aunque el badge MBP
llegara, en `/eficore/` no va — logo azul que no se puede recolorear sobre la paleta
cappuccino, la misma razón por la que `_canal.html` de Eficore rechazó los logos
oficiales de canal. Si algún día se obtiene, evaluarlo solo en la raíz `alijerik.com`
(el pedido original de JC del 2-ago era precisamente badge también en la raíz).

## 0c. ✅ CERRADO por §0a — Correr la medición en TODAS las páginas (pedido de JC, 30-jul)

Hasta ahora se midió **una** página (`/formula-antislop/`) y eso ya destapó dos fallos vivos
en producción (§0b). Falta el barrido completo, y JC lo pidió explícitamente.

```bash
# Alijerik — las 10 páginas. El script lee los hexes ESCRITOS A MANO, que son
# los que nadie vigila (así salieron los dos de §0b).
for p in index.html eficore/index.html eficore/alternativa-panamena/index.html \
         eficore/ley-81/index.html formula-antislop/index.html tarjetas/index.html \
         jc/index.html privacidad/index.html condiciones/index.html \
         eliminacion-de-datos/index.html; do
  node scripts/medir-contraste.mjs "$p"
done
```

**En el repo de Eficore el equivalente tiene un hueco de instrumento que hay que cerrar
primero:** `scripts/medir_contraste.py` mide los **tokens** de `base.html`, no los colores
escritos a mano en cada plantilla. El censo de sus 12 plantillas ya está hecho y está
limpio (`color:#fff` ×5 y `#ffe2b0` ×1). **Pero ese `#fff` ya dio un fallo real:** en tema
Espresso, blanco sobre `--primary` da **3.00:1** — la tinta correcta ahí es oscura
(`#1E1A14`, 5.77:1). Detalle en `eficore/docs/BACKLOG.md` §Accesibilidad.

⚠️ **Al leer la salida:** un `BAJO` se atiende siempre. Un *"solo texto GRANDE"* hay que
**confirmarlo contra el fondo donde ese color se usa de verdad** — el script mide el
producto cruzado, no los emparejamientos reales, y ya produjo un falso positivo así (el
comentario dentro de los `<pre>`, que mide 4.63:1 sobre su fondo real).

**Disparador: junto al próximo cambio visual de cada repo, no como tarea suelta.**

---

## 0a. ✅ HECHO 2026-07-30 — barrido de contraste completo: 38 → 8, y lo que queda NO es un color

**Desplegado a producción** (`96cd303`). Cierra §0b y §0c, que quedan abajo como historia.

**Medido con la herramienta nueva:** `jean-config/skills/formula-antislop/scripts/medir-contraste-real.mjs`.
Mide **píxeles renderizados** en Chrome en vez de parsear CSS. El medidor anterior
(`scripts/medir-contraste.mjs`) **no podía ver este problema**: imprimía `OK` contra **cero
fondos** en 6 de las 10 páginas, incluida la portada, cuyo CSS vive en `src/` y nunca se
había leído. **Un `OK` de aquel script no era un aprobado.**

| página | antes | ahora |
|---|---|---|
| `/tarjetas/` | 13 | **0** |
| `/eficore/ley-81/` | 3 | **0** |
| `/eficore/alternativa-panamena/` | 3 | **0** |
| `/` portada | 6 | 1 |
| `/jc/` | 4 | 1 |
| `/eficore/` | 8 | 5 |
| `/formula-antislop/` | 1 | 1 |
| las 3 legales | 0 | 0 |

**LA CAUSA RAÍZ, que vale más que el arreglo: el sistema neón expresaba jerarquía con ALFA,
no con colores distintos.** Había **diez** niveles de blanco desvanecido elegidos a ojo
—`.82 .72 .55 .50 .46 .44 .42 .40 .32 .30`— y **seis estaban bajo el umbral**. Eso no es una
jerarquía, es un degradé de suposiciones. Nadie midió el compuesto contra el fondo.

**El criterio del arreglo fue el más conservador que funciona:** subir a `.55` (5.54:1 en el
peor de los siete fondos) **sólo lo que fallaba**, sin tocar `.55`, `.72` ni `.82`.
- Subir a `.62` habría dejado un `.42` **más brillante que un `.55` que hoy es más
  importante** → habría invertido una jerarquía que estaba bien.
- **`jc .cargo` se dejó en `.5` a propósito:** da 4.76 y **pasa**. Sólo se tocó lo que falla.
- Páginas de Eficore: `#6F5F4E` (2.59) y `#83705A` (3.36) → `var(--arena)` (5.51), el valor
  que §0b ya tenía calculado. ⚠️ **Los `#6F5F4E` que son `stroke` de SVG no se tocaron:** son
  el trazo decorativo de la taza, no texto.

🟡 **LOS 8 QUE QUEDAN SON TODOS SOBRE GRADIENTE — y no se arreglan con un color.** Son texto
sobre el hero animado y sobre ilustraciones. El arreglo es un velo, un overlay más oscuro o
mover el texto: **eso es diseño, no un token.** Detalle: `div.sub` 1.74 · `text «LA MISMA
FORMA CUATRO VECES»` 2.66 · `small «· un producto de Alijerik»` 2.95 · `p «Mensajes que
llegan…»` 3.04 · `p.duo__pie` 3.41 · `a.cta--precios` 4.01 · `p.cargo` 4.38 · `time «10:31»`
4.43.

> ### ⚠️ CORRECCIÓN 2026-08-01 — de esos 8, uno era MENTIRA DEL MEDIDOR
>
> **`text «LA MISMA FORMA CUATRO VECES»` 2.66 nunca fue un defecto.** Da **6.44:1** contra el
> fondo real y pasa AA holgado. `/formula-antislop/` tiene **cero** fallos: 49 tratamientos
> medidos, 0 fallan.
>
> **La causa:** un `<text>` de SVG no se pinta con `color`, se pinta con `fill`. El medidor
> le leía `color` (que devolvía `--espuma`, el color heredado de la página) y al esconder la
> tinta tampoco tocaba `fill`, así que **el texto seguía visible y se muestreaba a sí mismo
> como fondo**. El 2.66 que reportó es exactamente la razón entre `--espuma` y `--arena`:
> **midió dos colores de TEXTO entre sí.** Que el número coincidiera con la escalera real
> entre los dos niveles es lo que lo hacía tan creíble.
>
> **Arreglado** en `jean-config/skills/formula-antislop/scripts/medir-contraste-real.mjs`
> (fuente única; copiado a `~/.claude/skills/`). ✅ **El espejo público quedó al día el
> 1-ago** — `github.com/andrewleleypa/formula-antislop`, verificado por contenido desde el
> raw de GitHub. Antes de pushear ahí hay que revisar que no se filtren nombres de clientes:
> es público y los references se escriben con casos reales.
>
> ### ✅ SEGUNDO PUNTO CIEGO — CERRADO el 2026-08-01 con `scripts/medir-hero.mjs`
>
> Se escribió un medidor aparte para el hero. Hace tres cosas que el general no puede:
> **scrollea** hasta el punto donde la timeline de GSAP pone visible el bloque (forzar la
> opacidad a mano no sirve, la timeline lo pisa al frame siguiente), captura de
> **viewport** en vez de `fullPage`, y recién ahí esconde la tinta para leer el píxel real
> **con el velo puesto**. Trae autoprueba.
>
> **Lo que reveló: el problema era PEOR de lo documentado.** En producción fallan **tres de
> cuatro**, incluido el propio wordmark de 96 px:
>
> | texto | producción | con el arreglo |
> |---|---|---|
> | `EFICORE` 96px/800 | **2.35:1** ✗ (min 3) | **4.08:1** ✓ |
> | `div.sub` | **1.80:1** ✗ | **8.29:1** ✓ |
> | `a.cta` | 4.77:1 ✓ | 4.77:1 ✓ |
> | `a.cta--precios` | **3.32:1** ✗ | **6.04:1** ✓ |
>
> Los otros tres números que este archivo listaba para `/eficore/` (`small`, `p`, `time`)
> vienen de bloques distintos del hero: **medirlos pide correr `medir-hero.mjs` con su id**
> (`node scripts/medir-hero.mjs t1`, etc.). Siguen sin verificar.
>
> **Dos trampas del `radial-gradient` que costaron tres iteraciones, y valen para cualquier
> velo sobre foto:**
> 1. `closest-side` en una caja **ancha y baja** calcula el radio contra el lado **corto**.
> 2. Si la elipse se pasa del borde, el `border-radius` la **recorta con alfa alta** y
>    aparece un rectángulo visible flotando sobre la foto.
>
> **Tensión que quedó sin resolver, documentada a propósito:** el wordmark va alto en la
> caja, así que el velo tiene que estirarse hacia arriba para taparlo — y eso es lo que lo
> hace tocar el borde. La versión simétrica que no toca ningún borde deja `EFICORE` en
> 2.55:1. Se eligió la legibilidad; queda una línea horizontal tenue arriba. **Si molesta,
> la salida no es bajar el velo: es mover el wordmark al centro del bloque.**
>
> ### 🔴 El punto ciego del medidor GENERAL sigue existiendo — `position:fixed` + `fullPage`
>
> **Los 5 que quedan en `/eficore/` NO están verificados, y sus números no son confiables.**
> Todo el texto del hero vive en `.stage-text{position:fixed}` sobre un canvas que anima GSAP
> por scroll. En una captura `fullPage`, Chrome pinta los `fixed` una sola vez y no
> necesariamente en la coordenada de documento donde el medidor cree que está el texto.
>
> **La prueba de que el instrumento está ciego ahí:** se reforzó el velo de `#t4` dos veces y
> **el fondo muestreado no se movió ni un dígito** (`#856b54` las tres corridas), mientras que
> el cambio de tinta sí se reflejó al instante (1.72 → 3.40). El medidor está leyendo el
> canvas, no el velo. **Afinar CSS contra ese número es afinar contra ruido.**
>
> Lo que SÍ se cambió en esta pasada (y **está sin verificar**, necesita ojo de JC):
> - `#t4` usaba `radial-gradient(closest-side, …)`. En una caja ancha y baja, `closest-side`
>   calcula el radio contra el lado **corto**: el velo era un círculo vertical diminuto que se
>   apagaba antes de llegar al subtítulo. **Eso sí era un defecto real, visible leyendo el
>   CSS.** Ahora es una elipse `78% 88%`.
> - `#t4 .sub` pasó de `--arena` a `--leche`.
>
> **Cómo cerrarlo de verdad:** medir el hero con captura de **viewport** (no `fullPage`) y
> parando la línea de tiempo de GSAP en el frame de cada `stage-text`. Es una modalidad nueva
> del medidor, no un ajuste de CSS.
>
> **La lección, otra vez:** cada criterio necesita un medidor y **el medidor necesita su
> propia prueba**. Van dos instrumentos cazados en este mismo archivo, y el segundo se cazó
> porque un cambio de CSS **no movió** un número que tenía que moverse.

> ⚠️ **Cómo leer esos números sin exagerarlos:** el medidor reporta **el peor punto
> muestreado**. Un 4.43 sobre gradiente significa que casi todo el texto se lee bien y falla
> un borde — **no es comparable al 2.37 plano** que tenía el pie de `/jc/`. Los dos primeros
> (1.74 y 2.66) sí son severos y son los que hay que atender primero.

🔵 **PENDIENTE SISTÉMICO — consolidar los diez niveles de alfa en tres medidos.** Hoy quedan
`.82 .72 .55 .50` (todos pasan) más los que se subieron a `.55`. Que `.5` y `.55` convivan es
1.16× — **a la vista son el mismo color**, que es la trampa de la escalera. No se hizo ahora
porque tocar valores que PASAN es un cambio de apariencia y lo aprueba JC.

### 🪤 Trampa del entorno que costó un commit

**`sed -i` come los CRLF.** Dos de las páginas de Eficore están guardadas con CRLF; `sed -i`
las dejó en LF y convirtió un cambio de 20 líneas en **un diff de 1123**, irrevisable. Se
rehizo restaurando desde `origin/main` y aplicando **en binario** con Python. Y `grep -c
$'\r'` **no** sirve para detectarlo a través de `git show` (git normaliza la salida): usar
`xxd`.

---

## 0b. ✅ CERRADO por §0a — Dos colores de texto del PIE fallan contraste en las 3 páginas publicadas

Encontrado el 2026-07-30 al construir `/formula-antislop/`, con la herramienta nueva
[`scripts/medir-contraste.mjs`](../scripts/medir-contraste.mjs). **Son colores escritos a
mano, fuera de la paleta de tokens — que es exactamente la clase de valor que nadie
vigila.** Están en el pie que comparten `/eficore/`, `/eficore/alternativa-panamena/` y
`/eficore/ley-81/`:

| Color | Peor superficie | Dónde | Umbral |
|---|---|---|---|
| `#6F5F4E` | **2.59:1** | `.f-col h5` (rótulos, 11px) y `.f-legal` (línea legal, 11.5px) | 4.5:1 · **falla** |
| `#83705A` | **3.36:1** | `.f-legal .firma` (12.5px) | 4.5:1 · falla para texto normal |

**El arreglo ya está probado en `/formula-antislop/`: reemplazarlos por `var(--arena)`**
(#A8957E, 5.51:1 en el peor caso). Se probó primero un gris intermedio `#9B8A72` que
cumple (4.75:1), pero queda a **1.16× de `--arena`** y en el pie aparecen uno al lado del
otro: serían el mismo color a la vista. Es la trampa de la escalera. La salida correcta es
la misma lección que en Eficore — **si la paleta no da otro nivel que cumpla, la distinción
la carga la FORMA**: los rótulos ya se diferencian por tamaño, mayúsculas y
`letter-spacing:.2em`, no necesitan además ser más apagados.

⚠️ **No se aplicó a las páginas publicadas en este cambio, a propósito.** Un push a `main`
despliega, y tocar tres páginas vivas es un cambio aparte que merece su propia revisión.
**Disparador: se hace junto al próximo cambio que ya vaya a tocar esas páginas** — muy
probablemente el de las capturas del §0.

---

## 1. Dashboard de renovaciones + avisos a WhatsApp y correo

**Estado:** diferido el 2026-07-27 por JC, reconfirmado al cierre de la sesión
(*"tenemos que tener un dashboard con todas las renovaciones... no lo perdamos de
vista"*). Son la misma iniciativa en dos entregas: primero VER todo, después que
avise solo.

**Lo que YA existe (no reconstruir):** `docs/renovaciones.json` +
`scripts/renovaciones.mjs` — alarma CLI que calcula vencimientos y dice a quién
cobrarle. Cubre SOLO clientes de tarjetas. Es pasiva: hay que acordarse de correrla.

**Lo que NO existe:** un dashboard que muestre en una sola vista TODAS las
renovaciones — clientes de tarjetas, dominios propios (alijerik.com y los que
vengan), certificados, tokens y llaves con vencimiento. Y que el aviso llegue solo.

**Alcance cuando se retome — es más grande que las tarjetas:**

| Qué vigilar | Dónde vive hoy |
|---|---|
| Renovaciones de clientes (tarjetas digitales) | `docs/renovaciones.json` ✅ ya existe |
| Dominio `alijerik.com` | en ningún lado — **falta la fecha de renovación** |
| Otros dominios y servicios propios de JC | en ningún lado |
| Certificados, tokens y llaves con vencimiento | ver [[project-inventario-dependencias]] |

**Nota importante:** esto se solapa con la idea vieja del *inventario de dependencias*
(servicios y deps con alarmas de deprecación y expiración), que ya estaba diferida.
**Son el mismo problema.** Cuando se retome, resolver los dos de una vez en vez de
construir dos alarmas distintas.

**Camino técnico probable:** el canal de WhatsApp ya existe y es de la casa — Eficore
manda plantillas por la WhatsApp Business Platform. Un cron que corra
`renovaciones.mjs`, y cuando algo entre en la ventana de 30 días, dispare una plantilla
al número de JC más un correo. No hace falta servicio de terceros.

**Por qué no se hizo ahora:** el registro tiene **un** cliente. Construir la cañería de
avisos para un solo registro es adelantar infraestructura a la demanda. Con 5 o 6
entradas ya duele lo suficiente para justificarlo.

---

## 2. ✅ RESUELTO (mismo día) — El contenido de la portada nacía invisible

**Detectado y arreglado el 2026-07-27.** Los tres paneles bajo el hero — 38 elementos
con texto — nacían en `opacity:0` por el `immediateRender` de `gsap.from`+ScrollTrigger.
JC aprobó tocarlo el mismo día ("hacemos el hero hoy mismo"): ahora es `fromTo` con piso
`.3`, y `[data-reveal]` en CSS también arranca en `.3`. Medido después: 0 elementos
ocultos. La trampa quedó documentada en `LENGUAJE-VISUAL.md` y en `STATUS.md`.

---

## 3. Susurro "Tarjeta por Alijerik" en la tarjeta de Arias Design

**Diferido por JC el 2026-07-27 — NO ejecutar sin su decisión explícita.**

La idea: un pie discreto *"Tarjeta por Alijerik"* enlazando a `/tarjetas/`, para que
cada escaneo de la tarjeta de Trini descubra que el servicio se vende (mismo circuito
que el pie de `/jc`). La condición que no cambia: **fue un regalo — el branding
retroactivo se le pregunta a ella primero, no se retrofitea.** Para clientes nuevos que
pagan, la regla es la inversa: la marca va declarada desde la cotización y quitarla se
cobra (+$60).

---

## 5. Mención de Tech Provider en la raíz `alijerik.com` — diferida por JC (2-ago)

JC lo pidió el 2-ago mientras se construía la banda de `/eficore/` y **él mismo lo difirió
esa madrugada** ("queda para después"). Al hacerlo:

- **Claim en TEXTO, sin logo** — la regla del §0e aplica igual en la raíz (no hay badge
  que poner; el logo de Meta requiere aprobación).
- La raíz tiene hero cósmico propio → la mención va en las **secciones de contenido bajo
  el hero**, con la fórmula (misma regla de alcance que `/eficore/`).
- El registro visual de la raíz es otro (cósmico/terminal, no cappuccino): no copiar la
  banda de Eficore — reescribirla en el lenguaje de la raíz.

## 4. Menor — enlazar `/tarjetas/` desde el pie de `/eficore/`

Hoy `/tarjetas/` se enlaza desde la portada y desde `/jc/`. Un enlace más desde el pie
de `/eficore/` no sobra, pero tampoco es urgente: la portada ya la hace descubrible.

---

## 6. ⏰ Subir `alijerik.com` a DMARC `quarantine` — diferido a propósito el 17-sep-2026

**Decidido, no construido, y con fecha.** La decisión completa vive en el
[ADR 0005](adr/0005-dmarc-raiz-en-none-hasta-censo-de-remitentes.md) y el estado técnico
verificado en [`DMARC.md`](DMARC.md). Acá queda solo lo que hay que hacer.

Hoy `alijerik.com` está en `p=none`: DMARC observa y no protege. **Cualquiera puede mandar
correo diciendo ser `@alijerik.com` y llega al buzón.** Y el arreglo es un solo registro
TXT en Cloudflare — cinco minutos de trabajo.

🔴 **Y aun así no se toca todavía, porque el prerrequisito manda:** el raíz es el dominio
del correo comercial (`contacto@`, cotizaciones, formularios, avisos de Eficore). Si un
remitente legítimo no está cubierto por el SPF o el DKIM, `quarantine` lo manda a spam
**sin error visible**. No se ve un fallo: se ven correos que nunca llegaron, y se descubre
semanas después por un cliente que dice que nunca recibió nada.

### ⏰ Disparador: 8 de octubre de 2026

Tres semanas de reportes en `p=none`, que **son** el censo de remitentes. No hay que
construir nada: el censo ya está corriendo solo.

| Paso | Qué | Bloquea al siguiente |
|---|---|---|
| 1 | Buscar en `contacto@alijerik.com` los reportes con asunto `Report domain: alijerik.com` (el raíz, **NO** `mfa.`) | Si no hay ninguno, el censo no arrancó: averiguar por qué antes de seguir |
| 2 | Abrir los XML y listar todo remitente con `header_from = alijerik.com` (comandos en [`DMARC.md` §5](DMARC.md)) | — |
| 3 | Poner un agregador gratis en el `rua=`, junto al buzón propio ([`DMARC.md` §7](DMARC.md)) | Sin esto el volumen del raíz no se lee a mano |
| 4 | Subir a `quarantine` **solo si** todo remitente del censo está identificado y pasando | Un solo remitente propio en `fail` bloquea el cambio: se arregla (SPF o DKIM), no se ignora |

**Reversa:** volver el TXT a `v=DMARC1; p=none; rua=...`, efecto en minutos según el TTL.
⚠️ Pero la reversa **no recupera los correos que ya se cuarentenaron** — por eso el orden
de los pasos 2 y 4 no es negociable.

### Lo que NO entra en este ítem

`mfa.alijerik.com` está **cerrado y verificado**: pasa 100 % contra Microsoft y Google
(Resend sobre Amazon SES, DKIM y SPF alineados). **No tocarlo.** Y los endurecimientos
menores del raíz (`~all` → `-all`, `sp=` explícito, `v=spf1 -all` en `mfa`) están
evaluados y descartados por ahora en la tabla de [`DMARC.md` §4](DMARC.md) — no volver a
abrirlos sin leer esa tabla primero.

---

## 7. Pendientes del rediseño de diciembre de 2026

Salieron del cambio de [`adr/0006`](adr/0006-el-horizonte-y-el-tacto.md). Los tres pendientes técnicos
de noviembre quedaron resueltos ahí: la imagen para compartir, el contraste del encabezado de
`/eficore/` y el texto de 11 px de la portada.

- **La mensualidad y la tarifa de Meta.** Desde el 1 de octubre de 2026 Meta cobra también las
  respuestas del equipo. La página lo dice junto a los precios; falta que JC decida si el $39 lleva
  al lado «más la tarifa de Meta».
- **Archivos publicados que ninguna página usa:** `eficore-demo.mp4`, `eficore-demo-poster.jpg` y las
  seis `eficore-shot-*.jpg`. Las seis son las del punto 0: si se borran, ese punto se cierra.
- **Cabeceras de seguridad.** `alijerik.com` no manda `Content-Security-Policy`,
  `Strict-Transport-Security` ni protección contra marcos ajenos. Sin recursos de terceros la política
  es corta y cabe en `public/_headers`. Al ponerla se comprueba que los rastreadores de Meta sigan
  recibiendo 200.
- **Al publicar, enviar las direcciones a Google Search Console** (CLAUDE.md, sección 3). Las rutas no
  cambian: es solo para que Google vuelva a leerlas pronto. Lo hace JC.
