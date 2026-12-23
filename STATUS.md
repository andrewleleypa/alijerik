# ALIJERIK — Estado del proyecto

> Handoff para retomar. Sesión 1 cerrada por límite de tokens. Continuamos mañana.

## ⚠️ LEER PRIMERO (actualizado 2026-07-14)

- **Hosting REAL: Cloudflare Pages conectado a este repo — push a `main` = deploy automático
  a `alijerik.com`.** Toda mención a "deploy a Railway" más abajo en este archivo quedó
  OBSOLETA (era el plan viejo; se decidió Pages y se desplegó 2026-06-28+).
- **Las páginas legales de este sitio son un requisito VIVO del App Review de Meta** para la
  app "Eficore" (App ID 1478069710303881). URLs registradas en Meta → Configuración Básica:
  - `/privacidad/` — política de privacidad
  - `/condiciones/` — condiciones del servicio (agregada 2026-07-14, commit `89551d5`)
  - `/eliminacion-de-datos/` — instrucciones de eliminación de datos
  **Mover, renombrar o romper esas rutas rompe la config de Meta sin que nada truene aquí.**
- **`/jc` es el destino de un QR IMPRESO EN FÍSICO** (tarjetas duras de JC, 2026-07-27+).
  Romper o renombrar esa ruta rompe tarjetas que ya están en manos de gente. Misma regla
  que las URLs de Meta: no se mueve. El QR es estático y apunta directo — no hay redirector
  de por medio que salve un rename.
  Si se rediseña el sitio, preservarlas (o poner redirects y actualizar Meta DESPUÉS del
  review — nunca durante). Detalle: `eficore/docs/INFRAESTRUCTURA.md §7`.

## Qué es
Landing one-page para Alijerik (IT, M365, desarrollo, seguridad — Panamá).
Concepto: tecnología como fuerza natural que **impulsa** la dirección del cliente.
Hero = agujero negro cósmico. El resto de secciones aparecen al scrollear.

## Stack
Three.js (solo la portada) + Vite, sin más dependencias. La física de partículas corre en GPU (shaders).
Las demás páginas son HTML y CSS; `/eficore/` suma dos módulos chicos para la bandeja y el precio.

## Cómo correr
```bash
npm install
npm run dev      # http://localhost:5173
npm run build    # dist/
```
Verificación visual/perf (GPU real, requiere dev server arriba):
```bash
node shot.mjs       # captura  (URL=, OUT=, WAIT= por env)
node measure.mjs    # FPS real + renderer
node closeup.mjs    # zoom del headline
```

## ✅ HECHO — Hero (sección 1) completo
- Agujero negro: disco de acreción (shader fbm), núcleo oscuro, ~18k partículas espiralando (física en vertex shader), bloom, respiración, parallax de mouse, burst al scrollear.
- Fondo profundo: nebulosas de polvo cósmico (shader fbm, 3, color/posición aleatorios por carga), estrellas con parpadeo orgánico, estrellas fugaces.
- Fallback **lite** automático (red 2g / prefers-reduced-motion / watchdog 3s → gradientes CSS).
- Detección de presupuesto de partículas por `deviceMemory`.

## 🔒 Decisiones cerradas (no re-litigar)
- **Wordmark ALIJERIK**: fuente **Orbitron 900**. Tratamiento **gradiente cósmico** (blanco→cian) — idea de Erika, se ve cohesivo con las nebulosas. *(Pendiente confirmación final de JC/Erika mañana, pero aplicado.)*
- **Headline**: `TU VISIÓN NOS IMPULSA / A NUEVAS FRONTERAS` en **blanco sólido**. Wording elegido por JC: la visión del cliente es el impulso a nuevas fronteras (NO "somos una tormenta contra ti" — eso sonaba adversarial).
- **Nebulosas**: les encantan. **NO tocar** por ahora (ni para optimizar) sin avisar.
- Logo PNG coral (`public/logo.png`) es placeholder, intercambiable. La marca/logo definitivo se trabaja aparte (no se cierra con IA raster).

## ⏳ PENDIENTE — próxima sesión
1. **Manifiesto (sección 2)** — siguiente a construir. Copy en `alijerik-blueprint.md`.
2. Luego: Servicios → WhiteShield → Contacto → Footer (todas en el mismo one-page).
3. **Perf**: FPS midió 60 en frío y bajó a ~43 en mediciones sucesivas → **throttling térmico** de la Intel Iris Xe por testeo repetido, no el código. Pendiente **medir en frío**. Si hace falta, optimizar el shader de nebulosa (fbm caro) — pero JC dijo no tocar nebulosas aún.
4. **Deuda menor**: `dispose()` no libera geometrías/materiales (leak si se desmonta el hero; hoy irrelevante). Mover `puppeteer-core` a `devDependencies`.

## ⭐ 2026-06-28 — Publicar para verificación de Meta (NUEVA prioridad)
El sitio ahora tiene un propósito de negocio urgente: **soporta la verificación de Meta de Alijerik
como Tech Provider** (para Eficore). Meta puede revisar el dominio + que el negocio exista → hay que
**publicar** con info real.

### 🚀 DESPLEGADO Y VIVO (2026-06-28) — `alijerik.com` PÚBLICO en Cloudflare Pages
- **DNS migrado a Cloudflare** (registrar sigue en Namecheap; solo se cambiaron nameservers a
  `denver`/`marge.ns.cloudflare.com`). Se copiaron TODOS los records (eficore CNAME en GRIS, MX
  privateemail, SPF/DKIM `default` y `resend`, DMARC, `_railway-verify`, send.mfa SES). **App de
  Eficore y correo VERIFICADOS intactos** (OTP llega, `eficore.alijerik.com` → 303 login).
- **Web en Cloudflare Pages** (proyecto `alijerik`, repo `andrewleleypa/alijerik`, build
  `npm run build`, output `dist`). Vive en `alijerik.pages.dev` Y en **`alijerik.com`** (apex 200,
  título correcto, `/privacidad/` y `/eliminacion-de-datos/` 200). `www` tardó un poco (522 transitorio).
- Doc completo: `docs/DEPLOY-CLOUDFLARE.md`.
- **PENDIENTE en Meta (JC):** verificación de dominio (meta-tag en `<head>`, placeholder listo) +
  actualizar las URLs legales de la app a `alijerik.com/privacidad` y `/eliminacion-de-datos`.
- Menor: `/noexiste` da 200 (soft-404 de Pages) — afinar con not_found_handling/404 si se quiere.
- Fase 4 (capa 1 de la app): proxiar `eficore` tras CF (naranja) + WAF, antes de la clínica. El origen
  `*.up.railway.app` HOY NO está oculto (eficore en gris) — eso se logra recién en Fase 4.

