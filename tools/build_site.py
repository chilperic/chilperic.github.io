"""Build the static pages of chilperic.github.io from one template.

    python3 tools/abstracts.py    # graphical abstracts (SVG)
    python3 tools/build_site.py   # HTML pages

Every page shares the header, footer and stylesheet below. Content lives in
this file; edit it here and rebuild rather than editing the HTML by hand.
The contact address is read from contact.txt beside this script.
"""
from __future__ import annotations

from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION = date.today().isoformat()
EMAIL = (Path(__file__).with_name("contact.txt").read_text().strip())

GITHUB = "https://github.com/chilperic"
ORCID = "https://orcid.org/0000-0002-0140-7588"
SCHOLAR = "https://scholar.google.com/citations?user=tOGuNMkAAAAJ"
LINKEDIN = "https://www.linkedin.com/in/chilperic-armel-foko-kuate-4151a7103/"
FOKOLAB = "https://chilperic.github.io/chilperic_ode_solver/index.html"

NAV = [("index.html", "Home"), ("work.html", "Work"), ("cv.html", "CV"), ("contact.html", "Contact")]

EXT = 'target="_blank" rel="noopener"'


def page(path: str, title: str, description: str, body: str, current: str = "") -> None:
    depth = path.count("/")
    up = "../" * depth
    nav = "".join(
        f'<a href="{up}{href}"{" aria-current=page" if href == current else ""}>{label}</a>' for href, label in NAV)
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="icon" href="{up}assets/img/abstract-logo.svg" type="image/svg+xml">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="https://chilperic.github.io/assets/img/og-card.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{up}style.css?v={VERSION}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
  <a class="brand" href="{up}index.html"><img src="{up}assets/img/abstract-logo.svg" alt=""><span>Chilperic Foko Kuate</span></a>
  <nav class="nav" aria-label="Main">{nav}</nav>
</div></header>
<main id="main">
{body.replace("{up}", up)}
</main>
<footer class="foot"><div class="wrap">
  <span>© Dr. Chilperic Armel Foko Kuate · Düsseldorf</span>
  <span><a href="{GITHUB}" {EXT}>GitHub</a> · <a href="{ORCID}" {EXT}>ORCID</a> · <a href="{SCHOLAR}" {EXT}>Scholar</a> · <a href="{LINKEDIN}" {EXT}>LinkedIn</a> · <a href="{up}contact.html">Contact</a></span>
