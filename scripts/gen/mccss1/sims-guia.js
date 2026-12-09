/* Simuladores propios de Matemáticas Aplicadas a las CC. SS. I. Se registran en window.AE_SIMS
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
function term(k, v, first) { if (k === 0) return ''; var a = Math.abs(k), sg = k < 0 ? (first ? '−' : ' − ') : (first ? '' : ' + '); return sg + (v && a === 1 ? '' : fr(a)) + v; }
function lin(ks, vs) { var t = ''; ks.forEach(function (k, i) { t += term(k, vs[i], !t); }); return t || '0'; }
function fr(v) { var s = E(v, 3); if (s.indexOf(',') >= 0) s = s.replace(/0+$/, '').replace(/,$/, ''); return s; }

/* 1 · porcentajes encadenados */
S.porcentaje = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('c', 'precio inicial (€)', 10, 1000, 10, 100) + slider('a', 'variación 1 (%)', -50, 50, 1, 10) + slider('b', 'variación 2 (%)', -50, 50, 1, -10) + slider('d', 'variación 3 (%)', -50, 50, 1, 0) + '</div><div class="out" data-out></div>';
  wire(root, function () { var c = V(root, 'c'), r = [V(root, 'a'), V(root, 'b'), V(root, 'd')]; O(root, 'c', c + ' €'); O(root, 'a', r[0] + ' %'); O(root, 'b', r[1] + ' %'); O(root, 'd', r[2] + ' %');
    var x = c, h = 'Precio inicial: <b>' + E(c, 2) + ' €</b>', I = 1;
    r.forEach(function (p, k) { if (!p) return; var i = 1 + p / 100; I *= i; x *= i; h += '<br>' + (p > 0 ? 'Sube ' : 'Baja ') + Math.abs(p) + ' % → × ' + E(i, 2) + ' → <b>' + E(x, 2) + ' €</b>'; });
    var tot = (I - 1) * 100, suma = r[0] + r[1] + r[2];
    h += '<br>Índice total: ' + E(I, 4) + ' → variación real <b>' + (tot >= 0 ? '+' : '') + E(tot, 2) + ' %</b><br><span class="muted">Sumar los porcentajes daría ' + (suma >= 0 ? '+' : '') + suma + ' %: ' + (Math.abs(tot - suma) < .005 ? 'coincide' : 'no coincide') + '.</span>';
    $(root, '[data-out]').innerHTML = h; });
};

/* 2 · interés compuesto y préstamos */
S.interes = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('c', 'capital (€)', 1000, 200000, 1000, 10000) + slider('r', 'tipo nominal anual (%)', .5, 10, .1, 3) + slider('t', 'años', 1, 30, 1, 10) +
    sel('n', 'Capitalización', ['anual', 'semestral', 'trimestral', 'mensual']) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var C = V(root, 'c'), r = V(root, 'r') / 100, t = V(root, 't'), n = [1, 2, 4, 12][SV(root, 'n')]; O(root, 'c', E(C, 0) + ' €'); O(root, 'r', E(r * 100, 1) + ' %'); O(root, 't', t);
    var i = r / n, N = n * t, Cf = C * Math.pow(1 + i, N), Cs = C * (1 + r * t), tae = Math.pow(1 + i, n) - 1, a = C * i / (1 - Math.pow(1 + i, -N));
    var P = Plot(420, 220, [0, t], [0, Math.max(Cf, Cs) * 1.1], 30).axes();
    P.fn(function (x) { return C * (1 + r * x); }, CSS.c2, 2.5).fn(function (x) { return C * Math.pow(1 + i, n * x); }, CSS.ac, 3);
    $(root, '[data-svg]').innerHTML = P.svg('Capital con interés simple y compuesto');
    $(root, '[data-out]').innerHTML = 'Compuesto: C = ' + E(C, 0) + '·(1 + ' + E(i * 100, 3) + ' %)<sup>' + N + '</sup> = <b>' + E(Cf, 2) + ' €</b> · simple: ' + E(Cs, 2) + ' €' +
      '<br>TAE = (1 + ' + E(i, 5) + ')<sup>' + n + '</sup> − 1 = <b>' + E(tae * 100, 3) + ' %</b>' +
      '<br>Si fuera un <b>préstamo</b> de ' + E(C, 0) + ' € a ' + t + ' años con cuotas ' + ['anuales', 'semestrales', 'trimestrales', 'mensuales'][SV(root, 'n')] + ': cuota = <b>' + E(a, 2) + ' €</b>, intereses totales ' + E(a * N - C, 2) + ' €' +
      '<br><span style="color:var(--ac)">━ compuesto</span> · <span style="color:var(--c2)">━ simple</span>'; });
};

