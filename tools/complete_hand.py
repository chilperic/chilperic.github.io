"""Give Foko Hand the signs that were never drawn by hand (Greek, micro, arrows, operators), taken from Foko Text.

A sentence in the hand may hold a unit such as µbar. A sign missing from the font would vanish from the slide without a
warning on the page, so every sign of Foko Text that the hand lacks is copied, scaled to the x-height and slanted a little.

    python complete_hand.py FONT_DIR      (after foko_hand.py and foko_text.py; changes the two Foko Hand files)
"""
import sys
from pathlib import Path

from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from foko_text import DecomposedPen

folder = Path(sys.argv[1])
for style in ("Regular", "Bold"):
    path = folder / f"FokoHand-{style}.ttf"
    hand, text = TTFont(path), TTFont(folder / f"FokoText-{style}.ttf")
    have, glyphs, cmap = hand.getBestCmap(), text.getGlyphSet(), text.getBestCmap()
    glyf, order = hand["glyf"], hand.getGlyphOrder()
    bounds = [t["glyf"][t.getBestCmap()[ord("x")]].yMax for t in (hand, text)]
    k = bounds[0] / bounds[1]
    new = {}
    for code, name in cmap.items():
        if code in have or code < 0x20:
            continue
        pen = TTGlyphPen(None)
        glyphs[name].draw(DecomposedPen(TransformPen(pen, (k, 0, 0.12 * k, k, 0, 0)), glyphs))
        target = f"txt{code:04X}"
        glyf[target] = pen.glyph()
        glyf[target].recalcBounds(glyf)
        hand["hmtx"][target] = (round(glyphs[name].width * k), glyf[target].xMin)
        new[code] = target
    hand.setGlyphOrder([*order, *[n for n in new.values() if n not in order]])
    for table in hand["cmap"].tables:
        if table.isUnicode():
            table.cmap.update({c: n for c, n in new.items() if c < 0x10000 or table.format == 12})
    hand.save(path)
    print(style, len(new), "signs added, scale", round(k, 3))