### ✅ HECHO (sesión 2026-06-28, build verificado `npm run build` OK)
Se construyeron las secciones de contenido bajo el hero, fieles al concepto cósmico/terminal
(NO look de IA genérico): **índices de misión 01/02 + rail de plasma + paneles flotantes con
profundidad estilo Eficore + íconos Phosphor duotone inline**.
- **Hero CTAs arreglados:** `[ CONOCER EFICORE ]`→`#eficore`, `[ CONTACTO ]`→`#contacto`
  (ya NO apuntan a las secciones inexistentes `#servicios`/`#whiteshield`). [index.html]
- **Sección 01 · EFICORE** (`#eficore`): eyebrow "// PRODUCTO · OPERADO POR ALIJERIK", título,
  lead, y **card flotante** (ícono chats-circle + "Eficore" + `eficore.alijerik.com`) que abre
  `https://eficore.alijerik.com` en pestaña nueva.
- **Sección 02 · CONTACTO** (`#contacto`): 3 canales con Phosphor duotone —
  WhatsApp **+507 6926-4937** (`wa.me/50769264937`, CONFIRMADO por JC = el número real de Eficore,
  `phone_number_id=1169340419595588`), correo **contacto@alijerik.com** (`mailto:`),
  y ubicación **PH Torres de Monserrat, Apto 2B, Pueblo Nuevo, Ciudad de Panamá**.
- **Footer:** wordmark ALIJERIK + línea **"Eficore es un producto de Alijerik"** (con glyph) +
  links a **Privacidad** y **Eliminación de datos** (a `eficore.alijerik.com/privacidad` y
  `/eliminacion-de-datos`) + © 2026.
- **Reveals al scrollear** en `main.js` (`initSectionReveals`, `gsap.from` + ScrollTrigger):
  patrón SEGURO — el contenido es visible por defecto en CSS, el JS solo lo anima; si el JS falla
  el contenido NO desaparece (importante: la página la va a revisar Meta).
- Placeholder en `<head>` de index.html: comentario `META DOMAIN VERIFICATION` donde JC pega el
  `<meta name="facebook-domain-verification" ...>` que da Business Manager.
- Íconos Phosphor inline en index.html (whatsapp-logo, envelope-simple, map-pin, arrow-up-right,
  chats-circle), todos duotone, `class="ic"`, `currentColor`. Carpeta `src/icons/` quedó vacía
  (se inlinearon directo en el HTML, no se usó archivo).

### ⏳ SIGUE — al retomar (incl. después de cambiar de cuenta de Claude)
1. ✅ **VERIFICADO EN BROWSER (2026-06-28, headless Chrome, desktop 1440 + móvil 390):** las 2
   secciones + footer se ven bien en ambos, WebGL renderiza (no cae a lite), **0 errores de JS**
   (solo un 404 cosmético, probablemente favicon — agregar uno al desplegar). La card de Eficore
   envuelve bien en móvil. NO se probó manualmente el scroll suave de los anchors con Lenis al hacer
   clic (riesgo abierto): si al clic en los CTAs no baja suave, interceptar y usar `lenis.scrollTo()`.
2. ✅ **Alias `contacto@alijerik.com` y `privacidad@alijerik.com` YA existen** (JC, 2026-06-28).
3. ✅ **PÁGINAS LEGALES PORTADAS AL SITIO (opción B, decidida 2026-06-28):** `/privacidad/` y
   `/eliminacion-de-datos/` ahora son canónicas en alijerik.com (contenido Ley 81 verbatim de
   Eficore `app/main.py`, re-estilizado al tema cósmico). Vite multipágina (`vite.config.js`),
   footer apunta a las locales. **Verificado en local** (`npx serve dist`): todas 200 (con y sin
   slash), /noexiste 404, favicon 200. **JC va a cambiar las URLs en Meta a `alijerik.com/privacidad`
   y `/eliminacion-de-datos`** (decidió actualizarlas en vez de redirect; el redirect desde el
   subdominio queda como cortesía OPCIONAL, no se hizo). Hacerlo ANTES de mandar el App Review.
4. **DEPLOY a Railway (pendiente, NECESITA MANOS DE JC):** el repo ya está deploy-ready —
   `npm run build` → `npm start` (`serve dist -l $PORT`, `serve` ya en deps). Pasos: (a) `railway
   login` (browser, interactivo — Claude no puede) o conectar el repo `andrewleleypa/alijerik` en
   el dashboard de Railway; (b) **DNS del APEX `alijerik.com`** — ⚠️ SNAG REAL: Namecheap NO soporta
   ALIAS/ANAME en el apex; opciones = usar `www.alijerik.com` (CNAME→Railway) + redirect apex→www,
   o mover el DNS a Cloudflare (CNAME flattening; JC ya usa CF para R2). Decidir esto fija la URL
   que va en Meta. (c) verificación de dominio de Meta (meta-tag, placeholder ya en `<head>`).
   NOTA ASESOR: para un sitio estático, Railway corre un contenedor 24/7 (algo desperdiciado);
   Vercel o Cloudflare Pages serían gratis + apex + URLs limpias automáticas. JC eligió Railway por
   consistencia con Eficore — respetado, pero queda anotado.
5. **Plan de JC para cuando vuelva (con correcciones):** probar números para el multitenant (Eficore,
   independiente) + hacer la **verificación del NEGOCIO**. ⚠️ CORRECCIÓN: la verificación de negocio
   NO depende de que la web "propague un par de horas" — eso destraba la **verificación de DOMINIO**
   (meta-tag) y los checks de URL del App Review. La **verificación de negocio** la gatea el
   **registro legal (~15 días)** + documentos que coincidan (Aviso de Operación/RUC). Si el registro
   no está listo, la verificación de negocio se traba aunque la web esté viva.
6. Opcional: swap del logo placeholder `public/logo.png` por el real
   (`OneDrive/Desktop/logo_alijerik.png`). Favicon cósmico propio YA hecho (`public/favicon.svg`).

### Datos LOCKED
- **Dirección oficial (del recibo):** PH Torres de Monserrat, Apto 2B, Pueblo Nuevo, Ciudad de
  Panamá, Panamá.
- **Email:** contacto@alijerik.com (JC lo creará).
- **Teléfono:** **+507 6926-4937** — CONFIRMADO, es el número real/principal que Eficore ya usa
  (cambió el plan viejo del "chip nuevo": se reusa este para sitio + verificación = coincide con
  la WABA registrada en Meta). El de prueba sandbox (+1 555-667-5094) NO se usa.
- **Hosting:** Railway (como Eficore).
- **Logos reales:** `OneDrive/Desktop/logo_alijerik.png` y `logo_alijerik_noslogan.png`.
- Contexto completo del Tech Provider: `eficore/docs/PLAN-tech-provider-onboarding.md` + memoria
  `project-alijerik-meta-techprovider`. Recordatorio: la página es necesaria pero NO suficiente —
  la verificación de negocio la gatea el registro legal (~15 días) + docs que coincidan.

