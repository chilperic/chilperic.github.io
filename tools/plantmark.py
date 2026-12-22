"""Plant Logic & Trait Design mark, second version (22 Dec 2026).

Redrawn from the owner's mark (a dark-green pinnate leaf beside a gold outline
leaf with venation and a mesh). The two leaves become the two halves of one leaf:

* left half, deep green: the plant as it grows, toothed margin and side veins;
* right half, gold: the plant as a model, a triangulated trait lattice;
* the midrib is the route of single improving steps, from a C3 base to a
  Kranz ring (C4) at the tip;
* below the ground line, a taproot with two laterals: soil, water and nitrate.

    python3 tools/plantmark.py     # writes assets/marks/plant-logic*.svg
"""
from __future__ import annotations

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets" / "marks"
DEEP, GOLD, TILE = "#0e3f33", "#c98e26", "#fbfaf6"
S = 200  # viewBox


def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return (u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0],
            u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1])


BASE, TIP = (100, 150), (122, 14)
MID = (BASE, (95, 108), (106, 58), TIP)          # midrib, a gentle S
LEFT = (BASE, (38, 134), (52, 56), TIP)          # left margin
RIGHT = (BASE, (166, 128), (164, 66), TIP)       # right margin


def pts(curve, n=60):
    return [bez(*curve, i / n) for i in range(n + 1)]


def d(points, close=False):
    s = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return s + ("z" if close else "")


def toothed(curve, n=90, teeth=6, depth=7):
    """Left margin with forward-pointing teeth (tomato-like leaflet margin)."""
    out = []
    P = pts(curve, n)
    for i, (x, y) in enumerate(P):
        if 0 < i < n:
            t = i / n
            k = (t * teeth) % 1
            amp = depth * (k ** 2.2) * math.sin(math.pi * t)
            x0, y0 = P[i - 1]
            x1, y1 = P[i + 1]
            nx, ny = -(y1 - y0), (x1 - x0)
            L = math.hypot(nx, ny) or 1
            out.append((x + nx / L * amp, y + ny / L * amp))
        else:
            out.append((x, y))
    return out


def mark(tile=True, dark=False):
    deep = "#e6efe9" if dark else DEEP
    vein = DEEP if dark else "#ffffff"
    gold = "#e0b257" if dark else GOLD
    mid = pts(MID)
    left = toothed(LEFT)
    right = pts(RIGHT)
    g = []
    if tile:
        g.append(f'<rect x="2" y="2" width="196" height="196" rx="48" fill="{"#0e1513" if dark else TILE}" '
                 f'stroke="{"#293431" if dark else "#d8dfdc"}" stroke-width="2.5"/>')
    # ground line and roots
    g.append(f'<path d="M56 160 H144" stroke="{gold}" stroke-width="3.2" stroke-linecap="round"/>')
    g.append(f'<path d="M100 148 C99 162 101 172 99 188 M100 168 C92 172 86 176 80 184 M100 172 C108 175 114 179 120 186" '
             f'stroke="{deep}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    # left half: filled, toothed
    g.append(f'<path d="{d(left + mid[::-1], True)}" fill="{deep}"/>')
    for t in (.22, .38, .54, .70, .84):
        x, y = bez(*MID, t)
        lx, ly = bez(*LEFT, min(.98, t + .1))
        cx, cy = (x + lx) / 2, (y + ly) / 2 + 6
        g.append(f'<path d="M{x:.1f},{y:.1f} Q{cx:.1f},{cy:.1f} {lx + (x - lx) * .18:.1f},{ly + (y - ly) * .18:.1f}" '
                 f'stroke="{vein}" stroke-width="2.2" fill="none" stroke-linecap="round" opacity=".9"/>')
    # right half: gold outline and lattice clipped to it
    g.append(f'<clipPath id="rh"><path d="{d(mid + right[::-1], True)}"/></clipPath>')
    lat = []
    step = 19
    for r in range(-2, 14):
        for c in range(-2, 12):
            x = 92 + c * step + (step / 2 if r % 2 else 0)
            y = 156 - r * step * .866
            lat.append((x, y))
            for dx, dy in ((step, 0), (step / 2, -step * .866), (-step / 2, -step * .866)):
                g.append(f'<path d="M{x:.1f},{y:.1f} l{dx:.1f},{dy:.1f}" stroke="{gold}" stroke-width="1.3" opacity=".75" clip-path="url(#rh)"/>')
    g.append(f'<g clip-path="url(#rh)">' + "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.1" fill="{gold}"/>' for x, y in lat) + "</g>")
    g.append(f'<path d="{d(right)}" stroke="{gold}" stroke-width="5" fill="none" stroke-linejoin="round" stroke-linecap="round"/>')
    # midrib route: steps from base to tip, ending in a Kranz ring
    g.append(f'<path d="{d(mid)}" stroke="{vein}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    for t in (.12, .28, .44, .58, .70):
        x, y = bez(*MID, t)
        g.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.6" fill="{gold}" stroke="{vein}" stroke-width="1.8"/>')
    kx, ky = bez(*MID, .82)
    g.append(f'<circle cx="{kx:.1f}" cy="{ky:.1f}" r="8" fill="{vein}" stroke="{gold}" stroke-width="2.6"/>')
    for k in range(7):
        a = 2 * math.pi * k / 7
        g.append(f'<circle cx="{kx + 5 * math.cos(a):.1f}" cy="{ky + 5 * math.sin(a):.1f}" r="1.7" fill="{deep if not dark else DEEP}"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" role="img" aria-label="Plant Logic &amp; Trait Design">'
            f'<title>Plant Logic &amp; Trait Design</title>{"".join(g)}</svg>\n')


def lockup():
    m = mark(tile=False)
    inner = m[m.index(">", m.index("<title")) + 1:]
    inner = inner[inner.index("</title>") + 8:].replace("</svg>\n", "")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 200" role="img" aria-label="Plant Logic &amp; Trait Design">'
            f'<title>Plant Logic &amp; Trait Design</title><g>{inner}</g>'
            f'<text x="210" y="96" font-family="Fraunces, Georgia, serif" font-weight="600" font-size="54" fill="{DEEP}">Plant Logic</text>'
            f'<text x="212" y="146" font-family="Inter, Arial, sans-serif" font-weight="600" font-size="30" fill="{GOLD}">&amp; Trait Design</text></svg>\n')


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    # plant-logic.svg (the night tile) is written by tools/logo_family.py
    (OUT / "plant-logic-clear.svg").write_text(mark(tile=False))
    (OUT / "plant-logic-dark.svg").write_text(mark(dark=True))
    (OUT / "plant-logic-reverse.svg").write_text(mark(tile=False, dark=True))
    (OUT / "plant-logic-lockup.svg").write_text(lockup())
    print("wrote plant-logic marks")


if __name__ == "__main__":
    main()
