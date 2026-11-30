#!/usr/bin/env python3
"""Genera las páginas estáticas (index, about, services, our-work, contact) a partir de
plantillas y datos compartidos. Uso:  python3 build.py
Todo el contenido proviene de https://nolascoshomeimprovement.com (ver CONTENT-SOURCE.md)."""
import html, json, pathlib
from services_data import DETAIL

ROOT = pathlib.Path(__file__).parent
PHONE, PHONE_HREF = "617-407-2096", "tel:+16174072096"
EMAIL = "nolascoshomeimprovement@gmail.com"
FB = "https://www.facebook.com/nolascoshomeimprovement"
GMAPS = "https://www.google.com/maps/place/Nolasco's+Home+Improvement/@42.6201935,-70.8001054,10z/data=!3m1!4b1!4m6!3m5!1s0x870d67adbe49fce9:0x72bdef250af10b64!8m2!3d42.6201935!4d-70.8001054!16s%2Fg%2F11rgbh06sb"

I = {  # icons (stroke, 24px grid)
 "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 "left": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>',
 "up": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M6 11l6-6 6 6"/></svg>',
 "x": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="3"/><path d="m3 7 9 6 9-6"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
 "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="m8 12.5 3 3 5-6"/></svg>',
 "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2 4 5v6c0 5 3.4 9.3 8 11 4.6-1.7 8-6 8-11V5z"/><path d="m9 12 2 2 4-4"/></svg>',
 "star": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="m12 2 3 6.6 7 .8-5.2 4.8 1.5 7L12 17.6 5.7 21.2l1.5-7L2 9.4l7-.8z"/></svg>',
 "hammer": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m14 7 3 3M3 21l9-9M15 4l5 5-3 3-5-5zM12.5 6.5 9 3 6 6l3.5 3.5"/></svg>',
 "home": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m3 11 9-8 9 8"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/></svg>',
 "building": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="3" width="16" height="18" rx="2"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2M10 21v-3h4v3"/></svg>',
 "roller": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="15" height="6" rx="2"/><path d="M18 6h2v5H11v3"/><rect x="9" y="14" width="4" height="7" rx="1"/></svg>',
 "pencil": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h9M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/></svg>',
 "bolt": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg>',
 "chat": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a8 8 0 0 1-11.6 7.1L3 21l1.9-5.6A8 8 0 1 1 21 12z"/></svg>',
 "tag": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0L2 12V2h10l8.6 8.6a2 2 0 0 1 0 2.8z"/><circle cx="7" cy="7" r="1.5"/></svg>',
 "heart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8l1 1.1L12 21l7.8-7.5 1-1.1a5.5 5.5 0 0 0 0-7.8z"/></svg>',
 "fb": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M14 8.5V6.8c0-.8.2-1.3 1.4-1.3H17V2.2C16.7 2.2 15.7 2 14.6 2 12.2 2 10.5 3.5 10.5 6.2v2.3H8v3.5h2.5V22H14v-10h2.6l.4-3.5z"/></svg>',
 "gmap": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/></svg>',
 "chev": '<svg viewBox="0 0 10 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="m1 1 4 4 4-4"/></svg>',
}

# slug, name, short (from original site), img, img2, bullets
SERVICES = [
 ("residential-painting", "Residential Painting", "Refresh your home inside and out with expert painting that delivers a flawless, lasting finish.",
  "red-house-scraping", "blue-porch-house", ["Exterior & interior painting", "Careful scraping and surface prep", "Porches, trim, sheds & foundations", "Clean-up at the end of every work day"], "roller"),
 ("commercial-renovations", "Commercial Renovations", "Transform your business space with professional upgrades that impress clients and improve functionality.",
  "storefront-commercial", "commercial-drywall", ["Small developments & multi-tenant properties", "Storefronts, offices and retail spaces", "General contractors trust our crews", "Job Order Contracting"], "building"),
 ("carpentry-services", "Carpentry Services", "Custom woodwork and repairs tailored to fit your style and space perfectly.",
  "mudroom-bench", "cabinets-laundry", ["Custom wooden work & built-ins", "Cabinetry, benches and millwork", "Repairs of damaged wood & trim", "Commercial carpentry for offices and retail"], "hammer"),
 ("kitchen-remodeling", "Kitchen Remodeling", "Create a modern, functional, and stylish kitchen designed around your needs.",
  "kitchen-beams-finished", "kitchen-island", ["Layouts designed around how you cook", "Cabinets, islands and counters", "Open-plan upgrades with wood beams", "One accountable crew from demo to finish"], "home"),
 ("bathroom-remodeling", "Bathroom Remodeling", "Upgrade your bathroom with elegant finishes and smart designs for everyday comfort.",
  "marble-shower", "bath-hex-tile", ["Walk-in showers & custom tile work", "Vanities, fixtures and glass", "Smart layouts for everyday comfort", "Clean, protected work areas"], "shield"),
 ("pressure-cleaning", "Pressure Cleaning", "Restore the beauty of your surfaces with safe and powerful pressure cleaning.",
  "roof-pressure-wash", "patio-pressure-wash", ["Roofs, patios and driveways", "Safe, powerful cleaning that restores surfaces", "Ideal prep before painting or sealing", "Concrete grinding & polishing"], "bolt"),
 ("windows-doors", "Windows & Doors", "Boost energy efficiency and curb appeal with quality window and door installations.",
  "window-install-siding", "red-front-door", ["Window replacement and installation", "Entry, patio and sliding doors", "Better energy efficiency", "Instant curb appeal"], "pencil"),
 ("decking-siding", "Decking & Siding", "Add durability and style to your home's exterior with custom decking and siding solutions.",
  "deck-finished", "siding-tyvek", ["Custom decks, stairs and railings", "Siding installation and repair", "Porch replacement", "Built to last through every season"], "home"),
]
SV = {s[0]: s for s in SERVICES}

# gallery: file, category, caption
CATS = [("kitchen", "Kitchens"), ("bath", "Bathrooms"), ("painting", "Painting"), ("carpentry", "Carpentry"), ("exterior", "Decks & Siding"),
        ("cleaning", "Pressure Cleaning"), ("windows", "Windows & Doors"), ("commercial", "Commercial")]
