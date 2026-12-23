"""The picture on the start page and the graphical abstract of every project.

home(links, tall) is one zoom: a plant, inside its leaf, inside a cell, one enzyme. Every part is a link to a project.
abstract(slug) tells a project from left to right: what is alive, how the model sees it, what comes out.
Curves come from tools/curves.json (computed by FokoLab). Everything else is a sketch.
"""
import math
import random

import bigmap
from bigmap import BLUSH, LEAF, LILAC, SAND, SOIL, TAU, WATER, Art
from ink import BLUE, C, GREEN, INK, OCHRE, RED, SOFT, TEAL, VIOLET, YEL

HAND = 'font-family="Caveat, cursive" font-weight="700"'


def part(draw, x, y, s=1.0, ox=0, oy=0, seed=4):
    """A drawing made around (ox, oy), placed with that point at (x, y)."""
    a = Art(seed)
    draw(a)
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s}) translate({-ox} {-oy})">{"".join(a.b)}</g>'


def plant(i):
    bigmap.roots(i)
    bigmap.plants(i)


def set_plant(x, y, s, seed=4):
    """The plant of the map with its foot at (x, y); s = 1 is a shoot 540 high."""
    return part(plant, x, y, s / 1.2, bigmap.PX, bigmap.PY, seed)


def ring_leaf(i, x=0, y=0, r=128):
    """A leaf cut across: two skins, veins with their two rings of cells, a pore."""
    i.ring(x, y, r, c=GREEN, w=6, fill="#eef6f1", n=16, wob=.8)
    for dy in (-74, 74):
        L = math.sqrt(r * r - 74 * 74) - 7
        cut = (18, 0) if dy > 0 else (0, 0)
        for s in (-1, 1):
            i.seg([(x + s * (cut[0] if dy > 0 else 0), y + dy), (x + s * L * .6, y + dy + 2), (x + s * L, y + dy)], GREEN, 4)
    for s in (-1, 1):
        i.ring(x + s * 10, y + 76, 7, 13, GREEN, 3, LEAF, 8, wob=.3)
    for cx in (x - 58, x + 58):
        i.ring(cx, y - 2, 13, c=BLUE, w=2.8, fill=WATER, n=9, wob=.5)
        for k in range(8):
            i.ring(cx + 25 * math.cos(k * .785), y - 2 + 25 * math.sin(k * .785), 9, c=GREEN, w=2.4, fill="#a9cdbf", n=8, wob=.4)
        for k in range(12):
            i.ring(cx + 44 * math.cos(k * .5236), y - 2 + 44 * math.sin(k * .5236), 9.6, c=GREEN, w=1.9, fill="#e2f0e9", n=8, wob=.4)


def enzyme(i, x=0, y=0, r=113):
    """One enzyme in its lens: the chain goes in, two carbons are added at every turn."""
    i.ring(x, y, r, c=OCHRE, w=6, fill=SAND, n=16, wob=.8)
    i.path([(x + 8, y - 52), (x + 60, y - 38), (x + 74, y + 10), (x + 48, y + 56), (x - 6, y + 60), (x - 30, y + 36), (x + 2, y + 16), (x + 34, y + 2), (x + 2, y - 12), (x - 28, y - 30)], RED, 4, "#f0b79f", True, wob=.8)
    pts = [(x - 92 + 15 * k, y + (9 if k % 2 else -7)) for k in range(8)]
    i.path(pts, INK, 3.8, wob=.3)
    for q in pts:
        i.dot(*q, 5.6, INK)
    i.arrow([(x - 40, y - 62), (x, y - 84), (x + 44, y - 74)], OCHRE, 3.4)
    i.raw(f'<text x="{x - 50}" y="{y - 58}" text-anchor="middle" font-size="28" fill="{OCHRE}" {HAND}>+2</text>')


def curve_plot(i, box, lim, series, ticks, xl, yl, w=5):
    i.axes(*box, ticks=ticks)
    for xs, ys, c in series:
        i.curve(xs, ys, box, lim, c, w)
    x, y, W, H = box
    i.say(x + W / 2, y + H + 68, xl, INK, 30)
    i.say(x - 14, y - 18, yl, INK, 30, "start")


