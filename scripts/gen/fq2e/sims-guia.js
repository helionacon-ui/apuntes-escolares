/* Simuladores propios de Física y Química de 2.º de ESO. Se registran en window.AE_SIMS
   y usan los ayudantes de comun/sims.js (window.AE_SIMS_H). */
(function () {
'use strict';
var H = window.AE_SIMS_H, S = window.AE_SIMS; if (!H || !S) return;
var N = H.N, $ = H.$, $$ = H.$$, slider = H.slider, V = H.V, O = H.O, CSS = H.CSS, Plot = H.Plot;
function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
function sel(k, lab, opts, v) { return '<label>' + lab + ' <select data-k="' + k + '">' + opts.map(function (o, i) { return '<option value="' + i + '"' + (i === (v || 0) ? ' selected' : '') + '>' + esc(o) + '</option>'; }).join('') + '</select></label>'; }
function SV(root, k) { return +$(root, '[data-k="' + k + '"]').value; }
function wire(root, calc) { $$(root, 'input,select,textarea').forEach(function (i) { i.addEventListener('input', calc); }); calc(); }
var CHIP = 'display:inline-block;margin:3px 4px;padding:4px 9px;border-radius:8px;border:1.5px solid ';
function chip(t, c, extra) { return '<span style="' + CHIP + c + ';' + (extra || '') + '">' + t + '</span>'; }
function btn(t, attr) { return '<button type="button" class="btn" ' + attr + ' style="margin:4px 6px 4px 0">' + t + '</button>'; }

/* quiz genérico: items [{q, o:[...], a, why}] */
function quiz(root, items, titulo) {
  var i = 0, ok = 0, done = 0;
  items = items.map(function (it) { var ix = it.o.map(function (_, k) { return k; }); for (var k = ix.length - 1; k > 0; k--) { var j = Math.floor(Math.random() * (k + 1)), t = ix[k]; ix[k] = ix[j]; ix[j] = t; } return { q: it.q, o: ix.map(function (k) { return it.o[k]; }), a: ix.indexOf(it.a), why: it.why }; });
  root.innerHTML += '<div data-q></div><div class="out" data-out></div>';
  function draw() { var it = items[i % items.length];
    $(root, '[data-q]').innerHTML = '<p><b>' + (titulo || 'Pregunta') + ' ' + (i % items.length + 1) + '/' + items.length + '.</b> ' + it.q + '</p><div>' + it.o.map(function (o, j) { return btn(esc(o), 'data-j="' + j + '"'); }).join('') + '</div>';
    $$(root, '[data-j]').forEach(function (b) { b.addEventListener('click', function () { var j = +b.getAttribute('data-j'), bien = j === it.a; done++; if (bien) ok++;
      $(root, '[data-out]').innerHTML = (bien ? '✓ <b>Correcto.</b> ' : '✗ <b>No.</b> La respuesta es <b>' + esc(it.o[it.a]) + '</b>. ') + it.why + '<br><span class="muted">Aciertos: ' + ok + ' de ' + done + '</span> ' + btn('Siguiente →', 'data-next');
      $(root, '[data-next]').addEventListener('click', function () { i++; draw(); $(root, '[data-out]').innerHTML = ''; }); }); }); }
  draw();
}

/* explorador genérico: items [[nombre, {campo: texto}]], campos [[clave, etiqueta]] */
function explorador(root, etiqueta, items, campos) {
  root.innerHTML += '<div class="ctl">' + sel('i', etiqueta, items.map(function (x) { return x[0]; })) + '</div><div class="out" data-out></div>';
  wire(root, function () { var it = items[SV(root, 'i')];
    $(root, '[data-out]').innerHTML = '<b style="font-size:1.1em">' + esc(it[0]) + '</b>' + campos.map(function (c) { return it[1][c[0]] ? '<br><b>' + c[1] + ':</b> ' + it[1][c[0]] : ''; }).join(''); });
}
function E(v, d) { d = d || 0; var s = Math.abs(v).toFixed(d).split('.'); s[0] = s[0].replace(/\B(?=(\d{3})+(?!\d))/g, ' '); return (v < 0 ? '−' : '') + s.join(','); }
function num(root, k) { var x = parseFloat(String($(root, '[data-k="' + k + '"]').value).replace(',', '.')); return isFinite(x) ? x : 0; }
function inp(k, lab, v) { return '<label>' + lab + ' <input type="number" data-k="' + k + '" value="' + v + '" style="width:7em"></label>'; }
function svgw(w, h, s) { return '<svg viewBox="0 0 ' + w + ' ' + h + '" style="max-width:' + w + 'px;width:100%;display:block;margin:6px auto" role="img">' + s + '</svg>'; }
function T(x, y, s, c, sz, an, b) { return '<text x="' + x + '" y="' + y + '" font-size="' + (sz || 12) + '" text-anchor="' + (an || 'middle') + '" fill="' + (c || CSS.fg) + '"' + (b ? ' font-weight="700"' : '') + '>' + s + '</text>'; }
function tablaH(cab, filas) { return '<table style="border-collapse:collapse;margin:6px 0;font-size:.95em"><tr><th></th>' + cab.map(function (c) { return '<th style="padding:3px 10px;color:var(--tc)">' + c + '</th>'; }).join('') + '</tr>' + filas.map(function (f) { return '<tr><td style="padding:3px 8px;color:var(--muted);font-weight:700">' + f[0] + '</td>' + f.slice(1).map(function (x) { return '<td style="padding:3px 10px;border-top:1px solid var(--line)">' + x + '</td>'; }).join('') + '</tr>'; }).join('') + '</table>'; }
var D = Math.PI / 180;
function fr(v) { var s = E(v, 3); if (s.indexOf(',') >= 0) s = s.replace(/0+$/, '').replace(/,$/, ''); return s; }
var g0 = 9.8;
function bar(lab, v, max, c, u) { var w = Math.max(0, Math.min(100, 100 * v / (max || 1))); return '<div style="display:flex;align-items:center;gap:8px;margin:3px 0"><span style="width:11em;font-size:.92em">' + lab + '</span><span style="flex:1;background:var(--line);border-radius:6px;height:14px;overflow:hidden"><span style="display:block;height:100%;width:' + w.toFixed(1) + '%;background:' + c + '"></span></span><span style="width:6.5em;text-align:right">' + u + '</span></div>'; }
function sub(f) { return f.replace(/(\d+)/g, '<sub>$1</sub>'); }

/* 2 · gases */
S.gases = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('n', 'moles n', .2, 4, .1, 2) + slider('T', 'temperatura (K)', 100, 600, 10, 300) + slider('V', 'volumen (L)', 2, 30, .5, 10) + '</div><div data-svg></div><div class="out" data-out></div>';
  var seed = []; for (var i = 0; i < 60; i++) seed.push([Math.random(), Math.random(), Math.random() * 6.283]);
  wire(root, function () { var n = V(root, 'n'), Tk = V(root, 'T'), Vl = V(root, 'V'); O(root, 'n', fr(n)); O(root, 'T', Tk + ' K (' + (Tk - 273) + ' °C)'); O(root, 'V', fr(Vl));
    var p = n * 0.082 * Tk / Vl, bw = 40 + 160 * Vl / 30, s = '<rect x="10" y="20" width="' + bw + '" height="160" fill="none" stroke="' + CSS.fg + '" stroke-width="2"/>', np = Math.round(n * 15), L = 4 + 10 * Math.sqrt(Tk / 600);
    for (var i = 0; i < np; i++) { var x = 16 + seed[i][0] * (bw - 12), y = 26 + seed[i][1] * 148, a = seed[i][2];
      s += '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="3.5" fill="' + CSS.ac + '"/><line x1="' + x.toFixed(1) + '" y1="' + y.toFixed(1) + '" x2="' + (x + L * Math.cos(a)).toFixed(1) + '" y2="' + (y + L * Math.sin(a)).toFixed(1) + '" stroke="' + CSS.c4 + '" stroke-width="1.5"/>'; }
    var P = Plot(300, 200, [0, 31], [0, 20], 28); P.axes(); P.fn(function (v) { return n * 0.082 * Tk / v; }, CSS.c2, 2, false, 1, 31); P.dot(Vl, Math.min(p, 20), CSS.c4, 6); P.text(30, 18.5, 'p (atm)', CSS.mu, 'end'); P.text(29, 1, 'V (L)', CSS.mu, 'end');
    $(root, '[data-svg]').innerHTML = svgw(560, 200, s + '<g transform="translate(250,0)">' + P.s + '</g>');
    $(root, '[data-out]').innerHTML = 'p = nRT/V = ' + fr(n) + ' · 0,082 · ' + Tk + ' / ' + fr(Vl) + ' = <b>' + E(p, 2) + ' atm</b>' + (p > 20 ? ' (fuera de la gráfica)' : '') + '<br><span class="muted">Las flechas indican la rapidez media de las partículas, que crece con √T. La curva es la isoterma a ' + Tk + ' K.</span>'; });
};

/* 3 · configuración electrónica */
var SIMB = 'H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn'.split(' ');
var ORD = ['1s', '2s', '2p', '3s', '3p', '4s', '3d', '4p', '5s', '4d', '5p', '6s', '4f', '5d', '6p'], CAP = { s: 2, p: 6, d: 10, f: 14 };
S.configuracion = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('z', 'número atómico Z', 1, 86, 1, 26) + '</div><div class="out" data-out></div><div data-svg></div>';
  wire(root, function () { var z = V(root, 'z'), r = z, cf = [], i;
    for (i = 0; i < ORD.length && r > 0; i++) { var c = Math.min(r, CAP[ORD[i][1]]); cf.push([ORD[i], c]); r -= c; }
    var nmax = 0, last = cf[cf.length - 1]; cf.forEach(function (o) { nmax = Math.max(nmax, +o[0][0]); });
    var bl = last[0][1], ns = 0, np = 0, nd = 0; cf.forEach(function (o) { if (+o[0][0] === nmax && o[0][1] === 's') ns = o[1]; if (+o[0][0] === nmax && o[0][1] === 'p') np = o[1]; if (o[0][1] === 'd' && +o[0][0] === nmax - 1) nd = o[1]; });
    var gr = bl === 's' ? (z === 2 ? 18 : ns) : bl === 'p' ? 12 + np : bl === 'd' ? ns + nd : 3;
    var txtc = cf.map(function (o) { return o[0] + '<sup>' + o[1] + '</sup>'; }).join(' ');
    var exc = { 24: 'Excepción real: [Ar] 4s¹ 3d⁵ (subnivel d semilleno).', 29: 'Excepción real: [Ar] 4s¹ 3d¹⁰ (subnivel d lleno).', 42: 'Excepción real: [Kr] 5s¹ 4d⁵.', 47: 'Excepción real: [Kr] 5s¹ 4d¹⁰.', 79: 'Excepción real: [Xe] 4f¹⁴ 6s¹ 5d¹⁰.' };
    var s = '', x = 6;
    var vis = cf.slice(-3);
    vis.forEach(function (o) { var nOrb = CAP[o[0][1]] / 2, e = o[1]; s += T(x + nOrb * 17, 16, o[0], CSS.fg, 13, 'middle', true);
      for (var k = 0; k < nOrb; k++) { var up = e > k ? 1 : 0, dn = e > nOrb + k ? 1 : 0; s += '<rect x="' + (x + k * 34) + '" y="24" width="32" height="34" fill="none" stroke="' + CSS.mu + '"/>' + (up ? T(x + k * 34 + 10, 48, '↑', CSS.ac, 18, 'middle', true) : '') + (dn ? T(x + k * 34 + 22, 48, '↓', CSS.c4, 18, 'middle', true) : ''); }
      x += nOrb * 34 + 24; });
    var desap = 0; cf.forEach(function (o) { var nO = CAP[o[0][1]] / 2; desap += o[1] <= nO ? o[1] : 2 * nO - o[1]; });
    $(root, '[data-out]').innerHTML = '<b style="font-size:1.15em">' + SIMB[z - 1] + '</b> (Z = ' + z + ')<br>' + txtc + '<br>Periodo <b>' + nmax + '</b> · grupo <b>' + gr + '</b> · bloque <b>' + bl + '</b> · electrones desapareados: <b>' + desap + '</b>' + (exc[z] ? '<br><span class="muted">' + exc[z] + '</span>' : '');
    $(root, '[data-svg]').innerHTML = svgw(Math.max(x, 200), 64, s); });
};