CATN = dict(CATS)
GALLERY = [
 ("kitchen-beams-finished", "kitchen", "Open kitchen with exposed wood beams"), ("bath-hex-tile", "bath", "Walk-in shower with hex tile floor"),
 ("blue-porch-house", "painting", "Fresh exterior paint and porch"), ("deck-finished", "exterior", "Finished deck with railings"),
 ("kitchen-island", "kitchen", "Custom island and coffered ceiling"), ("red-house-scraping", "painting", "Exterior scraping and surface prep"),
 ("marble-shower", "bath", "Marble tile shower with glass"), ("storefront-commercial", "commercial", "Commercial storefront entrance"),
 ("mudroom-bench", "carpentry", "Custom mudroom bench and storage"), ("window-install-siding", "windows", "Window installation"),
 ("roof-pressure-wash", "cleaning", "Roof pressure cleaning"), ("green-historic-house", "painting", "Multi-story exterior repaint"),
 ("cabinets-laundry", "carpentry", "Custom cabinets with butcher-block counter"), ("shower-tile-border", "bath", "Shower with tile accent border"),
 ("siding-tyvek", "exterior", "Siding installation underway"), ("garage-floor-coating", "commercial", "Shop floor coating"),
 ("kitchen-beams-open", "kitchen", "Open-plan living and kitchen"), ("sliding-door-install", "windows", "Sliding door installation"),
 ("patio-pressure-wash", "cleaning", "Patio and stone pressure cleaning"), ("bath-vanity-teal", "bath", "Double-vanity bathroom"),
 ("porch-floor-painting", "painting", "Porch floor painting"), ("built-in-desk", "carpentry", "Built-in nook and millwork"),
 ("deck-framing", "exterior", "Deck framing in progress"), ("floor-coating-roller", "commercial", "Floor coating application"),
 ("red-front-door", "windows", "Front door with a bold red finish"), ("crew-interior-prep", "painting", "Interior prep with full protection"),
 ("kitchen-remodel-wood", "kitchen", "Kitchen cabinet and floor refresh"), ("driveway-pressure-wash", "cleaning", "Driveway pressure cleaning"),
 ("window-replacement", "windows", "Window replacement on a clapboard home"), ("gym-wall-commercial", "commercial", "Commercial interior finishing"),
 ("basement-framing", "carpentry", "Basement framing"), ("room-painted", "painting", "Freshly painted room"),
 ("kitchen-demo-cabinets", "kitchen", "Kitchen remodel in progress"), ("vanity-install", "bath", "Vanity installation"),
 ("house-rear-exterior", "exterior", "Exterior renovation"), ("door-installer", "windows", "Door installation"),
 ("commercial-drywall", "commercial", "Commercial interior build-out"), ("yellow-building-scaffold", "painting", "Large-building exterior work"),
 ("brick-house-scaffold", "exterior", "Exterior restoration"), ("concrete-polishing", "commercial", "Concrete floor polishing"),
 ("kitchen-addition-framing", "kitchen", "Kitchen build-out in progress"), ("concrete-grinder", "commercial", "Concrete grinding"),
 ("bath-prep-painting", "bath", "Bathroom prep and painting"), ("house-exterior-prep", "painting", "Exterior painting prep"),
 ("crew-wallpaper", "painting", "Accent wall installation"),
]

REVIEWS = [
 ("Paul Nash", "2025-07-19", "I'm really happy with their job on my three-decker in downtown Salem. It looks great. Definitely recommend to all my neighbors."),
 ("Barbara Cavanaugh", "2024-02-11", "Ronny and his team replaced 2 large porches and stairs, and painted foundation. They did quality work. They were efficient and completed project in a timely manner. The crew was always polite and professional. I could not be happier with the results. I would not hesitate to call them again."),
 ("Mark", "2023-12-24", "Rony had a difficult time with painting the front of our building because of high tension wires. He figured it out and came just below the estimate. The work and his worker were Pro. I'd hire him anytime."),
 ("Matthew Lewis", "2023-12-22", "The crew at Nolascos went above and beyond to finish our basement. They were prompt, always did their best and made our dreams a reality. We are eternally thankful for them!"),
 ("Kathleen Cormier", "2023-09-28", "I hired Nolasco's Home Improvement to paint the exterior of my house and shed, as well as to do some needed carpentry work to repair damages to both. Ronny gave me a detailed proposal, and he and his team followed through with all the work, answering all my questions and concerns along the way with patience. His work crew was professional and polite. They were knowledgeable about my project, very hard-working, and they cleaned up at the end of every day they were here. My project was completed within the timeframe Ronny gave me, and my house and shed now look terrific, meeting my expectations. I am a very satisfied customer!"),
]

STEPS = [
 ("Consultation & Estimate", "Reach out and we'll listen to your ideas, walk the space and give you a clear, free estimate with honest pricing.", ["Free estimate", "No obligation"]),
 ("Planning & Design", "We map out scope, materials and timeline together, so you know exactly what happens and when before work begins.", ["Detailed proposal", "Clear timeline"]),
 ("Project Execution", "A skilled, polite crew protects your space, does the work with attention to detail and keeps you updated along the way.", ["Daily clean-up", "Open communication"]),
 ("Final Inspection & Walkthrough", "We walk the finished project with you, check every detail and make sure it meets our standards — and yours.", ["Quality check", "Your sign-off"]),
 ("Project Completion", "Your space is delivered on time, spotless and ready to enjoy — backed by a team that's fully licensed and insured.", ["On schedule", "Fully insured"]),
]

def e(s): return html.escape(s, quote=True)
def img(n, alt="", cls="", lazy=True):
    return f'<img src="assets/img/{n}.webp" alt="{e(alt)}"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}{" loading=lazy decoding=async" if lazy else ""}>'

NAV = [("index.html", "Home"), ("about.html", "About Us"), ("services.html", "Services"), ("our-work.html", "Our Work"), ("contact.html", "Contact Us")]

def header(active):
    items = []
    for href, label in NAV:
        cur = ' aria-current="page"' if (href == active or (href == "services.html" and active in SV_PAGES)) else ""
        if label == "Services":
            sub = "".join(f'<li><a href="{s[0]}.html"><span class="ic">{I[s[6]]}</span>{e(s[1])}</a></li>' for s in SERVICES)
            items.append(f'<li class="has-sub"><a href="{href}"{cur}>{label}{I["chev"]}</a><ul class="sub">{sub}</ul></li>')
        else:
            items.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    drawer = "".join(f'<a class="big" href="{h}">{l}</a>' for h, l in NAV)
    mini = "".join(f'<a href="{s[0]}.html">{e(s[1])}</a>' for s in SERVICES)
    return f'''<div class="progress" aria-hidden="true"><i></i></div>
<header class="site-header"><div class="wrap nav">
<a class="brand" href="index.html" aria-label="Nolasco's Home Improvement — Home"><img src="assets/img/logo.png" alt="Nolasco's Home Improvement" width="386" height="210"></a>
<ul class="menu">{"".join(items)}</ul>
<div class="nav-cta"><a class="phone-pill" href="{PHONE_HREF}"><span class="ic">{I["phone"]}</span><b>{PHONE}</b></a>
<a class="btn sm" href="contact.html">Free Estimate {I["arrow"]}</a>
<button class="burger" aria-label="Menu" aria-expanded="false"><i></i><i></i><i></i></button></div>
</div></header>
<nav class="drawer" aria-label="Mobile">{drawer}<div class="mini">{mini}</div>
<div class="btn-row"><a class="btn" href="contact.html">Get Free Estimate {I["arrow"]}</a><a class="btn ghost" href="{PHONE_HREF}">{I["phone"]} {PHONE}</a></div></nav>'''

