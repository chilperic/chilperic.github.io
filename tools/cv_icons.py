"""Small ink icons for the CVs: each project icon shows the idea of the project, not a generic symbol.

    python3 tools/cv_icons.py path/to/chilperic_ode_solver/site/cv/sources/icons     # needs cairosvg

Writes one PDF per icon, in a box of 120 x 120. The icons are sketches; no measured value can be read from them.
"""
import math
import sys
from pathlib import Path

import cairosvg

from ink import BLUE, GREEN, INK, OCHRE, RED, TEAL, VIOLET, YEL, Ink

SOFT = "#51626f"
TAU = 2 * math.pi
ICONS = {}


def icon(f):
    ICONS[f.__name__] = f
    return f


def arrow(i, pts, c=INK, w=4, s=11):
    i.path(pts, c, w, wob=.3)
    (x0, y0), (x, y) = pts[-2], pts[-1]
    a = math.atan2(y - y0, x - x0)
    i.path([(x + s * math.cos(a + 2.5), y + s * math.sin(a + 2.5)), (x, y), (x + s * math.cos(a - 2.5), y + s * math.sin(a - 2.5))], c, w, wob=0)


def drop(i, x, y, s, c=BLUE):
    i.path([(x, y - s), (x + s * .62, y + s * .25), (x, y + s * .8), (x - s * .62, y + s * .25)], c, 2, c, True, wob=0)


def spark(i, x, y, r, c=OCHRE):
    i.ring(x, y, r, c=c, w=3.4, fill=YEL, wob=.4)
    for k in range(8):
        a = TAU * k / 8
        i.line(x + (r + 5) * math.cos(a), y + (r + 5) * math.sin(a), x + (r + 11) * math.cos(a), y + (r + 11) * math.sin(a), c, 3.2, wob=.2)


# ---- projects

@icon
def traits(i):
    """A plant that lives from two soil layers, water (blue) and nitrate (red), under a hot sun."""
    i.b.append('<rect x="8" y="69" width="104" height="23" fill="#f3e7cf"/><rect x="8" y="92" width="104" height="23" fill="#e5d2ab"/>')
    spark(i, 19, 20, 8)
    i.line(6, 69, 114, 69, INK, 4, wob=.6)
    i.line(8, 92, 112, 92, OCHRE, 2.2, dash="5 5", wob=.4)
    i.path([(70, 69), (69, 45), (71, 18)], GREEN, 4.6, wob=.3)
    for y, a, L in ((58, -.35, 42), (52, math.pi + .4, 40), (36, -.6, 34), (30, math.pi + .75, 26), (20, -1.45, 17)):
        i.leaf(70, y, a, L)
    for p in ([(70, 69), (68, 88), (71, 112)], [(70, 72), (52, 80), (40, 98)], [(70, 72), (88, 80), (97, 98)]):
        i.path(p, OCHRE, 3.8, wob=.4)
    drop(i, 22, 82, 7.5), drop(i, 84, 105, 7.5), drop(i, 106, 81, 7)
    for x, y in ((56, 104), (20, 104), (81, 88), (106, 106)):
        i.dot(x, y, 4, RED)


@icon
def c4(i):
    """The wreath of a C4 leaf: outer cells pass carbon inwards to the ring of cells around the vein."""
    for k in range(12):
        a = TAU * k / 12
        i.ring(60 + 46 * math.cos(a), 60 + 46 * math.sin(a), 10.5, c=GREEN, w=3, fill="#dcebe4", n=8, wob=.5)
    for k in range(7):
        a = TAU * (k + .5) / 7
        i.ring(60 + 24.5 * math.cos(a), 60 + 24.5 * math.sin(a), 10, c="#14493c", w=3, fill="#6fb296", n=8, wob=.4)
    i.ring(60, 60, 10.5, c=BLUE, w=3.4, fill="#d5e7f6", n=9, wob=.3)
    for a in (-.52, 1.57, 3.67):
        arrow(i, [(60 + r * math.cos(a), 60 + r * math.sin(a)) for r in (54, 42, 29)], RED, 4.4, 10)


