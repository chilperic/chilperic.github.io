"""One hand-written logo for each lab of FokoLab, in the hand of the FokoLab and Plant Logic logos.

    python3 tools/labs.py path/of/the/platform/repository     # needs numpy, shapely and fonttools with brotli

Every word has two to four letters that are a thing the lab works with; the others stay plain so that the word can be read.
Curves are computed where the thing is a curve: sunflower seeds, predator and prey, the Euler spiral, the trefoil knot.
"""
import math
import sys
from pathlib import Path

import numpy as np
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union

import logo
from logo import CORAL, GOLD, GREEN, INK, LIFE, LILAC, SAP, chromosome, cycle, dot, leaf, network, path, pen, ring, smooth, svg, thin, torus, twist, valley

BLUE, PALE, MIST, BLUSH, SAND, SOFT = "#2f78b7", "#e3eff9", "#ece7f8", "#fbe3da", "#fbf0d2", "#7f8f9c"
TAU = 2 * math.pi

# ---- the plain hand: strokes with the letter's left edge at 0, and how far the next letter moves
HAND = {
    "c": ([([(54, -76), (38, -96), (10, -72), (2, -32), (26, -6), (64, -28)], 14, (.08, .12))], 70),
    "e": ([([(6, -46), (40, -60), (48, -86), (24, -96), (2, -58), (10, -12), (38, -4), (66, -30)], 14, (.1, .12))], 70),
    "h": ([([(-12, -62), (12, -124), (34, -184), (26, -208), (12, -190), (3, -110), (0, 0)], 15, (.25, 0)), ([(1, -42), (24, -90), (46, -88), (45, -40), (54, -6), (78, -18)], 14, (.1, .15))], 86),
    "i": ([([(12, -92), (3, -46), (6, -8), (30, -16)], 14, (.05, .15))], 44),
    "l": ([([(22, -206), (12, -140), (5, -70), (5, -20), (19, -5), (40, -18)], 15, (.05, .15))], 48),
    "m": ([([(8, -96), (3, -50), (0, 0)], 14, (0, 0)), ([(2, -44), (22, -90), (42, -88), (41, -40), (38, 0)], 14, (.1, 0)), ([(40, -44), (62, -90), (84, -88), (82, -40), (90, -6), (112, -20)], 14, (.1, .15))], 120),
    "n": ([([(8, -96), (3, -50), (0, 0)], 14, (0, 0)), ([(2, -44), (24, -90), (46, -88), (44, -40), (52, -6), (76, -20)], 14, (.1, .15))], 84),
    "r": ([([(7, -96), (2, -50), (0, 0)], 14, (0, 0)), ([(2, -46), (17, -82), (44, -90)], 13, (.12, .1))], 54),
    "s": ([([(58, -80), (40, -97), (15, -84), (18, -62), (44, -44), (48, -18), (26, -2), (-2, -16)], 14, (.08, .12))], 70),
    "t": ([([(40, -166), (28, -100), (22, -34), (36, -6), (60, -18)], 15, (.05, .12)), ([(0, -106), (28, -111), (62, -116)], 12, (.15, .1))], 66),
    "u": ([([(8, -94), (2, -44), (14, -8), (40, -14), (60, -52)], 14, (.05, .1)), ([(68, -94), (61, -46), (64, -12), (88, -18)], 14, (.05, .15))], 92),
    "z": ([([(4, -82), (24, -94), (60, -88), (34, -48), (4, -6), (34, -12), (72, -10)], 13, (.1, .15))], 78),
    "v": ([([(2, -92), (18, -52), (30, -6), (52, -50), (68, -92), (90, -86)], 14, (.05, .15))], 88),
}
TAIL = [(90, -96), (82, -50), (86, -20), (104, -14), (122, -32)]


def strokes(ch, x, c=INK):
    return path(unary_union([pen([(x + a, b) for a, b in q], w=w, taper=t) for q, w, t in HAND[ch][0]]), c)


def plain(ch, mark=None):
    """A letter without a picture; `mark` is the colour of the dot of an i."""
    return lambda x: (strokes(ch, x) + (dot(x + 19, -126, 9.5, mark) if mark else ""), HAND[ch][1])


def bowl(inside, r=44, wall=INK, fill=PALE, tail=False):
    """A round letter: the wall is the letter, the picture sits inside. With a tail it is an a."""
    def draw(x):
        body, edge = ring([(x + r, -r - 4, r)], w=7, r=4.4)
        ink = path(edge, wall) + (path(pen([(x + a, b) for a, b in TAIL], w=15, taper=(0, .1)), INK) if tail else "")
        return path(body, fill) + inside(x + r, -r - 4) + ink, 126 if tail else 2 * r + 12
    return draw


def with_tail(f):
    return lambda x: (f(x + 44, -49) + path(pen([(x + a + 3, b) for a, b in TAIL], w=15, taper=(0, .1)), INK), 128)


def arrow(p, an, c, s=8, w=3):
    return thin([(p[0] + s * math.cos(an + 2.5), p[1] + s * math.sin(an + 2.5)), p, (p[0] + s * math.cos(an - 2.5), p[1] + s * math.sin(an - 2.5))], c, w)


