// Share images (1200 x 630) for the site and, if the path of the FokoLab repository is given, for FokoLab.
// Run from this repository with servers on 8942 (this site) and 8941 (FokoLab): node tools/share_images.js [../chilperic_ode_solver]
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 }, reducedMotion: 'reduce' });
  const card = async (url, pick, title, sub, out) => {
    await p.goto(url); await p.evaluate(([sel, t, s]) => {
      const pic = document.querySelector(sel).outerHTML;
      document.body.innerHTML = `<div style="width:1200px;height:630px;padding:44px 60px;box-sizing:border-box;border-left:0;display:flex;flex-direction:column;gap:18px"><div style="font:700 42px/1.05 var(--hand)">${t}</div><div style="font-size:24px;color:var(--soft)">${s}</div><div style="width:740px;margin:6px auto 0">${pic}</div></div>`;
    }, [pick, title, sub]); await p.waitForTimeout(400); await p.screenshot({ path: out });
  };
  const S = 'http://localhost:8942/', me = 'Chilperic Foko Kuate, computational scientist';
  /* a picture that fills the card, for the two start pages */
  const full = async (url, pick, box, out) => {
    await p.goto(url); await p.evaluate(([sel, view]) => {
      const s = document.querySelector(sel).cloneNode(true); s.setAttribute('viewBox', view); s.querySelectorAll('.runner').forEach((n) => n.remove()); document.body.replaceChildren(s);
      document.body.style.cssText = 'margin:0;background:#fcfdfe'; s.style.cssText = 'width:1200px;height:630px;display:block';
    }, [pick, box]); await p.waitForTimeout(500); await p.screenshot({ path: out });
  };
  await full(S, 'svg.scene.broad', '0 -52 1500 788', 'assets/og/site.png');
  for (const n of ['plant-logic', 'leaf-model', 'fatty-acid', 'tcell', 'fokolab']) { await p.goto(S + `projects/${n}.html`); const t = await p.textContent('h1'); await card(S + `projects/${n}.html`, '.figure .ink, .figure img', t, me, `assets/og/${n}.png`); }
  if (process.argv[2]) await full('http://localhost:8941/index.html', '#map', '-116 0 2572 1350', process.argv[2] + '/app/card.png');
  await b.close();
})();
