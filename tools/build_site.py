"""Build the static pages of chilperic.github.io (second design, 21 Dec 2026).

    python3 tools/acts.py         # graphical abstracts (SVG, three acts)
    python3 tools/marks.py        # site mark (SVG)
    python3 tools/logo_family.py  # Codyledon and project marks (SVG)
    python3 tools/build_site.py   # HTML pages

Every page shares the header, footer and stylesheet below. Content lives in
this file; edit it here and rebuild rather than editing the HTML by hand.
The contact address is read from contact.txt beside this script.
Old URLs are kept: index, work (with its anchors), projects/*, cv, contact.
"""
from __future__ import annotations

import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION = date.today().isoformat()
EMAIL = Path(__file__).with_name("contact.txt").read_text().strip()

GITHUB = "https://github.com/chilperic"
ORCID = "https://orcid.org/0000-0002-0140-7588"
SCHOLAR = "https://scholar.google.com/citations?user=tOGuNMkAAAAJ"
LINKEDIN = "https://www.linkedin.com/in/chilperic-armel-foko-kuate-4151a7103/"
FOKOLAB = "https://chilperic.github.io/chilperic_ode_solver/index.html"
EXT = 'target="_blank" rel="noopener"'

NAV = [("index.html", "Home"), ("work.html", "Projects"), ("cv.html", "CV"), ("contact.html", "Contact")]




def flow(system, palette="mixed", anchor="", **kw):
    """A live phase-space background (assets/js/flow.js); the note names the system."""
    extra = "".join(f' data-{k}="{v}"' for k, v in kw.items())
    a = f' data-anchor="{anchor}"' if anchor else ""
    return (f'<canvas class="flow" aria-hidden="true" data-system="{system}" data-palette="{palette}"{a}{extra}></canvas>'
            '<span class="flow-note"></span>')


FLOWS = {"leaf-model": ("venation", "green"), "fokolab": ("lorenz", "teal"), "fatty-acid": ("chains", "rust"), "tcell": ("cells", "violet")}


def reveal(body: str) -> str:
    """Mark blocks that fade in on scroll (site.js; nothing hides without JavaScript)."""
    for cls in ("card ", "row ", "feature", "p-figure", "nextprev", "widget", "port\"", "pubs\""):
        body = body.replace(f'class="{cls}', f'class="reveal {cls}')
    return body.replace("<li><b>", '<li class="reveal"><b>')


def page(path: str, title: str, description: str, body: str, current: str = "", head: str = "",
         og: str = "assets/img/og-card.png") -> None:
    depth = path.count("/")
    up = "/" if path == "404.html" else "../" * depth
    nav = "".join(
        f'<a href="{up}{href}"{" aria-current=page" if href == current else ""}>{label}</a>' for href, label in NAV)
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="color-scheme" content="light dark">
<link rel="icon" href="{up}assets/marks/site-tile.svg" type="image/svg+xml">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="https://chilperic.github.io/{og}">
<meta property="og:url" content="https://chilperic.github.io/{"" if path == "index.html" else path}">
<link rel="canonical" href="https://chilperic.github.io/{"" if path == "index.html" else path}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="{up}assets/fonts/Fraunces-normal-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}style.css?v={VERSION}">
<script src="{up}assets/js/site.js?v={VERSION}" defer></script>
<script src="{up}assets/js/flow.js?v={VERSION}" defer></script>
{head}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
  <a class="brand" href="{up}index.html"><img src="{up}assets/marks/site.svg" alt="" width="40" height="40"><span>Chilperic Foko Kuate<small>Models of living systems, and the software to question them</small></span></a>
  <nav class="nav" aria-label="Main">{nav}</nav>
</div></header>
<main id="main">
{reveal(body).replace("{up}", up)}
</main>
<footer class="foot">{flow("phylogeny", "light", "", y=".55", alpha=".28")}<div class="wrap">
  <div class="who"><img src="{up}assets/marks/site.svg" alt=""><div>Dr. Chilperic Armel Foko Kuate<br><span style="opacity:.8">Computational scientist · Düsseldorf</span></div></div>
  <nav aria-label="Elsewhere"><a href="{GITHUB}" {EXT}>GitHub</a><a href="{ORCID}" {EXT}>ORCID</a><a href="{SCHOLAR}" {EXT}>Scholar</a><a href="{LINKEDIN}" {EXT}>LinkedIn</a><a href="{up}contact.html">Contact</a></nav>
</div></footer>
</body>
</html>
"""
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("wrote", path)


# --------------------------------------------------------------------------
# Projects
# --------------------------------------------------------------------------

PROJECTS = [
    dict(
        slug="plant-logic", cls="p-plant", where="Current research · HHU Düsseldorf", scale="Plants and seasons",
        title="Plant Logic &amp; Trait Design",
        question="Which traits help a plant under climate stress, and can it reach them?",
        short="A soil-to-leaf season model and a C₃-to-C₄ leaf model test how plants should be chosen under nitrogen, water and heat limits.",
        alt="Graphical abstract in three acts. Afford: a tomato plant in its soil beside a nitrogen gauge, asking whether a nitrogen price and a supply limit choose the same plant. Keep: a nitrogen reserve traced over six seasons. Reach: leaf sections from C3 through a C3-C4 intermediate to C4 on a rising curve, one change at a time. Schematic, no data.",
        port=(230, 420, 360),
    ),
    dict(
        slug="leaf-model", cls="p-leaf", where="Postdoctoral research · CEPLAS", scale="Leaves",
        title="Coupled leaf model across climates",
        question="How do heat, water and biochemistry together limit a leaf?",
        short="C₃/C₄ assimilation, leaf energy balance and hydraulic supply solved together, with sensitivity analysis and trait optimisation across climates.",
        alt="Graphical abstract in three acts. Couple: one leaf where a single stomatal conductance links carbon gain, heat and water loss. Compare: five climates, each with its own trade-off between carbon gained and water lost. Evolve: replicate evolutionary routes from C3 through C3-C4 to C4 and their mean. Schematic.",
        port=(225, 460, 360),
    ),
    dict(
        slug="fokolab", cls="p-foko", where="Scientific software", scale="Software",
        title="Codyledon",
        question="Can a user's own model go from equations to evidence in the browser?",
        short="A modelling platform for user-defined models: simulation, fitting, sensitivity, optimisation, statistics, diagnostics and reproducible export.",
        alt="Graphical abstract in three acts. Write: a model card for the Schlögl reaction with units and status. Ask: trajectories, steady states and a bifurcation computed from it. Reproduce: a run record and its SciPy export, which agree within 1e-4.",
        port=(630, 440, 330),
    ),
    dict(
        slug="fatty-acid", cls="p-fa", where="PhD research · HHU Düsseldorf", scale="Molecules",
        title="Fatty-acid metabolism",
        question="How does the liver switch fatty-acid synthesis on and off?",
        short="Enzyme-kinetic models of de novo synthesis by fatty acid synthase, and a reduced model of hepatic metabolism with two stable states.",
        alt="Graphical abstract in three acts. Build: fatty acid synthase adds two carbons per turn until palmitate. Switch: an S-shaped fold with a low and a high synthesis state and hysteresis. Measure: a Michaelis-Menten curve and kinetic constants narrowed to a defensible range. Schematic.",
        port=(205, 455, 300),
    ),
    dict(
        slug="tcell", cls="p-tc", where="MSc research · AIMS Ghana", scale="Cells",
        title="T-cell proliferation",
        question="How fast do T cells divide, and when do they die?",
        short="Smith–Martin and Cyton models fitted to dye-dilution generation counts by maximum likelihood.",
        alt="Graphical abstract in three acts. Divide: a lineage tree in which dye halves at each division and some cells die. Count: illustrative dye-dilution histograms, one peak per generation. Explain: the Smith–Martin and Cyton models. Schematic.",
        port=(215, 425, 340),
    ),
]
P = {p["slug"]: p for p in PROJECTS}
ORDER = ["plant-logic", "leaf-model", "fokolab", "fatty-acid", "tcell"]


def disc_style(slug):
    """Background crop of an abstract into a round porthole centred on (cx, cy), window w (image px)."""
    cx, cy, w = P[slug]["port"]
    sx = 1200 / w
    sy = 675 / w
    px = (cx / 1200 * sx - .5) / (sx - 1) * 100
    py = (cy / 675 * sy - .5) / (sy - 1) * 100
    return (f"background-image:url({{up}}assets/abstracts/{slug}.svg);background-size:{sx*100:.0f}% auto;"
            f"background-position:{px:.1f}% {py:.1f}%")


def card(slug):
    p = P[slug]
    return f"""<a class="card {p['cls']}" href="{{up}}projects/{slug}.html">
  <div class="thumb"><img src="{{up}}assets/abstracts/{slug}.svg" alt="{p['alt']}" loading="lazy" width="1200" height="675"></div>
  <div class="body"><img src="{{up}}assets/marks/{slug}.svg" alt="" width="56" height="56"><span class="where">{p['where']}</span><h3>{p['title']}</h3><p>{p['question']}</p></div>
