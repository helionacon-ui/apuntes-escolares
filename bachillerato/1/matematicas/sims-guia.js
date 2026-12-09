/* Simuladores propios de Matemáticas I. Se registran en window.AE_SIMS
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

/* 1 · logaritmos */
S.logs = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('a', 'base a', .2, 10, .1, 2) + slider('x', 'número x', .1, 1000, .1, 8) + slider('n', 'índice de la raíz n', 2, 6, 1, 3) + '</div><div class="out" data-out></div>';
  wire(root, function () { var a = V(root, 'a'), x = V(root, 'x'), n = V(root, 'n'); O(root, 'a', fr(a)); O(root, 'x', fr(x)); O(root, 'n', n);
    if (Math.abs(a - 1) < 1e-9) { $(root, '[data-out]').innerHTML = 'La base no puede ser 1: 1 elevado a cualquier número da 1.'; return; }
    var y = Math.log(x) / Math.log(a);
    $(root, '[data-out]').innerHTML = 'log<sub>' + fr(a) + '</sub> ' + fr(x) + ' = <b>' + fr(y) + '</b> porque ' + fr(a) + '<sup>' + fr(y) + '</sup> = ' + fr(Math.pow(a, y)) +
      '<br>Cambio de base: ln ' + fr(x) + ' / ln ' + fr(a) + ' = ' + fr(Math.log(x)) + ' / ' + fr(Math.log(a)) + ' = ' + fr(y) +
      '<br>log ' + fr(x) + ' = ' + fr(Math.log10(x)) + ' · ln ' + fr(x) + ' = ' + fr(Math.log(x)) +
      '<br>Raíz: <sup>' + n + '</sup>√' + fr(x) + ' = ' + fr(x) + '<sup>1/' + n + '</sup> = <b>' + fr(Math.pow(x, 1 / n)) + '</b>' +
      '<br><span class="muted">' + (a > 1 ? 'Base mayor que 1: el logaritmo crece con x.' : 'Base entre 0 y 1: el logaritmo decrece con x.') + '</span>'; });
};

/* 2 · complejos */
S.complejo = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('a', 'Re z', -4, 4, .5, 3) + slider('b', 'Im z', -4, 4, .5, 2) + slider('c', 'Re w', -4, 4, .5, 1) + slider('d', 'Im w', -4, 4, .5, -1) + '</div><div data-svg></div><div class="out" data-out></div>';
  function pol(a, b) { var r = Math.hypot(a, b), t = Math.atan2(b, a) / D; if (t < 0) t += 360; return [r, t]; }
  function bin(a, b) { return fr(a) + (b < 0 ? ' − ' : ' + ') + fr(Math.abs(b)) + 'i'; }
  wire(root, function () { var a = V(root, 'a'), b = V(root, 'b'), c = V(root, 'c'), d = V(root, 'd'); ['a', 'b', 'c', 'd'].forEach(function (k) { O(root, k, fr(V(root, k))); });
    var sa = a + c, sb = b + d, pa = a * c - b * d, pb = a * d + b * c, pz = pol(a, b), pw = pol(c, d), pp = pol(pa, pb), m = Math.max(5, Math.abs(pa) + 1, Math.abs(pb) + 1, Math.abs(sa) + 1, Math.abs(sb) + 1);
    var P = Plot(400, 400, [-m, m], [-m, m], 26).axes();
    P.seg(0, 0, a, b, CSS.ac, 3).dot(a, b, CSS.ac, 5).seg(0, 0, c, d, CSS.c4, 3).dot(c, d, CSS.c4, 5).seg(0, 0, sa, sb, CSS.c6, 2, true).dot(sa, sb, CSS.c6, 4).seg(0, 0, pa, pb, CSS.c3, 2.5).dot(pa, pb, CSS.c3, 5);
    P.text(a, b + m * .07, 'z', CSS.ac).text(c, d + m * .07, 'w', CSS.c4).text(sa, sb + m * .07, 'z+w', CSS.c6).text(pa, pb + m * .07, 'z·w', CSS.c3);
    $(root, '[data-svg]').innerHTML = P.svg('Complejos en el plano');
    $(root, '[data-out]').innerHTML = 'z = ' + bin(a, b) + ' = ' + fr(pz[0]) + '<sub>' + E(pz[1], 1) + '°</sub> · w = ' + bin(c, d) + ' = ' + fr(pw[0]) + '<sub>' + E(pw[1], 1) + '°</sub>' +
      '<br>z + w = <b>' + bin(sa, sb) + '</b><br>z · w = <b>' + bin(pa, pb) + '</b> = ' + fr(pp[0]) + '<sub>' + E(pp[1], 1) + '°</sub>' +
      '<br><span class="muted">Módulos: ' + fr(pz[0]) + ' · ' + fr(pw[0]) + ' = ' + fr(pz[0] * pw[0]) + '. Argumentos: ' + E(pz[1], 1) + '° + ' + E(pw[1], 1) + '° = ' + E((pz[1] + pw[1]) % 360, 1) + '° (mod 360°).</span>'; });
};

