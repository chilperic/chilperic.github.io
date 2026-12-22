"""Graphical abstracts for chilperic.github.io (second design, 21 Dec 2026).

Each abstract is a hand-built SVG scene (1200 x 675) with zoom-in insets.
Run from the repository root:

    python3 tools/abstracts.py

Outputs go to assets/abstracts/<name>.svg. The drawings are schematic. The
only computed curves are the Codyledon phase portrait and time series, which
integrate the predator-prey example with illustrative parameters.
"""
from __future__ import annotations

import math
import random
import sys
from html import escape as esc
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from svgkit import (SANS, f, halo_text, leaflet_path, linear, magnifier, radial,  # noqa: E402
                    shaded_sphere, text, zigzag)

W, H = 1200, 675
OUT = Path(__file__).resolve().parent.parent / "assets" / "abstracts"

INK = "#17222c"
MUTED = "#55636e"
LEAF = "#2f8f5b"
LEAF_D = "#1d6340"
WATER = "#4a9be0"
NITRATE = "#e08a2e"
HEAT = "#e0623f"
CARBON = "#6f7fd6"


def svg(body: str, title: str, desc: str, defs: str = "") -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">
<title id="t">{esc(title)}</title>
<desc id="d">{esc(desc)}</desc>
<defs>
<marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker>
<filter id="shadow" x="-10%" y="-10%" width="120%" height="125%"><feDropShadow dx="0" dy="8" stdDeviation="12" flood-color="#000" flood-opacity=".30"/></filter>
<filter id="blur8"><feGaussianBlur stdDeviation="8"/></filter>
{defs}
</defs>
<g font-family="{SANS}">
{body}
</g>
</svg>
"""


def heading(x, y, kicker, lines, color="#ffffff", kcolor="#cfe3d6", size=26):
    out = [text(x, y, kicker, 15, kcolor, 600)]
    for i, line in enumerate(lines):
        out.append(text(x, y + 34 + i * (size + 6), line, size, color, 650))
    return "".join(out)


def arrow(d, color, width=2.4, dash=None, op=1):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-opacity="{op}" '
            f'stroke-linecap="round"{da} marker-end="url(#ah)"/>')


def drop(x, y, s=1.0, color=WATER):
    return (f'<path d="M{f(x)},{f(y-9*s)} C{f(x+6*s)},{f(y-2*s)} {f(x+6*s)},{f(y+5*s)} {f(x)},{f(y+5*s)} '
            f'C{f(x-6*s)},{f(y+5*s)} {f(x-6*s)},{f(y-2*s)} {f(x)},{f(y-9*s)}z" fill="{color}"/>')


def diamond(x, y, s=5, color=NITRATE):
    return f'<path d="M{f(x)},{f(y-s)} L{f(x+s)},{f(y)} L{f(x)},{f(y+s)} L{f(x-s)},{f(y)}z" fill="{color}"/>'


# --------------------------------------------------------------------------------------------
# Plant pieces
# --------------------------------------------------------------------------------------------

def compound_leaf(x, y, ang, L, seed):
    """Tomato-like pinnate leaf: curved rachis, serrated leaflet pairs, terminal leaflet."""
    rnd = random.Random(seed)
    a = math.radians(ang)
    out = []
    pts = []
    for i in range(9):
        t = i / 8
        bend = math.radians(ang + 28 * t * (1 if math.cos(a) > 0 else -1))
        if i == 0:
            px, py = x, y
        else:
            px, py = pts[-1][0] + math.cos(bend) * L / 8, pts[-1][1] + math.sin(bend) * L / 8 + 2.2 * t
        pts.append((px, py))
    d = "M" + " L".join(f"{f(p)},{f(q)}" for p, q in pts)
    for k, t in enumerate((.3, .55, .78)):
        i = int(t * 8)
        px, py = pts[i]
        nx, ny = pts[i + 1]
        base = math.degrees(math.atan2(ny - py, nx - px))
        size = 1 - .25 * k
        for side in (-1, 1):
            la = base + side * (62 - 8 * k)
            out.append(f'<path d="{leaflet_path(px, py, la, 30 * size + rnd.random() * 4, 10 * size, 1.8, seed + k * 7 + side)}" '
                       f'fill="url(#leafA)" stroke="{LEAF_D}" stroke-width=".7"/>')
    tx, ty = pts[-1]
    px, py = pts[-2]
    out.append(f'<path d="{leaflet_path(tx, ty, math.degrees(math.atan2(ty - py, tx - px)), 34, 12, 2, seed + 99)}" '
               f'fill="url(#leafA)" stroke="{LEAF_D}" stroke-width=".7"/>')
    return f'<path d="{d}" stroke="#46703a" stroke-width="2.4" fill="none" stroke-linecap="round"/>' + "".join(out)


def tomato_plant(x, g, h):
    out = []
    top = (x + 14, g - h)
    stem = f"M{x},{g} C{x-8},{g-h*.35} {x+22},{g-h*.65} {f(top[0])},{f(top[1])}"
    out.append(f'<path d="{stem}" stroke="#3f6a33" stroke-width="8" fill="none" stroke-linecap="round"/>')
    out.append(f'<path d="{stem}" stroke="#6c9b52" stroke-width="2.5" fill="none" stroke-linecap="round" opacity=".7"/>')
    nodes = [(.16, -1, 92), (.3, 1, 96), (.44, -1, 90), (.58, 1, 84), (.72, -1, 74), (.86, 1, 58)]
    for i, (t, side, L) in enumerate(nodes):
        sx = x + (top[0] - x) * t + 6 * math.sin(t * 6)
        sy = g - h * t
        ang = -150 + 18 * t if side < 0 else -30 - 18 * t
        out.append(compound_leaf(sx, sy, ang, L, 10 + i * 13))
    # fruit truss
    tx, ty = x + 6, g - h * .5
    out.append(f'<path d="M{tx},{ty} C{tx+30},{ty+6} {tx+44},{ty+24} {tx+52},{ty+44}" stroke="#46703a" stroke-width="3" fill="none"/>')
    for (fx, fy, r) in ((tx + 36, ty + 40, 15), (tx + 60, ty + 60, 17), (tx + 30, ty + 70, 13)):
        out.append(shaded_sphere(fx, fy, r, "tomR", "#5a1208", .35))
        for k in range(5):
            aa = math.radians(-90 + k * 72)
            out.append(f'<path d="M{f(fx)},{f(fy-r+2)} L{f(fx+7*math.cos(aa))},{f(fy-r+2+5*math.sin(aa)+2)}" '
                       f'stroke="#3d7a2f" stroke-width="2.2" stroke-linecap="round"/>')
    # flowers near the top
    for (fx, fy) in ((top[0] - 26, top[1] + 30), (top[0] - 40, top[1] + 44)):
        for k in range(5):
            aa = math.radians(k * 72 - 90)
            out.append(f'<ellipse cx="{f(fx+6*math.cos(aa))}" cy="{f(fy+6*math.sin(aa))}" rx="5" ry="2.6" '
                       f'transform="rotate({f(k*72-90)} {f(fx+6*math.cos(aa))} {f(fy+6*math.sin(aa))})" fill="#f6d04d"/>')
        out.append(f'<circle cx="{f(fx)}" cy="{f(fy)}" r="2.6" fill="#c9971c"/>')
    return "".join(out)


def roots(x0, y0, depth, seed=4):
    rnd = random.Random(seed)
    out = []

    def branch(x, y, ang, L, w, order):
        if L < 12 or order > 3:
            return
        pts = [(x, y)]
        for i in range(6):
            ang += rnd.uniform(-12, 12)
            x += math.cos(math.radians(ang)) * L / 6
            y += math.sin(math.radians(ang)) * L / 6
            pts.append((x, y))
        d = "M" + " L".join(f"{f(p)},{f(q)}" for p, q in pts)
        out.append(f'<path d="{d}" stroke="#efdcb8" stroke-width="{f(w)}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        # root hairs near the tip
        for (p, q) in (pts[-2:] if order else []):
            for s in (-1, 1):
                ha = math.radians(ang + s * 70)
                out.append(f'<path d="M{f(p)},{f(q)} l{f(5*math.cos(ha))},{f(5*math.sin(ha))}" stroke="#f6ead2" stroke-width=".7" opacity=".8"/>')
        for i in range(1, 6, 1 if order == 0 else 2):
            p, q = pts[i]
            side = 1 if (i + order) % 2 else -1
            branch(p, q, ang + side * rnd.uniform(45, 75), L * rnd.uniform(.38, .55), max(.8, w * .55), order + 1)

    branch(x0, y0, 90, depth, 5, 0)
    return "".join(out)


# --------------------------------------------------------------------------------------------
# 1. Plant Logic & Trait Design
# --------------------------------------------------------------------------------------------

def c3_c4_inset(cx, cy, r):
    """Left half: C3 leaf section; right half: C4 Kranz section."""
    out = [f'<rect x="{cx-r}" y="{cy-r}" width="{2*r}" height="{2*r}" fill="#dfeed6"/>']
    rnd = random.Random(7)
    # C3: palisade column on top, spongy cells, one small vein
    for i in range(7):
        x = cx - r + 12 + i * 15
        out.append(f'<rect x="{f(x)}" y="{f(cy-r*.62)}" width="12" height="44" rx="6" fill="#7cbf6a" stroke="#4f8f45"/>')
        for k in range(4):
            out.append(f'<circle cx="{f(x+6)}" cy="{f(cy-r*.62+8+k*10)}" r="2.6" fill="#2f7d3c"/>')
    for i in range(16):
        x = cx - r + 16 + rnd.random() * (r - 26)
        y = cy - r * .1 + rnd.random() * r * .6
        out.append(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="9" ry="7" fill="#93cc7d" stroke="#5f9a52"/>')
    out.append(f'<circle cx="{f(cx-r*.45)}" cy="{f(cy+r*.12)}" r="13" fill="#eef3d9" stroke="#a7b884" stroke-width="2"/>')
    out.append(f'<circle cx="{f(cx-r*.45)}" cy="{f(cy+r*.12)}" r="6" fill="#c5b48a"/>')
    # C4: Kranz wreath
    vx, vy = cx + r * .48, cy + r * .02
    for i in range(14):
        a = 2 * math.pi * i / 14
        mx, my = vx + 46 * math.cos(a), vy + 46 * math.sin(a)
        out.append(f'<ellipse cx="{f(mx)}" cy="{f(my)}" rx="13" ry="8" transform="rotate({f(math.degrees(a))} {f(mx)} {f(my)})" '
                   f'fill="#9ed27f" stroke="#5f9a52"/>')
    for i in range(9):
        a = 2 * math.pi * i / 9
        bx, by = vx + 24 * math.cos(a), vy + 24 * math.sin(a)
        out.append(f'<circle cx="{f(bx)}" cy="{f(by)}" r="10.5" fill="#3f9a4f" stroke="#256b35" stroke-width="1.4"/>')
        out.append(f'<circle cx="{f(bx+3*math.cos(a))}" cy="{f(by+3*math.sin(a))}" r="3.6" fill="#1f5a2c"/>')
    out.append(f'<circle cx="{f(vx)}" cy="{f(vy)}" r="12" fill="#efe6c8" stroke="#b9a674" stroke-width="1.5"/>')
    out.append(f'<circle cx="{f(vx-3)}" cy="{f(vy-2)}" r="4" fill="#c9a86a"/><circle cx="{f(vx+4)}" cy="{f(vy+3)}" r="3" fill="#c9a86a"/>')
    # epidermis lines and divider
    out.append(f'<path d="M{cx-r},{f(cy-r*.68)} H{cx+r}" stroke="#cfe6c2" stroke-width="5"/>')
    out.append(f'<path d="M{cx-r},{f(cy+r*.66)} H{cx+r}" stroke="#cfe6c2" stroke-width="5"/>')
    out.append(f'<path d="M{cx},{cy-r} V{cy+r}" stroke="#ffffff" stroke-width="3"/>')
    out.append(halo_text(cx - r * .3, cy + r * .86, "C₃", 22, "#ffffff", "#1d4a2c", 700, "middle"))
    out.append(halo_text(cx + r * .3, cy + r * .86, "C₄", 22, "#ffffff", "#1d4a2c", 700, "middle"))
    return "".join(out)


def soil_inset(cx, cy, r):
    rnd = random.Random(11)
    out = [f'<rect x="{cx-r}" y="{cy-r}" width="{2*r}" height="{2*r}" fill="#5a3e2b"/>']
    grains = []
    for _ in range(26):
        gx, gy = cx - r + rnd.random() * 2 * r, cy - r + rnd.random() * 2 * r
        gr = rnd.uniform(9, 19)
        grains.append((gx, gy, gr))
    for gx, gy, gr in grains:
        pts = []
        for k in range(7):
            a = 2 * math.pi * k / 7
            rr = gr * rnd.uniform(.8, 1.1)
            pts.append((gx + rr * math.cos(a), gy + rr * math.sin(a)))
        d = "M" + " L".join(f"{f(p)},{f(q)}" for p, q in pts) + "z"
        out.append(f'<path d="{d}" fill="none" stroke="{WATER}" stroke-width="7" stroke-linejoin="round" opacity=".55"/>')
        out.append(f'<path d="{d}" fill="#c9a77d" stroke="#8a6a49" stroke-linejoin="round"/>')
    # root crossing the inset with hairs
    out.append(f'<path d="M{cx-r},{f(cy-r*.55)} C{f(cx-r*.3)},{f(cy-r*.3)} {f(cx+r*.1)},{f(cy+r*.1)} {f(cx+r*.75)},{f(cy+r*.7)}" '
               f'stroke="#f2e2c2" stroke-width="22" fill="none" stroke-linecap="round"/>')
    for i in range(14):
        t = i / 13
        x = cx - r + t * r * 1.7
        y = cy - r * .55 + (t ** 1.2) * r * 1.25
        for s in (-1, 1):
            out.append(f'<path d="M{f(x)},{f(y)} q{f(10*s)},{f(-14*s)} {f(22*s)},{f(-18*s)}" stroke="#f6ead3" stroke-width="1.6" fill="none"/>')
    for (nx, ny) in ((cx + r * .35, cy - r * .45), (cx - r * .45, cy + r * .35), (cx + r * .05, cy + r * .6), (cx + r * .55, cy - r * .05)):
        out.append(diamond(nx, ny, 7))
    out.append(halo_text(cx + r * .35, cy - r * .45 - 13, "NO₃⁻", 14, "#ffd9ad", "#3a2618", 700, "middle"))
    return "".join(out)


def contour_landscape(x0, y0, w, h):
    """Schematic fitness landscape: nested contours rising to a peak, and a stepwise route."""
    out = []
    px, py = x0 + w * .8, y0 + h * .26
    cols = ["#eef6ea", "#dcefd5", "#c4e4bb", "#a6d59c", "#83c27b", "#5daa5f", "#3d8f4b", "#2a7440"]
    rnd = random.Random(3)
    for k, c in enumerate(cols):
        s = 1 - k / len(cols)
        pts = []
        for j in range(40):
            a = 2 * math.pi * j / 40
            rr = 1 + .08 * math.sin(3 * a + k) + .05 * math.cos(5 * a + 2 * k)
            ex = px + (w * .85 * s) * rr * math.cos(a) - w * .25 * s
            ey = py + (h * .9 * s) * rr * math.sin(a) + h * .32 * s
            pts.append((ex, ey))
        d = "M" + " L".join(f"{f(p)},{f(q)}" for p, q in pts) + "z"
        out.append(f'<path d="{d}" fill="{c}" stroke="#ffffff" stroke-opacity=".8" stroke-width="1"/>')
    clip = f'<clipPath id="landclip"><rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="12"/></clipPath>'
    body = clip + f'<g clip-path="url(#landclip)"><rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#f6faf3"/>' + "".join(out) + "</g>"
    route = [(x0 + 34, y0 + h - 34), (x0 + 92, y0 + h - 56), (x0 + 140, y0 + h - 64), (x0 + 186, y0 + h - 96),
             (x0 + 232, y0 + h - 108), (x0 + 270, y0 + h - 140), (x0 + 300, y0 + h - 170), (px - 6, py + 12)]
    d = "M" + " L".join(f"{f(p)},{f(q)}" for p, q in route)
    body += f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-dasharray="6 5"/>'
    for i, (p, q) in enumerate(route):
        body += f'<circle cx="{f(p)}" cy="{f(q)}" r="{6 if i in (0, len(route)-1) else 4.2}" fill="#ffffff" stroke="{INK}" stroke-width="2"/>'
    body += text(route[0][0] - 6, route[0][1] + 26, "C₃ leaf", 14, INK, 650)
    body += text(route[4][0] + 10, route[4][1] + 22, "C₃–C₄ intermediates", 13, INK, 600)
    body += text(px + 2, py - 14, "C₄ leaf", 14, "#ffffff", 700, "middle")
    body += text(x0 + w - 12, y0 + h - 12, "schematic trait landscape", 12, MUTED, 500, "end")
    return body


def plant_logic():
    defs = (linear("sky", [(0, "#0c1d33", None), (.5, "#24486b", None), (.86, "#d59c62", None), (1, "#f1c88a", None)])
            + linear("soilG", [(0, "#6f4b33", None), (1, "#3c2a1e", None)])
            + linear("leafA", [(0, "#6dbb63", None), (1, "#2f7d3c", None)], 1, 1)
            + radial("tomR", "#ff7a5c", "#b32410")
            + radial("sunG", "#fff2c2", "#ffcf6b", .5, .5, .5)
            + linear("hill1", [(0, "#3e6b50", None), (1, "#2a4b3a", None)])
            + linear("hill2", [(0, "#2f5543", None), (1, "#1f3a2d", None)]))
    G = 420
    b = [f'<rect width="{W}" height="{G}" fill="url(#sky)"/>']
    # sun and rain cloud: the season
    b.append('<circle cx="96" cy="92" r="78" fill="#ffd987" opacity=".18" filter="url(#blur8)"/>')
    b.append('<circle cx="96" cy="92" r="30" fill="url(#sunG)"/>')
    for i in range(10):
        a = 2 * math.pi * i / 10
        b.append(f'<path d="M{f(96+40*math.cos(a))},{f(92+40*math.sin(a))} L{f(96+54*math.cos(a))},{f(92+54*math.sin(a))}" '
                 f'stroke="#ffe3a0" stroke-width="3" stroke-linecap="round" opacity=".8"/>')
    for (cx, cy, r) in ((168, 96, 26), (196, 82, 32), (232, 94, 26), (206, 104, 24), (150, 108, 18)):
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#e7edf3"/>')
    b.append('<rect x="146" y="104" width="112" height="22" rx="11" fill="#e7edf3"/>')
    for i in range(7):
        x = 160 + i * 14
        b.append(f'<path d="M{x},{136} l-6,18" stroke="{WATER}" stroke-width="2.4" stroke-linecap="round"/>')
    b.append(halo_text(270, 98, "A different season", 15, "#ffffff", "#132a40", 600))
    b.append(halo_text(270, 118, "every year", 15, "#ffffff", "#132a40", 600))
    # hills and field
    b.append(f'<path d="M0,{G-70} C160,{G-120} 300,{G-60} 470,{G-96} S760,{G-130} 980,{G-84} S1150,{G-100} 1200,{G-110} V{G} H0z" fill="url(#hill2)"/>')
    b.append(f'<path d="M0,{G-30} C200,{G-62} 380,{G-20} 600,{G-50} S900,{G-36} 1200,{G-58} V{G} H0z" fill="url(#hill1)"/>')
    for i in range(14):
        x = -200 + i * 110
        b.append(f'<path d="M{x},{G} L{f(560+(x-560)*.25)},{G-34}" stroke="#5f9157" stroke-width="3" opacity=".55"/>')
    # soil
    b.append(f'<rect y="{G}" width="{W}" height="{H-G}" fill="url(#soilG)"/>')
    b.append(f'<path d="M0,{G} H{W}" stroke="#79a35a" stroke-width="6"/>')
    b.append(f'<path d="M0,548 C150,536 300,560 460,546 S760,538 1200,552" stroke="#2c1e15" stroke-width="2" fill="none" stroke-dasharray="8 6" opacity=".8"/>')
    b.append(text(20, G + 28, "topsoil", 13, "#f1dcc0", 600))
    b.append(text(20, 574, "subsoil", 13, "#f1dcc0", 600))
    rnd = random.Random(5)
    for _ in range(22):
        x, y = rnd.uniform(40, 700), rnd.uniform(G + 40, 660)
        b.append(drop(x, y, .8) if rnd.random() < .55 else diamond(x, y, 4.5))
    # plant and roots
    PX = 290
    b.append(roots(PX, G + 2, 210))
    b.append(tomato_plant(PX, G, 268))
    # leaf inset
    b.append(magnifier(560, 214, 116, "clipLeaf", c3_c4_inset(560, 214, 116), "#ffffff", (338, 262),
                       "Can single steps lead from C₃ to C₄?", "above"))
    # root inset
    b.append(magnifier(560, 562, 96, "clipSoil", soil_inset(560, 562, 96), "#ffffff", (330, 540),
                       "Water and nitrate the roots can reach", "above"))
    # card: question, landscape, two rules
    cx0, cy0, cw, ch = 742, 34, 426, 606
    b.append(f'<rect x="{cx0}" y="{cy0}" width="{cw}" height="{ch}" rx="22" fill="#ffffff" filter="url(#shadow)"/>')
    b.append(text(cx0 + 28, cy0 + 44, "Plant Logic &amp; Trait Design", 15, LEAF_D, 650))
    b.append(text(cx0 + 28, cy0 + 80, "Which traits help a plant,", 25, INK, 700))
    b.append(text(cx0 + 28, cy0 + 112, "and can it reach them?", 25, INK, 700))
    b.append(contour_landscape(cx0 + 24, cy0 + 136, cw - 48, 250))
    y = cy0 + 420
    b.append(text(cx0 + 28, y, "Two ways to charge nitrogen", 16, INK, 700))
    rows = [("price", NITRATE, "carbon gain minus a charge per unit nitrogen"),
            ("limit", WATER, "carbon gain, using no more nitrogen than the")]
    for i, (lab, col, s) in enumerate(rows):
        yy = y + 36 + i * 52
        b.append(f'<rect x="{cx0+28}" y="{yy-17}" width="58" height="26" rx="13" fill="{col}"/>')
        b.append(text(cx0 + 57, yy + 1, lab, 13, "#ffffff", 700, "middle"))
        b.append(text(cx0 + 98, yy + 1, s, 14, INK, 500))
    b.append(text(cx0 + 98, y + 36 + 52 + 19, "roots take up over the season", 14, INK, 500))
    b.append(text(cx0 + 28, y + 160, "Do both pick the same plant, and does it", 14, MUTED, 500))
    b.append(text(cx0 + 28, y + 180, "hold up on seasons not used to choose it?", 14, MUTED, 500))
    return svg("".join(b), "Plant Logic & Trait Design",
               "A tomato plant in a field under sun and rain, with roots in two soil layers holding water and nitrate. "
               "One magnified circle compares a C3 and a C4 leaf section; another shows a root among soil grains with water films "
               "and nitrate. A card asks which traits help a plant and whether it can reach them, shows a schematic trait landscape "
               "with a stepwise route from a C3 leaf through intermediates to a C4 leaf, and contrasts charging nitrogen as a price "
               "or treating it as a limit.", defs)


# --------------------------------------------------------------------------------------------
# 2. Coupled leaf model
# --------------------------------------------------------------------------------------------

def big_leaf(x0, y0, x1, y1, wmax):
    """Broad leaf blade from base (x0,y0) to tip (x1,y1) with midrib and veins."""
    ang = math.atan2(y1 - y0, x1 - x0)
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = math.cos(ang), math.sin(ang)
    px, py = -uy, ux
    left, right = [], []
    n = 30
    for i in range(n + 1):
        t = i / n
        w = wmax * math.sin(math.pi * t ** .85) * (1 - .15 * t)
        bx, by = x0 + ux * L * t, y0 + uy * L * t
        left.append((bx + px * w, by + py * w))
        right.append((bx - px * w, by - py * w))
    d = "M" + " L".join(f"{f(p)},{f(q)}" for p, q in left + right[::-1]) + "z"
    out = [f'<path d="{d}" fill="url(#bladeG)" stroke="#1f5e36" stroke-width="2"/>']
    out.append(f'<path d="M{f(x0)},{f(y0)} L{f(x1)},{f(y1)}" stroke="#d7ecc0" stroke-width="3.2" opacity=".85"/>')
    for i in range(1, 9):
        t = i / 9.5
        bx, by = x0 + ux * L * t, y0 + uy * L * t
        w = wmax * math.sin(math.pi * t ** .85) * (1 - .15 * t) * .9
        for s in (-1, 1):
            ex = bx + ux * L * .09 + px * w * s
            ey = by + uy * L * .09 + py * w * s
            out.append(f'<path d="M{f(bx)},{f(by)} Q{f(bx+px*w*.5*s+ux*8)},{f(by+py*w*.5*s+uy*8)} {f(ex)},{f(ey)}" '
                       f'stroke="#c9e3ad" stroke-width="1.5" fill="none" opacity=".75"/>')
    return "".join(out)


def leaf_section(cx, cy, r):
    """Cross-section of a C4 leaf: epidermes, Kranz bundles, mesophyll, a stoma with its cavity."""
    out = [f'<rect x="{cx-r}" y="{cy-r}" width="{2*r}" height="{2*r}" fill="#cfe5f0"/>']
    top, bot = cy - r * .46, cy + r * .40
    out.append(f'<rect x="{cx-r}" y="{f(top)}" width="{2*r}" height="{f(bot-top)}" fill="#b9dca4"/>')
    rnd = random.Random(2)
    # mesophyll filler
    for _ in range(60):
        x, y = cx - r + rnd.random() * 2 * r, top + 14 + rnd.random() * (bot - top - 28)
        out.append(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="12" ry="9" fill="#a6d38c" stroke="#6ea65a"/>')
    bundles = [cx - r * .55, cx + r * .05, cx + r * .62]
    for bx in bundles:
        by = (top + bot) / 2 - 4
        for i in range(16):
            a = 2 * math.pi * i / 16
            mx, my = bx + 50 * math.cos(a), by + 40 * math.sin(a)
            out.append(f'<ellipse cx="{f(mx)}" cy="{f(my)}" rx="12" ry="8" transform="rotate({f(math.degrees(a))} {f(mx)} {f(my)})" '
                       f'fill="#a9da86" stroke="#5f9a52"/>')
        for i in range(10):
            a = 2 * math.pi * i / 10
            sx, sy = bx + 27 * math.cos(a), by + 21 * math.sin(a)
            out.append(f'<circle cx="{f(sx)}" cy="{f(sy)}" r="10" fill="#3f9a4f" stroke="#246634" stroke-width="1.3"/>')
            out.append(f'<circle cx="{f(sx+3*math.cos(a))}" cy="{f(sy+3*math.sin(a))}" r="3.4" fill="#1d5229"/>')
        out.append(f'<ellipse cx="{f(bx)}" cy="{f(by)}" rx="13" ry="10" fill="#f0e7c9" stroke="#b9a674" stroke-width="1.4"/>')
        out.append(f'<circle cx="{f(bx-4)}" cy="{f(by-2)}" r="4" fill="#5a8fd0"/><circle cx="{f(bx+4)}" cy="{f(by+3)}" r="3.2" fill="#5a8fd0"/>')
    # epidermes
    for y in (top, bot):
        for i in range(int(2 * r / 22) + 2):
            x = cx - r + i * 22
            out.append(f'<rect x="{f(x)}" y="{f(y-8)}" width="21" height="16" rx="5" fill="#e8f3df" stroke="#9dbb8c"/>')
    # stoma on the lower surface with substomatal cavity
    sx = cx - r * .25
    out.append(f'<ellipse cx="{f(sx)}" cy="{f(bot-22)}" rx="26" ry="16" fill="#cfe5f0"/>')
    out.append(f'<rect x="{f(sx-24)}" y="{f(bot-8)}" width="48" height="18" fill="#cfe5f0"/>')
    for s in (-1, 1):
        out.append(f'<ellipse cx="{f(sx+s*12)}" cy="{f(bot)}" rx="11" ry="8" fill="#6fae5b" stroke="#3f7a33"/>')
    # gas arrows through the stoma
    out.append(arrow(f"M{f(sx-40)},{f(cy+r*.92)} Q{f(sx-14)},{f(bot+40)} {f(sx-4)},{f(bot-14)}", CARBON, 3))
    out.append(arrow(f"M{f(sx+6)},{f(bot-6)} Q{f(sx+20)},{f(bot+40)} {f(sx+48)},{f(cy+r*.9)}", WATER, 3, "6 5"))
    out.append(halo_text(sx - 26, cy + r * .64, "CO₂", 15, "#ffffff", "#3a4aa0", 700, "end"))
    out.append(halo_text(sx + 36, cy + r * .64, "H₂O", 15, "#ffffff", "#235a8a", 700))
    # C4 shuttle label on the middle bundle
    bx = bundles[1]
    by = (top + bot) / 2 - 4
    out.append(arrow(f"M{f(bx+70)},{f(by-50)} Q{f(bx+46)},{f(by-34)} {f(bx+30)},{f(by-20)}", "#ffffff", 2.4))
    out.append(halo_text(bx + 74, by - 56, "C₄ acid", 13, "#ffffff", "#1d4a2c", 700))
    out.append(halo_text(cx - r * .55, top - 16, "mesophyll", 13, "#1f3d2a", "#cfe5f0", 700, "middle"))
    out.append(halo_text(cx + r * .26, top - 16, "bundle sheath", 13, "#1f3d2a", "#cfe5f0", 700, "middle"))
    return "".join(out)


def leaf_model():
    defs = (linear("skyL", [(0, "#0d2138", None), (.7, "#2b5a80", None), (1, "#5d8fb3", None)])
            + linear("bladeG", [(0, "#68b862", None), (1, "#2c7d42", None)], 1, 1)
            + radial("sunG", "#fff2c2", "#ffcf6b", .5, .5, .5)
            + radial("node", "#ffffff", "#e9eef3", .4, .35, .8))
    b = [f'<rect width="{W}" height="{H}" fill="url(#skyL)"/>']
    b.append(heading(40, 52, "Coupled leaf model", ["Heat, water and biochemistry,", "solved together"], kcolor="#bcd7ea", size=27))
    # sun and radiation
    b.append('<circle cx="560" cy="86" r="80" fill="#ffd987" opacity=".2" filter="url(#blur8)"/>')
    b.append('<circle cx="560" cy="86" r="30" fill="url(#sunG)"/>')
    for k, (dx, dy) in enumerate(((-120, 128), (-60, 150), (0, 140))):
        b.append(arrow(f"M{560+dx*0.3:.1f},{86+dy*0.3+18:.1f} L{560+dx:.1f},{86+dy+40:.1f}", "#ffd987", 2.6, "2 7"))
    b.append(halo_text(608, 132, "sunlight", 14, "#ffe7ad", "#0d2138", 600))
    # petiole with xylem water, blade
    b.append('<path d="M120,660 C140,600 150,560 170,520" stroke="#2f6a3a" stroke-width="10" fill="none" stroke-linecap="round"/>')
    b.append(arrow("M128,650 C146,598 154,566 168,532", WATER, 3.2))
    b.append(halo_text(146, 610, "water from soil", 14, "#d6ebff", "#0d2138", 600))
    b.append(big_leaf(170, 520, 560, 250, 120))
    # convective heat and transpiration around the blade
    for (x, y) in ((252, 296), (318, 258), (388, 218)):
        b.append(f'<path d="M{x},{y} q8,-10 0,-20 q-8,-10 0,-20 q8,-10 0,-20" stroke="{HEAT}" stroke-width="2.8" fill="none" stroke-linecap="round" opacity=".95"/>')
    b.append(halo_text(230, 212, "heat", 15, "#ffc2b0", "#0d2138", 700))
    for (x, y) in ((372, 500), (432, 474), (492, 438)):
        b.append(f'<path d="M{x},{y} q10,8 0,16 q-10,8 0,16" stroke="{WATER}" stroke-width="2.6" fill="none" stroke-dasharray="4 4"/>')
    b.append(halo_text(470, 548, "vapour", 14, "#d6ebff", "#0d2138", 600))
    b.append(arrow("M620,360 L540,370", CARBON, 3))
    b.append(halo_text(628, 365, "CO₂", 15, "#d9ddff", "#0d2138", 700))
    # magnified cross-section
    b.append(magnifier(890, 300, 182, "clipSec", leaf_section(890, 300, 182), "#ffffff", (400, 380),
                       "C₄ leaf in section: two cell types share one CO₂ supply", "below"))
    # coupling triangle
    nodes = {"carbon": (770, 586), "heat": (1010, 586), "water": (890, 640)}
    cols = {"carbon": CARBON, "heat": HEAT, "water": WATER}
    pairs = (("carbon", "heat"), ("heat", "water"), ("water", "carbon"))
    for a, c in pairs:
        (x1, y1), (x2, y2) = nodes[a], nodes[c]
        b.append(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="#ffffff" stroke-opacity=".55" stroke-width="2"/>')
    for k, (x, y) in nodes.items():
        b.append(f'<rect x="{x-52}" y="{y-17}" width="104" height="34" rx="17" fill="url(#node)" stroke="{cols[k]}" stroke-width="3"/>')
        b.append(text(x, y + 6, k, 15, INK, 700, "middle"))
    return svg("".join(b), "Coupled leaf model across climates",
               "A broad leaf under the sun receives water from the soil through its petiole, takes up CO2, loses vapour and "
               "exchanges heat. A magnified cross-section shows a C4 leaf with Kranz anatomy: bundle-sheath rings around the veins, "
               "mesophyll outside, a C4 acid moving from mesophyll to bundle sheath, and a stoma on the lower surface where CO2 enters "
               "and water leaves. Three linked labels, carbon, heat and water, show that the model solves them together.", defs)


# --------------------------------------------------------------------------------------------
# 3. Codyledon
# --------------------------------------------------------------------------------------------

PP = dict(r=1.0, K=10.0, a=0.4, b=0.5, m=0.3)


def pp_rhs(x, y):
    return (PP["r"] * x * (1 - x / PP["K"]) - PP["a"] * x * y, PP["b"] * PP["a"] * x * y - PP["m"] * y)


def rk4(x, y, T, dt=0.02):
    out = [(0.0, x, y)]
    t = 0.0
    while t < T:
        k1 = pp_rhs(x, y)
        k2 = pp_rhs(x + dt / 2 * k1[0], y + dt / 2 * k1[1])
        k3 = pp_rhs(x + dt / 2 * k2[0], y + dt / 2 * k2[1])
        k4 = pp_rhs(x + dt * k3[0], y + dt * k3[1])
        x += dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        y += dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        t += dt
        out.append((t, x, y))
    return out


def fokolab():
    defs = (linear("bgF", [(0, "#14182b", None), (1, "#2a1f2e", None)], 1, 1)
            + radial("glow", "#ff8a3d", "#ff8a3d", .5, .5, .5))
    b = [f'<rect width="{W}" height="{H}" fill="url(#bgF)"/>']
    b.append('<ellipse cx="900" cy="140" rx="380" ry="200" fill="#ff8a3d" opacity=".16" filter="url(#blur8)"/>')
    b.append(heading(40, 48, "Codyledon", ["Your own model, from equations to evidence, in the browser"], kcolor="#ffc59a", size=24))
    X0, Y0, WW, HH = 40, 108, 1120, 540
    b.append(f'<rect x="{X0}" y="{Y0}" width="{WW}" height="{HH}" rx="18" fill="#f7f8fa" filter="url(#shadow)"/>')
    b.append(f'<path d="M{X0},{Y0+18} a18,18 0 0 1 18,-18 h{WW-36} a18,18 0 0 1 18,18 v26 h-{WW} z" fill="#e6e9ee"/>')
    for i, c in enumerate(("#ff5f57", "#febc2e", "#28c840")):
        b.append(f'<circle cx="{X0+24+i*20}" cy="{Y0+22}" r="6.5" fill="{c}"/>')
    b.append(f'<rect x="{X0+400}" y="{Y0+10}" width="320" height="24" rx="12" fill="#ffffff"/>')
    b.append(text(X0 + 560, Y0 + 27, "Codyledon · Model Studio", 13, MUTED, 600, "middle"))
    # tabs row
    tabs = ["Model", "Simulate", "Analyse", "Diagnose", "Export"]
    for i, t in enumerate(tabs):
        x = X0 + 24 + i * 112
        on = i == 1
        b.append(f'<rect x="{x}" y="{Y0+56}" width="100" height="30" rx="15" fill="{"#ff8a3d" if on else "#ffffff"}" stroke="#d9dde3"/>')
        b.append(text(x + 50, Y0 + 76, t, 13, "#ffffff" if on else INK, 650, "middle"))
    # editor
    ex, ey, ew, eh = X0 + 24, Y0 + 104, 380, 330
    b.append(f'<rect x="{ex}" y="{ey}" width="{ew}" height="{eh}" rx="12" fill="#1c2233"/>')
    code = [("#8aa0c8", "# predator and prey, logistic prey"),
            ("#ffffff", "dx/dt = r·x·(1 − x/K) − a·x·y"),
            ("#ffffff", "dy/dt = b·a·x·y − m·y"),
            ("#8aa0c8", ""),
            ("#ffc59a", "r = 1.0   K = 10   a = 0.4"),
            ("#ffc59a", "b = 0.5   m = 0.3"),
            ("#8aa0c8", ""),
            ("#9fe0b4", "x(0) ∈ {1, 4, 8}   y(0) = 1"),
            ("#9fe0b4", "solver  RK4   dt = 0.02   t ≤ 60")]
    for i, (c, s) in enumerate(code):
        b.append(text(ex + 16, ey + 34 + i * 26, f'<tspan fill="#56607a">{i+1:>2}</tspan>  {s}', 14, c, 500,
                      extra='font-family="ui-monospace, Menlo, Consolas, monospace" xml:space="preserve"'))
    b.append(f'<rect x="{ex+16}" y="{ey+eh-52}" width="92" height="34" rx="17" fill="#ff8a3d"/>')
    b.append(f'<path d="M{ex+34},{ey+eh-43} l12,8 l-12,8z" fill="#ffffff"/>')
    b.append(text(ex + 78, ey + eh - 29, "Run", 14, "#ffffff", 700, "middle"))
    b.append(text(ex + 124, ey + eh - 29, "3 runs · finished, no solver warnings", 12, "#aab4cc", 500))
    # phase portrait (computed)
    px0, py0, pw, ph = X0 + 426, Y0 + 104, 330, 330
    b.append(f'<rect x="{px0}" y="{py0}" width="{pw}" height="{ph}" rx="12" fill="#ffffff" stroke="#e0e4ea"/>')
    b.append(text(px0 + 16, py0 + 26, "Phase portrait", 14, INK, 700))
    xmax, ymax = 9.0, 4.2

    def P(x, y):
        return px0 + 40 + x / xmax * (pw - 60), py0 + ph - 36 - y / ymax * (ph - 80)
    for i in range(10):
        for j in range(8):
            x, y = .45 + i * .9, .3 + j * .52
            dx, dy = pp_rhs(x, y)
            n = math.hypot(dx, dy) or 1
            (sx, sy) = P(x, y)
            (tx, ty) = P(x + dx / n * .32, y + dy / n * .2)
            b.append(f'<path d="M{f(sx)},{f(sy)} L{f(tx)},{f(ty)}" stroke="#c3cad6" stroke-width="1.3"/>')
    colors = ["#ff8a3d", "#4a7bd6", "#2f9e6b"]
    runs = [rk4(x0, 1.0, 60) for x0 in (1.0, 4.0, 8.0)]
    for c, run in zip(colors, runs):
        d = "M" + " L".join(f"{f(P(x, y)[0])},{f(P(x, y)[1])}" for _, x, y in run[::5])
        b.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2.4"/>')
        sx, sy = P(run[0][1], run[0][2])
        b.append(f'<circle cx="{f(sx)}" cy="{f(sy)}" r="4.5" fill="{c}"/>')
    xs = PP["m"] / (PP["b"] * PP["a"])
    ys = PP["r"] * (1 - xs / PP["K"]) / PP["a"]
    ex_, ey_ = P(xs, ys)
    b.append(f'<circle cx="{f(ex_)}" cy="{f(ey_)}" r="6" fill="#ffffff" stroke="{INK}" stroke-width="2.4"/>')
    b.append(f'<path d="M{px0+40},{py0+ph-36} H{px0+pw-16} M{px0+40},{py0+ph-36} V{py0+40}" stroke="{INK}" stroke-width="1.4"/>')
    b.append(text(px0 + pw - 16, py0 + ph - 14, "prey x", 12, MUTED, 600, "end"))
    b.append(text(px0 + 14, py0 + 52, "predator y", 12, MUTED, 600))
    b.append(f'<path d="M{f(ex_+5)},{f(ey_-5)} L{f(ex_+40)},{f(ey_-40)}" stroke="{INK}" stroke-width="1.2"/>')
    b.append(halo_text(ex_ + 44, ey_ - 44, "stable focus", 12, INK, "#ffffff", 650))
    # time series (computed) and sensitivity
    tx0, ty0, tw, th = X0 + 778, Y0 + 104, 318, 156
    b.append(f'<rect x="{tx0}" y="{ty0}" width="{tw}" height="{th}" rx="12" fill="#ffffff" stroke="#e0e4ea"/>')
    b.append(text(tx0 + 16, ty0 + 24, "Time series, run 2", 14, INK, 700))
    run = runs[1]

    def T(t, v):
        return tx0 + 16 + t / 60 * (tw - 32), ty0 + th - 16 - v / 8.5 * (th - 50)
    for idx, c in ((1, "#4a7bd6"), (2, "#c0392b")):
        d = "M" + " L".join(f"{f(T(p[0], p[idx])[0])},{f(T(p[0], p[idx])[1])}" for p in run[::10])
        b.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2.2"/>')
    b.append(text(tx0 + tw - 16, ty0 + 24, "prey", 12, "#4a7bd6", 700, "end"))
    b.append(text(tx0 + tw - 56, ty0 + 24, "predator", 12, "#c0392b", 700, "end"))
    sx0, sy0, sw, sh = tx0, ty0 + 174, tw, 156
    b.append(f'<rect x="{sx0}" y="{sy0}" width="{sw}" height="{sh}" rx="12" fill="#ffffff" stroke="#e0e4ea"/>')
    b.append(text(sx0 + 16, sy0 + 24, "Sensitivity (Sobol), layout only", 14, INK, 700))
    for i, (lab, v) in enumerate((("r", .72), ("a", .55), ("m", .4), ("b", .22), ("K", .1))):
        y = sy0 + 46 + i * 21
        b.append(text(sx0 + 28, y + 11, lab, 13, MUTED, 700, "middle"))
        b.append(f'<rect x="{sx0+44}" y="{y}" width="{f(v*(sw-70))}" height="14" rx="7" fill="#ffb27a"/>')
    # export strip
    yy = Y0 + 456
    b.append(text(X0 + 24, yy + 18, "Export", 14, INK, 700))
    for i, s in enumerate(("CSV", "analysis JSON", "SVG / PNG", "interactive HTML", "Python script")):
        x = X0 + 96 + i * 152
        b.append(f'<rect x="{x}" y="{yy}" width="140" height="28" rx="14" fill="#ffffff" stroke="#d9dde3"/>')
        b.append(text(x + 70, yy + 19, s, 13, INK, 600, "middle"))
    b.append(text(X0 + 24, Y0 + HH - 16, "Drawing of the workspace, not a screenshot. Curves: the model above, integrated; "
                  "parameters illustrative.", 12, MUTED, 500))
    return svg("".join(b), "Codyledon",
               "A drawing of the Codyledon browser workspace. A model editor holds a predator-prey model with logistic prey and "
               "illustrative parameters; a phase portrait shows the vector field and three trajectories spiralling into a stable focus; "
               "a time series shows prey and predator over time; a sensitivity panel shows the layout of a Sobol bar chart; an export "
               "row lists CSV, JSON, SVG and PNG, HTML and a Python script.", defs)


# --------------------------------------------------------------------------------------------
# 4. Fatty-acid metabolism
# --------------------------------------------------------------------------------------------

def lobule(cx, cy, R):
    out = []
    hexp = [(cx + R * math.cos(math.radians(60 * k + 30)), cy + R * math.sin(math.radians(60 * k + 30))) for k in range(6)]
    out.append(f'<path d="M' + " L".join(f"{f(x)},{f(y)}" for x, y in hexp) + 'z" fill="#7d3b3b" stroke="#f2c7b8" stroke-width="2.5"/>')
    rnd = random.Random(8)
    for k in range(18):
        a = 2 * math.pi * k / 18
        for j in range(5):
            rr = 34 + j * (R - 44) / 5
            x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
            s = 9 + j * 2.4
            out.append(f'<rect x="{f(x-s/2)}" y="{f(y-s/2)}" width="{f(s)}" height="{f(s*.8)}" rx="2.5" '
                       f'transform="rotate({f(math.degrees(a)+rnd.uniform(-8, 8))} {f(x)} {f(y)})" fill="#c9716a" stroke="#9a4d48"/>')
            out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="1.8" fill="#5a2424"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="22" fill="#2a3a62" stroke="#f2c7b8" stroke-width="2"/>')
    for x, y in hexp:
        out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="9" fill="#d9534f" stroke="#f2c7b8" stroke-width="1.5"/>')
    return "".join(out)


def cytosol_inset(cx, cy, r):
    out = [f'<rect x="{cx-r}" y="{cy-r}" width="{2*r}" height="{2*r}" fill="#f7e8df"/>']
    rnd = random.Random(4)
    for _ in range(40):
        out.append(f'<circle cx="{f(cx-r+rnd.random()*2*r)}" cy="{f(cy-r+rnd.random()*2*r)}" r="{f(rnd.uniform(1.5, 4))}" fill="#e9cfc2"/>')
    # mitochondrion
    mx, my = cx - r * .52, cy - r * .3
    out.append(f'<ellipse cx="{f(mx)}" cy="{f(my)}" rx="74" ry="40" fill="#e98d6b" stroke="#a54b30" stroke-width="3"/>')
    for k in range(6):
        x = mx - 54 + k * 21
        out.append(f'<path d="M{f(x)},{f(my-22)} q9,11 0,22 q-9,11 0,22" stroke="#a54b30" stroke-width="2.2" fill="none"/>')
    out.append(halo_text(mx, my + 62, "mitochondrion", 13, "#5a2a1a", "#f7e8df", 700, "middle"))
    # chain of steps
    lab = lambda x, y, s, c=INK: halo_text(x, y, s, 15, c, "#f7e8df", 700, "middle")  # noqa: E731
    out.append(arrow(f"M{f(mx+70)},{f(my+6)} L{f(cx-6)},{f(my+6)}", "#7a3b2a", 2.6))
    out.append(lab(cx - 10 + 46, my + 11, "acetyl-CoA"))
    out.append(arrow(f"M{f(cx+40)},{f(my+22)} L{f(cx+40)},{f(cy-4)}", "#7a3b2a", 2.6))
    out.append(halo_text(cx + 52, my + 50, "ACC", 13, "#8b3a8b", "#f7e8df", 800))
    out.append(lab(cx + 40, cy + 16, "malonyl-CoA"))
    # FAS dimer (two X-shaped lobes)
    fx, fy = cx - r * .25, cy + r * .45
    for s in (-1, 1):
        out.append(f'<ellipse cx="{f(fx+s*20)}" cy="{f(fy)}" rx="16" ry="44" transform="rotate({s*28} {f(fx+s*20)} {f(fy)})" '
                   f'fill="#9b7fd1" stroke="#5c3f9a" stroke-width="2"/>')
    out.append(halo_text(fx, fy + 66, "fatty acid synthase", 13, "#3e2a74", "#f7e8df", 700, "middle"))
    out.append(arrow(f"M{f(cx+10)},{f(cy+26)} Q{f(cx-10)},{f(cy+50)} {f(fx+34)},{f(fy-30)}", "#7a3b2a", 2.6))
    out.append(halo_text(cx + 40, cy + 50, "+2 C per cycle,", 13, "#7a3b2a", "#f7e8df", 600))
    out.append(halo_text(cx + 40, cy + 68, "uses NADPH", 13, "#7a3b2a", "#f7e8df", 600))
    # palmitate chain
    pts = zigzag(fx + 50, fy + 14, 16, 10.8, 7, 0)
    d = "M" + " L".join(f"{f(x)},{f(y)}" for x, y in pts)
    out.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>')
    for x, y in pts:
        out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="2.4" fill="{INK}"/>')
    ex, ey = pts[-1]
    out.append(f'<path d="M{f(ex)},{f(ey)} l10,-8 M{f(ex)},{f(ey)} l12,4" stroke="#c0392b" stroke-width="2.4"/>')
    out.append(halo_text(pts[8][0], pts[8][1] + 36, "palmitate, C16:0", 14, INK, "#f7e8df", 700, "middle"))
    return "".join(out)


def fatty_acid():
    defs = (linear("bgA", [(0, "#1c1426", None), (1, "#3a1f35", None)], 1, 1))
    b = [f'<rect width="{W}" height="{H}" fill="url(#bgA)"/>']
    b.append(heading(40, 50, "Fatty-acid metabolism", ["How does the liver switch", "fat synthesis on and off?"], kcolor="#e6c1e6", size=26))
    b.append(lobule(210, 430, 170))
    b.append(halo_text(210, 640, "liver lobule, hepatocyte plates", 14, "#f2d9d0", "#1c1426", 600, "middle"))
    b.append(magnifier(600, 360, 214, "clipCyt", cytosol_inset(600, 360, 214), "#ffffff", (292, 378),
                       "Inside one liver cell", "above"))
    # bistability card
    cx0, cy0, cw, ch = 862, 88, 300, 520
    b.append(f'<rect x="{cx0}" y="{cy0}" width="{cw}" height="{ch}" rx="20" fill="#ffffff" filter="url(#shadow)"/>')
    b.append(text(cx0 + 22, cy0 + 38, "Two stable states", 18, INK, 700))
    b.append(text(cx0 + 22, cy0 + 62, "reduced four-state model", 13, MUTED, 500))
    ax0, ay0, aw, ah = cx0 + 46, cy0 + 96, cw - 76, 300

    def S(u):
        # schematic fold: x(u) = u^3 - u, plotted as input vs state
        return u ** 3 - u
    pts = [(S(u), u) for u in [i / 60 * 2.6 - 1.3 for i in range(61)]]
    xs = [p[0] for p in pts]
    xmn, xmx = min(xs), max(xs)

    def M(x, y):
        return ax0 + (x - xmn) / (xmx - xmn) * aw, ay0 + ah - (y + 1.3) / 2.6 * ah
    lower = [p for p in pts if p[1] <= -1 / math.sqrt(3)]
    mid = [p for p in pts if -1 / math.sqrt(3) <= p[1] <= 1 / math.sqrt(3)]
    upper = [p for p in pts if p[1] >= 1 / math.sqrt(3)]
    for seg, dash, col in ((lower, None, "#8b3a8b"), (mid, "6 6", "#b9a6c9"), (upper, None, "#8b3a8b")):
        d = "M" + " L".join(f"{f(M(*p)[0])},{f(M(*p)[1])}" for p in seg)
        da = f' stroke-dasharray="{dash}"' if dash else ""
        b.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="4"{da} stroke-linecap="round"/>')
    knee_lo = M(S(-1 / math.sqrt(3)), -1 / math.sqrt(3))
    knee_hi = M(S(1 / math.sqrt(3)), 1 / math.sqrt(3))
    b.append(arrow(f"M{f(knee_hi[0])},{f(knee_hi[1]+10)} L{f(knee_hi[0])},{f(ay0+ah-26)}", "#c0392b", 2.4, "4 4"))
    b.append(arrow(f"M{f(knee_lo[0])},{f(knee_lo[1]-10)} L{f(knee_lo[0])},{f(ay0+26)}", "#c0392b", 2.4, "4 4"))
    b.append(f'<path d="M{ax0},{ay0+ah} H{ax0+aw} M{ax0},{ay0+ah} V{ay0}" stroke="{INK}" stroke-width="1.6"/>')
    b.append(text(ax0 + aw, ay0 + ah + 22, "acetyl-CoA supply", 13, MUTED, 600, "end"))
    b.append(text(ax0 - 14, ay0 - 12, "synthesis", 13, MUTED, 600))
    b.append(text(ax0 + aw - 4, ay0 + 40, "high", 14, "#8b3a8b", 700, "end"))
    b.append(text(ax0 + 8, ay0 + ah - 40, "low", 14, "#8b3a8b", 700))
    b.append(text(cx0 + 22, cy0 + ch - 66, "Between the two knees both states are", 13, INK, 500))
    b.append(text(cx0 + 22, cy0 + ch - 46, "stable: the switch shows hysteresis.", 13, INK, 500))
    b.append(text(cx0 + 22, cy0 + ch - 20, "schematic fold, not a fitted curve", 12, MUTED, 500))
    return svg("".join(b), "Fatty-acid metabolism",
               "A liver lobule with hepatocyte plates around a central vein. A magnified circle shows the inside of one liver cell: "
               "a mitochondrion exports acetyl-CoA, acetyl-CoA carboxylase makes malonyl-CoA, and the fatty acid synthase dimer "
               "adds two carbons per cycle using NADPH to build palmitate, a 16-carbon chain. A card shows a schematic S-shaped fold "
               "with a low and a high synthesis state, an unstable middle branch and jumps between them.", defs)


# --------------------------------------------------------------------------------------------
# 5. T-cell proliferation
# --------------------------------------------------------------------------------------------

def tcell():
    defs = (linear("bgT", [(0, "#0e1530", None), (1, "#1c2350", None)], 1, 1)
            + "".join(radial(f"dye{g}", c0, c1) for g, (c0, c1) in enumerate((
                ("#eaffd8", "#4fd16a"), ("#d8f7cf", "#45b866"), ("#c6e6c8", "#3d9a63"),
                ("#b6d1c6", "#3a7d63"), ("#a7bcc2", "#3a6466"), ("#9aa9bd", "#3b5369"))))
            + radial("dead", "#6a6f80", "#3a3f50"))
    b = [f'<rect width="{W}" height="{H}" fill="url(#bgT)"/>']
    b.append(heading(40, 50, "T-cell proliferation", ["How fast do T cells divide,", "and when do they die?"], kcolor="#c6cdf5", size=26))
    rnd = random.Random(21)
    xs = [80 + g * 132 for g in range(6)]
    cells = [(0, 360, 0)]
    nodes = [(xs[0], 360, 0, True)]
    frontier = [(xs[0], 360, 0)]
    for g in range(1, 6):
        new = []
        spread = 150 / (2 ** (g - 1)) + 8
        for (x, y, _) in frontier:
            for s in (-1, 1):
                ny = y + s * spread * .55
                alive = rnd.random() > .17 * g / 2
                nodes.append((xs[g], ny, g, alive))
                b.append(f'<path d="M{x},{f(y)} C{x+60},{f(y)} {xs[g]-60},{f(ny)} {xs[g]},{f(ny)}" stroke="#8c97c9" stroke-opacity=".45" stroke-width="1.4" fill="none"/>')
                if alive:
                    new.append((xs[g], ny, g))
        frontier = new
    for (x, y, g, alive) in nodes:
        r = 18 - g * 2.1
        if alive:
            b.append(f'<circle cx="{x}" cy="{f(y)}" r="{f(r+7)}" fill="#6be07f" opacity="{f(.32/(g+1))}"/>')
            b.append(shaded_sphere(x, y, r, f"dye{g}", "#0c1426", .4))
        else:
            for k in range(4):
                a = rnd.uniform(0, 2 * math.pi)
                b.append(f'<circle cx="{f(x+r*.7*math.cos(a))}" cy="{f(y+r*.7*math.sin(a))}" r="{f(r*.35)}" fill="url(#dead)"/>')
    for g, x in enumerate(xs):
        b.append(text(x, 600, str(g), 15, "#ffffff", 700, "middle"))
    b.append(text(xs[0] - 20, 628, "generation   ·   the dye halves at every division, dead cells fragment", 13, "#c6cdf5", 500))
    # card: models
    cx0, cy0, cw, ch = 806, 40, 356, 596
    b.append(f'<rect x="{cx0}" y="{cy0}" width="{cw}" height="{ch}" rx="20" fill="#ffffff" filter="url(#shadow)"/>')
    # CFSE histogram
    b.append(text(cx0 + 22, cy0 + 36, "Dye dilution data", 17, INK, 700))
    hx0, hy0, hw, hh = cx0 + 22, cy0 + 52, cw - 44, 120
    heights = [.35, .7, 1.0, .8, .45, .2]
    d = f"M{hx0},{hy0+hh}"
    for i in range(200):
        u = i / 199
        v = sum(hgt * math.exp(-((u - (.88 - k * .155)) / .035) ** 2) for k, hgt in enumerate(heights))
        d += f" L{f(hx0+u*hw)},{f(hy0+hh-v*(hh-10))}"
    d += f" L{hx0+hw},{hy0+hh}z"
    b.append(f'<path d="{d}" fill="#c9f0cf" stroke="#2f9e6b" stroke-width="2"/>')
    b.append(f'<path d="M{hx0},{hy0+hh} H{hx0+hw}" stroke="{INK}" stroke-width="1.4"/>')
    b.append(text(hx0 + hw, hy0 + hh + 18, "dye per cell (log) →", 12, MUTED, 600, "end"))
    b.append(text(hx0, hy0 + hh + 18, "← later generations", 12, MUTED, 600))
    # Smith-Martin timeline
    y = cy0 + 236
    b.append(text(cx0 + 22, y, "Smith–Martin", 17, INK, 700))
    b.append(text(cx0 + 22, y + 22, "a random wait, then a fixed phase", 13, MUTED, 500))
    bx = cx0 + 22
    b.append(f'<rect x="{bx}" y="{y+36}" width="170" height="26" rx="13" fill="url(#aGrad)"/>')
    b.append(f'<rect x="{bx+176}" y="{y+36}" width="134" height="26" rx="13" fill="#6f7fd6"/>')
    b.append(text(bx + 85, y + 54, "A: random wait", 13, INK, 700, "middle"))
    b.append(text(bx + 243, y + 54, "B: fixed length", 13, "#ffffff", 700, "middle"))
    b.append(text(cx0 + 22, y + 84, "death possible in each phase", 12, MUTED, 500))
    # Cyton competing times
    y = cy0 + 360
    b.append(text(cx0 + 22, y, "Cyton", 17, INK, 700))
    b.append(text(cx0 + 22, y + 22, "time to divide against time to die:", 13, MUTED, 500))
    b.append(text(cx0 + 22, y + 40, "whichever comes first", 13, MUTED, 500))
    gx0, gy0, gw, gh = cx0 + 22, y + 56, cw - 44, 120

    def lognorm(t, mu, s):
        return 0 if t <= 0 else math.exp(-((math.log(t) - mu) ** 2) / (2 * s * s)) / (t * s * math.sqrt(2 * math.pi))
    for mu, s, col, lab in ((math.log(10), .28, "#2f9e6b", "divide"), (math.log(20), .35, "#c0392b", "die")):
        vals = [lognorm(.25 + i * .25, mu, s) for i in range(160)]
        vm = max(vals)
        d = "M" + " L".join(f"{f(gx0+i/159*gw)},{f(gy0+gh-v/vm*(gh-14))}" for i, v in enumerate(vals))
        b.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="3"/>')
        im = vals.index(vm)
        b.append(text(gx0 + im / 159 * gw + 8, gy0 + 16, lab, 13, col, 700))
    b.append(f'<path d="M{gx0},{gy0+gh} H{gx0+gw}" stroke="{INK}" stroke-width="1.4"/>')
    b.append(text(gx0 + gw, gy0 + gh + 18, "time since last division", 12, MUTED, 600, "end"))
    b.append(text(cx0 + 22, cy0 + ch - 16, "all curves illustrative", 12, MUTED, 500))
    defs += linear("aGrad", [(0, "#b9c3f2", None), (1, "#e6eafc", None)], 1, 0)
    return svg("".join(b), "T-cell proliferation",
               "A lineage tree of T cells over five generations: each division halves a green dye, so cells fade from bright to dim, "
               "and some cells die and fragment. A card shows an illustrative dye-dilution histogram with one peak per generation, the "
               "Smith-Martin model as a random wait followed by a phase of fixed length, and the Cyton model as competing distributions "
               "of the time to divide and the time to die.", defs)


ABSTRACTS = {
    "plant-logic": plant_logic,
    "leaf-model": leaf_model,
    "fokolab": fokolab,
    "fatty-acid": fatty_acid,
    "tcell": tcell,
}


def main():
    # Superseded on 22 Dec 2026: the published abstracts come from tools/acts.py (three-acts design);
    # plant-logic.svg is the public, formula-free variant of the r27 three-acts abstract.
    if "--old" not in sys.argv:
        sys.exit("abstracts.py is the retired second design; run tools/acts.py (or pass --old to write it anyway)")
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in ABSTRACTS.items():
        (OUT / f"{name}.svg").write_text(fn(), encoding="utf-8")
        print("wrote", OUT / f"{name}.svg")


if __name__ == "__main__":
    main()
