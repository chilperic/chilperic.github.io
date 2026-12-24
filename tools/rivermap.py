"""The timeline of FokoLab: six old questions, six rivers through time, one sea of what nobody knows yet.

    python3 tools/rivermap.py path/of/the/platform/repository     # writes app/time.svg there

What stands on a river, and when, comes from app/rivers.js of the platform; this file only draws it.
Left to right is time, stretched where much happened. The page (app/map.js) lets the rivers grow, follows one of them
from answer to answer, and moves the camera; without it every station is a plain link.
"""
import json
import math
import re
import subprocess
import sys
from pathlib import Path

import bigmap as B
from bigmap import BLUSH, LEAF, LILAC, SAND, SOIL, WATER, Art
from ink import BLUE, GREEN, INK, OCHRE, RED, SOFT, TEAL, VIOLET, YEL

H = 1776
ROW = {k: 312 + 252 * n for n, k in enumerate(("moves", "maths", "know", "alive", "together", "machine"))}
HUE = {"moves": BLUE, "maths": RED, "know": VIOLET, "alive": GREEN, "together": OCHRE, "machine": TEAL}
WASH = {"moves": "#eef5fa", "maths": "#fcf1ec", "know": "#f6f0f7", "alive": "#edf5f0", "together": "#faf5e8", "machine": "#eaf5f3"}
SEA, W = 4474, 4740  # set again from the data in build()


def bed(river, x):
    """The middle of a river at distance x: a calm meander that leaves the hills and ends in the sea."""
    k = list(ROW).index(river)
    calm = min(1, max(0, (x - 330) / 160))
    return ROW[river] + calm * (13 * math.sin(x / 118 + 1.7 * k) + 7 * math.sin(x / 61 + k))


def broad(x):
    return 8 + 13 * min(1, max(0, (x - 330) / 2600))


# ── small drawings that the old landscape did not have ── each is drawn around (0, 0), standing on y = 0

def cart(i):
    i.poly([(-52, -52), (40, -52), (32, -22), (-44, -22)], OCHRE, 3, SAND)
    for x in (-28, 18):
        i.ring(x, -13, 13, c=INK, w=3, fill="#fff")
        i.dot(x, -13, 3)
    i.seg([(40, -44), (62, -40)], INK, 3)
    i.person(72, 0, RED, 1.25)


def sun(i):
    """Warmth going down into the ground, one wave after the other, each one weaker."""
    i.ring(-46, -112, 15, c=OCHRE, w=3, fill=YEL)
    for a in range(8):
        t = a * math.pi / 4
        i.seg([(-46 + 21 * math.cos(t), -112 + 21 * math.sin(t)), (-46 + 29 * math.cos(t), -112 + 29 * math.sin(t))], OCHRE, 2.6)
    i.path([(-74, -70), (-20, -74), (30, -68), (76, -72), (74, 0), (0, 4), (-72, 0)], OCHRE, 3, SOIL, True)
    i.path([(-74, -70), (-20, -74), (30, -68), (76, -72)], GREEN, 5)
    i.raw('<path d="M%s" fill="none" stroke="%s" stroke-width="3.4" stroke-linecap="round"/>' % ("L".join(f"{34 * math.exp(-d / 26) * math.cos(d / 7.5) + 6:.1f} {d - 64}" for d in range(0, 62, 2)), RED))
    for x in (-52, -44, 56):
        i.seg([(x, -72), (x - 3, -84)], GREEN, 2.6)


def heart(i):
    i.path([(0, -8), (-46, -58), (-40, -92), (-14, -94), (0, -76), (14, -94), (40, -92), (46, -58)], RED, 4, BLUSH, True, wob=.4)
    i.raw(f'<path d="M-66 -50H-30L-20 -50L-13 -82L-2 -22L7 -58L13 -50H66" fill="none" stroke="{INK}" stroke-width="3.6" stroke-linejoin="round" stroke-linecap="round"/>')


def bone(i):
    i.raw('<g transform="rotate(-9)">')
    i.path([(-86, -52), (-92, -66), (-78, -72), (-40, -64), (40, -64), (78, -72), (90, -62), (84, -48), (72, -40), (34, -46), (-40, -46), (-74, -40)], OCHRE, 3.4, SAND, True)
    x = -64
    for n in (3, 6, 4, 8):  # one column of the bone begins 3, 6, 4, 8
        for _ in range(n):
            i.seg([(x, -62), (x + 1, -49)], INK, 2)
            x += 4.4
        x += 9
    i.raw("</g>")


def euclid(i):
    """His first proposition: two circles build a triangle with three equal sides."""
    r = 44
    for x in (-r / 2, r / 2):
        i.ring(x, -r - 6, r, c=SOFT, w=2, wob=.2, n=20)
    top = -r - 6 - r * math.sqrt(3) / 2
    i.poly([(-r / 2, -r - 6), (r / 2, -r - 6), (0, top)], VIOLET, 4, LILAC)
    for p in ((-r / 2, -r - 6), (r / 2, -r - 6), (0, top)):
        i.dot(*p, 4.4, INK)


def darkroom(i):
    """Light through a small hole draws the flame upside down."""
    i.poly([(4, -96), (88, -96), (88, 0), (4, 0)], INK, 3.4, "#e9edf1")
    i.raw(f'<path d="M-66 -74L88 -20M-66 -30L88 -72" stroke="{OCHRE}" stroke-width="2.4" stroke-dasharray="7 6"/>')
    i.dot(4, -50, 5, "#fff")
    i.poly([(-74, -30), (-58, -30), (-58, 0), (-74, 0)], INK, 2.6, "#fff")
    flame = lambda x, y, s: i.path([(x, y), (x - 9, y - s * 14), (x, y - s * 40), (x + 9, y - s * 14)], RED, 2.6, YEL, True, wob=.2)
    flame(-66, -30, 1)
    flame(78, -70, -1)