</a>"""


PUBS = f"""<ol class="pubs">
<li><span class="venue">Bioscience Reports · 2023 · first author</span><br><a href="https://portlandpress.com/bioscirep/article/43/7/BSR20222496/233008/Kinetic-data-for-modeling-the-dynamics-of-the" {EXT}>Kinetic data for modeling the dynamics of the enzymes involved in animal fatty acid synthesis</a><br><span class="muted small">Foko Kuate, C.A., Ebenhöh, O., Bakker, B.M., Raguin, A.</span></li>
<li><span class="venue">Metabolic Engineering · 2022</span><br><a href="https://www.sciencedirect.com/science/article/pii/S1096717622001173" {EXT}>Interrogating the effect of enzyme kinetics on metabolism using differentiable constraint-based models</a><br><span class="muted small">Wilken, S.E., Besançon, M., Kratochvíl, M., Foko Kuate, C.A., Trefois, C., Gu, W., Ebenhöh, O.</span></li>
<li><span class="venue">bioRxiv · 2025 · preprint</span><br><a href="https://www.biorxiv.org/content/10.1101/2025.06.24.661369v1" {EXT}>Growth mechanics and the emergence of metabolic oscillations in growing cells</a><br><span class="muted small">Dourado, H., Foko Kuate, C.A., Liebermeister, W., Lercher, M.J.</span></li>
</ol>"""


# --------------------------------------------------------------------------
# Home
# --------------------------------------------------------------------------

JSONLD = """<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Person","name":"Chilperic Armel Foko Kuate","honorificPrefix":"Dr.",
"jobTitle":"Research Associate","url":"https://chilperic.github.io/","image":"https://chilperic.github.io/assets/img/profile-chilperic.webp",
"worksFor":{"@type":"Organization","name":"Heinrich Heine University Düsseldorf"},
"alumniOf":[{"@type":"CollegeOrUniversity","name":"Heinrich Heine University Düsseldorf"},{"@type":"CollegeOrUniversity","name":"African Institute for Mathematical Sciences, Ghana"},{"@type":"CollegeOrUniversity","name":"University of Yaoundé I"},{"@type":"CollegeOrUniversity","name":"University of Douala"}],
"knowsAbout":["mechanistic modelling","dynamical systems","plant physiology","metabolic modelling","scientific software"],
"sameAs":["https://github.com/chilperic","https://orcid.org/0000-0002-0140-7588","https://scholar.google.com/citations?user=tOGuNMkAAAAJ","https://www.linkedin.com/in/chilperic-armel-foko-kuate-4151a7103/"]}
</script>"""


def notfound():
    body = """<section class="notfound" style="position:relative;overflow:hidden">""" + flow("brownian", "mixed", "", x=".5") + """<div class="wrap" style="position:relative;z-index:1">
  <img src="/assets/marks/site-tile.svg" alt="">
  <h1>This page drifted off its trajectory</h1>
  <p class="lede" style="margin:0 auto">The address may have changed in the redesign. Every project is one click away.</p>
  <div class="actions" style="justify-content:center"><a class="btn primary" href="/index.html">Home</a><a class="btn" href="/work.html">All projects</a><a class="btn" href="/contact.html">Contact</a></div>
</div></section>"""
    page("404.html", "Page not found · Chilperic Foko Kuate", "This page does not exist.", body)


def sitemap():
    urls = ["", "work.html", "cv.html", "contact.html"] + [f"projects/{s}.html" for s in ORDER]
    xml = "".join(f"<url><loc>https://chilperic.github.io/{u}</loc><lastmod>{VERSION}</lastmod></url>" for u in urls)
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                      f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{xml}</urlset>\n')
    (ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://chilperic.github.io/sitemap.xml\n")
    print("wrote sitemap.xml, robots.txt")


def home():
    ports = "".join(
        f'<a class="port" href="{{up}}projects/{s}.html"><div class="disc" style="{disc_style(s)}" role="img" '
        f'aria-label="Detail of the graphical abstract of {P[s]["title"]}"></div>'
        f'<img class="mk" src="{{up}}assets/marks/{s}.svg" alt="">'
        f'<span class="scale-name">{P[s]["scale"]}</span><b>{P[s]["title"]}</b></a>'
        for s in ["fatty-acid", "tcell", "leaf-model", "plant-logic"])
    pl = P["plant-logic"]
    body = f"""
<section class="hero">{flow("phyllotaxis", "green", ".portrait img", scale="2.1", alpha=".45")}<div class="wrap hero-grid">
  <div>
    <span class="kicker">Computational scientist · applied mathematician · software developer</span>
    <h1>I build models of living systems, <em>and the software to question them.</em></h1>
    <p class="lede">From enzymes in the liver and dividing T cells to leaves, roots and whole crop seasons under a changing climate: each project starts from one biological question and ends in a mechanistic model, numerical experiments and code that others can run.</p>
    <div class="actions"><a class="btn primary" href="{{up}}work.html">Explore the projects</a><a class="btn" href="{{up}}assets/cv/professional_cv.pdf?v=20261222">Download CV</a><a class="btn" href="{FOKOLAB}" {EXT}>Open Codyledon ↗</a></div>
  </div>
  <div class="portrait"><img src="{{up}}assets/img/profile-chilperic.webp" alt="Portrait of Dr. Chilperic Armel Foko Kuate" width="330" height="330"><img class="stamp" src="{{up}}assets/marks/site.svg" alt=""></div>
