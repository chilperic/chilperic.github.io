/* Two ways to choose a plant: nitrogen at a price, or nitrogen up to a limit. 120 made-up plants, fixed seed. */
(function () {
  'use strict';
  const S = window.FokoStyle, BLUE = S.series[0], RED = S.series[1], TEAL = S.series[2];
  const box = document.getElementById('pl'), c = box.querySelector('canvas'), p = document.getElementById('pl-p'), s = document.getElementById('pl-s'), say = document.getElementById('pl-say');
  let z = 7; const r = () => { z = (z * 16807) % 2147483647; return z / 2147483647; };
  const plants = Array.from({ length: 120 }, () => { const n = 0.25 + 3 * r(); return [n, 2.4 * n / (0.9 + n) * (0.55 + 0.45 * Math.sqrt(r()))]; });
  const best = (f) => plants.reduce((a, b) => (f(b) > f(a) ? b : a));
  function draw() {
    const P = +p.value, S0 = +s.value, d = Math.min(2, devicePixelRatio || 1), W = c.clientWidth, H = c.clientHeight; c.width = W * d; c.height = H * d; const g = c.getContext('2d'); g.scale(d, d);
    const X = (n) => 46 + n / 3.4 * (W - 64), Y = (b) => H - 40 - b / 2.1 * (H - 64), font = (b) => `${b ? 'bold ' : ''}14px Nunito, sans-serif`; p.nextElementSibling.textContent = P.toFixed(2); s.nextElementSibling.textContent = S0.toFixed(2);
    g.strokeStyle = S.grid; g.lineWidth = S.px.grid; [0.5, 1, 1.5, 2].forEach((v) => { g.beginPath(); g.moveTo(46, Y(v)); g.lineTo(W - 18, Y(v)); g.stroke(); });
    g.fillStyle = S.grid; g.globalAlpha = 0.55; g.fillRect(X(S0), 14, W - 18 - X(S0), H - 54); g.globalAlpha = 1; g.strokeStyle = S.axis; g.lineWidth = S.px.axis; g.beginPath(); g.moveTo(46, 14); g.lineTo(46, H - 40); g.lineTo(W - 18, H - 40); g.stroke();
    g.fillStyle = S.ink2; g.font = font(); g.textAlign = X(S0) > W * 0.6 ? 'right' : 'left'; g.fillText('more than the soil has', X(S0) + (g.textAlign === 'left' ? 8 : -8), H - 50);
    const a = best((q) => q[1] - P * q[0]), b = plants.filter((q) => q[0] <= S0).reduce((u, v) => (!u || v[1] > u[1] ? v : u), null); plants.forEach((q) => { g.fillStyle = q[0] <= S0 ? S.sequential[3] : S.axis; g.beginPath(); g.arc(X(q[0]), Y(q[1]), 4, 0, 7); g.fill(); });
    const ring = (q, col, R) => { g.strokeStyle = col; g.lineWidth = 3; g.beginPath(); g.arc(X(q[0]), Y(q[1]), R, 0, 7); g.stroke(); }, tag = (q, t, col, dy) => { g.fillStyle = col; g.font = font(true); g.textAlign = X(q[0]) > W * 0.7 ? 'right' : 'left'; g.lineWidth = 4; g.strokeStyle = '#fff'; const x = X(q[0]) + (g.textAlign === 'left' ? 15 : -15); g.strokeText(t, x, Y(q[1]) + dy); g.fillText(t, x, Y(q[1]) + dy); };
    ring(a, RED, 9); if (b) ring(b, TEAL, a === b ? 13 : 9); tag(a, 'price', RED, -8); if (b) tag(b, 'limit', TEAL, 20);
    g.fillStyle = S.ink2; g.font = font(); g.textAlign = 'center'; g.fillText('nitrogen needed', (46 + W) / 2, H - 14); g.save(); g.translate(20, (H - 26) / 2); g.rotate(-Math.PI / 2); g.fillText('carbon gained', 0, 0); g.restore();
    say.textContent = a === b ? 'Here both rules pick the same plant.' : a[0] > S0 ? 'The price rule picks a plant that needs more nitrogen than the soil has.' : 'The two rules pick different plants.';
  }
  p.oninput = s.oninput = draw; new ResizeObserver(draw).observe(c); if (document.fonts) document.fonts.ready.then(draw);
}());
