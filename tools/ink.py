"""Ink drawings for the project pages, on graph paper. Curves come from tools/curves.json (computed by FokoLab);
everything else is a sketch and says so. ink.figure(slug) returns inline SVG so that the page fonts apply."""
import json
import math
import random
import re
from pathlib import Path

C = json.loads(Path(__file__).with_name("curves.json").read_text())
# Plot colours and strokes come from FokoPlot (assets/js/fokoplot-style.js, written by fokoplot.web), theme "lab".
STYLE = json.loads(re.search(r"const s = (\{.*?\n\});", (Path(__file__).resolve().parent.parent / "assets/js/fokoplot-style.js").read_text(), re.S)[1])
BLUE, RED, TEAL, VIOLET, OCHRE = STYLE["series"][:5]
INK, SOFT, GREEN = STYLE["ink"], STYLE["muted"], "#1f6a57"  # GREEN is for plants, TEAL for curves
YEL = "#ffef9f"


class Ink:
    def __init__(self, seed=1, labels=True):
        self.r, self.b, self.labels = random.Random(seed), [], labels

    def path(self, pts, c=INK, w=3, fill="none", close=False, dash="", o=1, wob=1.2):
        """Smooth line through the points, with a slight tremble of the hand."""
        p = [(x + self.r.uniform(-wob, wob), y + self.r.uniform(-wob, wob)) for x, y in pts]
        n, d = len(p), f"M{p[0][0]:.1f} {p[0][1]:.1f}"
        g = (lambda i: p[i % n]) if close else (lambda i: p[max(0, min(n - 1, i))])
        for i in range(n if close else n - 1):
            a, b, e, f = g(i - 1), g(i), g(i + 1), g(i + 2)
            d += f"C{b[0]+(e[0]-a[0])/6:.1f} {b[1]+(e[1]-a[1])/6:.1f} {e[0]-(f[0]-b[0])/6:.1f} {e[1]-(f[1]-b[1])/6:.1f} {e[0]:.1f} {e[1]:.1f}"
        self.b.append(f'<path d="{d}{"Z" if close else ""}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
                      + (f' stroke-dasharray="{dash}"' if dash else "") + (f' opacity="{o}"' if o != 1 else "") + "/>")

    def line(self, x1, y1, x2, y2, c=INK, w=3, **k):
        self.path([(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t) for t in (0, .5, 1)], c, w, **k)

    def ring(self, x, y, rx, ry=None, c=INK, w=3, fill="none", n=12, **k):
        ry = ry or rx
        self.path([(x + rx * math.cos(6.2832 * i / n), y + ry * math.sin(6.2832 * i / n)) for i in range(n)], c, w, fill, True, **k)

    def dot(self, x, y, r=5, c=INK):
        self.b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"/>')

    def arrow(self, pts, c=INK, w=3):
        self.path(pts, c, w, wob=.6)
        (x0, y0), (x, y) = pts[-2], pts[-1]
        a = math.atan2(y - y0, x - x0)
        for s in (2.6, -2.6):
            self.line(x, y, x + 15 * math.cos(a + s), y + 15 * math.sin(a + s), c, w, wob=.5)

    def say(self, x, y, t, c=INK, size=30, a="middle"):
        if self.labels:
            self.b.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}" font-size="{size}" font-family="Caveat, cursive" font-weight="700">{t}</text>')

    def leaf(self, x, y, ang, L, c=GREEN, fill="#dcebe4"):
        k, s = math.cos(ang), math.sin(ang)
        q = lambda u, v: (x + u * k - v * s, y + u * s + v * k)
        W = L * .24
        self.path([q(0, 0), q(L * .25, -W * .85), q(L * .55, -W), q(L * .85, -W * .5), q(L, 0), q(L * .85, W * .5), q(L * .55, W), q(L * .25, W * .85)], c, 3, fill, True, wob=.8)
        self.path([q(0, 0), q(L * .5, 0), q(L * .93, 0)], c, 2)

    def curve(self, xs, ys, box, lim, c, w=4):
        """A computed curve: exact, no trembling hand."""
        x, y, W, H = box
        a, b, lo, hi = lim
        self.b.append(f'<path d="M{"L".join(f"{x + (u - a) / (b - a) * W:.1f} {y + H - (v - lo) / (hi - lo) * H:.1f}" for u, v in zip(xs, ys))}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')

    def axes(self, x, y, W, H, ticks=()):
        """The FokoPlot frame: left and bottom spine, horizontal grid, ticks outward with their values."""
        out = "".join(f'<path d="M{x} {y + H * k / 4:.1f}H{x + W}" stroke="{STYLE["grid"]}" stroke-width="1.6"/>' for k in range(4))
        out += f'<path d="M{x} {y}V{y + H}H{x + W}" fill="none" stroke="{STYLE["axis"]}" stroke-width="2.4"/>'
        for t, label in ticks:
            out += f'<path d="M{x + W * t:.1f} {y + H}v9" stroke="{STYLE["axis"]}" stroke-width="2.4"/>'
            if self.labels:
                out += f'<text x="{x + W * t:.1f}" y="{y + H + 31}" text-anchor="middle" font-size="21" font-family="Nunito, sans-serif" fill="{STYLE["ink2"]}">{label}</text>'
        self.b.append(out)

    def svg(self, alt, box="0 0 960 480"):
        return f'<svg class="ink" viewBox="{box}" role="img" aria-label="{alt}">{"".join(self.b)}</svg>'


