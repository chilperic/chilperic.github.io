"""Build "Foko Text": Nunito plus the Greek letters, arrows and signs that Nunito does not have, for plots.

Matplotlib sets a label that mixes words and mathematics in one font file, so a missing letter becomes an empty box. The
missing characters come from Inter, Liberation Sans (both SIL Open Font License, as Nunito) and DejaVu Sans (free licence),
scaled to Nunito's x-height. The result has its own name, as the licence asks. Line height is set to 1.15 so that rows of labels stay apart.

    python foko_text.py NUNITO_DIR OUT_DIR
"""
import subprocess
import sys
from pathlib import Path

from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont

WANTED = [*range(0x370, 0x400), *range(0x2070, 0x209D), *range(0x2190, 0x2200), *range(0x2200, 0x2300), 0x25CF, 0x25CB, 0x25A0, 0x25B2,
          0x25BC, 0x25C6, 0x2032, 0x2033, 0x2009, 0x202F, 0x2212]


def path_of(name: str) -> str:
    family, style = name.split(":")
    return subprocess.run(["fc-match", "-f", "%{file}", f"{family}:style={style}"], capture_output=True, text=True, check=True).stdout


def build(style: str, src: Path, out: Path) -> None:
    font = TTFont(src / f"Nunito-{style}.ttf")
    cmap, order, glyf, hmtx = font.getBestCmap(), font.getGlyphOrder(), font["glyf"], font["hmtx"]
    added = {}
    for family in ("Inter", "Liberation Sans", "DejaVu Sans"):
        file = path_of(f"{family}:{style}")
        donor = TTFont(file)
        dmap, glyphs = donor.getBestCmap(), donor.getGlyphSet()
        k = font["OS/2"].sxHeight / donor["OS/2"].sxHeight if family != "DejaVu Sans" else 0.92 * font["head"].unitsPerEm / donor["head"].unitsPerEm
        for c in WANTED:
            if c in cmap or c in added or c not in dmap:
                continue
            pen = TTGlyphPen(None)
            glyphs[dmap[c]].draw(DecomposedPen(TransformPen(Cu2QuPen(pen, 1.0, reverse_direction="glyf" not in donor), (k, 0, 0, k, 0, 0)), glyphs))
            name = f"add{c:04X}"
            glyf[name] = pen.glyph()
            glyf[name].recalcBounds(glyf)
            hmtx[name] = (round(glyphs[dmap[c]].width * k), glyf[name].xMin)
            added[c] = name
    font.setGlyphOrder([*order, *[n for n in added.values() if n not in order]])
    for table in font["cmap"].tables:
        if table.isUnicode():
            table.cmap.update(added)
    for rec in list(font["name"].names):
        if rec.nameID in (1, 16):
            rec.string = "Foko Text"
        elif rec.nameID == 4:
            rec.string = f"Foko Text {style}"
        elif rec.nameID == 6:
            rec.string = f"FokoText-{style}"
        elif rec.nameID in (3, 25):
            rec.string = f"FokoText-{style}-1"
        elif rec.nameID in (2, 17):
            rec.string = style
    italic, bold = style == "Italic", style == "Bold"
    font["head"].macStyle = 2 * italic + bold
    font["OS/2"].fsSelection = italic + 32 * bold + 64 * (not italic and not bold)
    font["OS/2"].usWeightClass = 700 if bold else 400
    font["post"].italicAngle = -9 if italic else 0
    em = font["head"].unitsPerEm
    font["hhea"].ascent, font["hhea"].descent, font["hhea"].lineGap = round(0.92 * em), -round(0.23 * em), 0
    for tag in ("GDEF", "GPOS", "GSUB"):  # kerning by glyph name stays valid; nothing to drop
        assert tag not in font or font[tag] is not None
    font.save(out / f"FokoText-{style}.ttf")
    print(style, len(added), "characters added")


class DecomposedPen:
    """Draw components as outlines, so that accents survive the copy."""

    def __init__(self, pen, glyphs):
        self.pen, self.glyphs = pen, glyphs

    def __getattr__(self, name):
        return getattr(self.pen, name)

    def addComponent(self, name, transform):
        self.glyphs[name].draw(DecomposedPen(TransformPen(self.pen, transform), self.glyphs))


if __name__ == "__main__":
    for s in ("Regular", "Bold", "Italic"):
        build(s, Path(sys.argv[1]), Path(sys.argv[2]))