</div></section>

<section class="band-deep scale"><div class="wrap">
  <h2>One way of working, four scales</h2>
  <p class="sub">Select a scale to open its project. The same questions return at every scale: what the mechanism is, what the data can say about it, and how sure we can be.</p>
  <div class="ports">{ports}</div>
  <a class="platform" href="{{up}}projects/fokolab.html"><img src="{{up}}assets/marks/fokolab.svg" alt=""><div><b>Codyledon</b> <span>· the modelling platform behind all four: write a model, simulate, analyse, export.</span></div></a>
</div></section>

<section class="{pl['cls']}"><div class="wrap">
  <div class="feature">
    <a class="pic" href="{{up}}projects/plant-logic.html"><img src="{{up}}assets/abstracts/plant-logic.svg" alt="{pl['alt']}" width="1200" height="675"></a>
    <div>
      <span class="kicker"><img src="{{up}}assets/marks/plant-logic.svg" alt="" width="34" height="34">Now · {pl['title']}</span>
      <h2>{pl['question']}</h2>
      <p>A plant in the ground cannot buy nitrogen: it has what its roots take up. The programme follows water and nitrate from soil to leaf through whole seasons and asks three things.</p>
      <ol class="steps">
        <li>Do a nitrogen price and a hard nitrogen limit choose the same plant?</li>
        <li>Does the chosen plant stay reliable in seasons it was not chosen on?</li>
        <li>Can single improving steps lead from a C₃ leaf to a C₄ leaf?</li>
      </ol>
      <div class="actions"><a class="btn primary" href="{{up}}projects/plant-logic.html">Read the project</a></div>
    </div>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <div class="section-head"><h2>All projects</h2><p class="muted">Each page opens with the question, a one-minute summary and a graphical abstract, then the full story, code and credits.</p></div>
  <div class="cards">{"".join(card(s) for s in ORDER[1:])}</div>
</div></section>

<section><div class="wrap about">
  <div>
    <span class="kicker">About</span>
    <h2>From mathematics to living systems</h2>
    <p>I trained as a mathematician in Cameroon and at the African Institute for Mathematical Sciences, and moved to biology through models: T-cell populations at AIMS, liver metabolism in my PhD in Düsseldorf, leaves and climate at CEPLAS, and now crops and soils at Heinrich Heine University.</p>
    <p class="muted">French (native) · English (proficient) · German (B1)</p>
    <div class="actions"><a class="btn" href="{{up}}cv.html">Full CV</a><a class="btn" href="{{up}}contact.html">Contact</a></div>
  </div>
  <ol class="path">
    <li><time>2009 – 2012</time>BSc Mathematics, University of Douala</li>
    <li><time>2015 – 2016</time>MSc Mathematical Sciences, AIMS Ghana: T-cell proliferation</li>
    <li><time>2017 – 2019</time>Master 2, University of Yaoundé I; research fellow, AIMS Cameroon and AIMS Rwanda</li>
    <li><time>2019 – 2023</time>PhD, Quantitative and Theoretical Biology, HHU Düsseldorf: fatty-acid metabolism</li>
    <li><time>2022 – 2025</time>Postdoctoral researcher, CEPLAS: coupled leaf model</li>
    <li><time>2025 – 2026</time>Independent research: Codyledon</li>
    <li><time>Since Oct 2026</time>Research Associate, Computational Cell Biology, HHU: Plant Logic &amp; Trait Design</li>
  </ol>
</div></section>

<section class="band"><div class="wrap">
  <div class="section-head"><h2>Papers and preprints</h2><p><a href="{{up}}work.html#publications">Theses and all work →</a></p></div>
  {PUBS}
</div></section>
"""
    page("index.html", "Dr. Chilperic Foko Kuate · Computational scientist and multiscale modeller",
         "Mechanistic models, multiscale simulation, quantitative inference and reproducible scientific software, from cell populations and metabolism to plants under climate stress.",
         body, "index.html", head=JSONLD)


# --------------------------------------------------------------------------
# Projects overview (keeps the old anchors: software, photosynthesis, trait-design, metabolism, immune, publications)
# --------------------------------------------------------------------------

def work():
    def row(anchor, slug, links, extra=""):
        p = P[slug]
        return f"""<article class="row {p['cls']}" id="{anchor}">
  <a class="pic" href="{{up}}projects/{slug}.html"><img src="{{up}}assets/abstracts/{slug}.svg" alt="{p['alt']}" loading="lazy" width="1200" height="675"></a>
  <div>
    <div class="head"><img src="{{up}}assets/marks/{slug}.svg" alt="" width="60" height="60"><div><span class="kicker" style="margin:0">{p['where']}</span><h2>{p['title']}</h2></div></div>
    <p><b>{p['question']}</b> {p['short']}</p>{extra}
    <div class="actions"><a class="btn primary" href="{{up}}projects/{slug}.html">Read the project</a>{links}</div>
  </div>
</article>"""
    body = f"""
<section class="p-hero">{flow("turing", "teal", "", alpha=".42")}<div class="wrap">
  <span class="kicker">Projects</span><h1>Models across scales</h1>
  <p class="lede">From cell populations and liver metabolism to leaves, roots and crop seasons, and the software that makes such models usable and reproducible.</p>
  <ul class="chips">{"".join(f'<li><a class="chip {P[s]["cls"]}" href="#{a}">{P[s]["title"]}</a></li>' for s, a in [("plant-logic", "trait-design"), ("leaf-model", "photosynthesis"), ("fokolab", "software"), ("fatty-acid", "metabolism"), ("tcell", "immune")])}<li><a class="chip" href="#publications">Publications</a></li></ul>
</div></section>
<section><div class="wrap rows">
{row("trait-design", "plant-logic", '<a class="btn" href="{up}contact.html">Ask for access</a>')}
{row("photosynthesis", "leaf-model", f'<a class="btn" href="{GITHUB}/photosynthesis-climate-adaptation-model" {EXT}>Repository ↗</a>')}
{row("software", "fokolab", f'<a class="btn" href="{FOKOLAB}" {EXT}>Open Codyledon ↗</a>',
     f'<p class="also">Also built: <a href="https://chilperic.github.io/Deutsch-wipa-2026/" {EXT}>Deutsch-WiPA 2026</a>, a German learning app with vocabulary and grammar drills and spaced-repetition review (<a href="{GITHUB}/Deutsch-wipa-2026" {EXT}>source</a>).</p>')}
{row("metabolism", "fatty-acid", '<a class="btn" href="{up}assets/research/phd_thesis_fatty_acid_metabolism.pdf">PhD thesis (PDF)</a>')}
{row("immune", "tcell", '<a class="btn" href="{up}assets/research/tcell_proliferation_master_thesis.pdf">Thesis (PDF)</a>')}
</div></section>
<section class="band" id="publications"><div class="wrap">
  <div class="section-head"><h2>Publications and theses</h2></div>
  {PUBS}
  <ul class="pubs" style="margin-top:14px">
  <li><span class="venue">PhD thesis · Heinrich Heine University Düsseldorf · 2023</span><br><a href="{{up}}assets/research/phd_thesis_fatty_acid_metabolism.pdf">Dynamic computational modeling of fatty acid de novo synthesis in the liver and qualitative analysis of fatty acid metabolism</a></li>
  <li><span class="venue">MSc thesis · AIMS Ghana · 2016</span><br><a href="{{up}}assets/research/tcell_proliferation_master_thesis.pdf">Reverse-engineering of T cell proliferation dynamic</a></li>
  <li><span class="venue">Earlier thesis · AIMS</span><br><a href="{{up}}assets/research/aims_tcell_reverse_engineering.pdf">Reverse engineering from T-cell data</a></li>
  </ul>