def plant(i, x=330, y=300, s=1.0):
    """A plant standing in two soil layers; (x, y) is the point where the stem meets the ground."""
    P = lambda a, b: (x + a * s, y + b * s)
    i.path([P(0, 0), P(4, -70), P(-3, -140), P(2, -205)], GREEN, 6)
    for h, ang, L in ((-60, -.45, 105), (-85, math.pi + .4, 110), (-130, -.62, 95), (-150, math.pi + .6, 92), (-195, -1.0, 74), (-200, math.pi + 1.0, 72)):
        i.leaf(*P(0, h), ang, L * s)
    for pts in ([(0, 0), (4, 45), (-4, 95), (6, 150)], [(0, 20), (-40, 48), (-78, 66), (-104, 104)], [(2, 35), (44, 58), (84, 74), (118, 108)], [(0, 70), (-32, 98), (-52, 140)], [(2, 85), (34, 112), (58, 150)], [(-40, 48), (-62, 82), (-66, 110)], [(44, 58), (62, 92), (72, 118)]):
        i.path([P(*q) for q in pts], OCHRE, 3.2)


def plant_logic(labels=True):
    i = Ink(4, labels)
    gy = 290
    i.path([(20, gy), (200, gy - 3), (480, gy + 2), (760, gy - 2), (940, gy)], INK, 3)
    i.path([(20, 385), (240, 388), (480, 383), (720, 387), (940, 385)], SOFT, 2, dash="3 9")
    r = random.Random(3)
    for _ in range(46):
        x, y = r.uniform(35, 925), r.uniform(gy + 22, 465)
        if any(abs(x - a) < 66 and abs(y - b) < 24 for a, b in ((385, 436), (850, 436), (470, 341))):
            continue  # keep the labels free
        i.dot(x, y, 4, RED if r.random() < .45 else BLUE)
    plant(i, 190, gy, 1.0)
    plant(i, 700, gy, .62)
    for x, k, fruits in ((190, 1.0, ((30, -104), (-32, -62), (26, -42))), (700, .62, ((32, -70),))):
        for a, b in fruits:  # tomatoes
            i.line(x, gy + (b - 16) * k, x + a * k, gy + (b - 8) * k, GREEN, 2.6)
            i.ring(x + a * k, gy + (b + 7) * k, 13 * k + 1, c=RED, w=2.8, fill="#e58a63", n=9, wob=.5)
    i.ring(860, 62, 28, c=OCHRE, fill=YEL)
    for k in range(8):
        a = k * .785
        i.line(860 + 40 * math.cos(a), 62 + 40 * math.sin(a), 860 + 54 * math.cos(a), 62 + 54 * math.sin(a), OCHRE, 3)
    i.say(530, 60, "Which plant copes better", INK, 36)
    i.say(530, 96, "with heat, thirst and hunger?", INK, 36)
    i.say(385, 445, "water", BLUE)
    i.say(470, 350, "nitrogen", RED)
    i.say(850, 445, "deep soil", SOFT, 26)
    return i.svg("Sketch: a large and a small plant stand in two layers of soil that hold water and nitrogen. Which one copes better with heat, thirst and hunger?")


