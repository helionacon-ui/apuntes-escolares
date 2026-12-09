/* Simuladores propios de Dibujo Técnico I. Se registran en window.AE_SIMS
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

/* fichas + quiz para literatura: items [nombre, {campo: texto}] */
function fichas(root, etiqueta, items, campos) {
  var d = document.createElement('div'); root.appendChild(d);
  d.innerHTML = '<div class="ctl">' + sel('i', etiqueta, items.map(function (x) { return x[0]; })) + '</div><div class="out" data-out></div>';
  wire(d, function () { var it = items[SV(d, 'i')];
    $(d, '[data-out]').innerHTML = '<b style="font-size:1.1em">' + esc(it[0]) + '</b>' + campos.map(function (c) { return it[1][c[0]] ? '<br><b>' + c[1] + ':</b> ' + it[1][c[0]] : ''; }).join(''); });
}
function quizAbajo(root, items, t) { var q = document.createElement('div'); q.style.marginTop = '12px'; root.appendChild(q); quiz(q, items, t); }
function dist(a, b) { return Math.hypot(a[0] - b[0], a[1] - b[1]); }
function arc(cx, cy, r, a1, a2, c, w, d) { var p1 = [cx + r * Math.cos(a1), cy + r * Math.sin(a1)], p2 = [cx + r * Math.cos(a2), cy + r * Math.sin(a2)], large = Math.abs(a2 - a1) > Math.PI ? 1 : 0;
  return '<path d="M' + p1[0].toFixed(1) + ',' + p1[1].toFixed(1) + ' A' + r.toFixed(1) + ',' + r.toFixed(1) + ' 0 ' + large + ' 1 ' + p2[0].toFixed(1) + ',' + p2[1].toFixed(1) + '" fill="none" stroke="' + c + '" stroke-width="' + (w || 1.2) + '"' + (d ? ' stroke-dasharray="' + d + '"' : '') + '/>'; }
function ext(p, q, e) { var d = dist(p, q) || 1, ux = (q[0] - p[0]) / d, uy = (q[1] - p[1]) / d; return L(p[0] - ux * e, p[1] - uy * e, q[0] + ux * e, q[1] + uy * e, arguments[3] || CSS.ac, arguments[4] || 2); }

/* 1 · mediatriz */
S.mediatriz = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('ab', 'longitud AB', 80, 260, 1, 180) + slider('r', 'radio de los arcos (% de AB)', 30, 100, 1, 70) + slider('t', 'punto X sobre la mediatriz', -100, 100, 1, 40) + '</div><div data-g></div><div class="out" data-out></div>';
  wire(root, function () { var ab = V(root, 'ab'), rp = V(root, 'r'), t = V(root, 't'); O(root, 'ab', ab); O(root, 'r', rp + ' %'); O(root, 't', t);
    var A = [220 - ab / 2, 140], B = [220 + ab / 2, 140], r = ab * rp / 100, b = L(A[0], A[1], B[0], B[1], CSS.fg, 2.2) + Pt(A[0], A[1], 'A', CSS.fg, -14, -6) + Pt(B[0], B[1], 'B', CSS.fg, 6, -6);
    b += Ci(A[0], A[1], r, CSS.mu, .8, '4 3') + Ci(B[0], B[1], r, CSS.mu, .8, '4 3');
    var msg;
    if (r <= ab / 2) msg = '✗ Con un radio menor o igual que la mitad de AB los arcos no se cortan: aumenta el radio.';
    else { var h = Math.sqrt(r * r - ab * ab / 4), P = [220, 140 - h], Q = [220, 140 + h], X = [220, 140 - t]; b += Pt(P[0], P[1], 'P', CSS.c4) + Pt(Q[0], Q[1], 'Q', CSS.c4) + L(220, 10, 220, 270, CSS.ac, 2) + L(A[0], A[1], X[0], X[1], CSS.c3, 1.2, '3 3') + L(B[0], B[1], X[0], X[1], CSS.c3, 1.2, '3 3') + Pt(X[0], X[1], 'X', CSS.c3, 8, 4);
      msg = '✓ Mediatriz trazada. XA = <b>' + f1(dist(X, A)) + '</b> y XB = <b>' + f1(dist(X, B)) + '</b>: cualquier punto de la mediatriz equidista de A y B.'; }
    $(root, '[data-g]').innerHTML = G(440, 280, b); $(root, '[data-out]').innerHTML = msg; });
};

