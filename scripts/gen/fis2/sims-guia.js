/* Simuladores propios de Física (2º Bachillerato). Se registran en window.AE_SIMS
   y usan los ayudantes de comun/sims.js (window.AE_SIMS_H). */
(function () {
'use strict';
var H = window.AE_SIMS_H, S = window.AE_SIMS; if (!H || !S) return;
var N = H.N, $ = H.$, $$ = H.$$, slider = H.slider, V = H.V, O = H.O, Plot = H.Plot, CSS = H.CSS;
var G = 6.67e-11, K = 9e9, C = 3e8, HP = 6.63e-34, E = 1.6e-19, ME = 9.1e-31, MP = 1.67e-27, MU0 = 4 * Math.PI * 1e-7;
function sci(v, d) { if (v === 0 || !isFinite(v)) return N(v, d); var e = Math.floor(Math.log10(Math.abs(v))); if (e >= -2 && e <= 4) return N(v, d === undefined ? 3 : d); return N(v / Math.pow(10, e), 3) + '·10' + String(e).replace('-', '⁻').replace(/\d/g, function (c) { return '⁰¹²³⁴⁵⁶⁷⁸⁹'[c]; }); }
function wire(root, calc) { $$(root, 'input,select').forEach(function (i) { i.addEventListener('input', calc); }); calc(); }
function svgw(w, h, s, lab) { return '<svg viewBox="0 0 ' + w + ' ' + h + '" role="img" aria-label="' + lab + '">' + s + '</svg>'; }
function arrow(x1, y1, x2, y2, c, w) { var a = Math.atan2(y2 - y1, x2 - x1), L = 9; return '<line x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '" stroke="' + c + '" stroke-width="' + (w || 3) + '"/><path d="M' + x2 + ' ' + y2 + ' L' + (x2 - L * Math.cos(a - .4)) + ' ' + (y2 - L * Math.sin(a - .4)) + ' L' + (x2 - L * Math.cos(a + .4)) + ' ' + (y2 - L * Math.sin(a + .4)) + 'z" fill="' + c + '"/>'; }
function anim(root, step) { var t0 = null; function f(ts) { if (!document.body.contains(root)) return; if (t0 === null) t0 = ts; step((ts - t0) / 1000); requestAnimationFrame(f); } if (!window.matchMedia || !matchMedia('(prefers-reduced-motion: reduce)').matches) requestAnimationFrame(f); else step(0); }

/* 1 · campo de dos masas en línea */
S.gravcampo = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('m2', 'masa de la Luna (× real)', .2, 5, .1, 1) + slider('x', 'posición del punto (% de d)', 1, 99, 1, 50) + '</div><div data-svg></div><div class="out" data-out></div>';
  var MT = 6e24, ML0 = 7.35e22, d = 3.84e8;
  wire(root, function () { var ML = ML0 * V(root, 'm2'), p = V(root, 'x') / 100, x = p * d; O(root, 'm2', N(V(root, 'm2'), 1)); O(root, 'x', p * 100 + ' %');
    var g1 = G * MT / (x * x), g2 = G * ML / ((d - x) * (d - x)), g = g1 - g2, x0 = d / (1 + Math.sqrt(ML / MT));
    var X = function (q) { return 30 + q / d * 360; }, s = '<line x1="30" y1="90" x2="390" y2="90" stroke="' + CSS.mu + '"/>';
    s += '<circle cx="30" cy="90" r="22" fill="' + CSS.ac + '" fill-opacity=".3"/><circle cx="390" cy="90" r="' + (6 + 4 * Math.sqrt(V(root, 'm2'))) + '" fill="' + CSS.c3 + '" fill-opacity=".4"/>';
    var sc = function (v) { return Math.max(-120, Math.min(120, Math.sign(v) * Math.log10(1 + Math.abs(v) * 1e4) * 30)); };
    s += arrow(X(x), 70, X(x) - sc(g1), 70, CSS.ac, 3) + arrow(X(x), 110, X(x) + sc(g2), 110, CSS.c3, 3) + (Math.abs(g) > 1e-7 ? arrow(X(x), 140, X(x) - sc(g), 140, CSS.c4, 4) : '');
    s += '<circle cx="' + X(x) + '" cy="90" r="5" fill="' + CSS.fg + '"/><line x1="' + X(x0) + '" y1="40" x2="' + X(x0) + '" y2="160" stroke="' + CSS.c6 + '" stroke-dasharray="5 4"/><text x="' + X(x0) + '" y="34" text-anchor="middle" fill="' + CSS.c6 + '" font-weight="700" font-size="14">g = 0</text>';
    $(root, '[data-svg]').innerHTML = svgw(420, 170, s, 'Campos de la Tierra y la Luna en un punto');
    $(root, '[data-out]').innerHTML = 'Distancia a la Tierra: ' + sci(x) + ' m<br>g Tierra = <b>' + sci(g1) + '</b> N/kg (hacia la Tierra) · g Luna = <b>' + sci(g2) + '</b> N/kg (hacia la Luna)<br>Campo total: <b>' + sci(Math.abs(g)) + ' N/kg</b> hacia ' + (g > 0 ? 'la Tierra' : 'la Luna') + '<br>Punto de campo nulo: x = d/(1 + √(M_L/M_T)) = <b>' + sci(x0) + ' m</b> (' + N(100 * x0 / d, 1) + ' % de d)'; });
};

/* 2 · satélite en órbita */
S.orbita = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('h', 'altura (km)', 200, 40000, 100, 400) + slider('m', 'masa (kg)', 100, 10000, 100, 1000) + '</div><div data-svg></div><div class="out" data-out></div>';
  var M = 6e24, R = 6.4e6, sat;
  wire(root, function () { var h = V(root, 'h') * 1e3, m = V(root, 'm'), r = R + h; O(root, 'h', N(h / 1e3, 0)); O(root, 'm', m);
    var v = Math.sqrt(G * M / r), T = 2 * Math.PI * r / v, Eo = -G * M * m / (2 * r), ve = Math.sqrt(2 * G * M / r), rp = 20 + 130 * Math.log(r / R + 1) / Math.log(8);
    $(root, '[data-svg]').innerHTML = svgw(420, 320, '<circle cx="210" cy="160" r="20" fill="' + CSS.ac + '" fill-opacity=".4"/><circle cx="210" cy="160" r="' + rp + '" fill="none" stroke="' + CSS.c6 + '" stroke-dasharray="5 4"/><circle data-sat r="7" fill="' + CSS.c4 + '" cx="' + (210 + rp) + '" cy="160"/>', 'Órbita del satélite');
    sat = { el: $(root, '[data-sat]'), rp: rp, w: 2 * Math.PI / Math.max(2, Math.min(12, T / 900)) };
    $(root, '[data-out]').innerHTML = 'r = R + h = ' + sci(r) + ' m<br>v = √(GM/r) = <b>' + N(v / 1e3, 3) + ' km/s</b> · T = 2πr/v = <b>' + N(T / 60, 1) + ' min</b> (' + N(T / 3600, 2) + ' h)<br>E = −GMm/2r = <b>' + sci(Eo) + ' J</b> · escape desde ahí: ' + N(ve / 1e3, 2) + ' km/s' + (Math.abs(T - 86164) < 1500 ? '<br>✓ <b>Casi geoestacionaria</b> (35 800 km).' : ''); });
  anim(root, function (t) { if (sat && sat.el) { sat.el.setAttribute('cx', 210 + sat.rp * Math.cos(sat.w * t)); sat.el.setAttribute('cy', 160 - sat.rp * Math.sin(sat.w * t)); } });
};

/* 3 · dos cargas y un punto */
S.coulomb = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('q1', 'q₁ (μC)', -5, 5, 1, 2) + slider('q2', 'q₂ (μC)', -5, 5, 1, -2) + slider('px', 'P: x (m)', -1, 5, .1, 2) + slider('py', 'P: y (m)', -2, 2, .1, 0) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var q = [V(root, 'q1') * 1e-6, V(root, 'q2') * 1e-6], P = [V(root, 'px'), V(root, 'py')], pos = [[0, 0], [4, 0]]; O(root, 'q1', V(root, 'q1')); O(root, 'q2', V(root, 'q2')); O(root, 'px', N(P[0], 1)); O(root, 'py', N(P[1], 1));
    var X = function (x) { return 50 + (x + 1) * 55; }, Y = function (y) { return 130 - y * 50; }, s = '', Et = [0, 0], Vt = 0, cols = [CSS.c4, CSS.ac];
    pos.forEach(function (p, i) { var dx = P[0] - p[0], dy = P[1] - p[1], r = Math.hypot(dx, dy); s += '<circle cx="' + X(p[0]) + '" cy="' + Y(p[1]) + '" r="13" fill="' + (q[i] >= 0 ? CSS.c4 : CSS.ac) + '" fill-opacity=".8"/><text x="' + X(p[0]) + '" y="' + (Y(p[1]) + 5) + '" fill="#fff" text-anchor="middle" font-weight="700">' + (q[i] > 0 ? '+' : q[i] < 0 ? '−' : '0') + '</text>';
      if (r < .15) return; var e = K * q[i] / (r * r); Et[0] += e * dx / r; Et[1] += e * dy / r; Vt += K * q[i] / r;
      var sc = 40 * Math.log10(1 + Math.abs(e) / 100) / 3; s += arrow(X(P[0]), Y(P[1]), X(P[0]) + Math.sign(e) * dx / r * sc, Y(P[1]) - Math.sign(e) * dy / r * sc, cols[i], 2); });
    var Em = Math.hypot(Et[0], Et[1]), sc = 40 * Math.log10(1 + Em / 100) / 3 + 10;
    if (Em > 1) s += arrow(X(P[0]), Y(P[1]), X(P[0]) + Et[0] / Em * sc, Y(P[1]) - Et[1] / Em * sc, CSS.c6, 4);
    s += '<circle cx="' + X(P[0]) + '" cy="' + Y(P[1]) + '" r="4" fill="' + CSS.fg + '"/><text x="' + (X(P[0]) + 8) + '" y="' + (Y(P[1]) - 8) + '" fill="' + CSS.fg + '" font-weight="700">P</text>';
    $(root, '[data-svg]').innerHTML = svgw(420, 250, s, 'Campo eléctrico de dos cargas en un punto');
    $(root, '[data-out]').innerHTML = 'q₁ en (0, 0) y q₂ en (4, 0) m<br>E = (' + sci(Et[0]) + ', ' + sci(Et[1]) + ') N/C · |E| = <b>' + sci(Em) + ' N/C</b> (verde)<br>V = <b>' + sci(Vt) + ' V</b>'; });
};

