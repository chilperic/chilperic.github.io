"""The living world of the start page: a person, a book and a plant on one meadow, with tiny lenses hidden inside them.

world(links) returns the picture and its frame; assets/js/world.js moves the camera and draws what is inside the lenses.
Without a script the picture is still there and every place is a link. The real size of things is told by the bar, not by the drawing.
"""
import math

import bigmap
import scenes
from bigmap import SOIL, TAU, Art
from ink import GREEN, INK, OCHRE, SOFT, TEAL, YEL

GROUND = 560
# place: x, y, radius of the lens (or of the area to look at), name, real size of the scale bar at that place in metres
PLACES = {
    "fatty-acid": (548, 418, 6.4, "an enzyme in the liver", 1e-8),
    "tcell": (571, 340, 6.0, "a cell that defends us", 1e-5),
    "fokolab": (805, 590, 92, "the models", 0),
    "leaf-model": (1010, 372, 7.5, "inside a leaf", 5e-5),
    "plant-logic": (1075, 470, 250, "the whole plant", .2),
}


def person(i, x, y):
    """Someone who asks questions: standing, one arm towards the plant."""
    skin, dark = "#8a5a3c", "#2b1d18"
    for a, b in ((-16, -22), (16, 24)):  # legs and shoes
        i.path([(x + a, y - 128), (x + a * 1.05, y - 66), (x + b, y - 8)], INK, 25, wob=.4)
        i.path([(x + b - 7, y - 4), (x + b + 14, y - 3)], "#b13e06", 12, wob=.3)
    i.path([(x + 26, y - 222), (x + 62, y - 196), (x + 104, y - 214)], INK, 21, wob=.4)  # arm to the plant
    i.path([(x + 26, y - 222), (x + 62, y - 196), (x + 104, y - 214)], skin, 16, wob=.4)
    i.ring(x + 110, y - 218, 9, c=INK, w=2.4, fill=skin, n=8, wob=.4)
    i.path([(x - 30, y - 220), (x - 52, y - 176), (x - 38, y - 134)], INK, 21, wob=.4)
    i.path([(x - 30, y - 220), (x - 52, y - 176), (x - 38, y - 134)], skin, 16, wob=.4)
    i.path([(x - 9, y - 256), (x + 9, y - 256), (x + 10, y - 226), (x - 10, y - 226)], INK, 2.4, skin, True, wob=.3)  # neck
    i.path([(x - 14, y - 236), (x + 14, y - 236), (x + 40, y - 222), (x + 32, y - 170), (x + 33, y - 116), (x, y - 110), (x - 33, y - 116), (x - 32, y - 170), (x - 40, y - 222)], INK, 3, "#a8d3cd", True, wob=.6)
    for k in range(13):  # dreadlocks: behind the head and down to the shoulders
        a = -3.25 + k * .278
        hx, hy, out = x + 22 * math.cos(a), y - 287 + 24 * math.sin(a), math.cos(a)
        L = 26 + 17 * abs(out) + 5 * (k % 3)
        i.path([(hx, hy), (hx + 11 * out, hy + 5), (hx + 14 * out, hy + L * .55), (hx + 11 * out + (3 if k % 2 else -2), hy + L)], dark, 6.6, wob=.7)
        i.path([(hx + 11 * out, hy + 5), (hx + 14 * out, hy + L * .55), (hx + 11 * out + (3 if k % 2 else -2), hy + L)], "#6b4a3a", 1.4, wob=.3)
    i.path([(x - 9, y - 256), (x + 9, y - 256), (x + 12, y - 232), (x, y - 226), (x - 12, y - 232)], skin, 1, skin, True, wob=0)
    i.path([(x - 23, y - 292), (x - 23, y - 272), (x - 12, y - 255), (x + 2, y - 250), (x + 15, y - 256), (x + 24, y - 272), (x + 23, y - 292), (x, y - 306)], INK, 2.6, skin, True, wob=.3)
    i.path([(x - 22, y - 272), (x - 13, y - 259), (x + 2, y - 254), (x + 16, y - 260), (x + 23, y - 272), (x + 19, y - 256), (x + 3, y - 245), (x - 12, y - 250)], dark, 1.5, dark, True, wob=.3)  # beard
    for k in range(8):  # and over the forehead
        q = x - 21 + k * 6
        i.path([(x + (q - x) * .4, y - 313 + abs(q - x) * .25), (q, y - 306 + abs(q - x) * .35), (q + (q - x) * .22, y - 293 + abs(q - x) * .25)], dark, 6.6, wob=.5)
    for s in (-1, 1):
        i.ring(x + 4 + s * 9.5, y - 280, 7.2, 6.4, INK, 1.8, "#ffffff55", 9, wob=.2)
        i.dot(x + 6 + s * 9.5, y - 280, 1.9)
    i.line(x + 1, y - 281, x + 7, y - 281, INK, 1.8, wob=.1)
    i.path([(x - 3, y - 265), (x + 5, y - 262), (x + 13, y - 266)], "#fcfdfe", 2.4, wob=.1)
    i.path([(x - 26, y - 146), (x - 18, y - 156), (x + 8, y - 155), (x + 21, y - 149), (x + 4, y - 140), (x - 12, y - 131), (x - 25, y - 133)], "#a4532f", 2.2, "#e2a184", True, wob=.4)  # the liver


