/* node tools/test_reason.js: the numbers behind passions.html, checked a second way */
const R = require('../assets/js/reason.js'); let bad = 0, n = 0;
const ok = (c, t) => { n += 1; if (!c) { bad += 1; console.log('FAIL', t); } };
const near = (a, b, e = 1e-9) => Math.abs(a - b) <= e;
const inside = (d, x) => (x * x + d * d <= 1) && (x * x + d * d >= 0.55 ** 2), disc = (d, x) => (Math.abs(x) - 0.775) ** 2 + d * d <= 0.225 ** 2;
for (const d of [0, 0.1, 0.2, 0.3, 0.5, 0.6, 0.9]) for (let x = -1.2; x < 1.2; x += 0.0137) { const hit = (m) => m.some(([a, b]) => x >= a && x <= b); ok(hit(R.horseshoe(d)) === inside(d, x), `horseshoe ${d} ${x}`); ok(hit(R.discs(d)) === disc(d, x), `discs ${d} ${x}`); }
ok(R.horseshoe(0).every((p, i) => p.every((v, j) => near(v, R.discs(0)[i][j]))), 'the first cut is the same in both worlds');
for (let t = 0; t <= 4; t += 0.01) ok(near(R.mark(1, 0.5, t), R.mark(1.5, 0.75, t), 1e-7), 'one diary for both bodies');
{ // step the cells through five days
  for (const [b, d] of [[0.3, 0.2], [0.5, 0.4]]) { let all = 100, never = 100, died = 0; const h = 1e-5; for (let t = 0; t < 5 - h / 2; t += h) { died += d * all * h; never -= (b + d) * never * h; all += (b - d) * all * h; } const c = R.cells(b, d, 5); ok(near(c.count, all, 0.01) && near(c.never, never, 0.01) && near(c.died, died, 0.02), 'cells'); }
  ok(near(R.cells(0.3, 0.2, 5).count, 164.872, 1e-3) && near(R.cells(0.3, 0.2, 10).count, R.cells(0.5, 0.4, 10).count), 'equal means at every time');
}
{ const size = (T) => { const s = R.opposites(1, 1.4, 1, T, T * 20).slice(-200); return Math.max(...s.map((x) => Math.hypot(...x))); }; ok(size(600) < 0.35 * size(40), 'the swing dies'); const a = R.opposites(1, 1.4, 1, 600, 3600).at(-1), b = R.opposites(1, 1.4, 1, 600, 24000).at(-1); ok(Math.hypot(a[0] - b[0], a[1] - b[1]) < 0.01, 'smaller steps change nothing visible'); }
{ const a = R.genes(0.05, 30, 300).at(-1), b = R.genes(-0.05, 30, 300).at(-1), c = R.genes(0, 30, 300).at(-1); ok(a[0] > 3.5 && a[1] < 0.4 && near(a[0], b[1]) && near(a[1], b[0]), 'the push decides'); ok(near(c[0], c[1]), 'no push, no winner'); }
{ const sum = (p, k) => R.water(p).reduce((s, f) => s + f[k], 0); for (const p of ['hours', 'water', 'most']) ok(near(sum(p, 'hours'), 24), 'the day has 24 hours'); const w = R.water('water').map((f) => f.water); ok(w.every((x) => near(x, w[0])), 'equal water'); ok(sum('most', 'water') > sum('hours', 'water') && sum('hours', 'water') > sum('water', 'water'), 'equality costs water'); }
{ // the forecast, by counting every case
  const p = 0.4; ok(near(R.best(p), 20) && near(R.forecast(p).loss, 0.4 * (0.8 * 25 + 0.2 * 50) + 0.6 * (0.2 * 25 + 0.8 * 0)), 'one forecast'); ok(near(R.forecast(p).worth, 5), 'the first forecast is worth 5'); const r = R.forecast(p).ifRain; ok(near(r, 0.08 / 0.56) && near(R.forecast(r).worth, 0), 'after rain, a second one is worth nothing'); }
for (const u of [-1, -0.5, 0, 0.5, 1]) { // run the three kilometres step by step
  let far = 0, left = R.RUN.reserve; const T = R.RUN.time, n1 = 20000, h = T / n1; let low = 9, tank = 999;
  for (let i = 0; i < n1; i += 1) { const v = R.pace(u, (i + 0.5) * h).speed; far += v * h; left -= (v - R.RUN.cs) * h; low = Math.min(low, v); tank = Math.min(tank, left); if (i % 2000 === 0) ok(near(left, R.pace(u, (i + 1) * h).left, 1e-6), 'the reserve'); }
  ok(near(far, 3000, 1e-6) && near(left, 0, 1e-6), `plan ${u} arrives at the same time, with nothing left`); ok(low >= R.RUN.cs - 1e-9 && tank > -1e-6, 'never below the critical speed, never an empty reserve before the end'); }
for (let k = 0; k < 500; k += 1) { const g = Array.from({ length: 6 }, () => Array.from({ length: 6 }, () => (Math.random() < 0.5 ? 0 : 1))), m = R.flip(g).join(''); ok(g.every((r) => r.join('') !== m), 'the row is not in the list'); }
console.log(`${n} checks, ${bad} failed`); process.exit(bad ? 1 : 0);
