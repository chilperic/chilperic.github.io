/* Two ways to choose a plant: nitrogen at a price, or nitrogen up to a limit. 120 made-up plants, fixed seed. */
(function () {
  'use strict';
  const box = document.getElementById('pl'), c = box.querySelector('canvas'), p = document.getElementById('pl-p'), s = document.getElementById('pl-s'), say = document.getElementById('pl-say');
  let z = 7; const r = () => { z = (z * 16807) % 2147483647; return z / 2147483647; };
  const plants = Array.from({ length: 120 }, () => { const n = 0.25 + 3 * r(); return [n, 2.4 * n / (0.9 + n) * (0.55 + 0.45 * Math.sqrt(r()))]; });
  const best = (f) => plants.reduce((a, b) => (f(b) > f(a) ? b : a));
  function draw() {
    const P = +p.value, S = +s.value, d = Math.min(2, devicePixelRatio || 1), W = c.clientWidth, H = c.clientHeight; c.width = W * d; c.height = H * d; const g = c.getContext('2d'); g.scale(d, d);
    const X = (n) => 46 + n / 3.4 * (W - 64), Y = (b) => H - 40 - b / 2.1 * (H - 64), font = (b) => `${b ? 'bold ' : ''}14px Nunito, sans-serif`; p.nextElementSibling.textContent = P.toFixed(2); s.nextElementSibling.textContent = S.toFixed(2);
    g.fillStyle = 'rgba(168,58,54,.09)'; g.fillRect(X(S), 14, W - 18 - X(S), H - 54); g.strokeStyle = '#192c3a'; g.lineWidth = 1.4; g.beginPath(); g.moveTo(46, 14); g.lineTo(46, H - 40); g.lineTo(W - 18, H - 40); g.stroke();
    const a = best((q) => q[1] - P * q[0]), b = plants.filter((q) => q[0] <= S).reduce((u, v) => (!u || v[1] > u[1] ? v : u), null); plants.forEach((q) => { g.fillStyle = q[0] <= S ? '#7b98b8' : '#c9d3dc'; g.beginPath(); g.arc(X(q[0]), Y(q[1]), 4, 0, 7); g.fill(); });
    const ring = (q, col, R) => { g.strokeStyle = col; g.lineWidth = 3; g.beginPath(); g.arc(X(q[0]), Y(q[1]), R, 0, 7); g.stroke(); }, tag = (q, t, col, dy) => { g.fillStyle = col; g.font = font(true); g.textAlign = X(q[0]) > W * 0.7 ? 'right' : 'left'; g.lineWidth = 4; g.strokeStyle = '#fff'; const x = X(q[0]) + (g.textAlign === 'left' ? 15 : -15); g.strokeText(t, x, Y(q[1]) + dy); g.fillText(t, x, Y(q[1]) + dy); };
    ring(a, '#9a6410', 9); if (b) ring(b, '#1f6a57', a === b ? 13 : 9); tag(a, 'price', '#9a6410', -8); if (b) tag(b, 'limit', '#1f6a57', 20);
    g.fillStyle = '#192c3a'; g.font = font(); g.textAlign = 'center'; g.fillText('nitrogen needed', (46 + W) / 2, H - 14); g.save(); g.translate(20, (H - 26) / 2); g.rotate(-Math.PI / 2); g.fillText('carbon gained', 0, 0); g.restore();
    say.textContent = a === b ? 'Here both rules pick the same plant.' : a[0] > S ? 'The price rule picks a plant that needs more nitrogen than the soil has.' : 'The two rules pick different plants.';
  }
  p.oninput = s.oninput = draw; new ResizeObserver(draw).observe(c); if (document.fonts) document.fonts.ready.then(draw);
}());
