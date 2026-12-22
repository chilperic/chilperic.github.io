"""Graphical abstracts in the "three acts" language (third design, 22 Dec 2026).

The same visual grammar as the current Plant Logic abstract: a night page, a header with the
project mark, title and question, the central relation on the right, then three acts read left to
right with no boxes. Each act has a kicker (what kind of question), one word, and the relation it
tests. Every drawing is schematic and labelled as such; curves that look computed are computed
here from the stated equations.

    python3 tools/acts.py [--codyledon PATH_TO_chilperic_ode_solver]

writes assets/abstracts/{fatty-acid,tcell,leaf-model,fokolab}.svg (1600 x 900). With --codyledon it
also writes the 3:2 research covers and the four "models move" previews into that repository's
site/assets/research/, so both sites show one design from one source.
"""
from __future__ import annotations

import base64
import math
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "abstracts"
FONTS = ROOT / "assets" / "fonts"
W, H = 1600, 900
SANS = "Inter, 'Helvetica Neue', Arial, sans-serif"
DISPLAY = "Fraunces, 'Source Serif 4', Georgia, serif"
SERIF = "'Source Serif 4', Georgia, serif"
MONO = "'JetBrains Mono', 'SFMono-Regular', Menlo, Consolas, monospace"
WHITE, SOFT, DIM = "#f4f7f9", "#c9d6e2", "#8fa6b8"
GOLD, GREEN, ROSE, BLUE, VIOLET, TEAL = "#e8b75a", "#86c96f", "#e0897a", "#79aee0", "#b39af0", "#6fd3c8"


def f(x):
    return f"{x:.1f}"


def m(s):
    """Inline maths: _x or _{xy} subscript, lone Latin letters in italic serif."""
    out, i = [], 0
    maths = any(c in s for c in "=_/²³ᵍ") or len(s) <= 3
    while i < len(s):
        ch = s[i]
        if ch == "_" and i + 1 < len(s):
            if s[i + 1] == "{":
                k = s.index("}", i + 1)
                body, i = s[i + 2:k], k + 1
            else:
                body, i = s[i + 1], i + 2
            out.append(f'<tspan dy="5" font-size="70%">{body}</tspan><tspan dy="-5">\u200a</tspan>')
            continue
        nxt = s[i + 1] if i + 1 < len(s) else ""
        lone = maths and ch.isascii() and ch.isalpha() and (i == 0 or not s[i - 1].isalpha()) and not nxt.isalpha()
        out.append(f'<tspan font-family="{SERIF}" font-style="italic">{ch}</tspan>' if lone else ch)
        i += 1
    return "".join(out)


def t(x, y, s, size=15, fill=WHITE, weight=500, anchor="start", family=SANS, extra=""):
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>')


def note(x, y, lines, anchor="start", fill=DIM, size=12.5):
    return "".join(t(x, y + 17 * i, s, size, fill, 500, anchor) for i, s in enumerate(lines))


def act_head(x, y, word, kicker, color, rel, rel2=None):
    o = [t(x, y, kicker.upper(), 12.5, color, 700, extra='letter-spacing="1.6"'),
         t(x, y + 46, word, 44, WHITE, 500, family=DISPLAY, extra='letter-spacing="-.5"'),
         t(x, y + 84, m(rel), 19, SOFT, 500)]
    if rel2:
        o.append(t(x, y + 112, m(rel2), 19, SOFT, 500))
    return "".join(o)


def P(pts):
    return "M" + " L".join(f"{f(a)},{f(b)}" for a, b in pts)


def arrow(d, color, w=2.4, dash=None, op=1, tip="tipW"):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" stroke="{color}" stroke-width="{w}" fill="none" stroke-linecap="round" opacity="{op}"{da} marker-end="url(#{tip})"/>'


TIPS = (("tipG", GOLD), ("tipR", ROSE), ("tipW", "#9fb2c3"), ("tipB", BLUE), ("tipV", VIOLET), ("tipE", GREEN), ("tipT", TEAL))


def font_face():
    faces = []
    for fam, file, style, weight in (("Inter", "Inter-normal-latin.woff2", "normal", "400 800"),
                                     ("Fraunces", "Fraunces-normal-latin.woff2", "normal", "400 700"),
                                     ("Source Serif 4", "SourceSerif4-italic-latin.woff2", "italic", "400"),
                                     ("Source Serif 4", "SourceSerif4-normal-latin.woff2", "normal", "400 600")):
        q = FONTS / file
        if q.exists():
            faces.append(f"@font-face{{font-family:'{fam}';font-style:{style};font-weight:{weight};"
                         f"src:url(data:font/woff2;base64,{base64.b64encode(q.read_bytes()).decode()}) format('woff2')}}")
    return "<style>" + "".join(faces) + "</style>"


def mark(slug):
    p = ROOT / "assets" / "marks" / f"{slug}.svg"
    s = p.read_text()
    s = s[s.index("<svg"):]
    s = s.replace("<title>", "<desc>").replace("</title>", "</desc>")
    return s.replace("<svg ", '<svg x="36" y="26" width="64" height="64" ', 1)


def page(slug, title, question, rel, rel2, acts, glows, desc, y0=0, h=H):
    """Assemble one abstract. y0/h let the same scene be framed 16:9 or 3:2."""
    b = [f'<rect x="0" y="{y0}" width="{W}" height="{h}" fill="url(#bg)"/>']
    for cx, cy, r, c in glows:
        b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*.85}" fill="{c}" opacity=".2" filter="url(#blur)"/>')
    b.append(mark(slug))
    b.append(t(112, 58, title, 30, WHITE, 600, family=DISPLAY))
    b.append(t(112, 84, question, 15, SOFT, 500))
    b.append(t(1564, 52, m(rel), 19, WHITE, 500, "end"))
    if rel2:
        b.append(t(1564, 80, m(rel2), 16, SOFT, 500, "end"))
    b.append(t(1564, 104, "schematic throughout: no data shown", 11.5, DIM, 500, "end"))
    b.append('<path d="M40,124 H1560" stroke="#ffffff" stroke-opacity=".14"/>')
    for x in (600, 1090):
        b.append(f'<path d="M{x},160 V840" stroke="#ffffff" stroke-opacity=".1"/>')
    b.extend(acts)
    defs = ('<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1523"/><stop offset="1" stop-color="#152c44"/></linearGradient>'
            '<linearGradient id="gv" x1="0" x2="1"><stop offset="0" stop-color="#86c96f"/><stop offset=".55" stop-color="#e8b75a"/><stop offset="1" stop-color="#b39af0"/></linearGradient>'
            '<linearGradient id="leafG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8fd07a"/><stop offset="1" stop-color="#2f7d45"/></linearGradient>'
            '<radialGradient id="sunG"><stop offset="0" stop-color="#fff1b8"/><stop offset=".6" stop-color="#f2c14e"/><stop offset="1" stop-color="#e09a2b"/></radialGradient>'
            '<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>'
            + "".join(f'<marker id="{i}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="{c}"/></marker>' for i, c in TIPS))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {y0} {W} {h}" width="{W}" height="{h}" role="img" aria-labelledby="gt gd">'
            f'<title id="gt">{title}: graphical abstract</title><desc id="gd">{desc}</desc>'
            f'<defs>{font_face()}{defs}</defs>{"".join(b)}</svg>\n')



# ------------------------------------------------------------------------------------------
# illustration pieces (schematic anatomy and instruments, drawn to the same night palette)
# ------------------------------------------------------------------------------------------