# ---- plants
def sun_plant(x):
    """P: a plant whose bowl is the sun it lives on."""
    out = "".join(thin(smooth([(x + a, b) for a, b in q], 8), GREEN, 4) for q in ([(26, -2), (14, 14), (-6, 20), (-18, 36)], [(26, -2), (24, 20), (31, 36), (25, 52)], [(26, -2), (44, 14), (62, 18), (74, 34)]))
    cx, cy = x + 86, -146
    body, wall = ring([(cx, cy, 40)], w=8, r=4.4)
    out += path(body, SAND) + path(wall, GOLD)
    for k in range(10):
        a = TAU * k / 10 + .2
        if math.cos(a) > -.5:
            out += thin([(cx + 54 * math.cos(a), cy + 54 * math.sin(a)), (cx + 65 * math.cos(a), cy + 65 * math.sin(a))], GOLD, 5)
    out += path(pen([(x + 48, -216), (x + 40, -170), (x + 33, -110), (x + 26, -50), (x + 26, 0)], w=14, taper=(.12, 0)), GREEN)
    for lx, ly, a, L in ((46, -212, -118, 42), (40, -176, -166, 46), (30, -88, -172, 46), (30, -70, -14, 50)):
        out += leaf(x + lx, ly, a, L, LIFE)
    return out, 168


def shoot(x):
    """l: a stem that sets one leaf after another."""
    out = path(pen([(x + 24, -196), (x + 14, -140), (x + 7, -70), (x + 7, -20), (x + 21, -5), (x + 42, -18)], w=13, taper=(.1, .15)), GREEN)
    for lx, ly, a, L in ((24, -192, -66, 38), (17, -150, -14, 36), (9, -102, -20, 36)):
        out += leaf(x + lx, ly, a, L, LIFE)
    return out, 52


