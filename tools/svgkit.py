"""Small drawing helpers shared by the graphical abstracts and the logo marks."""
from __future__ import annotations

import math
import random

SANS = "Inter, 'Helvetica Neue', Arial, sans-serif"


def f(x: float) -> str:
    return f"{x:.1f}"


def text(x, y, s, size=15, fill="#fff", weight=500, anchor="start", extra=""):
    return (f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}" {extra}>{s}</text>')


def halo_text(x, y, s, size=15, fill="#fff", halo="#0b1726", weight=600, anchor="start"):
    """Text with a soft outline so it reads over a picture."""
    return (f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" '
            f'fill="{fill}" stroke="{halo}" stroke-width="4" stroke-linejoin="round" paint-order="stroke">{s}</text>')


def radial(id_, c0, c1, cx=.35, cy=.3, r=.75):
    return (f'<radialGradient id="{id_}" cx="{cx}" cy="{cy}" r="{r}"><stop offset="0" stop-color="{c0}"/>'
            f'<stop offset="1" stop-color="{c1}"/></radialGradient>')


def linear(id_, stops, x2=0, y2=1):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a}"' if a is not None else "") + "/>"
                for o, c, a in stops)
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">{s}</linearGradient>'


def magnifier(cx, cy, r, clip_id, content, ring="#ffffff", src=None, title=None, title_side="below"):
    """A round inset: clipped content, a glass ring, and leader lines to the source point."""
    out = []
    if src:
        sx, sy = src
        d = math.hypot(cx - sx, cy - sy)
        a = math.atan2(sy - cy, sx - cx)
        da = math.asin(min(.99, r / max(d, r + 1)))
        for s in (-1, 1):
            tx = cx + r * math.cos(a + s * (math.pi / 2 - da))
            ty = cy + r * math.sin(a + s * (math.pi / 2 - da))
            out.append(f'<path d="M{f(sx)},{f(sy)} L{f(tx)},{f(ty)}" stroke="{ring}" stroke-opacity=".55" stroke-width="1.2"/>')
        out.append(f'<circle cx="{f(sx)}" cy="{f(sy)}" r="9" fill="none" stroke="{ring}" stroke-width="1.6"/>')
    out.append(f'<clipPath id="{clip_id}"><circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}"/></clipPath>')
    out.append(f'<circle cx="{f(cx)}" cy="{f(cy+6)}" r="{f(r+6)}" fill="#000" opacity=".25"/>')
    out.append(f'<g clip-path="url(#{clip_id})">{content}</g>')
    out.append(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="none" stroke="{ring}" stroke-width="5"/>')
    out.append(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r-4)}" fill="none" stroke="#000" stroke-opacity=".12" stroke-width="3"/>')
    out.append(f'<path d="M{f(cx-r*.62)},{f(cy-r*.62)} A{f(r*.88)},{f(r*.88)} 0 0 1 {f(cx+r*.1)},{f(cy-r*.86)}" '
               f'stroke="#fff" stroke-opacity=".55" stroke-width="3" fill="none" stroke-linecap="round"/>')
    if title:
        ty = cy + r + 26 if title_side == "below" else cy - r - 14
        out.append(halo_text(cx, ty, title, 15, "#ffffff", anchor="middle"))
    return "".join(out)


def leaflet_path(cx, cy, ang, L, w, serr=0, seed=0):
    """Ovate leaflet with optional serrated margin; returns a path d string."""
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    px, py = -uy, ux
    rnd = random.Random(seed)
    pts_l, pts_r = [], []
    n = 14
    for i in range(n + 1):
        t = i / n
        width = w * math.sin(math.pi * t ** .8) * (1 - .25 * t)
        jag = serr * (1 if i % 2 else -.3) * (rnd.random() * .5 + .75) if 0 < i < n else 0
        bx, by = cx + ux * L * t, cy + uy * L * t
        pts_l.append((bx + px * (width + jag), by + py * (width + jag)))
        pts_r.append((bx - px * (width + jag), by - py * (width + jag)))
    pts = pts_l + pts_r[::-1]
    return "M" + " L".join(f"{f(x)},{f(y)}" for x, y in pts) + "z"


def shaded_sphere(cx, cy, r, grad_id, rim="#000", rim_op=.25):
    return (f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="url(#{grad_id})"/>'
            f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="none" stroke="{rim}" stroke-opacity="{rim_op}" stroke-width="1"/>'
            f'<ellipse cx="{f(cx-r*.35)}" cy="{f(cy-r*.4)}" rx="{f(r*.28)}" ry="{f(r*.18)}" fill="#fff" opacity=".45"/>')


def zigzag(x, y, n, step=11, amp=6, ang=0):
    """A skeletal carbon chain of n carbons starting at (x, y)."""
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    px, py = -uy, ux
    pts = []
    for i in range(n):
        s = amp if i % 2 else -amp
        pts.append((x + ux * step * i + px * s, y + uy * step * i + py * s))
    return pts