/* 3 · Ruffini */
S.ruffini = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('a3', 'coef. x³', -5, 5, 1, 1) + slider('a2', 'coef. x²', -10, 10, 1, -6) + slider('a1', 'coef. x', -20, 20, 1, 11) + slider('a0', 'término indep.', -20, 20, 1, -6) + slider('r', 'dividir entre x − a, a =', -5, 5, 1, 1) + '</div><div data-t></div><div class="out" data-out></div>';
  wire(root, function () { var c = [V(root, 'a3'), V(root, 'a2'), V(root, 'a1'), V(root, 'a0')], a = V(root, 'r'); ['a3', 'a2', 'a1', 'a0', 'r'].forEach(function (k) { O(root, k, V(root, k)); });
    var m = [0], q = [c[0]]; for (var k = 1; k < 4; k++) { m.push(q[k - 1] * a); q.push(c[k] + m[k]); }
    var td = 'style="padding:4px 12px;text-align:center"';
    $(root, '[data-t]').innerHTML = '<table style="border-collapse:collapse;margin:6px auto;font-size:1.05em"><tr><td ' + td + '></td>' + c.map(function (v) { return '<td ' + td + '>' + v + '</td>'; }).join('') + '</tr>' +
      '<tr style="border-bottom:2px solid var(--line)"><td ' + td + '><b style="color:var(--c4)">' + a + '</b></td><td ' + td + '></td>' + m.slice(1).map(function (v) { return '<td ' + td + '>' + v + '</td>'; }).join('') + '</tr>' +
      '<tr><td ' + td + '></td>' + q.map(function (v, k) { return '<td ' + td + '><b' + (k === 3 ? ' style="color:var(--c6)"' : '') + '>' + v + '</b></td>'; }).join('') + '</tr></table>';
    var P = c[0] * a * a * a + c[1] * a * a + c[2] * a + c[3];
    $(root, '[data-out]').innerHTML = 'Cociente: <b>' + lin(q.slice(0, 3), ['x²', 'x', '']) + '</b> · resto: <b>' + q[3] + '</b>' +
      '<br>Teorema del resto: P(' + a + ') = ' + P + (P === 0 ? ' → <b>' + a + ' es raíz</b> y (x ' + (a < 0 ? '+ ' + (-a) : '− ' + a) + ') es un factor.' : ' → no es raíz.'); });
};

/* 4 · sistema 2 × 2 */
S.sistema2 = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('a', 'a', -5, 5, 1, 1) + slider('b', 'b', -5, 5, 1, 1) + slider('c', 'c', -10, 10, 1, 6) + slider('d', 'd', -5, 5, 1, 1) + slider('e', 'e', -5, 5, 1, -2) + slider('f', 'f', -10, 10, 1, -3) + '</div><div data-svg></div><div class="out" data-out></div>';
  function rect(P, a, b, c, col) { if (b) P.fn(function (x) { return (c - a * x) / b; }, col, 2.5); else if (a) P.seg(c / a, -10, c / a, 10, col, 2.5); }
  wire(root, function () { var v = {}; 'abcdef'.split('').forEach(function (k) { v[k] = V(root, k); O(root, k, v[k]); });
    var P = Plot(400, 380, [-10, 10], [-10, 10], 26).axes(); rect(P, v.a, v.b, v.c, CSS.ac); rect(P, v.d, v.e, v.f, CSS.c4);
    var det = v.a * v.e - v.b * v.d, out;
    if ((!v.a && !v.b) || (!v.d && !v.e)) out = 'Cada ecuación necesita al menos una incógnita.';
    else if (det) { var x = (v.c * v.e - v.b * v.f) / det, y = (v.a * v.f - v.c * v.d) / det; P.dot(x, y, CSS.c6, 6); out = '<b>Compatible determinado</b>: x = ' + fr(x) + ', y = ' + fr(y) + ' (rectas secantes)'; }
    else out = (v.a * v.f === v.d * v.c && v.b * v.f === v.e * v.c) ? '<b>Compatible indeterminado</b>: infinitas soluciones (rectas coincidentes)' : '<b>Incompatible</b>: sin solución (rectas paralelas)';
    $(root, '[data-svg]').innerHTML = P.svg('Dos rectas');
    $(root, '[data-out]').innerHTML = '<span style="color:var(--ac)">' + lin([v.a, v.b], ['x', 'y']) + ' = ' + fr(v.c) + '</span> · <span style="color:var(--c4)">' + lin([v.d, v.e], ['x', 'y']) + ' = ' + fr(v.f) + '</span><br>' + out; });
};

