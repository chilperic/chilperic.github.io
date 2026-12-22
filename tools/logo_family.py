"""The logo family: Fokode and the project marks, one night-tile language shared with the
three-acts abstracts (tools/acts.py).

Fokode = Foko + code + ODE. The o is a sunflower head (seeds packed by the golden angle) held in
code brackets. In the large emblem the brackets are drawn out of the projects:
  <  a T-cell lineage: the founder cell at the point, dye fading with each division
  >  two fatty-acid chains that meet at fatty acid synthase, a ring of four stations
The project marks are the matching piece of that sign, drawn larger.

    python3 tools/logo_family.py [--fokode PATH_TO_chilperic_ode_solver]

writes assets/marks/*.svg here; with --fokode also site/assets/brand/fokode-*.svg there
(the PNG and ICO sizes are rasterised from those by that repository's tools/brand_raster.js).
Letter outlines: tools/fokode-glyphs.json, so no font has to be installed.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARKS = ROOT / "assets" / "marks"
NIGHT = dict(bg0="#0a1523", bg1="#1a3654", hole="#0d1b2c", gap="#0d1b2c", green="#86c96f", gold="#e8b75a", rose="#e0897a", blue="#79aee0",
             violet="#b39af0", teal="#6fd3c8", leaf0="#8fd07a", leaf1="#3d8f45", rib="#e6f6dc", nuc="#54428a", ink="#f4f7f9", sub="#8fa6b8", mix="#12253a")
DAY = dict(NIGHT, hole="#ffffff", gap="none", green="#4c9a45", gold="#c98d22", rose="#c9604f", blue="#3f7fbd", violet="#7d62c9", teal="#1f9a8e",
           leaf0="#6fb95b", leaf1="#2f7d3b", rib="#f2fbec", nuc="#46357a", ink="#16303a", sub="#5b6f78", mix="#e6eee6")


def f(x):
    return f"{x:.1f}".rstrip("0").rstrip(".")


def path(pts, close=False):
    return "M" + "L".join(f"{f(x)} {f(y)}" for x, y in pts) + ("Z" if close else "")


def mix(a, b, t):
    A, B = (tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in (a, b))
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(A, B))


def lerp(a, b, t):
    return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t


def zigzag(a, b, n, amp):
    """A skeletal carbon chain from a to b: n bonds alternating about the axis."""
    L = math.dist(a, b)
    nx, ny = -(b[1] - a[1]) / L, (b[0] - a[0]) / L
    out = []
    for i in range(n + 1):
        x, y = lerp(a, b, i / n)
        s = amp if i % 2 else -amp
        out.append((x + nx * s, y + ny * s))
    return out


def blade(x, y, L, ang, w=.27, n=48, pointed=False):
    """Outline with its base at (x, y): a round-tipped cotyledon, or a pointed foliage leaf."""
    a = math.radians(ang)
    us = [(1 - math.cos(math.pi * i / n)) / 2 for i in range(n + 1)]
    if pointed:
        k = max(u ** .75 * (1 - u) ** 1.4 for u in us)
        side = [(L * u, w * L * u ** .75 * (1 - u) ** 1.4 / k) for u in us]
    else:
        side = [(L * u, w * L * 2 * math.sqrt(u * (1 - u)) * (.5 + .5 * math.sin(math.pi / 2 * min(1, 1.7 * u)))) for u in us]
    pts = side + [(u, -v) for u, v in reversed(side)]
    return [(x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)) for u, v in pts]


def line(d, c, w, extra=""):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{f(w)}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def dot(x, y, r, c, stroke=None, sw=0):
    s = f' stroke="{stroke}" stroke-width="{f(sw)}"' if stroke else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}"{s}/>'


def cell(x, y, r, gen, C):
    """A T cell: large nucleus; its body fades with the generation, as the dye does."""
    return dot(x, y, r * 1.22, C["gap"]) + dot(x, y, r, mix(C["green"], C["mix"], .2 * gen)) + dot(x + r * .1, y - r * .06, r * .56, C["nuc"])


def seedling(x, y, L, stem, sw, C, p, veins=True):
    tx, ty = x + stem * .06, y - stem
    o = [line(f"M{f(x)} {f(y)}C{f(x+stem*.12)} {f(y-stem*.4)} {f(tx-stem*.05)} {f(y-stem*.6)} {f(tx)} {f(ty)}", C["leaf1"], sw)]
    for ang, fill in ((-157, f"url(#{p}lf)"), (-23, f"url(#{p}lf2)")):
        a = math.radians(ang)
        o.append(f'<path d="{path(blade(tx, ty, L, ang), True)}" fill="{fill}"/>')
        ex, ey = tx + L * .8 * math.cos(a), ty + L * .8 * math.sin(a)
        if veins:
            o.append(line(f"M{f(tx)} {f(ty)}L{f(ex)} {f(ey)}", C["rib"], sw * .28, 'opacity=".75"'))
            for u in (.26, .46, .64):
                bx, by = tx + L * u * math.cos(a), ty + L * u * math.sin(a)
                for s in (-1, 1):
                    b = a + s * .72
                    q = L * .2 * (1 - abs(u - .4))
                    o.append(line(f"M{f(bx)} {f(by)}l{f(q*math.cos(b))} {f(q*math.sin(b))}", C["rib"], sw * .18, 'opacity=".55"'))
    return "".join(o)


def synthase(x, y, r, sw, C, rd):
    """Fatty acid synthase as a ring of four catalytic stations."""
    o = [dot(x, y, r + sw, C["gap"]), dot(x, y, r, C["hole"], C["gold"], sw)]
    for k, c in enumerate((C["rose"], C["blue"], C["teal"], C["violet"])):
        a = math.radians(-90 + 90 * k)
        o.append(dot(x + r * math.cos(a), y + r * math.sin(a), rd, c, C["gap"], rd * .45))
    return "".join(o)


def defs(p, C):
    def lg(i, stops, v="0 0 1 1"):
        x1, y1, x2, y2 = v.split()
        return f'<linearGradient id="{p}{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + "</linearGradient>"
    return ("<defs>" + lg("bg", ((0, C["bg0"]), (1, C["bg1"])), "0 0 .35 1")
            + lg("rt", ((0, C["green"]), (.5, C["gold"]), (1, C["violet"])), "0 1 0 0")
            + lg("lf", ((0, C["leaf1"]), (1, C["leaf0"])), "1 1 0 0") + lg("lf2", ((0, C["leaf1"]), (1, C["leaf0"])), "0 1 1 0") + "</defs>")


# ------------------------------------------------------------------------------------------ Fokode

GLYPHS = json.loads((ROOT / "tools" / "fokode-glyphs.json").read_text(encoding="utf-8"))["glyphs"]


def sunflower(cx, cy, R, C, n=89):
    """A flower head: seed i sits at angle i times the golden angle, radius growing as sqrt(i)."""
    golden = math.pi * (3 - math.sqrt(5))
    o = []
    for i in range(n):
        u = (i + .6) / n
        r, a = R * math.sqrt(u), i * golden - .6
        c = mix(C["gold"], C["green"], min(1, u * 1.5)) if u < .67 else mix(C["green"], C["teal"], (u - .67) * 3)
        o.append(dot(cx + r * math.cos(a), cy + r * math.sin(a), R * .93 / math.sqrt(n) * (.52 + .42 * u), c))
    return "".join(o)


def emblem(C, p):
    """Drawn in a 400 box: lineage, flower head, chains."""
    o = []
    ap = (34, 200)                                                     # <
    for sg in (-1, 1):
        end = (104, 200 + sg * 122)
        m = lerp(ap, end, .53)
        g1 = mix(C["green"], C["mix"], .12)
        o.append(line(path([ap, end]), g1, 15) + cell(*m, 14, 1, C) + cell(*end, 14, 2, C))
    o.append(cell(*ap, 23, 0, C))
    ax = (366, 200)                                                    # >
    for sg in (-1, 1):
        ch = zigzag((296, 200 + sg * 124), (ax[0] - 8, ax[1] + sg * 20), 6, 7.6 * sg)
        o.append(line(path(ch), C["gold"], 11) + dot(*ch[0], 9.5, C["rose"], C["gap"], 3))
    o.append(synthase(*ax, 20, 8, C, 7.5))
    o.append(sunflower(200, 200, 104, C, 144))
    return "".join(o)


def word(C, x=0, y=0, s=1.0):
    """The wordmark <fokode>. Its box is 0..WORD_W by 0..WORD_H before scaling."""
    o, bx = [], 58
    o.append(line(f"M{bx-22} 40L{bx-52} 86L{bx-22} 132", C["violet"], 13))
    g = lambda k, gx, c: f'<path transform="translate({f(gx)} 140)" d="{GLYPHS[k]["d"]}" fill="{c}"/>'
    o.append(g("f", bx, C["ink"]))
    cx = bx + GLYPHS["f"]["adv"] + 69
    o.append(sunflower(cx, 85, 62.7, C))
    kx = cx + 71
    o.append(g("k", kx, C["ink"]))
    ox = kx + GLYPHS["k"]["adv"] - 4
    o.append(g("ode", ox, C["gold"]))
    e = ox + GLYPHS["ode"]["adv"] + 22
    o.append(line(f"M{f(e)} 40L{f(e+30)} 86L{f(e)} 132", C["violet"], 13))
    return f'<g transform="translate({f(x)} {f(y)}) scale({s})">{"".join(o)}</g>', e + 38


WORD_W, WORD_H = word(NIGHT)[1], 160


def tile(p, size, body):
    return f'<rect width="{size}" height="{size}" rx="{f(size*.235)}" fill="url(#{p}bg)"/>{body}'


def svg(vb, label, p, C, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{label}"><title>{label}</title>'
            f'{defs(p, C)}{body}</svg>\n')


def emblem_tile():
    return svg("0 0 400 400", "Fokode", "ce", NIGHT, tile("ce", 400, f'<g transform="translate(34 34) scale(.83)">{emblem(NIGHT, "ce")}</g>'))


def emblem_clear(day=False):
    C, p = (DAY, "cd") if day else (NIGHT, "cn")
    return svg("0 54 400 292", "Fokode", p, C, emblem(C, p))


def wordmark(day=False):
    C, p = (DAY, "wd") if day else (NIGHT, "wn")
    return svg(f"0 8 {f(WORD_W)} 150", "Fokode", p, C, word(C)[0])


def icon():
    """Small sizes: the brackets and a flower head of nine seeds."""
    C, p = NIGHT, "ci"
    o = [line("M17 17L7.5 32L17 47", C["violet"], 5.4), line("M47 17L56.5 32L47 47", C["violet"], 5.4), dot(32, 32, 6.6, C["gold"])]
    for k in range(8):
        a = math.radians(45 * k + 22.5)
        o.append(dot(32 + 12.6 * math.cos(a), 32 + 12.6 * math.sin(a), 4.4, C["green"] if k % 2 else C["teal"]))
    return svg("0 0 64 64", "Fokode", p, C, tile(p, 64, "".join(o)))


# ------------------------------------------------------------------------------------------ projects

def fatty_acid():
    C, p = NIGHT, "fa"
    ch = zigzag((25, 38.5), (51, 21), 5, 3.3)
    o = line(path(ch), C["gold"], 4.2) + line(f"M{f(ch[-1][0])} {f(ch[-1][1])}l-3 -6M{f(ch[-1][0])} {f(ch[-1][1])}l5.4 -2.6", C["rose"], 3.2)
    return svg("0 0 64 64", "Fatty-acid metabolism", p, C, tile(p, 64, o + synthase(20.5, 42, 10, 4.2, C, 3.8)))


def tcell():
    C, p = NIGHT, "tc"
    o = []
    for sg in (-1, 1):
        y = 32 + sg * 13.5
        o.append(line(f"M19 32C30 32 28 {f(y)} 44 {f(y)}", mix(C["green"], C["mix"], .3), 4) + cell(45, y, 7.8, 1.3, C))
    return svg("0 0 64 64", "T-cell proliferation", p, C, tile(p, 64, "".join(o) + cell(18.5, 32, 11, 0, C)))


def leaf_model():
    C, p = NIGHT, "lm"
    a = -40
    r = math.radians(a)
    bx, by, L = 13, 50, 49
    o = [line(f"M{bx-3} {by+2.6}L{bx+4} {f(by-3.4)}", C["leaf1"], 3.4), f'<path d="{path(blade(bx, by, L, a, .31, pointed=True), True)}" fill="url(#{p}lf2)"/>',
         line(f"M{bx} {by}L{f(bx+L*.86*math.cos(r))} {f(by+L*.86*math.sin(r))}", C["rib"], 1.8, 'opacity=".85"')]
    cx, cy = bx + L * .47 * math.cos(r), by + L * .47 * math.sin(r)     # one stoma, magnified
    o.append(f'<g transform="translate({f(cx)} {f(cy)}) rotate({a+90})"><ellipse rx="7.6" ry="9" fill="#d3f0c4"/>'
             f'<path d="M0 -7C4.4 -3 4.4 3 0 7C-4.4 3 -4.4 -3 0 -7Z" fill="{C["hole"]}"/></g>')
    o.append(dot(17, 17, 5, C["gold"]) + "".join(line(f"M{f(17+7.6*math.cos(k*math.pi/4))} {f(17+7.6*math.sin(k*math.pi/4))}l{f(2.4*math.cos(k*math.pi/4))} {f(2.4*math.sin(k*math.pi/4))}", C["gold"], 1.9) for k in range(8)))
    o.append(f'<path d="M48 41C44 47 42.6 49 42.6 51.4A5.4 5.4 0 0 0 53.4 51.4C53.4 49 52 47 48 41Z" fill="{C["blue"]}"/>')
    return svg("0 0 64 64", "Coupled leaf model", p, C, tile(p, 64, "".join(o)))


def plant_logic():
    """The Plant Logic mark (tools/plantmark.py) unchanged, set on the family's night tile."""
    from plantmark import mark
    s = mark(dark=True)
    start = s.index("<rect")
    inner = s[s.index("/>", start) + 2:s.rindex("</svg>")]
    return svg("0 0 200 200", "Plant Logic &amp; Trait Design", "pl", NIGHT, tile("pl", 200, inner))


