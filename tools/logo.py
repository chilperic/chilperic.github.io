"""The FokoLab logo, written with a broad-nib pen.

    python3 tools/logo.py [path of the platform repository]     # needs numpy, shapely and fonttools with brotli

The word is a ruler: it starts with a molecule and ends with a plant, and every letter is one thing the lab works with.
F molecule (a double helix), o metabolism (a cycle that turns inside a cell), k physics (a spring and its mass),
o mathematics (a torus with a knot wound around it, both computed), L optimisation (contour lines and a search that steps
down to the best point), a learning (a small network), b the plant (leaves, a cut tomato, roots). The line below is the
logarithmic scale from a nanometre to a metre. A branch and a chain of a fatty acid close the word like < and >.
Letter outlines are what a flat nib held at 40 degrees leaves on paper.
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


def ring(shapes, w=9, ang=-40, r=5):
    """A cell wall drawn with the same flat pen: thick and thin around the outline of the joined circles."""
    body = unary_union([Point(x, y).buffer(r, 48) for x, y, r in shapes])
    if len(shapes) > 1:  # soften the cleft between the two halves
        body = body.buffer(9, 24).buffer(-9, 24)
    pts = np.array(body.exterior.coords)
    return body, pen(np.vstack([pts, pts[:3]])[::2], w=w, r=r, ang=ang)


def chromosome(x, y, h, c, tilt=0):
    """Two arms that touch in the middle, written as two bent strokes."""
    a = math.radians(tilt)
    T = lambda u, v: (x + h * (u * math.cos(a) - v * math.sin(a)), y + h * (u * math.sin(a) + v * math.cos(a)))
    arms = [pen([T(k * .36, -.5), T(k * .2, -.25), T(k * .07, 0), T(k * .22, .27), T(k * .36, .5)], w=h * .1, r=h * .085) for k in (-1, 1)]
    return path(unary_union(arms), c)


def dot(x, y, r, c, extra=""):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"{extra}/>'


def thin(pts, c, w, extra=""):
    return f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{extra}/>'


def helix(ink, life, gold):
    """F, the molecule: its stem is a double helix, one strand in ink and one in green, with the rungs between them."""
    q = smooth([(86, -196), (76, -140), (66, -70), (55, -14), (32, 14), (4, 10), (-5, -12)], 24)
    n = int(len(q) * .70)
    t = np.gradient(q, axis=0)
    t /= np.linalg.norm(t, axis=1)[:, None]
    o = np.c_[-t[:, 1], t[:, 0]]
    ph = np.linspace(0, 2.5 * 2 * math.pi, n)
    amp = 13.5 * np.minimum(1, np.minimum(np.arange(n) / 10, (n - 1 - np.arange(n)) / 10))
    A, B = q[:n] + o[:n] * (amp * np.sin(ph))[:, None], q[:n] - o[:n] * (amp * np.sin(ph))[:, None]
    rungs = "".join(thin([A[i], B[i]], gold, 3.4) for i in range(n) if abs(math.sin(ph[i])) > .55 and i % 6 == 0)
    main = pen(np.vstack([A[::5], q[n:][::8]]), w=13, r=2.6, taper=(0, .1))
    return rungs + path(pen(B[::5], w=9, r=2.4), life) + path(main, ink)


def cycle(x, y, r, life, sap, colours, ink):
    """o, the cell: a green wall, and inside it a metabolic cycle that turns, with something entering and leaving."""
    body, wall = ring([(x, y, r)])
    out = path(body, sap) + path(wall, life)
    R, n = r * .56, 5
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n - 1.35, 2 * math.pi * (i + 1) / n - 1.75
        arc = [(x + R * math.cos(a), y + R * math.sin(a)) for a in np.linspace(a0, a1, 9)]
        (u, v), an = arc[-1], a1 + math.pi / 2 - .12
        out += thin(arc, ink, 3.4) + thin([(u + 7 * math.cos(an + k), v + 7 * math.sin(an + k)) for k in (2.5,)] + [(u, v)] + [(u + 7 * math.cos(an - 2.5), v + 7 * math.sin(an - 2.5))], ink, 3)
    return out + "".join(dot(x + R * math.cos(2 * math.pi * i / n - 1.55), y + R * math.sin(2 * math.pi * i / n - 1.55), 6.4, colours[i % len(colours)]) for i in range(n))


def spring(ink, coral, blue):
    """k, the constant of a spring: the upper arm is a coil that carries a mass."""
    (x0, y0), (x1, y1) = (276, -56), (344, -122)
    L, a = math.hypot(x1 - x0, y1 - y0), math.atan2(y1 - y0, x1 - x0)
    pts = []
    for u in np.linspace(0, 1, 150):
        w = 2 * math.pi * 5 * u
        env = min(1, 8 * u, 8 * (1 - u))
        s, v = L * u + 6.5 * env * math.sin(w), 11.5 * env * math.cos(w)
        pts.append((x0 + s * math.cos(a) - v * math.sin(a), y0 + s * math.sin(a) + v * math.cos(a)))
    leg = pen([(276, -58), (292, -52), (308, -26), (328, -4), (350, -6)], w=15, taper=(.12, .18))
    return thin(pts, blue, 4.4) + dot(350, -128, 11.5, coral) + path(leg, ink)


def torus(x, y, lilac, mist, coral, R=33, r=18.5, tilt=52):
    """o, the mathematical object: a real torus in projection, with a knot (2,3) wound around it."""
    c, s = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))

    def P(u, v, k=1.0):
        X, Y, Z = (R + r * k * math.cos(v)) * math.cos(u), (R + r * k * math.cos(v)) * math.sin(u), r * k * math.sin(v)
        nx, ny, nz = math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)
        return (x + X, y + Y * s - Z * c), ny * c + nz * s, (Y * c + Z * s)  # place, does it face us, depth
    g = np.linspace(0, 2 * math.pi, 73)

    def seen(f, hide=0.0):
        run, out = [], []
        for t in np.linspace(0, 2 * math.pi, 241):
            p, face, depth = f(t)
            hidden = face < hide or any(Point(p).within(b) for b in blocks if depth < 0)
            if hidden:
                if len(run) > 2:
                    out.append(run)
                run = []
            else:
                run.append(p)
        return out + ([run] if len(run) > 2 else [])
    from shapely.geometry import Polygon
    quads = [Polygon([P(a, b)[0], P(a2, b)[0], P(a2, b2)[0], P(a, b2)[0]]).buffer(.4) for a, a2 in zip(g[::2], g[2::2]) for b, b2 in zip(g[::4], g[4::4])]
    body, blocks = unary_union(quads), []
    front = unary_union([Polygon([P(a, b)[0], P(a2, b)[0], P(a2, b2)[0], P(a, b2)[0]]).buffer(.3) for a, a2 in zip(g[:-1:2], g[2::2]) if 0 < a < math.pi for b, b2 in zip(g[::4], g[4::4]) if P(a, b)[1] > -.2 and P(a, b)[2] > 6])
    blocks = [front]
    out = path(body, mist)
    for i in range(18):
        out += "".join(thin(q[::3], lilac, 1.5, ' opacity=".75"') for q in seen(lambda t: P(2 * math.pi * i / 18, t)))
    for j in range(8):
        out += "".join(thin(q[::3], lilac, 1.5, ' opacity=".75"') for q in seen(lambda t: P(t, 2 * math.pi * j / 8)))
    rim = np.array(body.exterior.coords)
    out += path(pen(np.vstack([rim, rim[:3]])[::4], w=4.5, r=3.2), lilac)
    for h in body.interiors:
        out += path(pen(np.array(h.coords)[::3], w=5, r=1.8), lilac)
    return out + "".join(thin(q[::2], coral, 5) for q in seen(lambda t: P(2 * t, 3 * t + .6, 1.02), .04))


def valley(x, y, gold, coral, ink):
    """The corner of the L, optimisation: contour lines of a landscape and the steps of a search down to the best point."""
    out, a = "", math.radians(-28)
    for k, w in ((1, 2.6), (.68, 2.8), (.38, 3)):
        out += thin([(x + 33 * k * math.cos(t) * math.cos(a) - 21 * k * math.sin(t) * math.sin(a), y + 33 * k * math.cos(t) * math.sin(a) + 21 * k * math.sin(t) * math.cos(a)) for t in np.linspace(0, 2 * math.pi, 40)], gold, w)
    steps = [(x - 3, y - 62), (x + 14, y - 38), (x - 2, y - 22), (x + 7, y - 9), (x, y)]
    return out + thin(steps, coral, 3) + "".join(dot(*p, 3.6, coral) for p in steps[:-1]) + dot(x, y, 6, coral)


def network(x, y, blue, mist):
    """Inside the a, learning: a small network of layers 2, 3 and 1."""
    L = [[(x - 21, y - 11), (x - 21, y + 13)], [(x + 1, y - 22), (x + 1, y + 1), (x + 1, y + 24)], [(x + 22, y + 1)]]
    out = "".join(thin([p, q], blue, 1.7) for A, B in zip(L, L[1:]) for p in A for q in B)
    return out + "".join(dot(*p, 4.6, mist, f' stroke="{blue}" stroke-width="2.6"') for A in L for p in A)


def plant(x, ink, life, green, coral, blush, gold):
    """b, the plant: a stem with leaves, a cut tomato as the bowl, and roots below the line."""
    stem = pen([(x + 34, -214), (x + 22, -172), (x + 13, -110), (x + 6, -50), (x + 8, -4)], w=14, r=2.6, taper=(.12, 0))
    out = "".join(thin(smooth(r, 8), green, w) for r, w in [([(x + 8, -4), (x - 6, 12), (x - 26, 18), (x - 40, 32)], 4), ([(x + 8, -4), (x + 6, 18), (x + 12, 34), (x + 4, 48)], 4), ([(x + 8, -4), (x + 26, 12), (x + 44, 16), (x + 56, 30)], 4), ([(x - 14, 15), (x - 20, 28), (x - 16, 40)], 2.6), ([(x + 32, 13), (x + 34, 28), (x + 28, 38)], 2.6)])
    body, wall = ring([(x + 55, -48, 45)])
    fruit = path(body, blush) + path(wall, coral)
    for k in range(3):
        a = 2 * math.pi * k / 3 - math.pi / 2
        cx, cy = x + 55 + 19 * math.cos(a), -48 + 19 * math.sin(a)
        fruit += path(Point(cx, cy).buffer(12.5, 16), "#f0b49f") + "".join(dot(cx + 5.6 * math.cos(a + j), cy + 5.6 * math.sin(a + j), 2.5, gold) for j in (0, 2.1, -2.1))
    leaves = leaf(x + 33, -210, -62, 38, life) + leaf(x + 26, -186, -168, 42, life) + leaf(x + 22, -170, -14, 48, life) + leaf(x + 14, -126, -160, 32, life) + leaf(x + 14, -118, -28, 36, life)
    return out + fruit + path(stem, green) + leaves


def lettering(text, x, y, size, c):
    """A few words in Caveat as outlines, so that the file needs no font."""
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.ttLib import TTFont
    f = TTFont(Path(__file__).resolve().parent.parent / "assets/notebook/fonts/Caveat-Bold.woff2")
    glyphs, cmap, k = f.getGlyphSet(), f.getBestCmap(), size / f["head"].unitsPerEm
    names = [cmap[ord(ch)] for ch in text]
    x -= sum(glyphs[n].width for n in names) * k / 2
    p = SVGPathPen(glyphs, lambda v: f"{v:.1f}")
    for n in names:
        glyphs[n].draw(TransformPen(p, (k, 0, 0, -k, x, y)))
        x += glyphs[n].width * k
    return f'<path d="{p.getCommands()}" fill="{c}"/>'


def ruler(x0, x1, y, ink, soft):
    """The line under the word: a logarithmic scale from a molecule to a plant."""
    marks = [("nm", .035), ("µm", .345), ("mm", .655), ("m", .965)]
    out = path(pen([(x0 - 8, y), ((x0 + x1) / 2, y + 1), (x1 + 14, y)], w=5, r=1.9, taper=(.03, .03)), ink)
    X = lambda t: x0 + (x1 - x0) * t
    step = (.965 - .035) / 9
    for i in range(10):
        out += thin([(X(.035 + step * i), y), (X(.035 + step * i), y + (13 if i % 3 == 0 else 7))], ink, 3 if i % 3 == 0 else 2)
    return out + "".join(lettering(t, X(u), y + 36, 31, soft) for t, u in marks)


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


def word(ink=INK, green=GREEN, red=RED, life=LIFE, sap=SAP, gold=GOLD, coral=CORAL, lilac=LILAC, blue="#2f78b7", mist="#ece7f8", blush="#fbe3da", pale="#e3eff9", soft="#51626f", frame=True, scale=True):
    _, tipleaf = letter_f()
    caps = unary_union([pen([(4, -156), (8, -184), (34, -204), (74, -202), (114, -194), (144, -204)], w=16, taper=(.1, .25)), pen([(30, -104), (64, -111), (98, -107), (124, -117)], w=14, taper=(.1, .2))])
    k1 = pen([(258, -60), (274, -112), (302, -176), (300, -214), (284, -206), (277, -150), (272, -70), (268, 2)], w=16, taper=(.3, 0))
    ell = pen([(490, -168), (500, -200), (522, -204), (522, -176), (504, -110), (492, -50), (482, -12), (492, 0), (530, -6), (574, 0), (600, -10)], w=17, taper=(.1, .15))
    a_body, a_wall = ring([(652, -48, 45)])
    a2 = pen([(700, -96), (692, -50), (696, -20), (714, -14), (732, -34)], w=15, taper=(0, .1))
    out = (helix(ink, life, gold) + path(caps, ink) + tipleaf.replace(GREEN, life)
           + cycle(188, -51, 50, life, sap, (gold, coral, lilac, blue, coral), green)
           + spring(ink, coral, blue) + path(k1, ink) + torus(414, -52, lilac, mist, coral)
           + valley(562, -62, gold, coral, ink) + path(ell, ink)
           + path(a_body, pale) + network(651, -49, blue, pale) + path(unary_union([a_wall, a2]), ink)
           + plant(742, ink, life, green, coral, blush, gold))
    if scale:
        out += ruler(-4, 850, 66, ink, soft)
    return out + (f'<g transform="translate(-4 0)">{branch(-122, -92, life, green)}</g>' + chain(978, -92, gold, (coral, blue, "#1f8f8a", lilac)) if frame else "")


DARK_TAB = "<style>@media (prefers-color-scheme:dark){path:first-of-type{fill:#f4f1e6}}</style>"  # browser tabs can be dark


def svg(body, box, title="FokoLab"):
    x, y, w, h = box
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n'


BOX = (-154, -262, 1176, 372)
PLAIN = (-16, -258, 872, 312)  # without the branch and the chain, for small sizes


def icon(green=GREEN, life=LIFE, sap=SAP, gold=GOLD, coral=CORAL, lilac=LILAC, blue="#2f78b7", **_):
    """For a browser tab: a cell with its turning cycle, and the leaf that grows from it."""
    b, w = ring([(-8, 14, 72)], w=13, r=8)
    out = path(b, sap) + path(w, life)
    for i in range(3):
        a = 2 * math.pi * i / 3 - math.pi / 2
        out += thin([(-8 + 36 * math.cos(t), 14 + 36 * math.sin(t)) for t in np.linspace(a + .5, a + 1.6, 9)], green, 8)
    out += "".join(dot(-8 + 36 * math.cos(a), 14 + 36 * math.sin(a), 14, c) for a, c in ((2 * math.pi * i / 3 - math.pi / 2, c) for i, c in enumerate((gold, blue, coral))))
    return out + leaf(36, -48, -40, 78, life)


def initial(ink=INK, green=GREEN, red=RED):
    """His own mark: a C that ends in a leaf and holds three things that depend on each other."""
    c = pen([(118, -168), (104, -190), (66, -194), (26, -150), (12, -88), (30, -30), (76, -12), (120, -36), (146, -78)], w=24, r=4, taper=(.05, .12))
    q = [(66, -124), (104, -98), (66, -72)]
    return path(c, ink) + leaf(140, -72, -58, 62, LIFE) + thin(q + q[:1], "#7f8f9c", 4) + "".join(dot(*p, 11, k) for p, k in zip(q, (GOLD, CORAL, "#2f78b7")))


def twist(q, ink, life, gold, amp=12, turns=2.0, w=(11, 8), taper=(0, .1)):
    """A stroke written as a double helix along the path q."""
    q = smooth(q, 30)
    n = len(q)
    t = np.gradient(q, axis=0)
    t /= np.linalg.norm(t, axis=1)[:, None]
    o, ph, k = np.c_[-t[:, 1], t[:, 0]], np.linspace(0, turns * 2 * math.pi, n), np.arange(n)
    v = (amp * np.minimum(1, np.minimum(k / 8, (n - 1 - k) / 8)) * np.sin(ph))[:, None]
    rungs = "".join(thin([(q + o * v)[i], (q - o * v)[i]], gold, 3.2) for i in range(0, n, 6) if abs(math.sin(ph[i])) > .5)
    return rungs + path(pen((q - o * v)[::5], w=w[1], r=2.3), life) + path(pen((q + o * v)[::5], w=w[0], r=2.5, taper=taper), ink)


def signature(ink=INK, green=GREEN, life=LIFE, sap=SAP, gold=GOLD, coral=CORAL, lilac=LILAC, blue="#2f78b7"):
    """Chilperic, in the hand of the FokoLab logo: a small network in the C, a helix, a cell with its cycle, roots and leaves."""
    q = [(66, -124), (102, -99), (66, -74)]
    big = pen([(118, -168), (104, -190), (66, -194), (26, -150), (12, -88), (30, -30), (76, -10), (124, -30), (166, -74)], w=18, r=3.4, taper=(.05, .1))
    h = [pen([(186, -62), (210, -124), (232, -184), (224, -208), (210, -190), (201, -110), (198, 0)], w=15, taper=(.25, 0)), pen([(199, -42), (222, -90), (244, -88), (243, -40), (252, -6), (276, -18)], w=14, taper=(.1, .15))]
    i1 = pen([(296, -92), (287, -46), (290, -8), (314, -16)], w=14, taper=(.05, .15))
    i2 = pen([(638, -92), (629, -46), (632, -8), (656, -16)], w=14, taper=(.05, .15))
    e = pen([(496, -46), (530, -60), (538, -86), (514, -96), (492, -58), (500, -12), (528, -4), (556, -30)], w=14, taper=(.1, .12))
    r = [pen([(572, -96), (567, -50), (565, 0)], w=14), pen([(567, -46), (582, -82), (608, -90)], w=13, taper=(.12, .1))]
    c = pen([(728, -76), (712, -96), (684, -72), (676, -32), (700, -6), (738, -28)], w=14, taper=(.08, .12))
    stem = pen([(398, -100), (393, -40), (390, 6)], w=14)
    roots = "".join(thin(smooth(u, 8), green, w) for u, w in [([(390, 4), (388, 26), (394, 44), (388, 62)], 4.4), ([(389, 12), (372, 26), (366, 44)], 3.4), ([(390, 14), (408, 28), (416, 46)], 3.4)])
    return (path(unary_union([big, *h, i1, e, *r, i2, c]), ink) + thin(q + q[:1], "#7f8f9c", 4) + "".join(dot(*p, 10.5, k) for p, k in zip(q, (gold, coral, blue)))
            + twist([(362, -206), (352, -140), (342, -70), (338, 0)], ink, life, gold) + roots + cycle(442, -50, 43, life, sap, (gold, coral, lilac, blue, coral), green) + path(stem, green)
            + dot(303, -126, 9.5, coral) + dot(645, -126, 9.5, gold) + leaf(606, -89, -30, 38, life) + leaf(734, -26, -52, 46, life))


def plant_logic(ink=INK, green=GREEN, life=LIFE, sap=SAP, gold=GOLD, coral=CORAL, lilac=LILAC, blue="#2f78b7", pale="#e3eff9", blush="#fbe3da", flesh="#f0b49f"):
    """Plant Logic, the tomato project: a tomato plant writes the P, a search for the best plant sits in the L."""
    out = "".join(thin(smooth(u, 8), green, w) for u, w in [([(40, -2), (28, 14), (8, 20), (-6, 36)], 4), ([(40, -2), (38, 20), (45, 36), (38, 52)], 4), ([(40, -2), (58, 14), (76, 18), (88, 34)], 4), ([(18, 17), (13, 30), (17, 42)], 2.6), ([(66, 16), (68, 30), (62, 41)], 2.6)])
    body, wall = ring([(96, -136, 46)])
    out += path(body, blush) + path(wall, coral)
    for k in range(3):
        a = 2 * math.pi * k / 3 - math.pi / 2
        cx, cy = 96 + 19 * math.cos(a), -136 + 19 * math.sin(a)
        out += path(Point(cx, cy).buffer(12.5, 16), flesh) + "".join(dot(cx + 5.6 * math.cos(a + j), cy + 5.6 * math.sin(a + j), 2.5, gold) for j in (0, 2.1, -2.1))
    out += path(pen([(62, -216), (54, -170), (47, -110), (40, -50), (40, 0)], w=14, r=2.6, taper=(.12, 0)), green)
    out += leaf(61, -212, -118, 40, life) + leaf(54, -176, -166, 44, life) + leaf(44, -84, -172, 46, life) + leaf(43, -66, -14, 46, life)
    out += twist([(186, -206), (176, -140), (166, -70), (162, 0)], ink, life, gold)
    ab, aw = ring([(230, -48, 43)])
    tail = lambda x: pen([(x + 47, -96), (x + 39, -50), (x + 43, -20), (x + 61, -14), (x + 78, -32)], w=15, taper=(0, .1))
    out += path(ab, pale) + network(229, -49, blue, pale) + path(unary_union([aw, tail(230)]), ink)
    n = [pen([(322, -96), (317, -50), (314, 0)], w=14), pen([(316, -44), (338, -90), (360, -88), (358, -40), (366, -6), (390, -20)], w=14, taper=(.1, .15))]
    t = [pen([(424, -166), (412, -100), (406, -34), (420, -6), (446, -18)], w=15, taper=(.05, .12)), pen([(384, -106), (412, -111), (446, -116)], w=12, taper=(.15, .1))]
    ell = pen([(548, -168), (558, -200), (580, -204), (580, -176), (562, -110), (550, -50), (540, -12), (550, 0), (588, -6), (632, 0), (658, -10)], w=17, taper=(.1, .15))
    out += path(unary_union([*n, *t, ell]), ink) + leaf(442, -115, -24, 40, life) + valley(620, -62, gold, coral, ink)
    out += cycle(716, -51, 48, life, sap, (gold, coral, lilac, blue, coral), green)
    g = [pen([(862, -76), (844, -96), (812, -82), (794, -42), (808, -8), (836, -18), (858, -58)], w=14, taper=(.08, .05)), pen([(866, -94), (858, -30), (850, 30), (826, 56), (798, 46), (812, 20), (858, -4), (888, -22)], w=14, taper=(0, .14))]
    i = pen([(904, -92), (895, -46), (898, -8), (922, -16)], w=14, taper=(.05, .15))
    c = pen([(996, -76), (980, -96), (952, -72), (944, -32), (968, -6), (1006, -28)], w=14, taper=(.08, .12))
    return out + path(unary_union([*g, i, c]), ink) + dot(911, -126, 9.5, coral) + leaf(1002, -26, -52, 46, life)


if __name__ == "__main__":
    here = Path(__file__).resolve().parent.parent
    dark = dict(ink="#f4f1e6", green="#7cc4a4", red="#ec8d84", life="#7cc46f", sap="#24402f", gold="#e8b54a", coral="#ee8a7d", lilac="#b39be8", blue="#7db7ea", mist="#322c49", blush="#4a2b27", pale="#1f3650", soft="#b8c7d2")
    (here / "assets/marks/chilperic.svg").write_text(svg(DARK_TAB + initial(), (-26, -222, 244, 244), "Chilperic Foko Kuate"))
    (here / "assets/marks/signature.svg").write_text(svg(signature(), (-6, -222, 788, 292), "Chilperic"))
    (here / "assets/marks/plant-logic-word.svg").write_text(svg(plant_logic(), (-16, -262, 1066, 334), "Plant Logic"))
    (here / "assets/marks/fokolab.svg").write_text(svg(word(), BOX))
    if len(sys.argv) > 1:
        b = Path(sys.argv[1]) / "site/assets/brand"
        for name, body, box in [("fokolab-ink", word(), BOX), ("fokolab-ink-dark", word(**dark), BOX), ("fokolab-ink-plain", word(frame=False, scale=False), PLAIN), ("fokolab-ink-icon", icon(), (-106, -106, 212, 212))]:
            (b / f"{name}.svg").write_text(svg(body, box))