/* 4 · partícula en un campo magnético */
S.lorentz = function (root) {
  root.innerHTML += '<div class="ctl"><label>Partícula <select data-k="p"><option value="0">protón</option><option value="1">electrón</option><option value="2">partícula α</option></select></label>' + slider('v', 'v (10⁵ m/s)', 1, 50, 1, 10) + slider('B', 'B (mT)', 1, 200, 1, 100) + '</div><div data-svg></div><div class="out" data-out></div>';
  var Pt = [[MP, E, 'protón'], [ME, -E, 'electrón'], [4 * MP, 2 * E, 'α']], dot;
  wire(root, function () { var p = Pt[+$(root, '[data-k="p"]').value], v = V(root, 'v') * 1e5, B = V(root, 'B') * 1e-3; O(root, 'v', V(root, 'v')); O(root, 'B', V(root, 'B'));
    var r = p[0] * v / (Math.abs(p[1]) * B), T = 2 * Math.PI * p[0] / (Math.abs(p[1]) * B), rp = Math.max(8, Math.min(110, 60 * Math.log10(1 + r * 1e3) / 2.5)), s = '';
    for (var i = 0; i < 7; i++) for (var j = 0; j < 5; j++) s += '<text x="' + (30 + i * 60) + '" y="' + (30 + j * 55) + '" fill="' + CSS.mu + '" opacity=".5" text-anchor="middle">×</text>';
    var cy = p[1] > 0 ? 140 + rp : 140 - rp; s += '<circle cx="210" cy="' + cy + '" r="' + rp + '" fill="none" stroke="' + CSS.c4 + '" stroke-width="2.5" stroke-dasharray="6 4"/><circle data-q r="7" cx="210" cy="140" fill="' + (p[1] > 0 ? CSS.c4 : CSS.ac) + '"/>';
    $(root, '[data-svg]').innerHTML = svgw(420, 280, s, 'Trayectoria circular de una partícula cargada');
    dot = { el: $(root, '[data-q]'), cy: cy, rp: rp, sg: p[1] > 0 ? 1 : -1 };
    $(root, '[data-out]').innerHTML = p[2] + ' · B entra en el papel<br>r = mv/(|q|B) = <b>' + sci(r) + ' m</b> · T = 2πm/(|q|B) = <b>' + sci(T) + ' s</b><br>' + (p[1] > 0 ? 'Gira en sentido antihorario.' : 'Carga negativa: gira en sentido horario.') + ' El periodo no depende de v.'; });
  anim(root, function (t) { if (dot && dot.el) { var a = -Math.PI / 2 * dot.sg + dot.sg * t * 1.5; dot.el.setAttribute('cx', 210 + dot.rp * Math.cos(a)); dot.el.setAttribute('cy', dot.cy + dot.rp * Math.sin(a)); } });
};

