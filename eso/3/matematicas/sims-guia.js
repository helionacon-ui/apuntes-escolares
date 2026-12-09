/* Simuladores propios de Matemáticas de 3.º de ESO. Se registran en window.AE_SIMS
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
/* 1 · fracciones */
function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = b; b = a % b; a = t; } return a; }
function decimal(p, q) { var ent = Math.floor(p / q), r = p % q, dig = '', vistos = {}, i = 0;
  while (r && !(r in vistos) && i < 40) { vistos[r] = i++; r *= 10; dig += Math.floor(r / q); r %= q; }
  if (!r) return { t: ent + (dig ? ',' + dig : ''), tipo: dig ? 'decimal exacto' : 'número entero' };
  var k = vistos[r], ante = dig.slice(0, k), per = dig.slice(k);
  return { t: ent + ',' + ante + '<span style="text-decoration:overline">' + per + '</span>', tipo: ante ? 'periódico mixto' : 'periódico puro' }; }
S.fraccion = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('p', 'numerador', 1, 24, 1, 3) + slider('q', 'denominador', 1, 12, 1, 4) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var p = V(root, 'p'), q = V(root, 'q'); O(root, 'p', p); O(root, 'q', q);
    var g = gcd(p, q), enteras = Math.ceil(p / q), s = '', w = 360, cw = Math.min(110, (w - 10) / Math.max(1, enteras)) ;
    for (var u = 0; u < enteras; u++) { var cx = 10 + u * (cw + 6) + cw / 2 - 0, cy = 60, r = Math.min(50, cw / 2 - 4);
      for (var k = 0; k < q; k++) { var a0 = -Math.PI / 2 + 2 * Math.PI * k / q, a1 = a0 + 2 * Math.PI / q, lleno = u * q + k < p;
        var x0 = cx + r * Math.cos(a0), y0 = cy + r * Math.sin(a0), x1 = cx + r * Math.cos(a1), y1 = cy + r * Math.sin(a1);
        s += q === 1 ? '<circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="' + (lleno ? CSS.ac : 'none') + '" fill-opacity=".45" stroke="' + CSS.fg + '"/>' :
          '<path d="M' + cx + ',' + cy + ' L' + x0 + ',' + y0 + ' A' + r + ',' + r + ' 0 0 1 ' + x1 + ',' + y1 + ' Z" fill="' + (lleno ? CSS.ac : 'none') + '" fill-opacity=".45" stroke="' + CSS.fg + '" stroke-width="1.2"/>'; } }
    $(root, '[data-svg]').innerHTML = svgw(Math.max(140, enteras * (cw + 6) + 14), 124, s);
    var d = decimal(p, q);
    $(root, '[data-out]').innerHTML = '<b>' + p + '/' + q + '</b>' + (g > 1 ? ' = <b>' + p / g + '/' + q / g + '</b> (simplificada: se divide entre ' + g + ')' : ' (irreducible)') +
      ' = <b>' + d.t + '</b> · ' + d.tipo + (p > q ? '<br>Es mayor que la unidad: ' + Math.floor(p / q) + ' enteros y ' + (p % q) + '/' + q + '.' : '') +
      '<br><span class="muted">Una fracción irreducible da decimal exacto solo si su denominador no tiene más factores primos que 2 y 5.</span>'; });
};

