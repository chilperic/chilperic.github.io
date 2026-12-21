"""Logo marks for chilperic.github.io.

    python3 tools/marks.py

Writes assets/marks/<name>.svg. The project marks are redrawn from the owner's
own logos (FokoLab brand and laboratory logos, the Plant Logic project mark) as
one family: same tile, same stroke weight, the owner's palette. The site mark
(assets/marks/site.svg) is the FokoLab spiral carrying one motif per project.
The Plant Logic mark is copied unchanged from the r27 repository
(Trait-Design/art/project-mark), because it is already the owner's final mark.
"""
from __future__ import annotations

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets" / "marks"

TEAL, RUST, SAND, SAGE, GREEN, PURPLE, BLUE = "#1c6672", "#a85c35", "#d7a35f", "#6f8f5c", "#486b44", "#725f95", "#245e7b"
DEEP, GOLD = "#0E3F33", "#C98E26"
TILE = "#fbfaf6"


def wrap(body, label, tile=True, vb=64):
    bg = (f'<rect x="1" y="1" width="62" height="62" rx="16" fill="{TILE}" stroke="#d8dfdc" stroke-width="1.4"/>'
          if tile else "")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vb} {vb}" role="img" aria-label="{label}">'
            f'<title>{label}</title>{bg}{body}</svg>\n')


def leaf(cx, cy, L, w, ang, fill, stroke=None, sw=0):
    """Pointed leaf from base (cx, cy) along angle ang (degrees)."""
    a = math.radians(ang)
    ux, uy, px, py = math.cos(a), math.sin(a), -math.sin(a), math.cos(a)
    tx, ty = cx + ux * L, cy + uy * L
    c1 = (cx + ux * L * .3 + px * w, cy + uy * L * .3 + py * w)
    c2 = (cx + ux * L * .75 + px * w * .8, cy + uy * L * .75 + py * w * .8)
    c3 = (cx + ux * L * .75 - px * w * .8, cy + uy * L * .75 - py * w * .8)
    c4 = (cx + ux * L * .3 - px * w, cy + uy * L * .3 - py * w)
    d = (f"M{cx:.1f},{cy:.1f} C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {tx:.1f},{ty:.1f} "
         f"C{c3[0]:.1f},{c3[1]:.1f} {c4[0]:.1f},{c4[1]:.1f} {cx:.1f},{cy:.1f}z")
    st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else ""
    return f'<path d="{d}" fill="{fill}"{st}/>'


SPIRAL = "M8 40C14 15 31 8 43 18c12 10 5 28-8 27-11-1-15-14-7-21 7-6 18-2 22 8 4 10-2 20-12 24"


def site(tile=False):
    """FokoLab spiral (the owner's brand) carrying one motif per project."""
    b = ['<style>.sp{stroke:%s}.fp{fill:%s}@media (prefers-color-scheme:dark){.sp{stroke:#7cc8cc}.fp{fill:#7cc8cc}}'
         '@media (prefers-reduced-motion:no-preference){.sp{stroke-dasharray:100;stroke-dashoffset:100;animation:draw 1.6s .15s ease-out forwards}'
         '.mo{opacity:0;animation:pop .5s ease-out forwards}.m1{animation-delay:.2s}.m2{animation-delay:.7s}.m3{animation-delay:1.1s}.m4{animation-delay:1.5s}.m5{animation-delay:1.7s}}'
         '@keyframes draw{to{stroke-dashoffset:0}}@keyframes pop{to{opacity:1}}</style>' % (TEAL, TEAL)]
    b.append('<g transform="translate(7.5 5.5) scale(.8)">')
    b.append(f'<path class="sp" pathLength="100" d="{SPIRAL}" fill="none" stroke-width="5" stroke-linecap="round"/>')
    # fatty acid: a short carbon chain under the orbit
    pts = [(19, 49), (23.5, 44.5), (28, 48), (32.5, 43.5), (37, 47)]
    b.append('<g class="mo m3"><path d="M' + " L".join(f"{x},{y}" for x, y in pts) + f'" fill="none" stroke="{RUST}" stroke-width="3.2" '
             'stroke-linecap="round" stroke-linejoin="round"/></g>')
    # plant logic: gold outline leaf where the trajectory starts; leaf model: green leaf at its peak
    b.append('<g class="mo m1">' + leaf(8, 40, 17, 6, -118, "none", GOLD, 3) + '</g>')
    b.append('<g class="mo m2">' + leaf(43, 18, 17, 6, -38, GREEN)
             + '<path d="M43 18 l10.5 -8" stroke="#fbfaf6" stroke-width="1.2" stroke-linecap="round"/></g>')
    # T cells: the trajectory ends in a cell dividing in two
    b.append(f'<g class="mo m4"><circle cx="35" cy="57" r="5" fill="{PURPLE}"/><circle cx="43.5" cy="57" r="5" fill="{PURPLE}" opacity=".7"/></g>')
    b.append('<circle class="fp mo m5" cx="29" cy="31" r="4"/></g>')
    return wrap("".join(b), "Chilperic Foko Kuate", tile)