/* 5 · flujo y fem */
S.faraday = function (root) {
  root.innerHTML += '<div class="ctl"><label>Campo B(t) <select data-k="t"><option value="0">rampa: B = 0,5(1 − t/0,1) T</option><option value="1">constante 0,5 T</option><option value="2">senoidal 0,5 sen(2π·10 t) T</option><option value="3">lineal B = 0,75 t T</option></select></label>' + slider('n', 'espiras N', 1, 200, 1, 100) + slider('s', 'área (cm²)', 1, 400, 1, 100) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var ty = +$(root, '[data-k="t"]').value, n = V(root, 'n'), S0 = V(root, 's') * 1e-4; O(root, 'n', n); O(root, 's', V(root, 's'));
    var B = [function (t) { return t < .1 ? .5 * (1 - t / .1) : 0; }, function () { return .5; }, function (t) { return .5 * Math.sin(20 * Math.PI * t); }, function (t) { return .75 * t; }][ty];
    var dB = function (t) { return (B(t + 1e-5) - B(t - 1e-5)) / 2e-5; }, emax = 0, bmax = 0; for (var t = 0; t <= .2; t += .001) { emax = Math.max(emax, Math.abs(n * S0 * dB(t))); bmax = Math.max(bmax, Math.abs(B(t))); }
    var P = Plot(440, 230, [0, .2], [-1.15, 1.15], 26).axes(), sc = emax || 1;
    P.fn(function (t) { return B(t) / (bmax || 1); }, CSS.ac, 3).fn(function (t) { return -n * S0 * dB(t) / sc; }, CSS.c4, 3);
    $(root, '[data-svg]').innerHTML = P.svg('Flujo (azul) y fem (naranja) frente al tiempo');
    $(root, '[data-out]').innerHTML = 'Azul: flujo NΦ (normalizado) · naranja: fem ε = −N dΦ/dt (normalizada)<br>Fem máxima en 0,2 s: <b>' + sci(emax) + ' V</b>' + (emax < 1e-9 ? ' — el flujo no cambia, no hay corriente inducida.' : ''); });
};

