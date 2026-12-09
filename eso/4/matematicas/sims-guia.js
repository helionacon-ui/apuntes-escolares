/* Simuladores propios de Matemáticas de 4.º de ESO. Se registran en window.AE_SIMS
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


/* 1 · intervalos en la recta real */
S.intervalo = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('a', 'extremo a', -8, 8, .5, -2) + slider('b', 'extremo b', -8, 8, .5, 3) + sel('t', 'Tipo', ['(a, b) abierto', '[a, b] cerrado', '[a, b) semiabierto', '(a, b] semiabierto', '(a, +∞)', '[a, +∞)', '(−∞, b)', '(−∞, b]']) +
    slider('x', 'número de prueba x', -9, 9, .25, 1) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var a = V(root, 'a'), b = V(root, 'b'), t = SV(root, 't'), x = V(root, 'x'); O(root, 'a', fr(a)); O(root, 'b', fr(b)); O(root, 'x', fr(x));
    var X = function (v) { return 230 + v * 22; }, s = '<line x1="10" y1="50" x2="450" y2="50" stroke="' + CSS.mu + '" stroke-width="1.5"/>';
    for (var k = -9; k <= 9; k++) s += '<line x1="' + X(k) + '" y1="45" x2="' + X(k) + '" y2="55" stroke="' + CSS.mu + '"/>' + (k % 2 === 0 ? T(X(k), 72, k, CSS.mu, 11) : '');
    var lo = [a, a, a, a, a, a, -Infinity, -Infinity][t], hi = [b, b, b, b, Infinity, Infinity, b, b][t], li = [0, 1, 1, 0, 0, 1, 0, 0][t], hiC = [0, 1, 0, 1, 0, 0, 0, 1][t];
    var msg = '';
    if (t < 4 && a >= b) { msg = '⚠ En un intervalo acotado el extremo izquierdo debe ser menor que el derecho (a < b).'; }
    else {
      var x1 = isFinite(lo) ? X(lo) : 10, x2 = isFinite(hi) ? X(hi) : 450;
      s += '<line x1="' + x1 + '" y1="50" x2="' + x2 + '" y2="50" stroke="' + CSS.ac + '" stroke-width="6"/>';
      if (isFinite(lo)) s += '<circle cx="' + X(lo) + '" cy="50" r="6" fill="' + (li ? CSS.ac : 'var(--surface)') + '" stroke="' + CSS.ac + '" stroke-width="2.5"/>';
      if (isFinite(hi)) s += '<circle cx="' + X(hi) + '" cy="50" r="6" fill="' + (hiC ? CSS.ac : 'var(--surface)') + '" stroke="' + CSS.ac + '" stroke-width="2.5"/>';
      var dentro = (x > lo || (li && x === lo)) && (x < hi || (hiC && x === hi));
      s += '<circle cx="' + X(x) + '" cy="28" r="5" fill="' + (dentro ? CSS.c6 : CSS.c4) + '"/>' + T(X(x), 18, 'x', dentro ? CSS.c6 : CSS.c4, 12, 'middle', true);
      var des = (isFinite(lo) ? fr(lo) + (li ? ' ≤ ' : ' < ') : '') + 'x' + (isFinite(hi) ? (hiC ? ' ≤ ' : ' < ') + fr(hi) : '');
      msg = 'Desigualdad: <b>' + des + '</b>' + (t >= 4 ? ' (semirrecta)' : ' · longitud ' + fr(b - a)) +
        '<br>¿x = ' + fr(x) + ' pertenece? ' + (dentro ? '✓ <b>Sí</b>' : '✗ <b>No</b>') +
        '<br><span class="muted">Punto relleno: el extremo entra (corchete). Punto hueco: no entra (paréntesis). Con ∞ siempre paréntesis.</span>'; }
    $(root, '[data-svg]').innerHTML = svgw(460, 85, s);
    $(root, '[data-out]').innerHTML = msg; });
};

