"""Share-card images (Open Graph) rendered with headless Chrome or Chromium.

    python3 tools/og.py

Writes assets/og/<project>.png (the graphical abstract at 1200 x 675) and
assets/img/og-card.png (the site card, 1200 x 630). Needs a Chrome binary on PATH
(google-chrome or chromium).
"""
from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHROME = shutil.which("google-chrome") or shutil.which("chromium") or "/opt/pw-browsers/chromium"
SLUGS = ["plant-logic", "leaf-model", "fokolab", "fatty-acid", "tcell"]


def shot(url: str, out: Path, w: int, h: int) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([CHROME, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                    f"--window-size={w},{h}", f"--screenshot={out}", url],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("wrote", out.relative_to(ROOT))


def main() -> None:
    for s in SLUGS:
        shot((ROOT / "assets/abstracts" / f"{s}.svg").as_uri(), ROOT / "assets/og" / f"{s}.png", 1200, 675)
    thumbs = "".join(f'<img src="{(ROOT / "assets/abstracts" / f"{s}.svg").as_uri()}">' for s in SLUGS[:4])
    card = f"""<!doctype html><html><head><link rel="stylesheet" href="{(ROOT / 'assets/fonts.css').as_uri()}"><style>
body{{margin:0;width:1200px;height:630px;background:#0e3f33;color:#fff;font-family:Inter,sans-serif;display:grid;grid-template-columns:560px 1fr;overflow:hidden}}
.l{{padding:70px 36px 0 70px}} .l img{{width:110px;background:#fbfaf6;border-radius:28px;padding:10px}}
h1{{font:600 58px/1.05 Fraunces,serif;margin:34px 0 18px}} p{{font-size:24px;color:#bcd8cc;margin:0;line-height:1.4}}
.r{{display:grid;grid-template-columns:1fr 1fr;gap:16px;align-content:center;padding:40px 40px 40px 0;transform:rotate(-4deg) scale(1.08)}}
.r img{{width:100%;border-radius:16px;border:4px solid #fff}}</style></head><body>
<div class="l"><img src="{(ROOT / 'assets/marks/site.svg').as_uri()}"><h1>Chilperic Foko Kuate</h1>
<p>Models of living systems, from molecules to crop seasons, and the software to question them.</p></div>
<div class="r">{thumbs}</div></body></html>"""
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as fh:
        fh.write(card)
    shot(Path(fh.name).as_uri(), ROOT / "assets/img/og-card.png", 1200, 630)


if __name__ == "__main__":
    main()
