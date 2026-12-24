"""The round table of FokoLab's big questions: the table and one small thing in front of each science.
Usage: python3 tools/table.py <platform repo>   -> app/table/*.svg"""
import math
import sys
from pathlib import Path
from ink import Ink, INK, SOFT, BLUE, RED, TEAL, VIOLET, OCHRE, GREEN, YEL


def wood(i):
    i.ring(330, 212, 322, 200, "#a77b2f", 4, "#fdf6e6", n=22, wob=1.6)
    i.ring(330, 206, 304, 184, "#e3cd9b", 2, "none", n=22, wob=1.4)
    for x, y, w in ((150, 70, 90), (430, 58, 70), (90, 300, 60), (480, 350, 90)):
        i.path([(x, y), (x + w / 2, y - 3), (x + w, y + 1)], "#ead9b0", 2)


def maths(i):
    i.path([(60 + 42 * math.cos(t) / (1 + math.sin(t) ** 2), 45 + 46 * math.sin(t) * math.cos(t) / (1 + math.sin(t) ** 2)) for t in (k * 2 * math.pi / 24 for k in range(24))], VIOLET, 5, close=True, wob=.4)


def philosophy(i):
    i.ring(56, 40, 40, 29, INK, 3, "#fff", n=14)
    i.ring(28, 76, 6, c=INK, w=2.6, n=8); i.ring(17, 87, 3, c=INK, w=2.2, n=6)
    i.path([(45, 32), (48, 23), (58, 21), (66, 28), (62, 38), (56, 44), (55, 50)], RED, 5, wob=.4); i.dot(55, 60, 3.4, RED)


def physics(i):
    i.line(24, 10, 96, 10, INK, 4)
    i.path([(26, 66), (44, 76), (62, 79), (82, 75), (98, 64)], SOFT, 2.2, dash="2 7")
    i.line(60, 10, 86, 66, INK, 2.6); i.ring(88, 70, 11, c=BLUE, w=3, fill="#cfe3f5", n=10)


def sociology(i):
    P = [(26, 30), (94, 26), (60, 70)]
    for a, b in ((0, 1), (1, 2), (2, 0)):
        i.line(*P[a], *P[b], SOFT, 2.6)
    for (x, y), c, f in zip(P, (OCHRE, BLUE, RED), ("#f8ecd0", "#cfe3f5", "#fbe0d8")):
        i.ring(x, y - 8, 8, c=c, w=3, fill=f, n=9, wob=.5); i.path([(x - 14, y + 17), (x - 10, y + 4), (x, y), (x + 10, y + 4), (x + 14, y + 17)], c, 3, f, wob=.5)


def statistics(i):
    q = [(12 + 4 * k, 74 - 56 * math.exp(-((4 * k - 48) / 19) ** 2)) for k in range(25)]
    i.path(q, TEAL, 4, "#dff1ec", wob=.3); i.line(8, 76, 112, 76, INK, 3)
    for x, y in ((44, 66), (60, 66), (76, 66), (52, 54), (68, 54), (60, 42)):
        i.dot(x, y, 3.6, TEAL)


def politics(i):
    i.path([(48, 8), (78, 14), (72, 44), (42, 38)], INK, 2.8, "#fff", True, wob=.4); i.path([(52, 24), (58, 31), (69, 19)], GREEN, 3.4, wob=.3)
    i.b.append(f'<path d="M24 42L97 41L94 84L27 85Z" fill="#cfe3f5" stroke="{BLUE}" stroke-width="3.4" stroke-linejoin="round"/>'); i.line(40, 47, 81, 46, BLUE, 5, wob=.3)


def computing(i):
    i.b.append(f'<path d="M12 12L108 10L109 72L13 73Z" fill="#fff" stroke="{INK}" stroke-width="3.4" stroke-linejoin="round"/>'); i.line(38, 84, 82, 84, INK, 4)
    for s in (-1, 1):
        i.path([(60 + s * 18, 28), (60 + s * 34, 42), (60 + s * 18, 56)], VIOLET, 4.4, wob=.3)
    i.line(66, 26, 54, 58, OCHRE, 4)


def anthropology(i):
    i.path([(44, 12), (47, 26), (28, 44), (32, 74), (60, 84), (88, 74), (92, 44), (73, 26), (76, 12)], "#8f4a21", 3.4, "#eec7a2", wob=.4); i.ring(60, 12, 16, 4, "#8f4a21", 3, "#fff", n=10, wob=.3)
    i.path([(30, 50), (38, 42), (46, 52), (54, 43), (62, 53), (70, 43), (78, 52), (86, 43), (91, 50)], RED, 3, wob=.3); i.path([(32, 64), (60, 70), (89, 64)], INK, 2.4, wob=.3)


def biology(i):
    i.path([(60, 86), (59, 62), (60, 44)], GREEN, 3.6, wob=.4)
    i.leaf(60, 62, -.55, 50); i.leaf(59, 56, math.pi + .55, 50); i.leaf(60, 48, -math.pi / 2, 42)