def tcell_icon(x, y, r, dye=1.0, rnd=None):
    """A lymphocyte: round body, microvilli, a large nucleus; green fill = remaining dye."""
    rnd = rnd or random.Random(int(x * 7 + y))
    o = []
    if r >= 6:
        for k in range(9):
            a = 2 * math.pi * k / 9 + rnd.uniform(-.2, .2)
            o.append(f'<path d="M{f(x+r*math.cos(a))},{f(y+r*math.sin(a))} l{f(.16*r*math.cos(a))},{f(.16*r*math.sin(a))}" stroke="#d8f0cf" stroke-opacity=".4" stroke-width="{f(max(.8, r/9))}" stroke-linecap="round"/>')
    o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r+4)}" fill="{GREEN}" opacity="{.25*dye:.2f}"/>')
    o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="#20402f" stroke="#d8f0cf" stroke-width="{f(max(1, r/8))}"/>')
    o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{GREEN}" fill-opacity="{.15+.75*dye:.2f}"/>')
    if r >= 5:
        o.append(f'<circle cx="{f(x+.12*r)}" cy="{f(y-.08*r)}" r="{f(.6*r)}" fill="#5a4a8c" fill-opacity=".85" stroke="#c9b9ff" stroke-opacity=".6" stroke-width="{f(max(.6, r/14))}"/>')
    return "".join(o)


def apoptotic(x, y, r, rnd):
    o = []
    for _ in range(6):
        a, d = rnd.uniform(0, 6.3), rnd.uniform(.2, 1.1) * r
        o.append(f'<circle cx="{f(x+d*math.cos(a))}" cy="{f(y+d*math.sin(a))}" r="{f(rnd.uniform(.18,.42)*r)}" fill="#8fa6b8" fill-opacity=".55" stroke="#c9d6e2" stroke-opacity=".5" stroke-width=".8"/>')
    return "".join(o)


def hepatocyte(x, y, r, droplets, seed=3):
    """A liver cell: rounded hexagon, nucleus, lipid droplets (gold) for stored triglyceride."""
    rnd = random.Random(seed)
    pts = [(x + r * math.cos(math.pi / 3 * k + .2), y + r * math.sin(math.pi / 3 * k + .2)) for k in range(6)]
    o = [f'<path d="{P(pts)} Z" fill="#3a2a35" fill-opacity=".9" stroke="#e7b9c8" stroke-opacity=".7" stroke-width="2" stroke-linejoin="round"/>',
         f'<circle cx="{f(x-.25*r)}" cy="{f(y-.1*r)}" r="{f(.26*r)}" fill="#5a4a8c" stroke="#c9b9ff" stroke-opacity=".7" stroke-width="1.2"/>']
    for _ in range(droplets):
        for _try in range(30):
            a, d = rnd.uniform(0, 6.3), rnd.uniform(.15, .68) * r
            px, py = x + d * math.cos(a), y + d * math.sin(a)
            if math.hypot(px - (x - .25 * r), py - (y - .1 * r)) > .36 * r:
                break
        rr = rnd.uniform(.07, .13) * r
        o.append(f'<circle cx="{f(px)}" cy="{f(py)}" r="{f(rr)}" fill="{GOLD}" fill-opacity=".9" stroke="#fff1c8" stroke-opacity=".7" stroke-width=".8"/>')
    return "".join(o)


def enzyme(x, y, s, c, sub=None):
    """Pac-man enzyme with an active site; optional substrate (hexagon) bound."""
    o = [f'<path d="M{f(x)},{f(y)} L{f(x+22*s)},{f(y-12*s)} A{f(25*s)},{f(25*s)} 0 1 0 {f(x+22*s)},{f(y+12*s)} Z" fill="{c}" fill-opacity=".85" stroke="#ffffff" stroke-opacity=".5" stroke-width="1.2"/>']
    if sub:
        hx, hy = x + 14 * s, y
        hp = [(hx + 6 * s * math.cos(math.pi / 3 * k), hy + 6 * s * math.sin(math.pi / 3 * k)) for k in range(6)]
        o.append(f'<path d="{P(hp)} Z" fill="{sub}" stroke="#ffffff" stroke-opacity=".6" stroke-width="1"/>')
    return "".join(o)


def hexsub(x, y, s, c):
    hp = [(x + 6 * s * math.cos(math.pi / 3 * k), y + 6 * s * math.sin(math.pi / 3 * k)) for k in range(6)]
    return f'<path d="{P(hp)} Z" fill="{c}" stroke="#ffffff" stroke-opacity=".6" stroke-width="1"/>'


def stopwatch(x, y, r, c, hand):
    a = math.radians(hand - 90)
    return (f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="#0f2033" stroke="{c}" stroke-width="2.4"/>'
            f'<path d="M{f(x)},{f(y-r-1)} v-5 M{f(x-4)},{f(y-r-6)} h8" stroke="{c}" stroke-width="2.4" stroke-linecap="round"/>'
            f'<path d="M{f(x)},{f(y)} L{f(x+.75*r*math.cos(a))},{f(y+.75*r*math.sin(a))}" stroke="{c}" stroke-width="2.2" stroke-linecap="round"/>'
            f'<circle cx="{f(x)}" cy="{f(y)}" r="2" fill="{c}"/>')


def leaf_section(cx, cy, r, stage, cid):
    """Schematic leaf cross-section around one vein: stage 0 C3, 1 C3-C4, 2 C4 (Kranz)."""
    o = [f'<clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>',
         f'<circle cx="{cx}" cy="{cy}" r="{r+5}" fill="#0f2033" stroke="{(GREEN, GOLD, VIOLET)[stage]}" stroke-width="2.6"/>',
         f'<g clip-path="url(#{cid})"><rect x="{cx-r}" y="{cy-r}" width="{2*r}" height="{2*r}" fill="#e9f5e2"/>']
    rs = r * .62
    nm = 10
    for k in range(nm):                     # mesophyll ring
        a = 2 * math.pi * k / nm
        mx, my = cx + rs * 1.25 * math.cos(a), cy + rs * 1.25 * math.sin(a)
        o.append(f'<ellipse cx="{f(mx)}" cy="{f(my)}" rx="{f(r*.2)}" ry="{f(r*.14)}" transform="rotate({f(math.degrees(a))} {f(mx)} {f(my)})" fill="#bfe3b0" stroke="#5c9a55" stroke-width=".9"/>')
        for j in (-1, 1):
            o.append(f'<circle cx="{f(mx+j*r*.06*math.sin(a))}" cy="{f(my-j*r*.06*math.cos(a))}" r="{f(r*.035)}" fill="#3f8f45"/>')
    ns = 8
    for k in range(ns):                     # bundle sheath
        a = 2 * math.pi * k / ns + .2
        bx, by = cx + rs * .62 * math.cos(a), cy + rs * .62 * math.sin(a)
        o.append(f'<circle cx="{f(bx)}" cy="{f(by)}" r="{f(r*.15)}" fill="{("#e3f0dc", "#d4ecc6", "#b9e0a6")[stage]}" stroke="#4f8a49" stroke-width="{(.8, 1.2, 1.8)[stage]}"/>')
        for j in range(stage * 2):
            o.append(f'<circle cx="{f(bx+(j-stage+.5)*r*.05)}" cy="{f(by+r*.04*(j%2*2-1))}" r="{f(r*.035)}" fill="#2f7d45"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{f(r*.2)}" fill="#c6d9a3" stroke="#6b8f3a" stroke-width="1"/></g>')
    return "".join(o)


