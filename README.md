# chilperic.github.io

Personal site of Chilperic Armel Foko Kuate, computational scientist: https://chilperic.github.io/

The start page is a world to walk into: a person, a book and a plant, with lenses inside a leaf, a lymph node and the liver. In each one the visitor moves something. Each place has a short page of its own (`projects/`). `life.html` is a life as a tree: it grows through the years, and one leaf can be taken away to see what else would change. `cv.html` links to the CV PDFs, which are built in the [FokoLab repository](https://github.com/chilperic/chilperic_ode_solver).

```bash
python3 tools/build_site.py    # writes every page (also passions.html, its six inquiries in tools/inquiries.py, drawings in tools/passions.py, numbers and steps in assets/js/reason.js, checked by node tools/test_reason.js); the text lives in this file, not in the HTML
node tools/share_images.js     # redraws assets/og/*.png (needs Playwright and a server on port 8960)
python3 -m http.server 8960    # then open http://localhost:8960/
```

- Start page: `tools/world.py` (picture), `assets/js/world.js` (camera, texts, small models), checked by `node tools/test_world.js 1280` and `390`
- Life: `assets/life/story.js` holds every word and link of the tree, `tree.js` the drawing; `STORY` there holds the ten stops of "Follow my path"; check with `node tools/test_life.js 1280` and `390`
- Drawings: `tools/ink.py`; the curves in them were computed with FokoLab (`tools/curves.json`)
- Logos: `tools/logo.py` writes the FokoLab wordmark and both icons with a simulated flat nib
- Look: `assets/notebook/notebook.css` is shared with FokoLab (edit it there, in `app/`, and copy it); `site.css` is written by the build
- `solidarity-karen/` is a separate campaign and not part of this build
- GitHub Pages publishes the `main` branch one to two minutes after a push; browsers may show the old page for ten minutes more

Fonts: Caveat and Nunito (SIL OFL, licences in `assets/notebook/fonts/`).