/* 6 · oscilador masa-muelle */
S.mas = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('k', 'k (N/m)', 10, 500, 10, 200) + slider('m', 'm (kg)', .1, 5, .1, .5) + slider('A', 'A (cm)', 1, 20, 1, 10) + '</div><div data-svg></div><div class="out" data-out></div>';
  var st;
  wire(root, function () { var k = V(root, 'k'), m = V(root, 'm'), A = V(root, 'A') / 100; O(root, 'k', k); O(root, 'm', N(m, 1)); O(root, 'A', V(root, 'A'));
    var w = Math.sqrt(k / m), T = 2 * Math.PI / w, E0 = .5 * k * A * A;
    $(root, '[data-svg]').innerHTML = svgw(420, 200, '<line x1="20" y1="20" x2="20" y2="100" stroke="' + CSS.fg + '" stroke-width="4"/><polyline data-sp fill="none" stroke="' + CSS.mu + '" stroke-width="2"/><rect data-b y="40" width="40" height="40" rx="6" fill="' + CSS.ac + '" fill-opacity=".6"/><line x1="210" y1="30" x2="210" y2="95" stroke="' + CSS.c6 + '" stroke-dasharray="4 3"/><rect x="40" y="130" width="340" height="18" fill="' + CSS.ln + '"/><rect data-ec x="40" y="130" height="18" fill="' + CSS.c6 + '"/><rect data-ep y="130" height="18" fill="' + CSS.c4 + '"/><text x="40" y="172" fill="' + CSS.c6 + '" font-weight="700" font-size="14">Ec</text><text x="380" y="172" text-anchor="end" fill="' + CSS.c4 + '" font-weight="700" font-size="14">Ep</text>', 'Masa oscilando en un muelle con barra de energías');
    st = { w: Math.min(w, 12), A: A, sc: 120 / .2 };
    $(root, '[data-out]').innerHTML = 'ω = √(k/m) = <b>' + N(w, 3) + ' rad/s</b> · T = <b>' + N(T, 3) + ' s</b> · f = ' + N(1 / T, 3) + ' Hz<br>v máx = Aω = <b>' + N(A * w, 3) + ' m/s</b> · a máx = Aω² = ' + N(A * w * w, 3) + ' m/s²<br>E = ½kA² = <b>' + N(E0, 4) + ' J</b>' + (w > 12 ? '<br><span class="muted">La animación va más lenta que la realidad.</span>' : ''); });
  anim(root, function (t) { if (!st) return; var x = st.A * Math.sin(st.w * t), px = 210 + x * st.sc, f = (x / st.A) * (x / st.A), b = $(root, '[data-b]'); if (!b) return; b.setAttribute('x', px - 20);
    var pts = []; for (var i = 0; i <= 16; i++) pts.push((20 + (px - 40) * i / 16) + ',' + (60 + (i % 2 ? -10 : 10) * (i && i < 16 ? 1 : 0))); $(root, '[data-sp]').setAttribute('points', pts.join(' '));
    $(root, '[data-ec]').setAttribute('width', 340 * (1 - f)); var ep = $(root, '[data-ep]'); ep.setAttribute('x', 40 + 340 * (1 - f)); ep.setAttribute('width', 340 * f); });
};