/* 5 · estequiometría */

/* 6 · orgánica */
var PRE = ['met', 'et', 'prop', 'but', 'pent', 'hex'];

/* 7 · MRUA */
S.mrua = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('v', 'v₀ (m/s)', -10, 30, 1, 0) + slider('a', 'a (m/s²)', -5, 5, .5, 2) + slider('t', 't (s)', 0, 10, .1, 10) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var v0 = V(root, 'v'), a = V(root, 'a'), t = V(root, 't'); O(root, 'v', v0); O(root, 'a', fr(a)); O(root, 't', fr(t));
    var x = function (s) { return v0 * s + a * s * s / 2; }, v = function (s) { return v0 + a * s; }, xs = [], k;
    for (k = 0; k <= 100; k++) xs.push(x(k / 10)); var xmin = Math.min.apply(null, xs.concat([0])), xmax = Math.max.apply(null, xs.concat([10]));
    var P1 = Plot(260, 190, [0, 10], [xmin, xmax], 26).axes().fn(x, CSS.ac, 2.5, false, 0, 10).dot(t, x(t), CSS.c4, 5).text(10, xmax, 'x (m)', CSS.mu, 'end');
    var vs = [v(0), v(10), 0], vmin = Math.min.apply(null, vs) - 1, vmax = Math.max.apply(null, vs) + 1;
    var P2 = Plot(260, 190, [0, 10], [vmin, vmax], 26).axes().fn(v, CSS.c2, 2.5, false, 0, 10).dot(t, v(t), CSS.c4, 5).text(10, vmax, 'v (m/s)', CSS.mu, 'end');
    var cx = 20 + 500 * (x(t) - xmin) / (xmax - xmin || 1);
    var road = '<line x1="20" y1="232" x2="520" y2="232" stroke="' + CSS.mu + '" stroke-width="2"/><rect x="' + (cx - 14).toFixed(1) + '" y="216" width="28" height="12" rx="4" fill="' + CSS.ac + '"/><circle cx="' + (cx - 7).toFixed(1) + '" cy="230" r="4" fill="' + CSS.fg + '"/><circle cx="' + (cx + 7).toFixed(1) + '" cy="230" r="4" fill="' + CSS.fg + '"/>';
    $(root, '[data-svg]').innerHTML = svgw(540, 240, P1.s + '<g transform="translate(275,0)">' + P2.s + '</g>' + road);
    var tp = a !== 0 ? -v0 / a : NaN;
    $(root, '[data-out]').innerHTML = 'x(' + fr(t) + ') = ' + fr(v0) + '·' + fr(t) + ' + ½·' + fr(a) + '·' + fr(t) + '² = <b>' + E(x(t), 2) + ' m</b> · v = <b>' + E(v(t), 2) + ' m/s</b> (' + E(v(t) * 3.6, 1) + ' km/h)' +
      (tp > 0 && tp <= 10 ? '<br><span class="muted">En t = ' + E(tp, 2) + ' s la velocidad es cero: el móvil se para y da la vuelta (cambia la pendiente de x-t).</span>' : ''); });
};