def leaf_model(labels=True):
    i = Ink(7, labels)
    top, low = 120, 330
    i.path([(30, top), (150, top - 6), (300, top + 4), (430, top)], GREEN, 4)
    i.path([(30, low), (120, low + 4), (196, low)], GREEN, 4)
    i.path([(264, low), (340, low + 4), (430, low)], GREEN, 4)
    for x in (206, 254):
        i.ring(x, low + 2, 12, 19, GREEN, 3, "#dcebe4")
    r = random.Random(2)
    for cx in (130, 330):
        i.ring(cx, 222, 20, c=BLUE, fill="#d9e6f1")
        for k in range(8):
            a = k * .785
            i.ring(cx + 40 * math.cos(a), 222 + 40 * math.sin(a), 14, c=GREEN, fill="#a9cdbf", n=8, wob=.6)
        for k in range(12):
            a = k * .5236
            i.ring(cx + 74 * math.cos(a), 222 + 74 * math.sin(a), 15, c=GREEN, w=2.4, fill="#e6f2ec", n=8, wob=.6)
    i.arrow([(180, 440), (205, 400), (226, 356)], INK)
    i.arrow([(240, 356), (262, 398), (292, 436)], BLUE)
    i.arrow([(360, 104), (380, 74), (384, 40)], RED)
    i.say(150, 456, "CO₂ in")
    i.say(330, 456, "water out", BLUE)
    i.say(414, 40, "heat", RED, a="start")
    b = (560, 70, 350, 300)
    i.axes(*b, ticks=[((t - 5) / 40, t) for t in (10, 20, 30, 40)])
    y = C["leaf"]["y"]
    for k, c, n, tx, ty in (("c3", BLUE, "C₃", 596, 118), ("c4", TEAL, "C₄", 770, 62)):
        i.curve(C["leaf"]["x"][::4], y[k][::4], b, (5, 45, -11, 42), c)
        i.say(tx, ty, n, c, 34)
    i.say(735, 440, "air temperature, °C", INK, 27)
    i.say(546, 58, "CO₂ gained", INK, 26, "start")
    return i.svg("Left, a sketch of a leaf cut across: CO2 enters through a pore, water and heat leave. Right, computed curves: a C3 leaf gains more in cool air, a C4 leaf in warm air.")


def fatty_acid(labels=True):
    i = Ink(5, labels)
    for row, n in enumerate((2, 4, 8, 16)):
        y0 = 78 + row * 92
        pts = [(50 + k * 24, y0 + (10 if k % 2 else -10)) for k in range(n)]
        i.path(pts, OCHRE, 4, wob=.5) if n > 2 else i.line(*pts[0], *pts[1], OCHRE, 4)
        for q in pts:
            i.dot(*q, 6, INK)
        i.ring(pts[-1][0] + 24, y0 + 2, 11, c=RED, w=3, fill="#f6ddd2", n=9)
        i.say(pts[-1][0] + 50, y0 + 11, f"{n} carbons", INK, 28, "start")
    i.say(50, 462, "two carbons more at every turn", OCHRE, 30, "start")
    b = (640, 60, 280, 320)
    i.axes(*b, ticks=[(t * 60 / 5400, t) for t in (0, 30, 60)])
    x, y = C["fa"]["x"], C["fa"]["y"]
    for k, c, n, tx, ty in (("FA16", BLUE, "16", 850, 82), ("FA18", TEAL, "18", 936, 362), ("FA14", RED, "14", 936, 392)):
        i.curve(x[::3], y[k][::3], b, (0, 5400, 0, 3.0), c)
        i.say(tx, ty, n, c, 34)
    i.say(780, 446, "time, minutes", INK, 27)
    i.say(626, 46, "released", INK, 26, "start")
    return i.svg("Left, a sketch of fatty-acid chains growing from 2 to 16 carbons, two at a time. Right, computed curves: chains of 16 carbons dominate what the enzyme releases.")