/* 7 · onda viajera */
S.onda = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('A', 'A (cm)', 1, 10, 1, 5) + slider('l', 'λ (m)', .2, 2, .1, 1) + slider('f', 'f (Hz)', .2, 3, .1, 1) + '</div><div data-svg></div><div class="out" data-out></div>';
  var st;
  wire(root, function () { var A = V(root, 'A') / 100, l = V(root, 'l'), f = V(root, 'f'); O(root, 'A', V(root, 'A')); O(root, 'l', N(l, 1)); O(root, 'f', N(f, 1));
    st = { A: A, k: 2 * Math.PI / l, w: 2 * Math.PI * f };
    $(root, '[data-svg]').innerHTML = svgw(440, 200, '<line x1="20" y1="100" x2="420" y2="100" stroke="' + CSS.mu + '"/><polyline data-w fill="none" stroke="' + CSS.ac + '" stroke-width="3"/><circle data-p r="7" fill="' + CSS.c4 + '" cx="220"/>', 'Onda que avanza con un punto que oscila');
    $(root, '[data-out]').innerHTML = 'y = ' + N(A, 2) + ' sen(' + N(st.w, 2) + ' t − ' + N(st.k, 2) + ' x)<br>v propagación = λf = <b>' + N(l * f, 3) + ' m/s</b> · v vibración máx = Aω = <b>' + N(A * st.w, 3) + ' m/s</b><br>El punto naranja (x = 2 m) solo sube y baja.'; });
  anim(root, function (t) { if (!st) return; var pts = [], y = function (x) { return 100 - st.A / .1 * 80 * Math.sin(st.w * t - st.k * x); }; for (var i = 0; i <= 200; i++) { var x = i / 200 * 4; pts.push((20 + x * 100) + ',' + y(x).toFixed(1)); }
    var w = $(root, '[data-w]'); if (w) { w.setAttribute('points', pts.join(' ')); $(root, '[data-p]').setAttribute('cy', y(2)); } });
};