/* 3 · inecuación de segundo grado */
S.inecuacion = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('a', 'a', -3, 3, .5, 1) + slider('b', 'b', -6, 6, .5, -2) + slider('c', 'c', -8, 8, .5, -3) + sel('s', 'Inecuación', ['ax² + bx + c < 0', 'ax² + bx + c > 0', 'ax² + bx + c ≤ 0', 'ax² + bx + c ≥ 0']) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var a = V(root, 'a'), b = V(root, 'b'), c = V(root, 'c'), s = SV(root, 's'); O(root, 'a', fr(a)); O(root, 'b', fr(b)); O(root, 'c', fr(c));
    var f = function (x) { return a * x * x + b * x + c; }, P = Plot(420, 260, [-6, 6], [-10, 10], 26).axes().fn(f, CSS.ac);
    var pos = s === 1 || s === 3, eq = s >= 2, txt;
    if (Math.abs(a) < 1e-9) { $(root, '[data-svg]').innerHTML = P.svg('Recta'); $(root, '[data-out]').innerHTML = 'Con a = 0 no es de segundo grado: es una inecuación lineal, bx + c ' + ['<', '>', '≤', '≥'][s] + ' 0.'; return; }
    var dis = b * b - 4 * a * c, br = eq ? ['[', ']'] : ['(', ')'];
    if (dis < 0) { var sg = a > 0; txt = (sg === pos) ? 'todo ℝ (la parábola no corta el eje y está siempre ' + (sg ? 'por encima' : 'por debajo') + ')' : 'ninguna solución';
    } else { var r1 = (-b - Math.sqrt(dis)) / (2 * a), r2 = (-b + Math.sqrt(dis)) / (2 * a); if (r1 > r2) { var t = r1; r1 = r2; r2 = t; }
      P.dot(r1, 0, CSS.c4, 5).dot(r2, 0, CSS.c4, 5);
      var dentro = (a > 0) !== pos;
      if (dis === 0) txt = dentro ? (eq ? 'solo x = ' + fr(r1) : 'ninguna solución') : (eq ? 'todo ℝ' : 'ℝ − {' + fr(r1) + '}');
      else { txt = dentro ? br[0] + fr(r1) + ', ' + fr(r2) + br[1] : '(−∞, ' + fr(r1) + br[1] + ' ∪ ' + br[0] + fr(r2) + ', +∞)';
        if (dentro) P.seg(r1, 0, r2, 0, CSS.c6, 6); else { P.seg(-6, 0, r1, 0, CSS.c6, 6); P.seg(r2, 0, 6, 0, CSS.c6, 6); } }
      txt = 'Raíces x₁ = ' + fr(r1) + ', x₂ = ' + fr(r2) + '.<br>Solución: <b>' + txt + '</b>'; }
    if (dis < 0) txt = 'Discriminante negativo: sin raíces reales.<br>Solución: <b>' + txt + '</b>';
    $(root, '[data-svg]').innerHTML = P.svg('Parábola y solución');
    $(root, '[data-out]').innerHTML = 'Δ = b² − 4ac = ' + fr(dis) + '<br>' + txt; });
};