</div></section>
"""
    page("work.html", "Projects · Chilperic Foko Kuate",
         "Projects, graphical abstracts, code, papers and theses, from cell populations and metabolism to plants under climate stress.",
         body, "work.html")


# --------------------------------------------------------------------------
# Project pages
# --------------------------------------------------------------------------

def slider(id_, label, lo, hi, step, v, unit=""):
    return (f'<label for="{id_}">{label}<output for="{id_}">{v}</output></label>'
            f'<input type="range" id="{id_}" min="{lo}" max="{hi}" step="{step}" value="{v}" aria-describedby="{id_}-u">'
            f'<span id="{id_}-u" class="sr-only">{unit}</span>')


WIDGETS = {
    "fokolab": dict(
        kind="predator-prey", title="Try the model: predator and prey",
        intro="The model from the graphical abstract, integrated in your browser with the same fourth-order Runge–Kutta scheme. Move a parameter and watch the three trajectories and the equilibrium change.",
        controls=slider("pp-r", "prey growth r", 0.2, 2, 0.05, 1.0) + slider("pp-a", "attack rate a", 0.1, 1, 0.02, 0.4)
        + slider("pp-m", "predator death m", 0.05, 0.8, 0.01, 0.3),
        eq="dx/dt = r·x·(1 − x/10) − a·x·y<br>dy/dt = 0.5·a·x·y − m·y",
        fine="Illustrative parameters. The verdict below the plot comes from the Jacobian at the coexistence equilibrium, computed from the current values.",
        label="Phase portrait and time series of the predator–prey model for the chosen parameters"),
    "fatty-acid": dict(
        kind="hysteresis", title="Try it: a switch with memory",
        intro="Slide the input to the right until the state jumps up, then slide it back: the state stays high until the other knee. That memory is hysteresis, the signature of two stable states.",
        controls=slider("hy-u", "input u", -1, 1, 0.01, -0.6),
        eq="dx/dt = u + x − x³",
        fine="This is the normal form of a fold, the simplest equation with two stable states, used here to show what hysteresis means. It is not the fitted four-state liver model.",
        label="S-shaped curve of steady states with the current state and its recent path"),
    "tcell": dict(
        kind="dye", title="Try it: dye dilution",
        intro="Each cell divides at rate λ and dies at rate μ; each division halves the dye. Move the sliders to see how the histogram of dye per cell, one peak per generation, shifts with time and rates.",
        controls=slider("tc-l", "division rate λ (per day)", 0.2, 1.5, 0.05, 0.8) + slider("tc-m", "death rate μ (per day)", 0, 1, 0.05, 0.2)
        + slider("tc-t", "time t (days)", 0, 6, 0.5, 3),
        eq="N<sub>g</sub>(t) = (2λt)<sup>g</sup> / g! · e<sup>−(λ+μ)t</sup>",
        fine="Constant rates make every waiting time exponential. That is the memoryless baseline the Smith–Martin model improves on by adding a phase of fixed length. Rates are illustrative, not fitted.",
        label="Histogram of dye per cell for the chosen rates and time"),
}


def widget(slug):
    w = WIDGETS.get(slug)
    if not w:
        return ""
    return f"""<section class="try" id="try"><div class="wrap">
  <div class="section-head"><h2>{w['title']}</h2><p class="muted">{w['intro']}</p></div>
  <div class="widget" data-widget="{w['kind']}">
    <div class="controls">{w['controls']}<div class="eq">{w['eq']}</div><p class="fine">{w['fine']}</p></div>
    <div><canvas role="img" aria-label="{w['label']}"></canvas><p class="readout" aria-live="polite"></p>
    <noscript><p class="muted">This interactive figure needs JavaScript.</p></noscript></div>
  </div>
</div></section>"""


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>", "", s).lower()).strip("-")


def project(slug, lede, meta, minute, caption, prose, glance, buttons):
    p = P[slug]
    heads = re.findall(r"<h2>(.*?)</h2>", prose)
    for h in heads:
        prose = prose.replace(f"<h2>{h}</h2>", f'<h2 id="{slugify(h)}">{h}</h2>', 1)
    toc = "".join(f'<a href="#{slugify(h)}">{h}</a>' for h in heads)
    i = ORDER.index(slug)
    prev_, next_ = P[ORDER[i - 1]], P[ORDER[(i + 1) % len(ORDER)]]
    meta_html = "".join(f"<div><b>{k}</b>{v}</div>" for k, v in meta)
    minute_html = "".join(f"<li><b>{k}</b><span>{v}</span></li>" for k, v in minute)
    dl = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in glance)
    body = f"""
<div class="{p['cls']}">
<section class="p-hero">{flow(*FLOWS.get(slug, ("hopf", "mixed")), "" if slug == "tcell" else ".p-hero .mark", **({"x": ".66"} if slug == "tcell" else {}))}<div class="wrap p-hero-grid">
  <div>
    <div class="crumbs"><a href="{{up}}work.html">Projects</a> / {p['title']}</div>
    <span class="kicker">{p['where']} · {p['title']}</span>
    <h1>{p['question']}</h1>
    <p class="lede">{lede}</p>
    <div class="meta">{meta_html}</div>
  </div>
  <img class="mark" src="{{up}}assets/marks/{'codyledon-tile' if slug == 'fokolab' else slug}.svg" alt="Logo of {p['title']}" width="150" height="150"{' style="height:auto;width:230px"' if slug == 'fokolab' else ''}>
</div></section>
<nav class="toc" aria-label="On this page"><div class="wrap"><a href="#summary">In one minute</a><a href="#abstract">Graphical abstract</a>{toc}{'<a href="#try">Try the model</a>' if slug in WIDGETS else ""}<a href="#more">More projects</a></div></nav>
<section style="padding-top:48px"><div class="wrap">
  <h2 id="summary" class="sans" style="font-size:1rem;font-family:var(--sans);color:var(--c)">In one minute</h2>
  <ul class="minute">{minute_html}</ul>
  <figure class="p-figure" id="abstract"><a class="pic" href="{{up}}assets/abstracts/{slug}.svg" {EXT}><img src="{{up}}assets/abstracts/{slug}.svg" alt="{p['alt']}" width="1200" height="675"></a>
  <figcaption>{caption} Select the drawing to open it full size.</figcaption></figure>
  <div class="story">
    <div class="prose">{prose}</div>
    <aside class="glance"><h3>At a glance</h3><dl>{dl}</dl>{buttons}</aside>
  </div>
