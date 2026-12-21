"""Graphical abstracts for chilperic.github.io.

Each abstract is a hand-built SVG (1200 x 675) written by a function below.
Run from the repository root:

    python3 tools/abstracts.py

Outputs go to assets/abstracts/<name>.svg. The drawings are schematic: no
curve or count in them is a computed result unless a caption says so.
"""
from __future__ import annotations

import math
from pathlib import Path

W, H = 1200, 675
OUT = Path(__file__).resolve().parent.parent / "assets" / "abstracts"

SANS = "Inter, 'Helvetica Neue', Arial, sans-serif"
INK = "#14212b"
MUTED = "#4b5b66"
NIGHT0, NIGHT1 = "#0b1726", "#18324b"
PAPER = "#ffffff"
LEAF = "#2f8f5b"
LEAF_D = "#1f6b42"
WATER = "#3d8fd6"
NITRATE = "#d9822b"
HEAT = "#d6573d"
CARBON = "#5c6bc0"
SOIL1, SOIL2 = "#8a6243", "#5e4430"


def svg(body: str, title: str, desc: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">
<title id="t">{title}</title>
<desc id="d">{desc}</desc>
<defs>
  <linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{NIGHT0}"/><stop offset="1" stop-color="{NIGHT1}"/></linearGradient>
  <linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity=".16"/><stop offset="1" stop-color="#ffffff" stop-opacity=".05"/></linearGradient>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fb8dc" stop-opacity=".45"/><stop offset=".7" stop-color="#f3c66b" stop-opacity=".22"/><stop offset="1" stop-color="#f3c66b" stop-opacity=".05"/></linearGradient>
  <linearGradient id="soil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SOIL1}"/><stop offset="1" stop-color="{SOIL2}"/></linearGradient>
  <linearGradient id="leafg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5fb06f"/><stop offset="1" stop-color="{LEAF_D}"/></linearGradient>
  <marker id="ah" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker>
  <marker id="ahw" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#ffffff"/></marker>
  <filter id="soft" x="-10%" y="-10%" width="120%" height="120%"><feDropShadow dx="0" dy="6" stdDeviation="9" flood-color="#000" flood-opacity=".28"/></filter>
</defs>
<g font-family="{SANS}">
<rect width="{W}" height="{H}" fill="url(#night)"/>
{body}
</g>
</svg>
"""


def text(x, y, s, size=15, fill=INK, weight=400, anchor="start", style=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}" {style}>{s}</text>')


def card(x, y, w, h, r=16):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{PAPER}" filter="url(#soft)"/>'


def header(title, sub):
    return (text(48, 62, title, 30, "#ffffff", 650) +
            text(48, 92, sub, 16.5, "#c9d6e2", 400))


def footer(s):
    return text(48, H - 22, s, 13, "#9fb2c3", 400)


# --------------------------------------------------------------------------
# Shared plant drawing: a soil-plant column under its weather
# --------------------------------------------------------------------------

def leaflet(cx, cy, ang, L=34, w=13, fill="url(#leafg)"):
    """A compound-leaf leaflet: pointed ovate blade with a midrib."""
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    px, py = -uy, ux
    tip = (cx + ux * L, cy + uy * L)
    c1 = (cx + ux * L * .35 + px * w, cy + uy * L * .35 + py * w)
    c2 = (cx + ux * L * .35 - px * w, cy + uy * L * .35 - py * w)
    d = (f"M{cx:.1f},{cy:.1f} Q{c1[0]:.1f},{c1[1]:.1f} {tip[0]:.1f},{tip[1]:.1f} "
         f"Q{c2[0]:.1f},{c2[1]:.1f} {cx:.1f},{cy:.1f}z")
    return (f'<path d="{d}" fill="{fill}" stroke="{LEAF_D}" stroke-width="1"/>'
            f'<path d="M{cx:.1f},{cy:.1f} L{tip[0]:.1f},{tip[1]:.1f}" stroke="#d8efd9" stroke-width=".9" opacity=".8"/>')


def compound_leaf(x, y, ang, n=3, L=26):
    """Pinnate leaf (tomato-like): rachis with paired leaflets and a terminal one."""
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    out = []
    length = 14 + n * 22
    ex, ey = x + ux * length, y + uy * length
    out.append(f'<path d="M{x:.1f},{y:.1f} L{ex:.1f},{ey:.1f}" stroke="{LEAF_D}" stroke-width="2"/>')
    for i in range(n):
        t = 14 + i * 22
        bx, by = x + ux * t, y + uy * t
        out.append(leaflet(bx, by, ang - 50, L * (0.8 + 0.08 * i), 13))
        out.append(leaflet(bx, by, ang + 50, L * (0.8 + 0.08 * i), 13))
    out.append(leaflet(ex, ey, ang, L * 1.1, 14))
    return "".join(out)


def roots(x0, y0, depth, spread, seed=3):
    """Taproot with laterals that thin with order."""
    out = [f'<path d="M{x0},{y0} C{x0+4},{y0+depth*.35} {x0-6},{y0+depth*.7} {x0+2},{y0+depth}" '
           f'stroke="#f0e2c8" stroke-width="3.2" fill="none" stroke-linecap="round"/>']
    import random
    rnd = random.Random(seed)
    for i in range(9):
        t = 0.1 + i * 0.095
        yy = y0 + depth * t
        side = 1 if i % 2 == 0 else -1
        ln = spread * (1 - t * 0.55) * (0.75 + rnd.random() * 0.35)
        ex = x0 + side * ln
        ey = yy + ln * 0.35
        mx = x0 + side * ln * 0.5
        out.append(f'<path d="M{x0},{yy:.1f} Q{mx:.1f},{yy+4:.1f} {ex:.1f},{ey:.1f}" stroke="#eadbbf" '
                   f'stroke-width="{2.2-t*1.3:.2f}" fill="none" stroke-linecap="round"/>')
        for k in range(2):
            s = 0.45 + k * 0.3
            sx = x0 + side * ln * s
            sy = yy + ln * 0.35 * s * s + 2
            out.append(f'<path d="M{sx:.1f},{sy:.1f} l{side*10:.1f},{9+k*3}" stroke="#e3d3b4" stroke-width=".9" fill="none"/>')
    return "".join(out)


def tomato_plant(x, ground, height=250):
    top = ground - height
    out = [f'<path d="M{x},{ground} C{x-6},{ground-height*.4} {x+8},{ground-height*.7} {x-2},{top}" '
           f'stroke="{LEAF_D}" stroke-width="5" fill="none" stroke-linecap="round"/>']
    nodes = [(0.2, -1, 205), (0.34, 1, -25), (0.48, -1, 200), (0.62, 1, -20), (0.75, -1, 210), (0.87, 1, -30)]
    for t, side, ang in nodes:
        ny = ground - height * t
        nx = x + (3 if side > 0 else -3)
        out.append(compound_leaf(nx, ny, ang, n=3 if t < .8 else 2, L=24 if t < .8 else 20))
    out.append(leaflet(x - 2, top, -95, 22, 8))
    out.append(leaflet(x - 2, top, -60, 18, 7))
    # truss of fruit
    tx, ty = x + 6, ground - height * 0.42
    out.append(f'<path d="M{tx},{ty} q14,8 22,22" stroke="{LEAF_D}" stroke-width="1.6" fill="none"/>')
    for dx, dy, r in [(22, 27, 9), (33, 19, 7.5), (13, 34, 7)]:
        out.append(f'<circle cx="{tx+dx}" cy="{ty+dy}" r="{r}" fill="#d9472f" stroke="#9e2f1e" stroke-width="1"/>'
                   f'<circle cx="{tx+dx-2.5}" cy="{ty+dy-2.5}" r="{r*.28:.1f}" fill="#ffffff" opacity=".45"/>')
    # flowers
    for fx, fy in [(x - 14, ground - height * .7), (x + 12, ground - height * .8)]:
        for k in range(5):
            a = k * 72
            out.append(f'<ellipse cx="{fx+4*math.cos(math.radians(a)):.1f}" cy="{fy+4*math.sin(math.radians(a)):.1f}" '
                       f'rx="3.2" ry="1.6" transform="rotate({a} {fx+4*math.cos(math.radians(a)):.1f} {fy+4*math.sin(math.radians(a)):.1f})" fill="#f4d03f"/>')
    return "".join(out)


def soil_column(x, y, w, h, ground_frac=0.48):
    """Glass column: weather on top, plant, two soil layers with water and nitrate."""
    g = y + h * ground_frac
    mid = g + (y + h - g) * 0.5
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="url(#glass)" stroke="#ffffff" stroke-opacity=".35"/>']
    out.append(f'<clipPath id="col"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22"/></clipPath>')
    out.append(f'<g clip-path="url(#col)">')
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{g-y}" fill="url(#sky)"/>')
    out.append(f'<rect x="{x}" y="{g}" width="{w}" height="{mid-g}" fill="#8f6748"/>')
    out.append(f'<rect x="{x}" y="{mid}" width="{w}" height="{y+h-mid}" fill="#654a35"/>')
    out.append(f'<path d="M{x},{mid} L{x+w},{mid}" stroke="#ffffff" stroke-opacity=".35" stroke-dasharray="5 5"/>')
    # soil texture
    import random
    rnd = random.Random(11)
    for _ in range(140):
        px = x + rnd.random() * w
        py = g + 6 + rnd.random() * (y + h - g - 10)
        out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{0.8+rnd.random()*1.6:.1f}" fill="#000" opacity=".13"/>')
    out.append(roots(x + w * 0.5, g, (y + h - g) * 0.86, w * 0.36))
    # water films and nitrate
    for _ in range(22):
        px = x + 14 + rnd.random() * (w - 28)
        py = g + 10 + rnd.random() * (y + h - g - 20)
        out.append(f'<path d="M{px:.1f},{py-4:.1f} q3.6,5 0,8 q-3.6,-3 0,-8z" fill="{WATER}" opacity=".9"/>')
    for _ in range(16):
        px = x + 14 + rnd.random() * (w - 28)
        py = g + 8 + rnd.random() * (mid - g - 4)
        out.append(f'<rect x="{px:.1f}" y="{py:.1f}" width="5" height="5" fill="{NITRATE}" transform="rotate(45 {px+2.5:.1f} {py+2.5:.1f})"/>')
    out.append(tomato_plant(x + w * 0.5, g, (g - y) * 0.8))
    # xylem path highlighted
    out.append(f'<path d="M{x+w*.5+1},{y+h-34} L{x+w*.5+1},{g} C{x+w*.5-5},{g-(g-y)*.32} {x+w*.5+6},{g-(g-y)*.56} {x+w*.5},{g-(g-y)*.62}" '
               f'stroke="{WATER}" stroke-width="2.2" fill="none" stroke-dasharray="1 5" stroke-linecap="round"/>')
    out.append("</g>")
    return "".join(out), g, mid


# --------------------------------------------------------------------------
# 1. Plant Logic & Trait Design
# --------------------------------------------------------------------------

def plant_logic():
    b = [header("Which traits help a plant under climate stress, and can it reach them?",
                "A soil-to-leaf season model and a C₃→C₄ leaf model, tested with predictions fixed before each run")]
    # weather strip: seasons differ
    sx, sy = 48, 120
    b.append(text(sx, sy + 13, "seasons differ", 13.5, "#f3c66b", 600))
    cols = ["#e8b04b", "#e8b04b", "#6aa6d8", "#e8b04b", "#d97a4b", "#6aa6d8", "#e8b04b", "#d97a4b", "#6aa6d8", "#e8b04b"]
    for i, c in enumerate(cols):
        b.append(f'<rect x="{sx+112+i*22}" y="{sy}" width="18" height="18" rx="3" fill="{c}" opacity=".9"/>')
    b.append(text(sx + 112 + 10 * 22 + 8, sy + 13, "dry · hot · wet", 13, "#c9d6e2"))
    col, g, mid = soil_column(48, 150, 330, 470)
    b.append(col)
    # labels on the column
    lab = lambda x, y, s, c="#ffffff": text(x, y, s, 13.5, c, 600)
    b.append(lab(60, 176, "weather, day by day"))
    b.append(lab(300, 206, "leaf"))
    b.append(lab(270, g - 10, "xylem", "#9fd0ff"))
    b.append(lab(60, g + 22, "soil layer 1"))
    b.append(lab(60, mid + 22, "soil layer 2"))
    b.append(lab(250, g + 22, "nitrate", "#ffc489"))
    b.append(lab(250, mid + 22, "water", "#9fd0ff"))
    b.append(lab(184, 606, "roots cost carbon", "#f0e2c8"))
    # three cards
    cx, cw = 420, 732
    # card 1: price or limit
    y1 = 150
    b.append(card(cx, y1, cw, 150))
    b.append(text(cx + 24, y1 + 34, "1  Price or limit", 19, INK, 700))
    b.append(text(cx + 24, y1 + 58, "Does a nitrogen price choose the same plant as a hard nitrogen budget?", 14.5, MUTED))
    # two small flows
    def pill(x, y, w, s, fill, fc="#fff"):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="15" fill="{fill}"/>' +
                text(x + w / 2, y + 20, s, 13.5, fc, 600, "middle"))
    b.append(pill(cx + 24, y1 + 78, 150, "season model", "#e7eef4", INK))
    b.append(f'<path d="M{cx+178},{y1+93} L{cx+214},{y1+93}" stroke="{MUTED}" stroke-width="2" marker-end="url(#ah)"/>')
    b.append(pill(cx + 220, y1 + 78, 210, "score B − π(N − N₀)", "#c0623a"))
    b.append(pill(cx + 220, y1 + 112, 210, "best B with D_N ≤ supply", "#2d6fa8"))
    b.append(f'<path d="M{cx+178},{y1+97} L{cx+214},{y1+124}" stroke="{MUTED}" stroke-width="2" marker-end="url(#ah)"/>')
    b.append(text(cx + 452, y1 + 98, "price: a different plant", 14.5, "#c0623a", 650))
    b.append(text(cx + 452, y1 + 132, "limit: the plant the soil can feed", 14.5, "#2d6fa8", 650))
    # card 2: reliability
    y2 = 318
    b.append(card(cx, y2, cw, 132))
    b.append(text(cx + 24, y2 + 34, "2  Reliability", 19, INK, 700))
    b.append(text(cx + 24, y2 + 58, "Traits are fixed first; the plant then meets seasons it was not chosen on.", 14.5, MUTED))
    for i in range(16):
        fill = "#2f8f5b" if i not in (6, 13) else "#ffffff"
        stroke = "#2f8f5b" if i not in (6, 13) else "#c0623a"
        b.append(f'<rect x="{cx+24+i*26}" y="{y2+80}" width="20" height="20" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
    b.append(text(cx + 24 + 16 * 26 + 12, y2 + 89, "unseen seasons:", 13.5, MUTED))
    b.append(text(cx + 24 + 16 * 26 + 12, y2 + 107, "does it meet every limit?", 13.5, MUTED))
    # card 3: route
    y3 = 468
    b.append(card(cx, y3, cw, 152))
    b.append(text(cx + 24, y3 + 34, "3  Route", 19, INK, 700))
    b.append(text(cx + 24, y3 + 58, "Do single steps, each raising uptake, lead from a C₃ leaf to a C₄ leaf?", 14.5, MUTED))
    pts = [(cx + 70, y3 + 118), (cx + 200, y3 + 100), (cx + 330, y3 + 112), (cx + 460, y3 + 88), (cx + 590, y3 + 96)]
    b.append(f'<path d="M{pts[0][0]},{pts[0][1]+10} C{cx+160},{y3+150} {cx+250},{y3+66} {cx+330},{y3+122} '
             f'S{cx+520},{y3+70} {pts[4][0]+40},{y3+80}" stroke="#d5dde3" stroke-width="12" fill="none" stroke-linecap="round"/>')
    for i, (px, py) in enumerate(pts):
        b.append(f'<circle cx="{px}" cy="{py}" r="8" fill="{["#2f8f5b","#5d9f6a","#9a8a3c","#b8742f","#7b4fa0"][i]}" stroke="#fff" stroke-width="2"/>')
        if i:
            b.append(f'<path d="M{pts[i-1][0]+10},{pts[i-1][1]} L{px-11},{py}" stroke="{INK}" stroke-width="1.6" marker-end="url(#ah)"/>')
    b.append(text(pts[0][0], pts[0][1] + 28, "C₃ leaf", 13.5, INK, 650, "middle"))
    b.append(text(pts[2][0], pts[2][1] + 28, "C₃–C₄ intermediate", 13.5, INK, 650, "middle"))
    b.append(text(pts[4][0], pts[4][1] + 28, "C₄ leaf", 13.5, INK, 650, "middle"))
    b.append(footer("Schematic. Results so far are model results; none has yet been tested on plants. Research in progress, HHU Düsseldorf."))
    return svg("".join(b), "Plant Logic and Trait Design: graphical abstract",
               "A glass soil-plant column under changing seasons, with roots, xylem, water and nitrate, beside three tests: "
               "a nitrogen price against a hard nitrogen budget, reliability on unseen seasons, and a route of single "
               "improving steps from a C3 to a C4 leaf.")


# --------------------------------------------------------------------------
# 2. Coupled leaf model (photosynthesis, heat, hydraulics)
# --------------------------------------------------------------------------

def leaf_section(cx, cy, rw, rh):
    """Lens-shaped C4 leaf cross-section with Kranz anatomy and a stoma."""
    out = []
    top = f"M{cx-rw},{cy} C{cx-rw*.55},{cy-rh*1.05} {cx+rw*.55},{cy-rh*1.05} {cx+rw},{cy}"
    bot = f"C{cx+rw*.55},{cy+rh*1.0} {cx-rw*.55},{cy+rh*1.0} {cx-rw},{cy}z"
    out.append(f'<path d="{top} {bot}" fill="#dff0d8" stroke="#4f8a5a" stroke-width="3"/>')
    out.append(f'<clipPath id="leafc"><path d="{top} {bot}"/></clipPath><g clip-path="url(#leafc)">')
    # epidermis bands
    out.append(f'<path d="{top}" fill="none" stroke="#bfe0c0" stroke-width="16" opacity=".9"/>')
    # mesophyll cells (rounded, loosely packed)
    import random
    rnd = random.Random(5)
    veins = [cx - rw * .52, cx, cx + rw * .52]
    for i in range(90):
        px = cx - rw + 20 + rnd.random() * (rw * 2 - 40)
        py = cy - rh * .62 + rnd.random() * rh * 1.25
        if any(abs(px - v) < 46 and abs(py - cy) < 44 for v in veins):
            continue
        r = 9 + rnd.random() * 5
        out.append(f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{r:.1f}" ry="{r*.85:.1f}" fill="#a9d79b" stroke="#5e9b5c" stroke-width="1"/>')
        out.append(f'<circle cx="{px+r*.3:.1f}" cy="{py-r*.2:.1f}" r="2" fill="{LEAF_D}"/>')
    for v in veins:
        # bundle sheath ring (Kranz) around vascular bundle
        for k in range(10):
            a = math.radians(k * 36)
            out.append(f'<ellipse cx="{v+32*math.cos(a):.1f}" cy="{cy+30*math.sin(a):.1f}" rx="12" ry="10" '
                       f'fill="#6fae64" stroke="#3d7a44" stroke-width="1.2" transform="rotate({k*36} {v+32*math.cos(a):.1f} {cy+30*math.sin(a):.1f})"/>')
            out.append(f'<circle cx="{v+32*math.cos(a):.1f}" cy="{cy+30*math.sin(a):.1f}" r="3" fill="{LEAF_D}"/>')
        out.append(f'<circle cx="{v}" cy="{cy}" r="19" fill="#e9dcc2" stroke="#a48a5c" stroke-width="1.2"/>')
        out.append(f'<circle cx="{v-6}" cy="{cy-5}" r="6" fill="#ffffff" stroke="{WATER}" stroke-width="2"/>')
        out.append(f'<circle cx="{v+7}" cy="{cy+3}" r="5" fill="#ffffff" stroke="{WATER}" stroke-width="2"/>')
    out.append("</g>")
    # stoma on the lower surface (guard cells)
    sx, sy = cx + rw * .26, cy + rh * .74
    out.append(f'<ellipse cx="{sx-8}" cy="{sy}" rx="9" ry="6" fill="#7cbf6e" stroke="#3d7a44" stroke-width="1.5"/>'
               f'<ellipse cx="{sx+8}" cy="{sy}" rx="9" ry="6" fill="#7cbf6e" stroke="#3d7a44" stroke-width="1.5"/>')
    return "".join(out), (sx, sy), veins


def leaf_model():
    b = [header("How do heat, water and biochemistry limit a leaf across climates?",
                "A coupled C₃/C₄ leaf model: carbon assimilation, leaf energy balance and hydraulic supply solved together")]
    cx, cy, rw, rh = 380, 360, 300, 120
    sec, (sx, sy), veins = leaf_section(cx, cy, rw, rh)
    # sun and light
    b.append(f'<circle cx="120" cy="160" r="26" fill="#f3c66b"/>')
    for k in range(3):
        b.append(f'<path d="M{150+k*40},{175+k*6} L{230+k*70},{250+k*4}" stroke="#f3c66b" stroke-width="3" marker-end="url(#ah)"/>')
    b.append(text(160, 150, "light", 14.5, "#f3c66b", 650))
    b.append(sec)
    lab = lambda x, y, s, c="#ffffff", a="start": text(x, y, s, 14, c, 600, a)
    lead = lambda x1, y1, x2, y2: f'<path d="M{x1},{y1} L{x2},{y2}" stroke="#ffffff" stroke-width="1.3"/><circle cx="{x2}" cy="{y2}" r="3" fill="#ffffff"/>'
    b.append(lab(470, 200, "upper epidermis"))
    b.append(lead(520, 206, 470, cy - rh * .76))
    b.append(lab(610, 214, "mesophyll (PEPC)", "#cfe9c8"))
    b.append(lead(640, 220, veins[2] + 58, cy - 40))
    b.append(lab(150, 516, "bundle sheath (Rubisco)", "#cfe9c8"))
    b.append(lead(200, 500, veins[0] - 10, cy + 40))
    b.append(lab(290, 476, "vein (xylem)", "#9fd0ff"))
    b.append(lead(330, 462, veins[1] - 4, cy + 12))
    b.append(lab(sx + 22, sy + 34, "stoma", "#ffffff"))
    # CO2 in, H2O out
    b.append(f'<path d="M{sx-70},{sy+90} L{sx-14},{sy+12}" stroke="#c9d6e2" stroke-width="3" marker-end="url(#ah)"/>')
    b.append(lab(sx - 150, sy + 108, "CO₂ in", "#c9d6e2"))
    b.append(f'<path d="M{sx+14},{sy+12} L{sx+70},{sy+90}" stroke="{WATER}" stroke-width="3" marker-end="url(#ah)"/>')
    b.append(lab(sx + 64, sy + 112, "vapour out", "#9fd0ff"))
    # heat exchange
    b.append(f'<path d="M{cx-rw+20},{cy-30} q-20,-40 0,-80" stroke="{HEAT}" stroke-width="3" fill="none" marker-end="url(#ah)"/>')
    b.append(lab(54, 230, "heat: radiation,", "#ffb4a2"))
    b.append(lab(54, 248, "convection, latent", "#ffb4a2"))
    # xylem water from soil
    b.append(f'<path d="M{112},{614} C{112},{560} {veins[0]+10},{580} {veins[0]+10},{cy+rh+12}" stroke="{WATER}" stroke-width="3.5" fill="none" marker-end="url(#ah)"/>')
    b.append(lab(132, 612, "water from soil through xylem: ψ_soil → ψ_leaf", "#9fd0ff"))
    # cards on the right
    x0, w = 780, 372
    items = [
        ("Biochemistry", "Rubisco and PEPC capacity with temperature-dependent kinetics", LEAF),
        ("Energy balance", "Leaf temperature from absorbed radiation, convection and transpiration", HEAT),
        ("Hydraulics", "Supply from soil through xylem limits stomatal opening", WATER),
        ("Analysis", "Sobol sensitivity, ensembles across climates, trait optimisation", CARBON),
    ]
    for i, (h, s, c) in enumerate(items):
        y = 140 + i * 118
        b.append(card(x0, y, w, 102))
        b.append(f'<rect x="{x0}" y="{y}" width="6" height="102" rx="3" fill="{c}"/>')
        b.append(text(x0 + 24, y + 34, h, 18, INK, 700))
        words, line, lines = s.split(), "", []
        for wd in words:
            if len(line + " " + wd) > 42:
                lines.append(line)
                line = wd
            else:
                line = (line + " " + wd).strip()
        lines.append(line)
        for k, ln in enumerate(lines):
            b.append(text(x0 + 24, y + 60 + k * 20, ln, 14.5, MUTED))
    b.append(footer("Schematic cross-section (C₄ Kranz anatomy). Postdoctoral model, CEPLAS / HHU Düsseldorf; public code: photosynthesis-climate-adaptation-model."))
    return svg("".join(b), "Coupled leaf model: graphical abstract",
               "Lens-shaped C4 leaf cross-section with mesophyll, bundle sheath rings around veins and a stoma; light, "
               "CO2 entry, water vapour loss, heat exchange and xylem water supply; four boxes for biochemistry, energy "
               "balance, hydraulics and analysis.")


# --------------------------------------------------------------------------
# 3. FokoLab
# --------------------------------------------------------------------------

def fokolab():
    b = [header("Your model, from equations to evidence, in the browser",
                "FokoLab: user-defined models, simulation, analysis, diagnostics and reproducible export")]
    steps = ["Define", "Simulate", "Analyse", "Diagnose", "Export"]
    x0, y0, w, h, gap = 48, 150, 204, 370, 23
    for i, s in enumerate(steps):
        x = x0 + i * (w + gap)
        b.append(card(x, y0, w, h))
        b.append(text(x + 20, y0 + 36, f"{i+1}  {s}", 19, INK, 700))
        if i < 4:
            b.append(f'<path d="M{x+w+3},{y0+h/2} L{x+w+gap-3},{y0+h/2}" stroke="#ffffff" stroke-width="2.5" marker-end="url(#ahw)"/>')
        ix, iy = x + 20, y0 + 64
        if i == 0:
            eq = ["x′ = rx(1 − x/K) − axy", "y′ = b·axy − my", "", "r = 1.0   K = 10", "a = 0.4   b = 0.5", "m = 0.6", "x(0) = 2  y(0) = 1"]
            for k, ln in enumerate(eq):
                b.append(text(ix, iy + 18 + k * 24, ln, 13.5, INK, 400, style='font-family="ui-monospace, Menlo, monospace"'))
        if i == 1:
            pts1, pts2 = [], []
            for k in range(81):
                t = k / 80 * 4 * math.pi
                pts1.append((ix + k * 2.0, iy + 140 - 60 * (0.55 + 0.4 * math.sin(t) * math.exp(-0.12 * t))))
                pts2.append((ix + k * 2.0, iy + 140 - 60 * (0.45 + 0.35 * math.sin(t - 1.1) * math.exp(-0.12 * t))))
            b.append(f'<path d="M{ix},{iy+150} L{ix+164},{iy+150} M{ix},{iy+150} L{ix},{iy+20}" stroke="{MUTED}" stroke-width="1.2"/>')
            b.append('<polyline fill="none" stroke="#2d6fa8" stroke-width="2.5" points="' + " ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in pts1) + '"/>')
            b.append('<polyline fill="none" stroke="#c0623a" stroke-width="2.5" points="' + " ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in pts2) + '"/>')
            b.append(text(ix, iy + 172, "time", 13, MUTED))
            b.append(text(ix, iy + 210, "deterministic or stochastic;", 13.5, MUTED))
            b.append(text(ix, iy + 230, "solver settings recorded", 13.5, MUTED))
        if i == 2:
            vals = [("r", .82), ("a", .55), ("m", .34), ("K", .2), ("b", .1)]
            for k, (p, v) in enumerate(vals):
                b.append(text(ix, iy + 24 + k * 30, p, 14, INK, 600))
                b.append(f'<rect x="{ix+22}" y="{iy+11+k*30}" width="{v*140:.0f}" height="16" rx="3" fill="#5c6bc0"/>')
            b.append(text(ix + 22, iy + 172, "total Sobol index", 12.5, MUTED))
            b.append(text(ix, iy + 206, "sensitivity, fitting,", 13.5, MUTED))
            b.append(text(ix, iy + 226, "optimisation, statistics", 13.5, MUTED))
        if i == 3:
            b.append(f'<path d="M{ix},{iy+80} L{ix+164},{iy+80}" stroke="{MUTED}" stroke-width="1"/>')
            import random
            rnd = random.Random(2)
            for k in range(24):
                px = ix + 4 + k * 6.8
                py = iy + 80 + (rnd.random() - .5) * 50
                b.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3" fill="#2f8f5b"/>')
            b.append(text(ix, iy + 150, "residuals, convergence,", 13.5, MUTED))
            b.append(text(ix, iy + 170, "infeasible states shown", 13.5, MUTED))
            b.append(text(ix, iy + 190, "as failures, not zeros", 13.5, MUTED))
        if i == 4:
            for k, f in enumerate(["results.csv", "analysis.json", "figure.svg", "figure.png", "reproduce.py"]):
                b.append(f'<rect x="{ix}" y="{iy+6+k*36}" width="164" height="28" rx="6" fill="#eef3f7" stroke="#d5dde3"/>')
                b.append(text(ix + 12, iy + 25 + k * 36, f, 13.5, INK, 500, style='font-family="ui-monospace, Menlo, monospace"'))
    b.append(text(48, 568, "Built-in laboratories (dynamical systems, stochastic processes, metabolism, T-cell populations, plant physiology) are", 15, "#c9d6e2"))
    b.append(text(48, 590, "starting points; the platform is built around the user's own model.", 15, "#c9d6e2"))
    b.append(footer("Example model shown: predator–prey equations with illustrative parameters. Runs in the browser; no installation."))
    return svg("".join(b), "FokoLab: graphical abstract",
               "Five white panels in a row: define the equations, simulate a trajectory, analyse sensitivity, "
               "diagnose residuals, export CSV, JSON, SVG, PNG and a Python script.")


# --------------------------------------------------------------------------
# 4. Fatty-acid metabolism
# --------------------------------------------------------------------------

def fatty_acid():
    b = [header("How does the liver switch fatty-acid synthesis on and off?",
                "Enzyme-kinetic models of de novo synthesis and a reduced model with two stable states")]
    # left card: pathway
    b.append(card(48, 140, 610, 470))
    x, y = 80, 190
    b.append(text(x, y - 16, "De novo synthesis in the hepatocyte cytosol", 17, INK, 700))
    node = lambda nx, ny, s, c: (f'<rect x="{nx}" y="{ny}" width="150" height="40" rx="20" fill="{c}" opacity=".16" stroke="{c}" stroke-width="2"/>' +
                                 text(nx + 75, ny + 26, s, 15, INK, 650, "middle"))
    b.append(node(x, y + 10, "acetyl-CoA", "#2d6fa8"))
    b.append(node(x, y + 120, "malonyl-CoA", "#5c6bc0"))
    b.append(f'<path d="M{x+75},{y+52} L{x+75},{y+126}" stroke="{INK}" stroke-width="2" marker-end="url(#ah)"/>')
    b.append(text(x + 88, y + 94, "ACC (+ ATP, HCO₃⁻)", 13.5, MUTED))
    # FAS cycle
    fx, fy, fr = x + 330, y + 140, 92
    b.append(f'<circle cx="{fx}" cy="{fy}" r="{fr}" fill="none" stroke="#8e5bb0" stroke-width="3" stroke-dasharray="7 5"/>')
    b.append(text(fx, fy - 6, "FAS cycle", 16, INK, 700, "middle"))
    b.append(text(fx, fy + 15, "+2 C per turn", 13.5, MUTED, 400, "middle"))
    b.append(text(fx, fy + 33, "2 NADPH per turn", 13.5, MUTED, 400, "middle"))
    b.append(text(fx, fy + 54, "condense, reduce,", 12.5, MUTED, 400, "middle"))
    b.append(text(fx, fy + 70, "dehydrate, reduce", 12.5, MUTED, 400, "middle"))
    b.append(f'<path d="M{x+152},{y+30} C{x+220},{y+30} {fx-60},{fy-110} {fx-30},{fy-fr+4}" stroke="{INK}" stroke-width="2" fill="none" marker-end="url(#ah)"/>')
    b.append(text(x + 165, y + 22, "primer", 13, MUTED))
    b.append(f'<path d="M{x+152},{y+140} L{fx-fr-4},{fy}" stroke="{INK}" stroke-width="2" marker-end="url(#ah)"/>')
    b.append(text(x + 160, y + 168, "elongation units", 13, MUTED))
    # products
    py = y + 300
    for k, (s, c) in enumerate([("C14:0", "#b28ad1"), ("C16:0", "#8e5bb0"), ("C18:0", "#6b3f8e")]):
        px = x + 30 + k * 170
        b.append(f'<rect x="{px}" y="{py}" width="130" height="38" rx="8" fill="{c}"/>')
        b.append(text(px + 65, py + 25, s, 15, "#fff", 700, "middle"))
        b.append(f'<path d="M{fx-40+k*40},{fy+fr} L{px+65},{py-4}" stroke="{INK}" stroke-width="1.6" marker-end="url(#ah)"/>')
    b.append(text(x, py + 72, "release by chain length; CoA inhibition and substrate competition", 13.5, MUTED))
    b.append(text(x, py + 92, "compared as model variants against production data", 13.5, MUTED))
    # right card: bistability
    rx, ry, rw, rh = 690, 140, 462, 470
    b.append(card(rx, ry, rw, rh))
    b.append(text(rx + 28, ry + 40, "Two stable states, one input", 17, INK, 700))
    ax, ay, aw, ah = rx + 70, ry + 90, 340, 270
    b.append(f'<path d="M{ax},{ay} L{ax},{ay+ah} L{ax+aw},{ay+ah}" stroke="{INK}" stroke-width="1.6" fill="none"/>')
    b.append(text(ax + aw / 2, ay + ah + 36, "acetyl-CoA supply (feeding state)", 14, INK, 500, "middle"))
    b.append(f'<text transform="translate({ax-24},{ay+ah/2}) rotate(-90)" font-size="14" fill="{INK}" text-anchor="middle">fatty-acid synthesis flux</text>')
    # S-shaped curve: x as a function of y (cubic), lower and upper branches stable
    pts = []
    for k in range(121):
        s = -1.3 + 2.6 * k / 120
        xv = s ** 3 - s  # fold
        pts.append((xv, s))
    xs = [p[0] for p in pts]
    xmin, xmax = min(xs), max(xs)
    def map_(p):
        return ax + 20 + (p[0] - xmin) / (xmax - xmin) * (aw - 40), ay + ah - 20 - (p[1] + 1.3) / 2.6 * (ah - 40)
    seg_lo = [map_(p) for p in pts if p[1] <= -1 / math.sqrt(3)]
    seg_mid = [map_(p) for p in pts if -1 / math.sqrt(3) <= p[1] <= 1 / math.sqrt(3)]
    seg_hi = [map_(p) for p in pts if p[1] >= 1 / math.sqrt(3)]
    poly = lambda pp, extra: '<polyline fill="none" ' + extra + ' points="' + " ".join(f"{a:.1f},{c:.1f}" for a, c in pp) + '"/>'
    b.append(poly(seg_lo, 'stroke="#2d6fa8" stroke-width="4"'))
    b.append(poly(seg_hi, 'stroke="#8e5bb0" stroke-width="4"'))
    b.append(poly(seg_mid, 'stroke="#8a97a3" stroke-width="2.5" stroke-dasharray="6 5"'))
    lo_end, hi_end = seg_lo[-1], seg_hi[0]
    b.append(f'<path d="M{lo_end[0]+4},{lo_end[1]-8} L{lo_end[0]+4},{hi_end[1]+60}" stroke="{INK}" stroke-width="1.6" marker-end="url(#ah)"/>')
    b.append(f'<path d="M{hi_end[0]-4},{hi_end[1]+8} L{hi_end[0]-4},{lo_end[1]-60}" stroke="{INK}" stroke-width="1.6" marker-end="url(#ah)"/>')
    b.append(text(seg_lo[6][0], seg_lo[6][1] + 26, "fasted: low flux", 14, "#2d6fa8", 650))
    b.append(text(seg_hi[-12][0] - 4, seg_hi[-12][1] - 14, "fed: high flux", 14, "#8e5bb0", 650, "end"))
    b.append(text(ax + aw / 2 + 10, ay + ah / 2 + 6, "unstable", 13, "#6b7782", 500, "middle"))
    b.append(text(rx + 28, ry + rh - 46, "Solid: stable steady states; dashed: unstable.", 13.5, MUTED))
    b.append(text(rx + 28, ry + rh - 26, "Jumps between branches give hysteresis.", 13.5, MUTED))
    b.append(footer("Schematic; the curve is a generic fold, not a fitted result. PhD research, HHU Düsseldorf (2019–2023)."))
    return svg("".join(b), "Fatty-acid metabolism: graphical abstract",
               "Left: acetyl-CoA to malonyl-CoA by ACC, then the fatty acid synthase cycle adding two carbons per turn "
               "and releasing C14, C16 and C18 fatty acids. Right: an S-shaped steady-state curve of synthesis flux against "
               "acetyl-CoA supply with stable fasted and fed branches and an unstable middle branch.")


# --------------------------------------------------------------------------
# 5. T-cell proliferation
# --------------------------------------------------------------------------

def tcell():
    b = [header("How fast do T cells divide, and when do they die?",
                "Generation-structured models fitted to dye-dilution (CFSE) data")]
    # left card: CFSE histogram
    b.append(card(48, 140, 520, 470))
    x0, y0 = 90, 200
    b.append(text(72, 180, "Each division halves the dye", 17, INK, 700))
    aw, ah = 440, 260
    b.append(f'<path d="M{x0},{y0} L{x0},{y0+ah} L{x0+aw},{y0+ah}" stroke="{INK}" stroke-width="1.6" fill="none"/>')
    heights = [0.25, 0.42, 0.72, 0.95, 0.8, 0.5, 0.25]
    cols = ["#9cc3e6", "#7fb0de", "#5f9bd3", "#3f84c4", "#2d6fa8", "#225887", "#173f63"]
    for g, hgt in enumerate(heights):
        # generation g sits at log2 intensity decreasing to the left
        cxp = x0 + aw - 50 - g * 56
        pts = []
        for k in range(41):
            u = -3 + 6 * k / 40
            pts.append((cxp + u * 9, y0 + ah - hgt * (ah - 30) * math.exp(-u * u / 2)))
        b.append(f'<path d="M{pts[0][0]:.1f},{y0+ah} ' + " ".join(f"L{p[0]:.1f},{p[1]:.1f}" for p in pts) +
                 f' L{pts[-1][0]:.1f},{y0+ah}z" fill="{cols[g]}" opacity=".85"/>')
        b.append(text(cxp, y0 + ah - hgt * (ah - 30) - 8, str(g), 14, INK, 700, "middle"))
    b.append(text(x0 + aw / 2, y0 + ah + 34, "CFSE fluorescence (log scale)", 14, INK, 500, "middle"))
    b.append(f'<text transform="translate({x0-22},{y0+ah/2}) rotate(-90)" font-size="14" fill="{INK}" text-anchor="middle">cells</text>')
    b.append(text(72, 580, "Numbers: generation (divisions since stimulation).", 13.5, MUTED))
    # middle: division tree
    tx, ty = 600, 150
    b.append(text(tx, ty + 24, "one cell's family", 15, "#ffffff", 650))
    def tree(x, y, depth, span):
        out = [f'<circle cx="{x}" cy="{y}" r="7" fill="#9fd0ff"/>']
        if depth == 0:
            return out
        for s in (-1, 1):
            nx, ny = x + s * span, y + 74
            dead = (depth == 1 and s == 1 and x > tx + 70) or (depth == 2 and s == -1 and x < tx + 60)
            out.append(f'<path d="M{x},{y+7} L{nx},{ny-7}" stroke="#9fd0ff" stroke-width="1.6"/>')
            if dead:
                out.append(f'<circle cx="{nx}" cy="{ny}" r="7" fill="none" stroke="#ff9a85" stroke-width="2"/>'
                           f'<path d="M{nx-5},{ny-5} L{nx+5},{ny+5} M{nx+5},{ny-5} L{nx-5},{ny+5}" stroke="#ff9a85" stroke-width="2"/>')
            else:
                out += tree(nx, ny, depth - 1, span / 2)
        return out
    b += tree(tx + 80, ty + 60, 3, 58)
    b.append(text(tx, ty + 360, "divide or die:", 14, "#c9d6e2"))
    b.append(text(tx, ty + 380, "competing timers", 14, "#c9d6e2"))
    # right: two model cards
    rx, w = 800, 352
    b.append(card(rx, 140, w, 220))
    b.append(text(rx + 24, 176, "Smith–Martin", 18, INK, 700))
    b.append(f'<rect x="{rx+24}" y="198" width="140" height="34" rx="6" fill="#e3eef8" stroke="#2d6fa8"/>')
    b.append(text(rx + 94, 220, "A: random wait", 14, INK, 600, "middle"))
    b.append(f'<rect x="{rx+178}" y="198" width="150" height="34" rx="6" fill="#d7e3f0" stroke="#225887"/>')
    b.append(text(rx + 253, 220, "B: fixed duration", 14, INK, 600, "middle"))
    b.append(f'<path d="M{rx+164},{215} L{rx+176},{215}" stroke="{INK}" stroke-width="1.6" marker-end="url(#ah)"/>')
    b.append(text(rx + 24, 262, "exponential exit from A, then", 14, MUTED))
    b.append(text(rx + 24, 282, "S/G2/M of fixed length; death", 14, MUTED))
    b.append(text(rx + 24, 302, "in each phase; delay equations", 14, MUTED))
    b.append(card(rx, 380, w, 230))
    b.append(text(rx + 24, 416, "Cyton", 18, INK, 700))
    ax, ay, aw2, ah2 = rx + 30, 430, 290, 100
    for mu, c, lab in [(0.38, "#2d6fa8", "time to divide"), (0.62, "#c0623a", "time to die")]:
        pts = []
        for k in range(61):
            u = 0.02 + k / 60
            dens = math.exp(-(math.log(u) - math.log(mu)) ** 2 / (2 * 0.3 ** 2)) / u
            pts.append((ax + u * aw2 / 1.02, ay + ah2 - dens * 22))
        b.append('<polyline fill="none" stroke="' + c + '" stroke-width="3" points="' + " ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in pts) + '"/>')
        b.append(text(ax + mu * aw2 + 6, ay + 18 + (0 if c == "#2d6fa8" else 22), lab, 13.5, c, 650))
    b.append(f'<path d="M{ax},{ay+ah2} L{ax+aw2},{ay+ah2}" stroke="{INK}" stroke-width="1.2"/>')
    b.append(text(rx + 24, 570, "the earlier timer decides each", 14, MUTED))
    b.append(text(rx + 24, 590, "cell's fate in every generation", 14, MUTED))
    b.append(footer("Schematic; histogram and curves are illustrative. Parameters were fitted by maximum likelihood to generation counts. MSc research, AIMS Ghana (2016)."))
    return svg("".join(b), "T-cell proliferation: graphical abstract",
               "Left: dye-dilution histogram with one peak per generation. Middle: a family tree where cells divide or die. "
               "Right: the Smith–Martin model with a random A phase and fixed B phase, and the Cyton model with competing "
               "times to divide and to die.")


ABSTRACTS = {
    "plant-logic": plant_logic,
    "leaf-model": leaf_model,
    "fokolab": fokolab,
    "fatty-acid": fatty_acid,
    "tcell": tcell,
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in ABSTRACTS.items():
        (OUT / f"{name}.svg").write_text(fn(), encoding="utf-8")
        print("wrote", OUT / f"{name}.svg")


if __name__ == "__main__":
    main()