/* 8 · Snell */
S.snell = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('n1', 'n₁ (arriba)', 1, 2.5, .01, 1.33) + slider('n2', 'n₂ (abajo)', 1, 2.5, .01, 1) + slider('i', 'ángulo de incidencia (°)', 0, 89, 1, 40) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var n1 = V(root, 'n1'), n2 = V(root, 'n2'), i = V(root, 'i') * Math.PI / 180; O(root, 'n1', N(n1, 2)); O(root, 'n2', N(n2, 2)); O(root, 'i', V(root, 'i') + '°');
    var sr = n1 * Math.sin(i) / n2, L = 140, cx = 210, cy = 130, s = '<rect x="0" y="130" width="420" height="130" fill="' + CSS.ac + '" fill-opacity="' + (.05 + .1 * (n2 - 1)) + '"/><rect x="0" y="0" width="420" height="130" fill="' + CSS.ac + '" fill-opacity="' + (.05 + .1 * (n1 - 1)) + '"/><line x1="0" y1="130" x2="420" y2="130" stroke="' + CSS.mu + '"/><line x1="210" y1="10" x2="210" y2="250" stroke="' + CSS.mu + '" stroke-dasharray="4 4"/>';
    s += arrow(cx - L * Math.sin(i), cy - L * Math.cos(i), cx, cy, CSS.c4, 3);
    var tot = sr > 1; s += arrow(cx, cy, cx + L * Math.sin(i), cy - L * Math.cos(i), CSS.c4, tot ? 3 : 1.2);
    if (!tot) { var r = Math.asin(sr); s += arrow(cx, cy, cx + L * Math.sin(r), cy + L * Math.cos(r), CSS.c6, 3); }
    $(root, '[data-svg]').innerHTML = svgw(420, 260, s, 'Rayo incidente, reflejado y refractado');
    var lim = n1 > n2 ? Math.asin(n2 / n1) * 180 / Math.PI : null;
    $(root, '[data-out]').innerHTML = (tot ? '<b>Reflexión total</b>: n₁ sen θ₁ / n₂ = ' + N(sr, 3) + ' &gt; 1, no hay rayo refractado.' : 'Refractado: θ₂ = arcsen(n₁ sen θ₁ / n₂) = <b>' + N(Math.asin(sr) * 180 / Math.PI, 2) + '°</b>') +
      '<br>' + (lim !== null ? 'Ángulo límite: arcsen(n₂/n₁) = <b>' + N(lim, 2) + '°</b>' : 'Pasa a un medio de mayor índice: no hay ángulo límite.') + '<br>v₁ = c/n₁ = ' + sci(C / n1) + ' m/s · v₂ = ' + sci(C / n2) + ' m/s'; });
};