def start(i):
    """A stone to stand on."""
    i.path([(14, 78), (26, 58), (60, 52), (96, 59), (108, 78)], OCHRE, 3.6, "#f8ecd0", True, wob=.6)
    i.path([(53, 52), (60, 36), (67, 52)], INK, 4, wob=.2); i.line(60, 36, 60, 20, INK, 5); i.dot(60, 11, 7, INK)


def circle(i):
    q = [(60 + 32 * math.cos(t), 45 + 32 * math.sin(t)) for t in (math.radians(-60 + 15 * k) for k in range(21))]
    i.path(q, RED, 5, wob=.4); x, y = q[-1]
    i.path([(x - 17, y - 1), (x, y), (x - 3, y + 17)], RED, 5, wob=.2)


def stairs(i):
    i.b.append(f'<path d="M8 84L9 69L26 70L27 56L44 57L44 43L62 44L63 30L80 31" fill="none" stroke="{VIOLET}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    for k in range(3):
        i.dot(90 + 9 * k, 24 - 7 * k, 3.2 - .6 * k, VIOLET)


def nest(i):
    """Five circles inside one another; the page writes the words."""
    for k, c, f in zip(range(5), (BLUE, TEAL, OCHRE, RED, VIOLET), ("#eef4fa", "#e6f4f0", "#fbf3df", "#fcebe5", "#f3e6f5")):
        rx, ry = 338 - 48 * k, 226 - 40 * k
        i.ring(350, 470 - ry - 6 * k, rx, ry, c, 4, f, n=24, wob=1.2)


def shore(i):
    """An island, shallow water, the deep sea, and fog above it."""
    i.b.append('<rect width="1000" height="330" rx="12" fill="#f6fafd"/>')
    i.path([(300, 168), (420, 176), (520, 190), (1000, 196), (1000, 330), (0, 330), (0, 230)], "none", 0, "#cfe3f5", True, wob=0)
    i.path([(490, 330), (570, 284), (660, 256), (820, 248), (1010, 252), (1010, 340), (700, 342)], "none", 0, "#8fb8dc", True, wob=1)
    i.path([(-6, 330), (-6, 150), (60, 124), (120, 116), (190, 146), (270, 116), (330, 160), (400, 226), (470, 330)], GREEN, 4, "#cfe6da", True, wob=1.5)
    for x, y in ((440, 222), (520, 262), (420, 292), (600, 232)):
        i.path([(x, y), (x + 14, y - 7), (x + 28, y), (x + 42, y - 7), (x + 56, y)], BLUE, 2.6)
    for x, y in ((650, 292), (760, 262), (860, 300), (930, 262)):
        i.path([(x, y), (x + 14, y - 7), (x + 28, y), (x + 42, y - 7), (x + 56, y)], "#eaf3fb", 2.6)
    for x, y, w in ((560, 50, 210), (700, 84, 250), (610, 118, 200), (800, 44, 170), (820, 128, 170), (590, 152, 330)):
        i.path([(x, y), (x + w * .25, y - 9), (x + w * .5, y), (x + w * .75, y - 9), (x + w, y)], "#b7c4ce", 9, wob=.8)
    x, y = 52, 126  # somebody who looks out over the water
    i.seg = lambda q, c, w: i.path(q, c, w, wob=.3)
    i.seg([(x - 7, y), (x, y - 20), (x + 7, y)], INK, 4); i.seg([(x, y - 20), (x, y - 40)], INK, 6); i.seg([(x, y - 36), (x + 18, y - 46)], INK, 4); i.dot(x, y - 50, 9, INK)


def ring(i):
    """Matter, life, thought and theory in a ring; the page writes the words."""
    P = [(300, 60), (520, 180), (300, 300), (80, 180)]
    for k, (c, t0) in enumerate(((BLUE, -72), (TEAL, 18), (RED, 108), (VIOLET, 198))):
        a = [math.radians(t0 + d) for d in (14, 28, 42, 54)]
        q = [(300 + 220 * math.cos(t), 180 + 120 * math.sin(t)) for t in a]
        i.path(q, c, 4.4, wob=.5)
        (x, y), (u, v) = q[-1], q[-2]
        d = math.atan2(y - v, x - u)
        i.path([(x - 15 * math.cos(d - .5), y - 15 * math.sin(d - .5)), (x, y), (x - 15 * math.cos(d + .5), y - 15 * math.sin(d + .5))], c, 4.4, wob=.2)


BIG = {"wood": ("table", "0 0 660 424"), "nest": ("nest", "0 0 700 480"), "shore": ("shore", "0 0 1000 330"), "ring": ("ring", "0 0 600 360")}
out = Path(sys.argv[1]) / "app/table"
out.mkdir(exist_ok=True)
for k, f in enumerate((wood, maths, philosophy, physics, sociology, statistics, politics, computing, anthropology, biology, start, circle, stairs, nest, shore, ring)):
    i = Ink(40 + k)
    f(i)
    name, box = BIG.get(f.__name__, (f.__name__, "0 0 120 90"))
    (out / f"{name}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}"{" preserveAspectRatio=" + chr(34) + "none" + chr(34) if f is wood else ""}>{"".join(i.b)}</svg>\n')