def footer():
    svc = "".join(f'<li><a href="{s[0]}.html">{e(s[1])}</a></li>' for s in SERVICES)
    return f'''<footer class="footer"><div class="dots" aria-hidden="true"></div><div class="wrap">
<div class="f-grid">
<div><a class="brand" href="index.html"><img src="assets/img/logo.png" alt="Nolasco's Home Improvement" width="386" height="210" loading="lazy"></a>
<p>We specialize in high-quality home and commercial improvement services in Lynn. From small upgrades to full-scale renovations, we bring craftsmanship and attention to detail to every project.</p>
<div class="social"><a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook">{I["fb"]}</a><a href="{GMAPS}" target="_blank" rel="noopener" aria-label="Google Maps">{I["gmap"]}</a></div></div>
<div><h4>Quick Links</h4><ul>{"".join(f'<li><a href="{h}">{l}</a></li>' for h, l in NAV)}</ul></div>
<div><h4>Our Services</h4><ul>{svc}</ul></div>
<div><h4>Get in Touch</h4><ul>
<li><a href="{PHONE_HREF}">Phone: {PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Lynn, MA &amp; surrounding area</li>
<li>Mon–Fri · 7:00am – 6:00pm</li></ul>
<div class="btn-row" style="margin-top:20px"><a class="btn sm" href="contact.html">Free Estimate {I["arrow"]}</a></div></div>
</div>
<div class="f-bottom"><span>© 2025 Nolasco's Home Improvement. All rights reserved.</span><span class="ribbon">Website redesign proposal · preview</span></div>
</div></footer>
<div class="callbar"><a href="{PHONE_HREF}">{I["phone"]} Call Now</a><a href="contact.html">{I["chat"]} Free Estimate</a></div>
<button class="to-top" aria-label="Back to top">{I["up"]}</button>'''

def layout(active, title, desc, body, extra_head=""):
    return f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#051d3e">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website">
<link rel="icon" href="assets/img/favicon.png"><link rel="apple-touch-icon" href="assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,wght@0,400;0,500;0,700;1,400&family=Poppins:wght@500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/styles.css"><link rel="stylesheet" href="assets/css/trustindex.css">
<script>document.documentElement.classList.add('js')</script>{extra_head}
</head><body>
<a class="skip" href="#main">Skip to content</a>
{header(active)}
<main id="main">{body}</main>
{footer()}
<script src="assets/js/main.js" defer></script>
</body></html>'''

def phero(crumb, h1, p, bg):
    # If an AI-generated hero exists in assets/img/generated/, use it alone (dark, text-friendly left side);
    # otherwise fall back to a real photo of the work.
    has_gen = (ROOT / "assets" / "img" / "generated" / f"{bg}.webp").exists()
    css = f"url(../img/generated/{bg}.webp)" if has_gen else f"url(../img/{PH_FALLBACK[bg]}.webp)"
    return f'''<section class="phero on-dark{' gen' if has_gen else ''}"><div class="hero-bg" style="--ph-img:{css}"></div><div class="dots" aria-hidden="true"></div>
<div class="wrap"><div class="crumbs"><a href="index.html">Home</a><span>/</span><b>{crumb}</b></div><h1 data-reveal>{h1}</h1><p data-reveal style="--d:1">{p}</p></div></section>'''
# One photo per hero, never reused elsewhere on the same page
PH_FALLBACK = {"hero-about": "house-exterior-prep", "hero-services": "green-historic-house", "hero-work": "van-street", "hero-contact": "vans-street"}

def cta(h2, p, bg="cta-band", vans=False):
    if vans:
        return f'''<section class="cta cta-vans on-dark"><div class="dots" aria-hidden="true"></div>
<div class="wrap cta-grid"><div class="cta-copy"><span class="eyebrow" data-reveal>Free estimate</span><h2 data-reveal>{h2}</h2><p data-reveal style="--d:1">{p}</p>
<a class="big-phone" href="{PHONE_HREF}" data-reveal style="--d:2">{PHONE}</a>
<div class="btn-row" data-reveal style="--d:3"><a class="btn" href="contact.html">Request Free Quote {I["arrow"]}</a><a class="btn ghost" href="our-work.html">See Our Work</a></div></div>
<figure class="vans-img" data-reveal="right" role="img" aria-label="Nolasco's Home Improvement vans parked in downtown Lynn"><span class="van-tag">{I["shield"]} Fully insured · No job is too big or too small</span></figure></div></section>'''
    return f'''<section class="cta on-dark"><div class="hero-bg"></div><div class="dots" aria-hidden="true"></div><div class="dots r" aria-hidden="true"></div>
<div class="wrap"><span class="eyebrow" data-reveal>Free estimate</span><h2 data-reveal>{h2}</h2><p data-reveal style="--d:1">{p}</p>
<a class="big-phone" href="{PHONE_HREF}" data-reveal style="--d:2">{PHONE}</a>
<div class="btn-row" data-reveal style="--d:3"><a class="btn" href="contact.html">Request Free Quote {I["arrow"]}</a><a class="btn ghost" href="our-work.html">See Our Work</a></div></div></section>'''
CTA_FALLBACK = "hero-vans.webp"

def reviews(dark=False):
    # Google Reviews widget (Trustindex): same markup + stylesheet as the current site; slider logic lives in main.js
    widget = (ROOT / "assets" / "ti-widget.html").read_text(encoding="utf-8")
    return f'''<section class="sec bg-paper reviews-sec"><div class="wrap"><div class="sec-head center"><span class="eyebrow" data-reveal>Testimonials</span><h2 class="h-lg" data-reveal>What Our <span class="wipe">Clients</span> Say</h2></div>
{widget}</div></section>'''

def jsonld():
    return f'''<script type="application/ld+json">{{"@context":"https://schema.org","@type":"HomeAndConstructionBusiness","name":"Nolasco's Home Improvement","telephone":"+1-{PHONE}","email":"{EMAIL}","areaServed":"Lynn, MA","founder":"Ronny Nolasco","openingHours":"Mo-Fr 07:00-18:00","sameAs":["{FB}"],"url":"https://nolascoshomeimprovement.com"}}</script>'''

# ---------------------------------------------------------------- HOME
def home():
    words = lambda t, off: "".join(f'<span class="w"><span style="--i:{off + k}">{w}</span></span> ' for k, w in enumerate(t.split()))
    mq = "".join(f'<span>{e(s[1])}</span>' for s in SERVICES) * 2
    panels = "".join(f'''<a class="scard" href="{s[0]}.html" data-reveal data-d="{k % 4}"><div class="scard-img">{img(s[3], s[1])}</div>
