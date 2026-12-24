"""The big picture of FokoLab: one landscape in which every lab is a place.

    python3 tools/bigmap.py path/of/the/platform/repository     # writes app/map.svg there

A visitor clicks a place and the page zooms in on it (app/map.js). data-box is the part of the picture to zoom to,
data-at the point through which a trail passes. The dotted trail is the way a modelling project goes:
something alive, its rules, the best choice, measured numbers, the next question.
Computed, not sketched: the sunflower (golden angle), the Lorenz cloud, the seeds of the dandelion (random walks), the fern.
"""
import math
import random
import re
import sys
from pathlib import Path

from ink import BLUE, GREEN, INK, OCHRE, RED, SOFT, TEAL, VIOLET, YEL, Ink

W, H = 2340, 1350
DX, DY = 340, 200  # the landscape to the right of the plant is drawn in its own frame and shifted by this much
LEAF, WATER, SOIL, LILAC, BLUSH, SAND = "#dcebe4", "#d3e5f2", "#f3ead9", "#f1e6f2", "#f6ddd2", "#f7ecd0"
TAU = 2 * math.pi


class Art(Ink):
    def raw(self, s):
        self.b.append(s)

    def seg(self, pts, c=INK, w=3, **k):
        self.path(pts, c, w, wob=k.pop("wob", .5), **k)

    def poly(self, pts, c, w, fill):
        """Straight edges with a slight tremble: walls, roofs, boards."""
        p = [(x + self.r.uniform(-.8, .8), y + self.r.uniform(-.8, .8)) for x, y in pts]
        self.raw(f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in p)}Z" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>')

    def person(self, x, y, c, s=1.0):
        """A little person whose feet stand on (x, y)."""
        self.seg([(x - 6 * s, y), (x, y - 15 * s), (x + 6 * s, y)], c, 3 * s)
        self.seg([(x, y - 15 * s), (x, y - 30 * s)], c, 5 * s)
        self.seg([(x - 9 * s, y - 20 * s), (x, y - 28 * s), (x + 9 * s, y - 20 * s)], c, 2.6 * s)
        self.dot(x, y - 38 * s, 6 * s, c)


def tomato(i, x, y, r):
    i.ring(x, y, r, c=RED, w=3, fill="#e58a63", n=9, wob=.6)
    for a in (-2.4, -1.57, -.75):
        i.seg([(x, y - r + 2), (x + r * .7 * math.cos(a), y - r + 2 + r * .45 * math.sin(a))], GREEN, 3)


def plants(i):
    i.raw(f'<g transform="translate({PX} {PY}) scale(1.2)">')
    i.path([(0, 0), (9, -130), (-6, -280), (6, -430), (2, -540)], GREEN, 11)
    for h, ang, L in ((96, -.28, 150), (120, math.pi + .3, 190), (214, -.5, 160), (240, math.pi + .46, 182), (330, -.62, 160), (352, math.pi + .62, 154), (430, -.9, 126), (446, math.pi + .95, 120), (528, -1.35, 100)):
        i.leaf(2, -h, ang, L)
    for a, b, r in ((58, 170, 27), (-62, 186, 25), (66, 292, 22), (-52, 300, 20), (40, 392, 15)):
        i.seg([(0, -b - 30), (a * .6, -b - 34), (a, -b - r + 2)], GREEN, 4)
        tomato(i, a, -b, r)
    for a, b in ((104, -318), (118, -306), (92, -300), (128, -326)):  # pores on a leaf
        i.ring(a, b, 5, 3.4, GREEN, 1.8, "#fff", 8, wob=.1)
    i.ring(-104, -282, 9, 8, INK, 2, "#e2553a", 9, wob=.2)  # a ladybird
    i.seg([(-104, -290), (-104, -274)], INK, 1.6, wob=.1)
    for a, b in ((-4, -2), (4, -2), (-4, 4), (4, 4)):
        i.dot(-104 + a, -282 + b, 1.5, INK)
    i.raw("</g>")
    life(i)


PX, PY = 322, 1030  # where the plant leaves the ground
CELL, MILL = (652, 634, 106), (652, 896, 106)  # the two magnified views beside the leaf


def roots(i):
    """Roots, and the water that rises in them."""
    for pts in ([(0, 0), (6, 70), (-6, 150), (8, 290)], [(0, 24), (-60, 70), (-120, 96), (-176, 150)], [(2, 40), (70, 84), (120, 112), (156, 160)], [(-2, 110), (-46, 156), (-70, 250)], [(3, 120), (48, 176), (84, 262)], [(-60, 70), (-92, 128), (-104, 200)], [(70, 84), (98, 138), (112, 216)]):
        i.path([(PX + a, PY + b) for a, b in pts], OCHRE, 7)
        i.path([(PX + a, PY + b) for a, b in pts][::-1], BLUE, 2.4, dash="7 10", wob=.2)


def ground(i):
    """The Soil lab: roots, water on its way up, bacteria, three pits after the same rain, and summer on its way down."""
    roots(i)
    i.path([(PX + 1, PY + 4), (PX + 10, PY - 150), (PX - 4, PY - 330)], WATER, 3, dash="7 10", wob=.2)
    for a, b in ((-150, 262), (-116, 226), (128, 262), (170, 186), (-16, 312)):  # water waiting between the grains
        drop(i, PX + a, PY + b, 7)
    # two kinds of bacteria, each living beside the other
    x, y = 590, 1206
    i.path([(PX + 156, PY + 160), (522, 1160)], OCHRE, 3, dash="2 9")
    i.path([(PX + 156, PY + 166), (520, 1244)], OCHRE, 3, dash="2 9")
    lens(i, x, y, 84, "#f9eee0", OCHRE)
    r = random.Random(4)
    for k, (a, b, t) in enumerate(((-40, -34, .4), (-10, -52, -.3), (-52, 4, 1.2), (-18, -14, .9), (-34, 38, -.5), (34, -30, 1.3), (48, 6, .2), (14, 18, -.8), (36, 42, .6), (0, 54, .1))):
        c, f = ((RED, "#eda27f") if k < 5 else (TEAL, "#a5ded3"))
        u, v = 13 * math.cos(t), 13 * math.sin(t)
        i.path([(x + a - u, y + b - v), (x + a, y + b), (x + a + u, y + b + v)], c, 15, wob=.2)
        i.path([(x + a - u, y + b - v), (x + a, y + b), (x + a + u, y + b + v)], f, 9.5, wob=0)
        if k in (1, 5, 8):  # a tail to swim with
            i.path([(x + a + u, y + b + v), (x + a + 1.7 * u + 4, y + b + 1.7 * v + 5), (x + a + 2.3 * u, y + b + 2.3 * v)], c, 1.8, wob=.4)
    for a, b, c, d in ((-30, -10, 34, 12), (-14, 26, 38, -14), (-46, -24, 24, 40)):  # what one kind throws away feeds the other
        run(i, [(x + a, y + b), (x + (a + c) / 2 + 6, y + (b + d) / 2 - 10), (x + c, y + d)], 5 + a % 3, spark(OCHRE, 4), 1)
    for _ in range(12):
        i.dot(x + r.uniform(-14, 20), y + r.uniform(-30, 34), 2.6, OCHRE)
    # the same rain on sand, loam and clay: depths from the model (60 mm in two hours, a fifth of the pores full)
    for k, (deep, off, fill, grain, step) in enumerate(((180, 0, "#f1dfae", 4.2, 15), (71, 35, "#c9a77c", 2.6, 10.5), (36, 49, "#c98d72", 1.4, 7))):
        x0, x1, y0, y1 = 742 + 96 * k, 826 + 96 * k, 1032, 1290
        i.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], OCHRE, 3, fill)
        i.raw(f'<rect x="{x0 + 1.5}" y="{y0}" width="{x1 - x0 - 3}" height="{deep * 1.12:.0f}" fill="{BLUE}" opacity=".5"/>')
        i.raw('<path d="%s" stroke="#5d4a33" stroke-opacity=".4" stroke-width="%.1f" stroke-linecap="round"/>' % ("".join(f"M{x0 + 8 + a * step + (b % 2) * step / 2:.1f} {y0 + 9 + b * step:.1f}h0" for b in range(int((y1 - y0 - 10) / step)) for a in range(int((x1 - x0 - 12) / step))), 2 * grain))
        if off:
            i.raw(f'<rect x="{x0}" y="{y0 - off * .34:.0f}" width="{x1 - x0}" height="{off * .34:.0f}" rx="3" fill="{BLUE}" opacity=".75"/>')
        for a, b in ((14, -46), (38, -62), (62, -44), (26, -84), (54, -92)):
            i.seg([(x0 + a, y0 + b), (x0 + a - 4, y0 + b + 14)], BLUE, 2.6, wob=.2)
        for a in (20, 48, 70):
            run(i, [(x0 + a + 14, y0 - 130), (x0 + a + 6, y0 - 60), (x0 + a, y0 - 8)], 2.6 + a / 60, f'<path d="M2 -8L-2 8" stroke="{BLUE}" stroke-width="3" stroke-linecap="round"/>', 1)
        i.say((x0 + x1) / 2, 1322, ("sand", "loam", "clay")[k], INK, 28)
    # temperature against depth at six moments of a year, T = A exp(-z/d) sin(wt - z/d)
    x, d = 1158, 62
    i.seg([(x, 1040), (x, 1296)], SOFT, 2, dash="3 7")
    for k in range(6):
        i.path([(x + 78 * math.exp(-z / d) * math.sin(k * TAU / 6 + .5 - z / d), 1036 + z) for z in range(0, 253, 14)], (RED, OCHRE, "#e58a63", BLUE, TEAL, "#7fa6cf")[k], 3.4, wob=0)
    i.say(x, 1330, "summer, going down", INK, 28)
    under(i)


