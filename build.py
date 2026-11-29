#!/usr/bin/env python3
"""Genera las 17 páginas estáticas de la propuesta de rediseño de Delaware Creative Hardscaping.
Uso:  python3 build.py
Todo el texto proviene de https://delawarecreativehardscaping.com (ver CONTENT-SOURCE.md).
Contenido de servicios/condados: content.json (extraído con tools/parse_content.py)."""
import html, json, pathlib
from PIL import Image

ROOT = pathlib.Path(__file__).parent
C = json.loads((ROOT / "content.json").read_text())
META = json.loads((ROOT / "tools/meta-original.json").read_text())
E = lambda s: html.escape(s, quote=True)

PHONE, PHONE_HREF = "302-399-8916", "tel:+13023998916"
EMAIL = "christian@delawarecreativehardscaping.com"
ADDR1, ADDR2 = "2201 Ogletown Road", "Newark, DE 19711"
MAP = "https://www.google.com/maps?q=2201+Ogletown+Road+Newark+DE+19711&output=embed"
SOCIAL = [
    ("Facebook", "https://www.facebook.com/people/Delaware-Creative-Hardscaping/61575215606489/"),
    ("Instagram", "https://www.instagram.com/delaware_creative_hardscaping/"),
    ("LinkedIn", "https://www.linkedin.com/company/delawarecreativehardscaping/"),
    ("X", "https://x.com/delawarecreatH"),
    ("YouTube", "https://www.youtube.com/@delawarecreativehardscaping"),
    ("Pinterest", "https://www.pinterest.com/creativehardscaping/"),
]

ICON = {
 "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="3"/><path d="m3 7 9 6 9-6"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
 "star": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="m12 2 3 6.6 7 .8-5.2 4.8 1.5 7L12 17.6 5.7 21.2l1.5-7L2 9.4l7-.8z"/></svg>',
 "play": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15a1 1 0 0 0 1.5.9l12-7.5a1 1 0 0 0 0-1.8l-12-7.5A1 1 0 0 0 7 4.5z"/></svg>',
 "tag": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0L2 12V2h10l8.6 8.6a2 2 0 0 1 0 2.8z"/><circle cx="7" cy="7" r="1.5"/></svg>',
}
STARS = '<div class="stars" role="img" aria-label="Excellent rating on Google">' + ICON["star"] * 5 + "</div>"

# ---------- imágenes ----------
_dims = {}
def dims(n):
    if n not in _dims:
        _dims[n] = Image.open(ROOT / f"assets/img/{n}-sm.webp").size
    return _dims[n]

def pic(n, alt="", sizes="100vw", lazy=True, xl=False, cls=""):
    w, h = dims(n)
    src = f"assets/img/{n}-lg.webp"
    srcset = f"assets/img/{n}-sm.webp {w}w, {src} 1800w" if w >= 700 else ""
    if xl:
        srcset = f"assets/img/{n}-sm.webp {w}w, {src} 1800w, assets/img/{n}-xl.webp 2400w"
    ss = f' srcset="{srcset}" sizes="{sizes}"' if srcset else ""
    ld = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f'<picture><img src="{src}"{ss} alt="{E(alt)}" width="{w}" height="{h}"{ld}{(" class=" + chr(34) + cls + chr(34)) if cls else ""}></picture>'

# ---------- servicios ----------
# slug, content key, nav label, card title, card text (del sitio original), imagen tarjeta, imagen hero, imagen secundaria
SERVICES = [
 ("hardscaping", "hardscaping", "Hardscaping", "Custom Stonework & Site Grading",
  "Every solid project starts with dirt work. We handle full site grading, clearing, and base compaction before setting a single stone.",
  "patio-medallion", "patio-seatwall-deck", "patio-medallion", "Premier Hardscaper in New Castle County, DE"),
 ("driveways", "driveways", "Driveways", "Paver & Concrete Driveways",
  "Interlocking pavers or reinforced concrete give your driveway the strength to handle heavy trucks without sagging.",
  "driveway-estate", "walkway-wall", "driveway-estate", ""),
 ("patios-walkways", "patios-walkways", "Patios and Walkways", "Patios Built for Living Outdoors",
  "Your back patio should feel like a natural extension of your home. We pay close attention to drainage pitch so rainwater runs off, not toward your door.",
  "patio-steps", "patio-steps", "patio-wall-pillar", ""),
 ("retaining-walls", "retaining-walls", "Retaining Walls", "Retaining Walls That Actually Hold",
  "Engineered block walls and natural stacked stone, with proper gravel backfill and drainage pipe behind every wall.",
  "patio-wall-pillar", "patio-wall-pillar-b", "walkway-wall", ""),
 ("pool-decking", "pool-decking", "Pool Decking", "Pool Decks That Don't Burn Your Feet",
  "Light-colored, slip-resistant paver and natural stone decks that stay cooler under the summer sun.",
  "pool-yard", "pool-yard", "pool-day", ""),
 ("concrete", "concrete", "Concrete Services", "Pours, Footings & Stamped Concrete",
  "Structural footings, concrete aprons, and decorative stamped surfaces, poured with proper rebar and control joints.",
  "patio-fresh", "patio-fresh", "patio-rear", ""),
 ("outdoor-kitchens", "outdoor-kitchens", "Outdoor Kitchens", "Built-In Outdoor Kitchens",
  "Masonry islands with built-in grills, granite counters, small refrigerators, and dry storage, with utility lines planned from day one.",
  "kitchen-night", "kitchen-night", "gazebo-night", ""),
 ("outdoor-firepits", "outdoor-firepits", "Outdoor Firepit", "Fireplaces & Fire Pits",
  "Custom hearths and fire rings in high-heat firebrick wrapped in natural stone veneer or decorative block.",
  "firepit-seatwall", "firepit-circle", "firepit-tall", ""),
]
SV = {s[0]: s for s in SERVICES}
def svc_href(slug): return f"service-{slug}.html"

COUNTIES = [
 ("new-castle", "New Castle County, DE", "Up North", "gazebo-night",
  "Wilmington, Newark, Middletown, Hockessin, Pike Creek, Bear and the rolling clay-soil properties up north.",
  ["Wilmington", "Newark", "Middletown", "Pike Creek", "Hockessin", "Bear", "Claymont", "Townsend"]),
 ("kent", "Kent County, DE", "Central Delaware", "firepit-seatwall",
  "Dover, Smyrna, Milford, Harrington, Camden and the flat central Delaware yards that need drainage done right.",
  ["Dover", "Smyrna", "Milford", "Camden", "Wyoming", "Felton", "Harrington"]),
 ("sussex", "Sussex County, DE", "Near the Coast", "pool-dusk",
  "Rehoboth Beach, Lewes, Bethany Beach, Millsboro, Ocean View, Seaford and coastal properties built on sand.",
  ["Rehoboth Beach", "Lewes", "Bethany Beach", "Milton", "Georgetown", "Seaford", "Millsboro", "Bridgeville"]),
]
CT = {c[0]: c for c in COUNTIES}
def county_href(k): return f"area-{k}.html"