## Mapa de archivos
- `index.html` — markup del hero
- `src/main.js` — bootstrap, lite, GSAP reveals, Lenis, scroll→burst
- `src/hero/Hero.js` — escena Three.js (disco, partículas, nebulosas, estrellas, fugaces, bloom, parallax)
- `src/hero/shaders.js` — GLSL (disco, partículas, estrellas, fugaces, nebulosa)
- `src/styles/main.css` — paleta, layout, tipografía, velos, modo lite
- `fonts.html` / `tormenta.html` — páginas de comparación usadas para decidir (referencia)
- `*.mjs` — herramientas de verificación (puppeteer)

## ⭐ 2026-07-27 — Tarjetas digitales con QR: línea de negocio nueva (sesión completa)

> Rama `feat/tarjetas-qr`, 8 commits, mergeada a `main` al cierre. Escrito para alguien
> que no estuvo aquí. Los caminos falsos están porque ahí es donde se pierde el tiempo
> la segunda vez.

### Qué se construyó y por qué

Producto nuevo para vender desde el sitio: **tarjetas de presentación digitales con QR,
como servicio a medida** (no plataforma self-service). Nace de la tarjeta que se le hizo
a Arias Design; esta vez con estructura de precio corregida — se cobra el **diseño**
(lo escaso), no el hosting (que cuesta $0 en Pages). Precios públicos **corregidos el
28-jul** (ver [`docs/adr/0002-...`](docs/adr/0002-precio-tarjetas-renovacion-plana-y-plastico-incluido.md)):
**$179 · $349 · $599, los tres + $60/año**, con **un plástico PVC por persona diseñado e
impreso incluido** y dominio propio en los tres planes. Lo publicado el 27-jul
($180+$60 · $350+$90 · $600+$180, impresión por cuenta del cliente, Esencial bajo
`alijerik.com`) quedó obsoleto en menos de 24 h. El competidor real es Kolor Media
(cotización, no publica precio), NO Tu Contacto Panamá ($25/año, plantilla) — contra
plantillas de $25 esa pelea se pierde. Análisis completo: `docs/KEYWORDS-TARJETAS.md`.

- **`/tarjetas/`** — página de venta. Fórmula de `docs/LENGUAJE-VISUAL.md` con look
  cósmico de Alijerik (NO cappuccino: eso es Eficore). Motivos = el patrón localizador
  del propio QR. Cero JS, JSON-LD `Service`+`FAQPage`+`BreadcrumbList`.
- **`/jc`** — la tarjeta real de JC. Es el destino del QR impreso Y el demo vivo que
  `/tarjetas/` usa como prueba ("esto no es una maqueta"). Su pie vende: "Esta tarjeta
  es el producto → Quiero una así". Cargo: **Fundador** (decidido por JC — y es literal:
  Ali de Alicia su madrina, Je de Jean, rik de Erika su esposa).
- **QR para imprenta** — `public/alijerik-qr.svg` (+variantes), nivel H, marca al centro
  (~7% del área), URL corta a propósito (`/jc` → versión 3, 29×29 módulos). Generado por
  `scripts/gen-qr.mjs` (estático, sin redirector de terceros que pueda morir).
  **Verificado decodificando de verdad**: `scripts/verificar-qr.mjs`, 15/15 a los px que
  una cámara captura de un QR de 2 cm.
- **Portada reestructurada** — el hero NO se tocó (la secuencia canvas es la excepción
  documentada). Los 3 paneles de abajo tenían la misma silueta (la firma de IA); ahora:
  01 franja a sangre con captura real · 02 bloque asimétrico QR+tarjeta · 03 banda de
  contacto con ícono arriba.
- **`/eficore/` ganó su `<h1>`** (no tenía NINGUNO, siendo prioridad 1.0 del sitemap).
  Sin cambiar un píxel: se promovió el heading de la primera sección de producto y los
  demás h3→h2. El look cappuccino intacto.
- **Renovaciones** — `docs/RENOVACIONES.md` + `renovaciones.json` + alarma ejecutable
  `scripts/renovaciones.mjs`. Arias Design: inicio 2026-07-17, vence 2027-07-17.
  ⚠️ JC: falta el evento de calendario (~17-jun-2027) que dispare correr el script.
- **Firma de correo** — `docs/firma-correo.html`. Sin QR (nadie escanea su propia
  pantalla) y sin imágenes (Outlook/Gmail las bloquean por defecto).

### Caminos falsos de esta sesión (no repetirlos)

1. **El h1 de `/eficore/` casi va al hero** — donde "suena" el título. Pero `.stage-text`
   lleva `opacity:0` revelado por GSAP: habría sido un h1 invisible, peor que ninguno.
   Va en `<main>`. Los 6 "ocultos" que el verificador reporta en `/eficore/` son eso
   mismo y son ESTRUCTURALES: textos `position:fixed` superpuestos que se revelan por
   scrub; mostrarlos a .3 apilaría 4 bloques encima del canvas. No "arreglarlos".
2. **`gsap.from` + ScrollTrigger deja el contenido invisible AL CARGAR** (immediateRender).
   El comentario viejo de `main.js` juraba lo contrario. La portada tenía 38 elementos
   con texto en opacidad efectiva 0. Arreglo: `fromTo` con piso `.3`. Y en CSS,
   `[data-reveal]` también arranca en `.3` — el rescate `.no-anim` solo cubría
   reduced-motion, no un JS caído.
3. **Medir bordes con `getBoundingClientRect()` del elemento da falsos positivos**: la
   caja incluye su propio padding (un pie de foto con padding-left:20 reporta left:0).
   Lo correcto: `Range.selectNodeContents` + su rect. Documentado en LENGUAJE-VISUAL.
4. **El shorthand `padding` que anula `.wrap`** — estaba EN PRODUCCIÓN en las 2 páginas
   AEO (texto pegado al borde en móvil, invisible en desktop por el max-width).
   Trampa #3 de LENGUAJE-VISUAL con su regla longhand.
5. **El primer arreglo del correo desbordado fue el equivocado**: `min-width:0` +
   `overflow-wrap` partía `contacto@alijer/ik.com`. La causa real: el ícono en fila
   robaba ~60px. Arreglo de fondo: ícono ARRIBA en la banda.
6. **Doble marco blanco del QR**: el SVG ya trae zona silenciosa de 4 módulos; el CSS
   le sumaba padding blanco. Se quita el del CSS, JAMÁS el del SVG (se escanea desde
   pantallas y es lo que se imprime).
7. **Dirección**: fuera de `/jc` y del `.vcf` (es un apartamento; la tarjeta se guarda
   en agendas de desconocidos). SE QUEDA en portada, JSON-LD de `/tarjetas/` y las 3
   legales — contra eso verifica Meta. Ojo: al quitarla hubo que RE-CAPTURAR
   `tarjeta-jc-movil.jpg` y corregir width/height declarados (780×1794→780×1688).
8. **PowerShell bloquea `npx`** (ExecutionPolicy). Usar Git Bash, o
   `node node_modules\vite\bin\vite.js`, o `Set-ExecutionPolicy -Scope CurrentUser
   RemoteSigned` (decisión de JC, afloja un control).

### Cómo verificar (todo reproducible)

