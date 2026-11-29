# Plantilla de página de servicio → Elementor

Las 8 páginas de servicio (`residential-painting.html`, `commercial-renovations.html`, `carpentry-services.html`,
`kitchen-remodeling.html`, `bathroom-remodeling.html`, `pressure-cleaning.html`, `windows-doors.html`, `decking-siding.html`)
salen de **una sola plantilla** (`service_page()` en `build.py`) y el texto de cada una está en `services_data.py`.

Regla de diseño: **cada bloque = un widget nativo de Elementor + una clase CSS** (Avanzado → Clases CSS).
No hay widgets HTML ni JavaScript propio dentro de la plantilla (el acordeón de FAQ es `<details>`, nativo).
Para duplicar: crear la página una vez en Elementor, guardarla como *Plantilla* y duplicarla 8 veces cambiando solo textos e imágenes.

| # | Sección (clase CSS en el Container) | Widgets de Elementor | Cómo se rellena |
|---|---|---|---|
| 1 | **Hero** `svc-hero` (Container con imagen de fondo + overlay azul `#051d3e` 85 %) | Breadcrumbs (o Text Editor), Heading **H1**, Text Editor, Button ×2 | H1 = «{Servicio} in Lynn, MA» (la parte «Lynn, MA» en naranja `#f55b1f`). Botones: *Get a free quote* → `/contact` y teléfono |
| 2 | **Intro** `svc-intro` (Container 2 columnas) | Image (clase `svc-photo` en el widget) · Heading (eyebrow), Heading **H2**, Text Editor ×2, **Icon List** (check naranja), Button ×2 | Foto 2 del servicio. Lista = las 4 viñetas del servicio |
| 3 | **Beneficios** `svc-benefits` (fondo `#f4f6fa`, 4 columnas) | Heading H2, **Icon Box** ×4 (clase `val`) | 4 beneficios (icono, título, 1 frase) |
| 4 | **Galería** `svc-gallery` | Heading H2, **Image Gallery** 3 col. con lightbox (clase `svc-grid` en el widget), Button/Text link | Fotos de la categoría; nunca repetir la del hero o la intro |
| 5 | **Proceso** `svc-process` (Container azul marino) | Heading H2, **Icon Box** ×3 (clase `val dark`, número en el icono) | 3 pasos |
| 6 | **FAQ** `svc-faq` (ancho 900 px) | Heading H2, **Accordion** (clase `faq`) | 4 preguntas; las mismas alimentan el schema `FAQPage` |
| 7 | **Servicios relacionados** `svc-related` | Heading H2, **Image Box** ×3 (clase `scard`) | Los 3 servicios siguientes |
| 8 | **CTA** `cta` (Container azul con degradado) | Heading H2, Text Editor, Heading (teléfono grande), Button ×2 | Texto genérico con el nombre del servicio |
| 9 | **Reseñas** `reviews-sec` (fondo **blanco**) | Heading, shortcode **Trustindex** (Google Reviews) | Mismo widget que el sitio actual |
| 10 | **Footer** (fondo azul cielo `#d6e4f5` + borde naranja) | Template de footer de Theme Builder | El logo transparente se funde con este fondo |

## SEO por página (rellenar en Yoast/RankMath)
- **Title**: «{Servicio} in Lynn, MA | …» (ver `title` en `services_data.py`) · **Meta description**: campo `meta`.
- **H1 único** por página, jerarquía H2 → H4 correcta, texto alternativo en todas las imágenes.
- **Schema**: `Service` + `BreadcrumbList` + `FAQPage` (JSON-LD incluido en cada HTML; en WordPress usar el plugin SEO o pegarlo en *Custom Code*).
- **Enlazado interno**: menú desplegable, tarjetas de Home/Services, footer y «Otros servicios» apuntan a cada página.
- URLs sugeridas en WordPress: `/services/residential-painting/`, etc. (con redirección 301 desde las anclas antiguas `services/#slug`).

## CSS
Todo el CSS de la plantilla está al final de `assets/css/styles.css` bajo el comentario
*Service page template*. Pegarlo en **Elementor → Site Settings → Custom CSS** (o en el tema hijo) y asignar las clases de la tabla.