def drop(i, x, y, s):
    i.path([(x, y - 1.7 * s), (x + .8 * s, y - .2 * s), (x + .7 * s, y + .8 * s), (x, y + 1.1 * s), (x - .7 * s, y + .8 * s), (x - .8 * s, y - .2 * s)], BLUE, 2.2, WATER, True, wob=.1)


def paradise(i):
    """An island in the sky for pure mathematics: Cantor's dust, posts with a loop and the sign for endless."""
    i.raw('<g transform="translate(1340 206) scale(1.12)">')
    i.path([(-182, -30), (-120, -42), (0, -46), (124, -42), (184, -30), (140, 0), (84, 12), (46, 40), (6, 54), (-40, 34), (-92, 14), (-150, 0)], OCHRE, 3.4, "#ead9bb", True, wob=.8)
    i.path([(-182, -30), (-120, -43), (0, -48), (124, -43), (184, -30), (110, -16), (0, -20), (-110, -14)], GREEN, 3.4, "#cfe6da", True, wob=.6)
    for a, b in ((-70, 22), (30, 34), (92, 6)):
        i.path([(a, b), (a + 3, b + 18), (a - 2, b + 34)], GREEN, 2.4)
    P = [(0, 1)]
    for k in range(6):  # each floor is the floor below without the middle of every piece
        for a, b in P:
            i.raw(f'<rect x="{-166 + 162 * a:.2f}" y="{-60 - 20 * k}" width="{max(1.2, 162 * (b - a)):.2f}" height="13" fill="{(BLUE, TEAL, OCHRE, RED, VIOLET, INK)[k]}"/>')
        P = [q for a, b in P for q in ((a, a + (b - a) / 3), (b - (b - a) / 3, b))]
    for a in (62, 128):
        i.seg([(a, -36), (a, -104)], INK, 8)
        i.dot(a, -109, 8, OCHRE)
    i.path([(48, -64), (78, -52), (112, -86), (142, -78), (140, -62), (112, -54), (80, -88), (50, -82)], RED, 4.6, "none", True, wob=.2)
    i.person(24, -34, INK, .92)
    i.seg([(24, -60), (40, -76)], INK, 2.6)
    i.raw(f'<path d="M{"L".join(f"{96 + 40 * math.cos(t) / (1 + math.sin(t) ** 2):.1f} {-146 + 40 * math.sin(t) * math.cos(t) / (1 + math.sin(t) ** 2):.1f}" for t in (k * TAU / 80 for k in range(80)))}Z" fill="none" stroke="{VIOLET}" stroke-width="5"/>')
    run(i, [(96 + 40 * math.cos(t) / (1 + math.sin(t) ** 2), -146 + 40 * math.sin(t) * math.cos(t) / (1 + math.sin(t) ** 2)) for t in (k * TAU / 16 for k in range(17))], 12, spark(OCHRE, 6), 1, False)  # without end
    i.raw("</g>")
    i.raw(f'<g class="motto" font-family="Caveat, cursive" font-weight="700" fill="{SOFT}" font-size="31"><text x="1568" y="180">“No one shall expel us from the paradise</text><text x="1568" y="212">that Cantor has created.” <tspan fill="{INK}">David Hilbert</tspan></text></g>')


def limits(i):
    """Gödel's island: a map on an easel that shows the island, with the map on it, and so on."""
    def isle(depth):
        a = Art(9 + depth)
        a.path([(-104, 62), (-60, 52), (0, 50), (62, 52), (106, 62), (70, 84), (30, 96), (4, 118), (-34, 94), (-78, 82)], OCHRE, 3.4, "#ead9bb", True, wob=.6)
        a.path([(-104, 62), (-60, 52), (0, 50), (62, 52), (106, 62), (60, 71), (0, 69), (-60, 71)], GREEN, 3.4, "#cfe6da", True, wob=.5)
        for q in (-24, 58):
            a.seg([(17 + (q - 17) * .5, 28), (q, 62)], INK, 4)
        a.raw(f'<path d="M-52 -66L88 -68L89 32L-51 33Z" fill="#fcfdfe" stroke="{INK}" stroke-width="4.4" stroke-linejoin="round"/>')
        a.person(-72, 60, INK, .92)
        a.seg([(-72, 34), (-56, 18)], INK, 2.6)
        if depth:
            a.raw(f'<g transform="translate(18 -29) scale(.52)">{isle(depth - 1)}</g>')
        else:
            a.say(18, 12, "?", RED, 90)
        return "".join(a.b)
    i.raw(f'<g transform="translate(2150 130) scale(1.12)">{isle(3)}</g>')


