#!/usr/bin/env python3
"""Generate the site's illustrative facade imagery as clean, scalable SVG.

Everything the site renders is vector: no binary assets, no external image
requests, sharp on any display and a few hundred bytes over the wire.
Swap any file for a real photograph of the same aspect ratio when the client
photography is ready.
"""
import os, random

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "img")
W, H = 800, 600

PALETTES = {
    "blue":   ("#0B2A44", "#123E60", "#1D5C8A", "#5EA9D8", "#0B5FA5"),
    "slate":  ("#1B2733", "#26343F", "#3C4E5C", "#8FA6B8", "#5C7285"),
    "bronze": ("#2A2018", "#3E2E20", "#6B4A2C", "#C89B6A", "#9A6B3C"),
    "green":  ("#102A24", "#173B32", "#255A4B", "#6FBFA4", "#1F7A62"),
    "grey":   ("#20262C", "#2C343B", "#465158", "#A9B6BF", "#6C7A85"),
    "white":  ("#4A5763", "#6B7885", "#9BA8B4", "#E4EAEF", "#B9C5CF"),
    "red":    ("#2E1618", "#432022", "#772F33", "#D98A83", "#A33A38"),
    "teal":   ("#0D2A30", "#134048", "#1D6470", "#6FC2CF", "#1D7E8C"),
}
ACCENT = "#FF6A13"


def head(extra=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
            f'width="{W}" height="{H}" role="img">{extra}')


def defs(p, key):
    d = [f'<defs>',
         f'<linearGradient id="sky{key}" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="{p[0]}"/><stop offset="1" stop-color="{p[1]}"/></linearGradient>',
         f'<linearGradient id="glass{key}" x1="0" y1="0" x2="1" y2="1">'
         f'<stop offset="0" stop-color="{p[3]}" stop-opacity=".85"/>'
         f'<stop offset=".55" stop-color="{p[2]}" stop-opacity=".9"/>'
         f'<stop offset="1" stop-color="{p[1]}"/></linearGradient>',
         f'<linearGradient id="sweep{key}" x1="0" y1="0" x2="1" y2="1">'
         f'<stop offset="0" stop-color="#ffffff" stop-opacity=".22"/>'
         f'<stop offset="1" stop-color="#ffffff" stop-opacity="0"/></linearGradient>',
         '</defs>']
    return "".join(d)