def world(links):
    back, me = Art(8), Art(5)
    scenes.hill(back, 1600, 478, H=700, wave=16)
    for x, y, s, f in ((120, 486, .75, 1), (180, 494, .55, 0), (1390, 482, .7, 0), (1450, 488, .5, 1), (930, 494, .4, 1)):
        bigmap.tree(back, x, y, s, f)
    sun = Art(3)
    sun.ring(1330, 118, 38, c=OCHRE, w=4, fill=YEL)
    for k in range(9):
        a = k * TAU / 9
        sun.seg([(1330 + 52 * math.cos(a), 118 + 52 * math.sin(a)), (1330 + 68 * math.cos(a), 118 + 68 * math.sin(a))], OCHRE, 3.6)
    ground = [(-900 + k * 200, GROUND + (5 if k % 2 else -3)) for k in range(18)]
    soil = Art(6)
    soil.path(ground + [(2500, 1500), (-900, 1500)], "none", 0, SOIL, True, wob=0)
    soil.path(ground, OCHRE, 4, wob=0)
    for k in range(90):
        x, y = -300 + soil.r.random() * 2200, GROUND + 26 + soil.r.random() * 250
        soil.seg([(x, y), (x + 7, y + soil.r.uniform(-2, 2))], "#c2a06f", 2.4)
    grass = Art(7)
    for k in range(130):
        x = -300 + grass.r.random() * 2200
        grass.seg([(x, GROUND + 2), (x + grass.r.uniform(-7, 7), GROUND - 7 - grass.r.random() * 13)], GREEN, 2)
    person(me, 566, GROUND + 14)
    clouds = "".join(f'<g class="drift" style="animation-duration:{d}s">{scenes.part(lambda i: bigmap.cloud(i, 0, 0, s), x, y)}</g>' for x, y, s, d in ((280, 40, .9, 47), (760, -10, .7, 61), (1480, 120, .8, 53)))
    j = lambda i: "".join(i.b)
    book = scenes.part(bigmap.own, 805, 610, .82, 1546, 1074)
    plant = f'<g id="w-plant">{scenes.set_plant(1075, GROUND, .82)}</g>'
    lens = "".join(f'<g class="lens" id="w-{k}" transform="translate({x} {y}) scale({r / 100})"><circle r="100" fill="#fcfdfe" stroke="{INK}" stroke-width="5"/><g></g></g>' for k, (x, y, r, *_) in PLACES.items() if r < 50)
    spots = "".join(f'<a href="{links[k]}" data-stop="{k}" aria-label="{n}" tabindex="-1"><circle cx="{x}" cy="{y}" r="{max(26, min(r, 60))}" fill="#fff" fill-opacity="0"/>'
                    + (f'<circle class="beat" cx="{x}" cy="{y}" r="15" fill="none" stroke="#b13e06" stroke-width="3"/>' if r < 50 else "") + "</a>" for k, (x, y, r, n, _) in reversed(list(PLACES.items())))
    pic = f'<svg id="w-svg" viewBox="60 -110 1480 850" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect x="-900" y="-1500" width="3400" height="2100" fill="#fcfdfe"/>{j(sun)}{clouds}{j(back)}{j(soil)}{plant}{j(grass)}{book}{j(me)}<g id="w-drops"></g>{lens}{spots}</svg>'
    names = "".join(f'<a class="w-name" href="{links[k]}" data-stop="{k}" data-x="{x}" data-y="{y}" data-r="{r}" data-bar="{b}">{n}</a>' for k, (x, y, r, n, b) in PLACES.items())
    return f"""<section id="world" aria-label="My work as a world you can walk into">{pic}<nav id="w-names" aria-label="Five places to look closer">{names}</nav>
<div id="w-card" role="region" aria-labelledby="w-ask" tabindex="-1" hidden></div><p id="w-bar" hidden><span></span><b></b></p></section>"""