@icon
def chain(i):
    """Fat synthesis in the liver: a zigzag chain that grows by two carbons at a time (red: the next two)."""
    i.path([(6, 50), (20, 24), (58, 14), (98, 22), (115, 42), (100, 66), (72, 82), (50, 104), (22, 102), (8, 80)], RED, 3, "#f6ddd2", True, wob=.4)
    p = [(15 + 10.6 * k, 58 + (11 if k % 2 else -11)) for k in range(6)]
    i.b.append('<path d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in p) + f'" fill="none" stroke="{OCHRE}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>')
    q = [(p[-1][0] + 10.6 * k, 58 + (11 if (k + 5) % 2 else -11)) for k in range(3)]
    i.b.append('<path d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in q) + f'" fill="none" stroke="{RED}" stroke-width="4.5" stroke-dasharray="5 6" stroke-linecap="round"/>')
    for x, y in p:
        i.dot(x, y, 6, INK)
    for x, y in q[1:]:
        i.ring(x, y, 6.5, c=RED, w=3.4, fill="#fff", n=8, wob=.2)


@icon
def switch(i):
    """Two stable states: the ball rests in one valley and needs a push to reach the other. The landscape is (x^2-1)^2."""
    X = [-1.42 + 2.84 * k / 60 for k in range(61)]
    P = [(60 + 37 * x, 96 - 44 * (x * x - 1) ** 2) for x in X]
    i.b.append('<path d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in P) + f'L{P[-1][0]:.1f} 110L{P[0][0]:.1f} 110Z" fill="#ece0f0"/>')
    i.b.append('<path d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in P) + f'" fill="none" stroke="{VIOLET}" stroke-width="5" stroke-linecap="round"/>')
    i.ring(23, 82, 10.5, c=INK, w=3.4, fill=OCHRE, n=10, wob=.2)
    i.ring(97, 82, 10.5, c=INK, w=2.8, n=10, wob=.2, dash="4 5")
    arrow(i, [(28, 60), (60, 26), (92, 60)], RED, 4.2)


@icon
def tcell(i):
    """Counting divisions: a dye is shared out at every division, so paler cells have divided more often."""
    rows = [(16, [60], 13, "#822e88"), (60, [34, 86], 12, "#c08cc4"), (103, [15, 45, 75, 105], 11, "#efe0f0")]
    for (y, xs, r, _), (y2, xs2, r2, _) in zip(rows, rows[1:]):
        for k, x in enumerate(xs):
            for x2 in xs2[2 * k:2 * k + 2]:
                i.line(x, y + r, x2, y2 - r2, INK, 3, wob=.4)
    for y, xs, r, c in rows:
        for x in xs:
            i.ring(x, y, r, c=VIOLET, w=3.4, fill=c, n=10, wob=.5)


@icon
def fokolab(i):
    """FokoLab: first draw your guess (red dashes), then the model answers (green line), in a browser window."""
    i.b.append(f'<rect x="7" y="12" width="106" height="96" rx="9" fill="#fff" stroke="{INK}" stroke-width="4"/><path d="M7 32H113" stroke="{INK}" stroke-width="3.4"/>')
    for x, c in ((19, RED), (30, OCHRE), (41, TEAL)):
        i.dot(x, 22, 3.6, c)
    i.b.append(f'<path d="M22 42V95H102" fill="none" stroke="{SOFT}" stroke-width="3" stroke-linecap="round"/>')
    i.path([(27, 88), (50, 80), (74, 64), (98, 46)], RED, 4.4, dash="1 8", wob=.8)
    i.path([(27 + 71 * t, 89 - 38 * 1.0 * (1 - math.exp(-3.2 * t) * math.cos(7.5 * t))) for t in [k / 14 for k in range(15)]], TEAL, 4.8, wob=0)


@icon
def fokoplot(i):
    """FokoPlot: one palette, used for the points, the line and the band of every figure."""
    for k, c in enumerate((BLUE, RED, TEAL, VIOLET, OCHRE)):
        i.ring(16 + 22 * k, 16, 8, c=c, w=2, fill=c, n=9, wob=.4)
    i.b.append(f'<path d="M14 36V106H108" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    i.path([(22, 84), (48, 74), (74, 52), (102, 30), (102, 56), (74, 74), (48, 92), (22, 98)], "none", 0, "#d5e7f6", True, wob=0)
    i.path([(22, 91), (48, 83), (74, 63), (102, 43)], BLUE, 4.6, wob=.2)
    for x, y in ((30, 80), (45, 92), (60, 66), (77, 71), (91, 42)):
        i.dot(x, y, 4.8, RED)


# ---- publications

@icon
def growth(i):
    """A growing cell whose metabolism goes round in a cycle."""
    i.ring(60, 60, 50, 44, c=VIOLET, w=4, fill="#f1e6f3", wob=.8)
    pts = [(60 + 24 * math.cos(a), 60 + 21 * math.sin(a)) for a in [-1.2 + 5.2 * k / 14 for k in range(15)]]
    arrow(i, pts, RED, 5, 13)
    i.dot(60, 60, 5.5, INK)


@icon
def kinetics(i):
    """An enzyme rate law: the rate levels off as substrate rises, v = S / (0.25 + S), among scattered points."""
    f = lambda s: s / (.25 + s)
    i.b.append(f'<path d="M14 12V106H110" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    i.path([(16 + 90 * k / 20, 104 - 100 * f(k / 20)) for k in range(21)], BLUE, 5, wob=0)
    for s, d in ((.08, 7), (.2, -8), (.38, 7), (.62, -6), (.88, 6)):
        i.dot(16 + 90 * s, 104 - 100 * f(s) + d, 5, RED)


@icon
def fluxes(i):
    """A metabolic network with one route through it carrying more flux."""
    n = [(14, 60), (48, 26), (48, 94), (82, 60), (108, 26), (108, 94)]
    for a, b in ((0, 2), (2, 3), (3, 5), (1, 4)):
        i.line(*n[a], *n[b], SOFT, 3, wob=.4)
    for a, b in ((0, 1), (1, 3), (3, 4)):
        i.line(*n[a], *n[b], TEAL, 8, wob=.4)
    for k, (x, y) in enumerate(n):
        i.ring(x, y, 9.5, c=INK, w=3.4, fill=YEL if k in (0, 1, 3, 4) else "#fff", n=9, wob=.3)


@icon
def book(i):
    """An open book with a curve on one page."""
    i.path([(60, 30), (38, 20), (10, 24)], INK, 4, wob=.2)
    i.path([(60, 30), (82, 20), (110, 24)], INK, 4, wob=.2)
    i.path([(60, 104), (38, 94), (10, 98)], INK, 4, wob=.2)
    i.path([(60, 104), (82, 94), (110, 98)], INK, 4, wob=.2)
    for x, y in ((10, 24), (60, 30), (110, 24)):
        i.line(x, y, x, y + 74, INK, 4, wob=.2)
    for y in (42, 57, 72):
        i.line(20, y, 48, y + 4, SOFT, 3, wob=.3)
    i.path([(70, 80), (80, 72), (88, 48), (102, 42)], RED, 4.6, wob=.2)


@icon
def paper(i):
    """A manuscript in preparation, with a leaf on it."""
    i.path([(24, 10), (24, 110)], INK, 4, wob=.2)
    i.b.append(f'<path d="M24 10H76L98 32V110H24ZM76 10V32H98" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    i.leaf(40, 66, -.45, 44)
    for y in (82, 95):
        i.line(37, y, 85, y, SOFT, 3, wob=.3)


# ---- sections: one quiet stroke colour, so that the project icons stay the loudest

@icon
def s_profile(i):
    """A person and a question."""
    i.ring(48, 36, 20, c=RED, w=7, n=10, wob=.4)
    i.path([(10, 108), (18, 76), (48, 66), (78, 76), (86, 108)], RED, 7, wob=.4)
    i.path([(86, 22), (98, 12), (110, 22), (98, 38), (97, 48)], RED, 7, wob=.2)
    i.dot(97, 63, 5, RED)


@icon
def s_experience(i):
    """A path with stops."""
    i.path([(12, 104), (52, 96), (44, 62), (84, 52), (80, 22), (108, 14)], RED, 7, wob=.3)
    for x, y in ((12, 104), (48, 78), (84, 48), (108, 14)):
        i.ring(x, y, 8, c=RED, w=6, fill="#fff", n=8, wob=.2)


@icon
def s_projects(i):
    """A magnifying glass."""
    i.ring(48, 48, 35, c=RED, w=7.5, wob=.5)
    i.line(74, 74, 108, 108, RED, 11, wob=.2)
    i.path([(30, 52), (42, 38), (54, 56), (66, 42)], RED, 6, wob=.2)


@icon
def s_methods(i):
    """A spiral into a steady state."""
    arrow(i, [(50 + 62 * math.exp(-.13 * t) * math.cos(t), 56 + 62 * math.exp(-.13 * t) * math.sin(t)) for t in [k * .4 for k in range(33)]], RED, 7, 1)
    i.dot(50, 56, 8, RED)


@icon
def s_education(i):
    """A graduation cap."""
    i.b.append(f'<path d="M60 22L112 46L60 70L8 46Z" fill="none" stroke="{RED}" stroke-width="7" stroke-linejoin="round"/>')
    i.path([(30, 60), (32, 86), (60, 96), (88, 86), (90, 60)], RED, 7, wob=.3)
    i.path([(110, 48), (109, 68), (110, 88)], RED, 6, wob=.3)


@icon
def s_publications(i):
    """A page of text."""
    i.b.append(f'<path d="M22 10H76L98 32V110H22Z" fill="none" stroke="{RED}" stroke-width="7" stroke-linejoin="round"/>')
    for y, x in ((48, 82), (68, 82), (88, 62)):
        i.line(39, y, x, y, RED, 6, wob=.3)


@icon
def s_teaching(i):
    """A board with a curve on it."""
    i.b.append(f'<path d="M10 16H110V80H10ZM36 82L26 110M84 82L94 110" fill="none" stroke="{RED}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>')
    i.path([(26, 64), (48, 58), (66, 36), (94, 32)], RED, 6, wob=.2)


# ---- contact

def line_icon(d, dots=""):
    return lambda i: i.b.append(f'<path d="{d}" fill="none" stroke="{BLUE}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>{dots}')


B = f'fill="{BLUE}"'
ICONS |= {
    "c_phone": line_icon("M34 12C22 14 12 24 14 38C20 74 46 100 82 106C96 108 106 98 108 86L82 70L68 82C54 74 46 66 38 52L50 38Z"),
    "c_home": line_icon("M10 60L60 14L110 60M24 50V106H96V50M50 106V76H70V106"),
    "c_mail": line_icon("M10 26H110V96H10ZM12 30L60 68L108 30"),
    "c_place": line_icon("M60 112C36 80 24 64 24 46A36 36 0 0 1 96 46C96 64 84 80 60 112Z", f'<circle cx="60" cy="46" r="12" fill="{BLUE}"/>'),
    "c_web": line_icon("M60 10A50 50 0 1 0 60 110A50 50 0 1 0 60 10M60 10C32 40 32 80 60 110C88 80 88 40 60 10M12 60H108"),
    "c_code": line_icon("M36 28L8 60L36 92M84 28L112 60L84 92M70 18L50 102"),
    "c_id": line_icon("M10 22H110V98H10ZM66 48H94M66 70H86M24 84C26 66 50 66 52 84", f'<circle cx="38" cy="50" r="10" fill="{BLUE}"/>'),
    # links
    "l_page": line_icon("M24 10H74L98 34V110H24ZM44 52H78M44 76H78"),
    "l_link": line_icon("M50 70L70 50M44 46L26 64A21 21 0 0 0 56 94L70 80M76 74L94 56A21 21 0 0 0 64 26L50 40"),
    # methods: the thing itself where it can be drawn
    "m_models": line_icon("M38 36H76M66 24L80 36L66 48M82 84H44M54 72L40 84L54 96", f'<circle cx="18" cy="60" r="16" {B}/><circle cx="102" cy="60" r="16" {B}/>'),
    "m_dynamics": line_icon("M8 60C20 8 36 8 48 60S74 100 84 60S102 40 112 58"),
    "m_inference": line_icon("M8 100C38 100 42 20 60 20S82 100 112 100M60 46V100"),
    "m_optimum": line_icon("M10 18C22 118 78 118 110 34", f'<circle cx="55" cy="74" r="13" {B}/>'),
    "m_code": line_icon("M8 18H112V102H8ZM28 44L46 60L28 76M58 78H88"),
    "m_practice": line_icon("M34 32V88M34 66C34 50 84 66 84 40", f'<circle cx="34" cy="20" r="13" {B}/><circle cx="34" cy="100" r="13" {B}/><circle cx="84" cy="28" r="13" {B}/>'),
    "m_languages": line_icon("M10 14H110V82H58L32 106V82H10ZM34 38H86M34 58H70"),
    # teaching, awards and training
    "t_teaching": line_icon("M10 14H110V80H10ZM38 82L28 110M82 82L92 110M30 60L52 42L68 52L92 32"),
    "t_people": line_icon("M8 104C10 70 62 70 64 104M76 72C96 66 110 80 112 102", f'<circle cx="36" cy="44" r="18" {B}/><circle cx="86" cy="42" r="15" {B}/>'),
    "t_service": line_icon("M12 46H38L92 16V96L38 68H12ZM30 70L38 106H54M108 44V68"),
    "t_award": line_icon("M34 12H86V44C86 84 34 84 34 44ZM34 22H12C12 46 20 54 36 56M86 22H108C108 46 100 54 84 56M60 74V104M38 106H82"),
    "t_fellowship": line_icon("M42 74L32 112L60 96L88 112L78 74", f'<circle cx="60" cy="44" r="34" fill="none" stroke="{BLUE}" stroke-width="9"/><circle cx="60" cy="44" r="11" {B}/>'),
    "t_training": line_icon("M60 28C44 16 26 14 8 18V98C26 94 44 96 60 108C76 96 94 94 112 98V18C94 14 76 16 60 28V106"),
    "t_mentor": line_icon("M60 110V62M60 70C28 74 16 56 14 32C44 30 58 44 60 70M60 58C62 32 78 18 106 18C106 46 90 60 60 58"),
    # degrees before the research projects
    "e_maths": line_icon("M12 104H104L12 20ZM12 84H32V104M66 40C78 18 100 18 108 34"),
    "e_school": line_icon("M10 106V54L60 18L110 54V106ZM48 106V74H72V106M60 18V4"),
}


def svg(name):
    i = Ink(7)
    ICONS[name](i)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="120" height="120">{"".join(i.b)}</svg>'


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for name in ICONS:
        cairosvg.svg2pdf(bytestring=svg(name).encode(), write_to=str(out / f"{name}.pdf"))
    print(len(ICONS), "icons in", out)