/* 5 · región factible */
S.region = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('a', 'r₁: a', 1, 5, 1, 1) + slider('b', 'r₁: b', 1, 5, 1, 2) + slider('c', 'r₁: c', 2, 20, 1, 10) + slider('d', 'r₂: a', 1, 5, 1, 3) + slider('e', 'r₂: b', 1, 5, 1, 2) + slider('f', 'r₂: c', 2, 20, 1, 18) +
    slider('px', 'punto: x', 0, 10, .5, 2) + slider('py', 'punto: y', 0, 10, .5, 2) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var v = {}; 'abcdef'.split('').concat(['px', 'py']).forEach(function (k) { v[k] = V(root, k); O(root, k, fr(v[k])); });
    var cand = [[0, 0], [v.c / v.a, 0], [v.f / v.d, 0], [0, v.c / v.b], [0, v.f / v.e]], det = v.a * v.e - v.b * v.d;
    if (det) cand.push([(v.c * v.e - v.b * v.f) / det, (v.a * v.f - v.c * v.d) / det]);
    var ok = function (p) { return p[0] >= -1e-9 && p[1] >= -1e-9 && v.a * p[0] + v.b * p[1] <= v.c + 1e-9 && v.d * p[0] + v.e * p[1] <= v.f + 1e-9; };
    var V2 = cand.filter(ok), seen = {}; V2 = V2.filter(function (p) { var k = p[0].toFixed(4) + ',' + p[1].toFixed(4); if (seen[k]) return false; seen[k] = 1; return true; });
    var cx = 0, cy = 0; V2.forEach(function (p) { cx += p[0] / V2.length; cy += p[1] / V2.length; }); V2.sort(function (p, q) { return Math.atan2(p[1] - cy, p[0] - cx) - Math.atan2(q[1] - cy, q[0] - cx); });
    var P = Plot(400, 380, [-1, 12], [-1, 12], 26).axes();
    P.s += '<polygon points="' + V2.map(function (p) { return P.X(p[0]) + ',' + P.Y(p[1]); }).join(' ') + '" fill="' + CSS.c6 + '" fill-opacity=".28"/>';
    P.fn(function (x) { return (v.c - v.a * x) / v.b; }, CSS.ac, 2.5).fn(function (x) { return (v.f - v.d * x) / v.e; }, CSS.c4, 2.5);
    V2.forEach(function (p) { P.dot(p[0], p[1], CSS.c6, 4); }); var pin = ok([v.px, v.py]); P.dot(v.px, v.py, pin ? CSS.c6 : CSS.c4, 6);
    $(root, '[data-svg]').innerHTML = P.svg('Región factible');
    $(root, '[data-out]').innerHTML = '<span style="color:var(--ac)">' + lin([v.a, v.b], ['x', 'y']) + ' ≤ ' + v.c + '</span> · <span style="color:var(--c4)">' + lin([v.d, v.e], ['x', 'y']) + ' ≤ ' + v.f + '</span> · x ≥ 0 · y ≥ 0' +
      '<br>Vértices: <b>' + V2.map(function (p) { return '(' + fr(p[0]) + ', ' + fr(p[1]) + ')'; }).join(' · ') + '</b><br>El punto (' + fr(v.px) + ', ' + fr(v.py) + ') ' + (pin ? '<b>cumple</b> todas las restricciones.' : '<b>no cumple</b> alguna restricción.'); });
};

/* 9 · descriptiva */
S.descriptiva = function (root) {
  var d = [5, 6, 6, 7, 7, 7, 8, 9, 10, 6];
  root.innerHTML += '<div class="ctl">' + d.map(function (v, k) { return slider('x' + k, 'dato ' + (k + 1), 0, 30, 1, v); }).join('') + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var x = d.map(function (_, k) { var v = V(root, 'x' + k); O(root, 'x' + k, v); return v; }), n = x.length;
    var m = x.reduce(function (s, v) { return s + v; }, 0) / n, s2 = x.reduce(function (s, v) { return s + v * v; }, 0) / n - m * m, o = x.slice().sort(function (a, b) { return a - b; }), me = (o[n / 2 - 1] + o[n / 2]) / 2;
    var P = Plot(420, 120, [0, 31], [0, 4], 20); P.seg(0, 1, 31, 1, CSS.mu, 1.5);
    var cnt = {}; o.forEach(function (v) { cnt[v] = (cnt[v] || 0) + 1; P.dot(v, 1 + cnt[v] * .5, CSS.ac, 5); });
    P.seg(m, .3, m, 3.8, CSS.c4, 2.5).seg(me, .3, me, 3.8, CSS.c6, 2.5, true);
    $(root, '[data-svg]').innerHTML = P.svg('Datos, media y mediana');
    $(root, '[data-out]').innerHTML = 'Ordenados: ' + o.join(', ') + '<br><span style="color:var(--c4)">Media</span> = <b>' + E(m, 2) + '</b> · <span style="color:var(--c6)">Mediana</span> = <b>' + E(me, 2) + '</b>' +
      '<br>Varianza = ' + E(s2, 3) + ' · desviación típica = <b>' + E(Math.sqrt(Math.max(0, s2)), 3) + '</b> · CV = ' + (m ? E(Math.sqrt(Math.max(0, s2)) / m, 3) : '—') +
      '<br><span class="muted">Sube un solo dato a 30: la media se mueve mucho; la mediana, casi nada.</span>'; });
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
