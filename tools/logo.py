"""The FokoLab logo, written with a broad-nib pen.

    python3 tools/logo.py [path of the platform repository]     # needs numpy and shapely

Every letter is a pen path (centre line). The outline is what a flat nib held at 40 degrees leaves on paper, so thick and
thin strokes come from the direction of the pen, as in calligraphy. Both o are living cells: the first holds three
chromosomes, the second is dividing. A branch with leaves and a chain of a fatty acid open and close the word like < and >.
The L is a pair of axes with the curve of a model that settles; the red dots are the guess that did not.
"""
import math
import sys
from pathlib import Path

import numpy as np
from shapely.geometry import LineString, MultiPoint, Point
from shapely.ops import unary_union

INK, GREEN, RED, OCHRE, VIOLET = "#192c3a", "#1f6a57", "#a83a36", "#9a6410", "#6a4590"
LIFE, SAP, GOLD, CORAL, LILAC = "#4c9a45", "#dcecd8", "#c98f1f", "#c9574b", "#7a5bc2"  # the colours of the cells


def smooth(pts, n=14):
    p = np.array(pts, float)
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for a, b, c, d in zip(p[:-3], p[1:-2], p[2:-1], p[3:]):
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [p[-2]])


def pen(pts, w=17, r=2.6, ang=-40, sharp=False, taper=(0, 0)):
    q = np.array(pts, float) if sharp else smooth(pts)
    if sharp:
        q = np.vstack([np.linspace(a, b, 12) for a, b in zip(q[:-1], q[1:])])
    n = len(q)
    u = np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang))]) / 2
    k = np.ones(n) * w
    for i in range(n):
        if taper[0] and i < taper[0] * n:
            k[i] *= .25 + .75 * i / (taper[0] * n)
        if taper[1] and n - 1 - i < taper[1] * n:
            k[i] *= .15 + .85 * (n - 1 - i) / (taper[1] * n)
    segs = [MultiPoint([a + u * s, a - u * s, b + u * t, b - u * t]).convex_hull for a, b, s, t in zip(q[:-1], q[1:], k[:-1], k[1:])]
    return unary_union([s.buffer(r, 6) for s in segs])