<div class="scard-body"><span class="scard-ic">{I[s[6]]}</span><h3>{e(s[1])}</h3><p>{e(s[2])}</p><span class="link-arrow">Learn more {I["arrow"]}</span></div></a>''' for k, s in enumerate(SERVICES))
    steps = "".join(f'<div class="step"><span class="n">{k + 1}</span><h3>{t}</h3><p>{d}</p><ul>{"".join(f"<li>{x}</li>" for x in tg)}</ul></div>' for k, (t, d, tg) in enumerate(STEPS))
    latest = [("blue-porch-house", "painting", "Exterior paint & porch"), ("kitchen-beams-open", "kitchen", "Open-plan kitchen"), ("bath-hex-tile", "bath", "Hex tile shower"),
              ("cabinets-laundry", "carpentry", "Custom cabinets & counter"), ("siding-tyvek", "exterior", "Siding installation"), ("red-front-door", "windows", "Bold red front door"),
              ("garage-floor-coating", "commercial", "Shop floor coating")]
    proj = "".join(f'<a class="proj" href="our-work.html#{c}" draggable="false">{img(n, t)}<div class="t"><small>{CATN[c]}</small><h3>{t}</h3></div></a>' for n, c, t in latest)
    h1 = (words("Quality", 0) + '<span class="w"><span style="--i:1"><span class="wipe">Work</span></span></span><br>' + words("Guaranteed.", 2))
    opts = "".join(f'<option>{e(s[1])}</option>' for s in SERVICES)
    body = f'''
<section class="hero on-dark"><div class="hero-bg"></div>
<div class="wrap hero-grid"><div>
<span class="eyebrow" style="animation:fadeUp .8s .05s both">Lynn, MA · Fully insured</span>
<h1 class="h-xl">{h1}</h1>
<p class="lead">Fast and reliable home improvement or emergency repairs. Renovations, remodeling and carpentry for homes and businesses — delivered with skill, dedication and attention to detail.</p>
<div class="btn-row"><a class="btn" href="contact.html">Get Free Estimate {I["arrow"]}</a><a class="btn ghost" href="{PHONE_HREF}">{I["phone"]} {PHONE}</a></div>
<div class="hero-badges"><span>{I["shield"]} Licensed &amp; insured</span><span>{I["tag"]} Free estimates</span><span>{I["clock"]} Mon–Fri 7am–6pm</span></div>
</div>
<div class="hero-photos"><figure class="hp1">{img("kitchen-island", "Custom kitchen island with coffered ceiling", "", False)}</figure><figure class="hp2">{img("green-historic-house", "Repainted historic home", "", False)}</figure><figure class="hp3">{img("bath-vanity-teal", "Double-vanity bathroom", "", False)}</figure>
<div class="chip c1"><span class="ic">{I["shield"]}</span><div>Fully Insured<br><span style="font-weight:500;opacity:.7">Licensed in Lynn</span></div></div>
<div class="chip c2"><div><span class="stars">★★★★★</span><b>Excellent</b><span style="font-weight:500;opacity:.7">5 Google reviews</span></div></div></div></div></section>
<div class="marquee" aria-hidden="true"><div class="marquee-track">{mq}</div></div>

<section class="sec"><div class="wrap welcome">
<div class="portrait" data-reveal="left"><div class="plate"><img src="assets/img/ronny-nolasco.webp" alt="Ronny Nolasco, founder" loading="lazy"></div>
<div class="tag"><b>Ronny Nolasco</b>Founder · Lynn, MA</div><div class="seal"><img src="assets/img/award.png" alt="" loading="lazy"></div></div>
<div><span class="eyebrow" data-reveal>Welcome</span><h2 class="h-lg" data-reveal>Welcome to Nolasco's <span class="wipe">Home Improvement!</span></h2>
<p class="lead" data-reveal>We take pride in delivering top-quality renovations, remodeling, and carpentry services. Whether it's upgrading your home or enhancing your business space, our team brings skill, dedication, and attention to detail to every project.</p>
<div class="duo"><div class="card" data-reveal style="--d:1"><h3>{I["home"]} Home Renovation</h3><p>From fresh painting to complete remodels, we transform your living space into something modern, beautiful, and functional.</p></div>
<div class="card" data-reveal style="--d:2"><h3>{I["hammer"]} Commercial Carpentry</h3><p>Professional carpentry services for offices, retail, and commercial spaces — combining durability with great design.</p></div></div>
<div class="stats"><div class="stat"><b><span data-count="15">0</span><em>+</em></b><span>Years of experience</span></div><div class="stat"><b data-count="8">0</b><span>Specialty services</span></div>
<div class="stat"><b><span data-count="5">0</span><em>★</em></b><span>Google reviews</span></div><div class="stat"><b><span data-count="100">0</span><em>%</em></b><span>Licensed &amp; insured</span></div></div></div></div></section>

<section class="sec bg-navy grid roof on-dark"><div class="wrap"><div class="sec-head"><div><span class="eyebrow" data-reveal>One team · every service</span><h2 class="h-lg" data-reveal>Your Trusted Partner for All <span class="wipe">Home Improvement</span> Needs</h2></div>
<p class="lead" style="max-width:50ch" data-reveal>From refreshing your home's interior with a new paint color to executing a complete kitchen remodel, our skilled team handles every project with the same commitment to quality, clarity, and craftsmanship. As your single-source solution, we make enhancing your Lynn home seamless, reliable, and rewarding.</p></div>
<div class="scards">{panels}</div></div></section>

<section class="sec"><div class="wrap why">
<div><span class="eyebrow" data-reveal>Why Nolasco's</span><h2 class="h-lg" data-reveal>Need Carpentry or <span class="wipe">Remodeling</span> Help?</h2>
<p class="lead" data-reveal>Whether you're planning a small repair, a custom carpentry project, or a complete home renovation, our team has the skills and experience to bring your vision to life. We take pride in delivering reliable, high-quality workmanship that lasts — always with attention to detail and care.</p>
<ul class="ticks" data-reveal><li>{I["check"]} Skilled in both residential and commercial projects</li><li>{I["check"]} High-quality workmanship with attention to detail</li><li>{I["check"]} Licensed, insured, and trusted in the Lynn community</li><li>{I["check"]} Free estimates and honest pricing</li></ul>
<div class="feat-grid" style="grid-template-columns:repeat(4,1fr);gap:10px">
{"".join(f'<div class="feat" style="padding:18px;background:var(--paper);border-color:var(--line)" data-reveal data-d="{k}">{ic}<h4 style="font-size:.9rem">{t}</h4></div>' for k, (ic, t) in enumerate([(I["shield"], "Fully Insured"), (I["tag"], "Free Estimates"), (I["hammer"], "Custom Wooden Work"), (I["bolt"], "Latest Technology")]))}</div></div>
<form class="quick" id="mini-quote" data-reveal="right"><h3>Request a Free Estimate</h3><p>Fill out the form to get started.</p>
<div class="field"><label for="m-n">Your name</label><input id="m-n" name="name" autocomplete="name" required></div>
<div class="field"><label for="m-p">Phone</label><input id="m-p" name="phone" type="tel" autocomplete="tel" required></div>
<div class="field"><label for="m-s">Service</label><select id="m-s" name="service">{opts}</select></div>
<button class="btn" type="submit">Request Free Quote {I["arrow"]}</button></form></div></section>