/* 9 · plano inclinado */

/* 10 · muelle */
var PLAN = [['Tierra', 9.8], ['Luna', 1.62], ['Marte', 3.71], ['Júpiter', 24.8]];
S.muelle = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('k', 'constante k (N/m)', 50, 500, 10, 200) + slider('m', 'masa colgada (kg)', 0, 5, .1, 2) + sel('p', 'Planeta', PLAN.map(function (p) { return p[0] + ' (g = ' + E(p[1], 2) + ')'; })) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var k = V(root, 'k'), m = V(root, 'm'), pl = PLAN[SV(root, 'p')], F = m * pl[1], dx = F / k; O(root, 'k', k); O(root, 'm', fr(m));
    var L0 = 60, Lp = L0 + Math.min(dx, 1.2) * 120, s = '<line x1="20" y1="14" x2="140" y2="14" stroke="' + CSS.fg + '" stroke-width="4"/>', d = 'M80 14', nz = 12;
    for (var i = 1; i <= nz; i++) d += ' L' + (i % 2 ? 68 : 92) + ' ' + (14 + Lp * i / (nz + 1)).toFixed(1);
    d += ' L80 ' + (14 + Lp).toFixed(1); s += '<path d="' + d + '" fill="none" stroke="' + CSS.ac + '" stroke-width="2.5"/>';
    var bs = 14 + 10 * Math.sqrt(m + .2); s += '<rect x="' + (80 - bs / 2) + '" y="' + (14 + Lp) + '" width="' + bs + '" height="' + bs + '" fill="' + CSS.c4 + '" fill-opacity=".5" stroke="' + CSS.c4 + '"/>';
    s += '<line x1="120" y1="' + (14 + L0) + '" x2="150" y2="' + (14 + L0) + '" stroke="' + CSS.mu + '" stroke-dasharray="4 3"/>' + T(154, 18 + L0, 'sin carga', CSS.mu, 11, 'start');
    var Fm = 5 * 24.8, P = Plot(300, 230, [0, Math.max(1.3 * dx, .3)], [0, Math.max(1.3 * F, 10)], 30).axes().fn(function (x) { return k * x; }, CSS.ac, 2.5).dot(dx, F, CSS.c4, 6).text(Math.max(1.3 * dx, .3), Math.max(1.3 * F, 10) * .94, 'F (N)', CSS.mu, 'end');
    $(root, '[data-svg]').innerHTML = svgw(540, 240, s + '<g transform="translate(230,0)">' + P.s + '</g>');
    $(root, '[data-out]').innerHTML = 'Peso en ' + pl[0] + ': P = ' + fr(m) + ' · ' + E(pl[1], 2) + ' = <b>' + E(F, 2) + ' N</b><br>Alargamiento: Δx = P/k = <b>' + E(dx * 100, 1) + ' cm</b>' + (dx > 1.2 ? ' <span class="muted">(el dibujo se corta: en la realidad se superaría el límite elástico)</span>' : '') + '<br><span class="muted">La masa es la misma en todos los planetas; el peso no. La pendiente de la recta F-Δx es k.</span>'; });
};

