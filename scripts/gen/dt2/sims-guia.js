/* Simuladores propios de Dibujo Técnico II. Se registran en window.AE_SIMS
   y usan los ayudantes de comun/sims.js (window.AE_SIMS_H). */
(function () {
'use strict';
var H = window.AE_SIMS_H, S = window.AE_SIMS; if (!H || !S) return;
var N = H.N, $ = H.$, $$ = H.$$, slider = H.slider, V = H.V, O = H.O, CSS = H.CSS;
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

/* 1 · ¿antes o después? */

function G(w, h, b) { return '<svg viewBox="0 0 ' + w + ' ' + h + '" style="width:100%;max-width:' + w + 'px;display:block;margin:6px auto" font-family="inherit">' + b + '</svg>'; }
function L(x1, y1, x2, y2, c, w, d) { return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke="' + c + '" stroke-width="' + (w || 1.6) + '"' + (d ? ' stroke-dasharray="' + d + '"' : '') + '/>'; }
function Ci(x, y, r, c, w, d, f) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + Math.abs(r).toFixed(1) + '" fill="' + (f || 'none') + '" stroke="' + c + '" stroke-width="' + (w || 1.6) + '"' + (d ? ' stroke-dasharray="' + d + '"' : '') + '/>'; }
function Pt(x, y, t, c, dx, dy) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="3.5" fill="' + c + '"/>' + (t ? '<text x="' + (x + (dx || 6)).toFixed(1) + '" y="' + (y + (dy || -6)).toFixed(1) + '" fill="' + c + '" font-size="12" font-weight="700">' + t + '</text>' : ''); }
function Tx(x, y, t, c, s, a) { return '<text x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" fill="' + (c || CSS.fg) + '" font-size="' + (s || 12) + '" text-anchor="' + (a || 'middle') + '">' + t + '</text>'; }
function Po(pts, c, f, op) { return '<polygon points="' + pts.map(function (p) { return p[0].toFixed(1) + ',' + p[1].toFixed(1); }).join(' ') + '" fill="' + (f || 'none') + '" fill-opacity="' + (op || .15) + '" stroke="' + c + '" stroke-width="1.8"/>'; }
function f1(v) { return (Math.abs(v) < 1 ? Math.round(v * 1000) / 1000 : Math.round(v * 10) / 10).toLocaleString('es-ES'); }

/* 1 · potencia */
S.potencia = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('d', 'distancia OP', 0, 160, 1, 120) + slider('a', 'ángulo de la secante (°)', -40, 40, 1, 12) + '</div><div data-g></div><div class="out" data-out></div>';
  wire(root, function () { var d = V(root, 'd'), ang = V(root, 'a') * Math.PI / 180; O(root, 'd', d); O(root, 'a', V(root, 'a'));
    var r = 60, Ox = 250, Oy = 110, Px = Ox - d, Py = Oy, ux = Math.cos(ang), uy = -Math.sin(ang);
    var fx = Px - Ox, fy = Py - Oy, bq = 2 * (ux * fx + uy * fy), cq = fx * fx + fy * fy - r * r, D = bq * bq - 4 * cq;
    var b = Ci(Ox, Oy, r, CSS.ac, 2) + Pt(Ox, Oy, 'O', CSS.ac) + Pt(Px, Py, 'P', CSS.fg, -14, -6), pot = d * d - r * r, h = '';
    if (D >= 0) { var t1 = (-bq - Math.sqrt(D)) / 2, t2 = (-bq + Math.sqrt(D)) / 2, A = [Px + t1 * ux, Py + t1 * uy], B = [Px + t2 * ux, Py + t2 * uy];
      b += L(Px - 30 * ux, Py - 30 * uy, B[0] + 30 * ux, B[1] + 30 * uy, CSS.c4, 1.6) + Pt(A[0], A[1], 'A', CSS.c4) + Pt(B[0], B[1], 'B', CSS.c4);
      h += 'PA = ' + f1(t1) + ' · PB = ' + f1(t2) + ' → <b>PA · PB = ' + f1(t1 * t2) + '</b><br>';
    } else h += 'La secante no corta a la circunferencia: gira la recta.<br>';
    if (d > r) { var tl = Math.sqrt(pot), an = Math.asin(r / d), Tx_ = Px + tl * Math.cos(an), Ty = Py - tl * Math.sin(an); b += L(Px, Py, Tx_, Ty, CSS.c6, 2) + Pt(Tx_, Ty, 'T', CSS.c6); h += 'PT = ' + f1(tl) + ' → PT² = ' + f1(pot) + '<br>'; }
    h += 'd² − r² = ' + d + '² − 60² = <b>' + f1(pot) + '</b> ' + (pot > 0 ? '(P exterior: potencia positiva)' : pot < 0 ? '(P interior: potencia negativa; PA y PB tienen sentidos opuestos)' : '(P en la circunferencia)');
    $(root, '[data-g]').innerHTML = G(440, 220, b); $(root, '[data-out]').innerHTML = h; });
};

/* 2 · PPR */
S.ppr = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('ax', 'A: x', 120, 300, 1, 170) + slider('ay', 'A: altura', 20, 140, 1, 100) + slider('bx', 'B: x', 120, 300, 1, 220) + slider('by', 'B: altura', 10, 140, 1, 40) + '</div><div data-g></div><div class="out" data-out></div>';
  wire(root, function () { var yr = 260, A = [V(root, 'ax'), yr - V(root, 'ay')], B = [V(root, 'bx'), yr - V(root, 'by')]; ['ax', 'ay', 'bx', 'by'].forEach(function (k) { O(root, k, V(root, k)); });
    var b = L(10, yr, 430, yr, CSS.fg, 2) + Tx(424, yr - 6, 'r', CSS.fg, 13, 'end'), h = '';
    var sols = [];
    if (Math.abs(A[1] - B[1]) < .5) { sols = [(A[0] + B[0]) / 2]; h = 'AB es paralela a r: una sola solución, con T en la mediatriz de AB.'; }
    else { var t = (yr - A[1]) / (B[1] - A[1]), M = [A[0] + t * (B[0] - A[0]), yr], MA = Math.hypot(M[0] - A[0], M[1] - A[1]), MB = Math.hypot(M[0] - B[0], M[1] - B[1]), mt = Math.sqrt(MA * MB);
      if (t > 0 && t < 1) { h = 'A y B están a lados distintos de r: no hay solución.'; }
      else { sols = [M[0] - mt, M[0] + mt]; b += L(A[0], A[1], M[0], M[1], CSS.mu, 1, '4 3') + Pt(M[0], M[1], 'M', CSS.c6, 4, 16);
        h = 'MA = ' + f1(MA) + ' · MB = ' + f1(MB) + ' → <b>MT = √(MA·MB) = ' + f1(mt) + '</b>'; } }
    sols.forEach(function (Tx0, i) { var cy = (yr * yr - A[1] * A[1] - (Tx0 - A[0]) * (Tx0 - A[0])) / (2 * yr - 2 * A[1]), R = yr - cy, c = i ? CSS.c4 : CSS.ac;
      b += Ci(Tx0, cy, R, c, 2) + Pt(Tx0, yr, 'T' + (i + 1), c, -8, 16) + Pt(Tx0, cy, '', c); });
    b += Pt(A[0], A[1], 'A', CSS.fg) + Pt(B[0], B[1], 'B', CSS.fg);
    $(root, '[data-g]').innerHTML = G(440, 280, b); $(root, '[data-out]').innerHTML = h + (sols.length ? '<br><span class="muted">Centros: perpendiculares a r por T y mediatriz de AB.</span>' : ''); });
};