def fokolab():
    body = (f'<g transform="translate(6.4 6.4) scale(.8)"><path d="{SPIRAL}" fill="none" stroke="{TEAL}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M18 47c7-9 15-12 24-10 7 2 11 7 15 13" fill="none" stroke="{RUST}" stroke-width="3" stroke-linecap="round"/>'
            f'<circle cx="8" cy="40" r="4" fill="{SAND}"/><circle cx="43" cy="18" r="4" fill="{SAGE}"/>'
            f'<circle cx="38" cy="56" r="4" fill="{PURPLE}"/><circle cx="29" cy="31" r="3.2" fill="{TEAL}"/></g>')
    return wrap(body, "FokoLab")


def leaf_model():
    body = (f'<g fill="none" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M13 44c18 5 33-4 39-28-24-2-38 8-39 28Z" fill="#e3ecd9" stroke="{GREEN}" stroke-width="2.8"/>'
            f'<path d="M16 42c11-8 20-14 33-23" stroke="{GREEN}" stroke-width="2.2"/>'
            f'<path d="M27 34l-2-7M35 28l-1-7M31 31l7 2M39 25l6 2" stroke="{GREEN}" stroke-width="1.6"/>'
            f'<circle cx="16" cy="17" r="4.6" stroke="{RUST}" stroke-width="2.6"/>'
            f'<path d="M16 8.5v2M16 23v2M7.5 17h2M22.5 17h2" stroke="{RUST}" stroke-width="2"/>'
            f'<path d="M47 41c3 4 4.5 6.5 4.5 8.3a4.5 4.5 0 0 1-9 0c0-1.8 1.5-4.3 4.5-8.3Z" fill="{BLUE}" stroke="{BLUE}" stroke-width="1.6"/>'
            f'</g>')
    return wrap(body, "Coupled leaf model")


def fatty_acid():
    body = (f'<g fill="none" stroke="{RUST}" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M15 17v30M15 19h8l5-4 6 8 6-8 6 8 5-4M15 32h8l5-4 6 8 6-8 6 8 5-4M15 45h8l5-4 6 8 6-8 6 8"/>'
            f'<circle cx="15" cy="19" r="2.4" fill="{TILE}"/><circle cx="15" cy="32" r="2.4" fill="{TILE}"/>'
            f'<circle cx="15" cy="45" r="2.4" fill="{TILE}"/></g>')
    return wrap(body, "Fatty-acid metabolism")


def tcell():
    body = (f'<g stroke="{PURPLE}" stroke-width="2.5" stroke-linecap="round">'
            f'<circle cx="19" cy="32" r="9.5" fill="#e6e0f0"/><circle cx="43" cy="19" r="7.5" fill="#efebf5"/>'
            f'<circle cx="43" cy="45" r="7.5" fill="#efebf5"/><path d="M29 28.5l6-7m-6 14 6 7" fill="none"/></g>'
            f'<circle cx="18.5" cy="32.5" r="3.4" fill="{PURPLE}"/><circle cx="42.5" cy="19.5" r="2.4" fill="{PURPLE}" opacity=".75"/>'
            f'<circle cx="42.5" cy="45.5" r="2.4" fill="{PURPLE}" opacity=".75"/>')
    return wrap(body, "T-cell proliferation")


def plant_logic():
    src = Path("/home/user/r27-trait-design/Trait-Design/art/project-mark/Project-Mark-colour.svg")
    s = src.read_text()
    inner = s[s.index(">") + 1:s.rindex("</svg>")]
    body = f'<g transform="translate(5 5) scale(.054)">{inner}</g>'
    return wrap(body, "Plant Logic &amp; Trait Design")


MARKS = {"site": site, "fokolab": fokolab, "leaf-model": leaf_model, "fatty-acid": fatty_acid, "tcell": tcell}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in MARKS.items():
        (OUT / f"{name}.svg").write_text(fn())
    (OUT / "site-tile.svg").write_text(site(True))
    pl = OUT / "plant-logic.svg"
    try:
        pl.write_text(plant_logic())
    except FileNotFoundError:
        print("r27 repository not found; kept", pl)
    print("wrote", sorted(p.name for p in OUT.iterdir()))


if __name__ == "__main__":
    main()