/* 9 · banco óptico (lente delgada) */
S.lente = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('s', 'objeto s (cm)', -80, -2, 1, -30) + slider('f', "focal f' (cm)", -40, 40, 1, 10) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var s = V(root, 's'), f = V(root, 'f') || 1; O(root, 's', s); O(root, 'f', f);
    var sp = 1 / (1 / f + 1 / s), A = sp / s, y = 4, yp = A * y, X = function (x) { return 210 + x * 2.2; }, Y = function (v) { return 110 - v * 9; };
    var c = '<line x1="0" y1="110" x2="440" y2="110" stroke="' + CSS.mu + '"/><line x1="210" y1="20" x2="210" y2="200" stroke="' + CSS.ac + '" stroke-width="3"/>' + (f > 0 ? '<text x="210" y="16" text-anchor="middle" fill="' + CSS.ac + '">convergente</text>' : '<text x="210" y="16" text-anchor="middle" fill="' + CSS.ac + '">divergente</text>');
    c += '<circle cx="' + X(f) + '" cy="110" r="3" fill="' + CSS.fg + '"/><circle cx="' + X(-f) + '" cy="110" r="3" fill="' + CSS.fg + '"/>' + arrow(X(s), 110, X(s), Y(y), CSS.c4, 3);
    var finite = isFinite(sp) && Math.abs(sp) < 1e4;
    if (finite) { c += arrow(X(sp), 110, X(sp), Math.max(5, Math.min(215, Y(yp))), CSS.c6, 3);
      c += '<line x1="' + X(s) + '" y1="' + Y(y) + '" x2="210" y2="' + Y(y) + '" stroke="' + CSS.fg + '" stroke-width="1.2"/><line x1="210" y1="' + Y(y) + '" x2="' + X(sp) + '" y2="' + Y(yp) + '" stroke="' + CSS.fg + '" stroke-width="1.2"' + (sp < 0 ? ' stroke-dasharray="4 3"' : '') + '/><line x1="' + X(s) + '" y1="' + Y(y) + '" x2="' + X(sp) + '" y2="' + Y(yp) + '" stroke="' + CSS.fg + '" stroke-width="1.2"' + (sp < 0 ? ' stroke-dasharray="4 3"' : '') + '/>'; }
    $(root, '[data-svg]').innerHTML = svgw(440, 220, c, 'Formación de la imagen en una lente delgada');
    $(root, '[data-out]').innerHTML = finite ? "1/s' = 1/f' + 1/s → s' = <b>" + N(sp, 2) + ' cm</b> · A = s\'/s = <b>' + N(A, 3) + '</b><br>Imagen ' + (sp > 0 ? '<b>real</b>' : '<b>virtual</b>') + ', ' + (A < 0 ? 'invertida' : 'derecha') + ', ' + (Math.abs(A) > 1 ? 'mayor' : 'menor') + ' · Potencia P = ' + N(100 / f, 2) + ' D' : 'El objeto está en el foco: la imagen se forma en el infinito.'; });
};

/* 10 · relatividad */
S.relatividad = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('b', 'v / c', 0, .999, .001, .8) + slider('t', 'tiempo dentro de la nave (años)', 1, 20, 1, 5) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var b = V(root, 'b'), t0 = V(root, 't'), g = 1 / Math.sqrt(1 - b * b); O(root, 'b', N(b, 3)); O(root, 't', t0);
    var P = Plot(440, 200, [0, 1], [0, 10], 26).axes(); P.fn(function (x) { return 1 / Math.sqrt(1 - x * x); }, CSS.ac, 3, false, 0, .995); P.dot(b, Math.min(g, 10), CSS.c4);
    $(root, '[data-svg]').innerHTML = P.svg('Factor gamma frente a v/c');
    $(root, '[data-out]').innerHTML = 'γ = 1/√(1 − v²/c²) = <b>' + N(g, 4) + '</b><br>Dentro pasan ' + t0 + ' años → en la Tierra pasan <b>' + N(g * t0, 2) + ' años</b><br>Una nave de 100 m mide <b>' + N(100 / g, 2) + ' m</b> vista desde fuera<br>Energía cinética de 1 kg: (γ − 1)mc² = ' + sci((g - 1) * 9e16) + ' J'; });
};