</div></section>
{widget(slug)}
<section class="band" id="more"><div class="wrap">
  <div class="nextprev">
    <a class="np {prev_['cls']}" href="{prev_['slug']}.html"><img src="{{up}}assets/marks/{prev_['slug']}.svg" alt=""><div><small>Previous project</small><b>{prev_['title']}</b></div></a>
    <a class="np next {next_['cls']}" href="{next_['slug']}.html"><div><small>Next project</small><b>{next_['title']}</b></div><img src="{{up}}assets/marks/{next_['slug']}.svg" alt=""></a>
  </div>
</div></section>
</div>
"""
    page(f"projects/{slug}.html", f"{p['title']} · Chilperic Foko Kuate", p["short"], body, "work.html", og=f"assets/og/{slug}.png")


def project_pages():
    plant_logic_page()
    project(
        "leaf-model",
        "A coupled leaf model in which carbon assimilation, leaf temperature and water transport are solved together, so that a trait's value can be judged against heat and drought at the same time.",
        [("Period", "Nov 2022 – Oct 2025"), ("Where", "CEPLAS, HHU Düsseldorf"), ("Code", "Public repository")],
        [("The question", "Can carbon, heat and water be treated separately when traits are ranked? The model says they cannot."),
         ("The approach", "C₃/C₄ biochemistry, energy balance and hydraulic supply solved as one constrained problem."),
         ("The analysis", "Sobol sensitivity, simulation ensembles and CMA-ES optimisation across climate presets.")],
        "Schematic C₄ leaf cross-section with Kranz anatomy: bundle-sheath rings around the veins, mesophyll outside, a stoma on the lower surface.",
        """
<h2>The question</h2>
<p>A leaf that opens its stomata gains CO₂ and loses water; the water it loses cools it; the water it can lose is limited by what roots and xylem supply. Treating carbon, heat and water separately can rank traits in the wrong order. The model asks how environmental conditions and plant traits interact to set photosynthetic performance across the C₃–C₄ continuum.</p>
<h2>What is coupled</h2>
<ul>
<li><b>Biochemistry:</b> C₃ and C₄ assimilation in mesophyll and bundle-sheath compartments, with PEPC and Rubisco capacity and temperature-dependent kinetics.</li>
<li><b>Energy balance:</b> compartment temperatures from absorbed radiation, convection and transpiration.</li>
<li><b>Hydraulics:</b> stomatal conductance limited by supply from soil through xylem.</li>
</ul>
<h2>Analysis</h2>
<p>The coupled system is solved as a constrained problem (CasADi). Global sensitivity analysis (Sobol), simulation ensembles and evolutionary optimisation (CMA-ES) across climate presets identify influential traits and environment-specific trade-offs.</p>
<div class="callout"><b>What came next</b>This model is the starting point of the current programme, <a href="plant-logic.html">Plant Logic &amp; Trait Design</a>, which adds roots, soil and whole seasons.</div>
<h2>Credits</h2>
<p>Postdoctoral research at CEPLAS and the Institute of Computational Cell Biology, HHU Düsseldorf. Yvonne Danisch contributed substantially to running model workflows, testing simulations and organising outputs.</p>
""",
        [("Period", "Nov 2022 – Oct 2025"),
         ("Where", "CEPLAS / Institute of Computational Cell Biology, HHU Düsseldorf"),
         ("Methods", "Coupled DAE/optimisation model, Sobol sensitivity, CMA-ES"),
         ("Software", "Python package with presets, scripts, tests and Docker")],
        f'<a class="btn primary" href="{GITHUB}/photosynthesis-climate-adaptation-model" {EXT}>Repository ↗</a>',
    )
    project(
        "fokolab",
        "Codyledon (formerly FokoLab) is a browser-native modelling platform built around the user's own problem: write the equations, simulate, analyse, check the diagnostics and export everything needed to reproduce the result.",
        [("Runs", "In the browser, no installation"), ("Licence", "MIT"), ("Status", "Live and open source")],
        [("The question", "Can a user's own model go from equations to evidence without leaving the browser?"),
         ("The approach", "Define, simulate, analyse, diagnose and export in one workspace, with every setting recorded."),
         ("The boundary", "Synthetic examples and automated checks are not biological validation; each workflow says so.")],
        "Drawing of the workspace, not a screenshot. The curves integrate the predator–prey example shown in the editor, with illustrative parameters.",
        """
<h2>What it does</h2>
<ul>
<li><b>Define</b> deterministic or stochastic models, parameters and initial conditions.</li>
<li><b>Simulate</b> with recorded solver settings, and stop long runs when needed.</li>
<li><b>Analyse</b>: fitting, sensitivity, optimisation, multi-objective decision analysis, and an analysis studio of 17 statistical workflows organised by the scientific question and sampling design.</li>
<li><b>Diagnose</b>: residuals and convergence; failed or infeasible states are shown as failures, not replaced by zeros.</li>
<li><b>Export</b>: CSV, analysis JSON, SVG and PNG figures, interactive figure HTML, and an independent Python script.</li>
</ul>
<h2>Laboratories</h2>
<p>Built-in laboratories cover dynamical systems, stochastic processes, metabolism, T-cell populations and plant physiology. They are starting points; the platform is meant for the user's own model.</p>
<h2>Boundaries</h2>
<div class="callout"><b>What it does not claim</b>Synthetic examples are not biological measurements or calibration evidence. Automated checks are not biological validation. Each workflow states its assumptions beside its results.</div>
""",
        [("Runs", "In the browser; no installation. A local Python server is enough for development"),
         ("Exports", "CSV, JSON, SVG, PNG, HTML, Python"),
         ("Licence", "MIT for the software"),
         ("Credits", "Contributor records separate collaboration, supervision and cited model lineage")],
        f'<a class="btn primary" href="{FOKOLAB}" {EXT}>Open Codyledon ↗</a><a class="btn" href="{GITHUB}/FokoLab" {EXT}>Source ↗</a>',
    )
    project(
        "fatty-acid",
        "Doctoral work on hepatic lipid metabolism: how fatty acid synthase builds chains of different lengths, and how a reduced model of liver metabolism can sit in either of two stable states.",
        [("Period", "2019 – 2023"), ("Where", "HHU Düsseldorf, PoLiMeR ITN"), ("Output", "PhD thesis, two papers")],
        [("The question", "How does fatty acid synthase decide chain length, and how is synthesis switched on and off?"),
         ("The approach", "Enzyme-kinetic models fitted to production data, and a reduced four-state model of liver metabolism."),
         ("The finding", "In the reduced model, low and high synthesis coexist over a range of inputs, with hysteresis.")],
        "Schematic. The S-shaped curve is a generic fold that illustrates bistability, not a fitted result.",
        """
