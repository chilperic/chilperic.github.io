# Chilperic Foko Kuate — professional portfolio

Static portfolio for Dr. Chilperic Armel Foko Kuate, organised around four connected professional pillars:

- Computational Scientist
- Multiscale Modeller
- Scientific Software Developer
- Applied Mathematics

The site is intentionally project-led rather than CV-led. `work.html` provides the evidence across FokoLab, multiscale C3/C4 modelling, metabolic dynamics, T-cell population modelling, publications, and theses. `cv.html` provides a concise web summary and points to one current professional CV.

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
