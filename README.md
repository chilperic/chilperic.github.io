# Chilperic Foko Kuate — professional portfolio

Static site for Dr. Chilperic Armel Foko Kuate, served by GitHub Pages at https://chilperic.github.io/.

## Structure (redesign of 21 December 2026)

| Path | What it is |
| --- | --- |
| `index.html` | Home: profile, current research, project cards, publications |
| `work.html` | All projects with their graphical abstracts; keeps the old anchors `#software`, `#photosynthesis`, `#trait-design`, `#metabolism`, `#immune`, `#publications` |
| `projects/*.html` | One page per project: plant-logic, leaf-model, fokolab, fatty-acid, tcell |
| `cv.html`, `contact.html` | Web CV and contact |
| `assets/abstracts/*.svg` | Graphical abstracts (editable SVG, 1200 × 675) |
| `style.css` | The one stylesheet |
| `tools/abstracts.py` | Draws the graphical abstracts |
| `tools/build_site.py` | Writes every HTML page from one template; page text lives here |

Rebuild after any change:

```bash
python3 tools/abstracts.py
python3 tools/build_site.py
```

Edit the text in `tools/build_site.py`, not in the generated HTML. The stylesheet link carries the build date as `?v=`, so browsers fetch a new stylesheet after each rebuild.

## Current CV

- PDF: `assets/cv/professional_cv.pdf`
- LaTeX: `assets/cv/professional_cv.tex`
- Portrait: `assets/cv/profile_picture.png`
- FontAwesome vector icons: `assets/cv/icons/`

Compile the CV with XeLaTeX from `assets/cv/`:

```bash
xelatex -interaction=nonstopmode -halt-on-error professional_cv.tex
xelatex -interaction=nonstopmode -halt-on-error professional_cv.tex
```

## Local website preview

From the project directory, choose a new free local port for each preview. For this release:

```bash
python3 -m http.server 8929 --bind 127.0.0.1
```

Then open `http://127.0.0.1:8929/` in a browser. Change `8929` on the next run if that port is already in use.

## Publishing

GitHub Pages serves this repository's `main` branch at https://chilperic.github.io/. A change appears online only after it is committed and pushed (or merged) to `main`; the Pages build then takes one to two minutes. Files delivered elsewhere (zips, release folders, other repositories) do not change the site. Pages sends `cache-control: max-age=600`, so a browser may show the previous version for up to ten minutes; the stylesheet link carries a `?v=` date that should be changed whenever `style.css` changes.

To check what is live: `curl -sI https://chilperic.github.io/ | grep -i last-modified`.

Project details that are not public stay in their private repositories; this site describes them and links to the public code only.

## Maintaining this repository

See [CONTRIBUTING.md](CONTRIBUTING.md) for the directory map, output conventions, provenance and cleanup boundaries.