/* 2 · notación científica */
S.notacion = function (root) {
  var REF = [[-10, 'el tamaño de un átomo (m)'], [-6, 'una bacteria (m)'], [-3, 'un grano de arena (m)'], [0, 'una persona (m, orden de magnitud)'], [3, 'un barrio (m)'], [6, 'la población de la Región de Murcia'], [8, 'la distancia Tierra-Sol (km)'], [9, 'la población mundial (≈ 8 · 10⁹)'], [24, 'la masa de la Tierra (≈ 6 · 10²⁴ kg)']];
  root.innerHTML += '<div class="ctl">' + inp('m', 'mantisa', 3.5) + slider('e', 'exponente', -12, 24, 1, 6) + '</div><div data-n style="font-size:1.25em;margin:8px 0;word-break:break-all"></div><div class="out" data-out></div>';
  wire(root, function () { var m = num(root, 'm'), e = V(root, 'e'); O(root, 'e', e);
    if (m === 0) { $(root, '[data-out]').innerHTML = 'La mantisa no puede ser 0.'; return; }
    var e2 = e, m2 = m; while (Math.abs(m2) >= 10) { m2 /= 10; e2++; } while (Math.abs(m2) < 1) { m2 *= 10; e2--; }
    var full = Math.abs(e2) <= 15 ? (m2 * Math.pow(10, e2)).toLocaleString('es-ES', { maximumFractionDigits: 15 }) : '(demasiadas cifras para escribirlo)';
    var ref = REF.reduce(function (b, r) { return Math.abs(r[0] - e2) < Math.abs(b[0] - e2) ? r : b; });
    $(root, '[data-n]').innerHTML = chip(E(m2, 2).replace(/,?0+$/, '') + ' · 10<sup>' + e2 + '</sup>', CSS.ac) + ' = ' + esc(full);
    $(root, '[data-out]').innerHTML = (e2 !== e || m2 !== m ? '✗ ' + m + ' no está entre 1 y 10: se corrige a ' + E(m2, 3).replace(/,?0+$/, '') + ' · 10<sup>' + e2 + '</sup>.<br>' : '✓ Bien escrito: 1 ≤ mantisa &lt; 10.<br>') +
      'Orden de magnitud: 10<sup>' + e2 + '</sup>. ' + (e2 > 0 ? 'La coma se mueve ' + e2 + ' lugares a la derecha.' : e2 < 0 ? 'La coma se mueve ' + (-e2) + ' lugares a la izquierda.' : 'No se mueve la coma.') +
      '<br><span class="muted">Del mismo orden que ' + ref[1] + ' (10<sup>' + ref[0] + '</sup>).</span>'; });
};

/* 6 · progresiones */
S.progresion = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('t', 'Tipo', ['aritmética (+ d)', 'geométrica (× r)']) + slider('a', 'a₁', -10, 20, 1, 2) + slider('d', 'd o r', -3, 4, .5, 2) + slider('n', 'n.º de términos', 2, 15, 1, 8) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var t = SV(root, 't'), a = V(root, 'a'), d = V(root, 'd'), n = V(root, 'n'); O(root, 'a', a); O(root, 'd', E(d, 1)); O(root, 'n', n);
    var x = [], S = 0; for (var k = 1; k <= n; k++) { var v = t ? a * Math.pow(d, k - 1) : a + (k - 1) * d; x.push(v); S += v; }
    var mx = Math.max.apply(null, x.map(Math.abs).concat([1])), W = 400, Hh = 200, y0 = Math.min(...x) < 0 ? Hh / 2 : Hh - 20, sc = (Math.min(...x) < 0 ? Hh / 2 - 15 : Hh - 35) / mx, s = '';
    s += '<line x1="20" y1="' + y0 + '" x2="' + (W - 10) + '" y2="' + y0 + '" stroke="' + CSS.fg + '"/>';
    x.forEach(function (v, k) { var bw = (W - 40) / n, xx = 25 + k * bw, h = v * sc; s += '<rect x="' + xx + '" y="' + (h >= 0 ? y0 - h : y0) + '" width="' + (bw - 4) + '" height="' + Math.abs(h) + '" fill="' + (t ? CSS.c4 : CSS.ac) + '" opacity=".6"/>'; });
    $(root, '[data-svg]').innerHTML = svgw(W, Hh, s);
    var gen = t ? 'aₙ = ' + a + ' · ' + E(d, 1) + '<sup>n−1</sup>' : 'aₙ = ' + a + ' + (n − 1)·' + E(d, 1);
    $(root, '[data-out]').innerHTML = 'Términos: ' + x.map(function (v) { return E(v, Math.abs(v - Math.round(v)) > 1e-9 ? 2 : 0); }).join(', ') + '<br>Término general: <b>' + gen + '</b> · S<sub>' + n + '</sub> = <b>' + E(S, Math.abs(S - Math.round(S)) > 1e-9 ? 2 : 0) + '</b>' +
      '<br><span class="muted">' + (t ? (Math.abs(d) < 1 ? '|r| < 1: los términos se acercan a 0.' : d < 0 ? 'r negativa: los signos se alternan.' : 'r > 1: crecimiento muy rápido.') : (d > 0 ? 'd > 0: crece siempre lo mismo.' : d < 0 ? 'd < 0: decrece.' : 'd = 0: constante.')) + '</span>'; });
};