</div></footer>
</body>
</html>
"""
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("wrote", path)


# --------------------------------------------------------------------------
# Projects: one record each, used by the home page, work page and project pages
# --------------------------------------------------------------------------

PROJECTS = [
    dict(
        slug="plant-logic", cls="c-plant", label="Current research · HHU Düsseldorf",
        title="Plant Logic &amp; Trait Design",
        question="Which traits help a plant under climate stress, and can it reach them?",
        short="A soil-to-leaf season model and a C₃-to-C₄ leaf model test how plants should be chosen under nitrogen, water and heat limits.",
        status="In progress · model results",
        alt="Graphical abstract: a soil and plant column under changing seasons beside three tests, price or limit, reliability, and a route from a C3 to a C4 leaf.",
    ),
    dict(
        slug="leaf-model", cls="c-leaf", label="Postdoctoral research · CEPLAS",
        title="Coupled leaf model across climates",
        question="How do heat, water and biochemistry together limit a leaf?",
        short="C₃/C₄ assimilation, leaf energy balance and hydraulic supply solved together, with sensitivity analysis and trait optimisation across climates.",
        status="Public code",
        alt="Graphical abstract: a C4 leaf cross-section with light, CO2, vapour, heat and xylem water, beside boxes for biochemistry, energy balance, hydraulics and analysis.",
    ),
    dict(
        slug="fokolab", cls="c-software", label="Scientific software",
        title="FokoLab",
        question="Can a user's own model go from equations to evidence in the browser?",
        short="A modelling platform for user-defined models: simulation, fitting, sensitivity, optimisation, statistics, diagnostics and reproducible export.",
        status="Live · open source",
        alt="Graphical abstract: five panels from defining equations to simulation, analysis, diagnostics and export.",
    ),
    dict(
        slug="fatty-acid", cls="c-metab", label="PhD research · HHU Düsseldorf",
        title="Fatty-acid metabolism",
        question="How does the liver switch fatty-acid synthesis on and off?",
        short="Enzyme-kinetic models of de novo synthesis by fatty acid synthase, and a reduced model of hepatic metabolism with two stable states.",
        status="Published · public code",
        alt="Graphical abstract: the fatty acid synthase cycle from acetyl-CoA and malonyl-CoA to C14, C16 and C18 fatty acids, and an S-shaped bistability curve.",
    ),
    dict(
        slug="tcell", cls="c-immune", label="MSc research · AIMS Ghana",
        title="T-cell proliferation",
        question="How fast do T cells divide, and when do they die?",
        short="Smith–Martin and Cyton models fitted to dye-dilution generation counts by maximum likelihood.",
        status="Thesis · public code",
        alt="Graphical abstract: a dye-dilution histogram with one peak per generation, a division tree, and the Smith–Martin and Cyton models.",
    ),
]
P = {p["slug"]: p for p in PROJECTS}


def card(p, up="{up}"):
    return f"""<a class="card {p['cls']}" href="{up}projects/{p['slug']}.html">
  <div class="thumb"><img src="{up}assets/abstracts/{p['slug']}.svg" alt="{p['alt']}" loading="lazy" width="1200" height="675"></div>
  <div class="body"><span class="label">{p['label']}</span><h3>{p['title']}</h3><p>{p['question']}</p><span class="status">{p['status']}</span></div>
</a>"""


def figure(slug, caption):
    p = P[slug]
    return f"""<figure class="project-figure"><div class="figure"><a href="{{up}}assets/abstracts/{slug}.svg" {EXT}><img src="{{up}}assets/abstracts/{slug}.svg" alt="{p['alt']}" width="1200" height="675"></a></div>
<figcaption>{caption} Open the drawing full size by selecting it.</figcaption></figure>"""


PUBS = f"""<ol class="pubs">
<li><span class="venue">Bioscience Reports · 2023 · first author</span><br><a href="https://portlandpress.com/bioscirep/article/43/7/BSR20222496/233008/Kinetic-data-for-modeling-the-dynamics-of-the" {EXT}>Kinetic data for modeling the dynamics of the enzymes involved in animal fatty acid synthesis</a><br><span class="muted small">Foko Kuate, C.A., Ebenhöh, O., Bakker, B.M., Raguin, A.</span></li>
<li><span class="venue">Metabolic Engineering · 2022</span><br><a href="https://www.sciencedirect.com/science/article/pii/S1096717622001173" {EXT}>Interrogating the effect of enzyme kinetics on metabolism using differentiable constraint-based models</a><br><span class="muted small">Wilken, S.E., Besançon, M., Kratochvíl, M., Foko Kuate, C.A., Trefois, C., Gu, W., Ebenhöh, O.</span></li>
<li><span class="venue">bioRxiv · 2025 · preprint</span><br><a href="https://www.biorxiv.org/content/10.1101/2025.06.24.661369v1" {EXT}>Growth mechanics and the emergence of metabolic oscillations in growing cells</a><br><span class="muted small">Dourado, H., Foko Kuate, C.A., Liebermeister, W., Lercher, M.J.</span></li>
</ol>"""


def aside(rows, buttons):
    dl = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in rows)
    return f'<aside class="aside"><h3>At a glance</h3><dl>{dl}</dl>{buttons}</aside>'


# --------------------------------------------------------------------------
# Home
# --------------------------------------------------------------------------

def home():
    feature = P["plant-logic"]
    others = "".join(card(P[s]) for s in ["leaf-model", "fokolab", "fatty-acid", "tcell"])
    body = f"""
