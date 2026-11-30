# Prompts para ChatGPT — imágenes de las páginas principales

Páginas con imagen de cabecera: **About Us**, **Our Work** y **Contact**.
(Home ya tiene su hero. *Services* no necesita imagen: en el menú será solo un desplegable `#`. Las 8 páginas de servicio usan fotos reales de los trabajos.)

## Cómo usarlo en ChatGPT
1. Abre un chat nuevo con generación de imágenes.
2. **Adjunta `assets/img/logo.png`** (logo de Nolasco's) y, si quieres, las fotos de referencia (las de Potros). Pega primero el **Prompt maestro** y luego el prompt de cada página, **una imagen por mensaje**.
3. Pide formato horizontal ancho (16:9). Si te da 3:2, no pasa nada: se recorta.
4. Guarda como `.webp` con **exactamente** estos nombres dentro de `assets/img/generated/`:
   `hero-about.webp` · `hero-work.webp` · `hero-contact.webp`
   El sitio los detecta solo (si existen, reemplazan la foto actual).

## Paleta de marca (sacada del logo + sitio)
| Uso | Color |
|---|---|
| Azul marino profundo (contorno del logo, fondos) | `#051d3e` / `#080828` |
| Azul real del logo | `#285898` |
| Celeste / cian del logo | `#58b8d8` |
| Naranja de acento (botones del sitio) | `#f55b1f` |
| Neutros: negro carbón, acero cepillado, madera oscura, blanco cálido | — |

## Prompt maestro (pégalo primero)
> Create photorealistic, cinematic product-style photographs for the website of **Nolasco's Home Improvement**, a home-improvement and remodeling contractor from Lynn, Massachusetts (painting, carpentry, kitchen & bathroom remodeling, decking & siding, pressure cleaning, windows & doors).
> **Style:** moody, premium, dark and cinematic, like a high-end brand campaign — dark charcoal and deep navy surfaces (stone, brushed steel, dark wood), dramatic soft side-lighting with gentle warm highlights, very shallow depth of field, ultra-sharp details, subtle film grain, 16:9 wide format.
> **Brand colors:** deep navy `#051d3e`, royal blue `#285898`, cyan `#58b8d8`, with small accents of orange `#f55b1f`. Props (tape measure, level, toolbox, mug, clipboard) should be black, navy or steel with **blue/cyan and orange** details — no red.
> **Logo:** use the attached Nolasco's logo (blue paint-roller + "Nolasco's Home Improvement"). Place it small and naturally on 1–2 objects only (tape measure, clipboard, mug, toolbox). Reproduce it exactly as attached, do not invent or alter it. Do NOT use any horse, shield or "Potros" branding — the reference photos are only for lighting, mood and composition.
> **Composition:** the left 45% of the frame must stay calm and dark (empty wall or surface) because website text will sit there; put all the interesting objects on the right side. No people, no faces, no extra text, no watermarks.
> Confirm you understood and wait for the first scene.

## 1) `hero-about.webp` — About Us (la empresa, el equipo, la confianza)
> Scene: a dark, moody workshop-office table at golden dusk. On the right: a rolled set of house blueprints, a navy hard hat, leather work gloves, a vintage wooden folding ruler, and a hardcover black-and-navy portfolio with the attached Nolasco's logo on the cover. Behind them, a blurred wall with a framed license/certificate (unreadable, no text) and a window showing a soft out-of-focus New England street with a blue clapboard house. A small paint roller with royal-blue paint resting on the table with a cyan highlight. Dark charcoal background on the left, calm and empty. Photoreal, cinematic, shallow depth of field, 16:9.

## 2) `hero-work.webp` — Our Work (proyectos, herramientas, obra)
> Scene: dramatic close-up of a contractor's work surface on a job site. On the right: a black heavy-duty toolbox with the attached Nolasco's logo printed on the lid, a blue-and-black tape measure with the logo on its face, a 24-inch spirit level, a hammer, a pencil and a rolled blueprint, all on rough dark stone and weathered wood. Out of focus behind: a half-finished renovated kitchen with exposed wood beams and white cabinets, and a freshly built wooden deck. Cyan and orange highlights on the tools. Dark and calm on the left. Photoreal, cinematic, shallow depth of field, 16:9.

## 3) `hero-contact.webp` — Contact (oficina, atención al cliente)
> Scene: a modern contractor's office desk on dark textured stone, evening light from a window on the right with a blurred leafy view. On the right: an iMac-style monitor showing a clean dark contact form page with the attached Nolasco's logo at the top and fields "Name, Email, Phone, Project Type, Message" plus an orange send button (keep the text minimal and legible), a slim keyboard, a smartphone face-down, a black ceramic mug with the Nolasco's logo, a pen cup with blue and orange pens, a clipboard with a blueprint and paint-color swatches in navy and cyan. Left side: empty dark wall, calm. Photoreal, cinematic, shallow depth of field, 16:9.

## Retoques útiles (si no sale a la primera)
- *"Make the left 45% emptier and darker."*
- *"Replace any red with royal blue / cyan, keep only small orange accents."*
- *"Reduce the logo size and reproduce it exactly as attached."*
- Si el logo sale deformado: genera la escena **sin logo** y pídeme que lo coloque yo encima, o añádelo en Canva.

## Opcional
`cta-band.webp` (franja de llamada a la acción): mismo estilo, escena oscura de una cocina o baño recién remodelado, sin logo. Si no se genera, el sitio usa un fondo azul liso.

### Si prefieres mejorar las fotos reales
Las fotos actuales del sitio son de 600×600 px. Si el cliente tiene los originales (los de Facebook son 1536×2048), reemplaza los de `assets/img/` con las versiones de mayor resolución.