/* 3 · inversión */
S.inversion = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('k', 'radio de puntos dobles √k', 30, 100, 1, 70) + slider('d', 'distancia de la recta a O', 20, 180, 1, 120) + slider('p', 'OP', 10, 200, 1, 40) + '</div><div data-g></div><div class="out" data-out></div>';
  wire(root, function () { var rk = V(root, 'k'), k = rk * rk, d = V(root, 'd'), p = V(root, 'p'); O(root, 'k', rk); O(root, 'd', d); O(root, 'p', p);
    var Ox = 80, Oy = 120, a = -.35, P = [Ox + p * Math.cos(a), Oy + p * Math.sin(a)], p2 = k / p, P2 = [Ox + p2 * Math.cos(a), Oy + p2 * Math.sin(a)];
    var b = Ci(Ox, Oy, rk, CSS.c6, 1.4, '5 4') + L(Ox, Oy, Ox + 360 * Math.cos(a), Oy + 360 * Math.sin(a), CSS.mu, 1, '3 3');
    b += L(Ox + d, 5, Ox + d, 235, CSS.ac, 2) + Ci(Ox + k / d / 2, Oy, k / d / 2, CSS.ac, 2, '6 3');
    b += Pt(P[0], P[1], 'P', CSS.c4) + Pt(P2[0], P2[1], 'P′', CSS.c4) + Pt(Ox, Oy, 'O', CSS.fg, -14, 4);
    $(root, '[data-g]').innerHTML = G(440, 240, b);
    $(root, '[data-out]').innerHTML = 'k = ' + rk + '² = ' + k + ' · OP = ' + p + ' → <b>OP′ = k / OP = ' + f1(p2) + '</b> (comprueba: ' + p + ' · ' + f1(p2) + ' = ' + f1(p * p2) + ')<br>La recta azul a distancia ' + d + ' se transforma en la circunferencia discontinua de diámetro k / ' + d + ' = <b>' + f1(k / d) + '</b>, que pasa por O.' + (Math.abs(d - rk) < 2 ? '<br><span class="muted">La recta es tangente a la circunferencia de puntos dobles: su inversa también la toca en el mismo punto.</span>' : ''); });
};

