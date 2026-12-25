/* The six inquiries on passions.html: numbers first (also used by tools/test_reason.js), then pictures, then the steps. */
(function (root) {
  'use strict';
  const range = (n, f) => Array.from({ length: n }, (_, i) => f(i));

  /* ── numbers ── */
  /* the marks that a cut leaves on the line, at depth d below the first cut; the horseshoe has radii 1 and 0.55, the discs radius 0.225 */
  function horseshoe(d) { if (d >= 1) return []; const o = Math.sqrt(1 - d * d); if (d >= 0.55) return [[-o, o]]; const i = Math.sqrt(0.55 ** 2 - d * d); return [[-o, -i], [i, o]]; }
  function discs(d) { if (d >= 0.225) return []; const r = Math.sqrt(0.225 ** 2 - d * d); return [[-0.775 - r, -0.775 + r], [0.775 - r, 0.775 + r]]; }
  /* half the width of the mark at time t, when a body of half-height `tall` and half-width 1 passes at the given speed */
  const mark = (tall, speed, t) => Math.sqrt(Math.max(0, 1 - ((tall - speed * t) / tall) ** 2));
  /* mean numbers when each cell divides at rate b and dies at rate d per day */
  const cells = (b, d, t) => { const n = 100 * Math.exp((b - d) * t); return { count: n, never: 100 * Math.exp(-(b + d) * t), died: b === d ? 100 * d * t : d * (n - 100) / (b - d) }; };
  function solve(f, x, T, n) { const h = T / n, out = [x], go = (k, s) => x.map((v, i) => v + s * k[i]); for (let i = 0; i < n; i += 1) { const p = f(x), q = f(go(p, h / 2)), r = f(go(q, h / 2)), s = f(go(r, h)); x = x.map((v, j) => v + h * (p[j] + 2 * q[j] + 2 * r[j] + s[j]) / 6); out.push(x); } return out; }
  /* two opposites: the first calls up the second, the second pushes the first back; the equations of FokoLab's Dialectic */
  const opposites = (feed, force, slow, T, n) => solve(([v, w]) => [-v + Math.tanh(feed * v - force * w), (-w + Math.tanh(feed * w + force * v)) / slow], [0.3, -0.1], T, n);
  /* two genes that switch each other off (Gardner, Cantor and Collins 2000), strength 4, steepness 2 */
  const genes = (push, T, n) => solve(([u, v]) => [4 / (1 + v * v) - u, 4 / (1 + u * u) - v], [1.38 + push, 1.38 - push], T, n);
  /* 24 hours of water for four fields; every stretch of the channel loses a fifth */
  const ARRIVES = [1, 0.8, 0.64, 0.512];
  function water(plan) { const each = 24 / ARRIVES.reduce((s, a) => s + 1 / a, 0), hours = plan === 'hours' ? [6, 6, 6, 6] : plan === 'water' ? ARRIVES.map((a) => each / a) : [24, 0, 0, 0]; return hours.map((h, i) => ({ hours: h, water: h * ARRIVES[i] })); }
  /* sowing: a dry spell (chance p) costs 50 of 100, not sowing now costs 25; a forecast is right 8 times in 10 */
  const best = (p) => Math.min(50 * p, 25);
  function forecast(p) { const dry = 0.8 * p + 0.2 * (1 - p), a = 0.8 * p / dry, b = 0.2 * p / (1 - dry); return { ifDry: a, ifRain: b, loss: dry * best(a) + (1 - dry) * best(b), worth: best(p) - dry * best(a) - (1 - dry) * best(b) }; }
  /* running 3000 m with critical speed 4.2 m/s and a reserve of 220 m. The speed above the critical one falls (u > 0) or rises (u < 0) in a straight line; the reserve is empty at the finish */
  const RUN = { far: 3000, cs: 4.2, reserve: 220 }; RUN.time = (RUN.far - RUN.reserve) / RUN.cs;
  const pace = (u, t) => { const T = RUN.time, e = RUN.reserve / T; return { speed: RUN.cs + e * (1 + u * (1 - 2 * t / T)), left: RUN.reserve - e * (t + u * (t - t * t / T)) }; };
  const flip = (grid) => grid.map((row, i) => 1 - row[i]);
  const api = { horseshoe, discs, mark, cells, opposites, genes, water, best, forecast, RUN, pace, flip };
  if (typeof module !== 'undefined' && module.exports) { module.exports = api; return; }
  root.Reason = api;

  /* ── pictures ── */
  const INK = '#192c3a', SOFT = '#51626f', GRID = '#dfe7ee', BLUE = '#005a9d', RED = '#b13e06', TEAL = '#1f7a6d', PALE = '#e4eef7', YEL = '#ffef9f';
  const seg = (a, b, c, d, col, w = 3, more = '') => `<line x1="${a}" y1="${b}" x2="${c}" y2="${d}" stroke="${col}" stroke-width="${w}" stroke-linecap="round" ${more}/>`;
  const word = (x, y, t, s = 25, col = INK, at = 'middle') => `<text x="${x}" y="${y}" font-family="Caveat,cursive" font-weight="700" font-size="${s}" fill="${col}" text-anchor="${at}">${t}</text>`;
  const svg = (h, label, body) => `<svg viewBox="0 0 560 ${h}" role="img" aria-label="${label}">${body}</svg>`;
  const curve = (pts, col, w = 4) => `<path d="M${pts.map(([x, y]) => `${x.toFixed(1)} ${y.toFixed(1)}`).join('L')}" fill="none" stroke="${col}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
  const axes = (h, below, beside) => seg(44, 14, 44, h - 40, SOFT, 2) + seg(44, h - 40, 546, h - 40, SOFT, 2) + word(295, h - 10, below, 24, SOFT) + `<g transform="translate(26 ${(h - 26) / 2}) rotate(-90)">${word(0, 0, beside, 24, SOFT)}</g>`;
  const bar = (x, y, w, h, col) => `<rect x="${x}" y="${y}" width="${Math.max(0, w)}" height="${Math.max(0, h)}" rx="4" fill="${col}"/>`;

  const PICS = {
    marks: { draw: () => svg(170, 'A line. A small creature sits on it and sees two separate red marks.', seg(20, 100, 540, 100, INK, 3) + `<circle cx="66" cy="88" r="13" fill="${TEAL}"/><circle cx="71" cy="85" r="4" fill="#fff"/><circle cx="72" cy="85" r="2" fill="${INK}"/>` + word(66, 140, 'me', 26, TEAL) + seg(226, 100, 292, 100, RED, 12) + seg(400, 100, 466, 100, RED, 12) + word(346, 60, '?', 44, RED)) },
    worlds: {
      slide: ['Cut lower', 0, 0.9, 0.05, 0],
      draw: (d) => {
        const s = 100, y0 = 92, one = (cx, shape, cut, name) => { const marks = cut(d); return shape(cx) + seg(cx - 125, y0 + d * s, cx + 125, y0 + d * s, INK, 2.5) + marks.map(([a, b]) => seg(cx + a * s, y0 + d * s, cx + b * s, y0 + d * s, RED, 10, 'style="stroke-linecap:butt"')).join('') + word(cx, 236, name, 26, SOFT) + word(cx, 266, marks.length === 2 ? 'two marks' : marks.length === 1 ? 'one mark' : 'nothing', 27, RED); };
        return svg(278, `Two worlds cut by the same line. The horseshoe leaves ${horseshoe(d).length} marks, the two discs leave ${discs(d).length}.`,
          one(140, (c) => `<path d="M${c - 100} 34V${y0}A100 100 0 0 0 ${c + 100} ${y0}V34H${c + 55}V${y0}A55 55 0 0 1 ${c - 55} ${y0}V34Z" fill="${PALE}" stroke="${BLUE}" stroke-width="2.5"/>`, horseshoe, 'one horseshoe')
          + one(420, (c) => [-77.5, 77.5].map((x) => `<circle cx="${c + x}" cy="${y0}" r="22.5" fill="${PALE}" stroke="${BLUE}" stroke-width="2.5"/>`).join(''), discs, 'two discs'));
      },
      read: (d) => (d < 0.225 ? 'Both worlds still show two marks.' : d < 0.55 ? 'In one world the marks are gone. In the other they are still there.' : 'In one world the two marks have become one.'),
    },
    diary: {
      slide: ['Time', 0, 4, 0.05, 1],
      draw: (t) => {
        const s = 52, y0 = 150, one = (cx, tall, speed, name) => { const w = mark(tall, speed, t) * s, cy = y0 - (tall - speed * t) * s; return `<ellipse cx="${cx}" cy="${cy}" rx="${s}" ry="${tall * s}" fill="${PALE}" stroke="${BLUE}" stroke-width="2.5"/>` + seg(cx - 105, y0, cx + 105, y0, INK, 2.5) + (w > 0.5 ? seg(cx - w, y0, cx + w, y0, RED, 9, 'style="stroke-linecap:butt"') : '') + word(cx, 330, name, 26, SOFT); };
        return svg(346, 'A round body passes slowly and a tall one passes fast. The marks on the line are always equally wide.', one(140, 1, 0.5, 'round and slow') + one(420, 1.5, 0.75, 'tall and fast'));
      },
      read: (t) => `Width of the mark: ${(2 * mark(1, 0.5, t)).toFixed(2)} on the left, ${(2 * mark(1.5, 0.75, t)).toFixed(2)} on the right.`,
    },
    cells: {
      modes: [['count', 'Count on day 5'], ['later', 'Count again on day 10'], ['never', 'Count cells that never divided'], ['died', 'Count the dead']],
      draw: (_, m) => {
        const v = [[0.3, 0.2], [0.5, 0.4]].map(([b, d]) => (m === 'later' ? cells(b, d, 10).count : cells(b, d, 5)[m])), top = Math.max(...v), f = (x) => (x < 20 ? x.toFixed(1) : Math.round(x));
        return svg(180, `First dish: ${f(v[0])}. Second dish: ${f(v[1])}.`, v.map((x, i) => word(20, 58 + 78 * i, ['dish A', 'dish B'][i], 28, [BLUE, RED][i], 'start') + bar(110, 32 + 78 * i, 350 * x / top, 38, [BLUE, RED][i]) + word(122 + 350 * x / top, 60 + 78 * i, f(x), 30, INK, 'start')).join(''));
      },
      read: (_, m) => (m === 'count' ? 'The same number.' : m === 'later' ? 'The same number again. It will always be the same.' : m === 'never' ? 'Different. In dish B almost every cell has divided or died.' : 'Different. Dish B paid for the same result with twice as many deaths.') + ' Computed means. Per day, cells in A divide at rate 0.3 and die at 0.2; in B 0.5 and 0.4.',
    },
    swing: {
      slide: ['How long you look', 40, 600, 10, 40],
      draw: (T) => { const n = Math.min(3600, T * 12), run = opposites(1, 1.4, 1, T, n); return svg(260, `The two curves followed for ${T} units of time. The longer you look, the smaller the swing.`, axes(260, `time, from 0 to ${T}`, 'how much') + [0, 1].map((k) => curve(run.map((s, i) => [46 + 498 * i / n, 117 - 300 * s[k]]), [BLUE, RED][k], T > 150 ? 1.6 : 3.4)).join('')); },
      read: (T) => (T < 100 ? 'My check stopped here. It saw curves that turn.' : T < 300 ? 'The swing gets smaller.' : 'Smaller and smaller. They end in the middle.'),
    },
    switch: {
      slide: ['A small push at the start', -0.3, 0.3, 0.05, 0.05],
      draw: (d) => { const run = genes(d, 30, 300); return svg(260, 'Two genes that switch each other off. A small push decides which one ends high.', axes(260, 'time', 'how active') + [1, 0].map((k) => curve(run.map((s, i) => [46 + 440 * i / 300, 212 - 48 * s[k]]), [BLUE, RED][k])).join('') + (Math.abs(d) < 1e-9 ? word(496, 212 - 48 * run[300][0] - 10, 'both', 25, INK, 'start') : [0, 1].map((k) => word(494, 220 - 48 * run[300][k] - (run[300][k] < 1 ? 6 : 0), `gene ${k + 1}`, 24, [BLUE, RED][k], 'start')).join(''))); },
      read: (d) => (Math.abs(d) < 1e-9 ? 'Exactly in the middle neither wins. The smallest push would end this.' : `Gene ${d > 0 ? 1 : 2} started a little ahead. It stays on, and the other stays off.`),
    },
    water: {
      modes: [['hours', 'Equal hours'], ['water', 'Equal water'], ['most', 'Most water in total']],
      draw: (_, m) => { const w = water(m), top = m === 'most' ? 24 : 8.5; return svg(250, w.map((f, i) => `Field ${i + 1}: ${f.hours.toFixed(1)} hours, ${f.water.toFixed(1)} parts of water.`).join(' '), seg(20, 196, 540, 196, SOFT, 2) + w.map((f, i) => { const x = 34 + 132 * i, a = 150 * f.hours / top, b = 150 * f.water / top; return bar(x, 196 - a, 38, a, '#c5ccd3') + bar(x + 44, 196 - b, 38, b, BLUE) + word(x + 19, 188 - a, f.hours.toFixed(1), 23, SOFT) + word(x + 63, 188 - b, f.water.toFixed(1), 23, BLUE) + word(x + 41, 228, `field ${i + 1}`, 25); }).join('')); },
      read: (_, m) => { const w = water(m), sum = w.reduce((s, f) => s + f.water, 0).toFixed(1); return `Grey: hours. Blue: water that arrives, in hours of the first field. Together ${sum}. ${m === 'hours' ? 'The last field gets half as much as the first.' : m === 'water' ? 'The last field needs nearly nine hours, and the first gives up two.' : 'The most water, and three dry fields.'}`; },
    },
    names: {
      modes: [['0', 'order and freedom'], ['1', 'freedom and order'], ['2', 'foxes and rabbits'], ['3', 'tea and coffee']],
      draw: (_, m) => { const N = [['order', 'freedom'], ['freedom', 'order'], ['foxes', 'rabbits'], ['tea', 'coffee']][m], run = opposites(1.3, 1.4, 2, 30, 600); return svg(262, `Two curves that chase each other, called ${N.join(' and ')}.`, axes(262, 'time', 'how much') + [0, 1].map((k) => curve(run.map((s, i) => [46 + 390 * i / 600, 118 - 92 * s[k]]), [BLUE, RED][k])).join('') + [0, 1].map((k) => word(448, 100 + 40 * k, N[k], 27, [BLUE, RED][k], 'start')).join('')); },
      read: () => 'New names, the same curves.',
    },
    sow: {
      slide: ['Harvest lost by a day of waiting', 0, 10, 0.5, 2],
      draw: (c) => { const a = best(0.4), b = forecast(0.4).loss + c; return svg(180, `Expected loss: ${a} if you sow today, ${b.toFixed(1)} if you wait for one forecast.`, [['sow today', a, RED], ['wait a day', b, BLUE]].map(([t, x, col], i) => word(20, 58 + 78 * i, t, 27, col, 'start') + bar(140, 32 + 78 * i, 13 * x, 38, col) + word(152 + 13 * x, 60 + 78 * i, String(Math.round(10 * x) / 10), 30, INK, 'start')).join('')); },
      read: (c) => `Harvest you expect to lose, out of 100. ${c < 5 ? 'The forecast is worth the day.' : c > 5 ? 'The day costs more than the forecast can save.' : 'Here it makes no difference.'} Suppose it says rain. A second one like it would be worth nothing: whatever it said, you would sow. Made-up numbers: the forecast is right 8 times in 10, and not sowing now costs 25.`,
    },
    pace: {
      slide: ['From a fast finish to a fast start', -1, 1, 0.1, 0.8],
      draw: (u) => {
        const T = RUN.time, x = (t) => 46 + 440 * t / T, line = (f) => range(61, (i) => [x(T * i / 60), f(pace(u, T * i / 60))]), y = (v) => 118 - 104 * (v - 4) / 0.95;
        return svg(330, `Speed and reserve during three kilometres. The finish comes after ${Math.floor(T / 60)} minutes and ${Math.round(T % 60)} seconds.`,
          seg(46, 14, 46, 118, SOFT, 2) + seg(46, y(4.2), 486, y(4.2), SOFT, 2, 'stroke-dasharray="3 8"') + word(492, y(4.2) + 8, 'long', 22, SOFT, 'start') + curve(line((p) => y(p.speed)), RED) + word(60, 144, 'speed', 25, RED, 'start')
          + seg(46, 170, 46, 280, SOFT, 2) + seg(46, 280, 486, 280, SOFT, 2) + `<path d="M46 280L${line((p) => 280 - 104 * p.left / 220).map(([a, b]) => `${a.toFixed(1)} ${b.toFixed(1)}`).join('L')}Z" fill="${PALE}"/>` + curve(line((p) => 280 - 104 * p.left / 220), BLUE) + word(60, 272, 'reserve', 25, BLUE, 'start') + seg(486, 14, 486, 280, TEAL, 3) + word(486, 312, `finish ${Math.floor(T / 60)}:${String(Math.round(T % 60)).padStart(2, '0')}`, 28, TEAL));
      },
      read: (u) => `${u > 0.05 ? 'A fast start.' : u < -0.05 ? 'A fast finish.' : 'The same speed all the way.'} The finish does not move. Dotted: the speed you can hold for long. Made-up runner: 4.2 metres per second, and a reserve of 220 metres above it.`,
    },
  };

  function play(fig, art) {
    const name = fig.dataset.pic, P = PICS[name]; if (!P) return;
    let v = P.slide ? P.slide[4] : 0, m = P.modes ? P.modes[0][0] : '';
    const box = document.createElement('div'), note = document.createElement('p'); note.className = 'note'; note.setAttribute('aria-live', 'polite');
    const show = () => { box.innerHTML = P.draw(v, m); if (P.read) note.textContent = P.read(v, m); };
    fig.append(box);
    if (P.slide) { const [label, lo, hi, by, at] = P.slide, l = document.createElement('label'), i = document.createElement('input'); l.textContent = label; Object.assign(i, { type: 'range', min: lo, max: hi, step: by }); i.value = at; i.oninput = () => { v = +i.value; show(); }; l.append(i); fig.append(l); }
    if (P.modes) { const g = document.createElement('div'); g.className = 'modes'; g.setAttribute('role', 'group'); g.setAttribute('aria-label', 'What to show'); P.modes.forEach(([k, t]) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = t; b.setAttribute('aria-pressed', String(k === m)); b.onclick = () => { m = k; [...g.children].forEach((x) => x.setAttribute('aria-pressed', String(x === b))); show(); }; g.append(b); }); fig.append(g); }
    if (P.read) fig.append(note);
    show();
  }

  /* ── steps: choose, meet an objection, go on ── */
  const path = new Map(), trail = document.getElementById('trail');
  function remember() {
    if (path.size < 2) return; trail.hidden = false;
    const list = trail.querySelector('ul'); list.replaceChildren(...[...document.querySelectorAll('.inquiry')].filter((q) => path.has(q)).map((q) => { const li = document.createElement('li'), b = document.createElement('b'); b.textContent = q.querySelector('h2').textContent; li.append(b, ` ${path.get(q).filter(Boolean).map((t) => `“${t}”`).join(', then ')}`); return li; }));
  }
  document.querySelectorAll('.inquiry').forEach((q) => {
    const steps = [...q.querySelectorAll('.step')], own = steps.map(() => ''); q.classList.add('live');
    steps.forEach((s, i) => {
      s.hidden = i > 0; s.querySelectorAll('.play').forEach((f) => { play(f); if (f.classList.contains('after')) f.hidden = true; });
      const picks = [...s.querySelectorAll('.pick')], said = [...s.querySelectorAll('.said p')]; said.forEach((p) => { p.hidden = true; });
      picks.forEach((b, k) => { b.onclick = () => {
        picks.forEach((x) => x.setAttribute('aria-pressed', String(x === b))); said.forEach((p, j) => { p.hidden = j !== k; });
        s.querySelectorAll('.after').forEach((f) => { f.hidden = false; }); if (steps[i + 1]) steps[i + 1].hidden = false;
        own[i] = b.textContent; path.set(q, own); remember();
      }; });
    });
  });

  /* ── Cantor's diagonal: fill the list as you like, one row is always missing ── */
  const table = document.getElementById('diagonal');
  if (table) {
    const N = 6, grid = range(N, (i) => range(N, (j) => ((i * i + 3 * j + i * j) % 5 < 2 ? 1 : 0))), last = range(N, () => document.createElement('span'));
    const show = () => flip(grid).forEach((x, i) => { last[i].textContent = x; });
    grid.forEach((row, i) => { const line = document.createElement('div'); line.className = 'row'; row.forEach((x, j) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = x; if (i === j) b.className = 'dia'; const tell = () => b.setAttribute('aria-label', `Row ${i + 1}, place ${j + 1}: ${row[j]}. Change it`); tell(); b.onclick = () => { row[j] = 1 - row[j]; b.textContent = row[j]; tell(); show(); }; line.append(b); }); table.append(line); });
    const out = document.createElement('div'); out.className = 'row missing'; out.append(...last); table.append(out); show();
  }
}(typeof self !== 'undefined' ? self : globalThis));