/* 11 · montaña rusa */
function pista(x) { return x < 5 ? 20 - 18 * (1 - Math.cos(x * Math.PI / 5)) / 2 : 2 + 8 * (1 - Math.cos((x - 5) * Math.PI / 5)) / 2; }
S.montana = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('x', 'posición', 0, 10, .1, 5) + slider('m', 'masa (kg)', 100, 1000, 50, 500) + slider('r', 'rozamiento (N)', 0, 600, 20, 0) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var x = V(root, 'x'), m = V(root, 'm'), fr_ = V(root, 'r'); O(root, 'x', fr(x)); O(root, 'm', m); O(root, 'r', fr_);
    var esc = 4, L = 0, px = 0, py = pista(0), n = Math.round(x * 50), stop = null, E0 = m * g0 * 20;
    for (var i = 1; i <= n; i++) { var xx = i / 50, yy = pista(xx); L += Math.hypot((xx - px) * esc, yy - py); px = xx; py = yy;
      if (stop === null && E0 - fr_ * L - m * g0 * yy < 0) stop = xx - .02; }
    var h = pista(x), Ed = fr_ * L, Ep = m * g0 * h, Ec = E0 - Ep - Ed;
    var P = Plot(540, 220, [0, 10], [0, 22], 26).axes().fn(pista, CSS.fg, 3);
    if (stop !== null) { P.dot(stop, pista(stop), CSS.c6, 8); } else P.dot(x, h, CSS.ac, 8);
    $(root, '[data-svg]').innerHTML = P.svg('Montaña rusa');
    var out = stop !== null ? '<b>La vagoneta no llega aquí</b>: se queda sin energía cinética antes (punto rojo), y vuelve hacia atrás.' :
      'Altura ' + E(h, 1) + ' m · velocidad <b>' + E(Math.sqrt(2 * Math.max(Ec, 0) / m), 2) + ' m/s</b> (' + E(3.6 * Math.sqrt(2 * Math.max(Ec, 0) / m), 0) + ' km/h)';
    $(root, '[data-out]').innerHTML = out + '<br>' + bar('Potencial', Ep, E0, CSS.c3, E(Ep / 1000, 1) + ' kJ') + bar('Cinética', Math.max(Ec, 0), E0, CSS.ac, E(Math.max(Ec, 0) / 1000, 1) + ' kJ') + bar('Disipada (calor)', Math.min(Ed, E0), E0, CSS.c6, E(Ed / 1000, 1) + ' kJ') +
      '<span class="muted">Energía inicial: m·g·20 = ' + E(E0 / 1000, 1) + ' kJ. Recorrido sobre la pista: ' + E(L, 1) + ' m. Sin rozamiento, la velocidad no depende de la masa.</span>'; });
};

