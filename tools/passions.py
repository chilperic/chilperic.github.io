"""Drawings for passions.html: the round table, endless points, and a run along the river."""
import math
from ink import Ink, INK, SOFT, BLUE, RED, TEAL, VIOLET, OCHRE, GREEN, YEL


def svg(i, w, h, label, words=()):
    text = "".join(f'<text x="{x}" y="{y}" font-family="Caveat,cursive" font-weight="700" font-size="{s}" fill="{c}" text-anchor="{a}">{t}</text>' for x, y, t, s, c, a in words)
    return f'<svg class="ink" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">{"".join(i.b)}{text}</svg>'


def person(i, x, y, c, s=1.0):
    i.line(x - 7 * s, y, x, y - 17 * s, c, 4 * s, wob=.2)
    i.line(x + 7 * s, y, x, y - 17 * s, c, 4 * s, wob=.2)
    i.line(x, y - 17 * s, x, y - 36 * s, c, 6 * s, wob=.2)
    i.dot(x, y - 45 * s, 8.5 * s, c)


def table():
    i = Ink(3)
    for x, y, c in ((150, 118, BLUE), (235, 98, RED), (325, 94, TEAL), (410, 100, OCHRE), (490, 120, VIOLET)):
        person(i, x, y, c, 1.25)
    i.ring(320, 186, 232, 84, "#a77b2f", 5, "#fdf6e6", n=22, wob=1.2)
    i.ring(320, 182, 214, 70, "#e3cd9b", 2, n=22, wob=1)
    for x, y, c in ((92, 270, GREEN), (222, 312, INK), (420, 312, SOFT), (548, 270, "#c9713b")):
        person(i, x, y, c, 1.45)
    return svg(i, 640, 330, "Nine people around a round table. A question mark lies in the middle.", ((320, 212, "?", 92, RED, "middle"),))


def flock():
    """A swarm: every bird looks at its neighbours, nobody leads. The places are drawn at random inside a turning band."""
    i, birds = Ink(23), []
    while len(birds) < 230:
        t = i.r.uniform(0, 1)
        a, w = 3.7 * t + .35, 12 + 46 * math.sin(math.pi * t)
        x, y = 70 + 500 * t, 165 - 74 * math.sin(a * 1.45) + i.r.gauss(0, .42) * w
        if 12 < y < 300 and all((x - u) ** 2 + (y - v) ** 2 > 90 for u, v, *_ in birds):
            birds.append((x, y, math.atan2(-74 * 1.45 * 3.7 * math.cos(a * 1.45), 500), 4.2 + 3.4 * math.sin(math.pi * t)))
    for k, (x, y, d, s) in enumerate(birds):
        q = lambda u, v: f"{x + u * math.cos(d) - v * math.sin(d):.1f} {y + u * math.sin(d) + v * math.cos(d):.1f}"
        i.b.append(f'<path d="M{q(-s, -s)}Q{q(s * .2, -s * .5)} {q(s, 0)}Q{q(s * .2, s * .5)} {q(-s, s)}" fill="none" stroke="{(INK, BLUE, INK, TEAL, INK, VIOLET)[k % 6]}" stroke-width="2.4" stroke-linecap="round"/>')
    return svg(i, 640, 330, "A swarm of birds that turns together. No bird leads.", ((610, 312, "nobody leads", 29, SOFT, "end"),))


def border():
    """Everything hangs together. A hand-drawn border says which part is the system; the ties that cross it are cut and marked."""
    i, dots = Ink(31), []
    while len(dots) < 46:
        x, y = i.r.uniform(24, 616), i.r.uniform(22, 300)
        if all((x - u) ** 2 + (y - v) ** 2 > 52 ** 2 for u, v in dots):
            dots.append((x, y))
        elif i.r.random() < .002:
            break
    inside = lambda p: ((p[0] - 300) / 158) ** 2 + ((p[1] - 158) / 104) ** 2 < 1
    ties = {tuple(sorted((a, b))) for a, p in enumerate(dots) for b in sorted(range(len(dots)), key=lambda b: (p[0] - dots[b][0]) ** 2 + (p[1] - dots[b][1]) ** 2)[1:4]}
    for a, b in sorted(ties):
        p, q = dots[a], dots[b]
        n = inside(p) + inside(q)
        i.b.append(f'<path d="M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}" stroke="{("#c9d2d9", RED, INK)[n]}" stroke-width="{(1.8, 2.6, 2.4)[n]}"{" stroke-dasharray='3 6'" if n == 1 else ""} stroke-linecap="round"/>')
    for p in dots:
        i.b.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{8 if inside(p) else 5.5}" fill="{TEAL if inside(p) else "#c9d2d9"}"/>')
    ring = "L".join(f"{300 + (158 + 5 * math.sin(3 * t)) * math.cos(t):.1f} {158 + (104 + 4 * math.cos(2 * t)) * math.sin(t):.1f}" for t in (k * .1 for k in range(-2, 63)))
    i.b.append(f'<path d="M{ring}" fill="none" stroke="{BLUE}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>')
    return svg(i, 640, 330, "A network without end. A border drawn by hand says which part is the system. The ties that cross it are cut.", ())