def hill(i, W, y, c=GREEN, fill="#f0f6f1", H=900, wave=10):
    pts = [(-300 + k * (W + 600) / 12, y + wave * math.sin(k * 1.3)) for k in range(13)]
    i.path(pts + [(W + 300, H + 300), (-300, H + 300)], "none", 0, fill, True, wob=0)
    i.path(pts, c, 3.6, wob=0)


def home(links, tall=False):
    W, H = (760, 1300) if tall else (1500, 684)
    pos = dict(plant=(560, 690, .98), leaf=(212, 190, 1.18), cell=(196, 600, 1.12), enzyme=(214, 994, 1.12), book=(548, 1120, .92)) if tall else dict(plant=(1240, 520, .76), leaf=(890, 226, 1.12), cell=(540, 252, 1.02), enzyme=(200, 284, 1.0), book=(660, 556, .74))
    back = Art(8)
    gy = pos["plant"][1]
    if tall:
        back.ring(690, 80, 38, c=OCHRE, w=4, fill=YEL)
    else:
        bigmap.cloud(back, 1050, 70, .8)
        bigmap.cloud(back, 360, 74, .7)
        back.ring(1436, 70, 36, c=OCHRE, w=4, fill=YEL)
    sx, sy = (690, 80) if tall else (1436, 70)
    for k in range(9):
        a = k * TAU / 9
        back.seg([(sx + 50 * math.cos(a), sy + 50 * math.sin(a)), (sx + 66 * math.cos(a), sy + 66 * math.sin(a))], OCHRE, 3.6)
    top = [(-60, gy + 34), (W * .3, gy + (44 if tall else 0)), (W * .62, gy + 14), (W * .8, gy), (W + 60, gy - 6)] if not tall else [(330, gy + 20), (420, gy + 6), (560, gy), (820, gy - 4)]
    if tall:
        back.path(top + [(860, gy + 250), (620, gy + 282), (400, gy + 210), (322, gy + 90)], "none", 0, SOIL, True, wob=0)
        back.path(top, OCHRE, 4)
    else:
        hill(back, W, 470, H=H, wave=12)
        back.path([(940, 760), (1000, 610), (1090, 545), (1180, 522), (1290, 520), (1580, 516), (1580, 760), (1000, 760)], "none", 0, SOIL, True, wob=0)
        back.path([(940, 760), (1000, 610), (1090, 545), (1180, 522), (1290, 520), (1580, 516)], OCHRE, 4)
        for x, y, s, f in ((352, 474, .7, 1), (394, 480, .5, 1), (40, 478, .6, 0), (440, 484, .5, 0), (962, 486, .55, 0)):
            bigmap.tree(back, x, y, s, f)
    cone = Art(2)

    def look(a, ra, b, rb, c):
        """Two dotted lines that lead from a small spot to the lens that enlarges it."""
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d
        for s in (-1, 1):
            cone.path([(a[0] + nx * ra * s, a[1] + ny * ra * s), (b[0] + nx * rb * s, b[1] + ny * rb * s)], c, 3.4, dash="2 10", wob=0)
        cone.ring(*a, ra, c=c, w=3.4, n=10, wob=.4)
    (px, py, ps), (lx, ly, ls), (cx, cy, cs), (ex, ey, es), (bx, by, bs) = (pos[k] for k in ("plant", "leaf", "cell", "enzyme", "book"))
    spot = (px - 98 * ps, py - 300 * ps)
    look(spot, 15, (lx, ly), 120 * ls, GREEN)
    look((lx - 58 * ls - (0 if tall else 42 * ls), ly + (42 * ls if tall else -2)), 13, (cx, cy), 106 * cs, VIOLET)
    look((cx - 34 * cs, cy + 62 * cs), 12, (ex, ey), 106 * es, OCHRE)

    def door(slug, body, x, y, name, size, hit):
        a, b, w, h = hit
        return (f'<a class="spot" href="{links[slug]}" aria-label="{name}, {size}"><rect x="{a:.0f}" y="{b:.0f}" width="{w}" height="{h}" fill="#fff" fill-opacity="0"/>{body}'
                f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="middle" font-size="40" fill="{INK}" class="tag" {HAND}>{name}</text><text x="{x:.0f}" y="{y + 28:.0f}" text-anchor="middle" font-size="22" class="tag" font-family="Nunito, sans-serif" fill="#51626f">{size}</text></a>')
    out = [door("plant-logic", set_plant(px, py, ps), px + (24 if tall else -178), py + (318 if tall else 78), "a whole plant", "1 m", (px - 190, py - 560, 380, 700)),
           door("leaf-model", part(ring_leaf, lx, ly, ls), lx, ly + 128 * ls + 42, "inside a leaf", "0.2 mm", (lx - 150, ly - 150, 300, 380)),
           door("tcell", part(bigmap.cells, cx, cy, cs * 113 / bigmap.CELL[2], *bigmap.CELL[:2]), cx, cy + 113 * cs + 42, "a cell", "10 µm", (cx - 130, cy - 130, 260, 330)),
           door("fatty-acid", part(enzyme, ex, ey, es), ex, ey + 113 * es + 42, "an enzyme", "20 nm", (ex - 130, ey - 130, 260, 330)),
           door("fokolab", part(bigmap.own, bx, by, bs, 1546, 1074), bx, by + (106 if tall else 76), "the models", "and a place to try them", (bx - 130, by - 80, 280, 210))]
    # the lenses sit on the paper, so the soil and the hill must not cut their words
    return f'<svg class="ink scene{" tall" if tall else " broad"}" viewBox="0 0 {W} {H}" role="group" aria-label="One zoom: a tomato plant, inside its leaf, inside a cell, one enzyme. Each part leads to a project.">{"".join(back.b)}{"".join(cone.b)}{"".join(out)}</svg>'


def steps(i, words, y=606, xs=(44, 500, 972)):
    for n, (x, t) in enumerate(zip(xs, words), 1):
        i.raw(f'<circle cx="{x}" cy="{y - 10}" r="19" fill="{YEL}" stroke="{INK}" stroke-width="2.6"/><text x="{x}" y="{y}" text-anchor="middle" font-size="31" fill="{INK}" {HAND}>{n}</text>')
        i.say(x + 32, y, t, INK, 36, "start")


def fatty_acid():
    i = Art(31)
    # the liver, with what goes in and what is stored
    i.path([(40, 250), (70, 130), (190, 78), (330, 92), (446, 150), (452, 214), (372, 262), (300, 350), (190, 420), (90, 388)], RED, 5, BLUSH, True, wob=1.5)
    i.path([(286, 98), (276, 180), (240, 262), (252, 372)], "#d59b84", 3)
    for k, (x, y) in enumerate(((70, 512), (128, 530), (186, 510))):
        i.poly([(x + 20 * math.cos(a), y + 20 * math.sin(a)) for a in (j * TAU / 6 for j in range(6))], OCHRE, 3.4, YEL)
    i.arrow([(128, 494), (134, 440), (150, 380)], OCHRE, 5)
    i.say(238, 524, "sugar", OCHRE, 32, "start")
    for x, y, r in ((330, 190, 30), (384, 172, 20), (352, 236, 15)):
        i.ring(x, y, r, c=OCHRE, w=3.4, fill=YEL, n=9)
    i.say(344, 140, "fat", OCHRE, 32)
    i.ring(170, 240, 26, c=RED, w=4, fill="#f0b79f", n=9)
    i.path([(188, 222), (330, 72), (560, 62)], OCHRE, 3.4, dash="2 10", wob=0)
    i.path([(188, 260), (330, 420), (570, 470)], OCHRE, 3.4, dash="2 10", wob=0)
    # the enzyme at work: a wheel, two carbons per turn
    cx, cy = 690, 270
    i.ring(cx, cy, 206, c=OCHRE, w=6, fill=SAND, n=18, wob=1)
    for k in range(5):
        a, b = k * TAU / 5 - 1.35, (k + 1) * TAU / 5 - 1.72
        i.arrow([(cx + 72 * math.cos(a + (b - a) * t), cy + 72 * math.sin(a + (b - a) * t)) for t in (0, .33, .66, 1)], RED, 5)
    i.say(cx, cy - 4, "two carbons", INK, 32)
    i.say(cx, cy + 28, "each turn", INK, 32)
    for k, n in enumerate((2, 4, 6, 8, 10, 12, 14, 16)):  # chains around the wheel, one turn longer each time
        a = -2.62 + k * .72
        x0, y0 = cx + 104 * math.cos(a), cy + 104 * math.sin(a)
        L = min(5.6 * n, 90)
        q = [(x0 + L * j / (n - 1) * math.cos(a) - (5 if j % 2 else -5) * math.sin(a), y0 + L * j / (n - 1) * math.sin(a) + (5 if j % 2 else -5) * math.cos(a)) for j in range(n)]
        i.path(q, INK, 2.8, wob=.1) if n > 2 else i.seg(q, INK, 2.8)
        for z in q:
            i.dot(*z, 3.7, INK)
    i.arrow([(906, 270), (946, 262), (986, 270)], OCHRE, 5)
    x, y = C["fa"]["x"], C["fa"]["y"]
    curve_plot(i, (1040, 90, 290, 340), (0, 5400, 0, 3.0), [(x, y[k], c) for k, c in (("FA16", BLUE), ("FA18", TEAL), ("FA14", RED))], [(t / 90, t) for t in (0, 30, 60, 90)], "minutes", "released")
    for t, a, b, c in (("16 carbons", 1132, 146, BLUE), ("18", 1348, 408, TEAL), ("14", 1348, 440, RED)):
        i.say(a, b, t, c, 32, "start" if t != "16 carbons" else "middle")
    steps(i, ("The liver turns sugar into fat.", "One enzyme builds the chains.", "Most leave with 16 carbons."))
    return i, "Graphical abstract. The liver turns sugar into fat. Inside, one enzyme adds two carbons at each turn. A computed curve shows that most chains leave with 16 carbons."


def tcell():
    i = Art(32)
    shade = ["#822e88", "#a566aa", "#c69bca", "#e4cfe6"]
    X, Y = {0: [230]}, [80, 200, 320, 440]
    for g in range(1, 4):
        X[g] = [x + s * (112 / 2 ** (g - 1)) for x in X[g - 1] for s in (-1, 1)]
    dead, gone = {(2, 2), (3, 1)}, {(3, 4), (3, 5)}
    for g in range(1, 4):
        for k, x in enumerate(X[g]):
            if (g, k) not in gone:
                i.seg([(X[g - 1][k // 2], Y[g - 1] + 30), (x, Y[g] - 30)], SOFT, 3)
    for g in range(4):
        for k, x in enumerate(X[g]):
            if (g, k) in gone:
                continue
            r = 34 - g * 5
            if (g, k) in dead:
                for s in (-1, 1):
                    i.seg([(x - 15, Y[g] - 15 * s), (x + 15, Y[g] + 15 * s)], RED, 5)
            else:
                i.ring(x, Y[g], r, c=VIOLET, w=4, fill=shade[g])
                i.dot(x - r * .2, Y[g] - r * .1, r * .3, "#5f1f65" if g < 2 else VIOLET)
    i.say(290, 74, "one dyed cell", VIOLET, 32, "start")
    i.say(230, 516, "half the dye for each daughter", VIOLET, 32)
    # what the machine sees, and two ideas about it
    b = (560, 70, 300, 170)
    i.axes(*b)
    pts = []
    for q in range(91):
        u = q / 90
        pts.append((560 + u * 300, 240 - 158 * sum(a * math.exp(-((u - m) / .055) ** 2) for a, m in ((.95, .14), (.7, .38), (.42, .62), (.2, .86)))))
    i.path(pts, VIOLET, 4.6, "none", wob=.2)
    i.say(710, 278, "brightness counts divisions", INK, 30)
    i.ring(610, 392, 52, c=INK, w=4.4, fill="#fff", n=14)  # a clock: wait, then divide
    for k in range(12):
        a = k * TAU / 12
        i.seg([(610 + 42 * math.cos(a), 392 + 42 * math.sin(a)), (610 + 47 * math.cos(a), 392 + 47 * math.sin(a))], INK, 2.4, wob=.1)
    i.seg([(610, 392), (610, 358)], RED, 4.6)
    i.seg([(610, 392), (634, 404)], RED, 4.6)
    i.say(610, 484, "wait, then divide", INK, 30)
    i.say(710, 402, "or", SOFT, 34)
    for y, c, L in ((366, VIOLET, 104), (416, RED, 74)):  # a race: divide or die, whichever comes first
        i.seg([(768, y), (900, y)], "#cfd8e0", 8)
        i.ring(768 + L, y, 15, c=c, w=3.6, fill="#fff" if c == RED else shade[3], n=9)
    for s in (-1, 1):
        i.seg([(836, 416 - 7 * s), (848, 416 + 7 * s)], RED, 3.4)
    i.seg([(904, 338), (904, 442)], INK, 4)
    i.say(836, 484, "divide or die first", INK, 30)
    i.arrow([(930, 270), (966, 262), (1004, 270)], VIOLET, 5)
    b = (1050, 90, 290, 340)
    T = [t * .5 for t in range(241)]  # Smith–Martin-like wave of generations, solved here: resting cells wake up, then divide
    d, a, m, n = .05, .03, .008, [100.0] + [0.0] * 5
    S = [[v] for v in n]
    for _ in T[1:]:
        for _k in range(50):
            h = .01
            f = [-(a + m) * n[0]] + [2 * (a if k == 1 else d) * n[k - 1] - ((d if k < 5 else 0) + m) * n[k] for k in range(1, 6)]
            n = [u + h * v for u, v in zip(n, f)]
        for k in range(6):
            S[k].append(n[k])
    top = max(max(s) for s in S[:5]) * 1.08
    curve_plot(i, b, (0, 120, 0, top), [(T[::3], S[k][::3], c) for k, c in enumerate((SOFT, BLUE, TEAL, OCHRE, VIOLET))], [(t / 120, t) for t in (0, 40, 80, 120)], "hours", "cells")
    for t, a, b, c in (("0", 1068, 214, SOFT), ("1", 1104, 306, BLUE), ("2", 1150, 270, TEAL), ("3", 1196, 206, OCHRE), ("4", 1236, 88, VIOLET)):
        i.say(a, b, t, c, 32)
    i.say(1340, 60, "after 0 to 4 divisions", SOFT, 28, "end")
    steps(i, ("One T cell becomes many.", "Two ideas about the timing.", "Which rates fit the counts?"))
    return i, "Graphical abstract. A dyed T cell divides and its dye halves each time. Two models of the timing are compared: wait and then divide, or a race between division and death. The curves on the right show computed numbers of cells in generations 0 to 4."


def leaf_model():
    i = Art(33)
    i.ring(76, 74, 34, c=OCHRE, w=4, fill=YEL)
    for k in range(9):
        a = k * TAU / 9
        i.seg([(76 + 46 * math.cos(a), 74 + 46 * math.sin(a)), (76 + 62 * math.cos(a), 74 + 62 * math.sin(a))], OCHRE, 3.6)
    i.path([(30, 520), (120, 440), (190, 350)], GREEN, 9)
    i.leaf(170, 372, -.72, 330)
    i.ring(290, 262, 16, c=GREEN, w=3.6, fill="#fff", n=9)
    i.arrow([(104, 124), (150, 176), (196, 214)], OCHRE, 5)
    i.say(96, 208, "heat", OCHRE, 34)
    i.arrow([(300, 330), (330, 392), (322, 452)], BLUE, 5)
    i.say(322, 492, "water out", BLUE, 34)
    i.arrow([(196, 500), (216, 440), (240, 380)], INK, 5)
    i.say(186, 536, "CO₂ in", INK, 34)
    i.path([(296, 246), (430, 90), (600, 66)], GREEN, 3.4, dash="2 10", wob=0)
    i.path([(300, 278), (430, 430), (600, 476)], GREEN, 3.4, dash="2 10", wob=0)
    cx, cy, R = 700, 270, 206
    i.ring(cx, cy, R, c=GREEN, w=6, fill="#eef6f1", n=18, wob=1)
    i.seg([(cx, cy - 196), (cx + 2, cy), (cx, cy + 196)], SOFT, 3, dash="3 11")
    i.ring(cx - 96, cy, 24, c=BLUE, w=3.6, fill=WATER)
    for ring, n, rad in ((50, 8, 15), (84, 13, 16)):
        for k in range(n):
            a = k * TAU / n
            i.ring(cx - 96 + ring * math.cos(a), cy + ring * math.sin(a), rad, c=GREEN, w=2.6, fill="#e2f0e9" if ring == 50 else "#a9cdbf", n=8, wob=.7)
    i.ring(cx + 96, cy, 24, c=BLUE, w=3.6, fill=WATER)
    for ring, n, rad in ((50, 8, 18), (86, 13, 16)):
        for k in range(n):
            a = k * TAU / n
            i.ring(cx + 96 + ring * math.cos(a), cy + ring * math.sin(a), rad, c=GREEN, w=2.8, fill="#4f9c84" if ring == 50 else "#d5e9e0", n=8, wob=.6)
    for a in (-2.2, -.94, .94, 2.2):  # the pump
        i.arrow([(cx + 96 + 82 * math.cos(a), cy + 82 * math.sin(a)), (cx + 96 + 70 * math.cos(a), cy + 70 * math.sin(a)), (cx + 96 + 56 * math.cos(a), cy + 56 * math.sin(a))], RED, 4)
    i.say(cx - 96, cy + 142, "C₃", BLUE, 44)
    i.say(cx + 96, cy + 142, "C₄", TEAL, 44)
    i.say(cx + 92, cy - 122, "pumps CO₂", RED, 30)
    i.arrow([(922, 270), (956, 262), (992, 270)], GREEN, 5)
    y = C["leaf"]["y"]
    curve_plot(i, (1044, 90, 300, 340), (5, 45, -11, 42), [(C["leaf"]["x"], y[k], c) for k, c in (("c3", BLUE), ("c4", TEAL))], [((t - 5) / 40, t) for t in (10, 20, 30, 40)], "air temperature, °C", "CO₂ gained")
    i.say(1070, 162, "C₃", BLUE, 38)
    i.say(1262, 128, "C₄", TEAL, 38)
    steps(i, ("Carbon, water, heat: one knot.", "Two ways to be a leaf.", "Warm air favours C₄."))
    return i, "Graphical abstract. A leaf takes in CO2, loses water and gains heat. Inside, a C3 leaf and a C4 leaf, which pumps CO2 to the cells around its veins, are compared. Computed curves: the C3 leaf gains more in cool air, the C4 leaf in warm air."


def plant_logic():
    i = Art(34)
    hill(i, 1400, 300, H=640, wave=5)
    gy = 330
    i.path([(-300, gy), (-60, gy), (340, gy - 4), (700, gy + 3), (1100, gy - 3), (1480, gy), (1700, gy), (1700, 900), (-300, 900)], "none", 0, SOIL, True, wob=0)
    i.path([(-60, gy), (340, gy - 4), (700, gy + 3), (1100, gy - 3), (1480, gy)], OCHRE, 4)
    i.path([(-20, 446), (350, 450), (700, 444), (1050, 449), (1430, 446)], SOFT, 2.6, dash="3 11")
    r = random.Random(3)
    for _ in range(120):
        x, y = r.uniform(20, 1380), r.uniform(gy + 26, 545)
        if not (560 < x < 840 and y > 470) and not any(abs(x - a) < 70 and abs(y - b) < 30 for a, b in ((420, 422), (1000, 400))):
            i.dot(x, y, 4.6, RED if r.random() < .4 else BLUE)
    i.ring(1290, 76, 36, c=OCHRE, w=4, fill=YEL)
    for k in range(9):
        a = k * TAU / 9
        i.seg([(1290 + 50 * math.cos(a), 76 + 50 * math.sin(a)), (1290 + 68 * math.cos(a), 76 + 68 * math.sin(a))], OCHRE, 3.6)
    bigmap.cloud(i, 330, 74, .9)
    for k in range(4):
        i.seg([(292 + 26 * k, 92), (282 + 26 * k, 116)], BLUE, 3)
    # the same plant with three ways to be built
    for x, s in ((170, .46), (700, .51), (1150, .42)):
        i.raw(set_plant(x, gy, s, int(x)))
    i.arrow([(300, 226), (410, 200), (540, 214)], GREEN, 5)
    i.arrow([(850, 214), (940, 200), (1040, 226)], GREEN, 5)
    i.say(420, 180, "a whole season", GREEN, 34)
    i.say(944, 180, "a new season", GREEN, 34)
    i.say(420, 432, "water", BLUE, 32)
    i.say(1000, 410, "nitrogen", RED, 32)
    i.say(700, 520, "deep soil", SOFT, 30)
    steps(i, ("Roots find what the soil holds.", "Which traits are worth having?", "Do they hold in new seasons?"))
    return i, "Graphical abstract, a sketch without data. A plant takes water and nitrogen from two soil layers. Which traits are worth having, and does the choice hold in seasons it was not made for?"


FIG = {"fatty-acid": fatty_acid, "tcell": tcell, "leaf-model": leaf_model, "plant-logic": plant_logic}


def mirror():
    """Somebody draws the scene that the drawing is part of, and so on until the drawing cannot show itself."""
    import bigmap
    def view(depth):
        a = bigmap.Art(3 + depth)
        a.seg([(30, 440), (300, 436), (620, 442), (930, 436)], bigmap.SOFT, 4)
        a.raw(f'<path d="M330 34L890 30L893 344L328 346Z" fill="#fff" stroke="{bigmap.INK}" stroke-width="7" stroke-linejoin="round"/>')
        for x0, x1 in ((420, 380), (800, 846)):
            a.seg([(x0, 348), (x1, 438)], bigmap.INK, 7)
        a.person(190, 438, bigmap.INK, 3.1)
        a.seg([(200, 346), (262, 300), (318, 266)], bigmap.INK, 7)
        plant = [(70, 438), (74, 390), (66, 340)]
        a.path(plant, bigmap.GREEN, 6)
        for x, y, q in ((72, 392, 30), (68, 356, -150), (66, 340, 80)):
            a.leaf(x, y, q, 44)
        a.raw(f'<g transform="translate(342 48) scale(.565)">{view(depth - 1)}</g>' if depth else f'<text x="610" y="270" text-anchor="middle" font-family="Caveat, cursive" font-weight="700" font-size="260" fill="{bigmap.RED}">?</text>')
        return "".join(a.b)
    return f'<svg class="ink" xmlns="http://www.w3.org/2000/svg" viewBox="20 16 900 440" role="img" aria-label="Someone draws a picture of someone who draws the same picture. In the smallest one there is only a question mark.">{view(4)}</svg>'


def abstract(slug):
    i, alt = FIG[slug]()
    return f'<svg class="ink" viewBox="0 0 1400 640" role="img" aria-label="{alt}">{"".join(i.b)}</svg>'


if __name__ == "__main__":
    import sys
    L = dict.fromkeys(("fatty-acid", "tcell", "leaf-model", "plant-logic", "fokolab"), "#")
    css = '<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="assets/notebook/notebook.css"><style>.tag{paint-order:stroke;stroke:#fcfdfe;stroke-width:9px;stroke-linejoin:round}body{padding:20px}svg{width:1360px;display:block;margin-bottom:30px;border:1px solid #ddd}svg.tall{width:390px}</style>'
    open(sys.argv[1], "w").write(css + home(L) + home(L, True) + "".join(map(abstract, FIG)))
