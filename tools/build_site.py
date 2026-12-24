"""Build chilperic.github.io (third design, 23 Dec 2026: the notebook, ordered by size).

    python3 tools/build_site.py

The home page climbs from one enzyme to a whole plant; the red margin line is its ruler. One page about the person, one short page per project, one CV page. The look (assets/notebook/) is shared with
FokoLab: edit app/notebook.css in that repository and copy it here. Drawings come from tools/ink.py.
The contact address is read from contact.txt beside this script. Old addresses forward to the new places.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import ink
import passions
import scenes

ROOT = Path(__file__).resolve().parent.parent
EMAIL = Path(__file__).with_name("contact.txt").read_text().strip()
GITHUB, ORCID = "https://github.com/chilperic", "https://orcid.org/0000-0002-0140-7588"
SCHOLAR = "https://scholar.google.com/citations?user=tOGuNMkAAAAJ"
LINKEDIN = "https://www.linkedin.com/in/chilperic-armel-foko-kuate-4151a7103/"
FOKO = "https://chilperic.github.io/chilperic_ode_solver/"
TITLE = "Computational scientist"

SITE_CSS = """/* Personal site; the shared look is in assets/notebook/notebook.css */
.me{display:grid;grid-template-columns:minmax(0,1fr) 220px;gap:56px;align-items:center;padding-top:42px}.me img{width:220px;height:220px;border-radius:50%;object-fit:cover;display:block}.me h1 small{display:block;font:400 18px var(--text);color:var(--soft);margin-top:6px}.me .lead{margin:16px 0 22px;color:var(--ink)}
.big{max-width:1400px;margin:0 auto;padding:30px 24px 0;position:relative;background:var(--paper)}.scene{display:block;width:100%;height:auto;border:1px solid var(--rule);border-radius:10px}.scene.tall{display:none}.spot{text-decoration:none}.spot .tag{paint-order:stroke;stroke:#fcfdfe;stroke-width:9px;stroke-linejoin:round}.spot:hover .tag,.spot:focus-visible .tag{stroke:var(--mark)}.spot:focus-visible{outline:none}
.btns{display:flex;flex-wrap:wrap;gap:12px}section.block{padding-top:56px}section.block>h2{margin-bottom:18px}
.stop{display:grid;grid-template-columns:128px minmax(0,6fr) minmax(0,5fr);gap:34px;align-items:center;padding:30px 0;position:relative}.stop+.stop{border-top:1px solid var(--grid)}.stop .size{align-self:start;font:700 22px/1.1 var(--hand);color:var(--red);position:relative;padding-top:4px}.stop .size::before{content:"";position:absolute;left:-28px;top:15px;width:20px;border-top:2px solid var(--margin)}.stop .size small{display:block;font:14.5px/1.35 var(--text);color:var(--soft);margin-top:5px}.stop .pic{display:block}.stop .ink{display:block;width:100%;height:auto}.stop h3{font:700 21px/1.3 var(--text);margin:0 0 8px}.stop h3 a{color:var(--ink);text-decoration:none}.stop h3 a:hover{text-decoration:underline;text-underline-offset:3px}.stop p{margin:0 0 10px}.stop .go{display:flex;flex-wrap:wrap;gap:4px 20px;font-size:15.5px;margin:0}
.papers{list-style:none;margin:0;padding:0;max-width:820px}.papers li{margin:0 0 18px}.papers a{font-weight:700}.papers span{display:block;font-size:15px;color:var(--soft)}
.path{list-style:none;margin:0;padding:0;max-width:860px}.path>li{display:grid;grid-template-columns:150px minmax(0,1fr);gap:22px;margin:0 0 20px}.path time{color:var(--blue);font-weight:700;font-size:15px;padding-top:1px}.path b{display:block;line-height:1.4}.path ul{margin:5px 0 0;padding-left:18px;font-size:15.5px;color:var(--soft)}.path ul li{margin:0 0 3px}.path p{margin:3px 0 0;font-size:15.5px;color:var(--soft)}
.know{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px;align-items:center}.know h2{margin:0 0 12px}.know p{margin:0 0 14px}.know ol{margin:0 0 22px;padding-left:22px}.know li{margin-bottom:8px}.know figure{margin:0}.know .ink{display:block;width:100%;height:auto}.know figcaption{font-size:14.5px;color:var(--soft);margin-top:8px}
.three{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:34px}.three a{color:var(--ink);text-decoration:none}.three b{display:block;font:700 23px/1.2 var(--hand);margin-top:10px}.three a:hover b{text-decoration:underline;text-underline-offset:4px}.three .ink{display:block;width:100%;height:auto}.photo{display:block;width:100%;height:auto;border-radius:8px;margin:0 0 22px}
.reach{list-style:none;padding:0;margin:0;display:flex;flex-wrap:wrap;gap:8px 28px}
.project{max-width:760px}.project h1{margin:4px 0 12px}.figure{margin:26px 0 8px;max-width:1080px}.figure .ink{display:block;width:100%;height:auto}.figure figcaption{font-size:14.5px;color:var(--soft);margin-top:8px}.project h2{margin:34px 0 8px}.project ul{padding-left:22px}.project li{margin-bottom:6px}.nextp{margin-top:44px;border-top:1px solid var(--rule);padding-top:18px}
.cvhead{display:flex;flex-wrap:wrap;gap:28px;align-items:center;padding-top:30px}.cvhead img{width:104px;height:104px;border-radius:50%;object-fit:cover}.editions{width:100%;max-width:720px;border-collapse:collapse}.editions td{padding:9px 16px 9px 0;border-bottom:1px solid var(--rule)}.two{columns:2;column-gap:40px;max-width:860px}.two p{break-inside:avoid;margin:0 0 12px}
.widget{margin:18px 0}.widget canvas{width:100%;height:320px;display:block}.widget label{display:grid;grid-template-columns:200px 1fr 56px;gap:14px;align-items:center;font-size:15px}.widget output{font-weight:700;color:var(--blue)}.widget p{margin:8px 0 0}
@media (max-width:760px){.three{grid-template-columns:minmax(0,1fr);gap:26px;max-width:360px}.know{grid-template-columns:minmax(0,1fr);gap:22px}.know figure{order:-1}.big{padding:18px 0 0}.scene{border-width:1px 0;border-radius:0}.scene.broad{display:none}.scene.tall{display:block}.me{grid-template-columns:minmax(0,1fr);gap:22px;padding-top:18px}.me img{width:132px;height:132px;order:-1}.stop{grid-template-columns:minmax(0,1fr);gap:12px;padding:24px 0}.stop .size{display:flex;gap:12px;align-items:baseline}.stop .size::before{left:-16px;width:12px}.path>li{grid-template-columns:minmax(0,1fr);gap:0}.two{columns:1}.widget label{grid-template-columns:1fr 56px}.widget label input{grid-column:1/-1}}
"""
(ROOT / "assets/notebook/site.css").write_text(SITE_CSS)
V = hashlib.sha1(b"".join((ROOT / f"assets/notebook/{f}").read_bytes() for f in ("notebook.css", "site.css", "../marks/signature.svg", "../marks/chilperic.svg", "../js/price-limit.js"))
                 + (ROOT / "assets/cv/professional_cv.pdf").read_bytes()).hexdigest()[:8]


def page(path, title, desc, body, current="", head="", og="assets/og/site.png"):
    up = "/" if path == "404.html" else "../" * path.count("/")
    nav = "".join(f'<a href="{up}{h}"{" aria-current=page" if h == current else ""}>{t}</a>' for h, t in
                  (("index.html#work", "Work"), ("passions.html", "Passions"), ("index.html#papers", "Papers"), ("cv.html", "CV"), ("index.html#contact", "Contact")))
    (ROOT / path).parent.mkdir(parents=True, exist_ok=True)
    (ROOT / path).write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="icon" href="{up}assets/marks/chilperic.svg?v={V}" type="image/svg+xml"><link rel="canonical" href="https://chilperic.github.io/{'' if path == 'index.html' else path}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://chilperic.github.io/{og}"><meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="{up}assets/notebook/fonts/Caveat-Bold.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{up}assets/notebook/notebook.css?v={V}"><link rel="stylesheet" href="{up}assets/notebook/site.css?v={V}">{head}
</head><body><a class="skip" href="#main">Skip to content</a>
<header class="bar wrap"><a class="logo" href="{up}index.html" aria-label="Chilperic Foko Kuate, start page"><img src="{up}assets/marks/signature.svg?v={V}" alt="Chilperic" width="140" height="52" style="height:52px"></a><nav aria-label="Main">{nav}</nav></header>
<main id="main" class="sheet">{body.replace("{up}", up)}</main>
<footer class="foot"><div class="wrap"><span>Dr. Chilperic Armel Foko Kuate, Düsseldorf</span><a href="mailto:{EMAIL}">Email</a><a href="{GITHUB}">GitHub</a><a href="{ORCID}">ORCID</a><a href="{SCHOLAR}">Scholar</a><a href="{LINKEDIN}">LinkedIn</a></div></footer>
</body></html>
""", encoding="utf-8")