<h2>De novo synthesis</h2>
<p>Acetyl-CoA carboxylase turns acetyl-CoA into malonyl-CoA; fatty acid synthase then adds two carbons per cycle, using NADPH, and releases mainly myristic (C14:0), palmitic (C16:0) and stearic (C18:0) acid. A semi-mechanistic, enzyme-kinetic model of the elongation phase was fitted to production data in several variants: CoA inhibition, competition between malonyl-CoA and acetyl-CoA, release rates by chain length, and an open system. The kinetic parameters assembled for this work were published in <i>Bioscience Reports</i> (2023).</p>
<h2>Two stable states</h2>
<p>A coarse-grained open model with four states (acetyl-CoA, malonyl-CoA, fatty acids, triglycerides) was analysed for the conditions that give bistability: steady states, Jacobian eigenvalues and parameter scans of acetyl-CoA influx. Two stable branches, low and high synthesis, coexist over a range of inputs, so the switch between them shows hysteresis.</p>
<h2>Credits</h2>
<p>Marie Skłodowska-Curie PhD (PoLiMeR ITN, grant 812616), Institute of Quantitative and Theoretical Biology, HHU Düsseldorf. Supervisor Oliver Ebenhöh; collaborators Adélaïde Raguin and Barbara M. Bakker.</p>
""",
        [("Period", "2019 – 2023, defended March 2023"),
         ("Methods", "ODE and enzyme-kinetic models, parameter fitting, steady-state and stability analysis"),
         ("Output", "PhD thesis; Bioscience Reports 2023; Metabolic Engineering 2022"),
         ("Software", "Two Python packages with tests and Docker")],
        f'<a class="btn primary" href="{GITHUB}/fatty-acid-metabolism-bistability" {EXT}>Bistability model ↗</a><a class="btn" href="{GITHUB}/fatty-acid-denovo-synthesis-model" {EXT}>Synthesis model ↗</a><a class="btn" href="{{up}}assets/research/phd_thesis_fatty_acid_metabolism.pdf">PhD thesis (PDF)</a>',
    )
    project(
        "tcell",
        "Master's work on immune-cell population dynamics: reading division and death rates from dye-dilution experiments with generation-structured models.",
        [("Period", "2015 – 2016, follow-up to 2019"), ("Where", "AIMS Ghana, Cameroon, Rwanda"), ("Code", "R package")],
        [("The question", "From a dye that halves at each division, can we read when T cells divide and when they die?"),
         ("The approach", "Smith–Martin and Cyton models fitted by maximum likelihood to generation counts."),
         ("Later", "Stochastic master equations and branching processes at AIMS Cameroon and AIMS Rwanda.")],
        "Schematic. The histogram and time distributions are illustrative.",
        """
<h2>The data</h2>
<p>Cells are labelled with a fluorescent dye (CFSE) that halves at every division, so a fluorescence histogram separates cells by generation. The counts per generation over time carry information about when cells divide and when they die.</p>
<h2>The models</h2>
<ul>
<li><b>Smith–Martin:</b> a random, exponentially distributed wait (A phase) followed by a phase of fixed duration (S/G2/M), with death in each phase; this gives delay equations over generations.</li>
<li><b>Cyton:</b> each cell carries competing times to divide and to die; whichever comes first decides its fate in that generation.</li>
</ul>
<p>Both were simulated on CFSE-like data and fitted by maximum likelihood, and compared on error measures. Later work at AIMS Cameroon and AIMS Rwanda extended this to stochastic master equations and branching processes.</p>
<h2>Credits</h2>
<p>MSc thesis, African Institute for Mathematical Sciences, Ghana (2016). The thesis acknowledges Wilfred Ndifon and Gisèle Mophou.</p>
""",
        [("Period", "2015 – 2016; follow-up 2017 – 2019"),
         ("Methods", "Delay and competing-risk models, master equations, branching processes, maximum likelihood"),
         ("Data", "Synthetic CFSE-like generation counts"),
         ("Software", "R package with tests and Docker")],
        f'<a class="btn primary" href="{GITHUB}/tcell-proliferation-models" {EXT}>Repository ↗</a><a class="btn" href="{{up}}assets/research/tcell_proliferation_master_thesis.pdf">Thesis (PDF)</a>',
    )


# --------------------------------------------------------------------------
# CV and contact
# --------------------------------------------------------------------------

FOKO_SITE = "https://chilperic.github.io/chilperic_ode_solver/site"


def crop(src, cx, cy, w, iw=1200, ih=675):
    sx, sy = iw / w, ih / w
    px = (cx / iw * sx - .5) / (sx - 1) * 100
    py = (cy / ih * sy - .5) / (sy - 1) * 100
    return f"background-image:url({{up}}assets/abstracts/{src}.svg);background-size:{sx*100:.0f}% auto;background-position:{px:.1f}% {py:.1f}%"


def mini(kind):
    """Small schematic diagrams for the three tests (drawn, not data)."""
    if kind == "price":
        pts = "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="currentColor" opacity=".35"/>' for x, y in
                      ((30, 92), (46, 74), (60, 66), (78, 52), (96, 46), (116, 40), (138, 37), (160, 36), (60, 84), (96, 62), (130, 54)))
        return (f'<svg viewBox="0 0 200 120" aria-hidden="true">{pts}'
                '<path d="M20 108 H190 M20 108 V12" stroke="currentColor" stroke-width="1.5" opacity=".5"/>'
                '<path d="M60 96 L190 22" stroke="var(--gold)" stroke-width="2.5" stroke-dasharray="5 4"/>'
                '<path d="M100 108 V14" stroke="#4a9be0" stroke-width="2.5"/>'
                '<circle cx="138" cy="37" r="7" fill="none" stroke="var(--gold)" stroke-width="3"/>'
                '<circle cx="96" cy="46" r="7" fill="none" stroke="#4a9be0" stroke-width="3"/></svg>')
    if kind == "seasons":
        cells = []
        for i in range(24):
            x, y = 20 + (i % 8) * 21, 18 + (i // 8) * 30
            held = i % 8 >= 6
            cells.append(f'<rect x="{x}" y="{y}" width="17" height="24" rx="4" fill="{"var(--gold)" if held else "currentColor"}" opacity="{1 if held else .28}"/>')
        return ('<svg viewBox="0 0 200 120" aria-hidden="true">' + "".join(cells) +
                '<text x="20" y="114" font-size="11" fill="currentColor" font-family="Inter, sans-serif">chosen on</text>'
                '<text x="146" y="114" font-size="11" fill="var(--gold)" font-family="Inter, sans-serif">judged on</text></svg>')
    dots = "".join(f'<circle cx="{20 + c * 24 + (12 if r % 2 else 0)}" cy="{100 - r * 20}" r="2.5" fill="currentColor" opacity=".35"/>'
                   for r in range(5) for c in range(7))
    return ('<svg viewBox="0 0 200 120" aria-hidden="true">' + dots +
            '<path d="M20 100 L56 80 L80 80 L104 60 L128 60 L152 40 L164 20" stroke="var(--gold)" stroke-width="2.8" fill="none" stroke-dasharray="5 4"/>'
            '<circle cx="20" cy="100" r="6" fill="currentColor"/><circle cx="164" cy="20" r="8" fill="none" stroke="var(--gold)" stroke-width="3"/>'
            '<text x="30" y="116" font-size="11" fill="currentColor" font-family="Inter, sans-serif">C₃</text>'
            '<text x="176" y="24" font-size="11" fill="var(--gold)" font-family="Inter, sans-serif">C₄</text></svg>')


def plant_logic_page():
    p = P["plant-logic"]
    path = [
        ("Season", "A different season every year: daily weather drives every other step.", crop("plant-logic", 150, 100, 300)),
        ("Soil", "Two soil layers hold water and nitrate; roots take up only what they reach.", crop("plant-logic", 560, 562, 200)),
        ("Root and xylem", "Roots cost carbon; water moves through the xylem to the leaves.", crop("plant-logic", 300, 470, 300)),
        ("Leaf", "Light, ATP supply and enzyme allocation in two cell types set carbon uptake.", crop("plant-logic", 560, 214, 240)),
    ]
    strip = "".join(f'<li class="reveal"><div class="disc" style="{st}" role="img" aria-label="Detail: {t}"></div><b>{t}</b><span>{d}</span></li>'
                    for t, d, st in path)
    tests = [
        ("price", "Price or limit", "The same candidate plants are chosen twice: once charging nitrogen at a price, once allowing no more than the roots take up. Do the two rules pick the same plant?"),
        ("seasons", "Reliability", "The chosen plants are judged on seasons they were not chosen on. A good choice should hold up on weather it has not seen."),
        ("route", "Route", "Single improving steps are followed on a trait lattice from a C₃ leaf towards a C₄ leaf. Can evolution get there one step at a time?"),
    ]
    tcards = "".join(f'<article class="test reveal"><div class="tfig">{mini(k)}</div><h3>{h}</h3><p>{d}</p></article>' for k, h, d in tests)
    body = f"""