def sunrise(i):
    i.path([(-34, -20), (-24, -46), (0, -56), (24, -46), (34, -20)], OCHRE, 3, YEL)
    for a in (200, 235, 270, 305, 340):
        t = math.radians(a)
        i.seg([(42 * math.cos(t), -20 + 42 * math.sin(t)), (54 * math.cos(t), -20 + 54 * math.sin(t))], OCHRE, 3)
    i.seg([(-62, -20), (62, -19)], INK, 3)
    i.say(0, -28, "?", INK, 40)


def egg(i):
    i.path([(0, -112), (-32, -72), (-38, -36), (-18, -6), (0, -2), (18, -6), (38, -36), (32, -72)], OCHRE, 3.6, "#fffaf0", True)
    i.ring(0, -40, 21, c=OCHRE, w=2.4, fill="#fbe3a6")
    for a in (-2.6, -1.9, -1.1, -.4):
        i.path([(0, -46), (10 * math.cos(a), -46 + 10 * math.sin(a)), (19 * math.cos(a + .25), -44 + 21 * math.sin(a + .25))], RED, 1.8)
    i.raw(f'<circle cx="0" cy="-46" r="5" fill="{RED}"><animate class="runner" attributeName="r" values="4;7;4" dur="1.1s" repeatCount="indefinite"/></circle>')


def cane(i):
    for x, h, s in ((-34, 118, -1), (-6, 140, 1), (24, 124, -1)):
        i.path([(x, 0), (x + 2 * s, -h * .5), (x + 5 * s, -h)], GREEN, 9, wob=.4)
        for k in range(1, 6):
            i.seg([(x - 5, -h * k / 6.4), (x + 7, -h * k / 6.4)], "#fff", 2)
        for a, L in ((-.5, 62), (math.pi + .6, 58), (-1.2, 50)):
            i.leaf(x + 5 * s, -h * .82, a, L)


def switch(i):
    i.path([(-70, -42), (-62, -76), (-20, -84), (30, -84), (66, -72), (72, -42), (62, -12), (20, -4), (-30, -4), (-64, -14)], TEAL, 4, "#e3f2ef", True)
    for x, c in ((-34, RED), (34, BLUE)):
        i.ring(x, -44, 15, c=c, w=3.4, fill="#fff")
    for y, a, b, c in ((-54, -14, 14, RED), (-34, 14, -14, BLUE)):  # each gene holds the other one back
        i.seg([(a, y), (b, y)], c, 3)
        i.seg([(b, y - 7), (b, y + 7)], c, 3)
    for k in range(3):
        i.path([(72, -52 + 10 * k), (86, -58 + 10 * k), (98, -48 + 10 * k), (112, -54 + 10 * k)], TEAL, 2)


def tent(i):
    i.path([(-92, 0), (-50, -14), (0, -6), (60, -18), (100, 0)], OCHRE, 3, SAND)
    i.poly([(-52, -8), (-6, -74), (46, -8)], INK, 3.2, BLUSH)
    i.poly([(-18, -8), (-6, -48), (8, -8)], INK, 2.6, "#fff")
    i.seg([(-6, -74), (-6, -92), (14, -86), (-6, -80)], RED, 3)
    for x, c in ((60, BLUE), (76, RED), (92, TEAL)):
        i.person(x, -8, c, .8)


def ballot(i):
    i.poly([(-36, -62), (36, -62), (36, 0), (-36, 0)], INK, 3.2, "#e6ecf2")
    i.seg([(-17, -62), (17, -62)], INK, 7)
    i.poly([(-13, -102), (15, -98), (13, -63), (-13, -63)], OCHRE, 3, "#fffaf0")
    for a, t, c in ((-90, "A", RED), (30, "B", BLUE), (150, "C", TEAL)):
        r = math.radians(a)
        i.say(22 * math.cos(r), -20 + 17 * math.sin(r), t, c, 24)


def opposites(i):
    i.ring(-16, -34, 24, c=RED, w=4, fill=BLUSH)
    i.ring(16, -34, 24, c=BLUE, w=4)
    i.raw(f'<path d="M0 -51.900A24 24 0 0 1 0 -16.100A24 24 0 0 1 0 -51.900Z" fill="{YEL}" stroke="{INK}" stroke-width="2.4"/>')


def chain(i):
    at = [(-70, 0), (-38, -26), (-28, 6), (8, -36), (12, -2), (46, -44), (52, -12), (48, 12)]
    for a, b in ((0, 1), (0, 2), (1, 3), (2, 4), (3, 5), (3, 6), (4, 7)):
        i.seg([(at[a][0], at[a][1] - 20), (at[b][0], at[b][1] - 20)], RED, 2, dash="3 6")
    for k, (x, y) in enumerate(at):
        i.person(x, y, RED if k < 5 else SOFT, .82)


def hands(i):
    i.person(-24, 0, BLUE, 1.5)
    i.person(24, 0, RED, 1.5)
    i.seg([(-12, -31), (0, -34), (12, -31)], INK, 4)
    i.path([(-20, -78), (0, -92), (20, -78)], SOFT, 2.6, dash="3 6")


def cow(i):
    i.path([(-44, -58), (0, -62), (36, -58), (44, -40), (38, -24), (-36, -22), (-48, -36)], INK, 3, "#fff", True)
    i.path([(-22, -56), (-4, -58), (0, -42), (-14, -34), (-26, -42)], INK, 1.5, "#7a5a3c", True)
    i.path([(20, -56), (34, -52), (30, -38), (16, -40)], INK, 1.5, "#7a5a3c", True)
    i.path([(-44, -56), (-62, -70), (-80, -60), (-82, -46), (-66, -42), (-48, -42)], INK, 3, "#fff", True)
    i.path([(-62, -70), (-70, -84), (-60, -90)], OCHRE, 3.4)
    i.path([(-54, -66), (-50, -82), (-40, -86)], OCHRE, 3.4)
    i.dot(-68, -60, 2.6)
    for x in (-32, -20, 22, 34):
        i.seg([(x, -24), (x, 0)], INK, 4)
    i.path([(4, -24), (8, -14), (16, -14), (20, -24)], RED, 2.4, BLUSH)
    i.path([(44, -54), (54, -40), (52, -22)], INK, 2.6)
    i.poly([(64, -30), (86, -30), (82, 0), (68, 0)], BLUE, 2.6, "#fff")
    i.poly([(66, -22), (84, -22), (82, 0), (68, 0)], BLUE, 0, "#eef5fa")