/* 4 · afinidad */
S.afinidad = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('k', 'razón k', -1.5, 1.5, .05, .5) + slider('a', 'dirección (° con el eje)', 30, 150, 1, 90) + '</div><div data-g></div><div class="out" data-out></div>';
  wire(root, function () { var k = V(root, 'k'), a = V(root, 'a') * Math.PI / 180; O(root, 'k', k); O(root, 'a', V(root, 'a'));
    var ye = 140, dx = Math.cos(a) / Math.sin(a);
    function af2(p) { var h = ye - p[1]; return [p[0] - dx * h + dx * h * k, ye - k * h]; }
    var Q = [[60, 120], [140, 120], [140, 40], [60, 40]], Q2 = Q.map(af2), b = L(10, ye, 430, ye, CSS.fg, 2) + Tx(424, ye - 6, 'eje', CSS.fg, 12, 'end');
    var cx = 300, cy = 80, r = 45, C = [], C2 = [];
    for (var i = 0; i < 48; i++) { var t = i / 48 * 2 * Math.PI, p = [cx + r * Math.cos(t), cy + r * Math.sin(t)]; C.push(p); C2.push(af2(p)); }
    Q.forEach(function (p, i) { b += L(p[0], p[1], Q2[i][0], Q2[i][1], CSS.mu, .8, '3 3'); });
    b += Po(Q, CSS.ac, CSS.ac, .12) + Po(Q2, CSS.c4, CSS.c4, .12) + Po(C, CSS.ac) + Po(C2, CSS.c4);
    $(root, '[data-g]').innerHTML = G(440, 260, b);
    $(root, '[data-out]').innerHTML = 'Cada punto se mueve en la dirección marcada y su distancia al eje se multiplica por <b>k = ' + f1(k) + '</b>.' + (k < 0 ? ' Con k negativo, la figura pasa al otro lado del eje.' : '') + '<br>El cuadrado sigue siendo un <b>paralelogramo</b> (se conserva el paralelismo) y la circunferencia se convierte en ' + (Math.abs(k - 1) < .01 && Math.abs(V(root, 'a') - 90) < 1 ? 'sí misma.' : '<b>una elipse</b>.'); });
};

