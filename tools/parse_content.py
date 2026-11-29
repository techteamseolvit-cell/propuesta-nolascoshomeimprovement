#!/usr/bin/env python3
"""Extrae el contenido ORIGINAL de delawarecreativehardscaping.com (texto descargado por página) a content.json.
Uso: python3 tools/parse_content.py <carpeta_con_txt> content.json
Solo reorganiza el texto existente; no se inventa contenido."""
import re, json, sys, pathlib
SRC = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(sys.argv[2])
SERV = {
 'hardscaping':'services_hardscaping-newark-de_','patios-walkways':'services_patio-and-walkway-installation-newark-de_',
 'pool-decking':'services_pool-decking-newark-de_','retaining-walls':'services_retaining-wall-installation-newark-de_',
 'driveways':'services_driveway-installation-newark-de_','outdoor-kitchens':'services_outdoor-kitchen-builder-newark-de_',
 'outdoor-firepits':'services_outdoor-firepit-installation-newark-de_','concrete':'services_concrete-services-newark-de_'}
COUNTY = {'new-castle':'new-castle-county-de_','kent':'kent-county-de_','sussex':'sussex-county_'}
LABELS = {  # lineas "Etiqueta Texto" sin separador: se parten por etiqueta conocida
 'patios-walkways':['Increased Home Value','Improved Functionality','Weather-Resistant Surfaces','Low Maintenance','Personalized Outdoor Living'],
 'driveways':['Stronger Curb Appeal','Added Property Value','Lower Maintenance','Custom Designs','Improved Functionality'],
 'kent':['Local Knowledge, Strong Reputation','24 Years of Experience','Custom Designs, No Templates','Premium Materials, Expert Craftsmanship'],
 'sussex':['Local Expertise & Reputation','24 Years of Experience','Custom Solutions','Skilled Team & Quality Materials']}
EMO = re.compile(r'^[^\w“"‘\']+')

def raw(f):
    t = re.sub(r'Trustindex verifies[^\n]*', '', (SRC/(f+'.txt')).read_text())
    lines = [l.strip() for l in t.split('\n') if l.strip()]
    start = next((max(0, n-3) for n, l in enumerate(lines) if len(l) > 120), 0)
    out = []
    for l in lines[start:]:
        if l == 'Testimonials': break
        if re.match(r'^[,.’\')]', l) or (out and re.match(r'^[a-z]', l)):
            out[-1] += ('' if l[0] in ",.’')" else ' ') + l
        else: out.append(l)
    return [re.sub(r'\s+', ' ', l).replace(' ,', ',').replace(' .', '.') for l in out]

def pairs(lines): return [{'t': lines[i], 'd': lines[i+1]} for i in range(0, len(lines)-1, 2)]
def split_item(l, key):
    l = EMO.sub('', l).strip().replace('..', '.')
    for lab in LABELS.get(key, []):
        if l.startswith(lab): return {'t': lab, 'd': l[len(lab):].strip()}
    if ':' in l[:60]:
        a, b = l.split(':', 1); return {'t': a.strip(), 'd': b.strip()}
    return {'t': l, 'd': ''}

def common(L, key, gallery):
    d = {}
    git = L.index('Get In Touch!') if 'Get In Touch!' in L else None
    hiw = L.index('How it works')
    d['h1'], d['intro'] = L[0], L[1]
    # process
    tail = L[hiw+1:]
    if gallery: d['gallery'] = {'h': tail[-2], 'p': tail[-1]}; tail = tail[:-2]
    steps = pairs(tail[-8:]); d['process'] = {'h': tail[0], 'intro': tail[1:-8], 'steps': steps}
    return d, git, hiw

def service(key, f):
    L = raw(f); d, git, hiw = common(L, key, True)
    if git is None:  # pagina Hardscaping: secciones H2+parrafo seguidas
        ci = L.index('Call Now'); wi = L.index('25 Years Working the Local Soil')
        body = [l for l in L[ci+1:wi] if l != 'Request a Free Estimate']
        d['sections'] = [{'h': body[i], 'p': body[i+1]} for i in range(0, len(body)-1, 2)]
        why = L[wi:hiw]; d['why'] = {'h': why[0], 'intro': why[1:-8], 'items': pairs(why[-8:])}
        return d
    main = L[4:git]
    # headings in main = short lines w/o final period followed by a long line
    hd = [i for i, l in enumerate(main) if len(l) <= 95 and not l.endswith(('.', ':')) and i+1 < len(main) and len(main[i+1]) > 100]
    a_i = hd[0]; b_i = next((i for i, l in enumerate(main) if i > a_i and re.match(r'(Why|What)', l) and len(l) <= 95 and not l.endswith('.')), None)
    A = main[a_i:b_i] if b_i else main[a_i:]
    sec = {'h': A[0], 'p': [], 'bul': []}
    for l in A[1:]:
        (sec['bul'] if (len(l) < 62 and not l.endswith('.') and sec['p'] and sec['p'][-1].endswith(':')) or (sec['bul'] and len(l) < 62 and not l.endswith('.')) else sec['p']).append(l)
    d['main'] = sec
    if b_i:
        B = main[b_i:]; is_item = lambda l: bool(EMO.match(l)) or ':' in l[:60] or any(l.startswith(x) for x in LABELS.get(key, []))
        k0 = next(i for i in range(1, len(B)) if is_item(B[i])); items = B[k0:-1]
        d['benefits'] = {'h': B[0], 'intro': B[1:k0], 'items': [split_item(x, key) for x in items], 'close': B[-1]}
    why = L[git+1:hiw]
    d['why'] = {'h': why[0], 'intro': why[1:-8], 'items': pairs(why[-8:])}
    return d

def county(key, f):
    L = raw(f); d, git, hiw = common(L, key, False)
    ci = L.index('Call Now')
    # bloque 1: H2 + paras hasta 'What we offer'
    wo = L.index('What we offer')
    d['about'] = {'h': L[ci+1], 'p': L[ci+2:wo]}
    rest = L[wo+1:]
    wi = next(i for i, l in enumerate(rest) if l.startswith('Why Choose'))
    svc = [l for l in rest[:wi] if l != 'Learn more']
    d['services'] = {'h': svc[0], 'intro': svc[1], 'items': pairs(svc[2:])}
    why = [l for l in rest[wi:] if l != 'Learn more']
    hi = L.index('How it works'); why = L[L.index(rest[wi]):hi]
    items = why[-4:] if key == 'new-castle' else why[-4:]
    has_tag = not EMO.match(why[2]) and ':' not in why[2][:60]
    k0 = 3 if has_tag else 2
    d['why'] = {'h': why[0], 'intro': [why[1]], 'tag': why[2] if has_tag else '', 'items': [split_item(x, key) for x in why[k0:]]}
    return d

data = {'services': {k: service(k, f) for k, f in SERV.items()}, 'counties': {k: county(k, f) for k, f in COUNTY.items()}}
OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1))
for k, v in data['services'].items(): print(k, '| bul', len(v.get('main',{}).get('bul',[])), '| ben', len(v.get('benefits', {}).get('items', [])), '| why', len(v['why']['items']), '| steps', len(v['process']['steps']))
for k, v in data['counties'].items(): print(k, '| svc', len(v['services']['items']), '| why', len(v['why']['items']), '| steps', len(v['process']['steps']), v['why']['items'][:1])