```bash
npm run build && npx vite preview --port 4318 --strictPort
node scripts/verificar-rutas.mjs   # 9 rutas × 2 anchos: desborde, h1, opacidad EFECTIVA
node scripts/verificar-qr.mjs      # decodifica los 3 SVG a 5 tamaños (15/15)
node scripts/renovaciones.mjs      # a quién hay que cobrarle
node scripts/capturar-tarjeta.mjs  # re-captura /jc para /tarjetas/ (dev server 4319)
```

### Lo que NO se hizo (deliberado)

- **Plataforma SaaS self-service**: diferida CON número — a $60/año se necesitan 400
  clientes para el MRR que 51 de Eficore dan. Disparador para reconsiderar: **10
  tarjetas vendidas en un trimestre**.
- **Avisos de renovación a WhatsApp/correo**: `docs/BACKLOG.md §1` — es el MISMO
  problema que el inventario de dependencias; resolverlos juntos.
- **Susurro "Tarjeta por Alijerik" en la tarjeta de Arias**: diferido por JC (27-jul).
  No ejecutar sin su decisión — fue un regalo, el branding retroactivo se pregunta.
- **Impresión física de prueba**: pendiente de JC — imprimir UNA y escanearla con 3
  teléfonos antes de mandar el lote.
- **Search Console/Bing**: JC envía `/tarjetas/` y `/jc` tras el deploy.
- Enlace a `/tarjetas/` desde el pie de `/eficore/` (menor, BACKLOG §3).

## ⭐ 2026-07-28 — Tarjetas QR: el precio y los copys que JC corrigió al día siguiente

> Rama `feat/tarjetas-precios-y-copys`, 3 commits, mergeada a `main`. Escrito para quien
> no estuvo. Lo valioso de esta sesión no es el código: es **por qué el esquema de precios
> publicado el 27-jul estaba mal**, y eso vive en
> [`docs/adr/0002`](docs/adr/0002-precio-tarjetas-renovacion-plana-y-plastico-incluido.md).
> Aquí va la narrativa; el ADR tiene el detalle.

### Qué pasó

JC leyó la página **ya publicada** y encontró dos cosas. Al desarmarlas salieron siete.
Las cinco que él no pidió salieron de tirar del hilo de las dos que sí.

**Lo que JC reportó:**

1. El `<h2>` decía *"La tarjeta **de arriba** está en línea ahora mismo"* — cierto en
   móvil, **falso en desktop**, donde la captura queda a la izquierda. Regla nueva y
   permanente: [`feedback-copy-sin-posicion`] — el copy nunca ubica un elemento por su
   posición en pantalla, porque el responsive reordena y el texto no.
2. El esquema de precios estaba mal: la renovación debe ser **$60 siempre** (es un solo
   dominio), el pago único debe **incluir el plástico impreso**, y el plástico **hay que
   diseñarlo**.

**Lo que salió al tirar del hilo:**

3. El plan Esencial anunciaba *"Dirección en alijerik.com"*, que **la regla dura del
   27-jul prohíbe** (`tarjetas-clientes/CLAUDE.md` §1). Se estaba vendiendo en producción
   algo que la operación no iba a entregar.
4. La respuesta de JC sobre el dominio **cerró el escenario 3 que estaba ⚠️ SIN RESOLVER**
   en ese mismo archivo: ganó *subir el piso* (todos los planes con dominio propio), no
   comprar un dominio neutro del producto.
5. El `<h2>` de precios decía *"Se cobra el diseño, no el alojamiento"* mientras el párrafo
   de abajo cobraba $60 al año de alojamiento. **Un titular mío contradiciendo mi propio
   cuerpo de texto.**
6. *"Más de 5 personas: cotización"* vivía como último bullet del plan Equipo. **JC lo
   encontró de casualidad buscándolo él mismo** — el ticket más alto de la página, dentro
   de una lista de chulitos.
7. Toda la página mandaba al cliente a buscar imprenta. Sin sentido con el plástico
   incluido.

### Los caminos falsos (aquí es donde se pierde el tiempo la segunda vez)

- **Yo asumí que "incluir la impresión" significaba una TANDA.** Pregunté si 100 o 50 por
  persona, y levanté una objeción de margen sobre eso ($60–120 de PVC comiéndose un pago
  único de $180). **La pregunta estaba mal planteada.** JC: *"es una sola de plástico por
  persona, porque de esa los clientes escanean el QR y así no tienes que tener tarjetitas
  entregables sino que ya vives en el celular de la persona"*. Con una unidad, la objeción
  de margen se cae sola. **Lección: cuando una respuesta reencuadra el producto, el error
  no estaba en el número sino en la pregunta.**
- **Propuse escalar la renovación $60/$90/$180 porque es lo que hacen los SaaS.** Aquí no
  escala nada: un servicio de Railway, un dominio por plan, también en Equipo.
- **Propuse cobrar $25 por cambio adicional.** JC eligió la alternativa correcta: la
  frontera va entre **datos y diseño**, no entre uno y tres cambios. Cobrar por cambiar un
  teléfono contradice la promesa central de la página, y cuesta ~10 minutos de trabajo.
- **Escribí `+ $60 al año` en las tarjetas de precio.** Obliga al lector a sumar. JC:
  *"¿no va mejor decirle que la renovación el próximo año solo son 60?"*. Regla: **el cargo
  recurrente se dice cuándo llega y cuánto es, no como operando.**
- **Puse "más de 5 personas" como viñeta.** Regla: ***"esto se cotiza" nunca es una
  viñeta*** — es la salida del embudo del cliente con más presupuesto y necesita su propio
  bloque. Ahora es la banda `.mas5`, que rompe a propósito la métrica de tres columnas.

### Trampas del entorno y del CSS (documentadas porque ya costaron)

- **`vite preview` escucha en `localhost` (::1), NO en `127.0.0.1`.** Un puppeteer apuntado
  a `127.0.0.1:4318` revienta con `ERR_CONNECTION_REFUSED` aunque el servidor esté vivo.
  Usar `localhost`.
- **Un script de puppeteer en el scratchpad no resuelve `puppeteer-core`**: la resolución
  de módulos es relativa al archivo. Copiarlo al raíz del repo, correrlo y borrarlo.
- **`.plan__anual` necesita `min-height` de dos renglones.** El plan Equipo lleva *", todo
  el equipo"* y envuelve; sin el `min-height`, su lista de chulitos arranca un renglón más
  abajo que las otras dos y la rejilla se ve chueca.
- **Las capturas por elemento salen con la barra `sticky` encima.** Es artefacto del
  recorte, no un bug de la página. No perseguirlo.

### Cómo verificar (reproducible)

```bash
npm run build && npx vite preview --port 4318 --strictPort   # OJO: abrir por localhost
node scripts/verificar-rutas.mjs   # las 9 rutas × 2 anchos deben salir con OCULTOS 0 y exit 0.
                                   # La columna COREO (12 en /eficore/) es la coreografía del
                                   # hero, exenta a propósito y explicada en el propio script.
grep -n '\$180\|\$350\|\$600\|\$90 al\|Dirección en alijerik\|listo para imprenta' tarjetas/index.html
# Solo debe salir el rango "$20 y $350" de la sección contra el papel (ancla de mercado).
```