GALLERY = [  # imagen, categorías, descripción
 ("pool-dusk", "hard", "Pool and outdoor living space at dusk"),
 ("patio-medallion", "patios", "Paver patio with circular medallion"),
 ("firepit-circle", "fire", "Stone fire pit set in a paver circle"),
 ("kitchen-night", "hard", "Outdoor kitchen island lit at night"),
 ("patio-wall-pillar", "patios hard", "Paver patio with retaining wall and lit pillar"),
 ("firepit-seatwall", "fire", "Fire pit with a built-in seating wall"),
 ("patio-steps", "patios", "Paver patio with granite-faced steps"),
 ("gazebo-night", "hard", "Backyard with gazebo and lit seating walls"),
 ("firepit-tall", "fire", "Fire pit and paver detail"),
 ("pool-yard", "hard", "Paver pool deck with stone accents"),
 ("patio-fresh", "patios", "New paver patio with a rounded edge"),
 ("walkway-wall", "patios hard", "Paver walkway with garden wall"),
 ("patio-seatwall-deck", "patios fire", "Patio with fire pit and seating wall"),
 ("firepit-tall-b", "fire", "Fire pit and paver pattern"),
 ("driveway-estate", "hard", "Paver driveway at a custom home"),
]

# ---------- bloques HTML ----------
def rv(i=0): return f' rv d{i}' if i else ' rv'
def btn(label, href, cls="btn-primary", icon=True):
    return f'<a class="btn {cls}" href="{href}">{label}{ICON["arrow"] if icon else ""}</a>'
def cta_buttons(primary="Request a Free Estimate", ghost=True):
    g = f'<a class="btn btn-ghost" href="{PHONE_HREF}">{ICON["phone"]}Call {PHONE}</a>' if ghost else ""
    return f'<div class="btns">{btn(primary, "contact.html")}{g}</div>'
def head(eyebrow, title, lead="", center=False):
    return (f'<div class="head{" center" if center else ""}{rv()}"><span class="eyebrow">{E(eyebrow)}</span><h2>{title}</h2>'
            f'{"<p class=lead>" + E(lead) + "</p>" if lead else ""}</div>')
def paras(ps): return "".join(f"<p>{E(p)}</p>" for p in ps)
def ticks(items, two=False): return f'<ul class="ticks{" two" if two else ""}">' + "".join(f"<li>{E(i)}</li>" for i in items) + "</ul>"
def pairs(items, dark=False):
    return '<div class="pairs' + rv() + '">' + "".join(
        f'<div class="pair"><span class="n">0{i+1}</span><h3>{E(p["t"])}</h3><p>{E(p["d"])}</p></div>' for i, p in enumerate(items)) + "</div>"
def steps(items):
    return '<div class="steps">' + "".join(
        f'<div class="step{rv(min(i,3))}"><h3>{E(s["t"])}</h3><p>{E(s["d"])}</p></div>' for i, s in enumerate(items)) + "</div>"
def bcards(items):
    return '<div class="bgrid">' + "".join(
        f'<div class="bcard{rv(min(i,3))}"><b>{E(b["t"])}</b>{"<p>" + E(b["d"]) + "</p>" if b["d"] else ""}</div>' for i, b in enumerate(items)) + "</div>"
def photo(n, alt, cls="", cap="", sizes="(min-width:900px) 560px, 100vw"):
    return f'<figure class="photo {cls}{rv()}">{pic(n, alt, sizes)}{"<figcaption>" + E(cap) + "</figcaption>" if cap else ""}</figure>'

def reviews_block(dark=False, n_grid=3):
    R = {r["name"]: r["text"] for r in C["reviews"]}
    def cut(t, k):
        if len(t) <= k: return t
        return t[:k].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    feat = "Jason Holland"
    grid = ["Luis Ruiz", "Veronica Harrigan", "Da Bigguy"][:n_grid]
    g = "".join(
        f'<figure class="rev{rv(i+1)}">{STARS}<p>“{E(cut(R[n].replace("🤝", "").replace("  ", " ").strip(), 330))}”</p><cite>{E(n)}<span>· Google review</span></cite></figure>'
        for i, n in enumerate(grid))
    return f'''<section class="section{' dark' if dark else ''}" id="reviews"><div class="wrap">
  <div class="rev-top"><div class="head{rv()}" style="margin:0"><span class="eyebrow">From Your Neighbors</span><h2>Real feedback from <em>real homeowners</em></h2></div>
  <div class="gbadge{rv(1)}">{STARS}<div><strong>Excellent</strong><small>Based on 114 reviews · Posted on Google</small></div></div></div>
  <figure class="rev-feature{rv()}"><div class="q" aria-hidden="true">“</div><div><blockquote>{E(R[feat].replace("100 stars.", "100 stars."))}</blockquote>
  <cite>{STARS}<span><b>{E(feat)}</b> · Google review</span></cite></div></figure>
  <div class="rev-grid">{g}</div>
  <p style="margin-top:28px;font-size:.92rem" class="rv"><a href="gallery.html" style="font-weight:700">See the finished work →</a></p>
</div></section>'''

def mini_gallery(names=None):
    names = names or ["pool-dusk", "firepit-circle", "patio-medallion", "kitchen-night", "patio-steps"]
    cap = {g[0]: g[2] for g in GALLERY}
    return '<div class="mini rv">' + "".join(
        f'<a href="assets/img/{n}-lg.webp" data-cap="{E(cap.get(n, ""))}"><picture><img src="assets/img/{n}-{"lg" if i == 0 else "sm"}.webp" alt="{E(cap.get(n, ""))}" loading="lazy" decoding="async" width="{dims(n)[0]}" height="{dims(n)[1]}"></picture></a>'
        for i, n in enumerate(names)) + "</div>"

def process_block(p, dark=False, eyebrow="How it works"):
    intro = " ".join(p.get("intro", []))
    return f'<section class="section{" dark" if dark else ""}"><div class="wrap">{head(eyebrow, E(p["h"]), intro)}{steps(p["steps"])}</div></section>'

def form_box(title="Request a free estimate", sub="Tell us about your yard. We'll be in touch to schedule your on-site walkthrough."):
    opts = "".join(f"<option>{E(s[3] if False else s[2])}</option>" for s in SERVICES)
    return f'''<div class="cbox{rv(1)}"><h3>{E(title)}</h3><p>{E(sub)}</p>
<form data-mail="{EMAIL}" novalidate>
<div class="row"><div><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required></div>
<div><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div></div>
<label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required>
<label for="f-service">What would you like to build?</label><select id="f-service" name="service"><option value="">Select a service</option>{opts}<option>Not sure yet</option></select>
<label for="f-msg">Tell us about your project</label><textarea id="f-msg" name="message"></textarea>
<button class="btn btn-primary" type="submit">Send my request{ICON["arrow"]}</button>
<div class="ok" role="status">Thanks! Your email app should open with your request ready to send.</div>
<p class="note">We now offer financing. Prefer to talk? Call <a href="{PHONE_HREF}"><b>{PHONE}</b></a></p>
</form></div>'''