/* 4 · triángulo (LAL) */
S.triangulo = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('b', 'lado b', 1, 12, .5, 8) + slider('c', 'lado c', 1, 12, .5, 5) + slider('al', 'ángulo α (°)', 5, 175, 1, 60) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var b = V(root, 'b'), c = V(root, 'c'), al = V(root, 'al'); O(root, 'b', fr(b)); O(root, 'c', fr(c)); O(root, 'al', al + '°');
    var a = Math.sqrt(b * b + c * c - 2 * b * c * Math.cos(al * D)), be = Math.acos((a * a + c * c - b * b) / (2 * a * c)) / D, ga = 180 - al - be, S2 = .5 * b * c * Math.sin(al * D);
    var Bx = c, Cx = b * Math.cos(al * D), Cy = b * Math.sin(al * D), xs = [0, Bx, Cx], minx = Math.min.apply(null, xs), maxx = Math.max.apply(null, xs), k = Math.min(340 / (maxx - minx), 200 / Math.max(Cy, .1));
    var X = function (x) { return 40 + (x - minx) * k; }, Y = function (y) { return 230 - y * k; };
    var g = '<polygon points="' + X(0) + ',' + Y(0) + ' ' + X(Bx) + ',' + Y(0) + ' ' + X(Cx) + ',' + Y(Cy) + '" fill="' + CSS.ac + '" fill-opacity=".12" stroke="' + CSS.ac + '" stroke-width="2.5"/>' +
      T(X(0) - 10, Y(0) + 16, 'A', CSS.fg, 14, 'middle', 1) + T(X(Bx) + 10, Y(0) + 16, 'B', CSS.fg, 14, 'middle', 1) + T(X(Cx), Y(Cy) - 8, 'C', CSS.fg, 14, 'middle', 1) +
      T((X(0) + X(Bx)) / 2, Y(0) + 18, 'c', CSS.c4, 14, 'middle', 1) + T((X(0) + X(Cx)) / 2 - 10, (Y(0) + Y(Cy)) / 2, 'b', CSS.c4, 14, 'end', 1) + T((X(Bx) + X(Cx)) / 2 + 10, (Y(0) + Y(Cy)) / 2, 'a', CSS.c4, 14, 'start', 1);
    $(root, '[data-svg]').innerHTML = svgw(440, 260, g);
    $(root, '[data-out]').innerHTML = 'Coseno: a² = b² + c² − 2bc·cos α = ' + fr(b * b) + ' + ' + fr(c * c) + ' − ' + fr(2 * b * c) + '·' + fr(Math.cos(al * D)) + ' → <b>a = ' + fr(a) + '</b>' +
      '<br>β = <b>' + E(be, 2) + '°</b> · γ = 180° − α − β = <b>' + E(ga, 2) + '°</b><br>Comprobación con el seno: a/sen α = ' + fr(a / Math.sin(al * D)) + ' · b/sen β = ' + fr(b / Math.sin(be * D)) + ' · c/sen γ = ' + fr(c / Math.sin(ga * D)) +
      '<br>Área = ½·b·c·sen α = <b>' + fr(S2) + '</b>'; });
};

/* 5 · circunferencia goniométrica */
S.circulo = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('t', 'ángulo (°)', 0, 360, 1, 30) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var t = V(root, 't'), s = Math.sin(t * D), c = Math.cos(t * D); O(root, 't', t + '°');
    var P = Plot(340, 340, [-1.4, 1.4], [-1.4, 1.4], 26).axes();
    P.fn(function (x) { return Math.sqrt(1 - x * x); }, CSS.ln, 2, false, -1, 1).fn(function (x) { return -Math.sqrt(1 - x * x); }, CSS.ln, 2, false, -1, 1);
    P.seg(0, 0, c, s, CSS.ac, 2.5).seg(c, 0, c, s, CSS.c4, 3.5).seg(0, 0, c, 0, CSS.c2, 3.5).dot(c, s, CSS.ac, 6);
    var t2 = (180 - t + 360) % 360, t3 = (360 - t) % 360; P.dot(Math.cos(t2 * D), Math.sin(t2 * D), CSS.c4, 4).dot(Math.cos(t3 * D), Math.sin(t3 * D), CSS.c2, 4);
    $(root, '[data-svg]').innerHTML = P.svg('Circunferencia goniométrica');
    var q = t % 90 === 0 ? 'sobre un eje' : (t < 90 ? '1.º' : t < 180 ? '2.º' : t < 270 ? '3.º' : '4.º') + ' cuadrante';
    $(root, '[data-out]').innerHTML = t + '° = ' + E(t * D, 4) + ' rad · ' + q + '<br><span style="color:var(--c4)">sen</span> = <b>' + E(s, 4) + '</b> · <span style="color:var(--c2)">cos</span> = <b>' + E(c, 4) + '</b> · tan = <b>' + (Math.abs(c) < 1e-9 ? 'no existe' : E(s / c, 4)) + '</b>' +
      '<br>Mismo seno: <b>' + t2 + '°</b> (punto rojo) · mismo coseno: <b>' + t3 + '°</b> (punto verde)<br><span class="muted">sen² + cos² = ' + E(s * s + c * c, 4) + '</span>'; });
};

