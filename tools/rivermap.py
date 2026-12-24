"""The map on FokoLab's start page: four old questions, four rivers through time, one sea of what nobody knows yet.

    python3 tools/rivermap.py path/of/the/platform/repository     # writes app/map.svg there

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

W, H = 2340, 1350
ROW = {"moves": 214, "know": 520, "alive": 830, "together": 1138}
HUE = {"moves": BLUE, "know": VIOLET, "alive": GREEN, "together": OCHRE}
WASH = {"moves": "#eef5fa", "know": "#f6f0f7", "alive": "#edf5f0", "together": "#faf5e8"}
SEA = 2150


def bed(river, x):
    """The middle of a river at distance x: a calm meander that leaves the hills and ends in the sea."""
    k = list(ROW).index(river)
    calm = min(1, max(0, (x - 330) / 160))
    return ROW[river] + calm * (13 * math.sin(x / 118 + 1.7 * k) + 7 * math.sin(x / 61 + k))


def broad(x):
    return 8 + 15 * min(1, max(0, (x - 330) / 1500))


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


# from the old landscape: (drawing, its frame there: x, y, width, height)
OLD = {
    "own": (B.own, 1400, 980, 356, 162), "ode": (B.ode, 912, 560, 572, 288), "balloon": (B.shapes, 424, 62, 190, 262), "mountain": (B.optimization, 1056, 108, 618, 506),
    "butterfly": (B.motion, 974, 82, 226, 184), "dandelion": (B.chance, 434, 232, 416, 362), "paradise": (B.paradise, 1130, 22, 430, 262), "easel": (B.limits, 2030, 50, 242, 214),
    "tree": (B.learning, 1782, 280, 210, 334), "cells": (B.cells, 543, 524, 217, 218), "plant": (B.plants, 130, 285, 340, 700), "fox": (B.evolution, 998, 842, 372, 140),
    "mill": (B.metabolism, 543, 786, 217, 218), "fish": (B.patterns, 1386, 702, 496, 312), "table": (B.society, 477, 376, 270, 155), "village": (B.agents, 598, 422, 389, 214),
}
# station: (drawing, height or None for one of the new ones, shift to the side, size of a new one)
LOOK = {
    "aristotle": (cart, None, -26, .9), "khwarizmi": ("own", 80, 22, 0), "newton": ("ode", 118, 0, 0), "fourier": (sun, None, 0, 0), "poincare": ("balloon", 148, 0, 0), "vanderpol": (heart, None, 0, 0), "dantzig": ("mountain", 136, -14, 0), "lorenz": ("butterfly", 120, 14, 0),
    "ishango": (bone, None, 0, 0), "euclid": (euclid, None, 0, 0), "haytham": (darkroom, None, 0, .9), "pascal": ("dandelion", 140, -10, 0), "hume": (sunrise, None, 22, .9), "cantor": ("paradise", 146, 0, 0), "godel": ("easel", 146, 0, 0), "rosenblatt": ("tree", 136, 0, 0),
    "chick": (egg, None, 0, 0), "hooke": ("cells", 132, -12, 0), "ingenhousz": ("plant", 178, 6, 0), "darwin": ("fox", 80, 0, 0), "menten": ("mill", 134, 0, 0), "turing": ("fish", 106, -30, 0), "hatch": (cane, None, 16, .82), "toggle": (switch, None, 0, 0),
    "plato": ("table", 118, 0, 0), "khaldun": (tent, None, 0, 0), "condorcet": (ballot, None, -30, 0), "hegel": (opposites, None, 34, 0), "kermack": (chain, None, 0, 0), "schelling": ("village", 86, -22, 0), "axelrod": (hands, None, 4, .9), "tishkoff": (cow, None, 22, .8),
}
SHIFT = {"condorcet": -26, "hegel": 34, "hume": 18, "pascal": -10, "schelling": -16, "axelrod": 6}  # words of close neighbours step aside


def picture(sid, x, y):
    what, h, dx, size = LOOK[sid]
    a = Art(sum(map(ord, sid)))
    if h is None:
        what(a)
        return f'<g transform="translate({x + dx:.0f} {y:.0f}) scale({size or 1})">{"".join(a.b)}</g>', 180, 150
    draw, ox, oy, w, hh = OLD[what]
    a.labels = what not in ("paradise",)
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
    for x, y in ((2226, 60), (2282, 178), (2210, 330), (2292, 420), (2222, 905), (2290, 1010), (2216, 1120), (2286, 1230), (2240, 1312), (2300, 800)):
        a.path([(x - 24, y), (x - 12, y - 8), (x, y), (x + 12, y - 8), (x + 24, y)], BLUE, 2.4, o=.7)
    a.raw('<g>')
    a.path([(2206, 560), (2222, 584), (2268, 584), (2286, 558), (2246, 566)], INK, 3.4, SAND, True)
    a.seg([(2245, 566), (2245, 494)], INK, 3.4)
    a.path([(2249, 498), (2282, 548), (2249, 552)], RED, 3, BLUSH, True)
    a.person(2229, 566, BLUE, .8)
    a.raw(f'<animateTransform class="runner" attributeName="transform" type="translate" values="0 0;5 -5;0 0;-5 -4;0 0" dur="7s" repeatCount="indefinite"/></g>')
    words = "".join(f'<text x="2252" y="{y}" text-anchor="middle">{t}</text>' for y, t in ((646, "What"), (686, "nobody"), (726, "knows yet")))
    return (f'<a class="sea" href="shore.html" aria-label="What nobody knows yet: go to the shore"><rect class="hit" x="{SEA - 20}" y="0" width="{W - SEA + 20}" height="{H}"/>{"".join(a.b)}'
            f'<rect class="halo" x="2178" y="608" width="150" height="132" rx="14"/><g font-family="Caveat, cursive" font-weight="700" font-size="42" fill="{INK}">{words}</g></a>')


def build(repo):
    repo = Path(repo).resolve()
    D = json.loads(subprocess.run(["node", "-e", "const R=require(process.argv[1]);console.log(JSON.stringify({rivers:R.RIVERS,streams:R.STREAMS,x:Object.fromEntries(R.all.map(s=>[s.id,R.xOf(s.year)])),ticks:[[-18000,'20 000 years ago'],[-400,'400 BC'],[1000,'1000'],[1500,'1500'],[1700,'1700'],[1800,'1800'],[1850,'1850'],[1900,'1900'],[1930,'1930'],[1960,'1960'],[1980,'1980'],[2000,'2000']].map(([y,t])=>[R.xOf(y),t])}))", str(repo / "app/rivers.js")], capture_output=True, text=True, check=True).stdout)
    X = D["x"]
    home = {s["id"]: r["id"] for r in D["rivers"] for s in r["stations"]}
    back = Art(4)
    for r, y in ROW.items():  # a pale valley for every question
        back.path([(-20, y + 96), (260, y + 40), (560, y + 58), (900, y + 36), (1300, y + 60), (1700, y + 38), (2060, y + 56), (2200, y + 50), (2200, y + 128), (1500, y + 134), (800, y + 126), (-20, y + 134)], WASH[r], 1, WASH[r], True)
    for k in range(34):  # a few trees and tufts, never where words stand
        r = list(ROW)[k % 4]
        x = 430 + back.r.random() * 1650
        if min(abs(x - X[s]) for s in X if home[s] == r) < 92:
            continue
        y = ROW[r] + 60 + back.r.random() * 26
        if back.r.random() < .5:
            back.seg([(x, y), (x, y - 20)], OCHRE, 3)
            back.ring(x, y - 30, 11, 15, GREEN, 2.2, LEAF, 9)
        else:
            for d in (-5, 0, 5):
                back.seg([(x + d, y), (x + d * 1.8, y - 11)], GREEN, 2.2)
    dry, water, runners = "", "", Art(3)
    for r in ROW:
        dry += f'<path d="{ribbon(r, 316, SEA + 30)}" fill="#fff" fill-opacity=".7" stroke="{SOFT}" stroke-width="2" stroke-dasharray="2 9" stroke-linecap="round"/>'
        water += f'<g data-river="{r}"><path d="{ribbon(r, 316, SEA + 30)}" fill="{WATER}" stroke="{HUE[r]}" stroke-width="3.6" stroke-linejoin="round"/>'
        a = Art(8)
        for n in range(24):
            x = 430 + n * 72
            a.path([(x, bed(r, x) + 2), (x + 11, bed(r, x + 11) - 2), (x + 22, bed(r, x + 22) + 2)], BLUE, 1.8, o=.5)
        water += "".join(a.b) + "</g>"
        B.run(runners, [(x, bed(r, x)) for x in range(320, SEA + 30, 60)], 46, f'<path d="M-13 -3L13 -3L7 6L-7 6Z" fill="{HUE[r]}"/><path d="M0 -4V-22L12 -8Z" fill="#fff" stroke="{HUE[r]}" stroke-width="2.4" stroke-linejoin="round"/>', 2)
    streams, banks = "", ""
    for a, b, _why in D["streams"]:  # one question feeds another
        xa, xb = X[a] + 74, {"cantor": X[b] - 122, "turing": X[b] - 122, "axelrod": 1412}[b]
        ya, yb = bed(home[a], xa), bed(home[b], xb)
        m = (ya + yb) / 2
        way = f"M{xa - 18:.0f} {ya + 4:.0f}C{xa + 34:.0f} {ya + 34:.0f} {xa - 16:.0f} {m - 50:.0f} {(xa + xb) / 2:.0f} {m:.0f}S{xb - 44:.0f} {yb - 46:.0f} {xb + 22:.0f} {yb - 2:.0f}"
        banks += f'<path d="{way}" fill="none" stroke="{HUE[home[a]]}" stroke-width="19"/>'
        streams += f'<path d="{way}" fill="none" stroke="{WATER}" stroke-width="13" stroke-linecap="round"/>'
    stops = ""
    for r in D["rivers"]:
        for s in r["stations"]:
            x = X[s["id"]]
            y = bed(r["id"], x)
            art, w, h = picture(s["id"], x, y - broad(x) - 9)
            wx = x + SHIFT.get(s["id"], 0)
            ww = max(len(s["tag"]) * 14.5, len(s["when"].replace("about ", "")) * 11, 78)
            when = s["when"].replace("about ", "").replace(" years ago", " years ago")
            stops += (f'<a class="place" href="{s["href"]}" data-id="{s["id"]}" data-x="{x:.0f}" data-at="{x:.0f} {y:.0f}" data-box="{x - 270:.0f} {y - 225:.0f} 540 390" aria-label="{s["when"]}, {s["who"]}: {s["q"]}">'
                      f'<rect class="hit" x="{x - max(w, 100) / 2:.0f}" y="{y - h - 24:.0f}" width="{max(w, 100):.0f}" height="{h + 116:.0f}"/>{art}'
                      f'<circle class="stone" cx="{x:.0f}" cy="{y:.0f}" r="13" fill="{YEL}" stroke="{INK}" stroke-width="3"/>'
                      f'<rect class="halo" x="{wx - ww / 2 - 8:.0f}" y="{y + broad(x) + 8:.0f}" width="{ww + 16:.0f}" height="58" rx="12"/>'
                      f'<text class="when" x="{wx:.0f}" y="{y + broad(x) + 29:.0f}" text-anchor="middle">{when}</text><text class="tag" x="{wx:.0f}" y="{y + broad(x) + 58:.0f}" text-anchor="middle">{s["tag"]}</text></a>')
    axis = f'<path d="M400 1298H2126" stroke="{SOFT}" stroke-width="2.4"/>' + "".join(f'<path d="M{x:.0f} 1290v16" stroke="{SOFT}" stroke-width="2.4"/><text x="{x:.0f}" y="1332" text-anchor="middle">{t}</text>' for x, t in D["ticks"])
    svg = (f'<svg id="map" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="group" aria-label="Four questions as rivers that run through time into the sea of what nobody knows yet">'
           f'<defs><clipPath id="grown"><rect id="grown-to" x="0" y="-10" width="{W}" height="{H + 20}"/></clipPath></defs>'
           f'<g aria-hidden="true">{"".join(back.b)}{dry}<g clip-path="url(#grown)">{banks}{water}{streams}{"".join(runners.b)}</g><g class="axis">{axis}</g></g>'
           + sea() + "".join(spring(r["id"], r["ask"]) for r in D["rivers"]) + stops + "</svg>\n")
    svg = re.sub(r"(\d+\.\d)\d+", r"\1", svg)
    (repo / "app/map.svg").write_text(svg)
    return svg


if __name__ == "__main__":
    print(len(build(sys.argv[1])) // 1024, "KB")