<div class="p-plant flagship">
<section class="fl-hero">{flow("plant", "gold", ".fl-mark", alpha=".5", scale="1.2")}<div class="wrap fl-grid">
  <div>
    <div class="crumbs"><a href="{{up}}work.html">Projects</a> / Plant Logic &amp; Trait Design</div>
    <span class="kicker">Current research · Computational Cell Biology, HHU Düsseldorf</span>
    <h1>Which traits help a plant under climate stress, <em>and can it reach them?</em></h1>
    <p class="lede">A research programme of mechanistic models, from a leaf to a crop season. It asks which traits are worth changing, and whether a plant could get there.</p>
    <div class="actions"><a class="btn primary" href="#try">Try the central question</a><a class="btn ghost" href="{FOKO_SITE}/plant-logic.html" {EXT}>In Codyledon ↗</a><a class="btn ghost" href="{{up}}contact.html">Ask for access</a></div>
  </div>
  <img class="fl-mark" src="{{up}}assets/marks/plant-logic-reverse.svg" alt="Logo of Plant Logic &amp; Trait Design: a leaf whose left half is a growing leaf and whose right half is a trait lattice, with a route of steps along the midrib to a Kranz ring at the tip" width="300" height="300">
</div></section>
<nav class="toc" aria-label="On this page"><div class="wrap"><a href="#abstract">Graphical abstract</a><a href="#path">Soil to season</a><a href="#try">Price or limit</a><a href="#tests">Three tests</a><a href="#stands">Where it stands</a><a href="#fokolab">Codyledon</a><a href="#more">More projects</a></div></nav>
<section style="padding-top:48px"><div class="wrap">
  <figure class="p-figure reveal" id="abstract"><a class="pic" href="{{up}}assets/abstracts/plant-logic.svg" {EXT}><img src="{{up}}assets/abstracts/plant-logic.svg" alt="{p['alt']}" width="1200" height="675"></a>
  <figcaption>Schematic. The landscape and the route are drawn, not computed; the insets show anatomy, not data. Select the drawing to open it full size.</figcaption></figure>
</div></section>
<section class="band" id="path"><div class="wrap">
  <div class="section-head"><h2>From soil to season</h2><p class="muted">The season model follows water and nitrate day by day, from two soil layers through roots and xylem to the leaf. Every season is checked against three limits: nitrogen supply against demand, phosphorus, and a floor on leaf water potential.</p></div>
  <ol class="pathway">{strip}</ol>
</div></section>
<section class="try" id="try"><div class="wrap">
  <div class="section-head"><h2>Price or limit? Try the central question</h2><p class="muted">Each dot is a candidate plant: how much carbon it gains and how much nitrogen it needs. A price rule picks the best gain minus a charge per unit nitrogen; a limit rule picks the best gain within what the roots supply. Move the price and the supply.</p></div>
  <div class="widget" data-widget="price-limit">
    <div class="controls">
      {slider("pl-p", "nitrogen price π", 0, 1.5, 0.02, 0.4)}
      {slider("pl-s", "nitrogen supply S", 0.6, 3, 0.05, 1.4)}
      <div class="eq">price rule: max&nbsp;B − π·N<br>limit rule: max&nbsp;B with N ≤ S</div>
      <p class="fine">120 synthetic candidates on a saturating curve, drawn with a fixed seed. This shows the geometry of the two rules, not the programme's results, which stay private until publication.</p>
    </div>
    <div><canvas role="img" aria-label="Candidate plants as dots, with the plant chosen by each rule"></canvas><p class="readout" aria-live="polite"></p></div>
  </div>
</div></section>
<section id="tests"><div class="wrap">
  <div class="section-head"><h2>Three tests</h2><p class="muted">Each prediction is written down before its run, together with the seeds and the rule that would count against it.</p></div>
  <div class="tests">{tcards}</div>
</div></section>
<section class="band" id="stands"><div class="wrap story">
  <div class="prose">
    <h2>Where it stands</h2>
    <div class="callout"><b>Model results only</b>All three are results of models. None is yet a statement about a plant.</div>
    <p>Taking them outside the model needs:</p>
    <ul>
      <li>nitrogen-by-irrigation field trials;</li>
      <li>measured cost constants;</li>
      <li>station weather, with designs chosen from earlier years only;</li>
      <li>gas exchange and isotope measurements on the same leaves.</li>
    </ul>
    <p>Code, reports and data are kept private until publication. Collaborators can ask for access. The work builds on the <a href="leaf-model.html">coupled leaf model</a> of the postdoctoral years.</p>
  </div>
  <aside class="glance"><h3>At a glance</h3><dl>
    <dt>Where</dt><dd>Institute of Computational Cell Biology, Heinrich Heine University Düsseldorf</dd>
    <dt>Since</dt><dd>2026, building on the postdoctoral leaf model</dd>
    <dt>Current round</dt><dd>R44</dd>
    <dt>Methods</dt><dd>Daily soil–root–xylem–leaf model, constrained selection, held-out seasons, adaptive walks on trait lattices</dd>
    <dt>Status</dt><dd>Model results; not yet tested on plants or published</dd>
    <dt>Software</dt><dd>Python package with tests; private repository</dd>
  </dl><a class="btn primary" href="{{up}}contact.html">Ask for access</a></aside>
</div></section>
<section class="fl-foko" id="fokolab"><div class="wrap fl-foko-grid">
  <img src="{{up}}assets/marks/fokolab.svg" alt="" width="96" height="96">
  <div><h2>Explore it in Codyledon</h2>
  <p>Codyledon, the modelling platform, has a page for this programme and laboratories for plant growth and for the C₃–C₄ journey, where the ideas behind the programme can be explored.</p>
  <div class="actions"><a class="btn primary" href="{FOKO_SITE}/plant-logic.html" {EXT}>Plant Logic in Codyledon ↗</a><a class="btn" href="{FOKO_SITE}/plants/index.html" {EXT}>Plant laboratory ↗</a><a class="btn" href="{FOKO_SITE}/evolution-hub.html" {EXT}>Evolution &amp; adaptation ↗</a></div></div>