/* 2 · Tales */
S.thales = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('n', 'número de partes', 2, 9, 1, 5) + slider('a', 'ángulo de la semirrecta auxiliar (°)', 15, 70, 1, 35) + slider('s', 'paso auxiliar', 15, 45, 1, 28) + '</div><div data-g></div><div class="out" data-out></div>';
  wire(root, function () { var n = V(root, 'n'), a = V(root, 'a') * Math.PI / 180, s = V(root, 's'); O(root, 'n', n); O(root, 'a', V(root, 'a') + '°'); O(root, 's', s);
    var A = [30, 220], B = [400, 220], u = [Math.cos(a), -Math.sin(a)], b = L(A[0], A[1], B[0], B[1], CSS.fg, 2.2) + Pt(A[0], A[1], 'A', CSS.fg, -6, 18) + Pt(B[0], B[1], 'B', CSS.fg, -4, 18);
    var Pn = []; for (var k = 0; k <= n; k++) Pn.push([A[0] + k * s * u[0], A[1] + k * s * u[1]]);
    b += L(A[0], A[1], Pn[n][0] + 15 * u[0], Pn[n][1] + 15 * u[1], CSS.mu, 1.2) + L(Pn[n][0], Pn[n][1], B[0], B[1], CSS.c4, 1.6);
    for (k = 1; k <= n; k++) { b += Pt(Pn[k][0], Pn[k][1], '', CSS.mu); if (k < n) { var X = [A[0] + k / n * (B[0] - A[0]), A[1]]; b += L(Pn[k][0], Pn[k][1], X[0], X[1], CSS.c4, 1, '4 3') + Pt(X[0], X[1], '', CSS.ac); } }
    $(root, '[data-g]').innerHTML = G(440, 240, b);
    $(root, '[data-out]').innerHTML = 'AB queda dividido en <b>' + n + '</b> partes iguales de ' + f1((B[0] - A[0]) / n) + ' px. El ángulo y el paso auxiliar no importan: las paralelas a la última unión mantienen la proporción (teorema de Tales).'; });
};