Y en el JSON-LD: las 3 `Offer` en 179/349/599, y el `FAQPage` con **9** preguntas — las
mismas 9 que hay en `<summary>` del DOM.

### Lo que NO se hizo

- 🔴 **Cotizar la impresión de PVC.** La página ya promete *"diseñada e impresa por
  nosotros"* en producción y **no hay proveedor elegido**. Antes de cerrar la primera
  venta: cotizar **por unidad** (ojo con el mínimo de pedido), fijar tiempo de entrega e
  imprimir una de prueba para escanearla con tres teléfonos.
- **El hallazgo de `/eficore/` resultó ser un falso positivo, y se cerró en el verificador,
  no en la página.** `verificar-rutas.mjs` marcaba 6 elementos con opacidad efectiva 0: son
  los cuatro bloques `.stage-text` del hero, que aparecen y se van con el scroll
  (`src/eficore/main.js` los mueve entre `in`/`out`). Antes de tocar nada se comprobó lo
  único que importa: **el mensaje de cada beat ya está publicado como contenido visible más
  abajo** — `<h1>` *"Una bandeja que tu equipo de verdad puede compartir"*, `<h2>` *"Orden,
  responsables y visibilidad"*, *"Una sola bandeja"* y el bloque de supervisión. Un
  rastreador sin JS **no pierde ninguna idea**.

  El dato que decide el arreglo: **el verificador corre CON JavaScript**, así que gatear el
  `opacity:0` con una clase `js` en `<html>` no lo habría limpiado. Lo único que lo ponía en
  verde de verdad era romper la animación — que `CLAUDE.md` §1 declara la excepción del
  sitio. Así que la exención vive en el verificador, **estrecha y con condición escrita**:
  solo `.stage-text`, contada aparte en la columna `COREO` y **siempre impresa** (un límite
  que no se ve se lee como "aquí no había nada"). Si algún día se mete en un `.stage-text`
  una idea que no esté publicada en el cuerpo, la exención deja de aplicar.
- **No se cambió el precio heredado de Arias Design** ($60/año, que ahora coincide con la
  lista). Sí quedó anotado en `docs/RENOVACIONES.md` que ella no recibió plástico.
- **No se subió el rango "$20 a $350"** de la sección contra el papel: sigue siendo el
  ancla de precio verificada en `docs/KEYWORDS-TARJETAS.md`. Lo que cambió es la frase que
  va después de citarlo — el contraste ahora es **una tarjeta contra una tanda**.

## ⭐ 2026-08-01 — El medidor de contraste mintió, y de los 8 fallos uno no existía

**Sesión de tres frentes: pases de wallet, contraste, y la tarjeta del Dr. Inostroza (esa
vive en el repo `tarjetas-clientes`, ver su `docs/BITACORA.md`).** Acá va lo de Alijerik.

### El hallazgo que vale la sesión

**De los 8 fallos de contraste que `docs/BACKLOG.md §0a` daba por pendientes, uno NUNCA
EXISTIÓ.** `/formula-antislop/` no tiene ningún fallo: 49 tratamientos medidos, 0 fallan.
El `text «LA MISMA FORMA CUATRO VECES»` da **6.44:1**, no 2.66:1.

**La causa:** un `<text>` de SVG no se pinta con `color`, se pinta con `fill`. El medidor
le leía `color` —que devolvía `--espuma`, el color heredado de la página— y al esconder la
tinta tampoco tocaba `fill`, así que **el texto seguía visible y se muestreaba a sí mismo
como fondo**. El 2.66 que reportó es exactamente la razón entre `--espuma` y `--arena`:
midió **dos colores de texto entre sí**.

Que el número coincidiera con la escalera real entre esos dos niveles es lo que lo hacía
creíble. Por eso llegó al BACKLOG documentado como defecto a corregir, con dos decimales.

Arreglado en la **fuente única** `jean-config/skills/formula-antislop/scripts/` y copiado a
`~/.claude/skills/`. 🔴 **El espejo público de GitHub sigue desactualizado**, como ya estaba.

### ✅ Segundo punto ciego — CERRADO con un medidor nuevo, y reveló algo peor

**El medidor general no puede muestrear el fondo de un `position:fixed` en captura
`fullPage`.** Todo el texto del hero de `/eficore/` vive en `.stage-text{position:fixed}`
sobre un canvas que anima GSAP por scroll.

**Cómo se cazó, que es la parte reutilizable:** se reforzó el velo de `#t4` dos veces y **el
fondo muestreado no se movió ni un dígito** (`#856b54` en las tres corridas), mientras que el
cambio de tinta sí se reflejó al instante. Estaba leyendo el canvas, no el velo.

> **Se cazó porque un cambio NO movió un número que tenía que moverse.** Técnica
> reutilizable: para saber si un instrumento ve algo, cambiá ese algo y mirá si reacciona.

**Solución: `scripts/medir-hero.mjs`.** Scrollea hasta el frame donde la timeline de GSAP
pone visible el bloque (forzar la opacidad a mano no sirve, la timeline lo pisa al frame
siguiente), captura de **viewport** en vez de `fullPage`, y recién ahí esconde la tinta para
leer el píxel real **con el velo puesto**. Trae autoprueba.

**Lo que reveló: el problema era PEOR de lo documentado.** Fallaban **tres de cuatro**,
incluido el wordmark de 96 px que nadie había mirado nunca:

| texto | antes | ahora |
|---|---|---|
| `EFICORE` 96px/800 | **2.35:1** ✗ (min 3) | **4.08:1** ✓ |
| `div.sub` | **1.80:1** ✗ | **8.29:1** ✓ |
| `a.cta` | 4.77:1 ✓ | 4.77:1 ✓ |
| `a.cta--precios` | **3.32:1** ✗ | **6.04:1** ✓ |

**Los otros tres números que el BACKLOG listaba para `/eficore/`** (`small`, `p`, `time`)
son de **otros bloques** del hero: se miden con `node scripts/medir-hero.mjs t1` (y `t2`,
`t3`). **Siguen sin verificar** — es el pendiente que queda de este tema.

**Dos trampas del `radial-gradient` que costaron tres iteraciones**, y valen para cualquier
velo sobre foto:
1. `closest-side` en una caja **ancha y baja** calcula el radio contra el lado **corto**: el
   velo era un círculo vertical diminuto que moría antes del subtítulo.
2. Si la elipse se pasa del borde, el `border-radius` la **recorta con alfa alta** y aparece
   un rectángulo visible flotando sobre la foto. **Eso se vio en la captura, no en los
   números** — los números ya pasaban.

**Tensión que quedó sin resolver, a propósito:** el wordmark va alto en la caja, así que el
velo tiene que estirarse hacia arriba para taparlo, y eso es lo que lo hace tocar el borde
superior. La versión simétrica que no toca ningún borde deja `EFICORE` en 2.55:1. **Se
eligió la legibilidad**; queda una línea horizontal tenue arriba. Si algún día molesta, la
salida **no** es bajar el velo: es mover el wordmark al centro del bloque.