<section class="sec bg-navy grid on-dark"><div class="wrap process"><div class="sticky"><span class="eyebrow" data-reveal>Our process</span><h2 class="h-lg" data-reveal>Our Project <span class="wipe">Workflow</span></h2>
<p class="lead" data-reveal>From the initial consultation to the final walkthrough, Nolasco's Home Improvement follows a clear, structured process designed to ensure quality, transparency, and your complete satisfaction. A well-managed project is the key to a stress-free renovation experience.</p>
<a class="btn" href="contact.html" style="margin-top:10px">Start Your Project {I["arrow"]}</a></div>
<div class="steps"><div class="fill"></div>{steps}</div></div></section>

<section class="sec" style="padding-bottom:40px"><div class="wrap"><div class="sec-head"><div><span class="eyebrow" data-reveal>Our work</span><h2 class="h-lg" data-reveal>Our Latest <span class="wipe">Projects</span></h2></div>
<div><p class="lead" style="margin-bottom:18px" data-reveal>From residential remodels to large-scale commercial work, we take pride in delivering high-quality craftsmanship on every project. Here are a few of our recent transformations in the Lynn area.</p>
<div class="arrows"><button class="arrow" data-for="pj" data-dir="prev" aria-label="Previous">{I["left"]}</button><button class="arrow" data-for="pj" data-dir="next" aria-label="Next">{I["arrow"]}</button><a class="btn dark sm" href="our-work.html" style="margin-left:10px">View all projects {I["arrow"]}</a></div></div></div></div>
<div class="scroller" data-arrows="pj">{proj}</div></section>

{cta("Need expert carpentry or remodeling help? We've got you covered!", "Whether you're planning a small repair or a complete renovation, call us today or request a free quote.", vans=True)}
{reviews()}'''
    return layout("index.html", "Nolasco's Home Improvement — Quality Work Guaranteed | Lynn, MA",
                  "Fast and reliable home improvement in Lynn, MA. Painting, carpentry, kitchen & bathroom remodeling, windows & doors, decking & siding. Fully insured. Free estimates.", body, jsonld())

# ---------------------------------------------------------------- ABOUT
def about():
    vals = [("chat", "Clear Communication", "We answer every question and keep you informed from the first call to the final walkthrough."),
            ("tag", "Transparent Pricing", "Detailed proposals and honest pricing — no surprises along the way."),
            ("star", "Results That Exceed Expectations", "Craftsmanship and attention to detail on every project, big or small."),
            ("shield", "Licensed & Insured", "Fully licensed and insured for your protection.")]
    v = "".join(f'<div class="val" data-reveal data-d="{k}">{I[ic]}<h4>{t}</h4><p>{d}</p></div>' for k, (ic, t, d) in enumerate(vals))
    body = phero("About Us", 'The Nolasco\'s Home Improvement Story with <span class="accent">15 Years</span> of Experience', "A Lynn-based company built on hard work, integrity, and exceptional craftsmanship.", "hero-about") + f'''
<section class="sec"><div class="wrap split">
<div class="photo-stack" data-reveal="left"><div class="dots" aria-hidden="true"></div>
<img class="a" src="assets/img/crew-interior-prep.webp" alt="Our crew preparing an interior" loading="lazy"><img class="b" src="assets/img/yellow-building-scaffold.webp" alt="Our crew working on a large building exterior" loading="lazy"></div>
<div><span class="eyebrow" data-reveal>Our story</span><h2 class="h-lg" data-reveal>Hard work, integrity and <span class="wipe">craftsmanship</span></h2>
<p class="lead" data-reveal>Founded by Ronny Nolasco, Nolasco's Home Improvement is a Lynn-based company built on a foundation of hard work, integrity, and exceptional craftsmanship. With years of experience in the trade, we understand the importance of trust and reliability when inviting someone into your home.</p>
<p data-reveal>We are not just contractors — we are your neighbors. We are committed to improving our community, one project at a time. Our focus is on clear communication, transparent pricing, and delivering results that exceed expectations.</p>
<p data-reveal><b>We are fully licensed and insured for your protection.</b></p>
<div class="btn-row" data-reveal><a class="btn" href="contact.html">Request Free Quote {I["arrow"]}</a><a class="btn dark" href="our-work.html">See our work</a></div></div></div></section>

<section class="sec bg-paper" style="padding-top:60px"><div class="wrap"><div class="stats" style="border:0;margin:0">
<div class="stat" data-reveal><b><span data-count="15">0</span><em>+</em></b><span>Years of experience</span></div><div class="stat" data-reveal data-d="1"><b data-count="8">0</b><span>Specialty services</span></div>
<div class="stat" data-reveal data-d="2"><b><span data-count="5">0</span><em>★</em></b><span>Google reviews · Excellent</span></div><div class="stat" data-reveal data-d="3"><b><span data-count="100">0</span><em>%</em></b><span>Licensed &amp; insured</span></div></div></div></section>

<section class="sec bg-paper" style="padding-top:20px"><div class="wrap"><div class="sec-head center"><span class="eyebrow" data-reveal>What drives us</span><h2 class="h-lg" data-reveal>Our Mission &amp; <span class="wipe">Vision</span></h2></div>
<div class="mv"><div class="box m" data-reveal="left"><span class="bgn">01</span><span class="eyebrow">Mission</span><h3>Reliability and honesty in every renovation.</h3>
<p>At Nolasco's Home Improvement, our mission is to deliver superior home renovation services with unwavering reliability and honesty.</p><p>We are dedicated to quality craftsmanship, from detailed carpentry to complete kitchen remodels, ensuring every project meets our high standards.</p></div>
<div class="box v" data-reveal="right"><span class="bgn">02</span><span class="eyebrow" style="color:#fff">Vision</span><h3>Lynn's first choice for home improvement.</h3>
<p>Our vision is to be Lynn's first choice for home improvement by building a legacy of trust, one satisfied customer at a time.</p><p>We are committed to not just improving homes, but also strengthening our community through exceptional service and integrity.</p></div></div></div></section>

<section class="sec"><div class="wrap"><div class="sec-head"><div><span class="eyebrow" data-reveal>Our promise</span><h2 class="h-lg" data-reveal>What you can <span class="wipe">count on</span></h2></div></div><div class="values">{v}</div></div></section>