/* 3 · puntos notables */
S.notables = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('p', 'Punto', ['Circuncentro (mediatrices)', 'Incentro (bisectrices)', 'Baricentro (medianas)', 'Ortocentro (alturas)', 'Recta de Euler']) + slider('cx', 'vértice C (x)', 40, 400, 1, 260) + slider('cy', 'vértice C (y)', 20, 200, 1, 50) + '</div><div data-g></div><div class="out" data-out></div>';
  wire(root, function () { var p = SV(root, 'p'), A = [60, 240], B = [360, 240], C = [V(root, 'cx'), V(root, 'cy')]; O(root, 'cx', C[0]); O(root, 'cy', C[1]);
    var a = dist(B, C), bb = dist(A, C), c = dist(A, B);
    var d = 2 * (A[0] * (B[1] - C[1]) + B[0] * (C[1] - A[1]) + C[0] * (A[1] - B[1]));
    var Ox = ((A[0] * A[0] + A[1] * A[1]) * (B[1] - C[1]) + (B[0] * B[0] + B[1] * B[1]) * (C[1] - A[1]) + (C[0] * C[0] + C[1] * C[1]) * (A[1] - B[1])) / d;
    var Oy = ((A[0] * A[0] + A[1] * A[1]) * (C[0] - B[0]) + (B[0] * B[0] + B[1] * B[1]) * (A[0] - C[0]) + (C[0] * C[0] + C[1] * C[1]) * (B[0] - A[0])) / d;
    var Gx = (A[0] + B[0] + C[0]) / 3, Gy = (A[1] + B[1] + C[1]) / 3, Hx = A[0] + B[0] + C[0] - 2 * Ox, Hy = A[1] + B[1] + C[1] - 2 * Oy;
    var Ix = (a * A[0] + bb * B[0] + c * C[0]) / (a + bb + c), Iy = (a * A[1] + bb * B[1] + c * C[1]) / (a + bb + c), s = (a + bb + c) / 2, ri = Math.sqrt(s * (s - a) * (s - bb) * (s - c)) / s;
    var b = Po([A, B, C], CSS.fg, CSS.ac, .08) + Pt(A[0], A[1], 'A', CSS.fg, -14, 14) + Pt(B[0], B[1], 'B', CSS.fg, 6, 14) + Pt(C[0], C[1], 'C', CSS.fg, 6, -6), txt = '';
    var V3 = [A, B, C], m = function (P, Q) { return [(P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2]; };
    if (p === 0) { b += Ci(Ox, Oy, dist([Ox, Oy], A), CSS.mu, 1, '4 3'); [[A, B], [B, C], [C, A]].forEach(function (e) { var M = m(e[0], e[1]); b += ext(M, [Ox, Oy], 20, CSS.c4, 1); }); b += Pt(Ox, Oy, 'O', CSS.ac); txt = 'Circuncentro: equidista de los vértices; centro de la circunferencia circunscrita (R = ' + f1(dist([Ox, Oy], A)) + ').'; }
    if (p === 1) { b += Ci(Ix, Iy, ri, CSS.mu, 1, '4 3'); V3.forEach(function (P) { b += L(P[0], P[1], Ix, Iy, CSS.c4, 1); }); b += Pt(Ix, Iy, 'I', CSS.ac); txt = 'Incentro: equidista de los lados; centro de la circunferencia inscrita (r = ' + f1(ri) + '). Siempre está dentro.'; }
    if (p === 2) { [[A, m(B, C)], [B, m(A, C)], [C, m(A, B)]].forEach(function (e) { b += L(e[0][0], e[0][1], e[1][0], e[1][1], CSS.c4, 1); }); b += Pt(Gx, Gy, 'G', CSS.ac); txt = 'Baricentro: centro de gravedad; está a 2/3 de cada vértice sobre su mediana.'; }
    if (p === 3) { V3.forEach(function (P) { b += ext(P, [Hx, Hy], 30, CSS.c4, 1); }); b += Pt(Hx, Hy, 'H', CSS.ac); txt = 'Ortocentro: corte de las alturas.' + (Hx < 0 || Hy > 240 || Hy < 0 || Hx > 440 ? ' Queda fuera del dibujo.' : '') + ' En un obtusángulo cae fuera del triángulo.'; }
    if (p === 4) { b += ext([Ox, Oy], [Hx, Hy], 60, CSS.c6, 1.6) + Pt(Ox, Oy, 'O', CSS.ac) + Pt(Gx, Gy, 'G', CSS.c4) + Pt(Hx, Hy, 'H', CSS.c5) + Pt(Ix, Iy, 'I', CSS.mu); txt = 'O, G y H están alineados en la recta de Euler, con HG = 2·GO. El incentro I no está en ella (salvo en isósceles).'; }
    $(root, '[data-g]').innerHTML = G(440, 290, b); $(root, '[data-out]').innerHTML = txt; });
};

