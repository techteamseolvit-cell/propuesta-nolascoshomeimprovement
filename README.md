# Delaware Creative Hardscaping — Propuesta de rediseño

Sitio estático (HTML + CSS + JS, sin dependencias) con 17 páginas que rediseñan todas las del sitio actual:
`index` · `services` · 8 páginas `service-*` · `service-areas` · 3 páginas `area-*` · `about` · `gallery` · `contact`.

## Ver en local
`python3 -m http.server` y abrir http://localhost:8000 (o doble clic en `index.html`).

## Publicar en GitHub Pages
Settings → Pages → Deploy from a branch → rama `delaware-creative-hardscaping`, carpeta `/ (root)`.

## Estructura
- `assets/css/styles.css`, `assets/js/main.js` — diseño e interacciones (animación mínima: aparición suave al hacer scroll, respeta *reduced motion*).
- `assets/img/` — fotos del sitio original optimizadas (WebP). `assets/fonts/` — Cormorant Garamond + Manrope (alojadas localmente).
- `build.py` + `content.json` — generan las 17 páginas (`python3 build.py`). `tools/parse_content.py` extrae el texto original.

Notas de contenido e imágenes: ver `CONTENT-SOURCE.md`.