def wave(i):
    f = lambda k: "M" + "L".join(f"{x} {-60 + k * 26 * math.sin(x / 13):.1f}" for x in range(-74, 76, 3))
    i.seg([(-80, -60), (80, -60)], SOFT, 2)
    i.raw(f'<path d="{f(1)}" fill="none" stroke="{RED}" stroke-width="4"/><path d="{f(-.55)}" fill="none" stroke="{BLUE}" stroke-width="4"/>')
    i.arrow([(70, -60), (92, -60)], INK, 3)


def clocks(i):
    for x, a, c in ((-38, -1.2, BLUE), (38, .3, RED)):
        i.ring(x, -46, 31, c=c, w=4, fill="#fff")
        for k in range(12):
            t = k * math.pi / 6
            i.seg([(x + 25 * math.cos(t), -46 + 25 * math.sin(t)), (x + 28 * math.cos(t), -46 + 28 * math.sin(t))], INK, 2, wob=.1)
        i.seg([(x, -46), (x, -65)], INK, 3)
        i.seg([(x, -46), (x + 15 * math.cos(a), -46 + 15 * math.sin(a))], INK, 3)
    i.arrow([(16, -92), (66, -92)], RED, 3)


def flake(i):
    for k in range(6):
        t = k * math.pi / 3
        u = lambda r, d=0: (r * math.cos(t + d), -58 + r * math.sin(t + d))
        i.seg([(0, -58), u(52)], BLUE, 4, wob=.2)
        for r in (24, 38):
            i.seg([u(r + 11, .27), u(r), u(r + 11, -.27)], BLUE, 3, wob=.2)


def atom(i):
    for a in (0, 60, 120):
        i.raw(f'<ellipse cx="0" cy="-58" rx="62" ry="20" fill="none" stroke="{BLUE}" stroke-width="3" transform="rotate({a} 0 -58)"/>')
    i.dot(0, -58, 9, RED)
    r = i.r
    for _ in range(46):  # where it may be found
        a, d = r.uniform(0, B.TAU), abs(r.gauss(0, 27))
        i.dot(d * math.cos(a), -58 + d * math.sin(a), 1.8, TEAL)


def ripples(i):
    for k in range(1, 5):
        i.ring(0, -56, 17 * k, 9.5 * k, BLUE, 3.4 - .5 * k, n=16, wob=.3)
    i.dot(-9, -58, 9, INK)
    i.dot(9, -54, 7, INK)


def zero(i):
    i.ring(0, -58, 27, 38, RED, 9, wob=.5)
    i.say(-58, -44, "+", SOFT, 52)
    i.say(58, -46, "−", SOFT, 52)


def bridges(i):
    i.path([(-86, -78), (-40, -62), (10, -66), (84, -78)], BLUE, 3)
    i.path([(-86, -26), (-40, -42), (10, -38), (84, -26)], BLUE, 3)
    i.ring(-26, -52, 24, 11, GREEN, 3, LEAF)
    i.ring(50, -52, 24, 12, GREEN, 3, LEAF)
    for x, y0, y1 in ((-38, -86, -58), (-18, -86, -58), (-38, -46, -18), (-18, -46, -18), (50, -88, -60), (50, -44, -16)):
        i.seg([(x, y0), (x, y1)], OCHRE, 6)
    i.seg([(-3, -52), (27, -52)], OCHRE, 6)


def pentagon(i):
    p = [(48 * math.sin(k * B.TAU / 5), -52 - 48 * math.cos(k * B.TAU / 5)) for k in range(5)]
    for k in range(5):
        i.seg([p[k], p[(k + 2) % 5]], OCHRE, 2.6)
    i.poly(p, RED, 4, "none")
    for q, c in zip(p, (RED, BLUE, TEAL, VIOLET, OCHRE)):
        i.dot(*q, 7, c)


def sphere(i):
    i.ring(0, -56, 52, c=BLUE, w=3.4, fill="#eef5fa", n=20, wob=.3)
    i.path([(-52, -56), (0, -40), (52, -56)], SOFT, 2)
    i.path([(-2, -100), (-26, -78), (-34, -46), (-4, -38), (30, -46), (24, -78)], RED, 4, BLUSH, True, wob=.2)


def list23(i):
    i.poly([(-38, -112), (38, -112), (38, -4), (-38, -4)], INK, 3, "#fffaf0")
    i.say(0, -84, "1 – 23", RED, 28)
    for k in range(6):
        i.seg([(-26, -70 + 11 * k), (18 + 7 * math.sin(3 * k), -70 + 11 * k)], SOFT, 2.4)
        i.say(30, -64 + 11 * k, "?" if k % 2 else "✓", RED if k % 2 else GREEN, 15)


def risen(i):
    i.path([(-34, -16), (-28, -52), (-6, -72), (18, -64), (34, -34), (36, -16)], INK, 3, "#dfe5ea", True)
    i.path([(-4, -70), (2, -48), (-6, -34), (4, -18)], RED, 2.6)
    i.path([(-82, -36), (-56, -44), (-30, -36), (-4, -44), (22, -36), (48, -44), (80, -36), (80, 0), (-82, 0)], BLUE, 3.4, WATER, True, wob=.3)
    for x in (-60, 60):
        i.arrow([(x, -54), (x, -86)], BLUE, 3)