/* 5 · cónicas */
S.conicas = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('t', 'Curva', ['Elipse', 'Hipérbola']) + slider('a', 'a', 40, 120, 1, 100) + slider('c', 'c', 0, 160, 1, 60) + slider('t0', 'posición de P (°)', 0, 360, 1, 50) + '</div><div data-g></div><div class="out" data-out></div>';
  wire(root, function () { var tipo = SV(root, 't'), a = V(root, 'a'), c = V(root, 'c'), t0 = V(root, 't0') * Math.PI / 180; O(root, 'a', a); O(root, 'c', c); O(root, 't0', V(root, 't0'));
    var cx = 220, cy = 120, b = '', h = '', P;
    if (tipo === 0) { if (c >= a) { $(root, '[data-out]').innerHTML = 'En la elipse c debe ser menor que a.'; $(root, '[data-g]').innerHTML = ''; return; }
      var bb = Math.sqrt(a * a - c * c); b += '<ellipse cx="' + cx + '" cy="' + cy + '" rx="' + a + '" ry="' + bb.toFixed(1) + '" fill="none" stroke="' + CSS.ac + '" stroke-width="2.2"/>'; P = [cx + a * Math.cos(t0), cy - bb * Math.sin(t0)]; h = 'b = √(a² − c²) = ' + f1(bb) + ' · e = ' + f1(c / a);
    } else { if (c <= a) { $(root, '[data-out]').innerHTML = 'En la hipérbola c debe ser mayor que a.'; $(root, '[data-g]').innerHTML = ''; return; }
      var bh = Math.sqrt(c * c - a * a), pts = [], pts2 = []; for (var u = -1.6; u <= 1.6; u += .05) { pts.push([cx + a * Math.cosh(u), cy - bh * Math.sinh(u)]); pts2.push([cx - a * Math.cosh(u), cy - bh * Math.sinh(u)]); }
      b += Po(pts, CSS.ac).replace('polygon', 'polyline') + Po(pts2, CSS.ac).replace('polygon', 'polyline');
      var uu = (V(root, 't0') / 360 * 3.2 - 1.6); P = [cx + a * Math.cosh(uu), cy - bh * Math.sinh(uu)]; h = 'b = √(c² − a²) = ' + f1(bh) + ' · e = ' + f1(c / a); }
    var F1 = [cx - c, cy], F2 = [cx + c, cy], d1 = Math.hypot(P[0] - F1[0], P[1] - F1[1]), d2 = Math.hypot(P[0] - F2[0], P[1] - F2[1]);
    b += L(F1[0], F1[1], P[0], P[1], CSS.c4, 1.6) + L(F2[0], F2[1], P[0], P[1], CSS.c6, 1.6) + Pt(F1[0], F1[1], 'F₁', CSS.c4, -6, 16) + Pt(F2[0], F2[1], 'F₂', CSS.c6, -6, 16) + Pt(P[0], P[1], 'P', CSS.fg);
    $(root, '[data-g]').innerHTML = G(440, 240, b);
    $(root, '[data-out]').innerHTML = 'PF₁ = ' + f1(d1) + ' · PF₂ = ' + f1(d2) + ' → ' + (tipo === 0 ? '<b>suma = ' + f1(d1 + d2) + '</b>' : '<b>diferencia = ' + f1(Math.abs(d1 - d2)) + '</b>') + ' = 2a = ' + 2 * a + '<br>' + h; });
};