def society(i):
    """An island with a round table: people of every colour, and nobody at the head."""
    a = Art(31)
    a.path([(-128, 62), (-70, 44), (0, 40), (72, 44), (130, 62), (84, 88), (36, 100), (2, 128), (-40, 98), (-92, 86)], OCHRE, 3.6, "#ead9bb", True, wob=.6)
    a.path([(-128, 62), (-70, 44), (0, 40), (72, 44), (130, 62), (72, 76), (0, 78), (-72, 76)], GREEN, 3.6, "#cfe6da", True, wob=.5)
    for x, y, c in ((-52, 34, BLUE), (-18, 26, RED), (18, 26, TEAL), (52, 34, OCHRE)):
        a.person(x, y, c, 1)
    a.seg([(0, 30), (0, 62)], INK, 6)
    a.ring(0, 24, 66, 19, OCHRE, 4, "#fdf6e6", n=20, wob=.5)
    a.say(0, 34, "?", RED, 32)
    for x, y, c in ((-94, 58, VIOLET), (94, 58, INK)):
        a.person(x, y, c, 1.05)
    i.raw(f'<g transform="translate(612 398) scale(1.02)">{"".join(a.b)}</g>')


def lens(i, x, y, r, fill, c):
    i.ring(x, y, r, c=c, w=6, fill=fill, n=16, wob=.8)


def cells(i):
    x, y, r = CELL
    lens(i, x, y, r, LILAC, VIOLET)
    for s in (-1, 1):
        i.ring(x - 26 + s * 34, y - 24, 45, c=VIOLET, w=3.4, fill="#e4cfe6")
    for s in (-1, 1):
        i.ring(x - 26 + s * 38, y - 24, 16, c=VIOLET, w=2.6, fill="#a566aa", n=8)
        for k in range(3):
            i.dot(x - 26 + s * (24 + 12 * k), y - 52 + 5 * (k % 2), 3, VIOLET)
    i.ring(x - 34, y + 60, 26, c=VIOLET, w=3, fill="#e4cfe6")
    i.ring(x - 34, y + 60, 9, c=VIOLET, w=2.4, fill="#a566aa", n=8)
    for s in (-1, 1):  # it becomes two, and the story starts again
        i.raw(f'<g class="runner"><g transform="translate({x - 34} {y + 60})"><g><circle r="25" fill="#e4cfe6" stroke="{VIOLET}" stroke-width="3"/><circle r="9" fill="#a566aa" stroke="{VIOLET}" stroke-width="2.4"/><animateTransform attributeName="transform" type="translate" values="0 0;0 0;{s * 27} 0;{s * 27} 0;0 0" keyTimes="0;.3;.6;.95;1" dur="9s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;1;0;1" keyTimes="0;.92;.97;1" dur="9s" repeatCount="indefinite"/></g></g></g>')
    X = [x + 62 + 13 * math.sin(k * .55) for k in range(19)]
    Z = [x + 62 - 13 * math.sin(k * .55) for k in range(19)]
    Y = [y - 66 + 8 * k for k in range(19)]
    for k in range(1, 19, 2):
        i.seg([(X[k], Y[k]), (Z[k], Y[k])], OCHRE, 2.4)
    i.path(list(zip(X, Y)), BLUE, 4, wob=.2)
    i.path(list(zip(Z, Y)), RED, 4, wob=.2)


def metabolism(i):
    x, y, r = MILL
    lens(i, x, y, r, SAND, OCHRE)
    for k in range(6):  # a cycle of molecules
        a, b = k * TAU / 6 + .25, (k + 1) * TAU / 6 - .22
        i.arrow([(x - 34 + 48 * math.cos(a + (b - a) * t), y - 26 + 48 * math.sin(a + (b - a) * t)) for t in (0, .33, .66, 1)], OCHRE, 3)
        i.dot(x - 34 + 48 * math.cos(a - .24), y - 26 + 48 * math.sin(a - .24), 7, (RED, BLUE, TEAL)[k % 3])
    ring = [(x - 34 + 48 * math.cos(k * TAU / 12), y - 26 + 48 * math.sin(k * TAU / 12)) for k in range(13)]
    run(i, ring, 9, SUGAR.replace("8.5", "7"), 3, False)  # sugar goes round and is handed on
    pts = [(x - 70 + 15 * k, y + 66 + (8 if k % 2 else -8)) for k in range(8)]
    i.path(pts, INK, 3.6, wob=.3)
    for q in pts:
        i.dot(*q, 5, INK)
    i.path([(x + 48, y + 24), (x + 88, y + 38), (x + 92, y + 72), (x + 58, y + 92), (x + 30, y + 84), (x + 46, y + 72), (x + 66, y + 64), (x + 42, y + 56), (x + 26, y + 42)], RED, 3.6, "#f0b79f", True, wob=.6)
    hexa = [(x + 56 + 22 * math.cos(k * TAU / 6), y - 44 + 22 * math.sin(k * TAU / 6)) for k in range(6)]
    i.poly(hexa, INK, 3, "#fff")
    i.dot(*hexa[0], 5, RED)
    run(i, [(x + 90, y - 70), (x + 56, y - 44), (x + 30, y - 36), (x + 13, y - 26)], 6, spark(RED, 5), 1)


def shapes(i):
    x, y, r = 520, 158, 92
    i.raw("<g>")
    i.path([(x + r * math.cos(a) * (1 if math.sin(a) < 0 else 1 - .28 * math.sin(a) ** 2), y + r * math.sin(a) * (1 if math.sin(a) < 0 else 1.16)) for a in (k * TAU / 20 for k in range(20))], INK, 3.4, "#e8eefb", True, wob=.5)
    for f in (-.62, -.2, .2, .62):  # meridians
        i.path([(x + f * r * math.cos(b) * (1 - (.22 if b > 0 else 0) * math.sin(b)), y + r * math.sin(b) * (1.16 if b > 0 else 1)) for b in (math.pi * (t / 10 - .5) for t in range(11))], (BLUE, VIOLET, RED, TEAL)[round((f + .62) / .41)], 3, wob=.3)
    for h in (-.5, 0, .5):
        i.path([(x + math.sqrt(1 - h * h) * r * (1 - .1 * max(0, h)) * u, y + h * r * 1.05 + 9 * (1 - u * u)) for u in (-1, -.5, 0, .5, 1)], SOFT, 2.2, wob=.2)
    for s in (-1, 1):
        i.seg([(x + s * 34, y + 98), (x + s * 15, y + 138)], INK, 2.4)
    i.poly([(x - 17, y + 138), (x + 17, y + 138), (x + 14, y + 164), (x - 14, y + 164)], OCHRE, 3, SAND)
    sway(i, "0 0;7 -9;0 -14;-7 -6;0 0", 18)
    i.raw("</g>")


def chance(i):
    x, y = 486, 590
    i.path([(x, y), (x + 5, y - 50), (x - 1, y - 104)], GREEN, 4)
    i.leaf(x, y - 4, -.35, 52)
    i.leaf(x, y - 4, math.pi + .35, 52)
    for k in range(13):
        a = k * TAU / 13
        i.seg([(x, y - 112), (x + 26 * math.cos(a), y - 112 + 26 * math.sin(a))], SOFT, 1.8)
        i.dot(x + 27 * math.cos(a), y - 112 + 27 * math.sin(a), 2.6, SOFT)
    rnd = random.Random(8)
    for k, c in enumerate((RED, OCHRE, BLUE, TEAL, VIOLET)):  # the same wind for all, a different way for each
        px, py, pts = x + 20, y - 128, []
        for _ in range(17):
            pts.append((px, py))
            px += 19.5 + rnd.gauss(0, 5)
            py += -11 + rnd.gauss(0, 19)
            py = min(max(262, py), 640 - .42 * px if px < 640 else 372)
        i.path(pts, c, 2.4, dash="1 8", wob=0)
        if k in (0, 2, 3):
            run(i, pts[::2], 15 + 3 * k, spark(c, 5), 1)
        ex, ey = pts[-1]
        for a in (-2.3, -1.95, -1.57, -1.2, -.85):
            i.seg([(ex, ey), (ex + 25 * math.cos(a), ey + 25 * math.sin(a))], c, 2.2)
        i.seg([(ex, ey), (ex, ey + 24)], c, 2.6)
        i.dot(ex, ey + 27, 4.4, c)