<section class="hero"><div class="wrap hero-grid">
  <div>
    <span class="label">Computational science · modelling · software</span>
    <h1>Dr. Chilperic Armel Foko Kuate</h1>
    <p class="lede">I turn biological questions into mechanistic models, numerical experiments and reproducible software: from T-cell populations and liver metabolism to leaves, roots and crop seasons under a changing climate.</p>
    <ul class="strengths"><li>Computational scientist</li><li>Multiscale modeller</li><li>Scientific software developer</li><li>Applied mathematician</li></ul>
    <div class="actions"><a class="btn primary" href="{{up}}work.html">See the work</a><a class="btn" href="{{up}}assets/cv/professional_cv.pdf">Download CV</a><a class="btn" href="{FOKOLAB}" {EXT}>Open FokoLab ↗</a></div>
  </div>
  <img class="portrait" src="{{up}}assets/img/profile-chilperic.webp" alt="Portrait of Dr. Chilperic Armel Foko Kuate" width="220" height="220">
</div></section>

<section><div class="wrap">
  <div class="section-head"><div><span class="label">Current research</span><h2>{feature['question']}</h2></div>
  <p class="muted">Research Associate, Computational Cell Biology, Heinrich Heine University Düsseldorf, since October 2026.</p></div>
  <div class="feature">
    <figure style="margin:0"><div class="figure"><a href="{{up}}projects/plant-logic.html"><img src="{{up}}assets/abstracts/plant-logic.svg" alt="{feature['alt']}" width="1200" height="675"></a></div></figure>
    <div>
      <h3>{feature['title']}</h3>
      <p>{feature['short']}</p>
      <p class="muted">Each test has its prediction fixed before the run. The results so far are model results; none has yet been tested on plants.</p>
      <div class="actions"><a class="btn primary" href="{{up}}projects/plant-logic.html">Read the project</a></div>
    </div>
  </div>
</div></section>

<section class="tint"><div class="wrap">
  <div class="section-head"><div><span class="label">Projects</span><h2>Models across scales</h2></div><p class="muted">Each project starts from one question. Select a project for its graphical abstract, approach, status and code.</p></div>
  <div class="cards">{others}</div>
</div></section>

<section><div class="wrap">
  <div class="section-head"><div><span class="label">Publications</span><h2>Papers and preprints</h2></div><p><a href="{{up}}work.html#publications">Theses and all work →</a></p></div>
  {PUBS}
</div></section>
"""
    page("index.html", "Dr. Chilperic Foko Kuate · Computational scientist and multiscale modeller",
         "Mechanistic models, multiscale simulation, quantitative inference and reproducible scientific software, from cell populations and metabolism to plants under climate stress.",
         body, "index.html")


# --------------------------------------------------------------------------
# Work overview (keeps the old anchors: software, photosynthesis, trait-design, metabolism, immune, publications)
# --------------------------------------------------------------------------

def work():
    def theme(anchor, slug, extra_links, extra=""):
        p = P[slug]
        return f"""<div class="theme" id="{anchor}">
  <div class="figure"><a href="{{up}}projects/{slug}.html"><img src="{{up}}assets/abstracts/{slug}.svg" alt="{p['alt']}" loading="lazy" width="1200" height="675"></a></div>
  <div class="{p['cls']}"><span class="label" style="color:var(--c)">{p['label']}</span><h2>{p['title']}</h2><p><b>{p['question']}</b> {p['short']}</p>{extra}
  <div class="links"><a class="btn primary" style="background:var(--c);border-color:var(--c)" href="{{up}}projects/{slug}.html">Project page</a>{extra_links}</div></div>
</div>"""
    body = f"""
<section class="project-hero"><div class="wrap">
  <span class="label">Work</span><h1>Models across scales</h1>
  <p class="lede">From cell populations and liver metabolism to leaves, roots and crop seasons, and the software that makes such models usable and reproducible.</p>