def facade(p, key, rows, cols, x0=60, y0=40, x1=740, y1=520, glazed=0.55, rnd=None):
    """A panelised elevation: mullions, transoms and a scatter of tinted units."""
    rnd = rnd or random.Random(1)
    out = [f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{p[2]}"/>']
    cw = (x1 - x0) / cols
    ch = (y1 - y0) / rows
    for r in range(rows):
        for c in range(cols):
            x = x0 + c * cw
            y = y0 + r * ch
            roll = rnd.random()
            if roll < glazed:
                fill = f'url(#glass{key})'
            elif roll < glazed + 0.12:
                fill = p[4]
            elif roll < glazed + 0.18:
                fill = p[3]
            else:
                fill = p[1]
            out.append(f'<rect x="{x+2:.1f}" y="{y+2:.1f}" width="{cw-4:.1f}" '
                       f'height="{ch-4:.1f}" fill="{fill}"/>')
            if roll < glazed:
                out.append(f'<path d="M{x+4:.1f} {y+ch-4:.1f} L{x+cw*0.7:.1f} {y+4:.1f} '
                           f'L{x+cw*0.95:.1f} {y+4:.1f} L{x+4:.1f} {y+ch*0.75:.1f} Z" '
                           f'fill="#ffffff" opacity=".10"/>')
    # mullions and transoms
    for c in range(cols + 1):
        x = x0 + c * cw
        out.append(f'<rect x="{x-2.5:.1f}" y="{y0}" width="5" height="{y1-y0}" fill="{p[4]}" opacity=".9"/>')
    for r in range(rows + 1):
        y = y0 + r * ch
        out.append(f'<rect x="{x0}" y="{y-2:.1f}" width="{x1-x0}" height="4" fill="{p[4]}" opacity=".65"/>')
    return "".join(out)


def sweep(key):
    return (f'<path d="M0 {H} L{W*0.55:.0f} 0 L{W:.0f} 0 L{W*0.35:.0f} {H} Z" '
            f'fill="url(#sweep{key})"/>')


def operative(x, y, s=1.0):
    """A sprayer figure in hi-vis — gives the elevations human scale and a focal point."""
    return (
        f'<g transform="translate({x},{y}) scale({s})">'
        # spray fan, drawn first so the gun sits over it
        f'<defs><linearGradient id="fan{int(x)}{int(y)}" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0" stop-color="#ffffff" stop-opacity=".55"/>'
        f'<stop offset="1" stop-color="#ffffff" stop-opacity="0"/></linearGradient></defs>'
        f'<path d="M34 4 L86 -18 L86 26 Z" fill="url(#fan{int(x)}{int(y)})"/>'
        # legs
        f'<path d="M-10 40 h8 v30 h-8z" fill="#1E2A34"/>'
        f'<path d="M2 40 h8 v30 h-8z" fill="#1E2A34"/>'
        f'<rect x="-12" y="68" width="12" height="6" rx="2" fill="#0E161D"/>'
        f'<rect x="0" y="68" width="12" height="6" rx="2" fill="#0E161D"/>'
        # hi-vis torso with reflective banding
        f'<path d="M-14 2 q0 -8 8 -8 h12 q8 0 8 8 v34 q0 6 -6 6 h-16 q-6 0 -6 -6z" fill="{ACCENT}"/>'
        f'<rect x="-14" y="20" width="28" height="4" fill="#FFF4EA" opacity=".9"/>'
        f'<rect x="-14" y="28" width="28" height="4" fill="#FFF4EA" opacity=".9"/>'
        # arm to the gun
        f'<path d="M8 6 L34 0" stroke="{ACCENT}" stroke-width="9" stroke-linecap="round"/>'
        # spray gun
        f'<path d="M30 -4 h12 v8 h-12z" fill="#141E27"/>'
        f'<path d="M33 4 l-3 10 h7 l2 -10z" fill="#141E27"/>'
        # head and hard hat
        f'<circle cx="-1" cy="-9" r="8" fill="#E8D3C0"/>'
        f'<path d="M-11 -12 a10 10 0 0 1 20 0z" fill="#F2C230"/>'
        f'<rect x="-13" y="-13" width="24" height="3.5" rx="1.75" fill="#F2C230"/>'
        f'</g>')


def write(name, body, label):
    svg = head(f'<title>{label}</title>') + body + '</svg>'
    with open(os.path.join(OUT, name), "w") as f:
        f.write(svg)


def elevation(name, pal, label, rows=6, cols=8, glazed=.55, seed=1,
              figure=None, extra="", ground=True):
    p = PALETTES[pal]
    key = name.replace('-', '').replace('.svg', '')
    rnd = random.Random(seed)
    body = [defs(p, key), f'<rect width="{W}" height="{H}" fill="url(#sky{key})"/>']
    body.append(facade(p, key, rows, cols, glazed=glazed, rnd=rnd))
    body.append(extra)
    if ground:
        body.append(f'<rect x="0" y="520" width="{W}" height="80" fill="{p[0]}"/>')
        body.append(f'<rect x="0" y="520" width="{W}" height="5" fill="{p[4]}" opacity=".6"/>')
    if figure:
        body.append(operative(*figure))
    body.append(sweep(key))
    write(name, "".join(body), label)


# ---- hero -----------------------------------------------------------------
p = PALETTES["blue"]
hero = [defs(p, "hero"), f'<rect width="{W}" height="{H}" fill="url(#skyhero)"/>',
        facade(p, "hero", 7, 9, glazed=.62, rnd=random.Random(7)),
        # mast climber / access platform
        f'<g><rect x="120" y="250" width="300" height="12" fill="#1A2A36"/>'
        f'<rect x="120" y="262" width="300" height="6" fill="{ACCENT}"/>'
        f'<rect x="126" y="180" width="8" height="82" fill="#1A2A36"/>'
        f'<rect x="406" y="180" width="8" height="82" fill="#1A2A36"/>'
        f'<rect x="126" y="180" width="288" height="7" fill="#1A2A36"/></g>',
        operative(250, 186, 1.05),
        f'<rect x="0" y="520" width="{W}" height="80" fill="{p[0]}"/>',
        sweep("hero")]
write("hero-facade.svg", "".join(hero), "Operatives spray-repairing a curtain wall elevation from an access platform")

# ---- service imagery -------------------------------------------------------
elevation("svc-onsite-spraying.svg", "blue", "On-site spray repair in progress on a glazed elevation",
          rows=5, cols=7, glazed=.6, seed=11, figure=(560, 330, .95))
elevation("svc-curtain-wall.svg", "teal", "Curtain wall and rainscreen panel elevation",
          rows=7, cols=6, glazed=.7, seed=12)
elevation("svc-glass.svg", "slate", "Glazed shopfront with scratch damage being polished out",
          rows=3, cols=4, glazed=.85, seed=13, figure=(600, 340, 1.0))
elevation("svc-industrial-cladding.svg", "grey", "Profiled industrial cladding and roller shutter doors",
          rows=9, cols=3, glazed=.12, seed=14)
elevation("svc-shopfront.svg", "bronze", "Retail shopfront recoated in a new brand colour",
          rows=3, cols=5, glazed=.6, seed=15)
elevation("svc-intumescent.svg", "red", "Structural steelwork receiving intumescent coating",
          rows=6, cols=7, glazed=.25, seed=16, figure=(200, 330, .95))
elevation("svc-composite.svg", "white", "Composite panel repair to a clean-room elevation",
          rows=6, cols=5, glazed=.3, seed=17)
elevation("svc-anodised.svg", "grey", "Anodised aluminium framing repair",
          rows=5, cols=9, glazed=.5, seed=18)
elevation("svc-ceilings.svg", "white", "Suspended ceiling grid restoration in a commercial interior",
          rows=4, cols=6, glazed=.2, seed=19)
elevation("svc-cleaning.svg", "green", "Restorative clean to a stone and glass facade",
          rows=6, cols=6, glazed=.55, seed=20, figure=(150, 330, .9))
elevation("facility.svg", "slate", "In-house eight-metre spray booth and curing facility",
          rows=4, cols=4, glazed=.35, seed=21, figure=(420, 320, 1.1))
elevation("training.svg", "blue", "Training bay with practical spray and glass repair rigs",
          rows=4, cols=5, glazed=.45, seed=22, figure=(230, 320, 1.0))
elevation("about-facility.svg", "teal", "ARS UK operatives working on a commercial elevation",
          rows=6, cols=8, glazed=.6, seed=23, figure=(520, 320, 1.0))

# ---- portfolio -------------------------------------------------------------
projects = [
    ("project-01.svg", "blue",  "Curtain wall colour change to a City office tower", 8, 7, .68),
    ("project-02.svg", "grey",  "Distribution centre cladding recoating", 10, 3, .1),
    ("project-03.svg", "bronze","Flagship retail shopfront rebrand", 3, 5, .55),
    ("project-04.svg", "teal",  "Rainscreen panel repair to a residential development", 7, 6, .45),
    ("project-05.svg", "white", "Hospital atrium suspended ceiling restoration", 4, 6, .25),
    ("project-06.svg", "slate", "Glass scratch removal across a station concourse", 3, 4, .85),
    ("project-07.svg", "red",   "Intumescent coating to exposed structural steel", 6, 7, .2),
    ("project-08.svg", "green", "Restorative clean and recoat of a listed facade", 6, 6, .5),
    ("project-09.svg", "grey",  "Anodised framing repair to an airport terminal", 5, 9, .55),
    ("project-10.svg", "blue",  "Dilapidations spray package for a let office floor", 6, 8, .6),
    ("project-11.svg", "white", "Composite panel repairs to a food production facility", 6, 5, .3),
    ("project-12.svg", "teal",  "Balustrade and roof light glass repairs", 4, 7, .8),
]
for i, (name, pal, label, rows, cols, glazed) in enumerate(projects):
    fig = (620, 330, .85) if i % 3 == 0 else None
    elevation(name, pal, label, rows=rows, cols=cols, glazed=glazed, seed=100 + i, figure=fig)

print("generated", len(os.listdir(OUT)), "files")