/* 9 · Pitágoras */
S.pitagoras = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('a', 'cateto a', 1, 12, 1, 3) + slider('b', 'cateto b', 1, 12, 1, 4) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var a = V(root, 'a'), b = V(root, 'b'), c = Math.hypot(a, b); O(root, 'a', a); O(root, 'b', b);
    var k = 150 / Math.max(a, b, c), ox = 150, oy = 190, s = '', A = [ox, oy], B = [ox + b * k, oy], C = [ox, oy - a * k];
    function sq(P, Q, col) { var dx = Q[0] - P[0], dy = Q[1] - P[1], R = [Q[0] + dy, Q[1] - dx], S2 = [P[0] + dy, P[1] - dx]; return '<polygon points="' + [P, Q, R, S2].map(function (p) { return p.join(','); }).join(' ') + '" fill="' + col + '" opacity=".25" stroke="' + col + '"/>'; }
    s += sq(A, C, CSS.c2) + sq(B, A, CSS.c3) + sq(C, B, CSS.c4);
    s += '<polygon points="' + [A, B, C].map(function (p) { return p.join(','); }).join(' ') + '" fill="' + CSS.ac + '" opacity=".35" stroke="' + CSS.fg + '" stroke-width="2"/>';
    var vb = 'viewBox="-10 -40 470 370"';
    $(root, '[data-svg]').innerHTML = '<svg ' + vb + ' style="max-width:420px;width:100%;display:block;margin:auto" role="img">' + s + T(ox - 8, oy - a * k / 2, 'a = ' + a, CSS.fg, 13, 'end') + T(ox + b * k / 2, oy + 16, 'b = ' + b, CSS.fg, 13) + '</svg>';
    var ent = Math.abs(c - Math.round(c)) < 1e-9;
    $(root, '[data-out]').innerHTML = 'a² + b² = ' + a * a + ' + ' + b * b + ' = <b>' + (a * a + b * b) + '</b> = c² → c = √' + (a * a + b * b) + ' = <b>' + E(c, ent ? 0 : 3) + '</b>' +
      (ent ? '<br>✓ Terna pitagórica: los tres lados son enteros (' + a + ', ' + b + ', ' + Math.round(c) + ').' : '<br><span class="muted">Los cuadrados verde y naranja juntos tienen la misma área que el rojo.</span>'); });
};

/* 10 · volúmenes */
S.volumen = function (root) {
  var CU = ['prisma rectangular', 'cilindro', 'pirámide cuadrada', 'cono', 'esfera'];
  root.innerHTML += '<div class="ctl">' + sel('c', 'Cuerpo', CU) + slider('x', 'lado / radio (cm)', 1, 30, 1, 10) + slider('y', 'ancho (cm, prisma)', 1, 30, 1, 10) + slider('h', 'altura (cm)', 1, 60, 1, 20) + '</div><div class="out" data-out></div>';
  wire(root, function () { var c = SV(root, 'c'), x = V(root, 'x'), y = V(root, 'y'), h = V(root, 'h'), Vv, A, f; O(root, 'x', x); O(root, 'y', y); O(root, 'h', h);
    if (c === 0) { Vv = x * y * h; A = 2 * (x * y + x * h + y * h); f = 'V = a · b · h = ' + x + ' · ' + y + ' · ' + h; }
    else if (c === 1) { Vv = Math.PI * x * x * h; A = 2 * Math.PI * x * x + 2 * Math.PI * x * h; f = 'V = π r² h = π · ' + x * x + ' · ' + h; }
    else if (c === 2) { var ap = Math.hypot(h, x / 2); Vv = x * x * h / 3; A = x * x + 2 * x * ap; f = 'V = l² · h / 3 = ' + x * x + ' · ' + h + ' / 3 (apotema lateral ' + E(ap, 2) + ' cm por Pitágoras)'; }
    else if (c === 3) { var g = Math.hypot(h, x); Vv = Math.PI * x * x * h / 3; A = Math.PI * x * x + Math.PI * x * g; f = 'V = π r² h / 3 (generatriz ' + E(g, 2) + ' cm por Pitágoras)'; }
    else { Vv = 4 / 3 * Math.PI * x * x * x; A = 4 * Math.PI * x * x; f = 'V = 4/3 π r³ = 4/3 · π · ' + x * x * x; }
    $(root, '[data-out]').innerHTML = f + '<br>Volumen: <b>' + E(Vv, 1) + ' cm³</b> = <b>' + E(Vv / 1000, 2) + ' L</b> · Área total: <b>' + E(A, 1) + ' cm²</b>' +
      '<br><span class="muted">' + (c === 4 ? 'La altura y el ancho no se usan en la esfera.' : c === 0 ? '' : 'El ancho solo se usa en el prisma.') + ' 1 L = 1000 cm³.</span>'; });
};
})();