</div></section>
<section><div class="wrap">
{theme("trait-design", "plant-logic", '<a class="btn" href="{up}contact.html">Ask for access to code and reports</a>')}
{theme("photosynthesis", "leaf-model", f'<a class="btn" href="{GITHUB}/photosynthesis-climate-adaptation-model" {EXT}>Repository ↗</a>')}
{theme("software", "fokolab", f'<a class="btn" href="{FOKOLAB}" {EXT}>Open FokoLab ↗</a><a class="btn" href="{GITHUB}/FokoLab" {EXT}>Source ↗</a>',
       f'<p class="small muted">Also built: <a href="https://chilperic.github.io/Deutsch-wipa-2026/" {EXT}>Deutsch-WiPA 2026</a>, a German learning app with vocabulary and grammar drills and spaced-repetition review (<a href="{GITHUB}/Deutsch-wipa-2026" {EXT}>source</a>).</p>')}
{theme("metabolism", "fatty-acid", f'<a class="btn" href="{{up}}assets/research/phd_thesis_fatty_acid_metabolism.pdf">PhD thesis (PDF)</a>')}
{theme("immune", "tcell", f'<a class="btn" href="{{up}}assets/research/tcell_proliferation_master_thesis.pdf">Thesis (PDF)</a>')}
</div></section>
<section class="tint" id="publications"><div class="wrap">
  <div class="section-head"><div><span class="label">Publications and theses</span><h2>Research record</h2></div></div>
  {PUBS}
  <ul class="pubs" style="margin-top:18px">
  <li><span class="venue">PhD thesis · Heinrich Heine University Düsseldorf · 2023</span><br><a href="{{up}}assets/research/phd_thesis_fatty_acid_metabolism.pdf">Dynamic computational modeling of fatty acid de novo synthesis in the liver and qualitative analysis of fatty acid metabolism</a></li>
  <li><span class="venue">MSc thesis · AIMS Ghana · 2016</span><br><a href="{{up}}assets/research/tcell_proliferation_master_thesis.pdf">Reverse-engineering of T cell proliferation dynamic</a></li>
  <li><span class="venue">Earlier thesis · AIMS</span><br><a href="{{up}}assets/research/aims_tcell_reverse_engineering.pdf">Reverse engineering from T-cell data</a></li>
  </ul>
</div></section>
"""
    page("work.html", "Work · Chilperic Foko Kuate",
         "Projects, graphical abstracts, code, papers and theses, from cell populations and metabolism to plants under climate stress.",
         body, "work.html")


# --------------------------------------------------------------------------
# Project pages
# --------------------------------------------------------------------------

def project(slug, lede, caption, prose, glance, buttons):
    p = P[slug]
    body = f"""
<section class="project-hero"><div class="wrap">
  <div class="crumbs"><a href="{{up}}work.html">Work</a> / {p['title']}</div>
  <span class="label">{p['label']}</span><h1>{p['question']}</h1>
  <p class="lede">{lede}</p>
</div></section>
<section style="padding-top:36px"><div class="wrap">
  {figure(slug, caption)}
  <div class="two" style="margin-top:44px">
    <div class="prose {p['cls']}">{prose}</div>
    {aside(glance, buttons)}
  </div>
</div></section>
"""
    page(f"projects/{slug}.html", f"{p['title']} · Chilperic Foko Kuate", p["short"], body, "work.html")


def project_pages():
    project(
        "plant-logic",
        "Plant Logic &amp; Trait Design is a research programme of mechanistic models, from a leaf to a crop season. It asks which traits are worth changing, and whether a plant could get there.",
        "Schematic. The column, cards and route show the structure of the programme, not data.",
        """