P = {
    "plant-logic": dict(ask="Which traits help a plant when water, nitrogen and cool air run short?", name="Plant Logic & Trait Design, since 2026",
        lead="A plant cannot buy nitrogen. It has only what its roots can reach. My current work follows water and nitrogen from the soil to the leaf through whole seasons, and asks which traits are worth having.",
        cap="Sketch, not data.", body="""
<h2>Three questions</h2>
<ul><li><b>Price or limit?</b> Does it matter whether a model charges the plant a price for nitrogen or gives it only what the roots find?</li>
<li><b>Does the choice last?</b> A plant chosen on some seasons is tested on seasons it has not seen.</li>
<li><b>Can evolution get there?</b> Is there a path of small, useful steps from a C₃ leaf to a C₄ leaf?</li></ul>
<h2>Try the first question</h2>
<p>Every dot is an imaginary plant. One rule charges a price for nitrogen. The other allows no more than the soil supplies. Do they pick the same plant?</p>
<div class="widget" id="pl"><canvas role="img" aria-label="Imaginary plants by nitrogen need and carbon gain, with the plant picked by each rule"></canvas><label><span>Price of nitrogen</span><input type="range" id="pl-p" min="0" max="1.5" step="0.02" value="0.4"><output></output></label><label><span>Nitrogen in the soil</span><input type="range" id="pl-s" min="0.6" max="3" step="0.05" value="1.4"><output></output></label><p id="pl-say" aria-live="polite"></p></div>
<p class="quiet small">These 120 plants are made up to show the idea. They are not results of the project.</p>
<h2>Where it stands</h2>
<p>So far these are results of models, not of plants. The next steps are field trials with different water and nitrogen, and measurements of gas exchange. Code and reports stay private until publication. If you would like to work with me, <a href="{up}index.html#contact">write to me</a>.</p>""", links="", tail='<script defer src="../assets/js/fokoplot-style.js?v=2"></script><script defer src="../assets/js/price-limit.js?v=2"></script>'),
    "leaf-model": dict(ask="When does a leaf profit from being C₄?", name="A leaf model for changing climates, 2022–2025",
        lead="A leaf that opens its pores gains carbon and loses water. The lost water cools it. So carbon, heat and water cannot be judged one by one. This model solves them together, for C₃ and C₄ leaves and those in between.",
        cap="Left and middle: sketches. Right: computed with the leaf model in FokoLab, default values.", body="""
<h2>What I did</h2>
<ul><li>Coupled the biochemistry of two cell types with leaf temperature and water supply.</li><li>Tested which traits matter most, with global sensitivity analysis across climates.</li><li>Searched for the best traits in each climate with evolutionary optimisation.</li></ul>
<h2>With whom</h2><p>Postdoctoral research at CEPLAS and Heinrich Heine University Düsseldorf, in the group of Martin J. Lercher. Yvonne Danisch contributed substantially to running, testing and analysing the model.</p>""",
        links=f'<a class="btn" href="{FOKO}run.html?m=leaf">Run a leaf</a><a class="btn line" href="{GITHUB}/photosynthesis-climate-adaptation-model">Research code</a>'),
    "fokolab": dict(ask="Can anyone question a model without installing anything?", name="FokoLab, software, since 2025",
        lead="FokoLab runs models of living systems in the browser. You draw what you expect, and the model answers. Then you change something and guess again. You can also write your own equations and compare them with your data.",
        cap="The map of FokoLab. Click it to walk in.", body="""
<h2>What it does</h2>
<ul><li>More than 50 models on plants, soil, metabolism, cells, populations, society and pure mathematics, each opened by one plain question.</li><li>Eight questions to guess first, with the reason behind each answer.</li><li>Shows twelve of the models in motion: water and carbon dioxide in a leaf pore, sugar burning, cells dividing, a switch between two states.</li><li>Finds steady states, shows what changes them, and ranks which values matter.</li><li>Takes your own table and tells you whether groups differ, which curve fits, and whether a value can be predicted.</li><li>Checks every run and says so when something is wrong.</li><li>Gives you a Python script that repeats the run.</li></ul>
<h2>How it is tested</h2><p>Results are compared with exact solutions, with theory and with a second, independent calculation. That shows that the arithmetic is right. Whether a model is right about nature is a different question, and only data can answer it.</p>""",
        links=f'<a class="btn" href="{FOKO}">Open FokoLab</a><a class="btn line" href="{GITHUB}/chilperic_ode_solver">Source code</a>'),
    "fatty-acid": dict(ask="How does the liver build fat, and what makes it stop?", name="Fatty-acid metabolism, PhD, 2019–2023",
        lead="Fatty acid synthase adds two carbons at a time until the chain is long enough to let go. My doctoral work asked how this enzyme chooses the length, and what sets the level of fat in the liver as a whole.",
        cap="Left and middle: sketches. Right: computed with the synthesis model of my thesis, in FokoLab. The numbers count carbons.", body="""
<h2>What I found</h2>
<ul><li>A kinetic model of the enzyme, fitted to measured production curves, reproduces which chain lengths come out.</li><li>A small model of liver metabolism has at most one steady state. My thesis gave conditions for two; a <a href="https://github.com/chilperic/fatty-acid-metabolism-bistability/blob/main/docs/ONE_STEADY_STATE.md">later check</a> showed that they cannot be met. A real switch would need another mechanism.</li><li>I collected and reviewed the enzyme measurements such models need. The review appeared in <i>Bioscience Reports</i>.</li></ul>
<h2>With whom</h2><p>Heinrich Heine University Düsseldorf, in the Marie Skłodowska-Curie network PoLiMeR. Supervised by Oliver Ebenhöh and Adélaïde Raguin, with Barbara M. Bakker.</p>""",
        links=f'<a class="btn" href="{FOKO}run.html?m=fatty-acid-synthesis">Run the enzyme</a><a class="btn line" href="{{up}}assets/research/phd_thesis_fatty_acid_metabolism.pdf">Read the thesis (PDF)</a><a class="btn line" href="{GITHUB}/fatty-acid-denovo-synthesis-model">Synthesis code</a><a class="btn line" href="{GITHUB}/fatty-acid-metabolism-bistability">Liver code</a>'),
    "tcell": dict(ask="How can you count the divisions of a cell you cannot see?", name="T-cell proliferation, MSc and fellowship, 2015–2019",
        lead="Label a T cell with a dye. At each division the daughters share it, so the glow halves. A histogram of brightness then shows how many cells are in each generation. The question is what that says about when cells divide and when they die.",
        cap="Left and middle: sketches; the brightness histogram is not measured. Right: computed with example rates. The numbers count divisions.", body="""
<h2>What I did</h2>
<ul><li>Compared two classic ideas: cells that wait a random time before dividing (Smith–Martin), and cells in which division and death race each other (Cyton).</li><li>Estimated their rates from simulated counts by least squares.</li><li>Later added chance: branching processes and master equations.</li></ul>
<h2>With whom</h2><p>African Institute for Mathematical Sciences in Ghana, then Cameroon and Rwanda, and the University of Yaoundé I. The work was supervised by Wilfred Ndifon and Gisèle Mophou.</p>""",
        links=f'<a class="btn" href="{FOKO}run.html?m=tcell-generations">Let cells divide</a><a class="btn line" href="{{up}}assets/research/tcell_proliferation_master_thesis.pdf">Read the thesis (PDF)</a><a class="btn line" href="{GITHUB}/tcell-proliferation-models">Research code</a>'),
}
ORDER = ["plant-logic", "leaf-model", "fatty-acid", "tcell", "fokolab"]
PAPERS = [
    ("Growth mechanics and the emergence of metabolic oscillations in growing cells", "https://www.biorxiv.org/content/10.1101/2025.06.24.661369v1", "Dourado, H., Foko Kuate, C. A., Liebermeister, W., Lercher, M. J. bioRxiv, 2025 (preprint)"),
    ("Kinetic data for modeling the dynamics of the enzymes involved in animal fatty acid synthesis", "https://doi.org/10.1042/BSR20222496", "Foko Kuate, C. A., Ebenhöh, O., Bakker, B. M., Raguin, A. Bioscience Reports, 2023"),
    ("Interrogating the effect of enzyme kinetics on metabolism using differentiable constraint-based models", "https://doi.org/10.1016/j.ymben.2022.09.002", "Wilken, S. E., Besançon, M., Kratochvíl, M., Foko Kuate, C. A., Trefois, C., Gu, W., Ebenhöh, O. Metabolic Engineering, 2022"),
]
papers = '<ul class="papers">' + "".join(f'<li><a href="{u}">{t}</a><span>{a}</span></li>' for t, u, a in PAPERS) + "</ul>"