def d(shape):
    shape = shape.simplify(.22)
    polys = getattr(shape, "geoms", [shape])
    return "".join("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in ring.coords[:-1]) + "Z" for p in polys for ring in [p.exterior, *p.interiors])


def path(shape, c):
    return f'<path d="{d(shape)}" fill="{c}" fill-rule="evenodd"/>'


def leaf(x, y, ang, L, c=GREEN):
    a = math.radians(ang)
    T = lambda s, o: (x + L * s * math.cos(a) - L * o * math.sin(a), y + L * s * math.sin(a) + L * o * math.cos(a))
    up = smooth([T(0, 0), T(.25, -.2), T(.6, -.23), T(1, 0)])
    lo = smooth([T(1, 0), T(.65, .2), T(.3, .2), T(0, 0)])
    from shapely.geometry import Polygon
    body = Polygon(np.vstack([up, lo])).buffer(0)
    return path(body.difference(LineString([T(.08, 0), T(.5, -.015), T(.86, 0)]).buffer(L * .022)), c)


def letter_f():
    stem = pen([(84, -196), (74, -140), (64, -70), (52, -14), (30, 14), (4, 10), (-4, -10)], taper=(0, .12))
    top = pen([(2, -156), (6, -184), (32, -204), (72, -202), (112, -194), (142, -204)], w=16, taper=(.1, .25))
    bar = pen([(30, -106), (62, -112), (96, -108), (122, -118)], w=14, taper=(.1, .2))
    return unary_union([stem, top, bar]), leaf(138, -203, -34, 46)


def ring(shapes, w=11, ang=-40):
    """A cell wall drawn with the same flat pen: thick and thin around the outline of the joined circles."""
    body = unary_union([Point(x, y).buffer(r, 48) for x, y, r in shapes])
    if len(shapes) > 1:  # soften the cleft between the two halves
        body = body.buffer(9, 24).buffer(-9, 24)
    pts = np.array(body.exterior.coords)
    return body, pen(np.vstack([pts, pts[:3]])[::2], w=w, r=3.4, ang=ang)


def chromosome(x, y, h, c, tilt=0):
    """Two arms that touch in the middle, written as two bent strokes."""
    a = math.radians(tilt)
    T = lambda u, v: (x + h * (u * math.cos(a) - v * math.sin(a)), y + h * (u * math.sin(a) + v * math.cos(a)))
    arms = [pen([T(k * .36, -.5), T(k * .2, -.25), T(k * .07, 0), T(k * .22, .27), T(k * .36, .5)], w=h * .1, r=h * .085) for k in (-1, 1)]
    return path(unary_union(arms), c)


def cell(shapes, life, sap, colours, h):
    body, wall = ring(shapes)
    out = path(body, sap) + path(wall, life)
    for n, (x, y, r) in enumerate(shapes):
        pull = 0 if len(shapes) == 1 else (-5 if n == 0 else 5)  # the two sets are drawn to opposite sides
        for i, c in enumerate(colours):
            out += chromosome(x + pull, y + (i - 1) * h * 1.02, h, c, (10, -7, 8)[i] * (1 if n == 0 else -1))
    return out


def branch(x, y, life, green):
    """< as a branch: two shoots with leaves."""
    out = path(unary_union([pen([(x, y), (x + 22, y - 46), (x + 52, y - 84)], w=8, r=2.4, taper=(0, .3)), pen([(x, y), (x + 20, y + 40), (x + 48, y + 72)], w=8, r=2.4, taper=(0, .3))]), green)
    for lx, ly, a, L in [(50, -82, -52, 40), (24, -50, -128, 27), (34, -62, 4, 27), (46, 70, 46, 36), (20, 38, 128, 25), (28, 48, -2, 25)]:
        out += leaf(x + lx, y + ly, a, L, life)
    return out


def chain(x, y, gold, colours):
    """> as a fatty acid: a zigzag of carbon that meets at a small ring."""
    zig = lambda s: [(x - 62 + 5.6 * i + (5 if i % 2 else -4), y + s * (84 - 8.4 * i) + (s * 4 if i % 2 else 0)) for i in range(10)]
    out = path(unary_union([pen(zig(s), w=5, r=2.3, sharp=True) for s in (-1, 1)]), gold)
    out += f'<circle cx="{x + 4}" cy="{y}" r="11" fill="none" stroke="{gold}" stroke-width="5"/>'
    for k, c in enumerate(colours):
        a = math.pi / 2 * k
        out += f'<circle cx="{x + 4 + 11 * math.cos(a):.1f}" cy="{y + 11 * math.sin(a):.1f}" r="5" fill="{c}"/>'
    for s in (-1, 1):
        px, py = zig(s)[0]
        out += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6.5" fill="{colours[0]}"/>'
    return out


def word(ink=INK, green=GREEN, red=RED, life=LIFE, sap=SAP, gold=GOLD, coral=CORAL, lilac=LILAC, frame=True):
    f, lf = letter_f()
    trio = (gold, coral, lilac)
    k1 = pen([(262, -60), (276, -112), (302, -176), (300, -214), (284, -206), (278, -150), (274, -70), (270, 2)], w=16, taper=(.3, 0))
    k2 = pen([(272, -58), (300, -92), (326, -98), (328, -76), (300, -58), (280, -54), (304, -34), (326, -6), (348, -4)], w=15, taper=(.1, .18))
    ell = pen([(470, -168), (478, -200), (500, -204), (500, -176), (482, -110), (470, -50), (462, -2)], w=17, taper=(.1, 0))
    base = pen([(440, 3), (520, 1), (640, 2), (760, 0), (872, 1)], w=12, taper=(.02, .02))
    tip = pen([(856, -11), (878, 1), (857, 12)], w=7, sharp=True)
    a1 = pen([(574, -92), (544, -94), (520, -62), (524, -26), (546, -16), (572, -42), (582, -92)], w=15)
    a2 = pen([(582, -94), (574, -50), (578, -22), (596, -18), (618, -48)], w=15, taper=(0, .05))
    b1 = pen([(618, -48), (642, -112), (658, -178), (650, -212), (634, -200), (626, -130), (624, -60), (632, -24), (654, -16), (680, -40), (680, -72), (662, -88), (636, -76)], w=15, taper=(0, .06))
    s = np.linspace(0, 1, 40)
    b2 = pen([(716 + 146 * v, -10 - 46 * (1 - math.exp(-3.1 * v) * math.cos(2 * math.pi * 2.1 * v))) for v in s], w=8, r=2.3, taper=(.05, .25))
    dots = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4.4" fill="{red}"/>' for x, y in [(728 + 19.5 * i, -34 - 21 * i - 1.1 * i * i) for i in range(3, 8)])
    lab = f'<g transform="translate(64 0)">{path(unary_union([ell, a1, a2, b1, base, tip]), ink)}{path(b2, green)}{dots}</g>'
    out = (path(unary_union([f, k1, k2]), ink) + lf.replace(GREEN, life) + cell([(186, -52, 50)], life, sap, trio, 22.5)
           + cell([(392, -52, 47), (448, -52, 47)], life, sap, trio, 21) + lab)
    return out + (branch(-128, -92, life, green) + chain(1052, -92, gold, (coral, "#3f7fc4", "#1f8f8a", lilac)) if frame else "")


DARK_TAB = "<style>@media (prefers-color-scheme:dark){path:first-of-type{fill:#f4f1e6}}</style>"  # browser tabs can be dark


def svg(body, box, title="FokoLab"):
    x, y, w, h = box
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n'


BOX = (-150, -250, 1232, 276)
PLAIN = (-16, -250, 960, 276)  # without the branch and the chain, for small sizes


def icon(green=GREEN, life=LIFE, sap=SAP, gold=GOLD, coral=CORAL, lilac=LILAC):
    """The dividing cell alone: still readable in a browser tab."""
    b, w = ring([(-34, 0, 62), (34, 0, 62)], w=17)
    w = w.buffer(2.5)
    out = path(b, sap) + path(w, life)
    for n, x in enumerate((-40, 40)):
        for i, c in enumerate((gold, coral, lilac)):
            out += chromosome(x, (i - 1) * 31, 30, c, (10, -7, 8)[i] * (1 - 2 * n))
    return out


def initial(ink=INK, green=GREEN, red=RED):
    """His own mark: a C that ends in a leaf and holds a point."""
    c = pen([(118, -168), (104, -190), (66, -194), (26, -150), (12, -88), (30, -30), (76, -12), (120, -36), (146, -78)], w=24, r=4, taper=(.05, .12))
    return path(c, ink) + leaf(140, -72, -58, 62, green) + f'<circle cx="76" cy="-98" r="13" fill="{red}"/>'


if __name__ == "__main__":
    here = Path(__file__).resolve().parent.parent
    dark = dict(ink="#f4f1e6", green="#7cc4a4", red="#ec8d84", life="#7cc46f", sap="#24402f", gold="#e8b54a", coral="#ee8a7d", lilac="#b39be8")
    (here / "assets/marks/chilperic.svg").write_text(svg(DARK_TAB + initial(), (-26, -222, 244, 244), "Chilperic Foko Kuate"))
    (here / "assets/marks/fokolab.svg").write_text(svg(word(), BOX))
    if len(sys.argv) > 1:
        b = Path(sys.argv[1]) / "site/assets/brand"
        for name, body, box in [("fokolab-ink", word(), BOX), ("fokolab-ink-dark", word(**dark), BOX), ("fokolab-ink-plain", word(frame=False), PLAIN), ("fokolab-ink-icon", icon(), (-106, -106, 212, 212))]:
            (b / f"{name}.svg").write_text(svg(body, box))