<section class="sec" style="padding-top:0"><div class="wrap"><div class="trio">
<figure data-reveal="zoom"><img src="assets/img/crew-wallpaper.webp" alt="Crew installing an accent wall" loading="lazy" style="object-position:center 30%"><figcaption>Skilled, polite crews</figcaption></figure>
<figure data-reveal="zoom" data-d="1"><img src="assets/img/door-installer.webp" alt="Door installation" loading="lazy"><figcaption>Detail on every install</figcaption></figure>
<figure data-reveal="zoom" data-d="2"><img src="assets/img/green-historic-house.webp" alt="Historic Lynn home after an exterior repaint" loading="lazy"><figcaption>Caring for Lynn's homes</figcaption></figure></div></div></section>
{reviews()}
{cta("Need any remodeling help?", "Ready to transform your home? The first step is a conversation — call us or request a free, no-obligation estimate.", vans=True)}'''
    return layout("about.html", "About Us — Nolasco's Home Improvement | Lynn, MA", "15 years of experience. Founded by Ronny Nolasco, Nolasco's Home Improvement is a licensed and insured Lynn-based contractor built on integrity and craftsmanship.", body, jsonld())

# ---------------------------------------------------------------- SERVICES
def services():
    nav = "".join(f'<a href="#{s[0]}"><small>0{k + 1}</small>{e(s[1])}</a>' for k, s in enumerate(SERVICES))
    blocks = "".join(f'''<article class="svc" id="{s[0]}"><div class="svc-img" data-reveal="zoom">{img(s[3], s[1])}{img(s[4], "")}<span class="no">0{k + 1}</span></div>
<div data-reveal="{'left' if k % 2 else 'right'}"><span class="eyebrow">Service 0{k + 1}</span><h2>{e(s[1])}</h2><p class="lead">{e(s[2])}</p>
<ul class="ticks">{"".join(f"<li>{I['check']}{e(b)}</li>" for b in s[5])}</ul>
<div class="btn-row"><a class="btn" href="{s[0]}.html">Learn more {I["arrow"]}</a><a class="btn dark" href="contact.html?service={e(s[1]).replace(" ", "%20").replace("&amp;", "%26")}">Free quote</a><a class="link-arrow" href="our-work.html#{CAT_OF[s[0]]}">See projects {I["arrow"]}</a></div></div></article>''' for k, s in enumerate(SERVICES))
    body = phero("Services", 'Trusted Home Improvement Services for the <span class="accent">Lynn Community</span>',
                 "Nolasco's Home Improvement is your trusted partner for comprehensive home renovation and repair services in the Lynn area. From intricate carpentry and interior painting to full-scale kitchen and bathroom remodels, our skilled team handles every project with the same commitment to excellence and meticulous attention to detail.", "hero-services") + f'''
<section class="sec"><div class="wrap svc-layout"><nav class="svc-nav" aria-label="Services">{nav}</nav><div class="svc-list">{blocks}</div></div></section>
<section class="sec bg-navy grid on-dark roof"><div class="wrap split"><div><span class="eyebrow" data-reveal>Also available</span><h2 class="h-lg" data-reveal>Custom Wooden Work &amp; <span class="wipe">Job Order Contracting</span></h2>
<p class="lead" data-reveal>General contractors use our service on commercial projects for small developments, multi-tenant properties and commercial properties. Creative designers, the latest technology and custom wooden work — one team, every service.</p>
<div class="btn-row" data-reveal><a class="btn" href="contact.html">Talk to our team {I["arrow"]}</a><a class="btn ghost" href="{PHONE_HREF}">{I["phone"]} {PHONE}</a></div></div>
<div class="feat-grid">{"".join(f'<div class="feat" data-reveal data-d="{k}">{ic}<h4>{t}</h4></div>' for k, (ic, t) in enumerate([(I["shield"], "Fully Insured"), (I["tag"], "Free Estimates"), (I["hammer"], "Custom Wooden Work"), (I["pencil"], "Creative Designers")]))}</div></div></section>
{cta("Need any remodeling help?", "Tell us about your project and get a clear plan with honest pricing.")}'''
    return layout("services.html", "Services — Nolasco's Home Improvement | Lynn, MA", "Residential painting, commercial renovations, carpentry, kitchen & bathroom remodeling, pressure cleaning, windows & doors, decking & siding in Lynn, MA.", body, jsonld())
CAT_OF = {"residential-painting": "painting", "commercial-renovations": "commercial", "carpentry-services": "carpentry", "kitchen-remodeling": "kitchen",
          "bathroom-remodeling": "bath", "pressure-cleaning": "cleaning", "windows-doors": "windows", "decking-siding": "exterior"}

# ---------------------------------------------------------------- WORK
def work():
    cnt = {c: sum(1 for g in GALLERY if g[1] == c) for c, _ in CATS}
    chips = f'<button class="fchip on" data-f="all">All<small>{len(GALLERY)}</small></button>' + "".join(f'<button class="fchip" data-f="{c}">{n}<small>{cnt[c]}</small></button>' for c, n in CATS)
    its = "".join(f'<button class="g-item" data-cat="{c}" data-full="assets/img/{n}.webp" data-cap="{e(cap)}" data-label="{CATN[c]}">{img(n, cap)}<span class="cap"><small>{CATN[c]}</small><b>{e(cap)}</b></span></button>' for n, c, cap in GALLERY)
    body = phero("Our Work", 'Real projects. Real <span class="accent">craftsmanship.</span>', "From residential remodels to large-scale commercial work, take a look at recent transformations by our crew in the Lynn area.", "hero-work") + f'''
<section class="sec" style="padding-top:60px"><div class="wrap"><div class="filters" role="group" aria-label="Filter projects">{chips}</div><div class="masonry">{its}</div></div></section>
{cta("Love what you see? Let's build yours.", "Request a free, no-obligation estimate for your next home or commercial project.")}
<div class="lb" role="dialog" aria-modal="true" aria-hidden="true" aria-label="Project photo"><span class="count"></span><button class="x" aria-label="Close">{I["x"]}</button><button class="p" aria-label="Previous">{I["left"]}</button><figure><img alt=""><figcaption></figcaption></figure><button class="n" aria-label="Next">{I["arrow"]}</button></div>'''
    return layout("our-work.html", "Our Work — Nolasco's Home Improvement | Lynn, MA", "Photos of recent kitchen, bathroom, painting, carpentry, deck, siding, window and commercial projects by Nolasco's Home Improvement in the Lynn area.", body, jsonld())

# ---------------------------------------------------------------- CONTACT
def contact():
    svc_opts = "".join(f'<label class="opt"><input type="radio" name="service" value="{e(s[1])}"><span>{I[s[6]]}{e(s[1])}</span></label>' for s in SERVICES)
    svc_opts += f'<label class="opt"><input type="radio" name="service" value="Not sure yet"><span>{I["chat"]}Not sure yet</span></label>'
    prop = "".join(f'<label class="opt"><input type="radio" name="property" value="{v}"{" checked" if k == 0 else ""}><span>{I[ic]}{v}</span></label>' for k, (v, ic) in enumerate([("Home", "home"), ("Business / Commercial", "building")]))
    tl = "".join(f'<label class="opt"><input type="radio" name="timeline" value="{v}"{" checked" if k == 0 else ""}><span>{I["clock"]}{v}</span></label>' for k, v in enumerate(["As soon as possible", "Within a month", "Just planning ahead", "Emergency repair"]))
    days = "".join(f'<li data-d="{d[:3]}"><span>{d}</span><span>7:00am – 6:00pm</span></li>' for d in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])
    body = phero("Contact Us", 'Contact us for your <span class="accent">free estimate.</span>', "Ready to transform your home? The first step is a conversation. Reach out to us today for a free, no-obligation estimate. We're here to listen to your ideas, answer your questions, and provide a clear plan to make your home improvement vision a reality.", "hero-contact") + f'''