/* 6 · diédrico */
S.diedrico = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('ax', 'A: abscisa', 0, 60, 1, 0) + slider('aa', 'A: alejamiento', -30, 80, 1, 20) + slider('ac', 'A: cota', -30, 80, 1, 15) + slider('bx', 'B: abscisa', 0, 120, 1, 60) + slider('ba', 'B: alejamiento', -30, 80, 1, 50) + slider('bc', 'B: cota', -30, 80, 1, 55) + '</div><div data-g></div><div class="out" data-out></div>';
  wire(root, function () { var v = {}; ['ax', 'aa', 'ac', 'bx', 'ba', 'bc'].forEach(function (k) { v[k] = V(root, k); O(root, k, v[k]); });
    var y0 = 120, s = 1.3, x0 = 60, A1 = [x0 + v.ax * s, y0 + v.aa * s], A2 = [x0 + v.ax * s, y0 - v.ac * s], B1 = [x0 + v.bx * s, y0 + v.ba * s], B2 = [x0 + v.bx * s, y0 - v.bc * s];
    var b = L(20, y0, 420, y0, CSS.fg, 1.6) + L(A1[0], A1[1], A2[0], A2[1], CSS.mu, .8, '2 3') + L(B1[0], B1[1], B2[0], B2[1], CSS.mu, .8, '2 3');
    b += L(A1[0], A1[1], B1[0], B1[1], CSS.ac, 2) + L(A2[0], A2[1], B2[0], B2[1], CSS.c4, 2) + Pt(A1[0], A1[1], 'A′', CSS.ac) + Pt(A2[0], A2[1], 'A″', CSS.c4) + Pt(B1[0], B1[1], 'B′', CSS.ac) + Pt(B2[0], B2[1], 'B″', CSS.c4);
    var dx = v.bx - v.ax, dy = v.ba - v.aa, dz = v.bc - v.ac, ph = Math.hypot(dx, dy), pv = Math.hypot(dx, dz), vm = Math.hypot(dx, dy, dz);
    var cuad = function (a, c) { return a >= 0 && c >= 0 ? 'I' : a < 0 && c >= 0 ? 'II' : a < 0 && c < 0 ? 'III' : 'IV'; };
    $(root, '[data-g]').innerHTML = G(440, 240, b);
    $(root, '[data-out]').innerHTML = 'Proyección horizontal A′B′ = ' + f1(ph) + ' · vertical A″B″ = ' + f1(pv) + '<br><b>Verdadera magnitud = ' + f1(vm) + ' mm</b> · ángulo con el PH: ' + f1(Math.atan2(Math.abs(dz), ph) * 180 / Math.PI) + '° · con el PV: ' + f1(Math.atan2(Math.abs(dy), pv) * 180 / Math.PI) + '°<br><span class="muted">A está en el cuadrante ' + cuad(v.aa, v.ac) + ' y B en el ' + cuad(v.ba, v.bc) + '.</span>'; });
};

/* 7 · planos */
S.planos = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('a1', 'α₁ (°)', 10, 80, 1, 30) + slider('a2', 'α₂ (°)', 10, 80, 1, 35) + slider('b1', 'β₁ (°)', 10, 80, 1, 40) + slider('b2', 'β₂ (°)', 10, 80, 1, 30) + '</div><div data-g></div><div class="out" data-out></div>';
  wire(root, function () { var v = {}; ['a1', 'a2', 'b1', 'b2'].forEach(function (k) { v[k] = V(root, k); O(root, k, v[k]); });
    var y0 = 125, Pa = [60, y0], Pb = [380, y0], R = Math.PI / 180;
    var da1 = [Math.cos(v.a1 * R), Math.sin(v.a1 * R)], da2 = [Math.cos(v.a2 * R), -Math.sin(v.a2 * R)], db1 = [-Math.cos(v.b1 * R), Math.sin(v.b1 * R)], db2 = [-Math.cos(v.b2 * R), -Math.sin(v.b2 * R)];
    function ix(p, d, q, e) { var den = d[0] * e[1] - d[1] * e[0]; if (Math.abs(den) < 1e-9) return null; var t = ((q[0] - p[0]) * e[1] - (q[1] - p[1]) * e[0]) / den; return [p[0] + t * d[0], p[1] + t * d[1]]; }
    var H1 = ix(Pa, da1, Pb, db1), V2 = ix(Pa, da2, Pb, db2), b = L(20, y0, 420, y0, CSS.fg, 1.6);
    function tr(p, d, c, n) { return L(p[0], p[1], p[0] + 400 * d[0], p[1] + 400 * d[1], c, 1.8) + Tx(p[0] + 60 * d[0] + (d[0] > 0 ? 6 : -6), p[1] + 60 * d[1], n, c, 12, d[0] > 0 ? 'start' : 'end'); }
    b += tr(Pa, da1, CSS.ac, 'α₁') + tr(Pa, da2, CSS.ac, 'α₂') + tr(Pb, db1, CSS.c4, 'β₁') + tr(Pb, db2, CSS.c4, 'β₂');
    var h = '';
    if (H1 && V2) { var H2 = [H1[0], y0], V1 = [V2[0], y0];
      b += L(H1[0], H1[1], H2[0], H2[1], CSS.mu, .8, '2 3') + L(V2[0], V2[1], V1[0], V1[1], CSS.mu, .8, '2 3') + L(H1[0], H1[1], V1[0], V1[1], CSS.c5, 2.6) + L(H2[0], H2[1], V2[0], V2[1], CSS.c5, 2.6);
      b += Pt(H1[0], H1[1], 'H′', CSS.c5) + Pt(V2[0], V2[1], 'V″', CSS.c5);
      h = 'H = α₁ ∩ β₁ y V = α₂ ∩ β₂. La recta r (en color) une H′ con V′ en planta y H″ con V″ en alzado.'; }
    else h = 'Las trazas son paralelas: la intersección es una recta paralela a ellas (usa un plano auxiliar).';
    $(root, '[data-g]').innerHTML = G(440, 250, b); $(root, '[data-out]').innerHTML = h; });
};