def cta_band(title="Ready to reimagine your <em>outdoor space</em>?", lead="Whether you're dreaming of a new patio or a full backyard transformation, one of our friendly experts will be in touch to kick off your project.", img="firepit-circle"):
    return f'''<section class="cta" id="estimate"><picture><img src="assets/img/{img}-lg.webp" alt="" loading="lazy" decoding="async"></picture>
<div class="wrap cta-in"><div class="rv"><span class="eyebrow">Let's Get Started</span><h2>{title}</h2><p class="lead">{E(lead)}</p>
<span class="fin">{ICON["tag"]} We now offer financing</span></div>{form_box()}</div></section>'''

def related(exclude=None):
    chips = "".join(f'<a class="chip" href="{svc_href(s[0])}">{E(s[2])}</a>' for s in SERVICES if s[0] != exclude)
    return f'<section class="section alt"><div class="wrap">{head("More from us", "Explore our <em>other services</em>")}<div class="chips rv">{chips}</div></div></section>'

# ---------- shell ----------
def nav_html(cur):
    def a(href, label, key):
        return f'<a class="nl" href="{href}"{" aria-current=page" if cur == key else ""}>{label}</a>'
    sv = "".join(f'<li><a href="{svc_href(s[0])}">{E(s[2])}</a></li>' for s in SERVICES)
    ar = "".join(f'<li><a href="{county_href(c[0])}">{E(c[1])}</a></li>' for c in COUNTIES)
    return f'''<nav class="nav" id="nav" aria-label="Main"><ul>
<li>{a("index.html", "Home", "home")}</li>
<li class="has-sub">{a("services.html", "Services", "services")}<ul class="sub">{sv}</ul></li>
<li class="has-sub">{a("service-areas.html", "Service Areas", "areas")}<ul class="sub">{ar}</ul></li>
<li>{a("about.html", "About Us", "about")}</li><li>{a("gallery.html", "Gallery", "gallery")}</li><li>{a("contact.html", "Contact Us", "contact")}</li></ul>
<a class="phone" href="{PHONE_HREF}">{ICON["phone"]}{PHONE}</a><a class="btn btn-primary" href="contact.html">Free Estimate</a></nav>'''

def footer_html():
    sv = "".join(f'<li><a href="{svc_href(s[0])}">{E(s[2])}</a></li>' for s in SERVICES)
    ar = "".join(f'<li><a href="{county_href(c[0])}">{E(c[1])}</a></li>' for c in COUNTIES)
    soc = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{n}</a></li>' for n, u in SOCIAL)
    return f'''<footer class="ftr"><div class="wrap"><div class="ftr-grid">
<div><img src="assets/img/logo.png" alt="Delaware Creative Hardscaping" width="161" height="55"><p>Premier hardscaping in Newark, Delaware. Patios, walkways, retaining walls, driveways, outdoor kitchens and fire features built to last.</p>
<p style="margin-top:16px"><a href="{PHONE_HREF}" style="color:#f5f1ea;font-weight:700">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a><br>{ADDR1}, {ADDR2}</p></div>
<div><h4>Services</h4><ul>{sv}</ul></div>
<div><h4>Service Areas</h4><ul>{ar}</ul><h4 style="margin-top:28px">Company</h4><ul><li><a href="about.html">About Us</a></li><li><a href="gallery.html">Gallery</a></li><li><a href="contact.html">Contact Us</a></li></ul></div>
<div><h4>Follow</h4><ul>{soc}</ul></div></div>
<div class="ftr-bot"><span>© 2025 Delaware Creative Hardscaping. All rights reserved.</span><span>Newark, Delaware</span></div></div></footer>'''

LB = '<div class="lb" role="dialog" aria-modal="true" aria-label="Photo viewer"><button class="x" aria-label="Close">✕</button><button class="pv" aria-label="Previous">‹</button><img alt=""><button class="nx" aria-label="Next">›</button></div>'

def schema():
    j = {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "name": "Delaware Creative Hardscaping",
         "image": "assets/img/pool-dusk-lg.webp", "telephone": "+1-302-399-8916", "email": EMAIL,
         "address": {"@type": "PostalAddress", "streetAddress": ADDR1, "addressLocality": "Newark", "addressRegion": "DE", "postalCode": "19711", "addressCountry": "US"},
         "areaServed": ["New Castle County, DE", "Kent County, DE", "Sussex County, DE"], "sameAs": [u for _, u in SOCIAL]}
    return '<script type="application/ld+json">' + json.dumps(j) + "</script>"

PAGES = {}
def page(fname, cur, meta_key, body, extra_head="", title=None, desc=None):
    m = META.get(meta_key, {})
    t = title or m.get("title") or "Delaware Creative Hardscaping"
    d = desc or m.get("desc") or ""
    if "Delaware Creative" not in t: t += " | Delaware Creative Hardscaping"
    PAGES[fname] = f'''<!doctype html>
<html lang="en" class="no-js"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(t)}</title><meta name="description" content="{E(d)}">
<meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(d)}"><meta property="og:type" content="website"><meta name="theme-color" content="#0f1214">
<link rel="icon" href="assets/img/favicon-src.png"><link rel="preload" href="assets/fonts/cormorant-500.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/styles.css">{extra_head}</head>
<body><a class="skip" href="#main">Skip to content</a>
<header class="hdr"><div class="wrap"><a class="logo" href="index.html" aria-label="Delaware Creative Hardscaping, home"><img src="assets/img/logo.png" alt="Delaware Creative Hardscaping" width="138" height="47"></a>
{nav_html(cur)}<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button></div></header>
<main id="main">{body}</main>
{footer_html()}
<div class="mbar"><a class="btn btn-ghost" href="{PHONE_HREF}">{ICON["phone"]}Call</a><a class="btn btn-primary" href="contact.html">Free Estimate</a></div>
{LB}<script src="assets/js/main.js" defer></script></body></html>'''

def phero(h1, lead, img, crumbs, ctas=True, alt=""):
    cr = '<div class="crumbs">' + '<i>/</i>'.join(f'<a href="{h}">{E(l)}</a>' if h else E(l) for l, h in crumbs) + "</div>"
    return f'''<section class="phero">{pic(img, alt, "100vw", lazy=False)}<div class="wrap">{cr}<h1>{h1}</h1><p class="lead">{E(lead)}</p>{cta_buttons() if ctas else ""}</div></section>'''