/* 6 · vectores */
S.vectores = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('u1', 'u₁', -5, 5, 1, 4) + slider('u2', 'u₂', -5, 5, 1, 1) + slider('v1', 'v₁', -5, 5, 1, 1) + slider('v2', 'v₂', -5, 5, 1, 3) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var u1 = V(root, 'u1'), u2 = V(root, 'u2'), v1 = V(root, 'v1'), v2 = V(root, 'v2'); ['u1', 'u2', 'v1', 'v2'].forEach(function (k) { O(root, k, V(root, k)); });
    var P = Plot(400, 400, [-10, 10], [-10, 10], 26).axes();
    P.seg(0, 0, u1, u2, CSS.ac, 3).dot(u1, u2, CSS.ac, 4).seg(0, 0, v1, v2, CSS.c4, 3).dot(v1, v2, CSS.c4, 4).seg(0, 0, u1 + v1, u2 + v2, CSS.c6, 2, true).dot(u1 + v1, u2 + v2, CSS.c6, 4);
    P.text(u1, u2 + .8, 'u', CSS.ac).text(v1, v2 + .8, 'v', CSS.c4).text(u1 + v1, u2 + v2 + .8, 'u+v', CSS.c6);
    var dot = u1 * v1 + u2 * v2, mu = Math.hypot(u1, u2), mv = Math.hypot(v1, v2), ang = mu && mv ? Math.acos(Math.max(-1, Math.min(1, dot / (mu * mv)))) / D : NaN;
    $(root, '[data-svg]').innerHTML = P.svg('Dos vectores y su suma');
    $(root, '[data-out]').innerHTML = 'u + v = (' + (u1 + v1) + ', ' + (u2 + v2) + ') · |u| = ' + fr(mu) + ' · |v| = ' + fr(mv) + '<br>u·v = ' + u1 + '·' + v1 + ' + ' + u2 + '·' + v2 + ' = <b>' + dot + '</b>' +
      (isFinite(ang) ? ' · ángulo = <b>' + E(ang, 2) + '°</b>' + (dot === 0 ? ' <b>(perpendiculares)</b>' : (Math.abs(u1 * v2 - u2 * v1) < 1e-9 ? ' <b>(paralelos)</b>' : '')) + '<br>Proyección de u sobre v: u·v/|v| = ' + fr(dot / mv) : ''); });
};