def motion(i):
    q, pts = [1.0, 1.0, 20.0], []
    for k in range(9000):
        d = 10 * (q[1] - q[0]), q[0] * (28 - q[2]) - q[1], q[0] * q[1] - 8 / 3 * q[2]
        q = [a + .003 * b for a, b in zip(q, d)]
        if k > 900 and k % 7 == 0:
            pts.append((1086 + q[0] * 6.4, 306 - q[2] * 5))
    i.raw('<path d="M%s" fill="none" stroke="%s" stroke-width="1.7" stroke-linejoin="round" opacity=".85"/>' % ("L".join(f"{a:.1f} {b:.1f}" for a, b in pts), BLUE))
    i.raw(f'<circle class="runner" r="7" fill="{RED}" stroke="#fff" stroke-width="2.4"><animateMotion dur="80s" repeatCount="indefinite" path="M{"L".join(f"{a:.1f} {b:.1f}" for a, b in pts[::2])}"/></circle>')


def optimization(i):
    i.path([(1110, 580), (1200, 455), (1262, 385), (1300, 402), (1352, 300), (1428, 172), (1498, 290), (1540, 392), (1572, 420), (1650, 600), (1100, 600)], INK, 4, "#e6ecf2", True, wob=1)
    for h, a, b in ((222, 1399, 1459), (280, 1364, 1495), (340, 1332, 1518), (400, 1300, 1545), (460, 1200, 1588)):  # lines of equal height
        n = 9
        i.path([(a + (b - a) * k / n, h + (b - a) * .024 * math.sin(k * 1.9) + ((b - a) * .05 if 0 < k < n else 0)) for k in range(n + 1)], (RED, OCHRE, TEAL, BLUE, VIOLET)[(222, 280, 340, 400, 460).index(h)], 2.6, wob=.6)
    i.seg([(1428, 172), (1428, 112)], INK, 4)
    run(i, [(1130, 552), (1200, 455), (1262, 385), (1300, 402), (1352, 300), (1428, 172)], 20, spark(OCHRE, 7), 1)  # a search that is willing to go down a little first
    run(i, [(1640, 580), (1572, 420), (1540, 392), (1498, 290), (1428, 172)], 16, spark(BLUE, 7), 1)
    i.poly([(1428, 112), (1474, 126), (1428, 142)], RED, 3, "#e58a63")
    for x, y, c in ((1262, 385, SOFT), (1236, 416, SOFT), (1376, 262, BLUE), (1470, 244, TEAL)):
        i.person(x, y, c, .82)
    i.seg([(1262, 340), (1262, 326)], SOFT, 3)
    i.raw(f'<text x="1262" y="334" text-anchor="middle" fill="{SOFT}" font-size="30" font-family="Caveat, cursive" font-weight="700">?</text>')


def ode(i):
    i.path([(1296, 566), (1262, 590), (1216, 596), (1168, 624)], BLUE, 24, wob=.6)
    i.path([(1296, 566), (1262, 590), (1216, 596), (1168, 624)], WATER, 17, wob=0)
    i.path([(1176, 700), (1236, 742), (1330, 752), (1400, 800), (1482, 846)], BLUE, 28, wob=.6)
    i.path([(1176, 700), (1236, 742), (1330, 752), (1400, 800), (1482, 846)], WATER, 21, wob=0)
    run(i, [(1292, 568), (1262, 590), (1216, 596), (1168, 624)], 5, spark(BLUE, 5.5), 3)  # as much in as out
    run(i, [(1176, 700), (1236, 742), (1330, 752), (1400, 800), (1470, 840)], 10, spark(BLUE, 5.5), 6)
    i.ring(1064, 664, 148, 52, BLUE, 4, WATER, 18, wob=1)
    for x, y, w in ((980, 650, 46), (1080, 690, 54), (1010, 684, 34)):
        i.path([(x + w * t, y + (4 if k % 2 else -2)) for k, t in enumerate((0, .25, .5, .75, 1))], BLUE, 2.4, wob=.2)
    i.poly([(1122, 584), (1136, 584), (1136, 672), (1122, 672)], INK, 2.6, "#fff")  # the gauge
    for k in range(6):
        i.seg([(1122, 594 + 13 * k), (1130, 594 + 13 * k)], RED if k == 3 else INK, 2.2, wob=.1)
    i.arrow([(1286, 628), (1244, 634), (1206, 652)], RED, 4)
    i.arrow([(1200, 772), (1236, 790), (1284, 794)], RED, 4)
    i.say(1296, 652, "flows in", RED, 30, "start")
    i.say(1206, 832, "flows out", RED, 30, "start")


