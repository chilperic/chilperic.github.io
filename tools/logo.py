"""The FokoLab logo, written with a broad-nib pen.

    python3 tools/logo.py [path of the platform repository]     # needs numpy and shapely

Every letter is a pen path (centre line). The outline is what a flat nib held at 40 degrees leaves on paper, so thick and
thin strokes come from the direction of the pen, as in calligraphy. The L is a pair of axes, with the curve
of a model that settles; the red dots are the guess that did not. F carries a leaf, the first o is a cell, the second o an orbit.
"""
import math
import sys
from pathlib import Path

import numpy as np
from shapely.geometry import LineString, MultiPoint, Point
from shapely.ops import unary_union

INK, GREEN, RED, OCHRE, VIOLET = "#192c3a", "#1f6a57", "#a83a36", "#9a6410", "#6a4590"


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


def word(ink=INK, green=GREEN, red=RED, ochre=OCHRE):
    f, lf = letter_f()
    o1 = pen([(176, -92), (146, -90), (128, -56), (136, -14), (164, -1), (194, -22), (200, -60), (180, -92), (164, -86)], w=16)
    k1 = pen([(200, -74), (228, -112), (254, -176), (252, -214), (236, -206), (230, -150), (226, -70), (222, 2)], w=16, taper=(.12, 0))
    k2 = pen([(286, -98), (232, -46), (290, 2)], w=11, r=3.2, sharp=True)
    t = np.linspace(0, 1, 60)
    th = -1.9 - t * 2 * math.pi * 1.72
    ro = 47 * (1 - t) ** .8 + 15 * t
    o2 = pen([(350 + .95 * a * math.cos(b), -46 + 1.0 * a * math.sin(b)) for a, b in zip(ro, th)], w=13, r=2.2, taper=(0, .75))
    ell = pen([(470, -168), (478, -200), (500, -204), (500, -176), (482, -110), (470, -50), (462, -2)], w=17, taper=(.1, 0))
    base = pen([(440, 3), (520, 1), (640, 2), (760, 0), (872, 1)], w=12, taper=(.02, .02))
    tip = pen([(856, -11), (878, 1), (857, 12)], w=7, sharp=True)
    a1 = pen([(574, -92), (544, -94), (520, -62), (524, -26), (546, -16), (572, -42), (582, -92)], w=15)
    a2 = pen([(582, -94), (574, -50), (578, -22), (596, -18), (618, -48)], w=15, taper=(0, .05))
    b1 = pen([(618, -48), (642, -112), (658, -178), (650, -212), (634, -200), (626, -130), (624, -60), (632, -24), (654, -16), (680, -40), (680, -72), (662, -88), (636, -76)], w=15, taper=(0, .06))
    s = np.linspace(0, 1, 40)
    settle = [(716 + 146 * v, -10 - 46 * (1 - math.exp(-3.1 * v) * math.cos(2 * math.pi * 2.1 * v))) for v in s]
    b2 = pen(settle, w=8, r=2.3, taper=(.05, .25))
    dots = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4.4" fill="{red}"/>' for x, y in [(728 + 19.5 * i, -34 - 21 * i - 1.1 * i * i) for i in range(3, 8)])
    cell = f'<circle cx="163" cy="-46" r="9" fill="{green}"/>'
    lab = f'<g transform="translate(-26 0)">{path(unary_union([ell, a1, a2, b1, base, tip]), ink)}{path(b2, green)}{dots}</g>'
    return (path(unary_union([f, o1, k1]), ink) + lf.replace(GREEN, green) + path(k2, ochre) + path(o2, ink)
            + f'<circle cx="350" cy="-46" r="7" fill="{red}"/>' + cell + lab)


DARK_TAB = "<style>@media (prefers-color-scheme:dark){path:first-of-type{fill:#f4f1e6}}</style>"  # browser tabs can be dark


def svg(body, box, title="FokoLab"):
    x, y, w, h = box
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n'


BOX = (-16, -250, 886, 276)


def icon(ink=INK, green=GREEN):
    """The F alone: small enough for a browser tab."""
    f, lf = letter_f()
    f = f.buffer(3.4)  # a little heavier, so it holds at 16 pixels
    return path(f, ink) + lf.replace(GREEN, green)


def initial(ink=INK, green=GREEN, red=RED):
    """His own mark: a C that ends in a leaf and holds a point."""
    c = pen([(118, -168), (104, -190), (66, -194), (26, -150), (12, -88), (30, -30), (76, -12), (120, -36), (146, -78)], w=24, r=4, taper=(.05, .12))
    return path(c, ink) + leaf(140, -72, -58, 62, green) + f'<circle cx="76" cy="-98" r="13" fill="{red}"/>'


if __name__ == "__main__":
    here = Path(__file__).resolve().parent.parent
    dark = dict(ink="#f4f1e6", green="#7cc4a4", red="#ec8d84", ochre="#e3b25c")
    (here / "assets/marks/chilperic.svg").write_text(svg(DARK_TAB + initial(), (-26, -222, 244, 244), "Chilperic Foko Kuate"))
    (here / "assets/marks/fokolab.svg").write_text(svg(word(), BOX))
    if len(sys.argv) > 1:
        b = Path(sys.argv[1]) / "site/assets/brand"
        for name, body, box in [("fokolab-ink", word(), BOX), ("fokolab-ink-dark", word(**dark), BOX), ("fokolab-ink-icon", DARK_TAB + icon(), (-38, -258, 262, 290))]:
            (b / f"{name}.svg").write_text(svg(body, box))