### Caminos falsos de esta sesión

1. **Dije que había 4 commits sin promover y que `/formula-antislop/` vivía solo en el
   disco. FALSO.** `main` local estaba 4 commits desactualizado y leí eso como "sin
   promover"; `origin/main` ya tenía todo en producción. **Antes de avisar que falta
   promover algo: `git fetch`, y comparar contra `origin/main`, no contra `main`.**
2. **Se intentó arreglar el `.sub` del hero afinando el velo.** Dos iteraciones, cero
   efecto medible — porque el instrumento estaba ciego (arriba). Se paró a tiempo.
3. **`git add -A` en esta rama se llevó `scripts/wallet/salida/`** (artefactos generados):
   el `.gitignore` con esa regla vive en la rama `feat/tarjetas-wallet`. Se corrigió con
   `git rm --cached` + amend. **Un `.gitignore` es por rama, no por repo.**

### ✅ DESPLEGADO A PRODUCCIÓN — `cd40e4e`

JC vio el hero corriendo, lo comparó contra producción y aprobó. Mergeado a `main` y
**verificado POR CONTENIDO** en `alijerik.com` (no por código 200 — Pages tiene soft-404):
el velo nuevo y `--leche` vivos, `/formula-antislop/` sirviendo contenido real, y las tres
URLs legales de Meta respondiendo.

Verificado **antes** del merge, como pide el `CLAUDE.md`: `npm run build` OK, las 10 rutas
sin desborde ni contenido oculto y con un solo `<h1>`, contraste medido en 6 páginas. Los 2
fallos que quedan (`/` 3.41 y `/jc/` 4.38) son **preexistentes**, sobre gradiente, y ya
estaban documentados — no son regresiones.

### Rama `feat/tarjetas-wallet` — la tarjeta de JC en Apple Wallet y Google Wallet

Generadores parametrizados por persona (`scripts/wallet/tarjetas.json` es la fuente única).
Todo corre y está verificado **sin cuentas de nada**; los dos generadores construyen el pase
completo y salen con código 1 diciendo **SIN FIRMAR** en vez de reportar un éxito falso.

- **Apple cuesta 99 USD/año y no hay alternativa gratis.** Eso suma **dos** renovaciones
  (membresía y certificado, que vencen aparte) y ya están en `docs/renovaciones.json` con
  `inicio: null` a propósito, para que la alarma las grite en cada corrida.
- Firma de Google **probada con llave desechable y verificada** con la pública; firma de
  Apple **PKCS#7 generada y `Verification successful`** contra el manifest.
- **Una autoprueba cazó un error real que NO era el que parecía:** la del escritor ZIP
  comparaba texto contra la salida de PowerShell, que entrega el codepage ANSI mientras node
  lo lee como UTF-8. Los acentos volvían rotos y la prueba **acusaba al escritor de ZIP, que
  estaba perfecto**. Ahora compara SHA256, que es ASCII y no depende de la consola.
- `/jc/index.html` **no se tocó**: es producción y el destino del QR ya impreso. Los botones
  entran cuando existan enlaces reales.

Pasos de cuentas: `scripts/wallet/README.md`.

## ⭐ 2026-08-02 — `/tarjetas/` vende WALLET: muere el PVC y entra el pricing v3 (sesión de la noche del 1-ago)

**La página está EN PRODUCCIÓN con la promesa nueva** (merge `ed18a7f` a `main`): la tarjeta
vive en el wallet del teléfono —Google Wallet y Apple Wallet—, escalera por asientos
(base $179 · +$49/+$35/+$19 por tramos acumulativos · anual $60/$120 · rediseño $99 al
renovar) y el JSON-LD entero reescrito (4 ofertas, 11 FAQ). Decisión y razonamiento:
[ADR 0003](docs/adr/0003-wallet-en-vez-de-pvc-y-pricing-por-asientos.md). Lo que queda
vivo: [BACKLOG §0d](docs/BACKLOG.md).

**La misma noche, ANTES de tocar la página, el pipeline de Google se probó de verdad:**
issuer "Alijerik" (`3388000000023167086`) con andrewleley@gmail.com, pase generado por
`tarjetas-clientes/scripts/wallet-pass.mjs` (fat JWT), guardado en el Android de JC, y
**otro teléfono escaneó el QR desde la pantalla del pase** y cayó en `/jc`. La lección del
PVC al derecho: probar antes de prometer.

**El override que hay que decir en voz alta:** el ADR 0003 ponía como prerequisito de
publicación sacar el issuer del modo demo y tener Apple pagado. **JC decidió publicar antes
de las dos cosas, como decisión de mercado, dos veces y con el riesgo enfrente.** Mitigación:
el ciclo de venta es más largo que los dos relojes — el correo de Google (revisar el 5-ago)
y la inscripción de Apple (**ESTA SEMANA**, la página ya lo promete).

**Caminos falsos y hallazgos de la sesión:**
1. **Los tramos confundieron al propio JC** ("¿qué más estamos cobrando?"): leyó los totales
   como si todas las personas pagaran la tarifa del tramo del tamaño del equipo. No era un
   error de precio, era de comunicación → la página ahora trae la cuenta HECHA
   ($179 + 4×$49 + 5×$35 = $550) y la regla dicha ("los tramos se suman"). Si descuadra al
   dueño, descuadra al visitante.
2. **Duplicamos infraestructura sin saberlo.** La sesión de la MAÑANA del 1-ago (sección de
   arriba) dejó en la rama `feat/tarjetas-wallet` generadores parametrizados
   (`tarjetas.json`, `.pkpass` con ZIP propio, íconos); la sesión de la noche construyó
   `wallet-pass.mjs` en `tarjetas-clientes` sin verlo. **La memoria entre sesiones se
   actualiza al cerrar — dos sesiones el mismo día no se ven entre sí. `git branch -a` antes
   de construir infra nueva.** Queda pendiente reconciliar los dos pipelines (§0d).
3. **El estudio de mercado wallet respaldó el pricing** en vez de tumbarlo: Blinq/HiHello
   cobran ~$600/AÑO por 10 personas, Popl $480/año; nosotros $610 EN DOS AÑOS. El dato entró
   a la FAQ de renovación (sin nombres, la regla de siempre) y a
   [KEYWORDS-TARJETAS.md §2-ago](docs/KEYWORDS-TARJETAS.md).

Pendiente de captura: cuando Google apruebe y muera el "[TEST ONLY]", foto del pase real en
el teléfono para la franja de prueba real de la página (movimiento 2 de la fórmula).

## ⭐ 2026-08-02 — `/eficore/` cobra el arranque y anuncia Tech Provider (sesión de la madrugada)