/* 4 · transformaciones */
S.transformaciones = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('t', 'Transformación', ['Traslación', 'Giro (centro O)', 'Simetría axial (eje vertical)', 'Homotecia (centro O)']) + slider('p', 'parámetro', -180, 180, 1, 60) + '</div><div data-g></div><div class="out" data-out></div>';
  wire(root, function () { var t = SV(root, 't'), p = V(root, 'p'); O(root, 'p', p);
    var T = [[120, 180], [180, 180], [140, 120]], Oc = [220, 150], f, msg;
    if (t === 0) { f = function (q) { return [q[0] + p, q[1] - p / 3]; }; msg = 'Vector (' + p + ', ' + f1(-p / 3) + '): todos los puntos se mueven igual. Isometría.'; }
    if (t === 1) { var a = -p * Math.PI / 180; f = function (q) { var x = q[0] - Oc[0], y = q[1] - Oc[1]; return [Oc[0] + x * Math.cos(a) - y * Math.sin(a), Oc[1] + x * Math.sin(a) + y * Math.cos(a)]; }; msg = 'Giro de ' + p + '° (positivo = antihorario). Isometría que conserva la orientación.'; }
    if (t === 2) { f = function (q) { return [2 * (220 + p / 3) - q[0], q[1]]; }; msg = 'Eje x = ' + f1(220 + p / 3) + '. Isometría que invierte la orientación (como un espejo).'; }
    if (t === 3) { var k = p / 60; f = function (q) { return [Oc[0] + k * (q[0] - Oc[0]), Oc[1] + k * (q[1] - Oc[1])]; }; msg = 'Razón k = ' + f1(k) + (k < 0 ? ': la figura pasa al otro lado de O, invertida.' : Math.abs(k) > 1 ? ': amplía.' : ': reduce.') + ' Las áreas se multiplican por k² = ' + f1(k * k) + '.'; }
    var T2 = T.map(f), b = Po(T, CSS.ac, CSS.ac, .2) + Po(T2, CSS.c4, CSS.c4, .15);
    if (t === 1 || t === 3) { b += Pt(Oc[0], Oc[1], 'O', CSS.fg); T.forEach(function (q, i) { b += L(Oc[0], Oc[1], T2[i][0], T2[i][1], CSS.mu, .7, '3 3'); }); }
    if (t === 2) b += L(220 + p / 3, 10, 220 + p / 3, 290, CSS.c6, 1.4, '8 4');
    ['A', 'B', 'C'].forEach(function (n, i) { b += Tx(T[i][0] - 8, T[i][1] - 6, n, CSS.ac, 12) + Tx(T2[i][0] + 8, T2[i][1] - 6, n + '′', CSS.c4, 12); });
    $(root, '[data-g]').innerHTML = G(440, 300, b); $(root, '[data-out]').innerHTML = msg; });
};

/* 5 · tangentes desde un punto */
S.tangente = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('px', 'posición de P', 20, 200, 1, 60) + slider('r', 'radio', 20, 90, 1, 60) + '</div><div data-g></div><div class="out" data-out></div>';
  wire(root, function () { var px = V(root, 'px'), r = V(root, 'r'); O(root, 'px', px); O(root, 'r', r);
    var Oc = [300, 140], P = [px, 140], d = Oc[0] - P[0], M = [(Oc[0] + P[0]) / 2, 140], b = Ci(Oc[0], Oc[1], r, CSS.fg, 2) + Pt(Oc[0], Oc[1], 'O', CSS.fg, 6, 16) + Pt(P[0], P[1], 'P', CSS.fg, -14, -6), msg;
    if (d <= r) msg = 'P está dentro o sobre la circunferencia: no hay tangentes desde él (o solo una, si está sobre ella).';
    else { var ang = Math.acos(r / d), T1 = [Oc[0] - r * Math.cos(ang), Oc[1] - r * Math.sin(ang)], T2 = [Oc[0] - r * Math.cos(ang), Oc[1] + r * Math.sin(ang)];
      b += Ci(M[0], M[1], d / 2, CSS.mu, 1, '4 3') + Pt(M[0], M[1], 'M', CSS.mu, -4, 16) + ext(P, T1, 30) + ext(P, T2, 30) + L(Oc[0], Oc[1], T1[0], T1[1], CSS.c4, 1.2) + L(Oc[0], Oc[1], T2[0], T2[1], CSS.c4, 1.2) + Pt(T1[0], T1[1], 'T₁', CSS.c4, -10, -10) + Pt(T2[0], T2[1], 'T₂', CSS.c4, -10, 20);
      msg = 'PT = √(OP² − r²) = √(' + d + '² − ' + r + '²) = <b>' + f1(Math.sqrt(d * d - r * r)) + '</b>. El ángulo OTP es recto: T está en la circunferencia de diámetro OP.'; }
    $(root, '[data-g]').innerHTML = G(440, 280, b); $(root, '[data-out]').innerHTML = msg; });
};