# =====================================================================  HOME
def build_home():
    cards = ""
    for i, s in enumerate(SERVICES):
        big = " big" if i < 2 else ""
        cards += f'''<a class="svc{big}{rv(i % 3)}" href="{svc_href(s[0])}">{pic(s[5], s[3], "(min-width:900px) 40vw, 100vw")}<div class="svc-in"><h3>{E(s[3])}</h3><p>{E(s[4])}</p><span class="go">Learn more {ICON["arrow"]}</span></div></a>'''
    base = [
     {"t": "25 Years of Local Trade Experience", "d": "Decades behind the shovel mean we know how deep to excavate, how to set slopes, and how different stone materials weather over time."},
     {"t": "Soil Knowledge", "d": "New Castle County clay demands deeper sub-base aggregate and geotextile stabilization fabric so gravel doesn't sink into underlying mud."},
     {"t": "Heavy Compaction Equipment", "d": "We use heavy mechanical compactors on crushed stone base layers, running multiple passes in thin lifts for maximum base density."},
     {"t": "Respectful Job Sites", "d": "We stick to project timelines, keep job sites organized, and perform a full cleanup before turning the space back over to you."}]
    proc = {"h": "How a Typical Project Runs", "intro": ["Knowing what happens next makes a renovation much easier. Our installation process follows four distinct steps:"], "steps": [
     {"t": "On-Site Walkthrough", "d": "We visit your property to review grade changes, measure dimensions, discuss layout ideas, and check water runoff patterns."},
     {"t": "Material Selection & Design", "d": "You choose paver styles, wall block profiles, and color options. We draw up a layout plan that matches your goals and property lines."},
     {"t": "Excavation & Sub-Base Build", "d": "We remove topsoil, install geotextile separation fabric, haul in dense crushed aggregate, and compact it until solid."},
     {"t": "Setting Stone & Final Cleanup", "d": "Stones are laid, screeded, cut along borders, locked with edge restraints, and swept with polymeric sand before we wash down the area."}]}
    counties = "".join(f'''<a class="county{rv(i+1)}" href="{county_href(c[0])}"><small>{c[2]}</small><h3>{E(c[1])}</h3><p>{E(c[4])}</p><span class="go">Explore {ICON["arrow"]}</span></a>''' for i, c in enumerate(COUNTIES))
    body = f'''
<section class="hero">{pic("pool-dusk", "Backyard pool and paver patio at dusk built by Delaware Creative Hardscaping", "100vw", lazy=False, xl=True)}
<div class="wrap hero-in"><span class="eyebrow">Delaware Creative Hardscaping · Newark, DE</span>
<h1>Premier hardscaping in <em>Newark, Delaware</em></h1>
<p class="lead">A backyard is only as good as the ground underneath it. We build outdoor spaces meant to handle heavy foot traffic, backyard cooking, and decades of Mid-Atlantic weather.</p>
{cta_buttons()}</div>
<div class="hero-stats"><div class="wrap">
<div class="hstat"><b>25 years</b><span>of hands-on masonry experience</span></div>
<div class="hstat"><b>114</b><span>Google reviews · rated Excellent</span></div>
<div class="hstat"><b>3 counties</b><span>New Castle, Kent &amp; Sussex</span></div>
<div class="hstat"><b>Financing</b><span>now available for your project</span></div></div></div></section>

<section class="section"><div class="wrap split">
<div class="prose{rv()}"><span class="eyebrow">Built from the ground up</span><h2>Clean lines. Proper drainage. A yard made <em>for your property.</em></h2>
<p style="margin-top:22px">From custom paver patios to heavy retaining walls, our work relies on twenty-five years of hands-on masonry experience. Every yard comes with unique grade changes, soil conditions, and sun exposures. We manage every step of the process, from clearing brush and digging base trenches to setting final edge restraints and sweeping joint sand.</p>
<ul class="ticks"><li>Clean lines and level, tight-jointed stonework</li><li>Proper water drainage away from your foundation</li><li>One team from excavation to final cleanup</li></ul>
{btn("Meet the team", "about.html", "btn-line")}</div>
{photo("patio-wall-pillar", "Paver patio with a stone retaining wall and lit pillar", cap="Paver patio & wall · Newark, DE")}
</div></section>

<section class="section alt"><div class="wrap">{head("What we build", "Every yard is different. <em>The standard isn't.</em>", "Transforming an awkward slope or muddy patch of grass into usable outdoor space starts with a clear plan.")}
<div class="svc-grid">{cards}</div></div></section>

<section class="section dark"><div class="wrap">{head("Why base prep is everything", "Attractive stone hides poor work for about six months. <em>Winter doesn't.</em>", "Once winter hits, bad base work reveals itself through sunken pavers, leaning wall blocks, and trapped puddles. Here is how we build things differently:")}
{pairs(base)}</div></section>

<section class="section"><div class="wrap split flip">
{photo("patio-fresh", "Freshly built paver patio with a curved edge behind a Delaware home", "wide", "Excavated, compacted, laid and swept")}
<div class="prose{rv()}"><span class="eyebrow">25 years local</span><h2>A quarter-century of working <em>Northern Delaware soil</em></h2>
<p style="margin-top:22px">Heavy clay soil around Newark holds onto groundwater, expands during winter freezes, and softens up during spring thaws. If a contractor skimps on excavation depth or gravel compaction, stones shift within two seasons.</p>
<p>Over the last 25 years, we have refined our installation methods to make sure stone structures stay level. We treat outdoor projects like permanent additions to your home, giving you a functional space to relax or host friends without worrying about settling, tripping hazards, or drainage problems.</p></div>
</div></section>

{process_block(proc, dark=True)}

<section class="section"><div class="wrap">
<div class="split"><div class="rv"><span class="eyebrow">See it in action</span><h2>Our work, <em>on video</em></h2><p class="lead" style="margin-top:20px">Take a look at recent patio, retaining wall, and fire feature projects completed for homeowners in our local community.</p>{btn("View the gallery", "gallery.html", "btn-dark")}</div>
<div class="video rv d1"><video preload="none" playsinline poster="assets/img/video-poster.webp" aria-label="Delaware Creative Hardscaping project video"><source src="assets/video/our-work.mp4" type="video/mp4"></video>
<button class="play" aria-label="Play video"><span>{ICON["play"]}</span></button></div></div>
<div style="margin-top:56px">{mini_gallery()}</div></div></section>

<section class="section dark"><div class="wrap">{head("Where you'll see our trucks", "Delaware Creative Hardscaping builds <em>across the state</em>", "Masonry features and outdoor living spaces for homes and businesses throughout Delaware.")}
<div class="counties">{counties}</div></div></section>

{reviews_block()}
{cta_band()}'''
    page("index.html", "home", "home", body, extra_head=schema())