/* 7 · dos rectas */
S.recta = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('A', 'r: A', -5, 5, 1, 2) + slider('B', 'r: B', -5, 5, 1, -1) + slider('C', 'r: C', -8, 8, 1, -1) + slider('A2', 's: A′', -5, 5, 1, 1) + slider('B2', 's: B′', -5, 5, 1, 1) + slider('C2', 's: C′', -8, 8, 1, -4) +
    slider('px', 'punto P: x', -6, 6, 1, 4) + slider('py', 'punto P: y', -6, 6, 1, 1) + '</div><div data-svg></div><div class="out" data-out></div>';
  function line(P, A, B, C, col) { if (Math.abs(B) > 1e-9) P.fn(function (x) { return (-C - A * x) / B; }, col, 2.5); else if (Math.abs(A) > 1e-9) P.seg(-C / A, -8, -C / A, 8, col, 2.5); }
  function term(k, v, first) { if (k === 0) return ''; var a = Math.abs(k), s = (k < 0 ? (first ? '−' : ' − ') : (first ? '' : ' + ')); return s + (v && a === 1 ? '' : a) + v; }
  function eq(A, B, C) { var t = term(A, 'x', true); t += term(B, 'y', !t); t += term(C, '', !t); return (t || '0') + ' = 0'; }
  wire(root, function () { var k = ['A', 'B', 'C', 'A2', 'B2', 'C2', 'px', 'py'], v = {}; k.forEach(function (q) { v[q] = V(root, q); O(root, q, v[q]); });
    var P = Plot(400, 400, [-8, 8], [-8, 8], 26).axes(); line(P, v.A, v.B, v.C, CSS.ac); line(P, v.A2, v.B2, v.C2, CSS.c4); P.dot(v.px, v.py, CSS.c6, 5).text(v.px + .6, v.py + .6, 'P', CSS.c6, 'start');
    var det = v.A * v.B2 - v.A2 * v.B, out;
    if ((v.A === 0 && v.B === 0) || (v.A2 === 0 && v.B2 === 0)) out = 'A y B no pueden ser ambos 0.';
    else if (det !== 0) { var x = (-v.C * v.B2 + v.C2 * v.B) / det, y = (-v.A * v.C2 + v.A2 * v.C) / det; P.dot(x, y, CSS.c3, 5);
      var cs = Math.abs(v.A * v.A2 + v.B * v.B2) / (Math.hypot(v.A, v.B) * Math.hypot(v.A2, v.B2));
      out = '<b>Secantes</b> en (' + fr(x) + ', ' + fr(y) + ') · ángulo = <b>' + E(Math.acos(Math.min(1, cs)) / D, 2) + '°</b>' + (v.A * v.A2 + v.B * v.B2 === 0 ? ' (perpendiculares)' : ''); }
    else out = (v.A * v.C2 - v.A2 * v.C === 0 && v.B * v.C2 - v.B2 * v.C === 0) ? '<b>Coincidentes</b>' : '<b>Paralelas</b> · distancia entre ellas = ' + fr(Math.abs(v.C2 * (v.A !== 0 ? v.A / v.A2 : v.B / v.B2) - v.C) / Math.hypot(v.A, v.B));
    $(root, '[data-svg]').innerHTML = P.svg('Dos rectas');
    $(root, '[data-out]').innerHTML = '<span style="color:var(--ac)">r: ' + eq(v.A, v.B, v.C) + '</span> · <span style="color:var(--c4)">s: ' + eq(v.A2, v.B2, v.C2) + '</span><br>' + out +
      ((v.A || v.B) ? '<br>d(P, r) = |' + v.A + '·(' + v.px + ') + ' + v.B + '·(' + v.py + ') + (' + v.C + ')| / √' + (v.A * v.A + v.B * v.B) + ' = <b>' + fr(Math.abs(v.A * v.px + v.B * v.py + v.C) / Math.hypot(v.A, v.B)) + '</b>' : ''); });
};