def cubes(i):
    for x, s, c in ((-62, 26, "#fbe3a6"), (-6, 32, "#cfe4f4"), (62, 40, "#f6ddd2")):
        d = s * .36
        i.poly([(x - s / 2, -s - 10), (x + s / 2, -s - 10), (x + s / 2, -10), (x - s / 2, -10)], INK, 2.8, c)
        i.poly([(x - s / 2, -s - 10), (x - s / 2 + d, -s - 10 - d), (x + s / 2 + d, -s - 10 - d), (x + s / 2, -s - 10)], INK, 2.8, "#fff")
        i.poly([(x + s / 2, -s - 10), (x + s / 2 + d, -s - 10 - d), (x + s / 2 + d, -10 - d), (x + s / 2, -10)], INK, 2.8, "#fff")
    i.say(-31, -22, "+", INK, 34)
    i.say(30, -22, "≠", RED, 40)


def asking(i):
    i.person(-34, 0, VIOLET, 1.5)
    i.person(40, 0, SOFT, 1.5)
    i.path([(-20, -92), (-14, -116), (14, -122), (34, -108), (30, -88), (6, -82), (-12, -74)], VIOLET, 3, "#fff", True)
    i.say(8, -90, "?", RED, 38)


def telescope(i):
    i.raw('<g transform="rotate(-24 -10 -60)">')
    i.poly([(-62, -70), (10, -73), (10, -47), (-62, -50)], OCHRE, 3, SAND)
    i.poly([(10, -78), (44, -80), (44, -40), (10, -42)], OCHRE, 3, SAND)
    i.raw("</g>")
    for x in (-34, -10, 14):
        i.seg([(-10, -54), (x, 0)], INK, 3)
    i.ring(68, -112, 13, c=INK, w=2.6, fill="#fbe3a6")
    for x in (40, 50, 88, 97):
        i.dot(x, -112 + (x - 68) * .1, 3, RED)


def swans(i):
    for x, fill, c in ((-52, "#fff", INK), (0, "#fff", INK), (52, INK, RED)):
        i.path([(x - 20, -14), (x - 22, -26), (x - 6, -30), (x + 8, -26), (x + 9, -46), (x + 15, -54), (x + 21, -48), (x + 15, -42), (x + 19, -18), (x + 6, -10)], c, 3, fill, True, wob=.3)
    i.path([(-84, -8), (-40, -4), (0, -8), (40, -4), (84, -8)], BLUE, 3)


def enough(i):
    i.seg([(-70, -92), (76, -92)], RED, 3, dash="6 6")
    i.seg([(-70, -18), (76, -18)], RED, 3, dash="6 6")
    y, p = -55, []
    for k, d in enumerate((0, 8, -5, 7, 9, -6, -9, 5, -11, -9, -6, -8, -7)):
        y += d
        p.append((-70 + 9.6 * k, y))
    i.raw(f'<path d="M{"L".join(f"{a:.1f} {b:.1f}" for a, b in p)}" fill="none" stroke="{VIOLET}" stroke-width="3.4" stroke-linejoin="round"/>')
    i.dot(*p[-1], 7, RED)


def twice(i):
    for x, h, c in ((-50, (40, 74), BLUE), (28, (44, 50), SOFT)):
        i.seg([(x - 26, 0), (x + 36, 0)], INK, 3)
        for k, v in enumerate(h):
            i.poly([(x - 18 + 26 * k, -v), (x + 2 + 26 * k, -v), (x + 2 + 26 * k, 0), (x - 18 + 26 * k, 0)], c, 3, "#e3eef6" if c == BLUE else "#eef1f3")
    i.arrow([(-36, -92), (0, -106), (34, -80)], RED, 3)


def helix(i):
    n = range(0, 41)
    a = [(30 * math.sin(k / 40 * 9.4), -128 + 3.1 * k) for k in n]
    b = [(-x, y) for x, y in a]
    for k in range(2, 40, 4):
        i.seg([a[k], b[k]], OCHRE, 2.6, wob=0)
    i.path(a, RED, 4.4, wob=0)
    i.path(b, BLUE, 4.4, wob=0)


def scissors(i):
    for y, c in ((-30, BLUE), (-46, RED)):
        i.seg([(-86, y), (-8, y)], c, 4)
        i.seg([(14, y), (86, y)], c, 4)
    for s in (-1, 1):
        i.path([(3 + 4 * s, -34), (3 - 12 * s, -74), (3 - 16 * s, -92)], INK, 4)
        i.ring(3 - 21 * s, -106, 11, c=GREEN, w=4)


def fold(i):
    p = [(-66, -20), (-30, -14), (-20, -44), (-54, -58), (-44, -92), (-6, -96), (8, -62), (-2, -30), (34, -18), (62, -40), (42, -64), (56, -94), (24, -108)]
    i.path(p, TEAL, 11, wob=.3)
    i.path(p, "#bfe3dc", 5, wob=0)
    i.dot(*p[0], 7, RED)
    i.dot(*p[-1], 7, BLUE)


def press(i):
    for x in (-40, 40):
        i.seg([(x, 0), (x, -108)], OCHRE, 7)
    i.seg([(-52, -108), (52, -108)], OCHRE, 8)
    i.seg([(0, -106), (0, -66)], INK, 7)
    i.seg([(-26, -84), (30, -92)], INK, 4)
    i.poly([(-30, -66), (30, -66), (30, -54), (-30, -54)], INK, 3, "#dfe5ea")
    i.seg([(-52, -30), (52, -30)], OCHRE, 8)
    i.poly([(-24, -46), (24, -46), (24, -36), (-24, -36)], INK, 2.4, "#fffaf0")
    i.say(0, -4, "A B C", INK, 24)


def phone(i):
    i.path([(-28, -118), (28, -118), (30, -4), (-30, -4)], INK, 3.6, "#fff", True, wob=.2)
    i.poly([(-28, -112), (28, -112), (28, -12), (-28, -12)], INK, 3.6, "#eef5fa")
    for x, y, c in ((-6, -92, RED), (8, -66, BLUE), (-8, -40, TEAL)):
        i.poly([(x - 14, y - 9), (x + 14, y - 9), (x + 14, y + 7), (x - 14, y + 7)], c, 2.6, "#fff")
    for x, y, c in ((-66, -92, RED), (-58, -34, TEAL), (64, -78, BLUE), (60, -24, OCHRE)):
        i.person(x, y + 28, c, .8)
        i.seg([(x + (15 if x < 0 else -15), y), ((-32 if x < 0 else 32), y + 4)], c, 2, dash="3 5")