/* 8 · poliedros */
S.poliedros = function (root) {
  var PO = [['Tetraedro', 4, 4, 6, function (a) { return [['altura (apoyado en cara)', a * Math.sqrt(2 / 3)], ['altura de cara', a * Math.sqrt(3) / 2], ['radio esfera circunscrita', a * Math.sqrt(6) / 4], ['radio esfera inscrita', a * Math.sqrt(6) / 12]]; }],
    ['Hexaedro (cubo)', 6, 8, 12, function (a) { return [['diagonal de cara', a * Math.SQRT2], ['diagonal del cubo', a * Math.sqrt(3)], ['radio esfera circunscrita', a * Math.sqrt(3) / 2], ['radio esfera inscrita', a / 2]]; }],
    ['Octaedro', 8, 6, 12, function (a) { return [['diagonal (altura con vértice abajo)', a * Math.SQRT2], ['distancia entre caras opuestas', a * Math.sqrt(6) / 3], ['radio esfera circunscrita', a * Math.SQRT2 / 2], ['radio esfera inscrita', a * Math.sqrt(6) / 6]]; }]];
  root.innerHTML += '<div class="ctl">' + sel('p', 'Poliedro', PO.map(function (x) { return x[0]; })) + slider('a', 'arista (mm)', 10, 100, 1, 50) + '</div><div class="out" data-out></div>';
  wire(root, function () { var p = PO[SV(root, 'p')], a = V(root, 'a'); O(root, 'a', a);
    $(root, '[data-out]').innerHTML = '<b>' + p[0] + '</b> de arista ' + a + ' mm<br>' + p[4](a).map(function (x) { return x[0] + ': <b>' + f1(x[1]) + ' mm</b>'; }).join('<br>') + '<br><span class="muted">Euler: C + V = ' + p[1] + ' + ' + p[2] + ' = ' + (p[1] + p[2]) + ' = A + 2 = ' + p[3] + ' + 2 ✓</span>'; });
};

/* 9 · desarrollo del cono */
S.desarrollo = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('r', 'radio r', 10, 60, 1, 30) + slider('h', 'altura h', 10, 100, 1, 40) + '</div><div data-g></div><div class="out" data-out></div>';
  wire(root, function () { var r = V(root, 'r'), h = V(root, 'h'); O(root, 'r', r); O(root, 'h', h);
    var g = Math.hypot(r, h), th = 360 * r / g, s = 1.6, b = Po([[90, 190 - h * s], [90 - r * s, 190], [90 + r * s, 190]], CSS.ac, CSS.ac, .1);
    var cx = 300, cy = 110, R = g * s * .85, a0 = -90 - th / 2, a1 = -90 + th / 2, pts = [[cx, cy]];
    for (var i = 0; i <= 40; i++) { var t = (a0 + (a1 - a0) * i / 40) * Math.PI / 180; pts.push([cx + R * Math.cos(t), cy - R * Math.sin(t)]); }
    b += Po(pts, CSS.c4, CSS.c4, .12) + Tx(90, 210, 'cono', CSS.mu, 11) + Tx(cx, 230, 'desarrollo (sector)', CSS.mu, 11);
    $(root, '[data-g]').innerHTML = G(440, 240, b);
    $(root, '[data-out]').innerHTML = 'g = √(r² + h²) = <b>' + f1(g) + '</b> · θ = 360° · r / g = <b>' + f1(th) + '°</b><br>Arco del sector = 2πr = ' + f1(2 * Math.PI * r) + ' (comprueba: g · θ en radianes = ' + f1(g * th * Math.PI / 180) + ')'; });
};