**De dónde salió:** JC notó que la página no cobraba el onboarding manual ("otros cobran
entre $200 y $300, dijimos $150 — mejor $159") y quería anunciar el estatus de Tech
Provider como argumento de venta. En el camino se sumaron Instagram/Messenger y un badge
que terminó no existiendo. Decisiones y alternativas en el
[ADR 0004](docs/adr/0004-arranque-dos-puertas-y-tech-provider-en-texto.md); aquí la narrativa.

**Lo publicado** (merge fast-forward `1492ab0` → `7d4d43a`):
- Bloque "El arranque, una sola vez" en `#precios`: $159 llave en mano / $0 si el cliente
  tramita / $99 por número posterior. Contenedor delineado partido en dos puertas —
  a propósito no es una tercera tarjeta.
- Banda `#techprovider` a sangre completa (única sección con fondo propio; motivo del
  grano de café, primera vez en esta página): claim en texto, tres hechos, píldoras
  WhatsApp/Messenger/Instagram con Phosphor (paths tomados de `_canal.html` de Eficore,
  que ya había decidido no usar los logos oficiales). Mención de IG/Messenger también en
  la tarjeta "Una sola bandeja". Meta description ahora nombra Tech Provider (146 chars).

**Los caminos falsos, que son la mitad del valor de esta bitácora:**
1. **El PNG "Meta Tech Provider" de Downloads.** JC lo trajo como logo a publicar; era
   bajado de internet. La investigación en fuentes oficiales (misma madrugada, páginas
   re-verificadas en vivo) mostró que **Meta no emite badge alguno para Tech Providers**
   — el PNG era apócrifo por definición. El único badge real es Meta Business Partner
   nivel Badged, con umbrales a años luz (≥10 clientes activos, ≥2,500 msgs/día). Todo
   en `BACKLOG.md §0e`, que pasó de "conseguir el asset" a "disparador de crecimiento".
2. **La vía gratis que no existía.** El self-onboarding no tiene interfaz aún; publicarla
   como "onbordéate desde Eficore" habría sido falso. La salida: redactarla como lo que
   sí es verdad hoy — "haces el trámite tú, conectamos sin cargo". JC decidió publicar
   ambas vías sin "próximamente" con el riesgo explícito (registrado en el ADR).
3. **La fecha y el conteo de permisos en la banda.** La primera versión decía "aprobó sus
   tres permisos en julio de 2026" — dato verificable, como pide la fórmula. JC lo quitó
   por lenguaje corporativo (ambigüedad deliberada en claims institucionales). Trade-off
   consciente: los números duros los carga `#precios`.
4. **Trampa técnica cazada antes de publicarse:** un motivo con `z-index:-1` dentro de
   una banda CON fondo propio se pinta detrás del fondo y desaparece. La banda necesita
   su propio stacking context (`position:relative;z-index:0`) — quedó comentado en el CSS.

**Verificación:** contraste 6/6 OK, todas las rutas a 1440 y 390 sin desborde ni ocultos,
borde real del texto 20px a 390, capturas de ambas piezas revisadas a ojo en ambos anchos,
producción verificada por contenido tras el merge.

**Pendientes que esta sesión deja o agrava:**
- Mención de Tech Provider en la raíz — **diferida por JC** (`BACKLOG.md §5`).
- 🔴 Las 4 capturas viejas (§0) **pesan más ahora**: la página afirma más cosas sobre
  capturas que no coinciden con el producto.
- El índice de ADRs no tenía la entrada del 0003 (archivo sin indexar) — corregido hoy.

## ✅ EN VIVO — Página de producto Eficore (`alijerik.com/eficore/`)
- Hero: scroll-scrub de metraje real de latte art (176 cuadros, public/eficore-seq/,
  licencia libre ver FUENTE.md) + autoplay en reposo. Hero 01 3D descartado (historial git).
- Secciones: capturas reales (paper+espresso, desktop+cel), 4 features Phosphor duotone,
  video demo 47.7s editado con ffmpeg (pipeline reproducible en video-cards/), CTA WhatsApp.
- APROBADO POR JC y mergeado a main 2026-07-19.
- Ruta nueva `/eficore/` (aditiva — las rutas legales de Meta intactas).
- Preview: push a la rama → Cloudflare Pages genera URL de preview del branch.
- Plan completo acordado en sesión 2026-07-19: 3 actos (elaboración → revelación →
  inmersión estilo Mercury), tiempo real Three.js, pre-render de plan B.


---

## ⭐ 2026-08-05 — El portafolio comercial en PDF, y los tres defectos que solo se vieron mirando

**Rama:** `feat/eficore-capturas-nuevas` (NO mergeada — JC revisa y mergea).
**Repo nuevo:** `~/alijerik-comercial` (privado, aparte de este a propósito).

### De dónde salió

Un laboratorio médico pidió un PDF por medio del tío de JC, que ayuda con la venta.
El encargo real era más ancho: un **portafolio de servicios reutilizable con otros
clientes**, con Eficore y las tarjetas QR al final.

### Qué se construyó

- **`~/alijerik-comercial`** — repo propio, privado. El portafolio es una plantilla HTML
  de 12 hojas tamaño **carta** (no A4: en Panamá se imprime en carta) que se rellena con
  una ficha JSON por cliente y sale en PDF con el Chrome del sistema. Dos banderas apagan
  hojas enteras (`--sin-precios`, `--sin-tarjetas`) y **el índice y los números de sección
  se renumeran solos** — se probó apagando las dos.
- **Por qué repo aparte y no una carpeta de este:** acá un push a `main` despliega a
  producción, y el portafolio lleva precios de negociación. La duplicación de tres JPG es
  costo trivial al lado de publicar una tabla de precios sin querer.
- **Identidad heredada, no reinventada**: paleta cappuccino, Bricolage Grotesque (embebida
  como woff2, no desde Google Fonts) y los motivos de latte art. Los precios y el copy se
  copiaron de lo que ya dice `/eficore/`, para que un prospecto que compare no encuentre
  dos versiones. Detalle en `alijerik-comercial/docs/LENGUAJE-VISUAL-PDF.md`.

### En ESTE repo — dos capturas nuevas y dos defectos preexistentes

JC pasó once capturas nuevas (`~/capturas eficore nuevas`). **Solo dos son publicables**;
las nueve descartadas quedan justificadas una por una en
`alijerik-comercial/activos/capturas/PROCEDENCIA.md`, para que nadie las vuelva a revisar
desde cero. Las dos que entraron:

| Captura | Dónde | Qué argumento prueba |
|---|---|---|
| `eficore-shot-nota-interna.jpg` | `/eficore/`, tras la rejilla de cartas | La nota interna con mención `@`, y que el cliente no la ve |
| `eficore-shot-entrar.jpg` | `/eficore/ley-81/`, junto a «Dónde encaja Eficore» | Que el acceso por rol empieza sin contraseñas compartidas |

Y **dos defectos que ya estaban en producción** (comprobado con control: se midió y se
capturó la misma zona desde `main`, sin los cambios de esta rama):

1. **El último ítem de la lista de `/eficore/ley-81/` se partía en tres columnas.**
   `.lista li` es `display:flex`, así que **cada hijo del `<li>` es un flex item**: el
   texto de antes del enlace, el enlace, y el texto de después quedaban en tres columnas.
   Solo se notaba en el único `<li>` que lleva un `<a>` embebido. Arreglo: envolver ese
   texto en un `<span>`, y una nota en el CSS para que no vuelva a pasar.
2. **A 390px, la sombra del celular caía sobre la primera línea del pie de foto de
   `.shots`** y ahí el contraste bajaba a 4.32:1. El color no era el problema — era qué
   había detrás. Arreglo: el celular sube (`bottom:52px`) y el pie baja (`margin-top:26px`).

### Caminos falsos (aquí es donde se pierde el tiempo la segunda vez)

- **Muestrear píxeles de un JPEG NO sirve para saber si una captura es anterior o
  posterior a un cambio de paleta.** Se escribió el medidor, se corrió sobre la captura
  vieja y la nueva, y dio 80.9 contra 82.7 de luminancia: dos versiones distintas que el
  instrumento no distingue. En texto pequeño con antialiasing y compresión, el píxel más
  oscuro del trazo nunca llega al color declarado en el CSS. **Para saber qué paleta sirve
  un ambiente hay que leerle el CSS** (`curl .../login | grep -- "--muted:#"`). El límite
  quedó escrito en la cabecera de `alijerik-comercial/scripts/muestrear.mjs`.
- **Recortar una captura por CSS (`overflow:hidden`) no recorta nada de verdad**: la
  imagen completa sigue dentro del PDF, pesa igual, y lo que se escondió sigue ahí. Por
  eso el recorte se hace con `scripts/recortar.mjs`, que produce un archivo nuevo.
- El **check** de las listas del PDF se dibujó primero con un `linear-gradient` a 45°
  dentro de un círculo. Se leía como el **símbolo de prohibido**, encima de una lista de
  beneficios. Ninguna medición lo detecta. Ahora es un SVG con el trazo dibujado.

### Cómo verificar (reproducible)

```bash
# Sitio
npm run build && npx vite preview --port 4319 --strictPort
BASE=http://localhost:4319 node scripts/verificar-rutas.mjs          # las 10 rutas, 1440 y 390
BASE=http://localhost:4319 node scripts/medir-borde-texto.mjs /eficore/ /eficore/ley-81/
BASE=http://localhost:4319 ANCHO=390 node "C:/Users/andre/.claude/skills/formula-antislop/scripts/medir-contraste-real.mjs" /eficore/ /eficore/ley-81/
BASE=http://localhost:4319 node scripts/ver-seccion.mjs /eficore/ ".prueba" 1440 mirar.png   # ← script NUEVO: capturar para MIRAR

# Portafolio
cd ~/alijerik-comercial
node scripts/generar.mjs clientes/laboratorio-medico.json
node scripts/medir.mjs salidas/portafolio-alijerik.html --control   # primero el control
node scripts/medir.mjs salidas/portafolio-alijerik.html
node scripts/vista.mjs salidas/portafolio-alijerik.html             # PNG por hoja, para mirarlas
```

**Estado medido de `/eficore/` al cerrar:** 61 tratamientos de texto, **4 fallan** — los
cuatro en el hero, sobre el degradado, y **los cuatro son de `main`**: se comprobó midiendo
la rama y `main` por separado. No se tocaron; el velo del hero está calibrado con
`scripts/medir-hero.mjs` y moverlo es una decisión aparte.
`/eficore/ley-81/`: 36 tratamientos, 0 fallan. Las 10 rutas sin desborde a 1440 y 390.

### Lo que NO se hizo, a propósito

- **No se cerró el §0 del BACKLOG** (las 4 capturas viejas). De las once nuevas ninguna
  reemplaza a `eficore-shot-desktop.jpg` ni a `eficore-shot-cel.jpg`: la única bandeja de
  escritorio nueva trae basura de prueba a la vista (`jasdñlfkajsdf`, un enlace a
  claude.ai) y las dos de móvil son del tenant REAL de Alijerik. Ver §0 actualizado.
- **No se tocó la pestaña «Queue»** del inbox, que sigue en inglés en las capturas. Es
  etiqueta de producto que el personal de Nessalud ya usa: decisión de JC, no un typo.
- **No se mergeó nada a `main`.** La rama queda para que JC la revise.
- **En `/eficore/` no entró la captura de la pantalla de entrada**: la página no tiene una
  sección de identidad o seguridad donde sostenga un argumento, y meterla como quinta
  carta habría engordado la rejilla — justo lo que la fórmula pide evitar. Se puso donde sí
  prueba algo: la página de Ley 81.

---

## Sesión del 23-dic-2026 — las diez páginas sobre el horizonte

**En producción, aprobada por JC.** Para volver a la versión anterior se revierte el merge de
`feat/rediseno-tacto` en `main` y se sube: `git revert -m 1 <merge>`.

Qué cambió y por qué está en [`docs/adr/0006`](docs/adr/0006-el-horizonte-y-el-tacto.md). Lo que
sigue abierto, en `docs/BACKLOG.md` §7.

**Dónde está cada cosa**

- `src/estilos/base.css`: colores por luz, movimiento y piezas comunes. Una hoja más por familia de página.
- `parciales/`: cabecera, pie e íconos; `vite.config.js` los inserta al construir.
- `src/eficore/demo.js` y `precio.js`: la bandeja y la calculadora.

**Dos datos que estaban mal publicados y se corrigieron**

- `/eficore/alternativa-panamena/` decía $150 de implementación; son $159 (ADR 0004).
- `/eficore/` decía que Meta no cobra las respuestas del equipo; desde el 1-oct-2026 las cobra.

**El $39 dice «más la tarifa de Meta»** en las dos páginas que cotizan y en sus datos estructurados.
La tabla comparativa no lo lleva: esa tarifa la pagan todas las plataformas.

**Caminos falsos**

- Un disco luminoso detrás de la palabra ALIJERIK la dejaba ilegible. El aro lo dibuja el polvo.
- `details name="faq"` cierra las demás preguntas al abrir una, y eso antes no pasaba.
- `scripts/medir-borde-texto.mjs` marcaba 0 px en pies que estaban bien: medía la caja del contenedor.
- El medidor de contraste marca «Eficore» en la portada: la caja de la letra pisa el ícono, la tinta no.

**Medido al cerrar, en local y en la vista previa:** 52 comprobaciones de comportamiento y teclado,
diez rutas a 1440 y 390 sin desborde, y ningún enlace, imagen, metadato ni texto legal perdido.

**Después de publicar,** JC apagó el ofuscador de correos de Cloudflare (`docs/DEPLOY-CLOUDFLARE.md`),
envió el mapa del sitio a Search Console y pidió la relectura de `/`, `/eficore/` y
`/eficore/alternativa-panamena/`. En producción, diez de las 52 pruebas marcan un recurso de
terceros: es el medidor de visitas que agrega Cloudflare, no el sitio.