def points():
    """Cantor's set: take away the middle third, again and again."""
    i = Ink(7)
    rows = [[(40, 600)]]
    for _ in range(5):
        rows.append([p for a, b in rows[-1] for p in ((a, a + (b - a) / 3), (b - (b - a) / 3, b))])
    for k, row in enumerate(rows):
        for a, b in row:
            i.b.append(f'<path d="M{a:.1f} {52 + 40 * k}H{b:.1f}" stroke="{(BLUE, TEAL, GREEN, OCHRE, RED, VIOLET)[k]}" stroke-width="15"/>')
    return svg(i, 640, 330, "A line loses its middle third, then every piece loses its middle third, and so on.", ((320, 306, "no piece is left, and still as many points as before", 29, INK, "middle"),))


def run():
    """A runner beside the river. The hill in front is the law of the runner: the faster, the sooner you must stop."""
    i = Ink(11)
    i.path([(0, 196), (160, 190), (330, 197), (500, 190), (640, 195), (640, 262), (0, 262)], "none", 0, "#cfe3f5", True, wob=0)
    for x, y in ((60, 214), (210, 226), (330, 212), (560, 218)):
        i.path([(x, y), (x + 14, y - 6), (x + 28, y), (x + 42, y - 6), (x + 56, y)], BLUE, 2.4)
    i.line(300, 176, 640, 172, INK, 4)
    i.line(470, 60, 470, 200, INK, 6)
    for d in (45, 90, 135, 168):
        i.line(470, 72, 470 - d, 175, SOFT, 1.8, wob=.4)
        i.line(470, 72, 470 + d, 174, SOFT, 1.8, wob=.4)
    i.path([(0, 262), (200, 257), (420, 263), (640, 257), (640, 330), (0, 330)], "none", 0, "#e9ecef", True, wob=0)
    i.path([(0, 262), (200, 257), (420, 263), (640, 257)], GREEN, 4)
    for x in (30, 150, 270, 390, 510):
        i.line(x, 306, x + 60, 305, "#fff", 5)
    for x in (24, 60, 585, 616):
        for d in (-7, 0, 8):
            i.line(x, 260, x + d, 236 + abs(d), GREEN, 2.6, wob=.4)
    x, y = 214, 292  # the runner
    i.path([(x + 4, y - 70), (x + 26, y - 46), (x + 22, y - 14), (x + 38, y - 10)], INK, 8, wob=.3)
    i.path([(x + 4, y - 70), (x - 8, y - 38), (x - 36, y - 34), (x - 42, y - 46)], INK, 8, wob=.3)
    i.line(x + 4, y - 72, x + 14, y - 122, TEAL, 17, wob=.3)
    i.path([(x + 14, y - 118), (x - 10, y - 98), (x + 2, y - 80)], INK, 6.5, wob=.3)
    i.path([(x + 14, y - 118), (x + 34, y - 94), (x + 52, y - 108)], INK, 6.5, wob=.3)
    i.dot(x + 22, y - 144, 15, INK)
    for a in range(6):
        t = math.radians(152 + 22 * a)
        u, v = x + 22 + 13 * math.cos(t), y - 144 + 13 * math.sin(t)
        i.path([(u, v), (u - 9, v + 5), (u - 14, v + 15)], INK, 4.4, wob=.4)
    i.line(38, 22, 38, 142, INK, 3)
    i.line(38, 142, 176, 142, INK, 3)
    i.path([(38 + 4.4 * m, 142 - (38 + 150 / m)) for m in (2, 2.5, 3, 4, 5, 7, 10, 14, 20, 30)], RED, 5, wob=0)
    return svg(i, 640, 330, "A runner with dreadlocks beside a river with a bridge. A small curve shows that the faster you run, the sooner you must stop.", ((64, 32, "speed", 23, SOFT, "start"), (176, 166, "how long", 23, SOFT, "end")))
