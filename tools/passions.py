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