# =====================================================================  SERVICES OVERVIEW
def build_services():
    rows = ""
    full = {  # texto completo de cada tarjeta en la página Services original
     "hardscaping": "Every solid project starts with dirt work. If your yard holds water or slopes toward your foundation, laying stone on top won't fix the problem. We handle full site grading, clearing, and base compaction before setting a single stone. We build garden perimeters, terraced steps, and custom masonry features that work with the natural shape of your land rather than fighting it.",
     "driveways": "Standard asphalt cracks, oil-stains, and eventually crumbles along the edges. Swapping it for high-density interlocking pavers or reinforced concrete gives your driveway the strength to handle heavy trucks without sagging. We tear out your old surface, dig down to stable ground, and pack in a thick stone sub-base. The result is a clean entrance that handles frost heave and sheds rainwater properly.",
     "patios-walkways": "Your back patio should feel like a natural extension of your home, not just a slab of concrete sitting in the grass. We work with natural bluestone, granite, and wet-cast pavers to lay out dining spaces, walkway connections, and grill pads. We pay close attention to drainage pitch so rainwater runs off into your garden beds instead of pooling near your back door.",
     "retaining-walls": "Soil exerts tremendous force, especially when soaked by heavy rain. A weak retaining wall will bow outward in a few years. We build engineered block walls and natural stacked stone barriers designed to hold back heavy slopes. We install proper gravel backfill and drainage pipes behind every wall so hydrostatic pressure doesn't build up and push the structure over.",
     "pool-decking": "Bare feet and summer heat don't mix with cheap decking. We install light-colored, slip-resistant paver and natural stone pool decks that stay cooler under the summer sun. We install stone coping around pool edges, match existing patio transitions, and use materials that won't pit or discolor when exposed to pool chlorine or saltwater systems.",
     "concrete": "For projects requiring poured concrete, execution matters. Weak mixes or missed control joints guarantee random cracking. We pour structural footings, concrete aprons, and decorative stamped surfaces using proper rebar reinforcement and correct mix formulas. We cut expansion joints at precise intervals so when the concrete naturally expands and contracts, it does so invisibly along designed lines.",
     "outdoor-kitchens": "Cooking outside gets a lot better when you aren't running back and forth to your indoor kitchen for tools and space. We construct masonry islands housing built-in stainless steel grills, granite counters, small refrigerators, and dry storage drawers. We coordinate space for utility lines so your setup has reliable power and fuel from day one.",
     "outdoor-firepits": "A wood-burning or gas fire feature keeps your patio useful long after summer ends. We construct custom hearths and fire rings using high-heat firebrick wrapped in natural stone veneer or decorative block. Every fireplace is built to proper safety heights and angled to draft smoke up and away from your seating area."}
    for i, s in enumerate(SERVICES):
        rows += f'''<article class="split{" flip" if i % 2 else ""}" style="margin-bottom:clamp(56px,8vw,100px)">{photo(s[5], s[3], "wide")}
<div class="prose{rv()}"><span class="eyebrow">0{i+1} · {E(s[2])}</span><h2 style="font-size:clamp(1.9rem,3.2vw,2.8rem)">{E(s[3])}</h2><p style="margin-top:18px">{E(full[s[0]])}</p>{btn("Learn more", svc_href(s[0]), "btn-line")}</div></article>'''
    why = [
     {"t": "25 Years of Local Experience", "d": "We know the regional soil conditions—from New Castle clay to Sussex sand—and build foundations to match."},
     {"t": "Honest Site Assessments", "d": "If your project idea needs extra drainage work to survive the winter, we tell you up front before pitching a price."},
     {"t": "Heavy Prep Work", "d": "We spend more time digging and compacting bases than most contractors because that is what makes stonework last."},
     {"t": "Owner Oversight", "d": "We treat your yard with respect, keep the job site tidy, and walk the finished space with you to make sure every detail is right."}]
    proc = {"h": "How We Handle Your Project From Start to Finish", "intro": ["We keep our process straightforward so you don't have to guess what happens next."], "steps": [
     {"t": "First Meeting & Yard Walk", "d": "We come out to look at your property, check slopes and drainage, take measurements, and listen to what you want to build."},
     {"t": "Layout & Stone Selection", "d": "We talk through design ideas, pull material samples, and choose stone colors and textures that complement your siding and trim."},
     {"t": "Excavation & Base Installation", "d": "Our crew digs out the area, installs thick aggregate gravel, and packs it down with commercial compactors to form an unyielding sub-base."},
     {"t": "Stonework & Final Details", "d": "We lay the stone, cut tight edges, sweep joint sand into place to lock everything together, clean up the yard, and review the finished project with you."}]}
    body = f'''{phero("Premier hardscaping services in <em>Delaware</em>", "Delaware Creative Hardscaping brings over 25 years of hands-on stonework experience to yards across the First State. From simple paver patio repairs to complete backyard overhauls, we build outdoor spaces that hold up to heavy use and local weather.", "pool-yard", [("Home", "index.html"), ("Services", "")])}
<section class="section"><div class="wrap split"><div class="prose{rv()}"><span class="eyebrow">What we build</span><h2>Built to handle Mid-Atlantic <em>winters and summers</em></h2></div>
<div class="prose{rv(1)}"><p>A good patio or stone wall shouldn't look worn out after three seasons. Around here, freeze-thaw cycles in January will quickly expose cheap prep work. Water gets trapped under pavers, freezes, expands, and by spring, your walkway is uneven and tripping your guests.</p><p>We build everything from the ground up with that local weather in mind. That means excavating deep enough to remove soft topsoil, laying compacted aggregate bases that let water drain away, and using stone rated for freeze resistance. Whether you want a simple spot for a fire pit or a multi-level outdoor kitchen, we focus on the foundation first so the finished work stays level for decades.</p></div></div></section>
<section class="section alt"><div class="wrap">{rows}</div></section>
<section class="section dark"><div class="wrap">{head("Why Delaware homeowners call us back", "Skill matters in stonework. <em>So does showing up.</em>", "Over the past 25 years, we've earned a reputation for straight talk and solid craftsmanship across the state.")}{pairs(why)}</div></section>
{process_block(proc)}
<section class="section dark"><div class="wrap">{head("A few recent projects", "Patios, driveways, retaining walls and <em>outdoor cooking spaces</em>", "Recent builds for homeowners throughout Delaware.")}{mini_gallery()}</div></section>
{reviews_block()}{cta_band()}'''
    page("services.html", "services", "services_", body)