/* 10 · axonometría */
S.axono = function (root) {
  var TT = [['Perspectiva isométrica', [.816, .816, .816]], ['Dibujo isométrico', [1, 1, 1]], ['Caballera (y × 0,5)', [1, .5, 1]], ['Caballera (y × 2/3)', [1, 2 / 3, 1]], ['Dimétrica (0,94; 0,47; 0,94)', [.943, .471, .943]]];
  root.innerHTML += '<div class="ctl">' + sel('t', 'Tipo', TT.map(function (x) { return x[0]; })) + slider('x', 'largo x', 10, 80, 1, 60) + slider('y', 'fondo y', 10, 80, 1, 30) + slider('z', 'alto z', 10, 80, 1, 40) + '</div><div data-g></div><div class="out" data-out></div>';
  wire(root, function () { var t = SV(root, 't'), c = TT[t][1], X = V(root, 'x'), Y = V(root, 'y'), Z = V(root, 'z'); O(root, 'x', X); O(root, 'y', Y); O(root, 'z', Z);
    var s = 1.6, ox = 220, oy = 175, P;
    if (t < 2 || t === 4) { var k = Math.cos(Math.PI / 6), m = .5; P = function (x, y, z) { return [ox + (y * c[1] - x * c[0]) * k * s, oy + (x * c[0] + y * c[1]) * m * s - z * c[2] * s]; }; }
    else { P = function (x, y, z) { return [ox - 80 + x * s + y * c[1] * Math.SQRT1_2 * s, oy - z * s - y * c[1] * Math.SQRT1_2 * s]; }; }
    var Vv = function (a, b2, d) { return P(a * X, b2 * Y, d * Z); };
    var b = Po([Vv(0, 0, 1), Vv(1, 0, 1), Vv(1, 1, 1), Vv(0, 1, 1)], CSS.ac, CSS.ac, .2) + Po([Vv(1, 0, 0), Vv(1, 1, 0), Vv(1, 1, 1), Vv(1, 0, 1)], CSS.ac, CSS.ac, .1) + Po([Vv(0, 1, 0), Vv(1, 1, 0), Vv(1, 1, 1), Vv(0, 1, 1)], CSS.ac, CSS.ac, .05);
    if (t === 2 || t === 3) b = Po([Vv(0, 0, 0), Vv(1, 0, 0), Vv(1, 0, 1), Vv(0, 0, 1)], CSS.ac, CSS.ac, .2) + Po([Vv(0, 0, 1), Vv(1, 0, 1), Vv(1, 1, 1), Vv(0, 1, 1)], CSS.ac, CSS.ac, .1) + Po([Vv(1, 0, 0), Vv(1, 1, 0), Vv(1, 1, 1), Vv(1, 0, 1)], CSS.ac, CSS.ac, .05);
    $(root, '[data-g]').innerHTML = G(440, 260, b);
    $(root, '[data-out]').innerHTML = 'Medidas en el dibujo: x = ' + X + ' × ' + f1(c[0]) + ' = <b>' + f1(X * c[0]) + '</b> · y = ' + Y + ' × ' + f1(c[1]) + ' = <b>' + f1(Y * c[1]) + '</b> · z = ' + Z + ' × ' + f1(c[2]) + ' = <b>' + f1(Z * c[2]) + '</b>' + (t < 2 || t === 4 ? '<br><span class="muted">u² + v² + w² = ' + f1(c[0] * c[0] + c[1] * c[1] + c[2] * c[2]) + (t === 1 ? ' (el dibujo isométrico no reduce: es una ampliación de la perspectiva)' : ' ≈ 2') + '</span>' : ''); });
};