def sun_icon(x, y, r):
    o = [f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="url(#sunG)"/>']
    for k in range(8):
        a = math.pi / 4 * k
        o.append(f'<path d="M{f(x+(r+3)*math.cos(a))},{f(y+(r+3)*math.sin(a))} l{f(4*math.cos(a))},{f(4*math.sin(a))}" stroke="#f2c14e" stroke-width="1.8" stroke-linecap="round"/>')
    return "".join(o)


def cloud(x, y, s):
    return (f'<path d="M{f(x-14*s)},{f(y+6*s)} a{f(7*s)},{f(7*s)} 0 0 1 {f(4*s)},{f(-12*s)} a{f(9*s)},{f(9*s)} 0 0 1 {f(16*s)},{f(-2*s)} '
            f'a{f(7*s)},{f(7*s)} 0 0 1 {f(8*s)},{f(14*s)} Z" fill="#c9d6e2" fill-opacity=".85"/>')


# ==========================================================================================
# Fatty-acid metabolism
# ==========================================================================================

def fa_build():
    o = []
    # acetyl-CoA -> malonyl-CoA by ACC, then into the synthase
    o.append(hepatocyte(88, 470, 40, 5, seed=2))
    o.append(t(88, 532, "a liver cell", 11.5, DIM, 600, "middle"))
    o.append(f'<path d="M110,446 C126,420 120,380 108,362" stroke="#ffffff" stroke-opacity=".3" stroke-width="1.2" fill="none" stroke-dasharray="3 4"/>')
    o.append(t(52, 350, "acetyl-CoA", 15, SOFT, 600))
    o.append(arrow("M140,345 H232", GOLD, tip="tipG") + t(186, 334, "ACC", 12.5, GOLD, 700, "middle"))
    o.append(t(244, 350, "malonyl-CoA", 15, "#f2d48f", 600))
    cx, cy, R = 270, 610, 118
    o.append(arrow(f"M286,362 C300,400 286,440 {cx},{cy-R-30}", GOLD, tip="tipG"))
    o.append(t(300, 420, "+2 C each turn", 12.5, GOLD, 600))
    # the cycle: four stations, clockwise
    st = [(-90, "KS", "condense", GOLD), (0, "KR", "reduce", BLUE), (90, "DH", "dehydrate", TEAL), (180, "ER", "reduce", BLUE)]
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#ffffff" stroke-opacity=".12" stroke-width="18"/>')
    for k in range(4):
        a0, a1 = math.radians(st[k][0] + 17), math.radians(st[k][0] + 73)
        d = f"M{f(cx+R*math.cos(a0))},{f(cy+R*math.sin(a0))} A{R},{R} 0 0 1 {f(cx+R*math.cos(a1))},{f(cy+R*math.sin(a1))}"
        o.append(arrow(d, "#cfe0ee", 2.4, op=.8))
    for ang, code, word, c in st:
        a = math.radians(ang)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="24" fill="#0f2033" stroke="{c}" stroke-width="3"/>')
        o.append(t(x, y + 5, code, 13.5, c, 800, "middle"))
        lx, ly = cx + (R + 46) * math.cos(a), cy + (R + 46) * math.sin(a)
        anc = "middle" if ang in (-90, 90) else ("start" if ang == 0 else "end")
        if ang == -90:
            continue
        o.append(t(lx + (-8 if ang == 0 else 8 if ang == 180 else 0), ly + 5 + (8 if ang == 90 else 0), word, 13, SOFT, 600, anc))
        o.append(t(cx + 34, cy - R - 2, "condense", 13, SOFT, 600))
    for ang in (0, 180):
        a = math.radians(ang)
        x, y = cx + (R + 26) * math.cos(a), cy + (R + 26) * math.sin(a) + 30
        o.append(t(x, y, "NADPH", 11.5, "#f2d48f", 700, "start" if ang == 0 else "end"))
    o.append(f'<ellipse cx="{cx-26}" cy="{cy}" rx="52" ry="70" fill="{TEAL}" fill-opacity=".09" stroke="{TEAL}" stroke-opacity=".3" stroke-width="1.4"/>'
             f'<ellipse cx="{cx+26}" cy="{cy}" rx="52" ry="70" fill="{TEAL}" fill-opacity=".09" stroke="{TEAL}" stroke-opacity=".3" stroke-width="1.4"/>')
    # the swinging arm (ACP) carries the growing chain from station to station
    o.append(f'<path d="M{cx+40},{cy+40} C{cx+56},{cy+10} {cx+58},{cy-40} {cx+64},{cy-80}" stroke="{SOFT}" stroke-width="2.2" fill="none" stroke-dasharray="2 4"/>')
    o.append(f'<path d="{P([(cx+64+k*7, cy-80-(5 if k%2 else 0)) for k in range(5)])}" stroke="{GOLD}" stroke-width="2.6" fill="none" stroke-linejoin="round"/>')
    o.append(t(cx + 30, cy + 62, "ACP arm", 11, DIM, 600))
    o.append(t(cx - 8, cy + 6, "FAS", 34, WHITE, 500, "middle", DISPLAY, 'stroke="#13253a" stroke-width="5" paint-order="stroke"'))
    o.append(t(cx - 8, cy + 30, "fatty acid synthase", 11.5, SOFT, 600, "middle"))
    # the chain grows out: 16 carbons, coloured by the turn that added them
    x0, y0, dy, dx = 500, 420, 23, 16
    pts = [(x0 + (dx if i % 2 else -dx), y0 + i * dy) for i in range(16)]
    for i in range(15):
        c = "#cfe0ee" if i < 1 else (GOLD if (i // 2) % 2 == 0 else "#f6dfa6")
        o.append(f'<path d="M{f(pts[i][0])},{f(pts[i][1])} L{f(pts[i+1][0])},{f(pts[i+1][1])}" stroke="{c}" stroke-width="4" stroke-linecap="round"/>')
    for i in range(1, 15, 2):
        o.append(f'<circle cx="{f(pts[i][0]+12)}" cy="{f(pts[i][1]+dy/2)}" r="2.2" fill="{GOLD}" opacity=".7"/>')
    ex, ey = pts[-1]
    o.append(f'<path d="M{f(ex)},{f(ey)} l12,18 M{f(ex)},{f(ey)} l-16,10" stroke="{ROSE}" stroke-width="3" stroke-linecap="round"/>')
    o.append(t(ex + 18, ey + 34, "COOH", 12.5, ROSE, 700))
    o.append(t(x0 - 30, y0 - 20, "palmitate, C16:0", 13.5, WHITE, 700, "middle"))
    o.append(t(x0 - 30, y0 - 4, "after 7 turns", 11.5, DIM, 600, "middle"))
    o.append(arrow(f"M{cx+R*0.9},{cy-R*0.35} C410,560 430,520 468,500", "#cfe0ee", 2, op=.6))
    return "".join(o)


def fa_switch():
    o = []
    X0, X1, Y0, Y1 = 660, 1040, 360, 790

    def px(u):
        return X0 + (u + 1) / 2 * (X1 - X0)

    def py(x):
        return Y1 - (x + 1.45) / 2.9 * (Y1 - Y0)
    kn = 1 / math.sqrt(3)
    uk = kn ** 3 - kn                     # -0.385: knee of the upper branch
    o.append(f'<rect x="{f(px(uk))}" y="{Y0}" width="{f(px(-uk)-px(uk))}" height="{Y1-Y0}" fill="{ROSE}" opacity=".08"/>')
    o.append(t((px(uk) + px(-uk)) / 2, Y0 + 18, "two stable states", 12.5, ROSE, 700, "middle"))
    o.append(f'<path d="M{X0},{Y1} H{X1}" stroke="#ffffff" stroke-opacity=".35"/><path d="M{X0},{Y1} V{Y0-10}" stroke="#ffffff" stroke-opacity=".35" marker-end="url(#tipW)"/>')
    o.append(t(X1, Y1 + 22, "input signal →", 12, DIM, 600, "end") + t(X0 + 8, Y0 - 2, "synthesis", 12.5, DIM, 600))
    xs = [-1.45 + 2.9 * i / 600 for i in range(601)]
    low = [(px(x ** 3 - x), py(x)) for x in xs if x < -kn and abs(x ** 3 - x) <= 1]
    mid = [(px(x ** 3 - x), py(x)) for x in xs if -kn <= x <= kn]
    high = [(px(x ** 3 - x), py(x)) for x in xs if x > kn and abs(x ** 3 - x) <= 1]
    o.append(f'<path d="{P(low)}" stroke="{BLUE}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    o.append(f'<path d="{P(high)}" stroke="{GOLD}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    o.append(f'<path d="{P(mid)}" stroke="#ffffff" stroke-opacity=".55" stroke-width="2" stroke-dasharray="6 6" fill="none"/>')

    def root(u, lo, hi):
        for _ in range(60):
            c = (lo + hi) / 2
            if (c ** 3 - c - u) * (lo ** 3 - lo - u) <= 0:
                hi = c
            else:
                lo = c
        return (lo + hi) / 2
    up = root(-uk, kn, 1.5)
    dn = root(uk, -1.5, -kn)
    o.append(arrow(f"M{f(px(-uk))},{f(py(-kn)-10)} V{f(py(up)+12)}", ROSE, 2.6, "5 5", tip="tipR"))
    o.append(arrow(f"M{f(px(uk))},{f(py(kn)+10)} V{f(py(dn)-12)}", ROSE, 2.6, "5 5", tip="tipR"))
    o.append(t(px(-uk) + 10, (py(-kn) + py(up)) / 2, "switch on", 12.5, ROSE, 700))
    o.append(t(px(uk) - 10, (py(kn) + py(dn)) / 2, "switch off", 12.5, ROSE, 700, "end"))
    o.append(t(X1 - 4, py(1.25) - 14, "high", 14, GOLD, 700, "end") + t(X0 + 16, py(-1.05) - 22, "low", 14, BLUE, 700))
    o.append(hepatocyte(712, 440, 34, 14, seed=8) + t(712, 492, "fat made and stored", 11.5, GOLD, 700, "middle"))
    o.append(hepatocyte(990, 690, 34, 2, seed=9) + t(990, 742, "little synthesis", 11.5, BLUE, 700, "middle"))
    o.append(note(X0, Y1 + 50, ["Between the knees the past decides the state: hysteresis.",
                                "Curve: the normal form of a fold, not the fitted liver model."]))
    return "".join(o)


def fa_measure():
    o = []
    X0, X1, Y0, Y1 = 1140, 1540, 360, 560
    o.append(f'<path d="M{X0},{Y1} H{X1}" stroke="#ffffff" stroke-opacity=".35"/><path d="M{X0},{Y1} V{Y0-10}" stroke="#ffffff" stroke-opacity=".35" marker-end="url(#tipW)"/>')
    Km, S1 = 1.0, 9.0

    def py(v):
        return Y1 - v * (Y1 - Y0 - 30)
    pts = [(X0 + s / S1 * (X1 - X0), py(s / (Km + s))) for s in [S1 * i / 200 for i in range(201)]]
    o.append(f'<path d="M{X0},{f(py(1))} H{X1}" stroke="{VIOLET}" stroke-opacity=".6" stroke-dasharray="5 5"/>' + t(X1, py(1) - 8, m("V_{max}"), 14, VIOLET, 600, "end"))
    o.append(f'<path d="{P(pts)}" stroke="{VIOLET}" stroke-width="4.5" fill="none" stroke-linecap="round"/>')
    xk = X0 + Km / S1 * (X1 - X0)
    o.append(f'<path d="M{f(xk)},{Y1} V{f(py(.5))} H{X0}" stroke="#ffffff" stroke-opacity=".5" stroke-dasharray="3 4" fill="none"/>')
    o.append(t(xk, Y1 + 20, m("K_m"), 14, SOFT, 600, "middle") + t(X0 - 8, py(.5) + 5, "½", 13, SOFT, 600, "end"))
    o.append(t(X1, Y1 + 20, m("substrate S →"), 12, DIM, 600, "end") + t(X0 + 8, Y0 - 2, m("rate v"), 12.5, DIM, 600))
    ex, ey = 1312, 506
    o.append(enzyme(ex, ey, .8, VIOLET) + hexsub(ex + 40, ey, .9, GOLD) + t(ex + 54, ey + 5, "⇌", 15, SOFT, 600)
             + enzyme(ex + 78, ey, .8, VIOLET, GOLD) + t(ex + 112, ey + 5, "→", 15, SOFT, 600)
             + enzyme(ex + 136, ey, .8, VIOLET) + f'<circle cx="{ex+176}" cy="{ey}" r="5.5" fill="{ROSE}" stroke="#fff" stroke-opacity=".6"/>')
    o.append(t(ex + 6, ey + 30, "E + S", 11, DIM, 600) + t(ex + 82, ey + 30, "ES", 11, DIM, 600) + t(ex + 140, ey + 30, "E + P", 11, DIM, 600))
    # constants gathered from many studies -> the range carried into the model
    ya = 650
    o.append(t(X0, ya - 18, "reported constants, many studies (illustrative)", 12.5, DIM, 600))
    rnd = random.Random(5)
    for j, (name, c, mu) in enumerate((("ACC", GOLD, .38), ("FAS", TEAL, .58))):
        y = ya + 26 + j * 56
        o.append(t(X0, y + 5, name, 13, c, 800))
        o.append(f'<path d="M{X0+52},{y} H{X1}" stroke="#ffffff" stroke-opacity=".18"/>')
        lo, hi = X0 + 52 + (mu - .14) * (X1 - X0 - 52), X0 + 52 + (mu + .14) * (X1 - X0 - 52)
        o.append(f'<rect x="{f(lo)}" y="{y-12}" width="{f(hi-lo)}" height="24" rx="12" fill="{c}" opacity=".16"/>')
        for _ in range(9):
            x = X0 + 52 + min(.97, max(.03, rnd.gauss(mu, .13))) * (X1 - X0 - 52)
            o.append(f'<circle cx="{f(x)}" cy="{f(y+rnd.uniform(-5,5))}" r="4.2" fill="{c}" opacity=".9"/>')
    o.append(t(X1, ya + 140, m("K_m , log scale →"), 12, DIM, 600, "end"))
    o.append(note(X0, ya + 172, ["Shaded: the range a model can defend.", "Kinetic data compiled in Bioscience Reports, 2023."]))
    return "".join(o)


def fatty_acid(y0=0, h=H):
    return page("fatty-acid", "Fatty-acid metabolism", "How does the liver switch fatty-acid synthesis on and off?",
                "acetyl-CoA + 7 malonyl-CoA + 14 NADPH → palmitate", "one pathway, enzyme kinetics, and a switch with memory",
                [act_head(52, 170, "Build", "enzyme kinetics", GOLD, "four steps per turn, two NADPH", "+2 carbons each turn, 7 turns"), fa_build(),
                 act_head(628, 170, "Switch", "bistability", ROSE, "dx/dt = u + x − x³", "two stable states between the knees"), fa_switch(),
                 act_head(1120, 170, "Measure", "kinetic data", VIOLET, "v = V_{max} S / (K_m + S)", "constants with sources and ranges"), fa_measure()],
                [(300, 560, 300, "#7a5a2a"), (840, 560, 250, "#6a3550"), (1340, 540, 260, "#4c3f7a")],
                "Three acts. Build: acetyl-CoA becomes malonyl-CoA by ACC; fatty acid synthase runs a four-step cycle (condense, reduce, "
                "dehydrate, reduce), adding two carbons per turn until palmitate, C16:0, after seven turns. Switch: the S-shaped curve of steady "
                "states of a fold; between the knees a low and a high synthesis state are both stable, so the system remembers its past. "
                "Measure: a Michaelis-Menten curve and reported constants from many studies narrowed to a defensible range. Schematic.",
                y0, h)


# ==========================================================================================
# T-cell proliferation
# ==========================================================================================

def tc_divide():
    o = []
    rnd = random.Random(7)
    gx = [80 + g * 94 for g in range(6)]
    rad = [20, 15, 11.5, 8.5, 6.2, 4.4]

    def cell(x, y, g, dead=False):
        if dead:
            return apoptotic(x, y, rad[g] + 2, rnd)
        return tcell_icon(x, y, rad[g], max(.08, 1 / 2 ** g), rnd)

    def grow(x, y, g, spread):
        if g == 5:
            return
        for s in (-1, 1):
            ny = y + s * spread
            dead = g >= 1 and rnd.random() < .17
            o.append(f'<path d="M{f(x)},{f(y)} C{f(x+50)},{f(y)} {f(gx[g+1]-50)},{f(ny)} {f(gx[g+1])},{f(ny)}" stroke="#ffffff" stroke-opacity=".28" stroke-width="1.6" fill="none"/>')
            o.append(cell(gx[g + 1], ny, g + 1, dead))
            if not dead:
                grow(gx[g + 1], ny, g + 1, spread / 2)
    o.append(cell(gx[0], 566, 0))
    grow(gx[0], 566, 0, 118)
    for g, x in enumerate(gx):
        o.append(t(x, 830, str(g), 14, SOFT, 700, "middle"))
    o.append(t(gx[0] - 12, 858, "generation", 12, DIM, 600))
    o.append(apoptotic(gx[2] - 16, 853, 6, random.Random(3)) + t(gx[2] - 2, 858, "a cell that died", 12, DIM, 600))
    o.append(t(gx[5] + 8, 322, "dye fades →", 12, GREEN, 700, "end"))
    return "".join(o)


def tc_count():
    o = []
    X0, X1 = 650, 1050
    # a flow cytometer: cells in single file cross a laser; each gives one dye reading
    yc = 352
    o.append(f'<path d="M{X0},{yc} H{X0+250}" stroke="#ffffff" stroke-opacity=".18" stroke-width="16" stroke-linecap="round"/>')
    for k, d in enumerate((.9, .5, .25, .5, .12, .25, .06)):
        o.append(tcell_icon(X0 + 18 + k * 32, yc, 6.5, d, random.Random(k)))
    o.append(f'<path d="M{X0+212},{yc-38} V{yc+38}" stroke="{ROSE}" stroke-width="3" opacity=".9"/><circle cx="{X0+212}" cy="{yc-40}" r="5" fill="{ROSE}"/>')
    o.append(t(X0 + 222, yc - 30, "laser", 11.5, ROSE, 700))
    o.append(f'<path d="M{X0+262},{yc-18} a18,18 0 0 1 0,36 Z" fill="{BLUE}" fill-opacity=".8"/>' + t(X0 + 288, yc - 2, "detector:", 11.5, SOFT, 700) + t(X0 + 288, yc + 13, "dye per cell", 11.5, SOFT, 600))
    o.append(arrow(f"M{X0+232},{yc} H{X0+254}", BLUE, 2, tip="tipB"))
    for k, (day, wts, base) in enumerate((("day 2", [.55, .95, .6, .2, .04, 0], 585), ("day 4", [.04, .18, .5, .95, .75, .35], 790))):
        o.append(f'<path d="M{X0},{base} H{X1}" stroke="#ffffff" stroke-opacity=".35"/>')
        o.append(t(X0, base - 150, day, 13.5, WHITE, 700))
        pk = [X1 - 50 - g * 62 for g in range(6)]
        for g, w in enumerate(wts):
            if w < .03:
                continue
            pts = [(x, base - 130 * w * math.exp(-((x - pk[g]) / 15) ** 2)) for x in range(int(pk[g] - 50), int(pk[g] + 51), 2)]
            a = max(.25, 1 / 2 ** (g * .7))
            o.append(f'<path d="{P(pts)} Z" fill="{GREEN}" fill-opacity="{a*.55:.2f}" stroke="{GREEN}" stroke-opacity="{a:.2f}" stroke-width="2"/>')
            o.append(t(pk[g], base - 130 * w - 8, str(g), 12, SOFT, 700, "middle"))
    o.append(t(X1, 812, "dye per cell, log scale →", 12, DIM, 600, "end"))
    o.append(t(X0, 812, "← later generations", 12, DIM, 600))
    o.append(note(X0, 846, ["Illustrative histograms: one peak per generation."]))
    return "".join(o)


def tc_explain():
    o = []
    X0, X1 = 1130, 1540
    # Smith-Martin: a random wait, then a fixed phase
    y = 400
    o.append(t(X0, y - 36, "Smith–Martin", 22, WHITE, 500, family=DISPLAY))
    o.append(f'<path d="M{X0},{y} C{X0+40},{y-10} {X0+60},{y+10} {X0+100},{y} S{X0+160},{y+10} {X0+200},{y}" stroke="{BLUE}" stroke-width="5" fill="none" stroke-dasharray="1 9" stroke-linecap="round"/>')
    o.append(f'<path d="M{X0+212},{y} H{X0+360}" stroke="{VIOLET}" stroke-width="8" stroke-linecap="round"/>')
    o.append(t(X0, y + 30, "A: a random wait", 12.5, BLUE, 700) + t(X0 + 212, y + 30, "B: a fixed length", 12.5, VIOLET, 700))
    for xx, yy in ((X0 + 386, y - 12), (X0 + 386, y + 12)):
        o.append(tcell_icon(xx, yy, 9, .5, random.Random(int(yy))))
    ex = [(X0 + i * 4, y + 98 - 46 * math.exp(-i / 18)) for i in range(51)]
    o.append(f'<path d="{P(ex)}" stroke="{BLUE}" stroke-width="2" fill="none" opacity=".8"/>' + t(X0 + 206, y + 96, "wait time: exponential", 11.5, DIM, 600))
    o.append(note(X0, y + 130, ["Cells can die in either phase."]))
    # Cyton: two clocks, whichever rings first
    y2 = 790
    o.append(t(X0, 610, "Cyton", 22, WHITE, 500, family=DISPLAY))
    o.append(f'<path d="M{X0},{y2} H{X1}" stroke="#ffffff" stroke-opacity=".35"/>')

    def logn(mu, s, amp, c, lab, lx):
        xs = [i / 200 * 4 for i in range(1, 201)]
        vs = [math.exp(-((math.log(x) - mu) ** 2) / (2 * s * s)) / (x * s) for x in xs]
        top = max(vs)
        pts = [(X0 + x / 4 * (X1 - X0), y2 - amp * v / top) for x, v in zip(xs, vs)]
        o.append(f'<path d="{P(pts)} V{y2} H{X0} Z" fill="{c}" fill-opacity=".14"/><path d="{P(pts)}" stroke="{c}" stroke-width="3" fill="none"/>')
        o.append(t(lx[0], lx[1], lab, 12.5, c, 700))
    o.append(stopwatch(X0 + 340, 612, 13, GREEN, 120) + stopwatch(X0 + 382, 612, 13, ROSE, 250))
    logn(math.log(1.1), .35, 130, GREEN, "time to divide", (X0 + 150, 660))
    logn(math.log(2.2), .4, 100, ROSE, "time to die", (X0 + 300, 680))
    o.append(t(X1, y2 + 22, "time since last division →", 12, DIM, 600, "end"))
    o.append(note(X0, y2 + 52, ["The first clock to ring decides the fate."]))
    return "".join(o)


def tcell(y0=0, h=H):
    return page("tcell", "T-cell proliferation", "How fast do T cells divide, and when do they die?",
                "dye halves at each division:  c_g = c_0 / 2ᵍ", "rates fitted to generation counts by maximum likelihood",
                [act_head(52, 170, "Divide", "lineage", GREEN, "one cell, two daughters, or death", "after g divisions: up to 2ᵍ cells"), tc_divide(),
                 act_head(628, 170, "Count", "dye dilution", BLUE, "one peak per generation", "peaks shift left as cells divide"), tc_count(),
                 act_head(1120, 170, "Explain", "two models", VIOLET, "random wait, then a fixed phase", "or two clocks: divide or die"), tc_explain()],
                [(300, 560, 280, "#2f6a44"), (840, 600, 240, "#2f5f86"), (1340, 560, 260, "#4c3f7a")],
                "Three acts. Divide: a lineage tree over five generations; dye fades by half at each division and some cells die. Count: "
                "illustrative dye-dilution histograms at two days, one peak per generation, shifting to lower dye. Explain: the Smith-Martin "
                "model, a random wait then a fixed phase, and the Cyton model, competing times to divide and to die. Schematic.",
                y0, h)


# ==========================================================================================
# Coupled leaf model
# ==========================================================================================

def leaf_shape(cx, cy, L, Wd, ang):
    pts = []
    for i in range(61):
        u = i / 60
        w = Wd * math.sin(math.pi * u) ** .8 * (1 - .35 * u)
        pts.append((u * L - L / 2, -w))
    for i in range(60, -1, -1):
        u = i / 60
        w = Wd * math.sin(math.pi * u) ** .8 * (1 - .35 * u)
        pts.append((u * L - L / 2, w))
    c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    return [(cx + x * c - y * s, cy + x * s + y * c) for x, y in pts]


def lf_couple():
    o = []
    cx, cy = 300, 610
    pts = leaf_shape(cx, cy, 400, 92, -18)
    o.append(f'<path d="{P(pts)} Z" fill="url(#leafG)" stroke="#cdeec0" stroke-width="2"/>')
    c, s = math.cos(math.radians(-18)), math.sin(math.radians(-18))

    def L(x, y):
        return (cx + x * c - y * s, cy + x * s + y * c)
    a, b = L(-215, 0), L(190, 0)
    o.append(f'<path d="M{f(a[0])},{f(a[1])} L{f(b[0])},{f(b[1])}" stroke="#e6f6dc" stroke-width="3"/>')
    for k in range(-3, 4):
        p0 = L(k * 48, 0)
        for sg in (-1, 1):
            p1 = L(k * 48 + 46, sg * 62 * (1 - abs(k) / 5))
            o.append(f'<path d="M{f(p0[0])},{f(p0[1])} L{f(p1[0])},{f(p1[1])}" stroke="#e6f6dc" stroke-opacity=".6" stroke-width="1.5"/>')
    # sun and net radiation
    o.append(f'<circle cx="120" cy="380" r="30" fill="url(#sunG)"/>')
    for k in range(10):
        an = 2 * math.pi * k / 10
        o.append(f'<path d="M{f(120+40*math.cos(an))},{f(380+40*math.sin(an))} L{f(120+52*math.cos(an))},{f(380+52*math.sin(an))}" stroke="#f2c14e" stroke-width="2.5" stroke-linecap="round"/>')
    o.append(arrow("M160,410 L250,520", GOLD, 3, tip="tipG") + t(214, 450, m("R_n"), 18, GOLD, 600))
    # CO2 in
    o.append(arrow("M60,600 H150", VIOLET, 3, tip="tipV") + t(60, 588, "CO₂", 15, VIOLET, 700))
    # heat out (wavy) and vapour out
    for x0 in (330, 380):
        o.append(f'<path d="M{x0},520 c-10,-16 10,-26 0,-42 s10,-26 0,-42" stroke="{ROSE}" stroke-width="2.6" fill="none" stroke-linecap="round" marker-end="url(#tipR)"/>')
    o.append(t(400, 452, m("H"), 18, ROSE, 600) + t(424, 452, "heat", 12.5, ROSE, 600))
    for k, (x, y) in enumerate(((330, 700), (366, 730), (300, 742))):
        o.append(f'<path d="M{x},{y} c-5,8 -6,12 0,16 c6,-4 5,-8 0,-16z" fill="{BLUE}"/>')
    o.append(arrow("M372,700 L420,770", BLUE, 2.4, tip="tipB") + t(430, 790, m("λE"), 18, BLUE, 600) + t(462, 790, "vapour", 12.5, BLUE, 600))
    # water from the xylem
    o.append(arrow("M70,820 C90,760 100,720 112,690", TEAL, 3, tip="tipT") + t(56, 846, "water from the stem", 12.5, TEAL, 600))
    # the one stoma
    sx, sy = L(40, 46)
    o.append(f'<ellipse cx="{f(sx-6)}" cy="{f(sy)}" rx="5" ry="10" fill="#2a6a3b" stroke="#e6f6dc" stroke-width="1.4"/><ellipse cx="{f(sx+6)}" cy="{f(sy)}" rx="5" ry="10" fill="#2a6a3b" stroke="#e6f6dc" stroke-width="1.4"/>')
    mx, my, mr = 512, 392, 46
    o.append(f'<path d="M{f(sx+8)},{f(sy-8)} L{mx-30},{my+36}" stroke="#ffffff" stroke-opacity=".5" stroke-width="1.2"/>')
    o.append(f'<circle cx="{mx}" cy="{my}" r="{mr+4}" fill="#0f2033" stroke="#ffffff" stroke-opacity=".7" stroke-width="2"/><circle cx="{mx}" cy="{my}" r="{mr}" fill="#d9eccd"/>')
    for sg in (-1, 1):
        o.append(f'<path d="M{mx},{my-30} C{mx+sg*30},{my-30} {mx+sg*30},{my+30} {mx},{my+30} C{mx+sg*10},{my+18} {mx+sg*10},{my-18} {mx},{my-30} Z" fill="#6fae5e" stroke="#2f6a35" stroke-width="1.4"/>')
        for k in (-14, 0, 14):
            o.append(f'<circle cx="{mx+sg*17}" cy="{my+k}" r="2.6" fill="#2f7d45"/>')
    o.append(f'<path d="M{mx},{my-26} C{mx+6},{my-10} {mx+6},{my+10} {mx},{my+26} C{mx-6},{my+10} {mx-6},{my-10} {mx},{my-26} Z" fill="#1c2b1f"/>')
    o.append(t(mx + mr + 12, my - 4, m("g_s"), 18, WHITE, 600) + t(mx, my - mr - 14, "one stoma, three fluxes", 12, SOFT, 600, "middle"))
    # thermometer: the leaf runs warmer when its stomata close
    tx, ty = 268, 318
    o.append(f'<rect x="{tx-5}" y="{ty}" width="10" height="70" rx="5" fill="#0f2033" stroke="#ffffff" stroke-opacity=".6"/><rect x="{tx-2.5}" y="{ty+22}" width="5" height="50" fill="{ROSE}"/><circle cx="{tx}" cy="{ty+78}" r="9" fill="{ROSE}" stroke="#ffffff" stroke-opacity=".6"/>')
    o.append(t(tx + 14, ty + 16, m("T_{leaf}"), 14, ROSE, 600))
    return "".join(o)


def lf_climates():
    o = []
    X0, X1 = 650, 1050
    clim = (("Germany", .25, .75, BLUE), ("Canada", .1, .6, TEAL), ("Brazil", .6, .9, GREEN), ("Niger", .9, .2, GOLD), ("Sudan", .95, .1, ROSE))
    for i, (name, heat, rain, c) in enumerate(clim):
        y = 352 + i * 44
        o.append(t(X0, y + 5, name, 13.5, c, 700))
        o.append(sun_icon(X0 + 86, y - 1, 3 + 6 * heat))
        pts = [(X0 + 110 + k * 2.0, y - 6 * math.sin(k / 18) - 10 * heat + 5) for k in range(101)]
        o.append(f'<path d="{P(pts)}" stroke="{ROSE}" stroke-opacity="{.35+.6*heat:.2f}" stroke-width="2.4" fill="none"/>')
        if rain > .15:
            o.append(cloud(X0 + 342, y - 8, .7))
        for k in range(int(rain * 9)):
            xx = X0 + 330 + k * 9
            o.append(f'<path d="M{xx},{y-6} c-3,5 -4,8 0,10 c4,-2 3,-5 0,-10z" fill="{BLUE}" opacity=".85"/>')
    o.append(t(X0 + 110, 336, "temperature", 11.5, DIM, 600) + t(X0 + 330, 336, "rain", 11.5, DIM, 600))
    # one front per climate
    Y0, Y1, A0, A1 = 600, 790, X0 + 10, X1 - 10
    o.append(f'<path d="M{A0},{Y1} H{A1}" stroke="#ffffff" stroke-opacity=".35"/><path d="M{A0},{Y1} V{Y0-12}" stroke="#ffffff" stroke-opacity=".35" marker-end="url(#tipW)"/>')
    for i, (_, heat, rain, c) in enumerate(clim):
        sc = .55 + .1 * i
        pts = [(A0 + 20 + u * (A1 - A0 - 40) * sc, Y1 - 10 - (Y1 - Y0 - 30) * (1 - (1 - u) ** 2.2) * (1.05 - .12 * i)) for u in [k / 40 for k in range(41)]]
        o.append(f'<path d="{P(pts)}" stroke="{c}" stroke-width="2.6" fill="none"/>')
    o.append(t(A1, Y1 + 22, "water lost →", 12, DIM, 600, "end") + t(A0 + 8, Y0 - 2, "carbon gained", 12.5, DIM, 600))
    o.append(note(X0, Y1 + 52, ["Each climate, its own trade-off front (schematic)."]))
    return "".join(o)


def lf_evolve():
    o = []
    X0, X1, Y0, Y1 = 1130, 1550, 340, 800
    peaks = ((1220, 690, 1.0, GREEN, "C₃"), (1345, 560, 1.3, GOLD, "C₃–C₄"), (1475, 420, 1.6, VIOLET, "C₄"))
    o.append(f'<path d="M{X0},{Y0} L{X0+150},{Y0} C{X0+110},{Y0+80} {X0+60},{Y0+140} {X0},{Y0+170} Z" fill="#8fa6b8" opacity=".12"/>')
    o.append(t(X0 + 10, Y0 + 22, "outside", 11.5, DIM, 600) + t(X0 + 10, Y0 + 37, "feasibility", 11.5, DIM, 600))
    for cx, cy, hgt, c, _ in peaks:
        for k in range(5, 0, -1):
            o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{f(15*k*hgt**.35)}" ry="{f(10*k*hgt**.35)}" fill="{c}" fill-opacity=".07" stroke="{c}" stroke-opacity="{.15+.08*(5-k):.2f}" stroke-width="1.2" transform="rotate(-38 {cx} {cy})"/>')
    rnd = random.Random(11)
    route = [(1160, 770), (1220, 690), (1290, 630), (1345, 560), (1410, 490), (1475, 420)]

    def along(u):
        seg = min(4, int(u * 5))
        a, b = route[seg], route[seg + 1]
        v = u * 5 - seg
        return a[0] + (b[0] - a[0]) * v, a[1] + (b[1] - a[1]) * v
    for r in range(6):
        pts, dx, dy = [], 0, 0
        for i in range(81):
            u = i / 80
            dx = .85 * dx + rnd.gauss(0, 6)
            dy = .85 * dy + rnd.gauss(0, 6)
            x, y = along(u)
            env = math.sin(math.pi * u)
            pts.append((x + dx * env, y + dy * env))
        o.append(f'<path d="{P(pts)}" stroke="#ffffff" stroke-opacity=".35" stroke-width="1.3" fill="none"/>')
    d = P([along(i / 80) for i in range(81)])
    o.append(f'<path d="{d}" stroke="#ffffff" stroke-width="9" fill="none" stroke-linecap="round" opacity=".9"/><path d="{d}" stroke="url(#gv)" stroke-width="5" fill="none" stroke-linecap="round"/>')
    for i, (cx, cy, _, c, lab) in enumerate(peaks):
        o.append(f'<circle cx="{cx}" cy="{cy}" r="6" fill="#0f2033" stroke="{c}" stroke-width="2.5"/>')
        sx, sy = cx + (64 if i < 2 else -70), cy + (18 if i < 2 else 36)
        o.append(f'<path d="M{cx},{cy} L{sx},{sy}" stroke="{c}" stroke-opacity=".6" stroke-width="1.2"/>')
        o.append(leaf_section(sx, sy, 27, i, f"ls{i}"))
        o.append(t(sx, sy + (48 if i < 2 else -40), lab, 14, c, 700, "middle"))
    o.append(f'<circle cx="1160" cy="770" r="5" fill="{WHITE}"/>' + t(1172, 790, "starting population", 12, SOFT, 600))
    o.append(t(X1, Y1 + 24, "biochemical allocation →", 12, DIM, 600, "end"))
    o.append(t(X0, Y1 + 24, "↑ anatomy &amp; transport", 12, DIM, 600))
    o.append(note(X0, Y1 + 52, ["Thin: replicate runs. Thick: their mean route."]))
    return "".join(o)


def leaf_model(y0=0, h=H):
    return page("leaf-model", "Coupled leaf model across climates", "How do heat, water and biochemistry together limit a leaf?",
                "one stomatal conductance couples carbon, heat and water", "C₃–C₄ traits optimised and evolved under five climates",
                [act_head(52, 170, "Couple", "one leaf", GREEN, "R_n = H + λE", "A = g_c (C_a − C_i)"), lf_couple(),
                 act_head(628, 170, "Compare", "five climates", GOLD, "same leaf, different weather", "carbon gained against water lost"), lf_climates(),
                 act_head(1120, 170, "Evolve", "C₃ → C₄ continuum", VIOLET, "mutate, select, repeat", "replicate routes and their mean"), lf_evolve()],
                [(300, 600, 300, "#2f6a44"), (840, 560, 250, "#7a5a2a"), (1340, 560, 260, "#4c3f7a")],
                "Three acts. Couple: one leaf under the sun takes CO2 and water and loses heat and vapour; one stomatal conductance links "
                "carbon, heat and water, with net radiation balanced by sensible and latent heat. Compare: five climates (Germany, Canada, "
                "Brazil, Niger, Sudan) with schematic temperature and rain, each giving its own trade-off between carbon gained and water lost. "
                "Evolve: replicate evolutionary routes and their mean over a landscape from C3 through C3-C4 intermediates to C4. Schematic.",
                y0, h)


# ==========================================================================================
# Codyledon
# ==========================================================================================

def schlogl(x, k3=1.0):
    return 3.5 * x * x - x ** 3 + k3 - 3.5 * x


def cd_write():
    o = []
    x0, y = 64, 352
    o.append(f'<rect x="{x0-28}" y="{y-62}" width="512" height="372" rx="14" fill="#0b1726" stroke="#ffffff" stroke-opacity=".14"/>'
             f'<path d="M{x0-28},{y-30} H{x0+484}" stroke="#ffffff" stroke-opacity=".1"/>')
    for k, c in enumerate(("#e0897a", "#e8b75a", "#86c96f")):
        o.append(f'<circle cx="{x0-10+k*16}" cy="{y-46}" r="4.5" fill="{c}"/>')
    o.append(t(x0 + 228, y - 42, "Codyledon · model card", 12, DIM, 600, "middle"))
    o.append(f'<path d="M{x0-16},{y-14} V{y+290}" stroke="{TEAL}" stroke-width="3" stroke-linecap="round"/>')
    K = TEAL
    lines = [(f'<tspan fill="{DIM}"># Schlögl: two stable states</tspan>',),
             (f'<tspan fill="{WHITE}">dx/dt</tspan><tspan fill="{DIM}"> = </tspan><tspan fill="{GOLD}">k1</tspan>·x² − <tspan fill="{GOLD}">k2</tspan>·x³ + <tspan fill="{GOLD}">k3</tspan> − <tspan fill="{GOLD}">k4</tspan>·x',),
             ("",)]
    for name, v in (("k1", "3.5"), ("k2", "1  "), ("k3", "1  "), ("k4", "3.5")):
        lines.append((f'<tspan fill="{GOLD}">{name}</tspan> = {v}   <tspan fill="{DIM}">a.u.</tspan>   <tspan fill="{ROSE}">assumed</tspan>',))
    lines += [("",), (f'x(0) = 0.9',), (f'<tspan fill="{GREEN}">check:</tspan> steady states 0.5, 1, 2',)]
    for i, (s,) in enumerate(lines):
        o.append(t(x0, y + i * 30, s, 16.5, "#dfe8ef", 500, family=MONO))
    o.append(note(x0 - 16, y + 346, ["Every parameter carries a unit, a status",
                                       "(measured, fitted, assumed) and a source."], size=13))
    return "".join(o)


def cd_ask():
    o = []
    X0, X1 = 650, 1050
    # simulate: trajectories from several starts, integrated here (RK4)
    o.append(t(X0, 350, "simulate", 13, GOLD, 700))
    Y0, Y1 = 362, 500

    def py(x):
        return Y1 - x / 2.6 * (Y1 - Y0)
    for x in (0.0, 0.6, 0.9, 1.1, 1.6, 2.5):
        pts, h = [], 0.05
        for i in range(161):
            pts.append((X0 + i / 160 * (X1 - X0), py(x)))
            k1 = schlogl(x); k2 = schlogl(x + h / 2 * k1); k3 = schlogl(x + h / 2 * k2); k4 = schlogl(x + h * k3)
            x += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        c = BLUE if pts[-1][1] > py(1) else GOLD
        o.append(f'<path d="{P(pts)}" stroke="{c}" stroke-width="2.4" fill="none"/>')
    o.append(f'<path d="M{X0},{Y1} H{X1}" stroke="#ffffff" stroke-opacity=".3"/>' + t(X1, Y1 + 18, "time →", 11.5, DIM, 600, "end"))
    # steady states: phase line
    o.append(t(X0, 548, "steady states", 13, GOLD, 700))
    Y0, Y1, Ym = 560, 650, 605
    pts = [(X0 + x / 2.5 * (X1 - X0), Ym - schlogl(x) * 110) for x in [2.5 * i / 300 for i in range(301)] if abs(schlogl(x)) < .4]
    o.append(f'<path d="M{X0},{Ym} H{X1}" stroke="#ffffff" stroke-opacity=".35"/><path d="{P(pts)}" stroke="{SOFT}" stroke-width="2.4" fill="none"/>')
    for xs, stable in ((0.5, True), (1.0, False), (2.0, True)):
        xx = X0 + xs / 2.5 * (X1 - X0)
        o.append(f'<circle cx="{f(xx)}" cy="{Ym}" r="7" fill="{GOLD if stable else "#0f2033"}" stroke="{GOLD}" stroke-width="2.5"/>' + t(xx, Ym + 30, str(xs), 12, SOFT, 600, "middle"))
    o.append(t(X1, Ym - 30, m("dx/dt"), 12.5, DIM, 600, "end"))
    # bifurcation in k3: k3 = x^3 - 3.5 x^2 + 3.5 x  (exact)
    o.append(t(X0, 700, "bifurcation in k3", 13, GOLD, 700))
    Y0, Y1 = 712, 830
    kk = [(x, x ** 3 - 3.5 * x * x + 3.5 * x) for x in [2.6 * i / 300 for i in range(301)]]
    k_lo, k_hi = 0.4, 1.6
    pts = [(X0 + (k - k_lo) / (k_hi - k_lo) * (X1 - X0), Y1 - x / 2.6 * (Y1 - Y0)) for x, k in kk if k_lo <= k <= k_hi]
    o.append(f'<path d="{P(pts)}" stroke="url(#gv)" stroke-width="3" fill="none"/>')
    o.append(f'<path d="M{X0},{Y1} H{X1}" stroke="#ffffff" stroke-opacity=".3"/>' + t(X1, Y1 + 18, "supply k3 →", 11.5, DIM, 600, "end"))
    return "".join(o)


def cd_reproduce():
    o = []
    x0 = 1136
    rec = [("model", "schlogl · card v1"), ("method", "auto → Rosenbrock 2(3)"), ("tolerances", "relative, absolute"),
           ("seed", "fixed"), ("version", "Codyledon 80.22")]
    o.append(f'<path d="M{x0-16},330 H{x0+330} l22,22 V510 H{x0-16} Z" fill="#ffffff" fill-opacity=".04" stroke="{VIOLET}" stroke-opacity=".5" stroke-width="1.4"/><path d="M{x0+330},330 v22 h22" stroke="{VIOLET}" stroke-opacity=".5" fill="none"/>')
    o.append(t(x0, 350, "run record", 13, VIOLET, 700))
    for i, (k, v) in enumerate(rec):
        o.append(t(x0, 382 + i * 26, k, 13, DIM, 600) + t(x0 + 110, 382 + i * 26, v, 13.5, WHITE, 600))
    o.append(arrow("M1250,520 V572", VIOLET, 2.6, tip="tipV") + t(1262, 552, "export", 12.5, VIOLET, 700))
    code = [f'<tspan fill="{VIOLET}">from</tspan> scipy.integrate <tspan fill="{VIOLET}">import</tspan> solve_ivp',
            f'sol = solve_ivp(f, (<tspan fill="{GOLD}">0</tspan>, <tspan fill="{GOLD}">20</tspan>), [<tspan fill="{GOLD}">0.9</tspan>],',
            f'                method=<tspan fill="{GREEN}">"LSODA"</tspan>)']
    o.append(f'<path d="M{x0-14},590 V680" stroke="{VIOLET}" stroke-width="3" stroke-linecap="round"/>')
    for i, s in enumerate(code):
        o.append(t(x0, 610 + i * 28, s, 14.5, "#dfe8ef", 500, family=MONO))
    o.append(t(x0, 732, "tested", 13, GREEN, 700))
    o.append(note(x0, 756, ["The browser run and the exported SciPy run",
                            "agree within 10⁻⁴ on every model card."], fill=SOFT, size=13))
    return "".join(o)


def fokolab(y0=0, h=H):
    return page("fokolab", "Codyledon", "Can a user's own model go from equations to evidence in the browser?",
                "dx/dt = f(x, θ, t)", "one model card, many questions, one reproducible record",
                [act_head(52, 170, "Write", "model card", TEAL, "states, parameters, units, sources"), cd_write(),
                 act_head(628, 170, "Ask", "operations", GOLD, "simulate · steady · bifurcation", "sensitivity · fit"), cd_ask(),
                 act_head(1120, 170, "Reproduce", "run record", VIOLET, "every run carries its settings", "and exports to Python"), cd_reproduce()],
                [(300, 560, 280, "#1f5a5a"), (840, 560, 250, "#7a5a2a"), (1340, 560, 260, "#4c3f7a")],
                "Three acts. Write: a model card for the Schlögl reaction with parameters, units and status, and a check that its steady "
                "states are 0.5, 1 and 2. Ask: trajectories from several starts settle in one of two states, the phase line shows two stable "
                "and one unstable steady state, and the steady states change with the supply parameter. Reproduce: the run record and its "
                "SciPy export, which agree within 1e-4. Curves are computed from the stated model.",
                y0, h)


ABSTRACTS = {"fatty-acid": fatty_acid, "tcell": tcell, "leaf-model": leaf_model, "fokolab": fokolab}

# Codyledon research page: covers are 3:2; previews crop one act.
COVERS = {"fatty-acid/fatty-acid-research-cover.svg": fatty_acid, "tcell/tcell-research-cover.svg": tcell,
          "photosynthesis/photosynthesis-research-cover.svg": leaf_model, "software/software-research-cover.svg": fokolab}
FULL = {"fatty-acid/fatty-acid-scientific-abstract.svg": fatty_acid, "tcell/tcell-scientific-abstract.svg": tcell,
        "photosynthesis/photosynthesis-scientific-abstract.svg": leaf_model, "software/software-scientific-abstract.svg": fokolab}
PREVIEWS = {"fatty-acid/elongation-preview.svg": (fatty_acid, 0), "tcell/lineage-preview.svg": (tcell, 0),
            "photosynthesis/evolution-research-cover.svg": (leaf_model, 2), "photosynthesis/plant-development-preview.svg": (leaf_model, 0)}


def crop(svg, act):
    x = (24, 618, 1104)[act]
    w = 540 if act < 2 else 460
    hh = w * 2 / 3
    return svg.replace(f'viewBox="0 0 {W} {H}" width="{W}" height="{H}"', f'viewBox="{x} {f(840-hh)} {w} {f(hh)}" width="1200" height="800" preserveAspectRatio="xMidYMid slice"', 1)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in ABSTRACTS.items():
        (OUT / f"{name}.svg").write_text(fn(), encoding="utf-8")
        print("wrote", OUT / f"{name}.svg")
    if "--codyledon" in sys.argv:
        dst = Path(sys.argv[sys.argv.index("--codyledon") + 1]) / "site" / "assets" / "research"
        for rel, fn in COVERS.items():
            (dst / rel).write_text(fn(y0=-84, h=1067).replace(f'width="{W}" height="1067"', 'width="1200" height="800"', 1), encoding="utf-8")
            print("wrote", dst / rel)
        for rel, fn in FULL.items():
            (dst / rel).write_text(fn(), encoding="utf-8")
            print("wrote", dst / rel)
        (dst / "photosynthesis/evolution-landscape-scheme.svg").write_text(crop(leaf_model(), 2), encoding="utf-8")
        for rel, (fn, act) in PREVIEWS.items():
            (dst / rel).write_text(crop(fn(), act), encoding="utf-8")
            print("wrote", dst / rel)


if __name__ == "__main__":
    main()
