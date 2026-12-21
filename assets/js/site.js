/* chilperic.github.io — behaviour shared by all pages.
   1. Hero: trajectories of the FokoLab predator–prey example, integrated live (RK4).
   2. "Try the model" widgets on project pages (FokoLab, fatty acids, T cells).
   3. Reveal-on-scroll and the active link of the in-page navigation.
   Everything respects prefers-reduced-motion and works without this file. */
(() => {
  "use strict";
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const dark = () => matchMedia("(prefers-color-scheme: dark)").matches;
  // Resolve a custom property (which may hold light-dark()) to a concrete colour that canvas understands.
  let scope = document.documentElement;
  const css = (n) => {
    const probe = document.createElement("span");
    probe.style.color = `var(${n})`; probe.style.display = "none";
    scope.appendChild(probe); const c = getComputedStyle(probe).color; probe.remove();
    return c;
  };
  document.documentElement.classList.add("js");

  // ---------- shared model: predator–prey with logistic prey ----------
  const rhs = (x, y, p) => [p.r * x * (1 - x / p.K) - p.a * x * y, p.b * p.a * x * y - p.m * y];
  function rk4(x, y, p, dt) {
    const k1 = rhs(x, y, p);
    const k2 = rhs(x + dt / 2 * k1[0], y + dt / 2 * k1[1], p);
    const k3 = rhs(x + dt / 2 * k2[0], y + dt / 2 * k2[1], p);
    const k4 = rhs(x + dt * k3[0], y + dt * k3[1], p);
    return [x + dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]), y + dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])];
  }
  function setupCanvas(cv) {
    const r = cv.getBoundingClientRect(), d = Math.min(devicePixelRatio || 1, 2);
    cv.width = Math.max(1, r.width * d); cv.height = Math.max(1, r.height * d);
    const g = cv.getContext("2d"); g.setTransform(d, 0, 0, d, 0, 0);
    return [g, r.width, r.height];
  }

  // ---------- 1. hero flow ----------
  const hero = document.querySelector("canvas.flow");
  if (hero) {
    const P = { r: 1, K: 10, a: 0.4, b: 0.5, m: 0.3 };
    const xs = P.m / (P.b * P.a), ys = P.r * (1 - xs / P.K) / P.a;
    const cols = ["#1c6672", "#c98e26", "#486b44", "#a85c35", "#725f95"];
    let g, W, H, parts = [], running = false, anchor;
    const map = (x, y) => [anchor[0] + (x - xs) * W / 8, anchor[1] - (y - ys) * H / 4];
    const spawn = () => ({ x: 0.3 + Math.random() * 8.5, y: 0.2 + Math.random() * 4.2, t: 0, c: cols[(Math.random() * cols.length) | 0] });
    function size() {
      [g, W, H] = setupCanvas(hero);
      const pic = document.querySelector(".portrait img");
      const hr = hero.getBoundingClientRect();
      if (pic && W > 700) { const pr = pic.getBoundingClientRect(); anchor = [pr.left - hr.left + pr.width / 2, pr.top - hr.top + pr.height / 2]; }
      else anchor = [W * .5, H * .3];
      parts = Array.from({ length: W > 700 ? 70 : 34 }, spawn);
    }
    function step(n) {
      g.lineWidth = 1.6; g.lineCap = "round";
      for (const p of parts) {
        for (let i = 0; i < n; i++) {
          const [a0, b0] = map(p.x, p.y);
          [p.x, p.y] = rk4(p.x, p.y, P, 0.035); p.t += 0.035;
          const [a1, b1] = map(p.x, p.y);
          g.strokeStyle = p.c; g.globalAlpha = dark() ? .55 : .42;
          g.beginPath(); g.moveTo(a0, b0); g.lineTo(a1, b1); g.stroke();
        }
        if (p.t > 70 || (Math.abs(p.x - xs) < .03 && Math.abs(p.y - ys) < .03)) Object.assign(p, spawn());
      }
      g.globalAlpha = 1;
    }
    function frame() {
      if (!running) return;
      g.globalCompositeOperation = "destination-out"; g.fillStyle = "rgba(0,0,0,.035)"; g.fillRect(0, 0, W, H);
      g.globalCompositeOperation = "source-over"; step(2);
      requestAnimationFrame(frame);
    }
    size();
    if (reduce) { for (let k = 0; k < 400; k++) step(1); }
    else {
      new IntersectionObserver(([e]) => { const was = running; running = e.isIntersecting && !document.hidden; if (running && !was) requestAnimationFrame(frame); }).observe(hero);
      document.addEventListener("visibilitychange", () => { if (document.hidden) running = false; else { running = true; requestAnimationFrame(frame); } });
    }
    let rt; addEventListener("resize", () => { clearTimeout(rt); rt = setTimeout(() => { size(); if (reduce) for (let k = 0; k < 400; k++) step(1); }, 200); });
  }

  // ---------- helpers for widgets ----------
  const fmt = (v, d = 2) => Number(v).toFixed(d);
  function axes(g, x0, y0, w, h, xl, yl) {
    g.strokeStyle = css("--muted"); g.lineWidth = 1; g.globalAlpha = .7;
    g.beginPath(); g.moveTo(x0, y0); g.lineTo(x0, y0 + h); g.lineTo(x0 + w, y0 + h); g.stroke(); g.globalAlpha = 1;
    g.fillStyle = css("--muted"); g.font = "12px Inter, system-ui, sans-serif";
    g.textAlign = "right"; g.fillText(xl, x0 + w, y0 + h + 18); g.textAlign = "left"; g.fillText(yl, x0 + 4, y0 - 8);
  }
  function bind(root, draw) {
    const inputs = root.querySelectorAll("input[type=range]");
    const paint = draw; draw = () => { scope = root; paint(); scope = document.documentElement; };
    const update = () => { inputs.forEach(i => { const o = root.querySelector(`output[for="${i.id}"]`); if (o) o.textContent = i.value; }); draw(); };
    inputs.forEach(i => i.addEventListener("input", update));
    let rt; addEventListener("resize", () => { clearTimeout(rt); rt = setTimeout(draw, 150); });
    matchMedia("(prefers-color-scheme: dark)").addEventListener("change", draw);
    update();
  }
  const val = (root, id) => parseFloat(root.querySelector("#" + id).value);

  // ---------- 2a. FokoLab: predator–prey explorer ----------
  const pp = document.querySelector('[data-widget="predator-prey"]');
  if (pp) {
    const cv = pp.querySelector("canvas"), out = pp.querySelector(".readout");
    bind(pp, () => {
      const P = { r: val(pp, "pp-r"), K: 10, a: val(pp, "pp-a"), b: 0.5, m: val(pp, "pp-m") };
      const [g, W, H] = setupCanvas(cv); g.clearRect(0, 0, W, H);
      const half = W > 560, pw = half ? W / 2 - 16 : W, ph = half ? H - 40 : H / 2 - 40;
      const X = 9, Y = 5;
      const P1 = (x, y) => [40 + x / X * (pw - 50), 20 + (1 - y / Y) * ph];
      axes(g, 40, 20, pw - 50, ph, "prey x", "predator y");
      const c = css("--c") || "#1c6672", cols = [c, "#c98e26", "#725f95"];
      const series = [];
      [1, 4, 8].forEach((x0, k) => {
        let x = x0, y = 1; g.strokeStyle = cols[k]; g.lineWidth = 2; g.beginPath(); g.moveTo(...P1(x, y));
        const s = [[0, x, y]];
        for (let i = 1; i <= 3000; i++) { [x, y] = rk4(x, y, P, .02); if (i % 4 === 0) g.lineTo(...P1(Math.min(x, X), Math.min(y, Y))); if (i % 20 === 0) s.push([i * .02, x, y]); }
        g.stroke(); series.push(s);
      });
      const xs = P.m / (P.b * P.a), ys = P.r * (1 - xs / P.K) / P.a;
      let verdict;
      if (ys <= 0) verdict = `No coexistence: the predator needs prey above x = ${fmt(xs)}, more than the prey's capacity K = 10, so it dies out.`;
      else {
        const tr = -P.r * xs / P.K, det = P.a * P.a * P.b * xs * ys, disc = tr * tr - 4 * det;
        const kind = disc < 0 ? "a stable focus (damped oscillations)" : "a stable node (no oscillations)";
        verdict = `Coexistence at x* = ${fmt(xs)}, y* = ${fmt(ys)}. Jacobian: trace ${fmt(tr)}, determinant ${fmt(det, 3)}, so the equilibrium is ${kind}.`;
        const [ex, ey] = P1(xs, ys); g.fillStyle = css("--paper"); g.strokeStyle = css("--ink"); g.lineWidth = 2;
        g.beginPath(); g.arc(ex, ey, 5, 0, 7); g.fill(); g.stroke();
      }
      // time series of run 2
      const ox = half ? W / 2 + 16 : 0, oy = half ? 20 : H / 2 + 20, tw = half ? W / 2 - 20 : W, th = ph;
      axes(g, ox + 40, oy, tw - 50, th, "time", "run 2");
      const s = series[1], T = 60, V = Math.max(9, ...s.map(q => Math.max(q[1], q[2])));
      [[1, "#3b6fd0", "prey"], [2, "#c0392b", "predator"]].forEach(([j, col, lab], k) => {
        g.strokeStyle = col; g.lineWidth = 2; g.beginPath();
        s.forEach((q, i) => { const px = ox + 40 + q[0] / T * (tw - 50), py = oy + (1 - q[j] / V) * th; i ? g.lineTo(px, py) : g.moveTo(px, py); });
        g.stroke(); g.fillStyle = col; g.font = "600 12px Inter, system-ui, sans-serif"; g.textAlign = "right"; g.fillText(lab, ox + tw - 10, oy + 14 + k * 16);
      });
      out.textContent = verdict;
    });
  }

  // ---------- 2b. Fatty acids: hysteresis in the fold normal form ----------
  const hy = document.querySelector('[data-widget="hysteresis"]');
  if (hy) {
    const cv = hy.querySelector("canvas"), out = hy.querySelector(".readout");
    let x = -1.1; const trail = [];
    bind(hy, () => {
      const u = val(hy, "hy-u");
      for (let i = 0; i < 4000; i++) x += 0.01 * (u + x - x * x * x);   // relax to the branch the state is on
      trail.push([u, x]); if (trail.length > 400) trail.shift();
      const [g, W, H] = setupCanvas(cv); g.clearRect(0, 0, W, H);
      const x0 = 46, y0 = 20, w = W - 70, h = H - 60;
      const M = (uu, xx) => [x0 + (uu + 1) / 2 * w, y0 + (1 - (xx + 1.4) / 2.8) * h];
      axes(g, x0, y0, w, h, "input u (acetyl-CoA supply, schematic)", "state x (synthesis)");
      const kc = 1 / Math.sqrt(3);
      [[-1.32, -kc, false], [-kc, kc, true], [kc, 1.32, false]].forEach(([a, b, dashed]) => {
        g.setLineDash(dashed ? [6, 6] : []); g.strokeStyle = css("--c"); g.globalAlpha = dashed ? .45 : 1; g.lineWidth = 3; g.beginPath();
        for (let i = 0; i <= 80; i++) { const xx = a + (b - a) * i / 80, uu = xx * xx * xx - xx; const [p, q] = M(uu, xx); i ? g.lineTo(p, q) : g.moveTo(p, q); }
        g.stroke(); g.globalAlpha = 1;
      });
      g.setLineDash([]);
      g.strokeStyle = "#c0392b"; g.globalAlpha = .5; g.lineWidth = 1.5; g.beginPath();
      trail.forEach(([uu, xx], i) => { const [p, q] = M(uu, xx); i ? g.lineTo(p, q) : g.moveTo(p, q); }); g.stroke(); g.globalAlpha = 1;
      const [p, q] = M(u, x); g.fillStyle = "#c0392b"; g.beginPath(); g.arc(p, q, 7, 0, 7); g.fill();
      const uc = 2 / (3 * Math.sqrt(3));
      const both = Math.abs(u) < uc;
      out.textContent = `${x > 0 ? "High" : "Low"} synthesis. ` + (both
        ? `Between u = −${fmt(uc)} and +${fmt(uc)} both states are stable, so the state depends on where it came from.`
        : `Only one state exists at this input.`);
    });
  }

  // ---------- 2c. T cells: dye dilution under constant division and death rates ----------
  const tc = document.querySelector('[data-widget="dye"]');
  if (tc) {
    const cv = tc.querySelector("canvas"), out = tc.querySelector(".readout");
    bind(tc, () => {
      const lam = val(tc, "tc-l"), mu = val(tc, "tc-m"), t = val(tc, "tc-t"), G = 12;
      // Linear birth–death with generation tracking: N_g(t) = N0 (2 lam t)^g / g! e^{-(lam+mu)t};
      // the last bin pools generations G and above so that the total is exact, e^{(lam-mu)t}.
      const N = []; let fact = 1;
      for (let gg = 0; gg < G; gg++) { if (gg) fact *= gg; N.push(Math.pow(2 * lam * t, gg) / fact * Math.exp(-(lam + mu) * t)); }
      const tot = Math.exp((lam - mu) * t);
      N.push(Math.max(0, tot - N.reduce((a, b) => a + b, 0)));
      const [g, W, H] = setupCanvas(cv); g.clearRect(0, 0, W, H);
      const x0 = 40, y0 = 20, w = W - 60, h = H - 84;
      axes(g, x0, y0, w, h, "dye per cell (log scale) →", "cells");
      const dens = (z) => N.reduce((s, n, gg) => s + n * Math.exp(-0.5 * ((z - (G - gg)) / 0.28) ** 2), 0);
      let vmax = 0; const zs = []; for (let i = 0; i <= 400; i++) { const z = -0.8 + (G + 1.6) * i / 400, v = dens(z); zs.push([z, v]); vmax = Math.max(vmax, v); }
      g.beginPath(); g.moveTo(x0, y0 + h);
      zs.forEach(([z, v]) => g.lineTo(x0 + (z + .8) / (G + 1.6) * w, y0 + h - v / vmax * (h - 6)));
      g.lineTo(x0 + w, y0 + h); g.closePath(); g.fillStyle = css("--c-soft"); g.fill(); g.strokeStyle = css("--c"); g.lineWidth = 2; g.stroke();
      g.fillStyle = css("--muted"); g.font = "11px Inter, system-ui, sans-serif"; g.textAlign = "center";
      for (let gg = 0; gg <= G; gg++) g.fillText(gg === G ? G + "+" : String(gg), x0 + ((G - gg) + .8) / (G + 1.6) * w, y0 + h + 32);
      g.textAlign = "left"; g.fillText("generation", x0, y0 + h + 32 + 14);
      out.textContent = `After ${t} days: ${fmt(tot, 2)} live cells per starting cell (e^{(λ − μ)t}); ` +
        `mean generation of live cells 2λt = ${fmt(2 * lam * t, 1)}.`;
    });
  }

  // ---------- 3. reveal and in-page navigation ----------
  if (!reduce && "IntersectionObserver" in window) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { rootMargin: "0px 0px -8% 0px" });
    document.querySelectorAll(".reveal").forEach(el => io.observe(el));
  } else document.querySelectorAll(".reveal").forEach(el => el.classList.add("in"));

  const links = [...document.querySelectorAll(".toc a")];
  if (links.length) {
    const map = new Map(links.map(a => [a.getAttribute("href").slice(1), a]));
    const io2 = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { links.forEach(l => l.classList.remove("on")); const a = map.get(e.target.id); if (a) a.classList.add("on"); } }), { rootMargin: "-140px 0px -60% 0px" });
    map.forEach((a, id) => { const el = document.getElementById(id); if (el) io2.observe(el); });
  }
})();
