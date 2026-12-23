// Share images (1200 x 630) for the site and, if the path of the Fokosome repository is given, for Fokosome.
// Run from this repository with servers on 8960 (this site) and 8941 (Fokosome): node tools/share_images.js [../chilperic_ode_solver]
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  const card = async (url, pick, title, sub, out) => {
    await p.goto(url); await p.evaluate(([sel, t, s]) => {
      const pic = document.querySelector(sel).outerHTML;
      document.body.innerHTML = `<div style="width:1200px;height:630px;padding:44px 60px;box-sizing:border-box;border-left:0;display:flex;flex-direction:column;gap:18px"><div style="font:700 42px/1.05 var(--hand)">${t}</div><div style="font-size:24px;color:var(--soft)">${s}</div><div style="width:740px;margin:6px auto 0">${pic}</div></div>`;
    }, [pick, title, sub]); await p.waitForTimeout(400); await p.screenshot({ path: out });
  };
  const S = 'http://localhost:8960/', me = 'Chilperic Foko Kuate, computational scientist';
  await card(S + 'projects/leaf-model.html', '.figure .ink', 'From one enzyme to a whole plant', me, 'assets/og/site.png');
  for (const n of ['plant-logic', 'leaf-model', 'fatty-acid', 'tcell', 'fokolab']) { await p.goto(S + `projects/${n}.html`); const t = await p.textContent('h1'); await card(S + `projects/${n}.html`, '.figure .ink', t, me, `assets/og/${n}.png`); }
  if (process.argv[2]) await card(S + 'projects/fokolab.html', '.figure .ink', 'Draw your guess. Then ask the model.', 'Fokosome: models of living things, in your browser', process.argv[2] + '/app/card.png');
  await b.close();
})();
