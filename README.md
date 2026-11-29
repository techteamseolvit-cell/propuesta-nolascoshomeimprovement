# Nolasco's Home Improvement — Propuesta de rediseño

Sitio estático (HTML + CSS + JS, sin dependencias) con 5 páginas:
`index.html` · `about.html` · `services.html` · `our-work.html` · `contact.html` + 8 páginas de servicio (ver `ELEMENTOR-TEMPLATE.md`)

## Ver en local
Abre `index.html` en el navegador (doble clic) o `python3 -m http.server` y entra a http://localhost:8000.

## Publicar en GitHub Pages
1. En GitHub: **Settings → Pages**.
2. *Build and deployment* → Source: **Deploy from a branch**.
3. Branch: `claude/great-franklin-0dqkmd` (o `main` tras hacer merge) · carpeta **/ (root)** → **Save**.
4. En ~1 minuto estará en `https://techteamseolvit-cell.github.io/propuesta-nolascoshomeimprovement/`.

## Estructura
- `assets/css/styles.css`, `assets/js/main.js` — diseño e interacciones.
- `assets/img/` — fotos optimizadas del sitio original + logo.
- `assets/img/generated/` — aquí van las imágenes nuevas de IA (ver `IMAGE-PROMPTS.md`).
- `build.py` — genera las 5 páginas (`python3 build.py`) para mantener header/footer/datos en un solo lugar.

Notas sobre el contenido: ver `CONTENT-SOURCE.md`.