/* 6 · elipse del jardinero */
S.elipse = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('c', 'semidistancia focal c', 10, 140, 1, 90) + slider('a', 'semieje mayor a (cuerda = 2a)', 20, 190, 1, 150) + slider('t', 'posición del lápiz (°)', 0, 360, 1, 60) + '</div><div data-g></div><div class="out" data-out></div>';
  wire(root, function () { var c = V(root, 'c'), a = V(root, 'a'), t = V(root, 't') * Math.PI / 180; O(root, 'c', c); O(root, 'a', a); O(root, 't', V(root, 't') + '°');
    var cx = 220, cy = 140, b = L(10, cy, 430, cy, CSS.mu, .6, '6 3'), msg;
    if (a <= c) { msg = '✗ La cuerda (2a) debe ser mayor que la distancia entre focos (2c).'; }
    else { var bb = Math.sqrt(a * a - c * c), F1 = [cx - c, cy], F2 = [cx + c, cy], P = [cx + a * Math.cos(t), cy - bb * Math.sin(t)];
      b += '<ellipse cx="' + cx + '" cy="' + cy + '" rx="' + a + '" ry="' + bb.toFixed(1) + '" fill="none" stroke="' + CSS.ac + '" stroke-width="2.2"/>' + L(F1[0], F1[1], P[0], P[1], CSS.c4, 1.4) + L(F2[0], F2[1], P[0], P[1], CSS.c4, 1.4) + Pt(F1[0], F1[1], 'F', CSS.c5, -6, 16) + Pt(F2[0], F2[1], 'F′', CSS.c5, -6, 16) + Pt(P[0], P[1], 'P', CSS.c4);
      msg = 'PF + PF′ = ' + f1(dist(P, F1)) + ' + ' + f1(dist(P, F2)) + ' = <b>' + f1(dist(P, F1) + dist(P, F2)) + '</b> = 2a. Semieje menor b = √(a² − c²) = ' + f1(bb) + '. Excentricidad c/a = ' + f1(c / a) + (c / a < .3 ? ' (casi una circunferencia).' : '.'); }
    $(root, '[data-g]').innerHTML = G(440, 280, b); $(root, '[data-out]').innerHTML = msg; });
};

/* 7 · punto en diédrico */
S.punto = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('c', 'cota (mm)', -80, 80, 1, 40) + slider('a', 'alejamiento (mm)', -80, 80, 1, 30) + '</div><div data-g></div><div class="out" data-out></div>';
  wire(root, function () { var c = V(root, 'c'), a = V(root, 'a'); O(root, 'c', c); O(root, 'a', a);
    var y = 130, x = 220, b = L(20, y, 420, y, CSS.fg, 1.6) + L(24, y + 6, 42, y + 6, CSS.fg, 1.6) + L(398, y + 6, 416, y + 6, CSS.fg, 1.6) + Tx(416, y - 6, 'LT', CSS.fg, 11, 'end');
    b += L(x, Math.min(y - c, y + a) - 4, x, Math.max(y - c, y + a) + 4, CSS.mu, 1, '3 3') + Pt(x, y - c, 'A₂', CSS.ac, 8, 4) + Pt(x, y + a, 'A₁', CSS.c4, 8, 14);
    var q = c > 0 && a > 0 ? 'primer cuadrante' : c > 0 && a < 0 ? 'segundo cuadrante' : c < 0 && a < 0 ? 'tercer cuadrante' : c < 0 && a > 0 ? 'cuarto cuadrante' : c === 0 && a === 0 ? 'la línea de tierra' : c === 0 ? 'el plano horizontal' : 'el plano vertical';
    $(root, '[data-g]').innerHTML = G(440, 260, b);
    $(root, '[data-out]').innerHTML = 'El punto está en <b>' + q + '</b>. A₂ queda ' + (c >= 0 ? 'a ' + c + ' mm sobre' : 'a ' + (-c) + ' mm bajo') + ' la LT (cota) y A₁ ' + (a >= 0 ? 'a ' + a + ' mm bajo' : 'a ' + (-a) + ' mm sobre') + ' la LT (alejamiento).' + (c === -a && c !== 0 ? ' Las proyecciones coinciden: está en el segundo bisector.' : c === a && c !== 0 ? ' Cota = alejamiento: está en el primer bisector.' : ''); });
};