def agents(i):
    def house(x, y, s, c, fill):
        i.poly([(x, y), (x, y - 40 * s), (x + 54 * s, y - 40 * s), (x + 54 * s, y)], INK, 3, "#fff")
        i.poly([(x - 7 * s, y - 38 * s), (x + 27 * s, y - 70 * s), (x + 61 * s, y - 38 * s)], c, 3.4, fill)
        i.poly([(x + 20 * s, y), (x + 20 * s, y - 20 * s), (x + 34 * s, y - 20 * s), (x + 34 * s, y)], c, 2.4, fill)
    for x, y, s, blue in ((610, 520, 1, 1), (694, 500, 1.05, 1), (850, 500, 1.05, 0), (926, 528, .95, 0), (640, 590, .95, 1), (890, 594, 1, 0)):
        house(x, y, s, BLUE if blue else OCHRE, "#b9d3ea" if blue else "#f0d793")
    P = [(716, 584, BLUE), (756, 548, BLUE), (752, 622, RED), (806, 588, OCHRE), (846, 556, OCHRE), (838, 632, OCHRE)]
    for a, b in ((0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (3, 5), (2, 5), (0, 3)):
        i.seg([(P[a][0], P[a][1] - 18), (P[b][0], P[b][1] - 18)], SOFT, 2.2, dash="2 7")
    run(i, [(P[k][0], P[k][1] - 18) for k in (2, 0, 1, 3, 4)], 14, spark(RED, 6), 1)  # news, or a cold, passes from one to the next
    run(i, [(P[k][0], P[k][1] - 18) for k in (2, 3, 5)], 9, spark(RED, 6), 1)
    for x, y, c in P:
        i.person(x, y, c, .95)


def evolution(i):
    # a fox and a hare: one runs after the other
    x, y, F = 1086, 962, "#eda27f"
    i.raw("<g>")
    i.path([(x - 4, y - 30), (x - 44, y - 54), (x - 84, y - 38), (x - 70, y - 20), (x - 34, y - 14)], RED, 3.4, F, True)
    i.path([(x - 84, y - 38), (x - 72, y - 38), (x - 70, y - 20)], RED, 2.6, "#fff", True, wob=.3)
    i.path([(x - 10, y - 36), (x + 30, y - 44), (x + 72, y - 36), (x + 76, y - 16), (x + 30, y - 10), (x - 8, y - 14)], RED, 3.4, F, True)
    for a, b in ((2, -20), (18, 4), (58, -8), (74, 20)):
        i.seg([(x + a, y - 14), (x + a + b * .5, y + 4), (x + a + b, y + 18)], RED, 5)
    i.path([(x + 64, y - 34), (x + 68, y - 64), (x + 80, y - 82), (x + 88, y - 64), (x + 100, y - 78), (x + 104, y - 56), (x + 134, y - 36), (x + 100, y - 24), (x + 78, y - 22)], RED, 3.4, F, True, wob=.4)
    i.dot(x + 100, y - 47, 3.4, INK)
    i.dot(x + 134, y - 37, 4.4, INK)
    sway(i, "0 0;10 -5;20 0;10 -3;0 0", 7)
    i.raw("</g><g>")
    x, y, G = 1292, 950, "#e8dcc8"
    i.path([(x - 34, y - 12), (x - 38, y - 38), (x - 10, y - 54), (x + 26, y - 42), (x + 42, y - 22), (x + 10, y - 6)], OCHRE, 3.4, G, True)
    i.ring(x - 42, y - 32, 9, c=OCHRE, w=2.8, fill="#fff", n=8)
    for a, b in ((-26, -26), (-14, -10), (28, 18), (36, 34)):
        i.seg([(x + a, y - 10), (x + a + b * .6, y + 6), (x + a + b, y + 12)], OCHRE, 4.6)
    for s in (0, 12):
        i.path([(x + 42 + s, y - 56), (x + 26 + s, y - 84), (x + 26 + s, y - 104), (x + 42 + s, y - 90), (x + 52 + s, y - 58)], OCHRE, 3, G, True, wob=.3)
    i.path([(x + 28, y - 44), (x + 44, y - 62), (x + 66, y - 58), (x + 76, y - 42), (x + 60, y - 30), (x + 38, y - 28)], OCHRE, 3.4, G, True, wob=.3)
    i.dot(x + 59, y - 48, 3.4, INK)
    sway(i, "0 0;8 -12;18 0;8 -9;0 0", 7)
    i.raw("</g>")


def patterns(i):
    i.ring(1540, 872, 150, 52, BLUE, 4, WATER, 18, wob=1)
    x, y = 1536, 866  # a spotted fish
    i.raw("<g>")
    i.path([(x + 78, y), (x + 40, y - 30), (x - 14, y - 32), (x - 54, y - 6), (x - 92, y - 30), (x - 86, y), (x - 92, y + 26), (x - 54, y + 6), (x - 14, y + 28), (x + 40, y + 28)], TEAL, 3.6, "#e4f4f1", True, wob=.4)
    for a, b, r in ((-30, -8, 7), (-12, 10, 8), (-8, -16, 6), (12, -4, 8), (20, 16, 6), (32, -18, 6), (38, 4, 7), (-72, -10, 4), (-74, 10, 4)):
        i.dot(x + a, y + b, r, TEAL)
    i.dot(x + 60, y - 7, 4, INK)
    sway(i, "0 0;16 3;0 6;-12 2;0 0", 11)
    i.raw("</g>")
    sx, sy = 1782, 804
    i.path([(sx + 2, 1010), (sx + 8, 930), (sx, 860)], GREEN, 8)
    i.leaf(sx + 4, 968, -.5, 84)
    i.leaf(sx + 4, 984, math.pi + .5, 84)
    for k in range(21):
        a = k * TAU / 21
        i.leaf(sx + 58 * math.cos(a), sy + 58 * math.sin(a), a, 40, OCHRE, YEL)
    i.ring(sx, sy, 62, c=OCHRE, w=3, fill="#fff8df", n=16, wob=.4)
    for k in range(150):  # the golden angle
        r, a = 4.75 * math.sqrt(k + .5), k * 2.39996
        i.dot(sx + r * math.cos(a), sy + r * math.sin(a), 2.5, RED if k % 8 == 0 else BLUE if k % 13 == 0 else OCHRE)


def numbers(i):
    x, y = 1668, 604
    i.poly([(x - 66, y), (x - 66, y - 60), (x + 2, y - 60), (x + 2, y)], INK, 3, "#fff")
    i.poly([(x - 78, y - 58), (x - 32, y - 92), (x + 14, y - 58)], BLUE, 3.4, "#b9d3ea")
    i.seg([(x - 32, y - 92), (x - 32, y - 150)], INK, 3.4)
    for a in (.35, 2.45, 4.55):
        i.seg([(x - 32, y - 150), (x - 32 + 25 * math.cos(a), y - 150 + 11 * math.sin(a))], INK, 2.6)
        i.dot(x - 32 + 27 * math.cos(a), y - 150 + 12 * math.sin(a), 5.4, RED)
    i.poly([(x + 24, y - 112), (x + 132, y - 112), (x + 132, y - 34), (x + 24, y - 34)], INK, 3.4, "#fff")
    for a in (42, 114):
        i.seg([(x + a, y - 32), (x + a, y + 4)], INK, 3.4)
    i.seg([(x + 34, y - 48), (x + 122, y - 98)], BLUE, 3)
    for a, b in ((40, 50), (52, 62), (62, 54), (74, 76), (84, 66), (96, 88), (108, 82), (118, 100)):
        i.dot(x + a, y - b, 4.4, RED)


def learning(i):
    x, y = 1888, 612
    i.path([(x - 8, y), (x - 4, y - 50), (x, y - 86)], OCHRE, 13)
    L = [[(x, y - 92)], [(x - 46, y - 150), (x, y - 158), (x + 46, y - 150)], [(x - 72, y - 216), (x - 26, y - 226), (x + 26, y - 226), (x + 72, y - 216)], [(x - 46, y - 284), (x + 2, y - 294), (x + 48, y - 284)]]
    i.path([(x - 60, y - 118), (x - 100, y - 176), (x - 92, y - 256), (x - 42, y - 318), (x + 34, y - 322), (x + 90, y - 268), (x + 98, y - 186), (x + 62, y - 120), (x, y - 108)], GREEN, 3.4, "#eaf4ee", True)
    for A, B in zip(L, L[1:]):
        for a in A:
            for b in B:
                i.seg([a, b], "#b08a3c", 2, wob=.2)
    run(i, [L[3][0], L[2][1], L[1][1], L[0][0]], 6, spark(BLUE, 5), 1)
    run(i, [L[3][2], L[2][3], L[1][1], L[0][0]], 8, spark(RED, 5), 1)
    run(i, [L[3][1], L[2][0], L[1][0], L[0][0]], 7, spark(TEAL, 5), 1)
    for k, row in enumerate(L):
        for q in row:
            i.ring(*q, 10, c=INK, w=2.8, fill=("#fff", "#b9d3ea", "#f0d793", "#e58a63")[k], n=8, wob=.3)


def own(i):
    x, y = 1546, 1074
    i.poly([(x - 128, y - 62), (x, y - 48), (x + 2, y + 66), (x - 140, y + 50)], INK, 3.4, "#fff")
    i.poly([(x, y - 48), (x + 128, y - 62), (x + 140, y + 50), (x + 2, y + 66)], INK, 3.4, "#fff")
    for k in range(1, 5):
        i.seg([(x + 12, y - 48 + 22 * k), (x + 130, y - 62 + 22 * k)], "#dfe7ee", 1.8, wob=.1)
    i.raw(f'<g font-family="Caveat, cursive" font-weight="700" font-size="34" fill="{INK}"><text transform="translate({x - 118} {y - 10}) rotate(6)">dx/dt = …</text><text transform="translate({x - 120} {y + 30}) rotate(6)" fill="{RED}">what if?</text></g>')
    i.path([(x + 22, y + 34), (x + 48, y + 22), (x + 70, y - 14), (x + 92, y - 20), (x + 120, y + 6)], TEAL, 4, wob=.3)
    i.poly([(x + 120, y - 2), (x + 192, y - 88), (x + 206, y - 76), (x + 134, y + 8)], OCHRE, 3, YEL)
    i.poly([(x + 120, y - 2), (x + 134, y + 8), (x + 114, y + 14)], INK, 2.6, "#fff")


def cloud(i, x, y, s):
    i.path([(x - 60 * s, y), (x - 66 * s, y - 22 * s), (x - 36 * s, y - 34 * s), (x - 14 * s, y - 54 * s), (x + 20 * s, y - 46 * s), (x + 36 * s, y - 28 * s), (x + 64 * s, y - 20 * s), (x + 58 * s, y), (x, y + 3 * s)], "#a9bccb", 3, "#fff", True, wob=.6)


def tree(i, x, y, s, fir=False):
    i.seg([(x, y), (x + 1, y - 34 * s)], OCHRE, 5 * s)
    if fir:
        for k in range(3):
            i.path([(x - (24 - 5 * k) * s, y - (18 + 20 * k) * s), (x, y - (52 + 20 * k) * s), (x + (24 - 5 * k) * s, y - (18 + 20 * k) * s)], GREEN, 2.8, "#c4ddd2", True, wob=.4)
    else:
        i.ring(x, y - 52 * s, 25 * s, 28 * s, GREEN, 3, LEAF, 9, wob=1.4)


def far(i):
    """Behind everything: a second row of hills, clouds and birds."""
    i.path([(-420, 470), (-250, 440), (-80, 490), (120, 470), (330, 500), (520, 452), (760, 430), (960, 500), (1140, 520), (1560, 520), (1760, 470), (1960, 440), (2080, 460), (2080, 700), (-420, 700)], "#a9c9bc", 2.6, "#f7faf7", True, wob=0)
    for x, y, k in ((120, 60, .8), (790, 64, .8), (1700, -122, .7), (2060, 40, .8), (1240, 300, .55), (330, -110, .95)):
        cloud(i, x, y, k)
    for x, y in ((720, 176), (752, 158), (786, 178), (1640, 150), (1672, 136), (1706, 156)):
        i.path([(x - 13, y - 6), (x - 6, y - 9), (x, y), (x + 7, y - 10), (x + 14, y - 6)], SOFT, 2.4, wob=.2)


def near(i):
    """Small things a visitor finds on moving closer."""
    for x, y, k, f in ((1000, 556, .8, 1), (1040, 566, .6, 1), (590, 640, .6, 0), (966, 606, .55, 0), (1560, 612, .7, 1), (1596, 616, .5, 1), (1796, 628, .5, 0), (1970, 600, .7, 0)):
        tree(i, x, y, k, f)
    for x, y, k in ((914, 668, 1), (926, 676, .8), (1210, 690, .9), (1392, 884, 1.1), (1404, 894, .9), (1698, 884, 1)):  # reeds
        i.seg([(x, y), (x + 2, y - 44 * k)], GREEN, 3)
        i.seg([(x + 2, y - 42 * k), (x + 2, y - 58 * k)], OCHRE, 7)
    x, y = 1690, 744  # a bee on its way to the sunflower
    i.path([(x - 70, y - 26), (x - 48, y - 2), (x - 34, y - 26), (x - 14, y - 6)], SOFT, 2, dash="1 6", wob=0)
    for a in (-5, 5):
        i.ring(x + a, y - 10, 6, 9, SOFT, 1.8, "#fff", 8, wob=.2)
    i.ring(x, y, 12, 8, INK, 2.4, YEL, 10, wob=.2)
    for a in (-4, 3):
        i.seg([(x + a, y - 7), (x + a, y + 7)], INK, 3, wob=.1)


def under(i):
    x, y = 60, 1232  # a worm and a beetle in the soil
    i.path([(x, y), (x + 14, y - 9), (x + 28, y + 3), (x + 44, y - 8), (x + 58, y + 2)], "#c98079", 7, wob=.3)
    x, y = 1262, 1262
    i.ring(x, y, 13, 9, INK, 2.6, "#c98079", 9, wob=.3)
    i.seg([(x - 13, y), (x + 13, y)], INK, 2)
    for a in (-7, 0, 7):
        for b in (-1, 1):
            i.seg([(x + a, y + 8 * b), (x + a * 1.5, y + 15 * b)], INK, 2)


def scenery(i):
    i.ring(-222, -88, 50, c=OCHRE, w=4, fill=YEL)
    for k in range(10):
        a = k * TAU / 10
        i.seg([(-222 + 67 * math.cos(a), -88 + 67 * math.sin(a)), (-222 + 89 * math.cos(a), -88 + 89 * math.sin(a))], OCHRE, 4)
    i.path([(-420, 600), (-300, 560), (-160, 570), (-20, 590), (160, 560), (420, 580), (640, 480), (840, 470), (1020, 560), (1240, 578), (1480, 560), (1760, 560), (2020, 520), (2080, 510), (2080, 1240), (-420, 1240)], "none", 0, "#f0f6f1", True, wob=0)
    i.path([(-420, 600), (-300, 560), (-160, 570), (-20, 590), (160, 560), (420, 580), (640, 480), (840, 470), (1020, 560), (1240, 578), (1480, 560), (1760, 560), (2020, 520), (2080, 510)], GREEN, 3.4, wob=0)


def soil(i):
    """The cut through the ground on which the plant stands, in the frame of the page."""
    top = [(-90, 1034), (0, 1030), (200, 1026), (480, 1032), (760, 1032), (1040, 1030), (1220, 1036), (1296, 1076), (1322, 1150), (1316, 1250), (1340, 1360), (1350, 1460)]
    i.path(top + [(-90, 1460)], "none", 0, SOIL, True, wob=0)
    for y, c in ((1112, "#ecdcc0"), (1214, "#e2cda9")):
        i.path([(-90, y), (160, y + 10), (420, y - 6), (700, y + 8), (980, y - 4), (1306, y + 6), (1318, y + 90), (1350, 1460), (-90, 1460)], "none", 0, c, True, wob=0)
    i.path(top, OCHRE, 4)
    r = random.Random(3)
    for _ in range(46):
        x, y = r.uniform(10, 1290), r.uniform(1070, 1335)
        i.ring(x, y, r.uniform(4, 9), r.uniform(3, 6), "#c9b08a", 1.8, "#f5ecdc", 7, wob=.4)


def meadow(i):
    """Grass, reeds, trees and the fern."""
    r = random.Random(6)
    for _ in range(44):  # grass
        x, y = r.uniform(1010, 1980), r.uniform(720, 1130)
        if math.hypot((x - 1540) / 190, (y - 872) / 90) > 1 and math.hypot((x - 1546) / 230, (y - 1074) / 110) > 1:
            i.seg([(x - 6, y - 12), (x, y), (x + 5, y - 15)], "#7fb39c", 2.4)
    near(i)
    fern(i, 1945, 1075, 17)


def fern(i, x0, y0, s):
    r, x, y, seen = random.Random(2), 0.0, 0.0, []
    for _ in range(5200):
        u = r.random()
        if u < .01:
            x, y = 0, .16 * y
        elif u < .86:
            x, y = .85 * x + .04 * y, -.04 * x + .85 * y + 1.6
        elif u < .93:
            x, y = .2 * x - .26 * y, .23 * x + .22 * y + 1.6
        else:
            x, y = -.15 * x + .28 * y, .26 * x + .24 * y + .44
        seen.append((round(x0 + x * s), round(y0 - y * s)))
    i.raw(f'<path d="{"".join(f"M{a} {b}h1.6" for a, b in sorted(set(seen)))}" stroke="{TEAL}" stroke-width="1.6"/>')


# ── what moves. Everything here has the class "runner"; app/map.js takes it out for visitors who want less motion.
def bend(pts, n=9):
    """A smooth line through the points (Catmull-Rom), written out for the browser."""
    out = []
    for k in range(len(pts) - 1):
        a, b, c, d = pts[max(0, k - 1)], pts[k], pts[k + 1], pts[min(len(pts) - 1, k + 2)]
        for m in range(n):
            t = m / n
            out.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in (0, 1)))
    return "M" + "L".join(f"{a:.0f} {b:.0f}" for a, b in out + [pts[-1]])