/* 11 · perspectiva cónica */
S.fuga = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('h', 'altura del horizonte', 20, 190, 1, 70) + slider('d', 'distancia principal', 60, 400, 5, 160) + slider('px', 'punto principal (x)', 80, 360, 1, 230) + '</div><div data-g></div><div class="out" data-out></div>';
  wire(root, function () { var yt = 220, yh = yt - V(root, 'h'), d = V(root, 'd'), px = V(root, 'px'); O(root, 'h', V(root, 'h')); O(root, 'd', d); O(root, 'px', px);
    var P = [px, yh], D = [px + d, yh], A = [110, yt], B = [210, yt];
    function ix(p1, p2, p3, p4) { var x1 = p1[0], y1 = p1[1], x2 = p2[0], y2 = p2[1], x3 = p3[0], y3 = p3[1], x4 = p4[0], y4 = p4[1], den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4), a = x1 * y2 - y1 * x2, c = x3 * y4 - y3 * x4; return [(a * (x3 - x4) - (x1 - x2) * c) / den, (a * (y3 - y4) - (y1 - y2) * c) / den]; }
    var B2 = ix(A, D, B, P), k = (B2[1] - yt) / (P[1] - yt), A2 = [A[0] + (P[0] - A[0]) * k, B2[1]], A3 = [A[0], yt - 100], B3 = [B[0], yt - 100];
    var A4 = [A3[0] + (P[0] - A3[0]) * k, A3[1] + (P[1] - A3[1]) * k], B4 = [B3[0] + (P[0] - B3[0]) * k, B3[1] + (P[1] - B3[1]) * k];
    var b = L(0, yh, 440, yh, CSS.c6, 1.4) + L(0, yt, 440, yt, CSS.fg, 1.4) + L(A[0], A[1], D[0], D[1], CSS.c4, .8, '4 3');
    [A, B, A3, B3].forEach(function (p) { b += L(p[0], p[1], P[0], P[1], CSS.mu, .7, '2 4'); });
    b += Po([A, B, B2, A2], CSS.ac, CSS.ac, .1) + Po([A, B, B3, A3], CSS.ac, CSS.ac, .18) + Po([B, B2, B4, B3], CSS.ac, CSS.ac, .06) + Po([A3, B3, B4, A4], CSS.ac, CSS.ac, .12);
    b += Pt(P[0], P[1], 'P', CSS.c6) + (D[0] < 440 ? Pt(D[0], D[1], 'D', CSS.c4) : '');
    $(root, '[data-g]').innerHTML = G(440, 240, b);
    $(root, '[data-out]').innerHTML = 'Profundidad aparente del cubo: <b>' + f1(yt - B2[1]) + ' px</b> (de 100 reales). ' + (d < 120 ? '⚠ Observador muy cerca: la perspectiva se deforma.' : d > 300 ? 'Observador lejos: el cubo se ve «aplastado» pero sin deformación.' : 'Distancia razonable.') + '<br>' + (yh < yt - 100 ? 'Horizonte por encima del cubo: se ve la cara superior (vista de pájaro).' : 'Horizonte por debajo de la cara superior: no se ve la tapa (vista de hormiga).'); });
};

/* 12 · escalas */
S.escala = function (root) {
  var E = [['1:1', 1], ['2:1', 2], ['5:1', 5], ['1:2', .5], ['1:5', .2], ['1:10', .1], ['1:20', .05], ['1:50', .02], ['1:100', .01], ['1:200', .005]];
  root.innerHTML += '<div class="ctl">' + sel('e', 'Escala', E.map(function (x) { return x[0]; }), 7) + slider('m', 'medida real (mm)', 1, 20000, 1, 4200) + '</div><div class="out" data-out></div>';
  wire(root, function () { var e = E[SV(root, 'e')], m = V(root, 'm'); O(root, 'm', m); var dib = m * e[1];
    var fmt = dib <= 180 ? 'cabe en un A4 (210 × 297)' : dib <= 400 ? 'necesita un A3 (297 × 420)' : dib <= 570 ? 'necesita un A2 (420 × 594)' : 'demasiado grande: elige una escala de más reducción';
    var paso = e[1] >= 1 ? 1 : e[1] >= .05 ? 100 : 1000, n = 5, w = paso * e[1];
    var gr = ''; for (var i = 0; i < n; i++) gr += '<span style="display:inline-block;width:' + Math.min(70, w * 2) + 'px;height:10px;background:' + (i % 2 ? '#fff' : CSS.ac) + ';border:1px solid ' + CSS.ac + '"></span>';
    $(root, '[data-out]').innerHTML = 'Medida en el plano = ' + m + ' × ' + f1(e[1]) + ' = <b>' + f1(dib) + ' mm</b> → ' + fmt + '.<br>Escala gráfica (cada tramo = ' + paso + ' mm reales): <br>' + gr + '<br><span class="muted">' + (e[1] > 1 ? 'Escala de ampliación: piezas pequeñas.' : e[1] < 1 ? 'Escala de reducción.' : 'Escala natural.') + '</span>'; });
};

})();