def e(s):
    return s.replace("&", "&amp;")


def home():
    def stop(slug, size, what, found, guess=""):
        g = f'<a href="{FOKO}#{guess}">Guess first, then see</a>' if guess else ""
        return (f'<article class="stop"><div class="size">{size}<small>{what}</small></div><a class="pic" href="{{up}}projects/{slug}.html" tabindex="-1" aria-hidden="true">{ink.figure(slug)}</a>'
                f'<div><h3><a href="{{up}}projects/{slug}.html">{P[slug]["ask"]}</a></h3><p>{found}</p><p class="go"><a href="{{up}}projects/{slug}.html">Read more</a>{g}</p></div></article>')
    climb = "".join([
        stop("fatty-acid", "20 nanometres", "an enzyme", "One enzyme adds two carbons at a time and mostly lets go at sixteen. A second, smaller model asks where the liver around it settles.", "liver-lipids"),
        stop("tcell", "10 micrometres", "a cell", "Its dye halves at every division, so the glow keeps count. The harder part is to tell when cells divide and when they die, and that takes a model.", "tcell-generations"),
        stop("leaf-model", "10 centimetres", "a leaf", "It depends on the heat. In my model the ordinary C₃ leaf wins in the cold and the C₄ leaf wins once the air is warmer than about 15 °C.", "leaf"),
        stop("plant-logic", "1 metre", "a plant and its season", "This is what I work on now. A plant has only the nitrogen its roots can reach, and it must live with its choices for a whole season. The answer is still open."),
        stop("fokolab", "any size", "a tool for all of them", "Yes. In FokoLab you draw what you expect, and a model answers. It began as the tool I wanted for my own work."),
    ])
    ld = {"@context": "https://schema.org", "@type": "Person", "name": "Chilperic Armel Foko Kuate", "honorificPrefix": "Dr.", "jobTitle": TITLE, "url": "https://chilperic.github.io/",
          "image": "https://chilperic.github.io/assets/img/profile-chilperic.webp", "worksFor": {"@type": "Organization", "name": "Heinrich Heine University Düsseldorf"},
          "sameAs": [GITHUB, ORCID, SCHOLAR, LINKEDIN]}
    page("index.html", "Chilperic Foko Kuate · Computational scientist", "Mathematical models of living things, from one enzyme to a whole plant, and the software to question them.", f"""
<section class="wrap me"><div><h1>From one enzyme <mark>to a whole plant</mark><small>Dr. Chilperic Armel Foko Kuate, computational scientist in Düsseldorf</small></h1><p class="lead">I came to biology from mathematics. I take a question about something alive, turn it into a model that can be proved wrong, and then try to prove it wrong.</p><div class="btns"><a class="btn" href="cv.html">CV</a><a class="btn line" href="{FOKO}">FokoLab, my software</a></div></div><img src="assets/img/profile-chilperic.webp" alt="Portrait of Chilperic Foko Kuate" width="220" height="220"></section>
<section class="big" aria-label="My work in one picture">{scenes.home({k: f"projects/{k}.html" for k in ORDER})}{scenes.home({k: f"projects/{k}.html" for k in ORDER}, True)}</section>
<section class="wrap block" id="work"><h2>Five questions, from small to large</h2>{climb}</section>
<section class="wrap block" id="passions"><h2>What keeps me asking</h2><div class="three"><a href="passions.html#complex">{passions.flock()}<b>Complex systems</b></a><a href="passions.html#questions">{passions.table()}<b>Questions without an answer</b></a><a href="passions.html#sport">{passions.run()}<b>Sport</b></a></div></section>
<section class="wrap block" id="papers"><h2>Papers</h2>{papers}</section>
<section class="wrap block" id="contact"><h2>Contact</h2><p>For joint projects, research code or a question about a model:</p><ul class="reach"><li><a href="mailto:{EMAIL}"><b>{EMAIL}</b></a></li><li><a href="{LINKEDIN}">LinkedIn</a></li><li><a href="{GITHUB}">GitHub</a></li><li><a href="{ORCID}">ORCID</a></li><li><a href="{SCHOLAR}">Google Scholar</a></li></ul></section>
""", "", f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')


def beyond():
    """What moves the author besides the work. Photographs appear as soon as their files exist in assets/img."""
    def photo(name, alt):
        return f'<img class="photo" src="assets/img/{name}.webp?v={V}" alt="{alt}" loading="lazy">' if (ROOT / f"assets/img/{name}.webp").exists() else ""
    page("passions.html", "Passions · Chilperic Foko Kuate", "Complex systems, philosophy, the social sciences, pure mathematics and sport: what moves me besides my work.", f"""
<div class="wrap" style="padding-top:34px"><h1>What <mark>keeps me asking</mark></h1><p class="lead">I can live without an answer. I cannot live without a question.</p></div>
<section class="wrap block" id="complex"><div class="know"><div><h2>Complex systems</h2><p>This is my main interest: many parts that act on each other, until the whole does something that no part does alone. A cell is such a system. So is a plant, a swarm or a society.</p><p>Mathematics trains strict reasoning, and it opens a way into complexity. With both I can also take up philosophical questions. I like to do it by dialectic: take a thesis and its opposite, let them act on each other, and see what comes of it.</p><p class="btns"><a class="btn" href="{FOKO}run.html?m=dialectic">Let opposites act on each other</a></p></div><figure>{passions.flock()}</figure></div></section>
<section class="wrap block" id="questions"><div class="know"><div><h2>Questions without an answer</h2><p>What is true? Where do right and wrong come from? What does death do to the living? Is it nature or culture? What is it like to be somebody?</p><p>Philosophy, sociology, politics and anthropology have thought about them for a long time. Mathematics, physics, statistics, computer science and biology can help. I like to put them all at one table, where nobody sits at the head.</p><p class="btns"><a class="btn" href="{FOKO}questions.html">Sit down at the table</a><a class="btn line" href="{FOKO}think.html">Build a thought</a></p></div><figure>{passions.table()}</figure></div></section>
<section class="wrap block" id="know"><h2>What can a model know about itself?</h2><div class="know"><div><p>I think of myself as a Gödelian. Besides biology and pure mathematics, my passion is the philosophy of science, and above all reasoning about reasoning.</p><p>In September 1930 David Hilbert ended a speech in Königsberg with “We must know. We will know.” One day earlier, in the same city, Kurt Gödel had announced that no fixed set of consistent rules for arithmetic can prove every truth about numbers.</p><p>I need both. Hilbert is why I start a model. Gödel is why I ask what it leaves out. His theorem is about arithmetic, not about leaves or cells, but it taught me a habit: often the limits of a question interest me more than the question itself. Of every model, my own first, I ask:</p><ol><li><b><a href="{FOKO}run.html?m=forecast">What would prove it wrong?</a></b> A contradiction is information.</li><li><b><a href="{FOKO}run.html?m=rivals">Could another story draw the same curve?</a></b> A good fit does not choose.</li><li><b><a href="{FOKO}run.html?m=shadow">What survives when I simplify?</a></b> Some shadows keep the shape, others lose it for good.</li><li><b><a href="{FOKO}run.html?m=line">What can it not see?</a></b> No model can check from inside the assumptions it was built on.</li></ol><p class="btns"><a class="btn" href="{FOKO}models.html#limits">Visit the lab of limits</a></p><p class="small quiet">The mathematicians I return to most: Gödel, Cantor, Grothendieck, Hilbert and Cauchy.</p></div><figure>{scenes.mirror()}<figcaption>The drawing shows everything in the room, until it has to show itself.</figcaption><a href="{FOKO}run.html?m=line"><img src="assets/img/line-creature.svg" alt="A small creature on a line. A horseshoe from the plane passes through; on the line only two short pieces of it can be seen." width="320" height="180" loading="lazy" style="width:100%;height:auto;margin-top:26px"></a><figcaption>A creature that lives on a line sees two pieces. One level up, it is one horseshoe.</figcaption></figure></div></section>
<section class="wrap block" id="stop"><div class="know"><div><h2>Knowing when to stop</h2><p>I like to reason about reasoning. Is my model good? Is my way of testing it good? And who judges that? There is always one more level.</p><p>So I have to draw a border: this is my system, this is outside, and these ties I cut. I stop when one more step would no longer change the answer I need. Then I say where I stopped.</p><p class="btns"><a class="btn line" href="{FOKO}stop.html">Draw your own border</a></p></div><figure>{passions.border()}<figcaption>Everything hangs together. The red ties are the price of a border.</figcaption></figure></div></section>
<section class="wrap block" id="infinity"><div class="know"><figure>{passions.points()}</figure><div><h2>Mathematics for its own sake</h2><p>I began with pure mathematics, and it never left me. Cantor showed that some infinities are larger than others. Take the middle out of a line, again and again. In the end no piece of any length is left, and still there are as many points as on the whole line.</p><p class="btns"><a class="btn line" href="{FOKO}models.html#paradise">Visit Cantor’s paradise</a></p></div></div></section>
<section class="wrap block" id="sport"><div class="know"><div><h2>Sport</h2><p>I also like sport, and even there I end up with a model. Take running.</p><p>The faster you go, the sooner you have to stop. For hard efforts between about two minutes and half an hour, speed and time follow a simple curve, and one number in it is yours: the speed you could hold for a long time.</p></div><figure>{photo("running", "Running along the Rhine")}{passions.run()}<figcaption>The curve on the left is drawn from the critical speed model, with made-up values.</figcaption></figure></div></section>
""", "passions.html")


def picture(slug):
    """The graphical abstract of a project; FokoLab is told by its own map."""
    if slug == "fokolab":
        return f'<a href="{FOKO}"><img src="{{up}}assets/img/fokolab-map.webp?v={V}" width="2340" height="1350" alt="The map of FokoLab: a landscape with a tomato plant, cells, a mountain, a lake, a village and other places. Each place is a lab." style="display:block;width:100%;height:auto;border:1px solid var(--rule);border-radius:8px"></a>'
    return scenes.abstract(slug)


def projects():
    for n, s in enumerate(ORDER):
        p, q = P[s], ORDER[(n + 1) % len(ORDER)]
        btn = f'<p class="btns" style="margin-top:26px">{p["links"]}</p>' if p["links"] else ""
        page(f"projects/{s}.html", f"{p['ask']} · Chilperic Foko Kuate", p["lead"].split(". ")[0] + ".", f"""
<article class="wrap" style="padding-top:26px"><div class="project"><p class="small"><a href="{{up}}index.html#work">All work</a> <span class="quiet">{e(p["name"])}</span></p><h1>{p["ask"]}</h1><p class="lead">{p["lead"]}</p></div>
<figure class="figure">{picture(s)}<figcaption>{p["cap"]}</figcaption></figure><div class="project">{p["body"]}{btn}
<p class="nextp">Next question: <a href="{q}.html">{P[q]["ask"]}</a></p></div></article>{p.get("tail", "")}""", og=f"assets/og/{s}.png")


def cv():
    hhu = "Heinrich Heine University Düsseldorf"
    jobs = [("Since Oct 2026", "Research Associate", f"Computational Cell Biology, {hhu}", ["Model how crop traits, temperature and soil water together determine carbon gain over a season.", "Test which traits are worth choosing under limits on nitrogen, water and heat, on seasons that were not used for the choice."]),
            ("Nov 2025 – Sep 2026", "Independent research and software", "Düsseldorf", [f'Built <a href="{FOKO}">FokoLab</a>, which runs, analyses and fits models in the browser.', "Published the code of my earlier research as four packages with examples, tests and instructions.", f'Wrote a <a href="{FOKO}book.html">free book</a> on modelling and research software.']),
            ("Nov 2022 – Oct 2025", "Postdoctoral Researcher", f"CEPLAS and Computational Cell Biology, {hhu}", ["Developed a leaf model that couples carbon uptake, temperature, stomata and water supply for C₃ and C₄ plants.", "Used Sobol sensitivity analysis and evolutionary optimisation to find influential traits across climates.", "Led the C₄ plant project group. Supervised two MSc and two BSc projects."]),
            ("Aug 2019 – Aug 2022", "Marie Skłodowska-Curie Doctoral Researcher", f"PoLiMeR network, {hhu}", ["Analysed the steady states of a four-variable model of liver fat metabolism.", "Fitted a kinetic model of fatty-acid synthesis to three measured time courses.", "Published a first-author review of the enzyme data."]),
            ("Nov 2017 – Mar 2019", "Research Fellow", "African Institute for Mathematical Sciences, Cameroon and Rwanda", ["Modelled dividing and dying T cells with branching processes, delay equations and master equations.", "Taught applied mathematics, stochastic processes and scientific computing."])]
    edu = [("2019 – 2023", "PhD, Quantitative and Theoretical Biology", hhu, ["Models of fatty-acid synthesis and metabolism in the liver. Supervised by Oliver Ebenhöh and Adélaïde Raguin."]), ("2017 – 2019", "Master in Mathematics, modelling", "University of Yaoundé I, Cameroon", ["Thesis on models of cell populations. Grade: good (bien)."]),
           ("2015 – 2016", "MSc in Mathematical Sciences, with distinction", "AIMS Ghana and University of Cape Coast", ["Thesis on T-cell proliferation. Best student award."]), ("2009 – 2012", "Bachelor in Mathematics", "University of Douala, Cameroon", ["Analysis, algebra and geometry."])]
    row = lambda d, t, w, x: f"<li><time>{d}</time><div><b>{t}</b>{w}{f'<p>{x[0]}</p>' if len(x) == 1 else '<ul>' + ''.join(f'<li>{y}</li>' for y in x) + '</ul>'}</div></li>"
    F = f"{FOKO}site/cv/"
    ed = [("Standard, three pages", f"{F}industry_cv.pdf", f"{F}industry_cv_with_photo.pdf"), ("Academic, four pages", f"{F}academic_cv.pdf", f"{F}academic_cv_with_photo.pdf"), ("Deutsch, drei Seiten", f"{F}industry_cv_german.pdf", f"{F}industry_cv_german_with_photo.pdf")]
    page("cv.html", "CV · Chilperic Foko Kuate, computational scientist", "Curriculum vitae of Dr. Chilperic Armel Foko Kuate, computational scientist: research, education, methods and downloads in English and German.", f"""
<div class="wrap cvhead"><img src="assets/img/profile-chilperic.webp" alt="" width="104" height="104"><div><h1>Chilperic Armel Foko Kuate</h1><p class="lead" style="margin:4px 0 0">Computational scientist. Mathematical models of living systems.</p></div></div>
<section class="wrap block" style="padding-top:34px"><h2>Download</h2><table class="editions">{"".join(f'<tr><td><b>{n}</b></td><td><a href="{a}?v={V}">PDF</a></td><td><a href="{b}?v={V}">PDF with photo</a></td></tr>' for n, a, b in ed)}</table></section>
<section class="wrap block"><h2>Work</h2><ol class="path">{"".join(row(*j) for j in jobs)}</ol></section>
<section class="wrap block"><h2>Education</h2><ol class="path">{"".join(row(*j) for j in edu)}</ol></section>
<section class="wrap block"><h2>What I use</h2><div class="two"><p><b>Models.</b> Differential equations, stochastic and branching processes, enzyme kinetics, plant physiology</p><p><b>Dynamics.</b> Steady states, stability, bifurcation, bistability, stiff systems</p><p><b>Inference.</b> Likelihood, identifiability, sensitivity, uncertainty, model comparison</p><p><b>Optimisation.</b> Optimal control with CasADi and IPOPT, evolutionary search</p><p><b>Software.</b> Python, R, Julia, MATLAB, JavaScript; Git, Docker, automated tests, Linux, LaTeX</p><p><b>Languages.</b> French (native), English (proficient), German (B1)</p></div></section>
<section class="wrap block"><h2>Teaching and awards</h2><div class="two"><p><b>Teaching.</b> More than 200 hours at AIMS and Heinrich Heine University</p><p><b>Awards.</b> Best student and hackathon winner, AIMS Ghana, 2016</p><p><b>Fellowships.</b> Marie Skłodowska-Curie, 2019–2022; Post-AIMS bursary, 2017–2019</p><p><b>Service.</b> Representative of the early-career researchers in PoLiMeR</p></div></section>
<section class="wrap block"><h2>Papers</h2>{papers}</section>""", "cv.html")


def forward(path, to):
    (ROOT / path).write_text(f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Moved</title><link rel="canonical" href="https://chilperic.github.io/{to}"><meta http-equiv="refresh" content="1; url={to}">'
                             f'<script>location.replace("{to}")</script></head><body><p>This page has moved. <a href="{to}">Go to the new page</a>.</p></body></html>\n')


home()
beyond()
projects()
cv()
forward("work.html", "index.html#work")
forward("contact.html", "index.html#contact")
page("404.html", "Page not found", "This page does not exist.", '<div class="wrap" style="padding-top:60px"><h1>This page is not here</h1><p class="lead">It may have moved when the site was rebuilt.</p><a class="btn" href="/index.html">Start page</a></div>')
urls = "".join(f"<url><loc>https://chilperic.github.io/{u}</loc></url>" for u in ["", "passions.html", "cv.html"] + [f"projects/{s}.html" for s in ORDER] + ["chilperic_ode_solver/" + u for u in ("", "models.html", "questions.html", "sciences.html", "shore.html", "think.html", "stop.html", "data.html", "book.html", "about.html")])
(ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
print("built", len(ORDER) + 4, "pages, key", V)