/* 11 · efecto fotoeléctrico */
S.fotoelectrico = function (root) {
  var M = [['cesio', 2.1], ['sodio', 2.3], ['zinc', 4.3], ['aluminio', 4.2], ['cobre', 4.7]];
  root.innerHTML += '<div class="ctl"><label>Metal <select data-k="m">' + M.map(function (m, i) { return '<option value="' + i + '"' + (i === 1 ? ' selected' : '') + '>' + m[0] + ' (W₀ = ' + N(m[1], 1) + ' eV)</option>'; }).join('') + '</select></label>' + slider('l', 'λ (nm)', 150, 750, 5, 400) + slider('I', 'intensidad', 1, 10, 1, 5) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var m = M[+$(root, '[data-k="m"]').value], l = V(root, 'l') * 1e-9, I = V(root, 'I'); O(root, 'l', V(root, 'l')); O(root, 'I', I);
    var Ef = HP * C / l / E, Ec = Ef - m[1], hue = Math.max(0, Math.min(270, (750 - l * 1e9) / 370 * 270)), s = '<rect x="20" y="60" width="30" height="120" fill="' + CSS.mu + '"/>';
    for (var k = 0; k < I; k++) s += '<line x1="' + (200 + k * 12) + '" y1="10" x2="55" y2="' + (70 + k * 10) + '" stroke="hsl(' + (270 - hue) + ',80%,55%)" stroke-width="2.5"/>';
    if (Ec > 0) for (k = 0; k < I; k++) s += arrow(52, 75 + k * 10, 52 + 40 + Ec * 50, 80 + k * 14, CSS.c6, 2);
    $(root, '[data-svg]').innerHTML = svgw(420, 200, s, 'Luz incidiendo sobre un metal y electrones emitidos');
    $(root, '[data-out]').innerHTML = 'E fotón = hc/λ = <b>' + N(Ef, 3) + ' eV</b> · W₀ = ' + N(m[1], 1) + ' eV · λ umbral = ' + N(1240 / m[1], 0) + ' nm<br>' + (Ec > 0 ? 'E_c máx = <b>' + N(Ec, 3) + ' eV</b> = ' + sci(Ec * E) + ' J · v máx = <b>' + sci(Math.sqrt(2 * Ec * E / ME)) + ' m/s</b> · V₀ = ' + N(Ec, 3) + ' V<br>La intensidad cambia cuántos electrones salen, no su energía.' : '<b>No salen electrones</b>: hf &lt; W₀. Subir la intensidad no sirve de nada.'); });
};

/* 12 · desintegración */
S.desintegracion = function (root) {
  var I = [['Tc-99m', 6, 'h'], ['I-131', 8, 'días'], ['I-123', 13.2, 'h'], ['C-14', 5730, 'años']];
  root.innerHTML += '<div class="ctl"><label>Isótopo <select data-k="i">' + I.map(function (x, i) { return '<option value="' + i + '">' + x[0] + ' (T = ' + N(x[1], 1) + ' ' + x[2] + ')</option>'; }).join('') + '</select></label>' + slider('t', 'tiempo (en periodos)', 0, 6, .1, 2) + slider('A', 'actividad inicial (MBq)', 100, 10000, 100, 4800) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var x = I[+$(root, '[data-k="i"]').value], n = V(root, 't'), A0 = V(root, 'A'), f = Math.pow(.5, n); O(root, 't', N(n, 1)); O(root, 'A', A0);
    var P = Plot(440, 220, [0, 6], [0, 1.05], 26).axes(); P.fn(function (t) { return Math.pow(.5, t); }, CSS.ac, 3); for (var k = 1; k <= 6; k++) P.seg(k, 0, k, Math.pow(.5, k), CSS.mu, 1, true); P.dot(n, f, CSS.c4);
    $(root, '[data-svg]').innerHTML = P.svg('Fracción que queda frente al número de periodos');
    $(root, '[data-out]').innerHTML = 't = ' + N(n * x[1], 2) + ' ' + x[2] + ' (' + N(n, 1) + ' periodos) · λ = ln2/T = ' + sci(Math.LN2 / x[1]) + ' ' + x[2] + '⁻¹<br>Queda <b>' + N(100 * f, 2) + ' %</b> · actividad = <b>' + N(A0 * f, 1) + ' MBq</b>'; });
};
})();