/* · velocidad de reacción */
S.reaccion = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('t', 'temperatura (°C)', 0, 80, 5, 20) + slider('c', 'concentración del ácido (mol/L)', 0.1, 2, 0.1, 1) + sel('s', 'Mármol', ['en un trozo', 'en trocitos', 'en polvo']) + sel('k', 'Catalizador', ['no', 'sí']) + '</div><div data-out></div>';
  wire(root, function () { var t = V(root, 't'), c = V(root, 'c'), s = SV(root, 's'), k = SV(root, 'k'); O(root, 't', t); O(root, 'c', fr(c));
    var v = c * Math.pow(2, (t - 20) / 10) * [1, 3, 9][s] * (k ? 4 : 1), tm = 120 / v;
    $(root, '[data-out]').innerHTML = '<div class="out">' + bar('velocidad relativa', Math.min(v, 60), 60, CSS.c4, E(v, 1) + ' ×') + bar('tiempo hasta acabar', Math.min(tm, 300), 300, CSS.c2, (tm < 60 ? E(tm, 0) + ' s' : E(tm / 60, 1) + ' min')) +
      'Reacción: CaCO₃ + 2 HCl → CaCl₂ + CO₂ + H₂O (el mármol burbujea).<br>' +
      'Cada 10 °C más, la velocidad se duplica aproximadamente: hay más choques y más energéticos. Más concentración = más choques. Trocear aumenta la superficie de contacto. El catalizador baja la energía de activación y no se gasta.</div>'; });
};
/* · escala de pH */
S.ph = function (root) {
  var L = [['Ácido del estómago', 1.5, 'muy ácido; ayuda a digerir'], ['Zumo de limón', 2.4, 'ácido cítrico'], ['Vinagre', 2.9, 'ácido acético'], ['Refresco de cola', 2.5, 'ácido fosfórico'], ['Café', 5, 'ligeramente ácido'],
    ['Lluvia normal', 5.6, 'CO₂ disuelto la acidifica un poco'], ['Leche', 6.6, 'casi neutra'], ['Agua pura', 7, 'neutra a 25 °C'], ['Sangre', 7.4, 'ligeramente básica; el cuerpo la regula'], ['Agua de mar', 8.1, 'ligeramente básica'],
    ['Bicarbonato en agua', 8.3, 'base débil: antiácido'], ['Jabón', 10, 'básico'], ['Amoniaco doméstico', 11.5, 'base: ¡no mezclar con lejía!'], ['Lejía', 12.5, 'muy básica y corrosiva']];
  root.innerHTML += '<div class="ctl">' + sel('i', 'Sustancia', L.map(function (x) { return x[0]; })) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var it = L[SV(root, 'i')], p = it[1], s = '';
    var cols = ['#d7301f', '#e34a33', '#f16913', '#fd8d3c', '#fdae6b', '#e6c229', '#b8d63b', '#4daf4a', '#41ab5d', '#2b8cbe', '#3f6fb5', '#5e4fa2', '#6a3d9a', '#54278f'];
    for (var i = 0; i < 14; i++) s += '<rect x="' + (20 + i * 35) + '" y="30" width="35" height="34" fill="' + cols[i] + '" opacity=".85"/>' + T(37 + i * 35, 82, i, CSS.fg, 11);
    var x = 20 + p * 35; s += '<path d="M' + x + ' 26 l-7 -12 h14 z" fill="' + CSS.fg + '"/>' + T(x, 10, it[0], CSS.fg, 11.5, 'middle', true);
    s += T(20, 102, 'ácido', '#d7301f', 12, 'start', true) + T(265, 102, 'neutro', '#4daf4a', 12, 'middle', true) + T(510, 102, 'básico', '#54278f', 12, 'end', true);
    $(root, '[data-svg]').innerHTML = svgw(530, 110, s);
    $(root, '[data-out]').innerHTML = '<b>' + it[0] + '</b>: pH ≈ ' + E(p, 1) + ' · ' + (p < 7 ? 'ácido' : (p > 7 ? 'básico' : 'neutro')) + ' (' + it[2] + ').<br>Cada unidad de pH supone 10 veces más o menos iones H⁺: pH 3 es diez veces más ácido que pH 4.'; });
};
/* · flotación (Arquímedes) */

/* 1 · medida y error */
S.medida = function (root) {
  var med = [], VERD = 29.70;
  root.innerHTML += '<div class="ctl">' + sel('i', 'Instrumento', ['regla (sensibilidad 1 mm)', 'cinta métrica gastada (2 mm)', 'calibre (0,1 mm)']) + btn('Medir el folio', 'data-m') + btn('Borrar', 'data-b') + '</div><div data-svg></div><div class="out" data-out></div>';
  function draw() { var i = SV(root, 'i'), sen = [0.1, 0.2, 0.01][i];
    if (!med.length) { $(root, '[data-svg]').innerHTML = ''; $(root, '[data-out]').innerHTML = 'Pulsa «Medir» varias veces. El valor verdadero del lado largo de un folio A4 es 29,70 cm.'; return; }
    var m = med.reduce(function (a, b) { return a + b; }, 0) / med.length, ea = Math.abs(m - VERD), er = ea / VERD * 100, s = '', x = function (v) { return 20 + (v - 29.2) * 360; };
    s += '<line x1="20" y1="60" x2="380" y2="60" stroke="' + CSS.fg + '"/>' + '<line x1="' + x(VERD) + '" y1="20" x2="' + x(VERD) + '" y2="80" stroke="' + CSS.c6 + '" stroke-width="2"/>' + T(x(VERD), 15, 'verdadero', CSS.c6, 11);
    med.forEach(function (v, k) { s += '<circle cx="' + x(v) + '" cy="' + (55 - (k % 5) * 6) + '" r="4" fill="' + CSS.ac + '" opacity=".7"/>'; });
    s += '<line x1="' + x(m) + '" y1="40" x2="' + x(m) + '" y2="85" stroke="' + CSS.c4 + '" stroke-width="2" stroke-dasharray="4 3"/>' + T(x(m), 98, 'media', CSS.c4, 11);
    $(root, '[data-svg]').innerHTML = svgw(400, 104, s);
    $(root, '[data-out]').innerHTML = 'Medidas: ' + med.map(function (v) { return E(v, sen < .1 ? 2 : 1); }).join('; ') + ' cm<br>Media: <b>' + E(m, 2) + ' cm</b> · error absoluto: <b>' + E(ea, 2) + ' cm</b> · error relativo: <b>' + E(er, 2) + ' %</b>' +
      '<br><span class="muted">' + (i === 1 ? 'La cinta está gastada: mide siempre de más (error sistemático). Repetir no lo corrige; hay que calibrar.' : 'Con más medidas, la media se acerca al valor verdadero: los errores aleatorios se compensan.') + '</span>'; }
  $(root, '[data-m]').addEventListener('click', function () { var i = SV(root, 'i'), sen = [0.1, 0.2, 0.01][i], sis = i === 1 ? 0.3 : 0, ale = [0.12, 0.2, 0.02][i];
    var v = VERD + sis + (Math.random() + Math.random() + Math.random() - 1.5) * ale * 1.6; med.push(Math.round(v / sen) * sen); draw(); });
  $(root, '[data-b]').addEventListener('click', function () { med = []; draw(); });
  $(root, '[data-k="i"]').addEventListener('input', function () { med = []; draw(); }); draw();
};