def tcell(labels=True):
    i = Ink(9, labels)
    shade = ["#822e88", "#a566aa", "#c69bca", "#e4cfe6"]
    X = {0: [240]}
    for g in range(1, 4):
        X[g] = [x + s * (120 / 2 ** (g - 1)) for x in X[g - 1] for s in (-1, 1)]
    dead = {(2, 2), (3, 1)}
    gone = {(3, 4), (3, 5)}
    Y = [70, 170, 270, 370]
    for g in range(1, 4):
        for k, x in enumerate(X[g]):
            if (g, k) not in gone:
                i.line(X[g - 1][k // 2], Y[g - 1] + 26, x, Y[g] - (28 if g < 3 else 20), SOFT, 2.6)
    for g in range(4):
        for k, x in enumerate(X[g]):
            if (g, k) in gone:
                continue
            r = 26 - g * 3
            if (g, k) in dead:
                for s in (-1, 1):
                    i.line(x - 13, Y[g] - 13 * s, x + 13, Y[g] + 13 * s, RED, 4)
            else:
                i.ring(x, Y[g], r, c=VIOLET, fill=shade[g])
    i.say(240, 446, "the dye halves each time", VIOLET, 30)
    b = (560, 70, 350, 290)
    i.axes(*b)
    pts = []
    for q in range(71):
        u = q / 70
        v = sum(a * math.exp(-((u - m) / .055) ** 2) for a, m in ((.95, .14), (.7, .38), (.42, .62), (.2, .86)))
        pts.append((560 + u * 350, 360 - v * 270))
    i.path(pts, VIOLET, 4, wob=.3)
    for t, x, y in (("3", 609, 92), ("2", 693, 160), ("1", 777, 236), ("0", 861, 294)):
        i.say(x, y, t, VIOLET, 32)
    i.say(735, 402, "brighter cells →", INK, 28)
    i.say(735, 440, "each peak is one generation", SOFT, 27)
    return i.svg("Sketch: a T cell divides, its dye halves at each division and two cells die. On the right, each peak of a brightness count is one generation.")


def fokolab(labels=True):
    i = Ink(11, labels)
    x = C["pp"]["x"]
    n = len(x) * 3 // 5
    lim = (0, x[n - 1], 0, 28)
    a, b = (70, 100, 340, 270), (570, 100, 340, 270)
    guess = [(70 + 340 * k / 40, 370 - 270 * (.12 + .62 * (k / 40) ** 1.4)) for k in range(41)]
    i.axes(*a)
    i.path(guess, RED, 5, dash="2 13", wob=.6)
    i.say(240, 66, "you draw a guess", RED, 34)
    i.arrow([(450, 230), (490, 218), (536, 230)], OCHRE, 4)
    i.axes(*b)
    i.path([(px + 500, y) for px, y in guess], RED, 4, dash="2 13", wob=.6, o=.6)
    i.curve(x[:n], C["pp"]["y"]["x"][:n], b, lim, TEAL, 5)
    i.say(740, 66, "the model answers", GREEN, 34)
    i.say(480, 446, "then you change something and guess again", OCHRE, 32)
    return i.svg("Sketch: a dotted guess on the left, and on the right the same guess with the curve of a model, which rises and falls instead. The curve is a computed run of a predator and prey model.")


FIG = {"plant-logic": plant_logic, "leaf-model": leaf_model, "fatty-acid": fatty_acid, "tcell": tcell, "fokolab": fokolab}


def figure(slug, labels=True):
    return FIG[slug](labels)


def strip():
    """Header drawing of the CVs: one question at four scales. No background, so it can sit on any paper."""
    i = Ink(12)
    for k in range(9):
        i.dot(30 + k * 22, 90 + (12 if k % 2 else -12), 6, INK)
    i.path([(30 + k * 22, 90 + (12 if k % 2 else -12)) for k in range(9)], OCHRE, 4, wob=.4)
    i.ring(232, 90, 13, c=RED, fill="#f6ddd2", n=9)
    i.ring(345, 90, 34, c=VIOLET, fill="#e4cfe6")
    i.ring(400, 90, 34, c=VIOLET, fill="#e4cfe6")
    i.ring(343, 90, 12, c=VIOLET, w=2.4, fill="#a566aa", n=8)
    i.ring(402, 90, 12, c=VIOLET, w=2.4, fill="#a566aa", n=8)
    i.leaf(500, 122, -.42, 170)
    for sx in (0,):
        i.line(480, 131, 500, 122, GREEN, 4)
    i.line(725, 104, 895, 104, INK, 3)
    plant(i, 810, 104, .42)
    for x, t in ((130, "enzymes"), (372, "cells"), (580, "leaves"), (810, "plants")):
        i.say(x, 203, t, INK, 32)
    return f'<svg viewBox="0 -40 930 255" width="930" height="255" xmlns="http://www.w3.org/2000/svg">{"".join(i.b)}</svg>'


def scale(links):
    """The ruler of the start page: from an enzyme to a plant on a logarithmic scale, each drawn thing at its real size on it."""
    i, y = Ink(21), 262
    X = lambda metres: 70 + (math.log10(metres) + 8.4) / 9.1 * 1000
    parts = []

    def part(slug, name, size, x, draw):
        i.b = []
        draw(x)
        i.say(x, y + 74, name, INK, 32)
        i.b.append(f'<text x="{x:.0f}" y="{y + 98}" text-anchor="middle" font-size="16" font-family="Nunito, sans-serif" fill="{STYLE["ink2"]}">{size}</text>')
        parts.append(f'<a href="{links[slug]}" aria-label="{name}, {size}"><rect x="{x - 95:.0f}" y="6" width="190" height="{y + 100}" fill="#fff" fill-opacity="0"/>{"".join(i.b)}</a>')

    def enzyme(x):
        pts = [(x - 62 + 14 * k, 176 + (9 if k % 2 else -9)) for k in range(8)]
        i.path(pts, OCHRE, 4, wob=.4)
        for q in pts:
            i.dot(*q, 5, INK)
        i.path([(x + 40, 130), (x + 74, 150), (x + 78, 196), (x + 48, 222), (x + 20, 206), (x + 34, 184), (x + 58, 178), (x + 34, 166), (x + 18, 148)], RED, 3.4, "#f6ddd2", True, wob=.6)

    def cell(x):
        for s in (-1, 1):
            i.ring(x + s * 23, 186, 32, c=VIOLET, fill="#e4cfe6")
        for s in (-1, 1):
            i.ring(x + s * 26, 186, 11, c=VIOLET, w=2.4, fill="#a566aa", n=8)

    def inside(x):
        i.ring(x, 186, 16, c=BLUE, fill="#d9e6f1")
        for k in range(8):
            i.ring(x + 29 * math.cos(k * .785), 186 + 29 * math.sin(k * .785), 10.5, c=GREEN, w=2.6, fill="#a9cdbf", n=8, wob=.5)
        for k in range(12):
            i.ring(x + 51 * math.cos(k * .5236), 186 + 51 * math.sin(k * .5236), 11, c=GREEN, w=2, fill="#e6f2ec", n=8, wob=.5)

    part("fatty-acid", "an enzyme", "20 nm", X(20e-9), enzyme)
    part("tcell", "a cell", "10 µm", X(10e-6), cell)
    part("leaf-model", "inside a leaf", "0.2 mm", X(2e-4), inside)
    part("plant-logic", "a whole plant", "1 m", X(1), lambda x: small_plant(i, x))
    i.b = []
    i.line(40, y, 1070, y, INK, 3.4)
    for e in range(-8, 1):
        i.line(X(10.0 ** e), y, X(10.0 ** e), y + (15 if e in (-6, -3, 0) else 8), INK, 2.2, wob=.3)
    for e, t in ((-6, "1 µm"), (-3, "1 mm")):
        i.b.append(f'<text x="{X(10.0 ** e):.0f}" y="{y + 36}" text-anchor="middle" font-size="16" font-family="Nunito, sans-serif" fill="{STYLE["muted"]}">{t}</text>')
    return f'<svg class="ink scale" viewBox="0 0 1110 372" role="group" aria-label="My work on one ruler, from an enzyme to a whole plant">{"".join(i.b)}{"".join(parts)}</svg>'


def small_plant(i, x):
    """A tomato-like plant that stands on the ruler."""
    i.path([(x, 256), (x + 4, 190), (x - 3, 120), (x + 2, 48)], GREEN, 5.4)
    for h, ang, L in ((212, -.35, 84), (196, math.pi + .35, 86), (160, -.5, 78), (142, math.pi + .5, 76), (104, -.75, 62), (92, math.pi + .8, 60), (56, -1.2, 46)):
        i.leaf(x, h, ang, L)
    for dx, h in ((20, 176), (-20, 122), (24, 128)):
        i.line(x, h - 10, x + dx, h, GREEN, 2.6)
        i.ring(x + dx, h + 9, 10, c=RED, w=2.6, fill="#e58a63", n=8, wob=.5)