<h2>The question</h2>
<p>Trait optimisation usually scores a plant by its carbon gain minus the resources it uses, each charged at a price. A plant in the ground cannot buy nitrogen: it has what its roots take up, and no more. The programme asks whether these two ways of choosing a plant choose the same plant, whether the chosen plant stays reliable when the weather changes, and whether evolution could reach a C₄ leaf one improving step at a time.</p>
<h2>The models</h2>
<ul>
<li><b>Season model.</b> Water and nitrate are followed day by day from two soil layers through roots and xylem to the leaf. Every season is checked against three limits: nitrogen supply against demand, phosphorus, and a floor on leaf water potential. Roots cost carbon.</li>
<li><b>Leaf model.</b> Light, ATP supply and enzyme allocation in two cell types decide carbon uptake along candidate routes from C₃ through C₃–C₄ intermediates to C₄.</li>
</ul>
<h2>Three tests</h2>
<ol>
<li><b>Price or limit.</b> The same candidate plants are chosen under a nitrogen price and under hard limits.</li>
<li><b>Reliability.</b> The chosen plants are judged on seasons they were not chosen on.</li>
<li><b>Route.</b> Single improving steps are followed from a C₃ leaf towards a C₄ leaf.</li>
</ol>
<p>Each prediction is written down before its run, together with the seeds and the rule that would count against it.</p>
<h2>Where it stands</h2>
<p class="note">All three are results of models. None is yet a statement about a plant. Taking them outside the model needs nitrogen-by-irrigation trials, measured cost constants, station weather with designs chosen from earlier years only, and gas exchange and isotope measurements on the same leaves.</p>
<p>Code, reports and data are kept private until publication. Collaborators can ask for access.</p>
""",
        [("Where", "Institute of Computational Cell Biology, Heinrich Heine University Düsseldorf"),
         ("Since", "2026, building on the postdoctoral leaf model"),
         ("Methods", "Daily soil–root–xylem–leaf model, constrained selection, held-out seasons, adaptive walks on trait lattices"),
         ("Status", "Model results; not yet tested on plants or published"),
         ("Software", "Python package with tests; private repository")],
        f'<a class="btn primary" href="{{up}}contact.html">Ask for access</a><a class="btn" href="{{up}}projects/leaf-model.html">Earlier leaf model</a>',
    )
    project(
        "leaf-model",
        "A coupled leaf model in which carbon assimilation, leaf temperature and water transport are solved together, so that a trait's value can be judged against heat and drought at the same time.",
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
<p class="note">This model is the starting point of the current programme, <a href="plant-logic.html">Plant Logic &amp; Trait Design</a>, which adds roots, soil and whole seasons.</p>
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
        "FokoLab is a browser-native modelling platform built around the user's own problem: write the equations, simulate, analyse, check the diagnostics and export everything needed to reproduce the result.",
        "The example model is a predator–prey system with illustrative parameters.",
        f"""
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
<p class="note">Synthetic examples are not biological measurements or calibration evidence. Automated checks are not biological validation. Each workflow states its assumptions beside its results.</p>
""",
        [("Runs", "In the browser; no installation. A local Python server is enough for development"),
         ("Exports", "CSV, JSON, SVG, PNG, HTML, Python"),
         ("Licence", "MIT for the software"),
         ("Credits", "Contributor records separate collaboration, supervision and cited model lineage")],
        f'<a class="btn primary" href="{FOKOLAB}" {EXT}>Open FokoLab ↗</a><a class="btn" href="{GITHUB}/FokoLab" {EXT}>Source ↗</a>',
    )
    project(
        "fatty-acid",
        "Doctoral work on hepatic lipid metabolism: how fatty acid synthase builds chains of different lengths, and how a reduced model of liver metabolism can sit in either of two stable states.",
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

def cv():
    jobs = [
        ("Oct 2026 – present", "Research Associate (Wissenschaftlicher Mitarbeiter)", "Computational Cell Biology, Heinrich Heine University Düsseldorf",
         "Models of how crop anatomy and physiology interact with temperature, water supply and soil conditions, connecting carbon assimilation with leaf energy balance, stomatal conductance and hydraulic constraints. <a href=\"{up}projects/plant-logic.html\">Plant Logic &amp; Trait Design</a>."),
        ("Nov 2025 – Sep 2026", "Independent research and scientific software development", "Düsseldorf, Germany",
         "Developed <a href=\"{up}projects/fokolab.html\">FokoLab</a> browser interfaces for model entry, numerical simulation and plotting, alongside modelling examples in Python and R."),
        ("Nov 2022 – Oct 2025", "Postdoctoral Researcher", "CEPLAS / Institute of Computational Cell Biology, HHU Düsseldorf",
         "Built a multiscale thermo-hydraulic-biochemical leaf framework with climate forcing, optimisation and global sensitivity analysis. <a href=\"{up}projects/leaf-model.html\">Coupled leaf model</a>."),
        ("Aug 2019 – Aug 2022", "Marie Skłodowska-Curie PhD Researcher", "Institute of Quantitative and Theoretical Biology, HHU Düsseldorf",
         "ODE and enzyme-kinetic models of hepatic fatty-acid metabolism; bistability and robustness; differentiable constraint-based metabolic modelling. <a href=\"{up}projects/fatty-acid.html\">Fatty-acid metabolism</a>."),
        ("Nov 2017 – Mar 2019", "Research Fellow", "AIMS Cameroon and AIMS Rwanda",
         "T-cell proliferation with deterministic, stochastic, branching-process, delay and compartmental models; likelihood-based inference. <a href=\"{up}projects/tcell.html\">T-cell proliferation</a>."),
    ]
    tl = "".join(f'<li><time>{d}</time><div><h3>{t}</h3><em>{w}</em><p>{x}</p></div></li>' for d, t, w, x in jobs)
    edu = [
        ("2019 – 2023", "PhD, Quantitative and Theoretical Biology", "Heinrich Heine University Düsseldorf; defended March 2023"),
        ("2017 – 2019", "Master 2, Mathematics and Applications", "University of Yaoundé I"),
        ("2015 – 2016", "MSc, Mathematical Sciences", "AIMS Ghana"),
        ("2009 – 2012", "BSc, Mathematics", "University of Douala"),
    ]
    el = "".join(f'<li><time>{d}</time><div><h3>{t}</h3><em>{w}</em></div></li>' for d, t, w in edu)
    body = f"""