/* 2 · gases */
S.gases = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('v', 'volumen (L)', 1, 10, .5, 5) + slider('t', 'temperatura (°C)', -50, 200, 5, 25) + '</div><div data-svg></div><div class="out" data-out></div>';
  var pts = []; for (var i = 0; i < 30; i++) pts.push([Math.random(), Math.random(), Math.random() * 2 * Math.PI]);
  var anim = null, last = 0;
  function frame(ts) { if (!root.isConnected) return; var v = V(root, 'v'), t = V(root, 't'), Tk = t + 273, P = 1 * 5 / v * Tk / 298, w = 40 + v * 30, sp = Math.sqrt(Tk / 300) * .008, s = '';
    s += '<rect x="20" y="20" width="' + w + '" height="120" fill="none" stroke="' + CSS.fg + '" stroke-width="2"/><rect x="' + (20 + w) + '" y="16" width="8" height="128" fill="' + CSS.mu + '"/><line x1="' + (28 + w) + '" y1="80" x2="' + (60 + w) + '" y2="80" stroke="' + CSS.mu + '" stroke-width="4"/>';
    pts.forEach(function (p) { p[0] += Math.cos(p[2]) * sp; p[1] += Math.sin(p[2]) * sp * 2; if (p[0] < 0 || p[0] > 1) { p[2] = Math.PI - p[2]; p[0] = Math.max(0, Math.min(1, p[0])); } if (p[1] < 0 || p[1] > 1) { p[2] = -p[2]; p[1] = Math.max(0, Math.min(1, p[1])); }
      s += '<circle cx="' + (26 + p[0] * (w - 12)) + '" cy="' + (26 + p[1] * 108) + '" r="4" fill="' + (t > 100 ? CSS.c4 : t < 0 ? CSS.c2 : CSS.ac) + '"/>'; });
    $(root, '[data-svg]').innerHTML = svgw(420, 160, s);
    if (ts - last > 200) { last = ts; $(root, '[data-out]').innerHTML = 'n constante · T = ' + t + ' °C = <b>' + Tk + ' K</b> · V = <b>' + E(v, 1) + ' L</b> → P = <b>' + E(P, 2) + ' atm</b><br>P · V / T = ' + E(P * v / Tk, 4) + ' (constante: la ley combinada se cumple)<br><span class="muted">Más temperatura: partículas más rápidas, más choques. Menos volumen: más choques por unidad de pared. Partimos de 5 L a 1 atm y 25 °C.</span>'; }
    anim = requestAnimationFrame(frame); }
  wire(root, function () { O(root, 'v', E(V(root, 'v'), 1)); O(root, 't', V(root, 't')); });
  if (window.requestAnimationFrame) anim = requestAnimationFrame(frame);
};

/* 9 · muelle */
S.muelle = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('m', 'masa colgada (g)', 0, 1000, 50, 200) + slider('k', 'constante k (N/m)', 10, 100, 5, 40) + sel('p', 'Lugar', ['Tierra (9,8 N/kg)', 'Luna (1,6 N/kg)', 'Marte (3,7 N/kg)', 'Júpiter (24,8 N/kg)']) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var m = V(root, 'm'), k = V(root, 'k'), g = [9.8, 1.6, 3.7, 24.8][SV(root, 'p')]; O(root, 'm', m); O(root, 'k', k);
    var P = m / 1000 * g, dl = P / k, lim = 0.25, roto = dl > lim, L0 = 60, L = L0 + Math.min(dl, .35) * 400, s = '', n = 12;
    s += '<line x1="80" y1="10" x2="160" y2="10" stroke="' + CSS.fg + '" stroke-width="3"/>';
    var path = 'M120,10'; for (var i = 1; i <= n; i++) path += ' L' + (i % 2 ? 108 : 132) + ',' + (10 + L * i / n); path += ' L120,' + (10 + L);
    s += '<path d="' + path + '" fill="none" stroke="' + (roto ? CSS.c4 : CSS.ac) + '" stroke-width="2"/>';
    if (m) s += '<rect x="100" y="' + (10 + L) + '" width="40" height="' + (12 + m / 40) + '" fill="' + CSS.mu + '"/>';
    for (var c = 0; c <= 30; c += 5) s += '<line x1="190" y1="' + (10 + L0 + c * 4) + '" x2="200" y2="' + (10 + L0 + c * 4) + '" stroke="' + CSS.mu + '"/>' + T(205, 14 + L0 + c * 4, c + ' cm', CSS.mu, 10, 'start');
    $(root, '[data-svg]').innerHTML = svgw(300, 260, s);
    $(root, '[data-out]').innerHTML = 'Peso: P = m · g = ' + E(m / 1000, 2) + ' · ' + E(g, 1) + ' = <b>' + E(P, 2) + ' N</b><br>Alargamiento: Δl = F / k = <b>' + E(dl * 100, 1) + ' cm</b>' +
      (roto ? '<br>✗ Supera el límite de elasticidad (25 cm): el muelle queda deformado.' : '<br><span class="muted">La masa (' + m + ' g) es la misma en cualquier planeta; el peso, no.</span>'); });
};