WATERDROP = f'<circle r="6.5" fill="#8fc0e6" stroke="{BLUE}" stroke-width="2.2"/>'
CO2 = f'<circle cx="-8" r="5.4" fill="#e58a63" stroke="{RED}" stroke-width="1.8"/><circle cx="8" r="5.4" fill="#e58a63" stroke="{RED}" stroke-width="1.8"/><circle r="6.4" fill="{INK}"/>'
SUGAR = f'<path d="M8.5 0L4.2 7.4H-4.2L-8.5 0L-4.2 -7.4H4.2Z" fill="#f3d58c" stroke="{OCHRE}" stroke-width="2.4"/>'


def spark(c, r=6):
    return f'<circle r="{r}" fill="{c}" stroke="#fff" stroke-width="2"/>'


def run(i, pts, secs, look, n=1, fade=True):
    """n travellers on one way, evenly spaced; they appear at its start and vanish at its end."""
    d = bend(pts)
    for k in range(n):
        at = f'dur="{secs}s" begin="-{secs * k / n:.1f}s" repeatCount="indefinite"'
        glow = f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.06;.9;1" {at}/>' if fade else ""
        i.raw(f'<g class="runner"{" opacity=%s0%s" % (chr(34), chr(34)) if fade else ""}>{look}<animateMotion path="{d}" {at}/>{glow}</g>')