<section class="sec" style="padding-top:70px"><div class="wrap contact-grid">
<div class="info" data-reveal="left"><a class="info-card" href="{PHONE_HREF}"><span class="ic">{I["phone"]}</span><div><small>Call us today</small><b>{PHONE}</b></div></a>
<a class="info-card" href="mailto:{EMAIL}"><span class="ic">{I["mail"]}</span><div><small>Email</small><b>{EMAIL}</b></div></a>
<a class="info-card" href="{GMAPS}" target="_blank" rel="noopener"><span class="ic">{I["pin"]}</span><div><small>Serving</small><b>Lynn, MA &amp; surrounding area</b></div></a>
<a class="info-card" href="{FB}" target="_blank" rel="noopener"><span class="ic">{I["fb"]}</span><div><small>Follow us</small><b>Facebook</b></div></a>
<div class="hours"><h4>{I["clock"].replace("<svg", '<svg style="width:22px;height:22px;display:inline;vertical-align:-4px;margin-right:8px;color:var(--orange)"')}Working Hours <span class="open-now">—</span></h4><ul>{days}<li class="off"><span>Saturday – Sunday</span><span>Closed</span></li></ul></div></div>
<form class="qb" id="qb" novalidate data-reveal="right" aria-label="Free estimate request">
<div class="qb-top"><h2>Request your free estimate</h2><b id="qb-label" style="font:600 13px var(--f-display);color:var(--orange);white-space:nowrap">Step 1 of 4</b></div>
<div class="qb-bar" aria-hidden="true"><i></i></div>
<div class="qb-step on"><h3>What do you need help with?</h3><p>Choose the service that fits best.</p><div class="opts">{svc_opts}</div><p class="err" id="e-service" style="display:none;color:#c0262d;font-size:13px;margin-top:10px">Please choose a service to continue.</p>
<div class="qb-nav"><span></span><button type="button" class="btn" data-next>Next {I["arrow"]}</button></div></div>
<div class="qb-step"><h3>Tell us about the property</h3><p>Is it a home or a business, and when would you like to start?</p><div class="opts">{prop}</div><div class="opts">{tl}</div>
<div class="qb-nav"><button type="button" class="back" data-back>← Back</button><button type="button" class="btn" data-next>Next {I["arrow"]}</button></div></div>
<div class="qb-step"><h3>Describe your project</h3><p>The more detail, the better we can prepare your estimate.</p>
<div class="field"><label for="q-m">Message *</label><textarea id="q-m" name="message" placeholder="What would you like done?"></textarea><span class="err">Please tell us a little about your project.</span></div>
<div class="field"><label for="q-a">Address</label><input id="q-a" name="address" autocomplete="street-address" placeholder="Street, city"></div>
<div class="qb-nav"><button type="button" class="back" data-back>← Back</button><button type="button" class="btn" data-next>Next {I["arrow"]}</button></div></div>
<div class="qb-step"><h3>How can we reach you?</h3><p>Fields marked with * are required. Phone or email is needed.</p>
<div class="field"><label for="q-n">Your full name *</label><input id="q-n" name="name" autocomplete="name"><span class="err">Please enter your name.</span></div>
<div class="row2"><div class="field"><label for="q-p">Your phone</label><input id="q-p" name="phone" type="tel" autocomplete="tel"><span class="err">Add a phone number or a valid email.</span></div><div class="field"><label for="q-e">Email address</label><input id="q-e" name="email" type="email" autocomplete="email"></div></div>
<div class="qb-nav"><button type="button" class="back" data-back>← Back</button><button type="submit" class="btn">Send request {I["arrow"]}</button></div>
<p class="note">Demo form: the request opens your email app addressed to {EMAIL}. In production it can be connected to a form service.</p></div>
<div class="qb-step"><div class="qb-done"><div class="big-ic">{I["check"]}</div><h3>Thank you! Your request is ready.</h3><p>If your email app didn't open, use the button below. We'll get back to you as soon as possible.</p>
<div class="summary"><b>Summary</b><pre id="qb-summary" style="white-space:pre-wrap;font:inherit;margin:8px 0 0"></pre></div>
<div class="btn-row" style="justify-content:center"><a class="btn" id="qb-mail" href="mailto:{EMAIL}">Open email {I["mail"]}</a><a class="btn dark" href="{PHONE_HREF}">{I["phone"]} Call {PHONE}</a></div></div></div>
</form></div></section>
<section class="sec bg-navy grid on-dark roof" style="padding-bottom:90px"><div class="wrap"><div class="sec-head center"><span class="eyebrow" data-reveal>What happens next</span><h2 class="h-lg" data-reveal>From first call to <span class="wipe">finished project</span></h2></div>
<div class="values" style="grid-template-columns:repeat(3,1fr)">
<div class="val" data-reveal style="background:rgba(255,255,255,.07);border-color:rgba(255,255,255,.14)">{I["chat"]}<h4 style="color:#fff">1. We listen</h4><p style="color:var(--sky)">We learn about your ideas and answer your questions.</p></div>
<div class="val" data-reveal data-d="1" style="background:rgba(255,255,255,.07);border-color:rgba(255,255,255,.14)">{I["tag"]}<h4 style="color:#fff">2. Free estimate</h4><p style="color:var(--sky)">A clear plan with honest pricing and no obligation.</p></div>
<div class="val" data-reveal data-d="2" style="background:rgba(255,255,255,.07);border-color:rgba(255,255,255,.14)">{I["hammer"]}<h4 style="color:#fff">3. We build</h4><p style="color:var(--sky)">Skilled crews deliver quality work, on schedule.</p></div></div></div></section>'''
    return layout("contact.html", "Contact Us — Free Estimate | Nolasco's Home Improvement", "Contact Nolasco's Home Improvement in Lynn, MA for a free, no-obligation estimate. Call 617-407-2096. Mon–Fri 7am–6pm.", body, jsonld())


# ---------------------------------------------------------------- SERVICE PAGES (one template, 8 services)
SV_PAGES = {f"{s[0]}.html" for s in SERVICES}

def service_page(k):
    s = SERVICES[k]
    slug, name, short, im1, im2, bullets, icon = s
    d = DETAIL[slug]
    lname = name.replace("&", "&amp;")
    # photos: hero = im1, intro image = im2, gallery = remaining photos of the category (never repeated on the page)
    cat = CAT_OF[slug]
    used = {im1, im2}
    gal = [g for g in GALLERY if g[1] == cat and g[0] not in used]
    gal += [g for g in GALLERY if g[0] in d.get("extra_gallery", []) and g[0] not in used and g not in gal]
    gal = gal[:6]
    # hero (Elementor: Container with background image + overlay > Breadcrumbs/Text, Heading H1, Text Editor, Button x2)
    hero = f'''<section class="phero on-dark svc-hero"><div class="hero-bg" style="--ph-img:url(../img/{im1}.webp)"></div><div class="dots" aria-hidden="true"></div>