# =====================================================================  SERVICE DETAIL
def build_service(s):
    slug, key, nav, ctitle, cdesc, cimg, himg, simg, _ = s
    d = C["services"][key]
    meta = {"hardscaping": "services_hardscaping-newark-de_", "driveways": "services_driveway-installation-newark-de_", "patios-walkways": "services_patio-and-walkway-installation-newark-de_",
            "retaining-walls": "services_retaining-wall-installation-newark-de_", "pool-decking": "services_pool-decking-newark-de_", "concrete": "services_concrete-services-newark-de_",
            "outdoor-kitchens": "services_outdoor-kitchen-builder-newark-de_", "outdoor-firepits": "services_outdoor-firepit-installation-newark-de_"}[key]
    sec = ""
    if key == "hardscaping":
        secs = d["sections"]
        first, rest = secs[0], secs[1:]
        sec = f'''<section class="section"><div class="wrap split"><div class="prose{rv()}"><span class="eyebrow">The basics</span><h2>{E(first["h"])}</h2><p style="margin-top:20px">{E(first["p"])}</p></div>{photo(simg, ctitle, "wide")}</div></section>
<section class="section alt"><div class="wrap">{head("What we build", "Hardscaping built for <em>real foot traffic</em>")}
<div class="bgrid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr))">{"".join(f'<div class="bcard{rv(i % 3 + 1)}"><b>{E(x["h"])}</b><p>{E(x["p"])}</p></div>' for i, x in enumerate(rest[:-1]))}</div></div></section>
<section class="section"><div class="wrap split flip">{photo("patio-seatwall-deck", "Patio, fire pit and seating wall", "wide")}<div class="prose{rv()}"><span class="eyebrow">Return on your yard</span><h2>{E(rest[-1]["h"])}</h2><p style="margin-top:20px">{E(rest[-1]["p"])}</p>{btn("Request a Free Estimate", "contact.html")}</div></div></section>'''
    else:
        m = d["main"]
        bul = ticks(m["bul"], two=len(m["bul"]) > 3) if m["bul"] else ""
        mp = m["p"]
        lead_p = [p for p in mp if not p.endswith(":")]; tail = [p for p in mp if p.endswith(":")]
        extra = ""
        if d["main"].get("bul") and mp and mp[-1].endswith(":"):
            lead_p = mp[:-1]; extra = f'<p style="margin-top:22px;font-weight:700;color:var(--txt)">{E(mp[-1])}</p>'
        sec = f'''<section class="section"><div class="wrap split"><div class="prose{rv()}"><span class="eyebrow">{E(nav)}</span><h2>{E(m["h"])}</h2><div style="margin-top:20px">{paras(lead_p)}</div>{extra}{bul}</div>{photo(simg, ctitle, "wide")}</div></section>'''
        b = d.get("benefits")
        if b:
            sec += f'''<section class="section alt"><div class="wrap">{head("The benefits", E(b["h"]), " ".join(b["intro"]))}{bcards(b["items"])}<p class="lead rv" style="margin-top:36px">{E(b["close"])}</p></div></section>'''
    w = d["why"]
    wintro = " ".join(w["intro"])
    g = d.get("gallery")
    tail = ""
    if g:
        tail = f'<section class="section"><div class="wrap">{head("Our work", E(g["h"]), g["p"])}{mini_gallery()}<div style="margin-top:36px">{btn("View the full gallery", "gallery.html", "btn-dark")}</div></div></section>'
    body = f'''{phero(E(d["h1"]), d["intro"], himg, [("Home", "index.html"), ("Services", "services.html"), (nav, "")], alt=ctitle)}
{sec}
<section class="section dark"><div class="wrap">{head("Why choose us", E(w["h"]), wintro)}{pairs(w["items"])}</div></section>
{process_block(d["process"])}
{tail}
{related(slug)}
{reviews_block(dark=True)}
{cta_band()}'''
    page(svc_href(slug), "services", meta, body)

# =====================================================================  COUNTY
def build_county(c):
    key, name, tag, img, towns_txt, towns = c
    d = C["counties"][key]
    meta = {"new-castle": "new-castle-county-de_", "kent": "kent-county-de_", "sussex": "sussex-county_"}[key]
    def link_for(t):
        t = t.lower()
        for k, v in (("kitchen", "outdoor-kitchens"), ("fire", "outdoor-firepits"), ("driveway", "driveways"), ("patio", "patios-walkways"), ("retaining", "retaining-walls"),
                     ("pool", "pool-decking"), ("concrete", "concrete"), ("hardscaping", "hardscaping"), ("landscape", "hardscaping")):
            if k in t: return svc_href(v)
        return "services.html"
    cards = "".join(f'<a class="bcard{rv(i % 3 + 1)}" href="{link_for(x["t"])}" style="text-decoration:none;display:block;transition:border-color .25s,transform .25s"><b>{E(x["t"])}</b><p>{E(x["d"])}</p><span class="go" style="color:var(--ember-ink);font-weight:700;font-size:.82rem;letter-spacing:.08em;text-transform:uppercase;display:inline-block;margin-top:14px">Learn more →</span></a>' for i, x in enumerate(d["services"]["items"]))
    chips = "".join(f'<span class="chip" style="pointer-events:none">{E(t)}</span>' for t in towns)
    w = d["why"]
    body = f'''{phero(E(d["h1"]), d["intro"], img, [("Home", "index.html"), ("Service Areas", "service-areas.html"), (name, "")], alt=name)}
<section class="section"><div class="wrap split"><div class="prose{rv()}"><span class="eyebrow">{E(tag)}</span><h2>{E(d["about"]["h"])}</h2><div style="margin-top:20px">{paras(d["about"]["p"])}</div>
<p style="margin:26px 0 12px;font-weight:700">Communities we serve</p><div class="chips">{chips}</div></div>{photo(img, name + " hardscape project", "", "Recent build · " + name)}</div></section>
<section class="section alt"><div class="wrap">{head("What we offer", E(d["services"]["h"]), d["services"]["intro"])}<div class="bgrid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))">{cards}</div></div></section>
<section class="section dark"><div class="wrap">{head("Why choose us", E(w["h"]), " ".join(w["intro"]) + (" " + w["tag"] if w.get("tag") else ""))}{pairs(w["items"])}</div></section>
{process_block(d["process"])}
<section class="section"><div class="wrap">{head("Our work", "A few recent <em>projects</em>")}{mini_gallery()}</div></section>
{reviews_block(dark=True)}{cta_band()}'''
    page(county_href(key), "areas", meta, body)