/* 8 · cónicas */
S.conica = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('t', 'Cónica', ['Circunferencia', 'Elipse', 'Hipérbola', 'Parábola']) + slider('a', 'a (o radio, o p)', .5, 6, .5, 5) + slider('b', 'b', .5, 6, .5, 3) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var t = SV(root, 't'), a = V(root, 'a'), b = V(root, 'b'); O(root, 'a', fr(a)); O(root, 'b', fr(b));
    var P = Plot(420, 420, [-8, 8], [-8, 8], 26).axes(), out;
    if (t === 0) { P.fn(function (x) { return Math.sqrt(a * a - x * x); }, CSS.ac, 3, false, -a, a).fn(function (x) { return -Math.sqrt(a * a - x * x); }, CSS.ac, 3, false, -a, a).dot(0, 0, CSS.c4, 4);
      out = 'x² + y² = ' + fr(a * a) + ' · centro (0, 0) · radio <b>' + fr(a) + '</b> · e = 0'; }
    else if (t === 1) { var A = Math.max(a, b), B = Math.min(a, b), c = Math.sqrt(A * A - B * B), hx = a >= b;
      if (hx) P.fn(function (x) { return B * Math.sqrt(Math.max(0, 1 - x * x / (A * A))); }, CSS.ac, 3, false, -A, A).fn(function (x) { return -B * Math.sqrt(Math.max(0, 1 - x * x / (A * A))); }, CSS.ac, 3, false, -A, A).dot(c, 0, CSS.c4, 5).dot(-c, 0, CSS.c4, 5);
      else P.fn(function (x) { return A * Math.sqrt(Math.max(0, 1 - x * x / (B * B))); }, CSS.ac, 3, false, -B, B).fn(function (x) { return -A * Math.sqrt(Math.max(0, 1 - x * x / (B * B))); }, CSS.ac, 3, false, -B, B).dot(0, c, CSS.c4, 5).dot(0, -c, CSS.c4, 5);
      out = 'x²/' + fr(a * a) + ' + y²/' + fr(b * b) + ' = 1 · semiejes ' + fr(A) + ' y ' + fr(B) + ' · c = √(' + fr(A * A) + ' − ' + fr(B * B) + ') = ' + fr(c) + '<br>Focos (' + (hx ? '±' + fr(c) + ', 0' : '0, ±' + fr(c)) + ') · e = c/a = <b>' + fr(c / A) + '</b>'; }
    else if (t === 2) { var c2 = Math.sqrt(a * a + b * b);
      P.fn(function (x) { return x >= a ? b * Math.sqrt(x * x / (a * a) - 1) : NaN; }, CSS.ac, 3, false, a, 8).fn(function (x) { return x >= a ? -b * Math.sqrt(x * x / (a * a) - 1) : NaN; }, CSS.ac, 3, false, a, 8)
       .fn(function (x) { return x <= -a ? b * Math.sqrt(x * x / (a * a) - 1) : NaN; }, CSS.ac, 3, false, -8, -a).fn(function (x) { return x <= -a ? -b * Math.sqrt(x * x / (a * a) - 1) : NaN; }, CSS.ac, 3, false, -8, -a)
       .fn(function (x) { return b / a * x; }, CSS.mu, 1.5, true).fn(function (x) { return -b / a * x; }, CSS.mu, 1.5, true).dot(c2, 0, CSS.c4, 5).dot(-c2, 0, CSS.c4, 5).dot(a, 0, CSS.ac, 3).dot(-a, 0, CSS.ac, 3);
      out = 'x²/' + fr(a * a) + ' − y²/' + fr(b * b) + ' = 1 · c = √(a² + b²) = ' + fr(c2) + '<br>Focos (±' + fr(c2) + ', 0) · e = <b>' + fr(c2 / a) + '</b> · asíntotas y = ±' + fr(b / a) + 'x'; }
    else { var p = a; P.fn(function (x) { return x >= 0 ? Math.sqrt(2 * p * x) : NaN; }, CSS.ac, 3, false, 0, 8).fn(function (x) { return x >= 0 ? -Math.sqrt(2 * p * x) : NaN; }, CSS.ac, 3, false, 0, 8)
        .dot(p / 2, 0, CSS.c4, 5).seg(-p / 2, -8, -p / 2, 8, CSS.c2, 2, true);
      out = 'y² = ' + fr(2 * p) + 'x · foco (' + fr(p / 2) + ', 0) · directriz x = −' + fr(p / 2) + ' · e = 1<br><span class="muted">En la parábola solo se usa a (= p).</span>'; }
    $(root, '[data-svg]').innerHTML = P.svg('Cónica');
    $(root, '[data-out]').innerHTML = out + '<br><span class="muted">Puntos rojos: focos.</span>'; });
};

/* 9 · transformaciones */
var BASES = [['x²', function (x) { return x * x; }], ['√x', function (x) { return x >= 0 ? Math.sqrt(x) : NaN; }], ['1/x', function (x) { return Math.abs(x) < 1e-6 ? NaN : 1 / x; }], ['2ˣ', function (x) { return Math.pow(2, x); }],
  ['ln x', function (x) { return x > 0 ? Math.log(x) : NaN; }], ['sen x', Math.sin], ['|x|', Math.abs]];