/* 8 · pertenencia */
S.pertenencia = function (root) {
  quiz(root, [
    { q: 'Un plano tiene solo traza vertical, paralela a la LT. ¿Qué plano es?', o: ['Horizontal', 'Frontal', 'Oblicuo', 'De perfil'], a: 0, why: 'Paralelo al PH: no lo corta.' },
    { q: 'Un plano tiene α₁ oblicua y α₂ perpendicular a la LT. ¿Qué plano es?', o: ['Proyectante horizontal', 'Proyectante vertical', 'Frontal', 'Horizontal'], a: 0, why: 'Es perpendicular al PH (vertical).' },
    { q: 'Las trazas de una recta están sobre α₁ y α₂. ¿Pertenece la recta al plano α?', o: ['Sí', 'No', 'Solo si es horizontal'], a: 0, why: 'Condición de pertenencia.' },
    { q: 'Una recta tiene r₂ paralela a la LT y r₁ paralela a α₁. ¿Qué es?', o: ['Una horizontal del plano α', 'Una frontal del plano α', 'Una recta de punta'], a: 0, why: 'Horizontal de plano.' },
    { q: 'Para situar un punto en un plano oblicuo conocida su proyección horizontal, ¿qué usas?', o: ['Una recta del plano que pase por él (horizontal o frontal)', 'Una homotecia', 'La mediatriz'], a: 0, why: 'El punto debe estar en una recta del plano.' },
    { q: 'La intersección de dos planos oblicuos α y β pasa por…', o: ['α₁∩β₁ y α₂∩β₂', 'α₁∩β₂ y α₂∩β₁', 'el origen siempre'], a: 0, why: 'Cortes de trazas homónimas.' }], 'Diédrico');
};

/* 12 · CAD */
S.cad = function (root) {
  quiz(root, [
    { q: 'Redondear la esquina de dos líneas con un arco de radio 5.', o: ['Empalme (enlace)', 'Extrusión', 'Simetría', 'Escala'], a: 0, why: 'Equivale al enlace de dos rectas.' },
    { q: 'Hacer un tornillo a partir de su perfil girado sobre el eje.', o: ['Revolución', 'Extrusión', 'Desplazar', 'Capas'], a: 0, why: 'Sólido de revolución.' },
    { q: 'Dar 10 mm de espesor a un contorno 2D.', o: ['Extrusión', 'Revolución', 'Empalme', 'Girar'], a: 0, why: 'Prisma.' },
    { q: 'Dibujar la mitad de una pieza simétrica y completarla.', o: ['Simetría', 'Escala', 'Matriz', 'Empalme'], a: 0, why: 'Ahorra trabajo y garantiza la simetría.' },
    { q: 'Taladrar un agujero en un bloque 3D.', o: ['Resta booleana', 'Unión', 'Extrusión', 'Capas'], a: 0, why: 'Se resta un cilindro al bloque.' },
    { q: 'Separar ejes, cotas y aristas para imprimir con distintos grosores.', o: ['Capas', 'Bloques', 'Escala', 'Revolución'], a: 0, why: 'Cada capa con su tipo y grosor de línea.' }], 'Elige la orden');
};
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