def needle(i):
    i.raw('<g transform="rotate(-38 0 -56)">')
    i.poly([(-34, -70), (36, -70), (36, -44), (-34, -44)], INK, 3.2, "#fff")
    i.poly([(-4, -70), (36, -70), (36, -44), (-4, -44)], TEAL, 2, "#cfeae5")
    i.seg([(36, -57), (74, -57)], INK, 3)
    i.seg([(-34, -57), (-62, -57)], INK, 5)
    i.seg([(-62, -70), (-62, -44)], INK, 5)
    i.raw("</g>")
    i.ring(54, -96, 15, c=RED, w=3, fill=BLUSH)
    for k in range(8):
        t = k * math.pi / 4
        i.seg([(54 + 15 * math.cos(t), -96 + 15 * math.sin(t)), (54 + 23 * math.cos(t), -96 + 23 * math.sin(t))], RED, 3)


def digits(i):
    for k, t in enumerate(("0 1 1 0", "1 0 0 1", "0 1 0 1")):
        i.say(0, -82 + 34 * k, t, (TEAL, INK, TEAL)[k], 40)


def card_holes(i):
    i.poly([(-66, -92), (54, -92), (66, -80), (66, -14), (-66, -14)], OCHRE, 3.2, SAND)
    for r in range(4):
        for c in range(8):
            if (r * 5 + c * 3) % 4 < 2:
                i.poly([(-54 + 14.5 * c, -80 + 16 * r), (-48 + 14.5 * c, -80 + 16 * r), (-48 + 14.5 * c, -70 + 16 * r), (-54 + 14.5 * c, -70 + 16 * r)], INK, 1.6, INK)
    i.ring(0, -112, 13, c=TEAL, w=3.4)
    for k in range(8):
        t = k * math.pi / 4
        i.seg([(13 * math.cos(t), -112 + 13 * math.sin(t)), (20 * math.cos(t), -112 + 20 * math.sin(t))], TEAL, 4)


def tape(i):
    for k, t in enumerate("1011 0"):
        x = -78 + 26 * k
        i.poly([(x, -46), (x + 26, -46), (x + 26, -18), (x, -18)], INK, 2.8, YEL if k == 3 else "#fff")
        if t != " ":
            i.say(x + 13, -23, t, INK, 26)
    i.poly([(-18, -98), (44, -98), (44, -64), (22, -64), (13, -50), (4, -64), (-18, -64)], TEAL, 3.4, "#e3f2ef")
    i.dot(2, -81, 4, RED)
    i.dot(24, -81, 4, BLUE)


def bits(i):
    i.raw(f'<path d="M-84 -36H-60V-84H-36V-36H-12V-84H12V-84H30V-36H54V-84H84" fill="none" stroke="{SOFT}" stroke-width="2.4" stroke-dasharray="4 5"/>')
    r, p = i.r, []
    for x in range(-84, 85, 4):
        up = (-60 <= x < -36) or (-12 <= x < 30) or x >= 54
        p.append(f"{x} {(-84 if up else -36) + r.uniform(-9, 9):.1f}")
    i.raw(f'<path d="M{"L".join(p)}" fill="none" stroke="{TEAL}" stroke-width="3" stroke-linejoin="round"/>')