/* 10 · circuito */
S.circuito = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('t', 'Conexión', ['serie', 'paralelo']) + slider('v', 'pila (V)', 1.5, 24, 1.5, 9) + slider('a', 'R₁ (Ω)', 1, 100, 1, 10) + slider('b', 'R₂ (Ω)', 1, 100, 1, 20) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var par = SV(root, 't') === 1, v = V(root, 'v'), a = V(root, 'a'), b = V(root, 'b'); O(root, 'v', E(v, 1)); O(root, 'a', a); O(root, 'b', b);
    var R = par ? a * b / (a + b) : a + b, I = v / R, Ia = par ? v / a : I, Ib = par ? v / b : I, Va = Ia * a, Vb = Ib * b, s = '';
    var res = function (x, y, t, i) { return '<rect x="' + (x - 22) + '" y="' + (y - 9) + '" width="44" height="18" fill="var(--bg)" stroke="' + CSS.fg + '" stroke-width="2"/>' + T(x, y - 14, t, CSS.fg, 11) + '<circle cx="' + x + '" cy="' + (y + 22) + '" r="' + Math.min(14, 3 + i * 6) + '" fill="#facc15" opacity="' + Math.min(1, .2 + i * .6) + '"/>'; };
    s += '<line x1="40" y1="40" x2="40" y2="140" stroke="' + CSS.fg + '" stroke-width="2"/>' + '<line x1="30" y1="85" x2="50" y2="85" stroke="' + CSS.fg + '" stroke-width="3"/><line x1="34" y1="95" x2="46" y2="95" stroke="' + CSS.fg + '" stroke-width="3"/>' + T(22, 92, E(v, 1) + ' V', CSS.fg, 11, 'end');
    if (!par) { s += '<polyline points="40,40 360,40 360,140 40,140" fill="none" stroke="' + CSS.fg + '" stroke-width="2"/>' + res(150, 40, 'R₁', Ia) + res(260, 40, 'R₂', Ib); }
    else { s += '<polyline points="40,40 360,40 360,140 40,140" fill="none" stroke="' + CSS.fg + '" stroke-width="2"/><line x1="120" y1="40" x2="120" y2="140" stroke="' + CSS.fg + '" stroke-width="2"/><line x1="280" y1="40" x2="280" y2="140" stroke="' + CSS.fg + '" stroke-width="2"/>';
      s += res(200, 40, 'R₁', Ia) + res(200, 140, 'R₂', Ib); }
    $(root, '[data-svg]').innerHTML = svgw(400, 180, s);
    $(root, '[data-out]').innerHTML = 'Resistencia equivalente: <b>' + E(R, 2) + ' Ω</b>' + (par ? ' (1/R = 1/' + a + ' + 1/' + b + ')' : ' (' + a + ' + ' + b + ')') + ' · intensidad total: <b>' + E(I, 3) + ' A</b>' +
      '<br>R₁: ' + E(Va, 2) + ' V, ' + E(Ia, 3) + ' A, ' + E(Va * Ia, 2) + ' W · R₂: ' + E(Vb, 2) + ' V, ' + E(Ib, 3) + ' A, ' + E(Vb * Ib, 2) + ' W' +
      '<br><span class="muted">' + (par ? 'En paralelo, cada resistencia recibe el voltaje de la pila; la menor deja pasar más corriente.' : 'En serie, la corriente es la misma y el voltaje se reparte: la mayor resistencia se lleva más.') + ' El brillo amarillo indica la corriente.</span>'; });
};