S.transforma = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('f', 'f(x) =', BASES.map(function (b) { return b[0]; })) + slider('a', 'a', -3, 3, .5, 1) + slider('h', 'h', -4, 4, .5, 0) + slider('k', 'k', -4, 4, .5, 0) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var b = BASES[SV(root, 'f')], a = V(root, 'a'), h = V(root, 'h'), k = V(root, 'k'); O(root, 'a', fr(a)); O(root, 'h', fr(h)); O(root, 'k', fr(k));
    var P = Plot(420, 360, [-6, 6], [-5, 6], 26).axes();
    P.fn(b[1], CSS.mu, 2, true).fn(function (x) { var y = b[1](x - h); return a * y + k; }, CSS.ac, 3);
    $(root, '[data-svg]').innerHTML = P.svg('Función transformada');
    var d = []; if (h) d.push('se desplaza ' + fr(Math.abs(h)) + ' a la ' + (h > 0 ? 'derecha' : 'izquierda')); if (k) d.push(fr(Math.abs(k)) + (k > 0 ? ' arriba' : ' abajo'));
    if (a < 0) d.push('se refleja en el eje X'); if (Math.abs(a) !== 1 && a !== 0) d.push((Math.abs(a) > 1 ? 'se estira' : 'se comprime') + ' verticalmente (×' + fr(Math.abs(a)) + ')');
    $(root, '[data-out]').innerHTML = 'y = ' + fr(a) + '·' + b[0].replace('x', '(x ' + (h < 0 ? '+ ' + fr(-h) : '− ' + fr(h)) + ')') + (k < 0 ? ' − ' + fr(-k) : ' + ' + fr(k)) + '<br>' + (d.length ? 'La gráfica ' + d.join(', ') + '.' : 'Es la función base.') + '<br><span class="muted">Discontinua: la función base.</span>'; });
};

/* 10 · regresión */
S.regresion = function (root) {
  var pts = [[1, 52], [2, 55], [3, 61], [4, 63], [5, 68], [6, 70], [7, 76], [8, 79]];
  root.innerHTML += '<div class="ctl">' + sel('i', 'Punto a mover', pts.map(function (p, i) { return 'punto ' + (i + 1); })) + slider('y', 'valor y del punto', 30, 100, 1, 52) + '</div><div data-svg></div><div class="out" data-out></div>';
  var si = $(root, '[data-k="i"]'), sy = $(root, '[data-k="y"]');
  si.addEventListener('input', function () { sy.value = pts[+si.value][1]; draw(); });
  sy.addEventListener('input', function () { pts[+si.value][1] = +sy.value; draw(); });
  function draw() { O(root, 'y', sy.value); var n = pts.length, mx = 0, my = 0; pts.forEach(function (p) { mx += p[0] / n; my += p[1] / n; });
    var sxy = 0, sx = 0, s2y = 0; pts.forEach(function (p) { sxy += p[0] * p[1] / n; sx += p[0] * p[0] / n; s2y += p[1] * p[1] / n; }); sxy -= mx * my; sx -= mx * mx; s2y -= my * my;
    var m = sxy / sx, r = sxy / Math.sqrt(sx * s2y), P = Plot(420, 300, [0, 9], [25, 105], 30).axes();
    pts.forEach(function (p, i) { P.dot(p[0], p[1], i === +si.value ? CSS.c4 : CSS.ac, i === +si.value ? 7 : 5); });
    P.fn(function (x) { return my + m * (x - mx); }, CSS.c6, 2.5).dot(mx, my, CSS.c3, 5);
    $(root, '[data-svg]').innerHTML = P.svg('Nube de puntos y recta de regresión');
    $(root, '[data-out]').innerHTML = 'x̄ = ' + fr(mx) + ' · ȳ = ' + fr(my) + ' · s<sub>xy</sub> = <b>' + fr(sxy) + '</b><br>r = <b>' + E(r, 3) + '</b> (' + (Math.abs(r) > .8 ? 'fuerte' : Math.abs(r) > .5 ? 'moderada' : 'débil') + ', ' + (r >= 0 ? 'positiva' : 'negativa') + ')' +
      '<br>Recta de y sobre x: <b>y = ' + E(m, 3) + 'x ' + (my - m * mx < 0 ? '− ' : '+ ') + E(Math.abs(my - m * mx), 3) + '</b> · predicción para x = 4,5: ' + E(my + m * (4.5 - mx), 2); }
  draw();
};

})();