def net(i):
    p = [(-70, -30), (-46, -84), (-8, -48), (22, -104), (30, -14), (62, -66)]
    for a, b in ((0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (2, 4), (3, 5), (4, 5), (2, 5)):
        i.seg([p[a], p[b]], SOFT, 2.6)
    for (x, y), c in zip(p, (BLUE, TEAL, RED, OCHRE, VIOLET, GREEN)):
        i.poly([(x - 13, y - 11), (x + 13, y - 11), (x + 13, y + 7), (x - 13, y + 7)], c, 3, "#fff")
        i.seg([(x - 8, y + 12), (x + 8, y + 12)], c, 3)


def pages(i):
    for x, y, c in ((-60, -92, BLUE), (6, -112, RED), (38, -56, TEAL), (-36, -36, OCHRE)):
        i.poly([(x, y), (x + 38, y), (x + 38, y + 36), (x, y + 36)], c, 3, "#fff")
        for k in range(3):
            i.seg([(x + 7, y + 10 + 9 * k), (x + 30 - 6 * (k == 1), y + 10 + 9 * k)], c if k == 1 else SOFT, 2.4)
    for q in ([(-22, -78), (-6, -98), (6, -100)], [(44, -92), (60, -78), (58, -58)], [(38, -34), (18, -18), (2, -20)], [(-34, -36), (-50, -44), (-48, -56)]):
        i.arrow(q, INK, 2.4)


def layers(i):
    n = [(-66, 3), (-33, 5), (0, 5), (33, 4), (66, 2)]
    at = [[(x, -58 + 21 * (k - (m - 1) / 2)) for k in range(m)] for x, m in n]
    for a, b in zip(at, at[1:]):
        for p in a:
            for q in b:
                i.raw(f'<path d="M{p[0]} {p[1]}L{q[0]} {q[1]}" stroke="{SOFT}" stroke-width="1.1" opacity=".7"/>')
    for col, c in zip(at, (BLUE, TEAL, TEAL, TEAL, RED)):
        for p in col:
            i.ring(*p, 7, c=c, w=2.6, fill="#fff", wob=.2)


def talk(i):
    i.path([(-74, -112), (10, -114), (18, -76), (-34, -72), (-52, -54), (-52, -72), (-76, -76)], BLUE, 3.2, "#eef5fa", True, wob=.4)
    i.path([(74, -62), (-6, -64), (-12, -26), (40, -24), (56, -6), (56, -24), (78, -28)], TEAL, 3.2, "#e3f2ef", True, wob=.4)
    i.say(-30, -84, "why?", INK, 28)
    i.say(34, -36, "perhaps …", INK, 25)


# from the old landscape: (drawing, its frame there: x, y, width, height)
OLD = {
    "own": (B.own, 1400, 980, 356, 162), "ode": (B.ode, 912, 560, 572, 288), "balloon": (B.shapes, 424, 62, 190, 262), "mountain": (B.optimization, 1056, 108, 618, 506),
    "butterfly": (B.motion, 974, 82, 226, 184), "dandelion": (B.chance, 434, 232, 416, 362), "paradise": (B.paradise, 1130, 22, 430, 262), "easel": (B.limits, 2030, 50, 242, 214),
    "tree": (B.learning, 1782, 280, 210, 334), "cells": (B.cells, 543, 524, 217, 218), "plant": (B.plants, 130, 285, 340, 700), "fox": (B.evolution, 998, 842, 372, 140),
    "mill": (B.metabolism, 543, 786, 217, 218), "fish": (B.patterns, 1386, 702, 496, 312), "table": (B.society, 477, 376, 270, 155), "village": (B.agents, 598, 422, 389, 214),
}
# station: (drawing, height or None for one of the new ones, shift to the side, size of a new one)
LOOK = {
    "aristotle": (cart, None, -6, .9), "newton": ("ode", 104, 0, 0), "fourier": (sun, None, 0, .9), "maxwell": (wave, None, 0, .9), "poincare": ("balloon", 136, 0, 0), "einstein": (clocks, None, 0, .95),
    "noether": (flake, None, 0, .95), "heisenberg": (atom, None, 0, .95), "lorenz": ("butterfly", 118, 0, 0), "ligo": (ripples, None, 0, .95),
    "ishango": (bone, None, 0, .85), "euclid": (euclid, None, 0, .95), "brahmagupta": (zero, None, 0, .95), "khwarizmi": ("own", 72, 6, 0), "euler": (bridges, None, 0, .85), "galois": (pentagon, None, 0, .95),
    "riemann": (sphere, None, 0, .95), "cantor": ("paradise", 100, 0, 0), "hilbert": (list23, None, 0, .95), "godel": ("easel", 132, 0, 0), "grothendieck": (risen, None, 0, .95), "wiles": (cubes, None, 0, .95),
    "socrates": (asking, None, 0, .9), "haytham": (darkroom, None, 0, .9), "galileo": (telescope, None, -8, .85), "pascal": ("dandelion", 128, 0, 0), "hume": (sunrise, None, 0, 1), "popper": (swans, None, 0, .9), "wald": (enough, None, 0, .95), "repeat": (twice, None, 0, .95),
    "chick": (egg, None, 0, .95), "hooke": ("cells", 122, 0, 0), "ingenhousz": ("plant", 156, 0, 0), "darwin": ("fox", 60, 0, 0), "menten": ("mill", 122, 0, 0), "turing": ("fish", 92, 0, 0), "dna": (helix, None, 0, .95),
    "hatch": (cane, None, 0, .85), "toggle": (switch, None, -8, .8), "crispr": (scissors, None, 0, .9), "alphafold": (fold, None, 0, .95),
    "plato": ("table", 90, 0, 0), "khaldun": (tent, None, 0, .82), "gutenberg": (press, None, 0, .95), "condorcet": (ballot, None, 0, 1), "hegel": (opposites, None, 0, 1), "kermack": (chain, None, 6, .9),
    "dantzig": ("mountain", 126, 0, 0), "schelling": ("village", 88, 0, 0), "axelrod": (hands, None, 0, 1), "social": (phone, None, 0, .95), "tishkoff": (cow, None, 0, .85), "vaccine": (needle, None, 0, .95),
    "leibniz": (digits, None, 0, .95), "lovelace": (card_holes, None, 0, .9), "computer": (tape, None, 0, .9), "shannon": (bits, None, 0, .9), "rosenblatt": ("tree", 134, 0, 0), "internet": (net, None, 0, .95),
    "web": (pages, None, 0, .95), "deep": (layers, None, 0, .95), "language": (talk, None, 0, .95),
}


def picture(sid, x, y):
    what, h, dx, size = LOOK[sid]
    a = Art(sum(map(ord, sid)))
    if h is None:
        what(a)
        return f'<g transform="translate({x + dx:.0f} {y:.0f}) scale({size or 1})">{"".join(a.b)}</g>', 180, 150
    draw, ox, oy, w, hh = OLD[what]
    draw(a)
    s = h / hh
    free = ' overflow="visible"' if what == "plant" else ""  # its leaves reach further than its frame
    return f'<svg{free} x="{x + dx - w * s / 2:.1f}" y="{y - h:.1f}" width="{w * s:.1f}" height="{h}" viewBox="{ox} {oy} {w} {hh}">{"".join(a.b)}</svg>', w * s, h


def ribbon(river, x0, x1, extra=0.0):
    xs = [x0 + (x1 - x0) * k / 110 for k in range(111)]
    up = [f"{x:.1f} {bed(river, x) - broad(x) - extra:.1f}" for x in xs]
    down = [f"{x:.1f} {bed(river, x) + broad(x) + extra:.1f}" for x in reversed(xs)]
    return "M" + "L".join(up + down) + f"Q{x0 - 16} {bed(river, x0):.1f} {up[0]}Z"


def spring(river, ask):
    """A hill with a source, and the question above it."""
    a, y, c = Art(len(ask)), ROW[river], HUE[river]
    a.path([(20, y + 78), (70, y + 34), (150, y - 2), (236, y - 14), (300, y - 6), (356, y + 26), (384, y + 78)], c, 3, WASH[river])
    for x, h in ((96, 26), (120, 34), (58, 22)):
        a.path([(x, y + 44), (x, y + 44 - h)], OCHRE, 3)
        a.ring(x, y + 40 - h, 9, 14, GREEN, 2.4, LEAF, 9)
    for k, (x, dy) in enumerate(((286, 16), (300, 5), (316, 15))):  # stones round the source
        a.ring(x, y + dy, 11, 8, SOFT, 2.4, "#e9edf1", 8)
    words, lines = ask.split(), [[]]
    for w in words:
        if len(" ".join(lines[-1] + [w])) > 15:
            lines.append([])
        lines[-1].append(w)
    top = y - 38 - 44 * (len(lines) - 1)
    t = "".join(f'<text x="34" y="{top + 44 * k}">{" ".join(w)}</text>' for k, w in enumerate(lines))
    return (f'<a class="spring" href="questions.html" data-river="{river}" aria-label="{ask} Follow this question through time"><rect class="hit" x="14" y="{y - 130}" width="372" height="214"/>'
            f'{"".join(a.b)}<rect class="halo" x="22" y="{top - 40}" width="{max(len(" ".join(w)) for w in lines) * 19 + 26}" height="{44 * len(lines) + 12}" rx="14"/><g font-family="Caveat, cursive" font-weight="700" font-size="49" fill="{INK}">{t}</g>'
            + "".join(f'<path class="ask" d="M34 {top + 44 * k + 11}h{len(" ".join(w)) * 18}" stroke="{RED}" stroke-width="3.4" stroke-dasharray="1 9" stroke-linecap="round"/>' for k, w in enumerate(lines) if k == len(lines) - 1) + "</a>")


def sea():
    a = Art(9)
    edge = [(SEA + 22 * math.sin(y / 74) + 9 * math.sin(y / 31), y) for y in range(-10, H + 20, 18)]
    a.raw(f'<path d="M{"L".join(f"{x:.1f} {y}" for x, y in edge)}L{W + 1400} {H + 10}L{W + 1400} -10Z" fill="{WATER}" stroke="{BLUE}" stroke-width="3.4"/>')
    for k in range(22):
        x, y = SEA + 62 + (k * 83) % 150, 50 + k * 77
        if not 700 < y < 1010:
            a.path([(x - 24, y), (x - 12, y - 8), (x, y), (x + 12, y - 8), (x + 24, y)], BLUE, 2.4, o=.7)
    m, h = SEA + 142, 840
    a.raw('<g>')
    a.path([(m - 44, h), (m - 28, h + 24), (m + 18, h + 24), (m + 36, h - 2), (m - 4, h + 6)], INK, 3.4, SAND, True)
    a.seg([(m - 5, h + 6), (m - 5, h - 66)], INK, 3.4)
    a.path([(m - 1, h - 62), (m + 32, h - 12), (m - 1, h - 8)], RED, 3, BLUSH, True)
    a.person(m - 21, h + 6, BLUE, .8)
    a.raw('<animateTransform class="runner" attributeName="transform" type="translate" values="0 0;5 -5;0 0;-5 -4;0 0" dur="7s" repeatCount="indefinite"/></g>')
    words = "".join(f'<text x="{m}" y="{h + 82 + 42 * k}" text-anchor="middle">{t}</text>' for k, t in enumerate(("What", "nobody", "knows yet")))
    return (f'<a class="sea" href="shore.html" aria-label="What nobody knows yet: go to the shore"><rect class="hit" x="{SEA - 20}" y="0" width="{W - SEA + 20}" height="{H}"/>{"".join(a.b)}'
            f'<rect class="halo" x="{m - 76}" y="{h + 44}" width="152" height="136" rx="14"/><g font-family="Caveat, cursive" font-weight="700" font-size="44" fill="{INK}">{words}</g></a>')


def build(repo):
    global SEA, W
    repo = Path(repo).resolve()
    D = json.loads(subprocess.run(["node", "-e", "const R=require(process.argv[1]);console.log(JSON.stringify({rivers:R.RIVERS,streams:R.STREAMS,end:R.END,x:Object.fromEntries(R.all.map(s=>[s.id,R.xOf(s.year)])),eras:R.ERAS.map((e,i)=>({...e,x:R.xOf(e.from),to:R.ERAS[i+1]?R.xOf(R.ERAS[i+1].from):R.END})),ticks:[[-18000,'20 000 years ago'],[600,'600'],[1000,'1000'],[1700,'1700'],[1750,'1750'],[1800,'1800'],[1850,'1850'],[1900,'1900'],[1920,'1920'],[1940,'1940'],[1960,'1960'],[1980,'1980'],[2000,'2000'],[2010,'2010'],[2020,'2020']].map(([y,t])=>[R.xOf(y),t])}))", str(repo / "app/rivers.js")], capture_output=True, text=True, check=True).stdout)
    X, SEA = D["x"], round(D["end"]) + 36
    W = SEA + 280
    home = {s["id"]: r["id"] for r in D["rivers"] for s in r["stations"]}
    back = Art(4)
    for k, r in enumerate(ROW):  # a pale valley for every question
        y, n = ROW[r], range(-20, SEA + 60, 260)
        back.path([(x, y + 48 + 9 * math.sin(x / 210 + k)) for x in n] + [(x, y + 116 + 5 * math.sin(x / 300 + k)) for x in reversed(n)], WASH[r], 1, WASH[r], True, wob=0)
    for k in range(70):  # a few trees and tufts, never where words stand
        r = list(ROW)[k % 6]
        x = 450 + back.r.random() * (SEA - 560)
        if min(abs(x - X[s]) for s in X if home[s] == r) < 100:
            continue
        y = ROW[r] + 62 + back.r.random() * 26
        if back.r.random() < .5:
            back.seg([(x, y), (x, y - 20)], OCHRE, 3)
            back.ring(x, y - 30, 11, 15, GREEN, 2.2, LEAF, 9)
        else:
            for d in (-5, 0, 5):
                back.seg([(x + d, y), (x + d * 1.8, y - 11)], GREEN, 2.2)
    ages = ""
    for k, e in enumerate(D["eras"]):  # the ages, as ribbons along the top and pale lines down the picture
        a, b = (400 if k == 0 else e["x"]), e["to"]
        tint = ("#e9eef2", "#dcebe4", "#fbe9b0", "#d3e5f2", "#f1e6f2", "#ffe48a", "#cfe0f3", "#dff0ea", "#f6ddd2", "#e6dcf2")[k]
        t, wide = e["name"], b - a
        if k == 0:
            a, b = 20, D["eras"][2]["x"]  # the first two ages are short on paper: their names share one ribbon
            t, wide = "First signs, then the age of proof", b - a
        if k == 1:
            continue
        size = min(44, wide / len(t) / .43)
        ages += (f'<path d="M{a + 4:.0f} 26H{b - 4:.0f}L{b + 14:.0f} 56L{b - 4:.0f} 86H{a + 4:.0f}L{a + 22:.0f} 56Z" fill="{tint}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
                 f'<text x="{(a + b) / 2 + 8:.0f}" y="{56 + size * .3:.0f}" text-anchor="middle" font-family="Caveat, cursive" font-weight="700" font-size="{size:.0f}" fill="{INK}">{t}</text>'
                 + (f'<path d="M{a + 4:.0f} 98V{H - 74}" stroke="{SOFT}" stroke-width="1.6" stroke-dasharray="2 11" stroke-linecap="round"/>' if k else ""))
    dry, water, runners = "", "", Art(3)
    for r in ROW:
        dry += f'<path d="{ribbon(r, 316, SEA + 30)}" fill="#fff" fill-opacity=".7" stroke="{SOFT}" stroke-width="2" stroke-dasharray="2 9" stroke-linecap="round"/>'
        water += f'<g data-river="{r}"><path d="{ribbon(r, 316, SEA + 30)}" fill="{WATER}" stroke="{HUE[r]}" stroke-width="3.6" stroke-linejoin="round"/>'
        a = Art(8)
        for x in range(430, SEA - 30, 118):
            a.path([(x, bed(r, x) + 2), (x + 11, bed(r, x + 11) - 2), (x + 22, bed(r, x + 22) + 2)], BLUE, 1.8, o=.5)
        water += "".join(a.b) + "</g>"
        B.run(runners, [(x, bed(r, x)) for x in range(320, SEA + 30, 60)], 80, f'<path d="M-13 -3L13 -3L7 6L-7 6Z" fill="{HUE[r]}"/><path d="M0 -4V-22L12 -8Z" fill="#fff" stroke="{HUE[r]}" stroke-width="2.4" stroke-linejoin="round"/>', 3)
    streams, banks = "", ""
    rows = list(ROW)
    for a, b, _why in D["streams"]:  # one question feeds another, where the two rivers are neighbours
        if abs(rows.index(home[a]) - rows.index(home[b])) != 1:
            continue
        xa, xb = X[a] + 86, X[b] - 86
        if xb - xa > 600:  # too far apart to draw; the card tells it
            continue
        ya, yb = bed(home[a], xa), bed(home[b], xb)
        m = (ya + yb) / 2
        s = 1 if yb > ya else -1
        way = f"M{xa - 18:.0f} {ya + 4 * s:.0f}C{xa + 34:.0f} {ya + 34 * s:.0f} {xa - 6:.0f} {m - 50 * s:.0f} {(xa + xb) / 2:.0f} {m:.0f}S{xb - 34:.0f} {yb - 46 * s:.0f} {xb + 22:.0f} {yb - 2 * s:.0f}"
        banks += f'<path d="{way}" fill="none" stroke="{HUE[home[a]]}" stroke-width="19"/>'
        streams += f'<path d="{way}" fill="none" stroke="{WATER}" stroke-width="13" stroke-linecap="round"/>'
    stops = ""
    for r in D["rivers"]:
        for s in r["stations"]:
            x = X[s["id"]]
            y = bed(r["id"], x)
            art, w, h = picture(s["id"], x, y - broad(x) - 9)
            when = s["when"].replace("about ", "")
            ww = max(len(s["tag"]) * 15, len(when) * 12.5, 80)
            low = y + broad(x)
            stops += (f'<a class="place" href="{s.get("href") or "index.html#place-" + s["place"]}" data-id="{s["id"]}" data-x="{x:.0f}" data-at="{x:.0f} {y:.0f}" data-box="{x - 270:.0f} {y - 225:.0f} 540 390" aria-label="{s["when"]}, {s["who"]}: {s["q"]}">'
                      f'<rect class="hit" x="{x - 78:.0f}" y="{y - h - 24:.0f}" width="156" height="{h + 112:.0f}"/>{art}'
                      f'<circle class="stone" cx="{x:.0f}" cy="{y:.0f}" r="13" fill="{YEL}" stroke="{INK}" stroke-width="3"/>'
                      f'<rect class="halo" x="{x - ww / 2 - 8:.0f}" y="{low + 6:.0f}" width="{ww + 16:.0f}" height="62" rx="12"/>'
                      f'<text class="when" x="{x:.0f}" y="{low + 29:.0f}" text-anchor="middle">{when}</text><text class="tag" x="{x:.0f}" y="{low + 60:.0f}" text-anchor="middle">{s["tag"]}</text></a>')
    axis = f'<path d="M430 {H - 50}H{SEA - 24}" stroke="{SOFT}" stroke-width="2.4"/>' + "".join(f'<path d="M{x:.0f} {H - 58}v16" stroke="{SOFT}" stroke-width="2.4"/><text x="{x:.0f}" y="{H - 16}" text-anchor="middle">{t}</text>' for x, t in D["ticks"])
    svg = (f'<svg id="map" data-kind="time" data-size="{W} {H}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="group" aria-label="Six questions as rivers that run through time into the sea of what nobody knows yet">'
           f'<defs><clipPath id="grown"><rect id="grown-to" x="0" y="-10" width="{W}" height="{H + 20}"/></clipPath></defs>'
           f'<g aria-hidden="true">{"".join(back.b)}{ages}{dry}<g clip-path="url(#grown)">{banks}{water}{streams}{"".join(runners.b)}</g><g class="axis">{axis}</g></g>'
           + sea() + "".join(spring(r["id"], r["ask"]) for r in D["rivers"]) + stops + "</svg>\n")
    svg = re.sub(r"(\d+\.\d)\d+", r"\1", svg)
    (repo / "app/time.svg").write_text(svg)
    return svg


if __name__ == "__main__":
    print(len(build(sys.argv[1])) // 1024, "KB")