def main():
    out = {"plant-logic": plant_logic(), "fokode-icon": icon(), "fokolab": icon(), "fokode-word": wordmark(day=True), "fokode-tile": emblem_tile(),
           "fatty-acid": fatty_acid(), "tcell": tcell(), "leaf-model": leaf_model()}
    for n, s in out.items():
        (MARKS / f"{n}.svg").write_text(s, encoding="utf-8")
    print("marks:", ", ".join(out))
    if "--fokode" in sys.argv:
        repo = Path(sys.argv[sys.argv.index("--fokode") + 1])
        sys.path.insert(0, str(repo / "tools"))
        from text_outlines import T                                    # outlined text, no font needed
        brand = repo / "site" / "assets" / "brand"

        def lockup(day):
            C, p = (DAY, "ld") if day else (NIGHT, "ln")
            bg = f'<rect width="1000" height="300" fill="{"#fbf8f2" if day else C["bg0"]}"/>'
            return svg("0 0 1000 300", "Fokode", p, C, bg + word(C, 60, 42, 880 / WORD_W)[0]
                       + f'<path d="{T("mono", "MODELS OF LIVING SYSTEMS · FROM CODE TO EVIDENCE", 13, 122, 258)["d"]}" fill="{C["sub"]}"/>')
        k = 900 / WORD_W
        social = svg("0 0 1200 630", "Fokode", "cs", NIGHT, f'<rect width="1200" height="630" fill="url(#csbg)"/>{word(NIGHT, 150, 190, k)[0]}'
                     f'<path d="{T("mono", "models of living systems you can run in the browser", 18, 318, 460)["d"]}" fill="{NIGHT["sub"]}"/>')
        for n, s in {"emblem": emblem_tile(), "emblem-clear": emblem_clear(), "emblem-clear-light": emblem_clear(True), "icon": icon(),
                     "word": wordmark(), "word-light": wordmark(True), "lockup": lockup(True), "lockup-dark": lockup(False), "social": social}.items():
            (brand / f"fokode-{n}.svg").write_text(s, encoding="utf-8")
        print("wrote", brand)


if __name__ == "__main__":
    main()