def seeds(x, y):
    """The head of a sunflower: every seed 137.5 degrees after the last one."""
    k = 137.508 * math.pi / 180
    return "".join(dot(x + 4.05 * math.sqrt(i + .5) * math.cos(i * k), y + 4.05 * math.sqrt(i + .5) * math.sin(i * k), 2.7, (CORAL, GOLD, GOLD)[i % 13 // 5]) for i in range(78))


def leafy_t(x):
    return path(pen([(x + 40, -166), (x + 28, -100), (x + 22, -34), (x + 36, -6), (x + 60, -18)], w=15, taper=(.05, .12)), INK) + path(pen([(x, -106), (x + 26, -111), (x + 46, -114)], w=12, taper=(.15, .1)), INK) + leaf(x + 42, -113, -22, 40, LIFE), 72


# ---- metabolism
def chain_m(x):
    """M: a carbon chain, with one double bond and an oxygen at its end."""
    P = [(x + 4, 0), (x + 30, -178), (x + 76, -62), (x + 126, -178), (x + 142, 0)]
    out = path(pen(P, w=15, r=3, sharp=True), INK) + thin([(x + 88, -92), (x + 118, -162)], GOLD, 5)
    return out + "".join(dot(*p, r, c) for p, r, c in zip(P, (11, 12, 12, 12, 13), (GOLD, GOLD, GOLD, GOLD, CORAL))), 170


def enzyme_b(x):
    """b: an enzyme with its pocket open and the substrate that fits."""
    cx, cy = x + 52, -48
    body = Point(cx, cy).buffer(44, 48).difference(Polygon([(cx + 2, cy), (cx + 70, cy - 40), (cx + 70, cy + 40)]))
    e = np.array(body.buffer(-3, 12).buffer(3, 12).exterior.coords)
    out = path(body, BLUSH) + path(pen(np.vstack([e, e[:3]])[::3], w=8, r=3.6), CORAL)
    out += dot(cx + 34, cy, 13, GOLD) + thin([(cx + 46, cy), (cx + 60, cy - 8)], GOLD, 5)
    return out + path(pen([(x + 26, -208), (x + 14, -110), (x + 8, -6)], w=15, taper=(.05, 0)), INK), 122


def sugar(x, y):
    """A six-membered ring with its oxygen."""
    q = [(x + 27 * math.cos(TAU * k / 6 - .52), y + 27 * math.sin(TAU * k / 6 - .52)) for k in range(6)]
    return thin(q + q[:1], INK, 4) + "".join(dot(*p, 5 if k else 8, CORAL if not k else GREEN) for k, p in enumerate(q))


# ---- cells
def membrane_c(x):
    """C: a membrane of two layers of lipids, around a dividing nucleus."""
    q = smooth([(x + 128, -164), (x + 104, -190), (x + 66, -194), (x + 26, -150), (x + 12, -88), (x + 30, -30), (x + 76, -10), (x + 122, -34)], 40)
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]
    at = np.linspace(0, s[-1], 32)
    p = np.c_[np.interp(at, s, q[:, 0]), np.interp(at, s, q[:, 1])]
    t = np.gradient(p, axis=0)
    t /= np.linalg.norm(t, axis=1)[:, None]
    n = np.c_[-t[:, 1], t[:, 0]]
    out = "".join(thin([a + b * 13, a + b * 2.5], SOFT, 2.4) + thin([a - b * 13, a - b * 2.5], SOFT, 2.4) for a, b in zip(p, n))
    out += "".join(dot(*(a + b * 14), 5.6, LILAC) + dot(*(a - b * 14), 5.6, INK) for a, b in zip(p, n))
    return out + chromosome(x + 72, -104, 50, CORAL, 14) + chromosome(x + 104, -92, 42, BLUE, -12), 142


def helix_l(x):
    return twist([(x + 26, -208), (x + 16, -140), (x + 8, -70), (x + 6, 0)], INK, LIFE, GOLD), 50


def message_l(x):
    """l: the message, one strand with its letters."""
    q = smooth([(x + 26, -208), (x + 14, -140), (x + 20, -90), (x + 6, -40), (x + 20, -5), (x + 42, -18)], 12)
    bars = "".join(thin([q[k], q[k] + np.array([17, 5])], (GOLD, CORAL, BLUE)[k // 6 % 3], 4) for k in range(5, 44, 6))
    return bars + path(pen(q[::3], w=12, taper=(.05, .15)), LIFE), 54


# ---- evolution
def tree_e(x):
    """E: a family tree; every arm ends in a species that is alive today."""
    out = path(pen([(x + 34, -190), (x + 18, -140), (x + 10, -92), (x + 14, -30), (x + 26, -6)], w=16, taper=(.05, .05)), INK)
    arms = [[(x + 32, -188), (x + 66, -204), (x + 104, -196)], [(x + 12, -98), (x + 46, -108), (x + 88, -100)], [(x + 24, -8), (x + 60, 2), (x + 112, -14)]]
    out += path(unary_union([pen(a, w=13, taper=(.05, .2)) for a in arms] + [pen(q, w=9, taper=(.1, .2)) for q in ([(x + 62, -204), (x + 84, -180), (x + 104, -168)], [(x + 48, -108), (x + 68, -128), (x + 90, -132)], [(x + 58, 2), (x + 80, -22), (x + 106, -44)])]), INK)
    ends = [(110, -196, GOLD), (110, -166, CORAL), (96, -134, LIFE), (95, -99, BLUE), (112, -48, LILAC), (119, -15, CORAL)]
    return out + "".join(dot(x + a, b, 8.5, c) for a, b, c in ends), 132


def climb_v(x):
    """v: a landscape and a population that climbs out of the valley."""
    out = strokes("v", x)
    return out + "".join(dot(x + a, b, r, CORAL) for a, b, r in ((32, -30, 7), (43, -58, 5.5), (52, -80, 4.5), (62, -106, 7.5))), 88


def hunters(x, y):
    """Predator and prey: closed paths of the Lotka-Volterra equations, computed."""
    out = ""
    for x0, w, c in ((.62, 2.6, GOLD), (.36, 3, CORAL), (.17, 3.2, BLUE)):
        p, q, h = [(x0, 1.0)], (x0, 1.0), .02
        f = lambda s: (s[0] * (1 - s[1]), s[1] * (s[0] - 1))
        for _ in range(700):
            a = f(q)
            b = f((q[0] + h / 2 * a[0], q[1] + h / 2 * a[1]))
            g = f((q[0] + h / 2 * b[0], q[1] + h / 2 * b[1]))
            e = f((q[0] + h * g[0], q[1] + h * g[1]))
            q = (q[0] + h / 6 * (a[0] + 2 * b[0] + 2 * g[0] + e[0]), q[1] + h / 6 * (a[1] + 2 * b[1] + 2 * g[1] + e[1]))
            p.append(q)
            if len(p) > 100 and math.hypot(q[0] - x0, q[1] - 1) < .015:
                break
        out += thin([(x - 25 + 18.5 * u, y + 25 - 18.5 * v) for u, v in p[::6] + p[:1]], c, w)
    return out + dot(x - 6.5, y + 6.5, 4, INK)


def contacts(x, y):
    q = [(0, 2), (-22, -14), (-4, -27), (21, -17), (26, 9), (6, 27), (-19, 18)]
    L = [(0, k) for k in range(1, 7)] + [(1, 2), (3, 4), (5, 6)]
    return "".join(thin([(x + q[a][0], y + q[a][1]), (x + q[b][0], y + q[b][1])], SOFT, 2.2) for a, b in L) + "".join(dot(x + a, y + b, 7.5 if k == 0 else 5, CORAL if k in (0, 3, 4) else BLUE) for k, (a, b) in enumerate(q))


# ---- society
def circle_vote(x, y):
    """Three choices, each beaten by the next one: a vote that goes round."""
    q, c = [(0, -25), (22, 14), (-22, 14)], (GREEN, BLUE, GOLD)
    return "".join(thin([(x + a[0] * .46 + b[0] * .54 + (a[0] + b[0]) * .16 * u, y + a[1] * .46 + b[1] * .54 + (a[1] + b[1]) * .16 * u) if u else (x + a[0], y + a[1]) for u in (0, 1)] + [(x + b[0], y + b[1])], SOFT, 2.6) for a, b in zip(q, q[1:] + q[:1])) + "".join(dot(x + a, y + b, 9.5, k) for (a, b), k in zip(q, c))


def big_s(x):
    """S: one tall stroke, drawn as two crowds that turn towards each other."""
    out = path(pen([(x + 92, -168), (x + 62, -204), (x + 18, -180), (x + 22, -128), (x + 66, -94), (x + 84, -46), (x + 48, 2), (x - 2, -22)], w=17, taper=(.08, .12)), INK)
    return out + "".join(dot(x + a, b, r, c) for a, b, r, c in ((58, -158, 6.5, GOLD), (78, -140, 5, GOLD), (48, -136, 4.5, GOLD), (36, -62, 6.5, BLUE), (18, -78, 5, BLUE), (46, -42, 4.5, BLUE))), 106


def camps_y(x):
    """Y: two opinions move towards each other until they are one."""
    x += 20
    out = path(unary_union([pen([(x + 4, -94), (x + 14, -58), (x + 38, -36)], w=15, taper=(.05, .1)), pen([(x + 82, -98), (x + 62, -46), (x + 34, 18), (x + 6, 56)], w=15, taper=(.05, .15))]), INK)
    return out + dot(x + 3, -104, 9.5, BLUE) + dot(x + 84, -108, 9.5, CORAL), 118


# ---- motion
def swing_m(x):
    """M: a swing that dies out; the last dot has come to rest."""
    t = np.linspace(0, 1, 90)
    first = pen([(x - 2, -6), (x + 14, -90), (x + 34, -186), (x + 50, -120), (x + 68, -34), (x + 86, -96), (x + 104, -152), (x + 116, -96), (x + 126, -10)], w=16, taper=(.06, 0))
    rest = [(x + 126 + 54 * u, -10 - 40 * math.exp(-2.6 * u) * math.sin(TAU * 1.5 * u)) for u in t]
    return path(first, INK) + thin(rest, BLUE, 5) + dot(rest[-1][0], rest[-1][1], 9, CORAL) + dot(x + 34, -192, 9, GOLD), 198


def spots(x, y):
    """A pattern that makes itself: spots at even distance."""
    out = ""
    for r in range(-2, 3):
        for c in range(-2, 3):
            px, py = 17 * c + (8.5 if r % 2 else 0), 14.7 * r
            if math.hypot(px, py) < 33:
                out += dot(x + px, y + py, 5.4, LILAC if (r + c) % 3 else CORAL)
    return out


def settle(x, y):
    """Control: a path that turns into its goal."""
    a = np.linspace(0, 2.6 * TAU, 120)
    p = [(x + 33 * math.exp(-.13 * t) * math.cos(t - 2.2), y + 33 * math.exp(-.13 * t) * math.sin(t - 2.2)) for t in a]
    return thin(p, BLUE, 3.6) + dot(*p[0], 5, GOLD) + dot(x, y, 6, CORAL)


def bounce_i(x):
    """i: its dot is a ball in flight."""
    f = [(x - 22 + 1.0 * u, -138 - 48 * (1 - ((u - 41) / 41) ** 2)) for u in range(0, 42, 7)]
    return strokes("i", x) + "".join(dot(*p, 2.6 + .3 * k, SOFT) for k, p in enumerate(f[:-1])) + dot(x + 19, -186, 10, CORAL) + thin([(x + 19, -170), (x + 19, -132)], CORAL, 3) + arrow((x + 19, -128), math.pi / 2, CORAL), 46


# ---- shapes
def euler_s(x):
    """S: the Euler spiral, whose bend grows with every step, in both directions."""
    s = np.linspace(-2.3, 2.3, 1100)
    h = s[1] - s[0]
    u, v = np.cumsum(np.cos(math.pi * s ** 2 / 2)) * h, np.cumsum(np.sin(math.pi * s ** 2 / 2)) * h
    u, v = u - u[len(s) // 2], v - v[len(s) // 2]
    a, k = math.radians(58), 92
    q = np.c_[x + 62 + k * (u * math.cos(a) - v * math.sin(a)), -94 + k * (u * math.sin(a) + v * math.cos(a))]
    return path(pen(q[::10], w=12, r=2.8), INK) + dot(*q[0], 7, CORAL) + dot(*q[-1], 7, GOLD), 138


def trefoil(x, y):
    """A trefoil knot, over and under in turn."""
    p = np.array([(x + 9.6 * (math.sin(t) + 2 * math.sin(2 * t)), y + 3 - 9.6 * (math.cos(t) - 2 * math.cos(2 * t))) for t in np.linspace(0, TAU, 361)[:-1]])
    out = thin(np.vstack([p, p[:1]])[::3], LILAC, 6)
    for k in range(3):  # the three stretches that lie on top
        top = p[[i % 360 for i in range(120 * k + 72, 120 * k + 109)]]
        out += thin(top[4:-4], MIST, 11, ' style="stroke-linecap:butt"') + thin(top, (CORAL, GOLD, BLUE)[k], 6)
    return out


# ---- numbers
def scatter_n(x):
    """N: measured points and the line through them."""
    rng = np.random.default_rng(4)
    t = np.linspace(.12, .88, 9)
    side = np.array([1, -1, 1, 1, -1, 1, -1, -1, 1]) * rng.uniform(12, 22, 9)
    out = path(unary_union([pen([(x + 22, -186), (x + 12, -90), (x + 4, 0)], w=15), pen([(x + 128, -196), (x + 116, -90), (x + 108, 0)], w=15)]), INK) + thin([(x + 22, -186), (x + 108, -4)], CORAL, 6)
    return out + "".join(dot(x + 22 + 86 * u + s * .9, -186 + 182 * u - s * .42, 6.2, BLUE) for u, s in zip(t, side)), 150


def bells_m(x):
    """m: its two arches stand over the counts they describe."""
    g = (24, 52, 74, 60, 30, 48, 76, 68, 40, 16)
    out = "".join(f'<rect x="{x + 1 + 10 * k}" y="{-v}" width="9" height="{v}" fill="{LILAC}" opacity=".5"/>' for k, v in enumerate(g))
    return out + strokes("m", x), 120


def network_b(x):
    body, wall = ring([(x + 50, -48, 43)])
    return path(body, PALE) + network(x + 50, -49, BLUE, PALE) + path(unary_union([wall, pen([(x + 26, -208), (x + 14, -110), (x + 7, -8)], w=15, taper=(.05, 0))]), INK), 104


# ---- your own model
def cap_m(x):
    q = [pen([(x + 4, 2), (x + 20, -80), (x + 36, -186)], w=14, taper=(.1, 0)), pen([(x + 36, -186), (x + 56, -110), (x + 74, -44), (x + 100, -112), (x + 130, -190)], w=15), pen([(x + 130, -190), (x + 126, -100), (x + 130, -14), (x + 154, -16)], w=15, taper=(0, .12))]
    return path(unary_union(q), INK), 164


def loop(x, y):
    """Two quantities that act on each other."""
    out = ""
    for s in (0, math.pi):
        a = [(x + 25 * math.cos(s + t), y + 25 * math.sin(s + t)) for t in np.linspace(.5, 2.5, 14)]
        out += thin(a, INK, 3.6) + arrow(a[-1], s + 2.5 + math.pi / 2 - .1, INK, 9, 3.4)
    return out + dot(x + 25, y, 9, CORAL) + dot(x - 25, y, 9, BLUE)


def slope_d(x):
    """d: a derivative; the straight line touches the curve in one point."""
    body, wall = ring([(x + 47, -48, 43)])
    curve = [(x + 47 + u, -22 - .034 * (u + 12) ** 2) for u in range(-36, 27, 3)]
    out = path(body, SAP) + thin(curve, GREEN, 4) + thin([(x + 47 + u, -34.2 - 1.29 * (u - 7) ) for u in (-14, 30)], CORAL, 3.8) + dot(x + 54, -34.3, 6, CORAL)
    return out + path(unary_union([wall, pen([(x + 108, -208), (x + 96, -110), (x + 88, -30), (x + 102, -8), (x + 122, -22)], w=15, taper=(.05, .12))]), INK), 126


def slider_l(x):
    """l: a slider, the way a value is changed in the lab."""
    return strokes("l", x) + dot(x + 13.5, -146, 15, "#fcfdfe", f' stroke="{BLUE}" stroke-width="7"') + "".join(thin([(x + 34 - 5 * k, -182 + 34 * k), (x + 46 - 5 * k, -182 + 34 * k)], SOFT, 3) for k in range(5)), 50


# ---- differential equations
def flow_o(x):
    """O: a field of arrows, dx/dt = y, dy/dt = -x - y/3, and one path that follows it."""
    cx, cy, R = x + 92, -96, 88
    body, wall = ring([(cx, cy, R)], w=12, r=4)
    out = path(body, PALE) + path(wall, INK)
    f = lambda a, b: (b, -a - .33 * b)
    for u in np.arange(-66, 67, 22):
        for v in np.arange(-66, 67, 22):
            if math.hypot(u, v) < 72:
                g = f(u, v)
                k = math.hypot(*g) or 1
                a, b = 6.5 * g[0] / k, -6.5 * g[1] / k
                out += thin([(cx + u - a, cy - v - b), (cx + u + a, cy - v + b)], SOFT, 2.2)
    q, p = (-20, 66), []
    for _ in range(900):
        p.append((cx + q[0], cy - q[1]))
        g = f(*q)
        q = (q[0] + .012 * g[0], q[1] + .012 * g[1])
    return out + thin(p[::8], CORAL, 5) + dot(*p[0], 7, GOLD) + dot(*p[-1], 6, CORAL), 196


def solution_d(x):
    """D: two axes and the bow of the letter, with a solution that settles between them."""
    out = path(unary_union([pen([(x + 26, -194), (x + 16, -100), (x + 8, -4)], w=16), pen([(x - 4, -184), (x + 50, -200), (x + 118, -160), (x + 134, -92), (x + 92, -22), (x + 8, -2)], w=17, taper=(.06, .05))]), INK)
    c = [(x + 24 + u, -20 - 98 * (1 - math.exp(-u / 24)) - 34 * math.exp(-u / 22) * math.sin(u / 9)) for u in range(0, 92, 3)]
    return out + thin(c, BLUE, 5) + dot(*c[0], 6.5, GOLD), 158


def steps_e(x):
    """E: every arm is a solution taken step by step."""
    out = path(pen([(x + 34, -190), (x + 18, -140), (x + 10, -92), (x + 14, -30), (x + 28, -6)], w=16, taper=(.05, .05)), INK)
    for q, c in (([(34, -190), (56, -200), (80, -201), (108, -190)], CORAL), ([(12, -98), (36, -106), (60, -107), (86, -98)], GOLD), ([(28, -6), (56, 0), (84, -2), (114, -18)], BLUE)):
        q = [(x + a, b) for a, b in q]
        out += path(pen(q, w=11, taper=(0, .1)), INK) + "".join(dot(*p, 8, c) for p in q[1:])
    return out, 128


# ---- agents
def person_a(x):
    """A: one agent, with a head, two legs and an arm that reaches for its neighbours."""
    out = path(unary_union([pen([(x + 78, -152), (x + 56, -90), (x + 30, -28), (x - 2, 2)], w=15, taper=(0, .15)), pen([(x + 78, -152), (x + 92, -80), (x + 106, -22), (x + 126, -6)], w=16, taper=(0, .12)), pen([(x + 14, -56), (x + 60, -66), (x + 122, -72)], w=12, taper=(.2, .2))]), INK)
    return out + dot(x + 80, -186, 19, CORAL), 136


def g_with(inside, fill):
    def draw(x):
        body, edge = ring([(x + 45, -48, 44)], w=7, r=4.4)
        tail = pen([(x + 94, -96), (x + 86, -30), (x + 78, 28), (x + 54, 56), (x + 26, 46), (x + 40, 20), (x + 86, -4), (x + 118, -22)], w=14, taper=(0, .14))
        return path(body, fill) + inside(x + 45, -48) + path(unary_union([edge, tail]), INK), 122
    return draw


def town(x, y):
    """Neighbours on a grid, after they have sorted themselves."""
    rows = ("bb.", "bbby", "bbyyy", ".byyy", "byy")
    out = ""
    for j, row in enumerate(rows):
        for i, k in enumerate(row):
            if k != ".":
                out += f'<rect x="{x - 12.5 * len(row) / 2 + 12.5 * i:.1f}" y="{y - 31 + 12.5 * j:.1f}" width="10.5" height="10.5" rx="2.5" fill="{BLUE if k == "b" else GOLD}"/>'
    return out


def trail_s(x):
    """s: many small ones on the same way."""
    q = smooth([(x + 58, -82), (x + 40, -98), (x + 14, -84), (x + 18, -60), (x + 44, -42), (x + 48, -16), (x + 26, -1), (x - 2, -14)], 30)
    d_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]
    at = np.linspace(0, d_[-1], 13)
    return "".join(dot(np.interp(a, d_, q[:, 0]), np.interp(a, d_, q[:, 1]), 7.2, (CORAL if k == 0 else INK)) for k, a in enumerate(at)), 72


# ---- optimisation
def landscape_o(x):
    """O: a landscape seen from above, and the steps of a search to its lowest point."""
    cx, cy = x + 92, -96
    body, wall = ring([(cx, cy, 88)], w=12, r=4)
    out, a = path(body, SAND) + path(wall, INK), math.radians(-32)
    ox, oy = cx + 14, cy + 12
    for k, w in ((1, 3), (.74, 3), (.5, 3), (.27, 3)):
        out += thin([(ox - 10 * k + 66 * k * math.cos(t) * math.cos(a) - 42 * k * math.sin(t) * math.sin(a), oy - 9 * k + 66 * k * math.cos(t) * math.sin(a) + 42 * k * math.sin(t) * math.cos(a)) for t in np.linspace(0, TAU, 60)], GOLD, w)
    s_ = [(cx - 54, cy - 36), (cx - 24, cy + 32), (cx + 2, cy - 14), (cx + 8, cy + 24), (ox, oy)]
    return out + thin(s_, CORAL, 4) + "".join(dot(*p, 5, CORAL) for p in s_[:-1]) + dot(*s_[-1], 9, CORAL), 196


def parabola(x, y):
    """The lowest point of a curve."""
    c = [(x + u, y + 18 - .058 * u * u) for u in range(-28, 29, 4)]
    return thin(c, BLUE, 4) + dot(x, y + 18, 7, CORAL) + thin([(x - 15, y + 18), (x + 15, y + 18)], SOFT, 2.4)


def p_with(inside, fill):
    def draw(x):
        out, _ = bowl(inside, fill=fill)(x + 10)
        return out + path(pen([(x + 14, -100), (x + 7, -30), (x - 2, 60)], w=15), INK), 112
    return draw


def feasible(x, y):
    """The region that the limits allow; the best plan sits in a corner."""
    q = [(-24, 22), (-24, -10), (-6, -26), (18, -14), (25, 10), (12, 24)]
    return f'<path d="M{"L".join(f"{x + a:.1f} {y + b:.1f}" for a, b in q)}Z" fill="{LIFE}" fill-opacity=".45" stroke="{GREEN}" stroke-width="3.4" stroke-linejoin="round"/>' + thin([(x - 2, y - 33), (x + 33, y - 3)], CORAL, 3) + dot(x + 18, y - 14, 6.5, CORAL)


def target(x, y):
    return "".join(dot(x, y, r, c) for r, c in ((28, CORAL), (19, "#fff"), (10, CORAL)))


# ---- chance
def dice_c(x):
    """C: it holds a die."""
    out = path(pen([(x + 122, -162), (x + 104, -190), (x + 66, -194), (x + 26, -150), (x + 12, -88), (x + 30, -30), (x + 76, -10), (x + 128, -38)], w=17, taper=(.05, .1)), INK)
    cx, cy, a = x + 82, -100, .28
    T = lambda u, v: (cx + u * math.cos(a) - v * math.sin(a), cy + u * math.sin(a) + v * math.cos(a))
    die = Polygon([T(-20, -20), T(20, -20), T(20, 20), T(-20, 20)]).buffer(9, 12)
    return out + path(die, CORAL) + "".join(dot(*T(u, v), 5, "#fff") for u, v in ((0, 0), (-14, -14), (14, -14), (-14, 14), (14, 14))), 140


def walks(x, y):
    """Four random walks from one start."""
    out = ""
    for seed, c in ((3, BLUE), (8, CORAL), (12, GOLD), (21, LILAC)):
        w = np.clip(np.cumsum(np.r_[0, np.random.default_rng(seed).normal(0, 5.2, 11)]), -26, 26)
        w = w * np.sqrt(np.clip(1 - (np.linspace(-29, 29, 12) / 36) ** 2, .1, 1))
        out += thin([(x - 29 + 5.27 * k, y + v) for k, v in enumerate(w)], c, 3)
    return out + dot(x - 29, y, 5, INK)


# ---- patterns
def waves_p(x):
    """P: the bowl is a wave that spreads in rings."""
    cx, cy = x + 82, -142
    body, wall = ring([(cx, cy, 52)], w=10, r=4)
    out = path(body, MIST) + "".join(f'<circle cx="{cx - 8}" cy="{cy + 6}" r="{r}" fill="none" stroke="{c}" stroke-width="6"/>' for r, c in ((9, CORAL), (21, LILAC), (33, LILAC)))
    return out + path(unary_union([wall, pen([(x + 40, -202), (x + 26, -110), (x + 16, 2)], w=16)]), INK), 122


def honeycomb(x, y):
    out = ""
    for r in range(-2, 3):
        for c in range(-2, 3):
            px, py = 19 * c + (9.5 if r % 2 else 0), 16.5 * r
            if math.hypot(px, py) < 27:
                h = Polygon([(x + px + 9.4 * math.cos(TAU * k / 6 + math.pi / 6), y + py + 9.4 * math.sin(TAU * k / 6 + math.pi / 6)) for k in range(6)])
                out += path(h, (GOLD, "#e3a93f", "#d99a2b")[(r + 2 * c) % 3])
    return out


def striped_s(x):
    """s: stripes at even distance, as on a skin."""
    out = strokes("s", x)
    q = smooth([(x + 58, -80), (x + 40, -97), (x + 15, -84), (x + 18, -62), (x + 44, -44), (x + 48, -18), (x + 26, -2), (x - 2, -16)], 20)
    t = np.gradient(q, axis=0)
    t /= np.linalg.norm(t, axis=1)[:, None]
    return out + "".join(thin([(q[k][0] - 6 * -t[k][1], q[k][1] - 6 * t[k][0]), (q[k][0] + 6 * -t[k][1], q[k][1] + 6 * t[k][0])], GOLD, 4.4) for k in range(12, len(q) - 8, 11)), 72


# ---- learning
def loss_l(x):
    """L: the error of a model that learns; every dot is one round."""
    f = lambda u: -204 * math.exp(-u / 21) - 6
    out = path(pen([(x + 14 + u, f(u)) for u in (0, 3, 7, 12, 18, 26, 36, 50, 70, 96, 128)], w=15), INK)
    return out + "".join(dot(x + 14 + u + 9, f(u) - 9, 6, CORAL if u < 80 else LIFE) for u in (8, 18, 32, 54, 84, 112)), 146


def classes(x, y):
    """Two groups and the border a model has drawn between them."""
    a = [(-24, -8), (-14, -22), (-20, 10), (-6, -6), (4, -26)]
    b = [(22, 4), (12, 20), (24, -12), (-4, 26), (8, 6)]
    return thin([(x - 26 + 6 * k, y + 27 - 6.4 * k + 7 * math.sin(k)) for k in range(9)], INK, 3) + "".join(dot(x + u, y + v, 5, BLUE) for u, v in a) + "".join(dot(x + u, y + v, 5, CORAL) for u, v in b)


# ---- soil
def worm_s(x):
    """S: an earthworm, whose tunnels let the rain in."""
    q = smooth([(x + 104, -164), (x + 76, -196), (x + 32, -184), (x + 26, -142), (x + 62, -110), (x + 98, -76), (x + 92, -24), (x + 46, -4), (x + 6, -28)], 30)
    t = np.gradient(q, axis=0)
    t /= np.linalg.norm(t, axis=1)[:, None]
    out = path(pen(q, w=23, taper=(.03, .08)), "#d98f7c")
    for k in range(10, len(q) - 8, 9):
        n = np.array([-t[k][1], t[k][0]])
        saddle = 44 < k < 72
        out += thin([q[k] - 8.5 * n, q[k] + 8.5 * n], CORAL if saddle else "#b86a58", 8 if saddle else 2.6)
    return out + dot(q[0][0] + 1, q[0][1] - 5, 3, INK), 122


def ground(x, y):
    """Three layers of ground, and rain on its way down."""
    R, out = 34, dot(x, y, 34, "#e9d3a6")
    for h, c in ((-9, "#d2a873"), (12, "#b07f56")):
        a = math.asin(h / R)
        out += path(Polygon([(x + R * math.cos(t), y + R * math.sin(t)) for t in np.linspace(a, math.pi - a, 40)]), c)
    drop = lambda u, v, r: path(Polygon([(x + u + r * math.cos(t) * (1 - .45 * (math.sin(t) < 0) * -math.sin(t)), y + v + r * math.sin(t) * (1 if math.sin(t) > 0 else 1.7)) for t in np.linspace(0, TAU, 40)]), BLUE)
    return out + drop(-12, -14, 6) + drop(9, 0, 6) + drop(-3, 19, 6)


def sprout_i(x):
    """i: a seedling; its dot is the first pair of leaves."""
    return path(pen([(x + 14, -112), (x + 9, -56), (x + 13, -4)], w=14), GREEN) + leaf(x + 15, -108, -52, 56, LIFE) + leaf(x + 13, -108, -132, 50, GREEN), 56


def root_l(x):
    """l: a root that goes down and branches."""
    out = path(pen([(x + 20, -206), (x + 12, -120), (x + 13, -10), (x + 7, 60)], w=15, taper=(0, .45)), INK)
    for a, b, c in (((12, -8), (28, 6), (44, 14)), ((12, 6), (-4, 18), (-18, 24)), ((10, 22), (22, 38), (32, 58))):
        out += path(pen([(x + u, v) for u, v in (a, b, c)], w=7, taper=(0, .5)), INK) + dot(x + c[0], c[1], 4.2, GOLD)
    return out, 70


# ---- paradise
def endless(x, y):
    """The sign for endless."""
    p = [(x + 27 * math.cos(t) / (1 + math.sin(t) ** 2), y + 33 * math.sin(t) * math.cos(t) / (1 + math.sin(t) ** 2) * 1.25) for t in np.linspace(0, TAU, 90)]
    return thin(p, LILAC, 6)


def dust(x, y):
    """Cantor's set, four steps."""
    out, P = "", [(0, 1)]
    for k, c in enumerate((BLUE, GREEN, GOLD, CORAL)):
        w = 54 if k in (1, 2) else 44
        out += "".join(f'<rect x="{x - w / 2 + w * a:.1f}" y="{y - 24 + 13 * k:.1f}" width="{max(1.5, w * (b - a)):.1f}" height="7" rx="1" fill="{c}"/>' for a, b in P)
        P = [q for a, b in P for q in ((a, a + (b - a) / 3), (b - (b - a) / 3, b))]
    return out


def caught_p(x):
    """P: a post, and a loop that cannot come off."""
    out = path(pen([(x + 34, -200), (x + 24, -110), (x + 14, 2)], w=18), INK)
    q = smooth([(x + 8, -168), (x + 60, -198), (x + 122, -164), (x + 112, -104), (x + 52, -86), (x + 6, -106)], 26)
    return out + path(pen(q, w=12, taper=(0, 0)), CORAL) + thin([(x + 31, -178), (x + 29.5, -160)], INK, 17, ' style="stroke-linecap:butt"') + dot(*q[-1], 6, CORAL) + dot(*q[0], 6, CORAL) + thin([(x + 8, -168), (x + 0, -138), (x + 6, -106)], CORAL, 11), 136


# ---- limits
def line_l(x):
    """L: its foot is the line a creature lives on; a ring from the plane passes through, and only two pieces of it can be seen."""
    c, foot = (x + 88, -34), -6
    out = path(pen([(x + 34, -204), (x + 22, -120), (x + 12, -40), (x + 12, foot), (x + 60, foot), (x + 150, foot)], w=15), INK)
    out = thin([(c[0] + 40 * math.cos(t), c[1] + 40 * math.sin(t)) for t in np.linspace(0, TAU, 60)], LILAC, 9) + out
    d = math.sqrt(40 ** 2 - (foot - c[1]) ** 2)
    return out + "".join(thin([(c[0] + s * d - 8, foot), (c[0] + s * d + 8, foot)], CORAL, 15) for s in (-1, 1)), 160


def boxed_i(x):
    """i: its dot is a frame in a frame in a frame."""
    out = strokes("i", x)
    for k, c in enumerate((BLUE, GREEN, GOLD)):
        r = 21 - 7 * k
        out += thin([(x + 21 + a * r, -136 + b * r) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))], c, 3.6)
    return out + dot(x + 21, -136, 3, CORAL), 52


def self_t(x):
    """t: its bar comes round and points at itself."""
    out = strokes("t", x)
    q = smooth([(x + 60, -116), (x + 92, -128), (x + 88, -164), (x + 56, -166), (x + 48, -140)], 16)
    return out + thin(q, CORAL, 5) + arrow(q[-1], 1.75, CORAL, 11, 5), 70


e, i_, m, n, r_, s, t_, u_ = (plain(ch) for ch in "eimnrstu")
turning = with_tail(lambda x, y: cycle(x, y, 46, LIFE, SAP, (GOLD, CORAL, LILAC, BLUE, CORAL), GREEN))
LABS = {
    "plants": ("Plants", [sun_plant, shoot, bowl(seeds, wall=GREEN, fill=SAND, tail=True), n, leafy_t, s]),
    "metabolism": ("Metabolism", [chain_m, e, t_, turning, enzyme_b, bowl(sugar, fill=SAND), plain("l"), plain("i", CORAL), s, m]),
    "cells": ("Cells", [membrane_c, e, helix_l, message_l, s]),
    "populations": ("Evolution", [tree_e, climb_v, bowl(hunters), plain("l"), u_, leafy_t, plain("i", CORAL), bowl(contacts, fill=BLUSH), n]),
    "motion": ("Motion", [swing_m, bowl(settle), t_, bounce_i, bowl(spots, fill=MIST, wall=LILAC), n]),
    "maths": ("Shapes", [euler_s, plain("h"), with_tail(lambda x, y: torus(x, y - 2, LILAC, MIST, CORAL, R=30, r=17)), p_with(trefoil, MIST), e, s]),
    "soil": ("Soil", [worm_s, bowl(ground, fill=SAND), sprout_i, root_l]),
    "paradise": ("Paradise", [caught_p, bowl(endless, fill="#f3edfb", tail=True), r_, bowl(dust, fill="#fff", tail=True), slope_d, plain("i", GOLD), s, e]),
    "limits": ("Limits", [line_l, boxed_i, m, plain("i", GOLD), self_t, s]),
    "society": ("Society", [big_s, bowl(circle_vote, fill="#fff"), plain("c"), plain("i", CORAL), e, t_, camps_y]),
    "ode": ("ODE", [flow_o, solution_d, steps_e]),
    "agents": ("Agents", [person_a, g_with(town, "#fff"), e, n, t_, trail_s]),
    "optimization": ("Optimization", [landscape_o, p_with(parabola, PALE), t_, plain("i", CORAL), m, plain("i", GOLD), plain("z"), bowl(feasible, fill=SAP, tail=True), t_, plain("i", CORAL), bowl(target, fill="#fff"), n]),
    "chance": ("Chance", [dice_c, plain("h"), bowl(walks, tail=True, fill=PALE), n, plain("c"), e]),
    "patterns": ("Patterns", [waves_p, bowl(honeycomb, fill=SAND, tail=True), t_, t_, e, r_, n, striped_s]),
    "learning": ("Learning", [loss_l, e, bowl(lambda x, y: network(x, y, BLUE, PALE), tail=True), r_, n, plain("i", CORAL), n, g_with(classes, SAND)]),
    "numbers": ("Numbers", [scatter_n, u_, bells_m, network_b, e, r_, s]),
    "own": ("Model", [cap_m, bowl(loop, fill=SAND), slope_d, e, slider_l]),
}
BOX = (-262, 334)  # the same height for every word, so that they line up


def write(parts):
    x, out = 0, ""
    for f in parts:
        body, step = f(x)
        out, x = out + body, x + step
    return out, x


if __name__ == "__main__":
    to = Path(sys.argv[1]) / "site/assets/brand/labs"
    to.mkdir(parents=True, exist_ok=True)
    for key, (name, parts) in LABS.items():
        body, w = write(parts)
        (to / f"{key}.svg").write_text(svg(body, (-30, BOX[0], w + 44, BOX[1]), name))
        print(key, w + 44)