# =====================================================================  AREAS
def build_areas():
    soil = {
     "new-castle": ("Up North: Clay Soils and Steeper Slopes", "We handle plenty of work in Wilmington, Newark, Middletown, Hockessin, Pike Creek, and Bear. Properties up north often feature rolling hills, hard clay subsoils, and heavy seasonal water runoff. That means our jobs in New Castle County focus on structural retaining walls, soil stabilization, and multi-tier patios."),
     "kent": ("Central Delaware: Flat Ground and Drainage Fixes", "Working around Dover, Smyrna, Milford, Harrington, and Camden means dealing with flat terrain. Flat ground sounds easy to build on, but water has nowhere to go during heavy summer storms. We construct permeable paver systems, lay underground French drain lines, and pitch patios correctly so water moves away from your home foundation."),
     "sussex": ("Near the Coast: Sand, Salt, and High Water Tables", "Our coastal crews serve Sussex County, including Rehoboth Beach, Lewes, Bethany Beach, Millsboro, Ocean View, and Seaford. We place geotextile fabric beneath our base stone to keep gravel from sinking into the native sand over time. For vacation rental homes and waterfront properties, we build low-maintenance pool decks and patios that resist salt air and constant foot traffic.")}
    cs = "".join(f'''<a class="county{rv(i+1)}" href="{county_href(c[0])}"><small>{c[2]}</small><h3>{E(soil[c[0]][0])}</h3><p>{E(soil[c[0]][1])}</p><span class="go">{E(c[1])} {ICON["arrow"]}</span></a>''' for i, c in enumerate(COUNTIES))
    how = [
     {"t": "25 Years of Jobsite Experience", "d": "We have spent two and a half decades digging, laying base rock, and cutting stone. We know how deep to dig and what mix of aggregate holds tight under heavy loads."},
     {"t": "Durable Stone and Hardware", "d": "We use high-density concrete pavers, structural wall blocks, and natural stone from trusted suppliers. We skip cheap materials that chip, fade, or absorb ground water."},
     {"t": "Clear Communication", "d": "You get a detailed project breakdown before we start. If rain pushes a start date back by two days, we pick up the phone and let you know. No ghosting and no mystery add-on costs."},
     {"t": "Clean and Safe Workspaces", "d": "Hardscape construction is dusty, noisy work, but we do not leave a mess behind. We keep tools contained, secure slopes, and leave your driveway clean at the end of every workday."}]
    body = f'''{phero("Our service areas in <em>Delaware</em>", "If you need a new paver patio, a retaining wall to hold back an eroding slope, or a stone fire pit, Delaware Creative Hardscaping is here to build it. We have spent 25 years working across the state, learning what happens when frost hits northern clay or when coastal downpours hit flat yards down south.", "patio-seatwall-deck", [("Home", "index.html"), ("Service Areas", "")])}
<section class="section dark"><div class="wrap">{head("Matching stone and prep to local ground conditions", "Delaware ground changes fast <em>from county to county</em>", "You will find dense, water-heavy clay in the northern hills, while the southern beaches rest on loose, shifting sand. We adjust our dig depths, base gravel blends, and drainage designs based on the specific dirt underneath your yard.")}<div class="counties">{cs}</div></div></section>
<section class="section"><div class="wrap">{head("How we handle every job", "Practical design, hard labor, and an understanding of <em>regional dirt</em>")}{pairs(how)}</div></section>
<section class="section alt"><div class="wrap">{head("A few recent projects", "From steep slope retaining walls to <em>poolside paver decks</em>", "Take a look at recent work completed by our crew; these photos show our craftsmanship and layout styles across the state.")}{mini_gallery()}</div></section>
{reviews_block()}{cta_band()}'''
    page("service-areas.html", "areas", "service-areas_", body)

# =====================================================================  ABOUT
def build_about():
    pillars = [
     {"t": "Getting the Lines and Levels Right", "d": "Hardscaping is tough physical labor, but it is also precision building. A stone line that strays by half an inch at one end of a wall looks crooked by the time you hit the corner. Every block and paver gets checked for level, tight fits, and proper pitch so rainwater flows naturally away from your home foundation instead of pooling in the middle of your living area."},
     {"t": "Clay Up North, Sand Down South", "d": "Up near Newark and Wilmington, heavy clay holds onto water. If you don't dig deep enough and pack a thick gravel sub-base, winter frost heaves will push pavers right out of line. Down in Sussex County, fine sandy soil shifts under weight if it isn't properly locked in with solid edge restraints and dense base lifts."},
     {"t": "Making Better Use of Your Yard", "d": "Most yards have unused spots—a sloping hill that washes out during summer storms, a damp corner where grass refuses to grow, or a wide patch of lawn that just sits empty. Adding stone features turns those trouble spots into seating areas, outdoor dining hubs, or flat lawn terraces."}]
    build = [
     {"t": "Patios & Walkways", "d": "A solid paver patio forms the foundation for your outdoor seating and grills. We design and install custom patios using concrete pavers, natural slate, and flagstone. Interlocking paver systems flex slightly with soil movement, keeping your surface smooth and intact."},
     {"t": "Retaining Walls That Actually Drain", "d": "Every wall we build includes dedicated gravel backfill, filter fabric, and perforated drain pipes to release hidden water pressure. Without proper drainage, water weight will push any wall out of place over time. Ours are built to stand firm."},
     {"t": "Outdoor Kitchens & Grilling Stations", "d": "Custom outdoor kitchen islands, built-in grill enclosures, counter spaces, outdoor fridge nooks, and masonry pizza ovens, wrapped in stone veneer and topped with polished granite or smooth concrete."},
     {"t": "Fire Pits and Built-In Fireplaces", "d": "Classic circular stone fire pits, square contemporary burners, and full masonry fireplaces with firebrick liners, giving your family a safe, warm gathering spot under the stars."}]
    proc = {"h": "How a Project Happens", "intro": ["Starting a construction project on your property can feel like a lot to manage. We follow an organized step-by-step installation process to keep the work moving steadily, cleanly, and without surprises."], "steps": [
     {"t": "We Look at Your Site First", "d": "Every project starts with an on-site consultation. We walk your yard, evaluate the natural ground slope, check existing drainage pathways, and discuss what you want to build."},
     {"t": "Picking Stone, Colors, and Patterns", "d": "We bring out physical paver samples and color guides so you can see how different stone textures and border accents look against your home's siding."},
     {"t": "Digging and Base Prep (The Heavy Part)", "d": "We excavate down to solid subsoil, lay heavy woven geotextile fabric, and compact crushed stone base aggregate in controlled lifts into a rock-solid foundation."},
     {"t": "Setting Stone and Poly Sand", "d": "Every block and paver is set with care, edge pieces cut with diamond-blade saws, then locked with polymeric sand. We finish by washing down the surface and cleaning up completely."}]}
    cs = "".join(f'''<a class="county{rv(i+1)}" href="{county_href(c[0])}"><small>{c[2]}</small><h3>{E(c[1])}</h3><p>{E(c[4])}</p><span class="go">Learn more {ICON["arrow"]}</span></a>''' for i, c in enumerate(COUNTIES))
    body = f'''{phero("Learn about the best in <em>Delaware</em>", "Good hardscaping turns a plain backyard into space you actually use every day. We build patios, retaining walls, and outdoor kitchens that hold up over decades of foot traffic and freezing winters.", "patio-steps", [("Home", "index.html"), ("About Us", "")])}
<section class="section"><div class="wrap split"><div class="prose{rv()}"><span class="eyebrow">25 years in the dirt</span><h2>We handle <em>the whole job</em></h2>
<p style="margin-top:22px">We focus heavily on site prep, proper ground drainage, and clean masonry so your stonework looks right on day one and stays level ten years down the road. Finding a local builder who understands both heavy structural excavation and finished architectural stonework isn't always easy.</p>
<p>We handle the whole job, from grading and aggregate base compaction to custom border cuts and polymeric sand finishing. Whether you live in a quiet Wilmington subdivision or down near the beaches in coastal Sussex County, we shape custom outdoor spaces around your specific lot and how your family spends time outside.</p>{cta_buttons().replace("btn-ghost", "btn-line")}</div>
{photo("patio-wall-pillar-b", "Paver patio built by Delaware Creative Hardscaping", "", "Detail you can see on day one")}</div></section>
<section class="section alt"><div class="wrap">{head("More than two decades behind the shovel", "What works under local ground conditions, <em>and what fails</em>", "When we started out, stone options were simpler and heavy equipment was smaller, but the fundamental job hasn't changed: dig deep enough, pack the base until it doesn't move, and lay stone with careful attention to every joint.")}
<div class="bgrid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr))">{"".join(f'<div class="bcard{rv(i+1)}"><b>{E(p["t"])}</b><p>{E(p["d"])}</p></div>' for i, p in enumerate(pillars))}</div></div></section>
<section class="section dark"><div class="wrap">{head("What we build", "High-density pavers, natural flagstone, <em>structural blocks and stone veneer</em>", "Sourced from reliable manufacturers. Every feature we construct is built to handle local weather and heavy foot traffic without requiring endless maintenance.")}
<div class="bgrid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr))">{"".join(f'<div class="bcard{rv(i % 3 + 1)}"><b>{E(p["t"])}</b><p>{E(p["d"])}</p></div>' for i, p in enumerate(build))}</div></div></section>
<section class="section"><div class="wrap split flip">{photo("firepit-seatwall", "Stone fire pit with seating wall", "wide", "Built to last")}<div class="prose{rv()}"><span class="eyebrow">How we work and where we're headed</span><h2>Tough, great-looking hardscapes that <em>stand up to real life</em></h2>
<p style="margin-top:22px">Our mission is simple: build tough, great-looking hardscapes that stand up to real life, and treat homeowners fairly from start to finish. We show up on time, stick to proven site prep methods, and never skip the un-glamorous base work underneath the stone that keeps your patio from settling.</p>
<p>We plan to stay at the top of our trade across Delaware by holding fast to those principles, adopting better base prep methods while maintaining our focus on honest communication, fair dealing, and job sites left cleaner than we found them.</p></div></div></section>
{process_block(proc, dark=True)}
<section class="section"><div class="wrap">{head("Where you'll see our trucks", "Over 25 years of field experience, <em>across all three counties</em>", "We bring our excavation equipment, masonry tools, and hardscaping team straight to your site, whether you live in a historic neighborhood, a suburban subdivision, or near the southern beaches.")}<div class="counties">{cs}</div></div></section>
<section class="section dark"><div class="wrap">{head("Recent projects", "A few photos from <em>recent builds</em> around the state")}{mini_gallery()}</div></section>
{reviews_block()}{cta_band()}'''
    page("about.html", "about", "about-us_", body)