/* 3 · concentración de una disolución */
S.concentracion = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('s', 'Soluto', ['Sal común (solubilidad ≈ 360 g/L)', 'Azúcar (≈ 2 000 g/L)', 'Sulfato de cobre (≈ 320 g/L, azul)']) + slider('m', 'Masa de soluto (g)', 0, 500, 5, 30) + slider('v', 'Volumen de disolución (mL)', 100, 1000, 50, 500) + '</div><div data-svg></div><div class="out" data-out></div>';
  var SOL = [360, 2000, 320];
  wire(root, function () { var s = SV(root, 's'), m = V(root, 'm'), v = V(root, 'v'); O(root, 'm', m); O(root, 'v', v);
    var c = m / (v / 1000), sat = c > SOL[s], disu = Math.min(m, SOL[s] * v / 1000), resto = m - disu, h = 30 + v / 1000 * 120;
    var col = s === 2 ? 'rgba(37,99,235,' + Math.min(.85, .1 + c / SOL[2] * .75) + ')' : 'rgba(148,163,184,' + Math.min(.35, .05 + c / 2000) + ')';
    var g = '<rect x="150" y="' + (180 - h) + '" width="100" height="' + h + '" fill="' + col + '"/><path d="M146 20 V184 H254 V20" fill="none" stroke="' + CSS.fg + '" stroke-width="2"/>' + (resto > 0 ? '<rect x="152" y="' + (180 - Math.min(30, resto / 10)) + '" width="96" height="' + Math.min(30, resto / 10) + '" fill="' + CSS.mu + '"/>' : '') +
      '<text x="262" y="' + (186 - h) + '" font-size="12" fill="' + CSS.mu + '">' + v + ' mL</text>';
    $(root, '[data-svg]').innerHTML = '<svg viewBox="0 0 400 200" style="width:100%;max-width:400px;display:block;margin:auto">' + g + '</svg>';
    $(root, '[data-out]').innerHTML = 'c = ' + E(m) + ' g / ' + E(v / 1000, 3) + ' L = <b>' + E(sat ? SOL[s] : c, 1) + ' g/L</b>' + (sat ? '<br>⚠ <b>Disolución saturada</b>: solo se disuelven ' + E(disu, 1) + ' g; quedan ' + E(resto, 1) + ' g en el fondo. Calentar suele aumentar la solubilidad.' : '') +
      '<p class="muted">Solubilidades aproximadas a 20 °C. El agua de mar tiene unos 35 g/L de sales; la del Mar Menor, algo más.</p>'; });
};

/* 9 · reflexión y refracción */
S.rayos = function (root) {
  var M = [['Agua', 1.33], ['Vidrio', 1.5], ['Diamante', 2.42], ['Aire', 1]];
  root.innerHTML += '<div class="ctl">' + slider('i', 'Ángulo de incidencia (°)', 0, 85, 1, 40) + sel('m', 'Segundo medio', M.map(function (x) { return x[0] + ' (n = ' + E(x[1], 2) + ')'; })) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var i = V(root, 'i'), m = M[SV(root, 'm')], D = Math.PI / 180, r = Math.asin(Math.sin(i * D) / m[1]) / D; O(root, 'i', i);
    var cx = 200, cy = 130, L = 110;
    function ray(a, dir, col, dash) { var x = cx + dir[0] * L * Math.sin(a * D), y = cy + dir[1] * L * Math.cos(a * D); return '<line x1="' + cx + '" y1="' + cy + '" x2="' + x + '" y2="' + y + '" stroke="' + col + '" stroke-width="3"' + (dash ? ' stroke-dasharray="6 4"' : '') + '/>'; }
    var g = '<rect x="0" y="130" width="400" height="120" fill="' + CSS.c2 + '" opacity=".15"/><line x1="0" y1="130" x2="400" y2="130" stroke="' + CSS.fg + '"/><line x1="200" y1="10" x2="200" y2="250" stroke="' + CSS.mu + '" stroke-dasharray="4 4"/>' +
      ray(i, [-1, -1], CSS.ac) + ray(i, [1, -1], CSS.c6, true) + ray(r, [1, 1], CSS.c4) + '<text x="10" y="120" font-size="12" fill="' + CSS.mu + '">Aire (n = 1)</text><text x="10" y="150" font-size="12" fill="' + CSS.mu + '">' + m[0] + '</text>';
    $(root, '[data-svg]').innerHTML = '<svg viewBox="0 0 400 250" style="width:100%;max-width:420px;display:block;margin:auto">' + g + '</svg>';
    $(root, '[data-out]').innerHTML = 'Incidencia: <b>' + i + '°</b> · reflexión: <b>' + i + '°</b> (siempre igual) · refracción: <b>' + E(r, 1) + '°</b><br>' +
      (m[1] > 1 ? 'El rayo refractado se <b>acerca a la normal</b> porque la luz va más despacio en el ' + m[0].toLowerCase() + ' (unos ' + E(300000 / m[1]) + ' km/s).' : 'Mismo medio: la luz sigue recta.') +
      '<p class="muted">Línea discontinua verde: rayo reflejado. El índice de refracción n compara la velocidad de la luz en el vacío con la del medio.</p>'; });
};

/* 10 · eco y tormentas */
S.eco = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('c', 'Situación', ['Eco en una pared (ida y vuelta)', 'Trueno de una tormenta (solo ida)']) + sel('m', 'Medio', ['Aire (340 m/s)', 'Agua (1 500 m/s)']) + slider('t', 'Tiempo (s)', .1, 10, .1, 1.2) + '</div><div class="out" data-out></div>';
  wire(root, function () { var c = SV(root, 'c'), v = SV(root, 'm') ? 1500 : 340, t = V(root, 't'); O(root, 't', E(t, 1));
    var d = c ? v * t : v * t / 2;
    $(root, '[data-out]').innerHTML = (c ? 'd = v · t = ' + v + ' · ' + E(t, 1) : 'd = v · t / 2 = ' + v + ' · ' + E(t, 1) + ' / 2') + ' = <b>' + E(d) + ' m</b> (' + E(d / 1000, 2) + ' km)<br>' +
      (c ? (t <= 3 ? 'La tormenta está muy cerca: busca refugio en un edificio o un coche.' : 'Regla rápida: segundos ÷ 3 ≈ km en el aire.') : (d < 17 ? 'Por debajo de unos 17 m el eco se confunde con el sonido original (reverberación).' : 'Se oye un eco separado del grito.')) +
      '<p class="muted">El sonido no se propaga en el vacío. En los sólidos es todavía más rápido (unos 5 000 m/s en el acero).</p>'; });
};

})();