def sway(i, values, secs):
    """The group that was opened last moves gently to and fro."""
    i.raw(f'<animateTransform class="runner" attributeName="transform" type="translate" values="{values}" dur="{secs}s" repeatCount="indefinite" calcMode="spline" keySplines="{";".join([".4 0 .6 1"] * values.count(";"))}"/>')


def life(i):
    """Water climbs and leaves through the leaves, carbon dioxide goes in, sugar goes down to fruit and roots."""
    q = lambda a, b: (PX + 1.2 * a, PY + 1.2 * b)
    stem = [q(9, -130), q(-6, -280)]
    run(i, [(PX + 156, PY + 160), (PX + 120, PY + 112), (PX + 70, PY + 84), (PX + 2, PY + 40), (PX, PY), stem[0], stem[1], q(2, -330), q(60, -368), q(112, -410), (PX + 190, PY - 590), (PX + 214, PY - 680)], 17, WATERDROP, 3)
    run(i, [(PX - 176, PY + 150), (PX - 120, PY + 96), (PX - 60, PY + 70), (PX, PY + 24), (PX, PY), q(9, -130), q(2, -240), q(-70, -270), q(-138, -306), (PX - 214, PY - 440), (PX - 238, PY - 530)], 16, WATERDROP, 2)
    run(i, [(PX + 214, PY - 330), (PX + 176, PY - 352), (PX + 128, PY - 378), (PX + 96, PY - 402)], 7, CO2, 2)
    run(i, [(PX - 262, PY - 560), (PX - 220, PY - 520), (PX - 150, PY - 510), (PX - 106, PY - 500)], 8, CO2, 1)
    run(i, [q(104, -262), q(50, -238), q(4, -214), q(6, -196), q(40, -202), q(58, -180)], 9, SUGAR, 1)
    run(i, [q(-120, -160), q(-60, -138), q(2, -120), q(4, -60), q(0, 0), (PX + 6, PY + 70), (PX - 6, PY + 150), (PX + 6, PY + 270)], 13, SUGAR, 2)


# lab: draw, logo (x of the left edge, bottom, height), part to zoom to (x, y, w, h), point on a trail, words for a reader who cannot see it
PLACES = {
    "shapes": (shapes, (610, 236, 92), (400, 40, 460, 300), (520, 240)),
    "motion": (motion, (806, 196, 88), (800, 90, 460, 310), (1086, 300)),
    "optimization": (optimization, (1490, 172, 92), (1120, 60, 640, 520), (1428, 330)),
    "agents": (agents, (672, 428, 80), (560, 350, 480, 320), (790, 620)),
    "learning": (learning, (1780, 268, 80), (1660, 180, 340, 450), (1888, 500)),
    "numbers": (numbers, (1612, 700, 84), (1530, 400, 340, 320), (1700, 560)),
    "ode": (ode, (930, 790, 92), (880, 540, 560, 300), (1064, 664)),
    "patterns": (patterns, (1590, 1000, 0), (1370, 700, 560, 330), (1700, 850)),
    "plants": (plants, (36, 372, 112), (20, 250, 540, 790), (440, 900)),
    "chance": (chance, (880, 420, 0), (420, 230, 660, 400), (770, 296)),
    "cells": (cells, (764, 606, 84), (530, 515, 350, 240), CELL),
    "metabolism": (metabolism, (762, 968, 74), (530, 778, 460, 236), MILL),
    "soil": (ground, (30, 1200, 96), (0, 1010, 1310, 340), (590, 1206)),
    "paradise": (paradise, (1566, 146, 112), (1120, 6, 890, 290), (1340, 150)),
    "limits": (limits, (2168, 346, 78), (2010, 6, 330, 292), (2170, 98)),
    "society": (society, (520, 336, 88), (470, 236, 290, 300), (612, 420)),
    "evolution": (evolution, (1022, 1086, 88), (990, 820, 420, 280), (1180, 940)),
    "own": (own, (1246, 1136, 84), (1240, 970, 540, 180), (1546, 1074)),
}


# model, where its sign stands; the size of the signs follows from the size of the part
SIGNS = {
    "plants": [("leaf-energy", 176, 640), ("leaf", 440, 560), ("stomata-vpd", 440, 836), ("season", 330, 330)],
    "cells": [("tcell-generations", 626, 566), ("families", 606, 716), ("toggle", 722, 706)],
    "metabolism": [("liver-lipids", 616, 870), ("fatty-acid-synthesis", 622, 990), ("mm-product", 712, 820), ("channel", 710, 924)],
    "soil": [("soak", 880, 1200), ("warmth", 1160, 1180), ("pull", 322, 1120), ("microbes", 560, 1312)],
    "paradise": [("cantor", 1230, 100), ("diagonal", 1340, 206), ("loops", 1444, 112)],
    "limits": [("godel", 2014, 92), ("line", 2092, 244), ("shadow", 2076, 22), ("rivals", 2008, 122), ("forecast", 2100, 215)],
    "society": [("vote", 612, 350), ("milk", 525, 486), ("opinions", 560, 514), ("trust", 700, 500)],
    "shapes": [("matrix", 520, 118), ("climb", 700, 60), ("fern", 700, 290)],
    "motion": [("lorenz", 1086, 270), ("vanderpol", 950, 232), ("nerve", 960, 330), ("integral-feedback", 1150, 366), ("robertson", 1200, 150)],
    "optimization": [("climb", 1262, 440), ("season", 1428, 330)],
    "agents": [("contacts", 790, 652), ("town", 640, 440), ("climb", 960, 440), ("families", 610, 620)],
    "ode": [("predator-prey", 1064, 648), ("epidemic", 1230, 720), ("schlogl", 940, 600), ("nerve", 1340, 780)],
    "patterns": [("patterns", 1534, 830), ("seeds", 1782, 880), ("ball", 1500, 940), ("town", 1650, 960)],
    "chance": [("birth-death", 560, 380), ("drift", 700, 260), ("families", 640, 520), ("epidemic", 900, 270)],
    "populations": [("predator-prey", 1180, 908), ("drift", 1330, 990), ("wild", 1320, 850), ("epidemic", 1060, 870)],
}