<div class="wrap"><div class="crumbs"><a href="index.html">Home</a><span>/</span><a href="services.html">Services</a><span>/</span><b>{lname}</b></div>
<h1 data-reveal>{d["h1"]}</h1><p data-reveal style="--d:1">{e(d["lead"])}</p>
<div class="btn-row" data-reveal style="--d:2"><a class="btn" href="contact.html?service={e(name).replace(" ", "%20").replace("&amp;", "%26")}">Get a free quote {I["arrow"]}</a><a class="btn ghost" href="{PHONE_HREF}">{I["phone"]} {PHONE}</a></div></div></section>'''
    # intro (Elementor: 2-column Container > Image | Heading eyebrow, Heading H2, Text Editor x2, Icon List, Button)
    ticks = "".join(f'<li>{I["check"]}{e(b)}</li>' for b in bullets)
    paras = "".join(f'<p data-reveal>{e(t)}</p>' for t in d["intro"])
    intro = f'''<section class="sec svc-intro"><div class="wrap split">
<figure class="svc-photo" data-reveal="left"><img src="assets/img/{im2}.webp" alt="{e(name)} project by Nolasco's Home Improvement in Lynn, MA" loading="lazy"></figure>
<div><span class="eyebrow" data-reveal>{lname}</span><h2 class="h-lg" data-reveal>{e(d["intro_h2"])}</h2>{paras}
<ul class="ticks" data-reveal>{ticks}</ul>
<div class="btn-row" data-reveal><a class="btn" href="contact.html">Request free quote {I["arrow"]}</a><a class="btn dark" href="our-work.html#{cat}">See our work</a></div></div></div></section>'''
    # benefits (Elementor: Heading + Icon Box x4)
    ben = "".join(f'<div class="val" data-reveal data-d="{i}">{I[ic]}<h4>{e(t)}</h4><p>{e(x)}</p></div>' for i, (ic, t, x) in enumerate(d["benefits"]))
    benefits = f'''<section class="sec bg-paper svc-benefits"><div class="wrap"><div class="sec-head center"><span class="eyebrow" data-reveal>What's included</span><h2 class="h-lg" data-reveal>{lname} <span class="wipe">done right</span></h2></div>
<div class="values">{ben}</div></div></section>'''
    # gallery (Elementor: Heading + Image Gallery, 3 columns, lightbox on)
    figs = "".join(f'<figure data-reveal data-d="{i % 3}">{img(n, cap)}<figcaption>{e(cap)}</figcaption></figure>' for i, (n, c, cap) in enumerate(gal))
    gallery = f'''<section class="sec svc-gallery"><div class="wrap"><div class="sec-head"><div><span class="eyebrow" data-reveal>Recent work</span><h2 class="h-lg" data-reveal>{lname} <span class="wipe">projects</span></h2></div>
<a class="link-arrow" href="our-work.html#{cat}" data-reveal>View all projects {I["arrow"]}</a></div><div class="svc-grid n{len(gal)}">{figs}</div></div></section>''' if gal else ""
    # process (Elementor: dark Container > Heading + Icon Box x3 with number)
    st = "".join(f'<div class="val dark" data-reveal data-d="{i}"><span class="num">{i + 1}</span><h4>{e(t)}</h4><p>{e(x)}</p></div>' for i, (t, x) in enumerate(d["steps"]))
    process = f'''<section class="sec bg-navy on-dark svc-process"><div class="wrap"><div class="sec-head center"><span class="eyebrow" data-reveal>How it works</span><h2 class="h-lg" data-reveal>Simple, clear and <span class="wipe">stress-free</span></h2></div>
<div class="values three">{st}</div></div></section>'''
    # FAQ (Elementor: Heading + Accordion widget; same Q&A feed the FAQPage schema)
    faqs = list(d["faqs"]) + [("Are you licensed and insured?", "Yes. Nolasco's Home Improvement is fully licensed and insured for your protection."),
                              (f"Do you offer free estimates for {name.lower()} in Lynn, MA?", f"Yes. Estimates are free and come with no obligation. Call {PHONE} or send us a request online — we serve Lynn and the surrounding area.")]
    fq = "".join(f'<details class="faq-item"{" open" if i == 0 else ""}><summary>{e(q)}</summary><div class="faq-a"><p>{e(a)}</p></div></details>' for i, (q, a) in enumerate(faqs))
    faq = f'''<section class="sec bg-paper svc-faq"><div class="wrap narrow"><div class="sec-head center"><span class="eyebrow" data-reveal>FAQ</span><h2 class="h-lg" data-reveal>{lname} <span class="wipe">questions</span></h2></div>
<div class="faq" data-reveal>{fq}</div></div></section>'''
    # related services (Elementor: Heading + Image Box x3)
    rel = [SERVICES[(k + j) % len(SERVICES)] for j in (1, 2, 3)]
    cards = "".join(f'''<a class="scard" href="{r[0]}.html" data-reveal data-d="{i}"><div class="scard-img">{img(r[3], r[1])}</div>
<div class="scard-body"><span class="scard-ic">{I[r[6]]}</span><h3>{e(r[1])}</h3><p>{e(r[2])}</p><span class="link-arrow">Learn more {I["arrow"]}</span></div></a>''' for i, r in enumerate(rel))
    related = f'''<section class="sec svc-related"><div class="wrap"><div class="sec-head"><div><span class="eyebrow" data-reveal>More services</span><h2 class="h-lg" data-reveal>Other ways we can <span class="wipe">help</span></h2></div>
<a class="link-arrow" href="services.html" data-reveal>All services {I["arrow"]}</a></div><div class="scards three">{cards}</div></div></section>'''
    body = hero + intro + benefits + gallery + process + faq + related + cta(f"Ready to start your {name.lower()} project?", "Call us today or request a free, no-obligation estimate. We serve Lynn, MA and the surrounding area.") + reviews()
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": f"{name} in Lynn, MA", "serviceType": name, "description": d["meta"], "areaServed": {"@type": "City", "name": "Lynn, MA"},
         "provider": {"@type": "HomeAndConstructionBusiness", "name": "Nolasco's Home Improvement", "telephone": "+1-" + PHONE, "email": EMAIL}},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": "index.html"}, {"@type": "ListItem", "position": 2, "name": "Services", "item": "services.html"}, {"@type": "ListItem", "position": 3, "name": name, "item": f"{slug}.html"}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}]}
    extra = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>"
    return layout(f"{slug}.html", d["title"].replace("&", "&"), d["meta"], body, extra)

if __name__ == "__main__":
    pages = [("index", home), ("about", about), ("services", services), ("our-work", work), ("contact", contact)]
    pages += [(sv[0], (lambda i=i: service_page(i))) for i, sv in enumerate(SERVICES)]
    for name, fn in pages:
        (ROOT / f"{name}.html").write_text(fn(), encoding="utf-8")
        print("built", name)
    (ROOT / ".nojekyll").write_text("")
