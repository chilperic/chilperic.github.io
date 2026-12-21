# Portfolio audit — final review

## Positioning

The previous site diluted the professional identity by repeating “scientific developer” and “computational tool developer” and by presenting multiple competing CV narratives. The final version uses one evidence-backed profile throughout:

**Computational Scientist · Multiscale Modeller · Scientific Software Developer · Applied Mathematics**

Each pillar is mapped to a restrained orientation colour and supported by concrete work rather than generic claims.

## Information architecture

- Home: professional proposition → four strengths → selected evidence.
- Work: scientific software → multiscale plant physiology → metabolic/nonlinear dynamics → stochastic population modelling → publications.
- CV: one current professional CV with a concise web summary and PDF/LaTeX downloads.
- Contact: direct professional channels without duplicate biography.

FokoLab is described as a scientific modelling platform for user-defined problems. The model atlas and examples are framed as starting points rather than the purpose of the product.

The obsolete four-lab FokoLab homepage preview was removed. Its replacement is a release-grounded vector view of the current model-first workspace: editable equations and scientific inputs, a computed trajectory, solver diagnostics, and subject-coded connected workspaces. It is deliberately an interface overview rather than a fabricated browser screenshot.

## Scientific and factual consistency

- PhD research period: Aug 2019–Aug 2022; degree 2019–2023, defended March 2023.
- Postdoctoral period: Nov 2022–Oct 2025.
- Independent computational-science/software work: Nov 2025–Present.
- German: B1 (corrected 21 December 2026).
- Metabolic Engineering author list corrected to Wilken, Besançon, Kratochvíl, Foko Kuate, Trefois, Gu, Ebenhöh.
- Bioscience Reports title aligned to “Kinetic data for modeling the dynamics of the enzymes involved in animal fatty-acid synthesis.”
- Bayer B4U mentoring described as completed in 2025.

## UX and accessibility

- Sticky, four-item navigation with a persistent Home destination.
- Responsive one-column layouts below tablet width; compact identity labels become full-width on small phones.
- Minimum 44 px primary button height and visible keyboard focus state.
- Meaningful image alternative text; decorative brand icon uses empty alt text.
- Reduced-motion preference disables transition and smooth-scroll effects.
- Colour is used as orientation, never as the only carrier of content.
- The live FokoLab deployment at `https://chilperic.github.io/chilperic_ode_solver/index.html` was verified with HTTP 200 on 9 August 2026. Home, Work, web CV, and downloadable CV links use this deployment; the repository remains separately labelled as source code.

## Validation performed

- Updated CV compiled with XeLaTeX to a two-page A4 PDF; no LaTeX errors or overfull boxes remain.
- Both CV pages rendered to PNG and visually inspected for clipping, overlap, balance, and legibility.
- 73 local HTML references were checked; no missing local files or anchors were found.
- Duplicate HTML IDs: none found.
- Images without `alt`: none found.
- `_blank` links without `rel="noopener"`: none found.
- Current FokoLab SVG parsed as valid XML and was rendered at 1200 × 675 for visual inspection.

The site remains plain static HTML/CSS with no JavaScript runtime dependency.

## Update — 21 December 2026

- Why the site had not changed: the plant-project pages produced since November were delivered as zips and in the private `r27-trait-design` repository, never committed here. The live site matched `main` exactly (last build 13 December 2026); the deployment itself works.
- Work: the plant section now describes the current programme, Plant Logic & Trait Design, at the level of question, approach and status, with no unpublished results. Access to the private code and reports is on request.
- Home and CV project lists point to it.
- Stylesheet links carry a version query so browsers fetch the updated CSS.
- Checks: every local link and anchor on the four pages resolves; no duplicate IDs; tags balanced; Work and Home rendered at 1280 px and 390 px and inspected.
- CV (web and PDF): German level B1; co-author Hugo Dourado cited as "Dourado, H."; the PDF CV now lists the HHU Research Associate post (Oct 2026–present), which the web CV already had, and dates the independent period Nov 2025–Sep 2026. PDF recompiled with XeLaTeX (two pages, no errors).