def build(repo):
    repo = Path(repo)
    short = dict(re.findall(r"id: '([\w-]+)'.*?name: '([^']+)'", (repo / "app/catalog.js").read_text()))
    names = {k: v for k, v in re.findall(r"(\w+): \['([^']+)', '", (repo / "app/catalog.js").read_text().split("const LABS")[1].split("};")[0])}
    i, back = Art(5), Art(15)
    far(back)
    scenery(i)
    drawn = {}
    for k, (f, *_rest) in PLACES.items():
        a = Art(sum(map(ord, k)))
        f(a)
        drawn[k] = "".join(a.b)
    ground = Art(6)
    meadow(ground)
    dig = Art(6)
    soil(dig)
    cone = Art(2)
    cone.path([(462, 560), (530, 540), (596, 542)], VIOLET, 3, dash="2 9")  # from a leaf into its cells
    cone.path([(458, 574), (510, 650), (558, 682)], VIOLET, 3, dash="2 9")
    cone.path([(586, 700), (560, 770), (566, 832)], OCHRE, 3, dash="2 9")  # and from a cell into its chemistry
    cone.path([(650, 706), (716, 760), (738, 832)], OCHRE, 3, dash="2 9")
    trail = Art(3)
    trail.path([(500, 676), (580, 690), (700, 690), (830, 700), (930, 730)], RED, 5, dash="1 13", wob=0)
    trail.path([(1200, 690), (1300, 706), (1394, 668)], RED, 5, dash="1 13", wob=0)
    trail.path([(1420, 630), (1428, 604), (1436, 580)], RED, 5, dash="1 13", wob=0)
    trail.path([(1862, 716), (1930, 790), (1930, 930), (1880, 1040), (1800, 1086)], RED, 5, dash="1 13", wob=0)

    def frame(k):
        """How far a place is shifted; the plant, what is inside it, the soil and the island are drawn in the frame of the page."""
        return (0, 0) if k in ("plants", "cells", "metabolism", "soil", "paradise", "limits", "society") else (DX, DY)

    def place(k):
        _, (lx, ly, lh), box, at = PLACES[k]
        dx, dy = frame(k)
        lab = {"evolution": "populations", "shapes": "maths"}.get(k, k)
        href = {"learning": "data.html?q=predict", "numbers": "data.html", "own": "run.html?own=1"}.get(k, f"models.html#{lab}")
        w, h = map(int, re.search(r'width="(\d+)" height="(\d+)"', (repo / f"site/assets/brand/labs/{lab}.svg").read_text()).groups())
        lx, ly, lh = LOGO.get(k, (lx, ly, lh))
        lw = lh * w / h
        x, y, bw, bh = box
        x, y, lx, ly, at = x + dx, y + dy, lx + dx, ly + dy, (at[0] + dx, at[1] + dy)
        body = f'<g transform="translate({dx} {dy})">{drawn[k]}</g>' if dx else drawn[k]
        halo = f'<rect class="halo" x="{lx - 10:.0f}" y="{ly - lh - 4:.0f}" width="{lw + 20:.0f}" height="{lh + 10:.0f}" rx="16"/>'
        return (f'<a class="place" href="{href}" data-lab="{lab}" data-box="{x} {y} {bw} {bh}" data-at="{at[0]} {at[1]}" aria-label="{names[lab]}">'
                f'<rect class="hit" x="{x}" y="{y}" width="{bw}" height="{bh}"/>{body}{halo}<image href="site/assets/brand/labs/{lab}.svg" x="{lx:.0f}" y="{ly - lh:.0f}" width="{lw:.0f}" height="{lh}"/></a>')

    def signs(k):
        key = {"evolution": "populations"}.get(k, k)
        lab = {"shapes": "maths"}.get(key, key)
        size, out = min(18, max(11, PLACES[k][2][2] * .029)), ""
        dx, dy = frame(k)
        for m, x, y in SIGNS.get(key, []):
            x, y = x + dx, y + dy
            w = len(short[m]) * size * .53 + size * 1.5
            out += (f'<a class="sign" href="run.html?m={m}" data-m="{m}"><rect x="{x - w / 2:.1f}" y="{y - size * .95:.1f}" width="{w:.1f}" height="{size * 1.9:.1f}" rx="{size * .95:.1f}"/>'
                    f'<text x="{x}" y="{y + size * .36:.1f}" text-anchor="middle" font-size="{size:.1f}">{short[m]}</text></a>')
        return f'<g class="signs" data-of="{lab}">{out}</g>' if out else ""

    def post(n, x, y, t, anchor="start"):
        tx = x + 26 if anchor == "start" else x - 26
        return f'<g class="post"><circle cx="{x}" cy="{y}" r="19" fill="{YEL}" stroke="{INK}" stroke-width="2.6"/><text x="{x}" y="{y + 10}" text-anchor="middle" font-size="31">{n}</text><text class="step" x="{tx}" y="{y + 9}" text-anchor="{anchor}" font-size="32">{t}</text></g>'
    posts = (post(1, 474, 652, "something alive") + post(2, 904, 716, "its rules", "end") + post(3, 1420, 656, "the best way") + post(4, 1826, 690, "real numbers") + post(5, 1782, 1104, "your next idea"))
    behind = ["motion", "shapes", "agents", "learning", "numbers", "ode"]
    front = ["chance", "evolution", "patterns", "own"]
    shift = f'<g aria-hidden="true" transform="translate({DX} {DY})">'
    svg = (f'<svg id="map" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="group" aria-label="A landscape in which every lab of FokoLab is a place">'
           + f'{shift}{"".join(back.b)}</g>' + place("optimization") + f'{shift}{"".join(i.b)}</g>' + "".join(map(place, behind)) + f'{shift}{"".join(ground.b)}<g class="post">{"".join(trail.b)}</g></g>' + "".join(map(place, front))
           + f'<g aria-hidden="true">{"".join(dig.b)}</g>' + place("soil") + place("plants") + f'<g aria-hidden="true">{"".join(cone.b)}</g>' + "".join(map(place, ("cells", "metabolism", "paradise", "limits", "society")))
           + f'<g aria-hidden="true" font-family="Caveat, cursive" font-weight="700" fill="{INK}" transform="translate({DX} {DY})">{posts}</g>{"".join(map(signs, PLACES))}<path id="trail" fill="none"/></svg>\n')
    (repo / "app/map.svg").write_text(svg)
    return svg


LOGO = {"patterns": (1440, 1004, 76), "chance": (908, 440, 84), "ode": (940, 806, 88)}

if __name__ == "__main__":
    print(len(build(sys.argv[1])) // 1024, "KB")