/* 4 · ecuación de segundo grado */
S.segundo = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('a', 'a', -3, 3, .5, 1) + slider('b', 'b', -8, 8, .5, -1) + slider('c', 'c', -9, 9, .5, -6) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var a = V(root, 'a'), b = V(root, 'b'), c = V(root, 'c'); O(root, 'a', fr(a)); O(root, 'b', fr(b)); O(root, 'c', fr(c));
    var f = function (x) { return a * x * x + b * x + c; }, P = Plot(420, 260, [-7, 7], [-12, 12], 26).axes().fn(f, CSS.ac), h = 'Ecuación: <b>' + lin([a, b, c], ['x²', 'x', '']) + ' = 0</b><br>';
    if (Math.abs(a) < 1e-9) { h += 'Con a = 0 es de primer grado: ' + (b ? 'x = ' + fr(-c / b) : (c ? 'sin solución' : 'infinitas soluciones')) + '.'; }
    else { var d = b * b - 4 * a * c, xv = -b / (2 * a); P.dot(xv, f(xv), CSS.c5, 4);
      h += 'Δ = b² − 4ac = ' + fr(b * b) + ' − ' + (4 * a * c < 0 ? '(' + fr(4 * a * c) + ')' : fr(4 * a * c)) + ' = <b>' + fr(d) + '</b><br>';
      if (d > 0) { var r1 = (-b - Math.sqrt(d)) / (2 * a), r2 = (-b + Math.sqrt(d)) / (2 * a); P.dot(r1, 0, CSS.c4, 5).dot(r2, 0, CSS.c4, 5); h += 'Δ > 0: <b>dos soluciones</b> x = (' + fr(-b) + ' ± √' + fr(d) + ') / ' + fr(2 * a) + ' → x₁ = ' + fr(Math.min(r1, r2)) + ', x₂ = ' + fr(Math.max(r1, r2)) + '<br>Comprobación: suma ' + fr(r1 + r2) + ' = −b/a, producto ' + fr(r1 * r2) + ' = c/a.'; }
      else if (Math.abs(d) < 1e-9) { P.dot(xv, 0, CSS.c4, 5); h += 'Δ = 0: <b>una solución doble</b> x = ' + fr(xv) + ' (la parábola toca el eje en el vértice).'; }
      else h += 'Δ < 0: <b>sin soluciones reales</b>: la parábola no corta el eje X.';
      h += '<br><span class="muted">Vértice (' + fr(xv) + ', ' + fr(f(xv)) + ') · ' + (a > 0 ? 'abre hacia arriba' : 'abre hacia abajo') + '.</span>'; }
    $(root, '[data-svg]').innerHTML = P.svg('Parábola y soluciones');
    $(root, '[data-out]').innerHTML = h; });
};

/* 12 · probabilidad: lanzar dados */
S.dados = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('e', 'Suceso', ['suma = 7', 'suma ≥ 10', 'sacar al menos un 6', 'dos números iguales', 'suma par']) + slider('n', 'lanzamientos por tanda', 10, 1000, 10, 100) + btn('Lanzar', 'data-go') + btn('Reiniciar', 'data-r') + '</div><div data-svg></div><div class="out" data-out></div>';
  var tot = 0, exi = 0, hist = [];
  var ev = [function (a, b) { return a + b === 7; }, function (a, b) { return a + b >= 10; }, function (a, b) { return a === 6 || b === 6; }, function (a, b) { return a === b; }, function (a, b) { return (a + b) % 2 === 0; }];
  function teor(k) { var f = 0; for (var a = 1; a <= 6; a++) for (var b = 1; b <= 6; b++) if (ev[k](a, b)) f++; return f; }
  function draw() { var k = SV(root, 'e'), fav = teor(k), p = fav / 36, P = Plot(440, 200, [0, Math.max(10, hist.length)], [0, 1], 30).axes();
    P.seg(0, p, Math.max(10, hist.length), p, CSS.c6, 2, true);
    if (hist.length) P.fn(function (x) { var i = Math.min(hist.length - 1, Math.max(0, Math.round(x) - 1)); return hist[i]; }, CSS.ac, 2.5, false, 1, hist.length);
    $(root, '[data-svg]').innerHTML = P.svg('Frecuencia relativa frente a probabilidad');
    $(root, '[data-out]').innerHTML = 'Laplace: casos favorables ' + fav + ' de 36 → P = ' + fav + '/36 ≈ <b>' + E(p, 3) + '</b>' +
      (tot ? '<br>Experimento: ' + exi + ' éxitos en ' + tot + ' lanzamientos → frecuencia relativa <b>' + E(exi / tot, 3) + '</b>' : '<br>Pulsa «Lanzar».') +
      '<br><span class="muted">Cuantos más lanzamientos, más se acerca la frecuencia relativa (naranja) a la probabilidad (línea verde): ley de los grandes números.</span>'; }
  function reset() { tot = 0; exi = 0; hist = []; draw(); }
  $(root, '[data-go]').addEventListener('click', function () { var k = SV(root, 'e'), n = V(root, 'n');
    for (var i = 0; i < n; i++) { var a = 1 + Math.floor(Math.random() * 6), b = 1 + Math.floor(Math.random() * 6); tot++; if (ev[k](a, b)) exi++; }
    hist.push(exi / tot); draw(); });
  $(root, '[data-r]').addEventListener('click', reset);
  $(root, '[data-k="e"]').addEventListener('input', reset);
  wire(root, function () { O(root, 'n', V(root, 'n')); draw(); });
};
})();