</div></section>
<section class="band" id="more"><div class="wrap"><div class="nextprev">
  <a class="np p-tc" href="tcell.html"><img src="{{up}}assets/marks/tcell.svg" alt=""><div><small>Previous project</small><b>T-cell proliferation</b></div></a>
  <a class="np next p-leaf" href="leaf-model.html"><div><small>Next project</small><b>Coupled leaf model across climates</b></div><img src="{{up}}assets/marks/leaf-model.svg" alt=""></a>
</div></div></section>
</div>
"""
    page("projects/plant-logic.html", f"{p['title']} · Chilperic Foko Kuate", p["short"], body, "work.html", og="assets/og/plant-logic.png")


def cv():
    jobs = [
        ("Oct 2026 – present", "Research Associate (Wissenschaftlicher Mitarbeiter)", "Computational Cell Biology, Heinrich Heine University Düsseldorf",
         "Models of how crop anatomy and physiology interact with temperature, water supply and soil conditions, connecting carbon assimilation with leaf energy balance, stomatal conductance and hydraulic constraints. <a href=\"{up}projects/plant-logic.html\">Plant Logic &amp; Trait Design</a>."),
        ("Nov 2025 – Sep 2026", "Independent research and scientific software development", "Düsseldorf, Germany",
         "Developed <a href=\"{up}projects/fokolab.html\">Codyledon</a> browser interfaces for model entry, numerical simulation and plotting, alongside modelling examples in Python and R."),
        ("Nov 2022 – Oct 2025", "Postdoctoral Researcher", "CEPLAS / Institute of Computational Cell Biology, HHU Düsseldorf",
         "Built a multiscale thermo-hydraulic-biochemical leaf framework with climate forcing, optimisation and global sensitivity analysis. <a href=\"{up}projects/leaf-model.html\">Coupled leaf model</a>."),
        ("Aug 2019 – Aug 2022", "Marie Skłodowska-Curie Doctoral Researcher", "PoLiMeR ITN, Institute of Quantitative and Theoretical Biology, HHU Düsseldorf",
         "ODE and enzyme-kinetic models of hepatic fatty-acid metabolism; bistability and robustness; differentiable constraint-based metabolic modelling. <a href=\"{up}projects/fatty-acid.html\">Fatty-acid metabolism</a>."),
        ("Nov 2017 – Mar 2019", "Research Fellow", "AIMS Cameroon and AIMS Rwanda",
         "T-cell proliferation with deterministic, stochastic, branching-process, delay and compartmental models; likelihood-based inference. <a href=\"{up}projects/tcell.html\">T-cell proliferation</a>."),
    ]
    tl = "".join(f'<li><time>{d}</time><div><h3>{t}</h3><em>{w}</em><p>{x}</p></div></li>' for d, t, w, x in jobs)
    edu = [
        ("2019 – 2023", "PhD, Quantitative and Theoretical Biology", "Heinrich Heine University Düsseldorf; defended March 2023"),
        ("2017 – 2019", "Master, Mathematics and Fundamental Applications", "University of Yaoundé I"),
        ("2015 – 2016", "MSc, Mathematical Sciences (Distinction)", "AIMS Ghana / University of Cape Coast"),
        ("2009 – 2012", "BSc, Mathematics", "University of Douala"),
    ]
    el = "".join(f'<li><time>{d}</time><div><h3>{t}</h3><em>{w}</em></div></li>' for d, t, w in edu)
    body = f"""
<section class="p-hero">{flow("fern", "teal", ".p-hero .mark", scale=".9", alpha=".45")}<div class="wrap p-hero-grid">
  <div>
    <span class="kicker">Curriculum vitae</span><h1>Mechanistic models built to be questioned</h1>
    <p class="lede">Computational scientist and multiscale modeller with a PhD in Quantitative and Theoretical Biology and training in applied mathematics. I build interpretable models and numerical workflows that connect mechanism, experimental evidence, sensitivity and uncertainty, optimisation and reproducible software.</p>
    <div class="actions"><a class="btn primary" href="{{up}}assets/cv/professional_cv.pdf?v=20261222">Download CV (PDF)</a><a class="btn" href="{{up}}assets/cv/professional_cv.tex">LaTeX source</a></div>
  </div>
  <img class="mark" src="{{up}}assets/marks/site-tile.svg" alt="" width="150" height="150">
</div></section>
<section><div class="wrap">
  <div class="facts">
    <div><b>Methods</b>ODE/DAE, stochastic systems, sensitivity, identifiability, uncertainty, optimisation</div>
    <div><b>Scales</b>Enzymes, metabolism, cell populations, leaf physiology, soil and climate</div>
    <div><b>Software</b>Python, Julia, R, MATLAB, JavaScript; testing, Git, Docker, LaTeX</div>
    <div><b>Mathematics</b>Nonlinear dynamics, stochastic and branching processes, inverse problems</div>
  </div>
  <h2 style="margin-top:56px">Experience</h2>
  <ol class="timeline">{tl}</ol>
  <h2 style="margin-top:48px">Education</h2>
  <ol class="timeline">{el}</ol>
  <h2 style="margin-top:48px">Publications</h2>
  {PUBS}
  <h2 style="margin-top:48px">Languages</h2>
  <p>French (native) · English (proficient) · German (B1)</p>
</div></section>
"""
    page("cv.html", "CV · Dr. Chilperic Foko Kuate",
         "Experience, education and publications in computational science, multiscale modelling, scientific software and applied mathematics.",
         body, "cv.html")


def contact():
    body = f"""
<section class="p-hero">{flow("network", "mixed", "", x=".78", scale=".8")}<div class="wrap">
  <span class="kicker">Contact</span><h1>Get in touch</h1>
  <p class="lede">For computational science roles, modelling collaborations, access to research code, or quantitative questions.</p>
</div></section>
<section><div class="wrap">
  <ul class="contact-list">
    <li><a href="mailto:{EMAIL}"><b>Email</b>{EMAIL}</a></li>
    <li><a href="{GITHUB}" {EXT}><b>GitHub</b>github.com/chilperic</a></li>
    <li><a href="{ORCID}" {EXT}><b>ORCID</b>0000-0002-0140-7588</a></li>
    <li><a href="{SCHOLAR}" {EXT}><b>Google Scholar</b>Publications and citations</a></li>
    <li><a href="{LINKEDIN}" {EXT}><b>LinkedIn</b>Professional profile</a></li>
  </ul>
  <p class="muted" style="margin-top:28px">Unpublished code and reports, such as those of Plant Logic &amp; Trait Design, are shared with collaborators on request.</p>
</div></section>
"""
    page("contact.html", "Contact · Chilperic Foko Kuate", "Ways to contact Dr. Chilperic Armel Foko Kuate.", body, "contact.html")


def main():
    home()
    work()
    project_pages()
    cv()
    contact()
    notfound()
    sitemap()


if __name__ == "__main__":
    main()