# =====================================================================  GALLERY
def build_gallery():
    items = "".join(f'<a href="assets/img/{n}-lg.webp" data-cat="{c}" data-cap="{E(cap)}"><picture><img src="assets/img/{n}-{"sm" if dims(n)[0] < 1100 else "sm"}.webp" alt="{E(cap)}" loading="lazy" decoding="async" width="{dims(n)[0]}" height="{dims(n)[1]}"></picture></a>' for n, c, cap in GALLERY)
    body = f'''{phero("Our hardscaping <em>gallery</em>", "Explore how Delaware Creative Hardscaping transforms outdoor spaces across Newark and surrounding areas. From custom patios and walkways to retaining walls and outdoor kitchens, our work showcases expert craftsmanship and durable materials.", "gazebo-night", [("Home", "index.html"), ("Gallery", "")])}
<section class="section"><div class="wrap">{head("Explore our hardscaping portfolio in Newark, DE", "Where craftsmanship <em>meets creativity</em>", "Browse the images to find inspiration for your own backyard transformation.")}
<div class="filters rv" role="group" aria-label="Filter photos"><button data-f="all" aria-pressed="true">All</button><button data-f="patios" aria-pressed="false">Paver Patios</button><button data-f="hard" aria-pressed="false">Hardscaping</button><button data-f="fire" aria-pressed="false">Outdoor Fire Pits</button></div>
<div class="masonry">{items}</div>
<div style="margin-top:48px" class="rv"><div class="video"><video preload="none" playsinline poster="assets/img/video-poster.webp" aria-label="Delaware Creative Hardscaping project video"><source src="assets/video/our-work.mp4" type="video/mp4"></video><button class="play" aria-label="Play video"><span>{ICON["play"]}</span></button></div></div></div></section>
{reviews_block(dark=True)}{cta_band()}'''
    page("gallery.html", "gallery", "gallery_", body)

# =====================================================================  CONTACT
def build_contact():
    body = f'''{phero("Let's build your <em>dream outdoor space</em>", "Want to upgrade your yard with something built to last? We help homeowners turn outdoor spaces into something special, from strong, stylish patios to driveways and custom outdoor living areas, on time and with care.", "kitchen-night", [("Home", "index.html"), ("Contact Us", "")], ctas=False)}
<section class="section"><div class="wrap split" style="align-items:start">
<div><div class="head rv"><span class="eyebrow">Get in touch</span><h2>Ready to build your <em>dream outdoor space?</em></h2><p class="lead">With over 24 years of experience in Newark and nearby areas, we know what works and what lasts.</p></div>
<div class="cinfo rv d1"><a class="cline" href="{PHONE_HREF}">{ICON["phone"]}<span><small>Call us</small><b>{PHONE}</b></span></a>
<a class="cline" href="mailto:{EMAIL}">{ICON["mail"]}<span><small>Email us</small><b>{EMAIL}</b></span></a>
<div class="cline">{ICON["pin"]}<span><small>Location</small><b>{ADDR1}, {ADDR2}</b></span></div>
<div class="cline">{ICON["tag"]}<span><small>Financing</small><b>We now offer financing</b></span></div></div></div>
{form_box("Request a free estimate", "Fill out the form and one of our friendly experts will be in touch to kick off your project.")}</div></section>
<section class="section alt" style="padding-top:0"><div class="wrap"><div class="map rv"><iframe title="Map to Delaware Creative Hardscaping" src="{MAP}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div></section>
<section class="section dark"><div class="wrap">{head("Take a look at some of our work in Newark, DE", "Each photo tells a story of <em>creativity, care and craftsmanship</em>", "From intricate paver designs and functional retaining walls to cozy fire pit setups and elegant outdoor kitchens.")}{mini_gallery()}</div></section>
{reviews_block()}'''
    page("contact.html", "contact", "contact-us_", body, extra_head=schema())

if __name__ == "__main__":
    build_home(); build_services(); [build_service(s) for s in SERVICES]; [build_county(c) for c in COUNTIES]
    build_areas(); build_about(); build_gallery(); build_contact()
    for f, h in PAGES.items(): (ROOT / f).write_text(h, encoding="utf-8")
    print(f"{len(PAGES)} páginas generadas:", ", ".join(sorted(PAGES)))