<section class="project-hero"><div class="wrap">
  <span class="label">Curriculum vitae</span><h1>Mechanistic models built to be questioned</h1>
  <p class="lede">Computational scientist and multiscale modeller with a PhD in Quantitative and Theoretical Biology and training in applied mathematics. I build interpretable models and numerical workflows that connect mechanism, experimental evidence, sensitivity and uncertainty, optimisation and reproducible software.</p>
  <div class="actions" style="margin-top:22px"><a class="btn primary" style="background:#f3c66b;border-color:#f3c66b;color:#0d1b2a" href="{{up}}assets/cv/professional_cv.pdf">Download CV (PDF)</a><a class="btn" style="background:transparent;color:#fff;border-color:rgba(255,255,255,.4)" href="{{up}}assets/cv/professional_cv.tex">LaTeX source</a></div>
</div></section>
<section><div class="wrap">
  <div class="facts">
    <div><b>Methods</b><span>ODE/DAE, stochastic systems, sensitivity, identifiability, uncertainty, optimisation</span></div>
    <div><b>Scales</b><span>Enzymes, metabolism, cell populations, leaf physiology, soil and climate</span></div>
    <div><b>Software</b><span>Python, Julia, R, MATLAB, JavaScript; testing, Git, Docker, LaTeX</span></div>
    <div><b>Mathematics</b><span>Nonlinear dynamics, stochastic and branching processes, inverse problems</span></div>
  </div>
  <h2 style="margin-top:48px">Experience</h2>
  <ol class="timeline">{tl}</ol>
  <h2 style="margin-top:40px">Education</h2>
  <ol class="timeline">{el}</ol>
  <h2 style="margin-top:40px">Publications</h2>
  {PUBS}
  <h2 style="margin-top:40px">Languages</h2>
  <p>French (native) · English (fluent) · German (B1)</p>
</div></section>
"""
    page("cv.html", "CV · Dr. Chilperic Foko Kuate",
         "Experience, education and publications in computational science, multiscale modelling, scientific software and applied mathematics.",
         body, "cv.html")


def contact():
    body = f"""
<section class="project-hero"><div class="wrap">
  <span class="label">Contact</span><h1>Get in touch</h1>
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


if __name__ == "__main__":
    main()
