/* flow.js — live phase-space backgrounds, shared by chilperic.github.io, FokoLab and the
   Plant Logic guide. Any <canvas class="flow" data-system="NAME"> gets trajectories of
   that dynamical system, integrated with fourth-order Runge–Kutta in the browser.
   Optional: data-anchor="CSS selector" centres the attractor on an element;
   data-scale="1.2" zooms; data-palette="green|gold|teal|rust|violet|mixed|light".
   Static (pre-drawn) for readers who prefer reduced motion; paused when off screen. */
(() => {
  "use strict";
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const SYS = {
    // predator–prey with logistic prey: a stable focus (FokoLab example)
    pp: { f: (x, y) => [x * (1 - x / 10) - .4 * x * y, .2 * x * y - .3 * y], c: [1.5, 2.125], span: [11, 5.2], box: [[.3, 8.8], [.2, 4.4]], dt: .035, name: "predator–prey model (stable focus)" },
    // Stuart–Landau normal form of a Hopf bifurcation: a circular limit cycle
    hopf: { f: (x, y) => { const r = x * x + y * y; return [x - 1.3 * y - x * r, 1.3 * x + y - y * r]; }, c: [0, 0], span: [5.4, 3.2], box: [[-2.6, 2.6], [-1.6, 1.6]], dt: .02, name: "Hopf normal form (circular limit cycle)" },
    // Van der Pol relaxation oscillator
    vdp: { f: (x, y) => [y, 1.6 * (1 - x * x) * y - x], c: [0, 0], span: [7.5, 11], box: [[-3.5, 3.5], [-5, 5]], dt: .012, name: "Van der Pol oscillator (relaxation limit cycle)" },
    // FitzHugh–Nagumo excitable cell
    fhn: { f: (v, w) => [v - v * v * v / 3 - w + .5, .08 * (v + .7 - .8 * w)], c: [0, .57], span: [6, 3.6], box: [[-2.6, 2.6], [-.9, 2.4]], dt: .05, name: "FitzHugh–Nagumo model (oscillating excitable cell)" },
    // Sel'kov model of glycolytic oscillations
    selkov: { f: (x, y) => [-x + .08 * y + x * x * y, .6 - .08 * y - x * x * y], c: [.9, 1.35], span: [3.4, 3.2], box: [[0, 3], [0, 3]], dt: .03, name: "Sel'kov glycolysis model (metabolic limit cycle)" },
    // Brusselator chemical oscillator
    bruss: { f: (x, y) => [1 - 4 * x + x * x * y, 3 * x - x * x * y], c: [2.05, 2.8], span: [5.2, 5.6], box: [[0, 4.5], [0, 5.5]], dt: .02, name: "Brusselator (chemical limit cycle)" },
    // damped double well: two attractors, a bistable switch
    bistable: { f: (x, y) => [y, x - x * x * x - .28 * y], c: [0, 0], span: [4.4, 3.4], box: [[-2.1, 2.1], [-1.6, 1.6]], dt: .03, name: "double-well system (two stable states)" },
    // Lorenz attractor seen in the x–z plane (third coordinate integrated alongside)
    lorenz: { f3: (x, y, z) => [10 * (y - x), x * (28 - z) - y, x * y - 8 / 3 * z], c: [0, 25], span: [60, 56], dt: .006, name: "Lorenz system (chaotic attractor)" },
  };
  const PAL = {
    mixed: ["#1c6672", "#c98e26", "#486b44", "#a85c35", "#725f95"],
    green: ["#486b44", "#6f8f5c", "#0e3f33", "#c98e26"],
    gold: ["#e0b257", "#c98e26", "#f2d48f", "#a6d49a"],
    teal: ["#1c6672", "#4a9be0", "#7cc8cc", "#c98e26"],
    rust: ["#a85c35", "#d98b5f", "#725f95", "#c98e26"],
    violet: ["#725f95", "#9d8cc4", "#4a9be0", "#c98e26"],
    light: ["#ffffff", "#e0b257", "#a6d49a", "#7cc8cc"],
  };
  function rk(sys, s, dt) {
    if (sys.f3) {
      const F = (p) => sys.f3(p[0], p[1], p[2]), add = (p, k, h) => p.map((v, i) => v + h * k[i]);
      const k1 = F(s), k2 = F(add(s, k1, dt / 2)), k3 = F(add(s, k2, dt / 2)), k4 = F(add(s, k3, dt));
      return s.map((v, i) => v + dt / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]));
    }
    const f = sys.f, [x, y] = s;
    const k1 = f(x, y), k2 = f(x + dt / 2 * k1[0], y + dt / 2 * k1[1]), k3 = f(x + dt / 2 * k2[0], y + dt / 2 * k2[1]), k4 = f(x + dt * k3[0], y + dt * k3[1]);
    return [x + dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]), y + dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])];
  }
  function start(cv) {
    const sys = SYS[cv.dataset.system || "pp"]; if (!sys) return;
    const pal = PAL[cv.dataset.palette || "mixed"] || PAL.mixed;
    const zoom = parseFloat(cv.dataset.scale || "1");
    const note = cv.parentElement.querySelector(".flow-note");
    if (note && !note.textContent.trim()) note.textContent = `Background: ${sys.name}, computed live in your browser`;
    let g, W, H, anchor, parts = [], running = false;
    const proj = (s) => sys.f3 ? [s[0], s[2]] : s;
    const map = (s) => { const [x, y] = proj(s); return [anchor[0] + (x - sys.c[0]) * W / sys.span[0] * zoom, anchor[1] - (y - sys.c[1]) * H / sys.span[1] * zoom]; };
    const spawn = () => {
      let s;
      if (sys.f3) s = [Math.random() * 30 - 15, Math.random() * 30 - 15, Math.random() * 40 + 5];
      else s = [sys.box[0][0] + Math.random() * (sys.box[0][1] - sys.box[0][0]), sys.box[1][0] + Math.random() * (sys.box[1][1] - sys.box[1][0])];
      return { s, t: 0, life: (sys.f3 ? 30 : 12) + Math.random() * (sys.f3 ? 40 : 28), c: pal[(Math.random() * pal.length) | 0] };
    };
    function size() {
      const r = cv.getBoundingClientRect(), d = Math.min(devicePixelRatio || 1, 2);
      W = r.width; H = r.height; cv.width = Math.max(1, W * d); cv.height = Math.max(1, H * d);
      g = cv.getContext("2d"); g.setTransform(d, 0, 0, d, 0, 0);
      const a = cv.dataset.anchor && document.querySelector(cv.dataset.anchor);
      if (a && W > 700) { const ar = a.getBoundingClientRect(); anchor = [ar.left - r.left + ar.width / 2, ar.top - r.top + ar.height / 2]; }
      else anchor = [W * (parseFloat(cv.dataset.x || ".72")), H * (parseFloat(cv.dataset.y || ".5"))];
      parts = Array.from({ length: Math.round((W > 700 ? 64 : 30) * parseFloat(cv.dataset.density || "1")) }, spawn);
    }
    const alpha = parseFloat(cv.dataset.alpha || ".42");
    function step(n) {
      g.lineWidth = 1.5; g.lineCap = "round"; g.globalAlpha = alpha;
      for (const p of parts) {
        for (let i = 0; i < n; i++) {
          const a0 = map(p.s); p.s = rk(sys, p.s, sys.dt); p.t += sys.dt; const a1 = map(p.s);
          if (!isFinite(a1[0])) { Object.assign(p, spawn()); break; }
          g.strokeStyle = p.c; g.beginPath(); g.moveTo(a0[0], a0[1]); g.lineTo(a1[0], a1[1]); g.stroke();
        }
        if (p.t > p.life) Object.assign(p, spawn());
      }
      g.globalAlpha = 1;
    }
    function frame() {
      if (!running) return;
      g.globalCompositeOperation = "destination-out"; g.fillStyle = "rgba(0,0,0,.03)"; g.fillRect(0, 0, W, H);
      g.globalCompositeOperation = "source-over"; step(sys.f3 ? 4 : 2); requestAnimationFrame(frame);
    }
    const still = () => { for (let k = 0; k < (sys.f3 ? 900 : 450); k++) step(1); };
    size();
    if (reduce) still();
    else {
      new IntersectionObserver(([e]) => { const was = running; running = e.isIntersecting && !document.hidden; if (running && !was) requestAnimationFrame(frame); }).observe(cv);
      document.addEventListener("visibilitychange", () => { if (document.hidden) running = false; });
    }
    let rt; addEventListener("resize", () => { clearTimeout(rt); rt = setTimeout(() => { size(); if (reduce) still(); }, 200); });
  }
  const go = () => document.querySelectorAll("canvas.flow").forEach(start);
  document.readyState === "loading" ? document.addEventListener("DOMContentLoaded", go) : go();
})();
