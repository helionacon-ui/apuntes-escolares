/* Simuladores propios de Matemáticas de 4.º de Primaria. Se registran en window.AE_SIMS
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


function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = b; b = a % b; a = t; } return a; }

/* 1 · número */
var ROM = [[1000, 'M'], [900, 'CM'], [500, 'D'], [400, 'CD'], [100, 'C'], [90, 'XC'], [50, 'L'], [40, 'XL'], [10, 'X'], [9, 'IX'], [5, 'V'], [4, 'IV'], [1, 'I']];
function romano(n) { var s = ''; ROM.forEach(function (p) { while (n >= p[0]) { s += p[1]; n -= p[0]; } }); return s; }
var LUG = ['unidades', 'decenas', 'centenas', 'unidades de millar', 'decenas de millar', 'centenas de millar', 'unidades de millón', 'decenas de millón', 'centenas de millón'];
S.numeros = function (root) {
  root.innerHTML += '<div class="ctl">' + inp('n', 'Número (hasta 999 999 999)', 254318) + '</div><div class="out" data-out></div>';
  wire(root, function () { var n = Math.round(Math.abs(num(root, 'n')));
    if (n < 1 || n > 999999999) { $(root, '[data-out]').innerHTML = 'Escribe un número entre 1 y 999 999 999.'; return; }
    var s = String(n), partes = [], k;
    for (k = 0; k < s.length; k++) { var d = +s[k], pos = s.length - 1 - k; if (d) partes.push(E(d * Math.pow(10, pos))); }
    var red = [10, 100, 1000, 1000000].filter(function (p) { return p <= n; }).map(function (p) { return 'a las ' + (p === 10 ? 'decenas' : p === 100 ? 'centenas' : p === 1000 ? 'unidades de millar' : 'unidades de millón') + ': <b>' + E(Math.round(n / p) * p) + '</b>'; });
    var cif = s.split('').map(function (d, i) { return '<b>' + d + '</b> ' + LUG[s.length - 1 - i]; });
    $(root, '[data-out]').innerHTML = 'Se escribe <b style="font-size:1.2em">' + E(n) + '</b> (' + s.length + ' cifras)<br>Descomposición: ' + partes.join(' + ') +
      '<br><span class="muted">' + cif.join(' · ') + '</span><br>Redondeo ' + red.join(' · ') +
      '<br>En números romanos: ' + (n < 4000 ? '<b>' + romano(n) + '</b>' : '<span class="muted">los romanos escribían los números muy grandes con rayas encima; aquí solo hasta 3 999.</span>'); });
};
S.compara = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('a', 'numerador A', 1, 12, 1, 3) + slider('b', 'denominador A', 1, 12, 1, 4) + slider('c', 'numerador B', 1, 12, 1, 5) + slider('d', 'denominador B', 1, 12, 1, 8) + '</div><div data-svg></div><div class="out" data-out></div>';
  function barra(y, p, q, col) { var s = '', w = 360 / q, ent = Math.max(1, Math.ceil(p / q));
    for (var k = 0; k < q; k++) s += '<rect x="' + (20 + k * w) + '" y="' + y + '" width="' + w + '" height="30" fill="' + (k < p ? col : 'none') + '" fill-opacity=".45" stroke="' + CSS.fg + '"/>';
    if (p > q) s += T(390, y + 20, '+' + (p - q) + '/' + q, col, 12, 'start', true);
    return s; }
  wire(root, function () { var a = V(root, 'a'), b = V(root, 'b'), c = V(root, 'c'), d = V(root, 'd'); O(root, 'a', a); O(root, 'b', b); O(root, 'c', c); O(root, 'd', d);
    var s = T(10, 31, 'A', CSS.ac, 14, 'end', true) + barra(10, Math.min(a, b), b, CSS.ac) + T(10, 76, 'B', CSS.c4, 14, 'end', true) + barra(55, Math.min(c, d), d, CSS.c4);
    $(root, '[data-svg]').innerHTML = svgw(450, 95, s);
    var m = b * d / gcd(b, d), A = a * m / b, B = c * m / d, rel = A > B ? '>' : A < B ? '<' : '=';
    $(root, '[data-out]').innerHTML = '<b>' + a + '/' + b + ' ' + rel + ' ' + c + '/' + d + '</b><br>Con el mismo denominador: ' + a + '/' + b + ' = ' + A + '/' + m + ' y ' + c + '/' + d + ' = ' + B + '/' + m +
      '<br>En decimal: ' + E(a / b, 3) + ' y ' + E(c / d, 3) + (a > b || c > d ? '<br><span class="muted">Si el numerador es mayor que el denominador, la fracción es mayor que 1 (la barra solo muestra un entero).</span>' : ''); });
};
S.compra = function (root) {
  var P = [['Tomates (kg)', 1.85], ['Pan (barra)', 0.9], ['Leche (L)', 1.05], ['Manzanas (kg)', 2.2], ['Huevos (docena)', 2.6], ['Limones (kg)', 1.4]];
  root.innerHTML += '<p class="muted">Precios inventados para practicar.</p><div class="ctl">' + P.map(function (p, i) { return slider('p' + i, p[0] + ' · ' + E(p[1], 2) + ' €', 0, 5, 1, i < 2 ? 1 : 0); }).join('') + sel('b', 'Pagas con', ['5 €', '10 €', '20 €', '50 €'], 1) + '</div><div class="out" data-out></div>';
  wire(root, function () { var tot = 0, lin = [];
    P.forEach(function (p, i) { var q = V(root, 'p' + i); O(root, 'p' + i, q); if (q) { tot += q * p[1]; lin.push(q + ' × ' + E(p[1], 2) + ' = ' + E(q * p[1], 2) + ' €'); } });
    tot = Math.round(tot * 100) / 100; var pago = [5, 10, 20, 50][SV(root, 'b')], c = Math.round((pago - tot) * 100) / 100;
    $(root, '[data-out]').innerHTML = (lin.length ? lin.join('<br>') : 'Tu cesta está vacía.') + '<br>Total: <b>' + E(tot, 2) + ' €</b><br>' +
      (c >= 0 ? 'Pagas con ' + pago + ' € y te devuelven <b>' + E(c, 2) + ' €</b>.' : '✗ Con ' + pago + ' € no llega: faltan <b>' + E(-c, 2) + ' €</b>. Quita algo o paga con más.'); });
};
/* 7 · unidades */
var MAG = [['longitud', ['km', 'hm', 'dam', 'm', 'dm', 'cm', 'mm'], 10], ['masa', ['kg', 'hg', 'dag', 'g', 'dg', 'cg', 'mg'], 10], ['capacidad', ['kL', 'hL', 'daL', 'L', 'dL', 'cL', 'mL'], 10], ['superficie', ['km²', 'hm²', 'dam²', 'm²', 'dm²', 'cm²', 'mm²'], 100]];
S.unidades = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('m', 'Magnitud', MAG.map(function (m) { return m[0]; })) + inp('x', 'Cantidad', 2.5) + '<span data-u></span></div><div class="out" data-out></div>';
  function units() { var m = MAG[SV(root, 'm')]; $(root, '[data-u]').innerHTML = sel('a', 'de', m[1], 3) + sel('b', 'a', m[1], 5); $$(root, '[data-u] select').forEach(function (s) { s.addEventListener('input', calc); }); }
  function calc() { var m = MAG[SV(root, 'm')], x = num(root, 'x'), a = SV(root, 'a'), b = SV(root, 'b'), n = b - a, f = Math.pow(m[2], Math.abs(n)), r = n >= 0 ? x * f : x / f;
    $(root, '[data-out]').innerHTML = E(x, 4).replace(/,?0+$/, '') + ' ' + m[1][a] + ' = <b>' + fmt(r) + ' ' + m[1][b] + '</b><br>' +
      (n === 0 ? 'Misma unidad.' : (n > 0 ? 'Bajas ' : 'Subes ') + Math.abs(n) + (Math.abs(n) > 1 ? ' escalones' : ' escalón') + ': ' + (n > 0 ? '× ' : ': ') + E(f) + (m[2] === 100 ? ' <span class="muted">(en superficie cada escalón vale 100)</span>' : '')); }
  function fmt(r) { var s = r >= 1e-6 ? r.toFixed(8) : String(r); s = s.replace(/\.?0+$/, ''); var p = s.split('.'); p[0] = p[0].replace(/\B(?=(\d{3})+(?!\d))/g, ' '); return p.join(','); }
  $(root, '[data-k="m"]').addEventListener('input', function () { units(); calc(); }); $(root, '[data-k="x"]').addEventListener('input', calc);
  units(); calc();
};
/* 8 · ángulos */
S.angulos = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('a', 'ángulo (°)', 0, 360, 5, 60) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var a = V(root, 'a'); O(root, 'a', a + '°');
    var cx = 110, cy = 110, r = 80, x = cx + r * Math.cos(-a * D), y = cy + r * Math.sin(-a * D), rr = 30, xa = cx + rr * Math.cos(-a * D), ya = cy + rr * Math.sin(-a * D);
    var s = '<circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="none" stroke="var(--line)" stroke-dasharray="3 4"/>' +
      '<line x1="' + cx + '" y1="' + cy + '" x2="' + (cx + r) + '" y2="' + cy + '" stroke="' + CSS.fg + '" stroke-width="3"/><line x1="' + cx + '" y1="' + cy + '" x2="' + x + '" y2="' + y + '" stroke="' + CSS.ac + '" stroke-width="3"/>';
    if (a > 0 && a < 360) s += '<path d="M' + (cx + rr) + ',' + cy + ' A' + rr + ',' + rr + ' 0 ' + (a > 180 ? 1 : 0) + ' 0 ' + xa + ',' + ya + '" fill="none" stroke="' + CSS.c4 + '" stroke-width="3"/>';
    s += T(cx, 210, a + '°', CSS.c4, 15, 'middle', true);
    $(root, '[data-svg]').innerHTML = svgw(220, 220, s);
    var t = a === 0 ? 'nulo' : a < 90 ? 'agudo' : a === 90 ? 'recto' : a < 180 ? 'obtuso' : a === 180 ? 'llano' : a < 360 ? 'cóncavo (más que un llano)' : 'completo (una vuelta)';
    $(root, '[data-out]').innerHTML = 'Ángulo <b>' + t + '</b>' + (a <= 360 && a % 30 === 0 && a > 0 && a < 360 ? '<br>Es el ángulo entre las agujas a las <b>' + (a / 30) + ' en punto</b> (cada hora son 30°).' : '') + '<br><span class="muted">Le faltan ' + (360 - a) + '° para dar una vuelta completa.</span>'; });
};
/* 10 · áreas */
S.area = function (root) {
  var F = ['rectángulo', 'cuadrado', 'triángulo', 'romboide', 'rombo', 'círculo'];
  root.innerHTML += '<div class="ctl">' + sel('f', 'Figura', F) + slider('b', 'base / lado / diagonal mayor / radio', 1, 10, 1, 6) + slider('h', 'altura / diagonal menor', 1, 8, 1, 4) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var f = SV(root, 'f'), b = V(root, 'b'), h = V(root, 'h'); O(root, 'b', b); O(root, 'h', h); if (f === 1) h = b;
    var u = 22, W = 12 * u, H = 10 * u, s = '', ox = 10, oy = 10, A, fo;
    for (var i = 0; i <= 11; i++) s += '<line x1="' + (ox + i * u) + '" y1="' + oy + '" x2="' + (ox + i * u) + '" y2="' + (oy + 9 * u) + '" stroke="var(--line)"/>';
    for (i = 0; i <= 9; i++) s += '<line x1="' + ox + '" y1="' + (oy + i * u) + '" x2="' + (ox + 11 * u) + '" y2="' + (oy + i * u) + '" stroke="var(--line)"/>';
    var y0 = oy + 9 * u, x0 = ox, st = '" fill="' + CSS.ac + '" fill-opacity=".3" stroke="' + CSS.ac + '" stroke-width="2.5"/>';
    if (f <= 1) { s += '<rect x="' + x0 + '" y="' + (y0 - h * u) + '" width="' + b * u + '" height="' + h * u + st; A = b * h; fo = (f ? 'lado × lado = ' : 'base × altura = ') + b + ' × ' + h; }
    else if (f === 2) { s += '<polygon points="' + x0 + ',' + y0 + ' ' + (x0 + b * u) + ',' + y0 + ' ' + (x0 + Math.round(b / 3) * u) + ',' + (y0 - h * u) + st; A = b * h / 2; fo = 'base × altura : 2 = ' + b + ' × ' + h + ' : 2'; }
    else if (f === 3) { var sh = Math.min(2, 10 - b); s += '<polygon points="' + x0 + ',' + y0 + ' ' + (x0 + b * u) + ',' + y0 + ' ' + (x0 + (b + sh) * u) + ',' + (y0 - h * u) + ' ' + (x0 + sh * u) + ',' + (y0 - h * u) + st; A = b * h; fo = 'base × altura = ' + b + ' × ' + h; }
    else if (f === 4) { var cx = x0 + b / 2 * u, cy = y0 - h / 2 * u; s += '<polygon points="' + x0 + ',' + cy + ' ' + cx + ',' + (y0 - h * u) + ' ' + (x0 + b * u) + ',' + cy + ' ' + cx + ',' + y0 + st; A = b * h / 2; fo = 'D × d : 2 = ' + b + ' × ' + h + ' : 2'; }
    else { var r = Math.min(b, 4.5); s += '<circle cx="' + (x0 + 5.5 * u) + '" cy="' + (oy + 4.5 * u) + '" r="' + r * u + st; A = 3.14 * r * r; fo = '3,14 × radio × radio = 3,14 × ' + E(r, 1) + ' × ' + E(r, 1) + (r < b ? ' <span class="muted">(radio máximo 4,5 para que quepa)</span>' : ''); }
    $(root, '[data-svg]').innerHTML = svgw(W, H, s);
    $(root, '[data-out]').innerHTML = '<b>' + F[f] + '</b>: ' + fo + ' = <b>' + E(A, A % 1 ? 2 : 0) + ' cuadraditos</b> (si cada uno mide 1 cm², ' + E(A, A % 1 ? 2 : 0) + ' cm²)' + (f === 1 ? '<br><span class="muted">En el cuadrado la altura es igual al lado.</span>' : ''); });
};
/* 12 · datos */
S.datos = function (root) {
  root.innerHTML += '<div class="ctl"><label>Datos <input type="text" data-k="d" value="4, 6, 3, 7, 5, 6" style="width:16em"></label></div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var v = String($(root, '[data-k="d"]').value).split(/[;\s]+|,\s+|,(?=\S)/).map(function (t) { return parseFloat(t.replace(',', '.')); }).filter(function (x) { return isFinite(x); });
    if (!v.length) { $(root, '[data-out]').innerHTML = 'Escribe números separados por comas.'; $(root, '[data-svg]').innerHTML = ''; return; }
    v = v.slice(0, 20); var n = v.length, sum = v.reduce(function (a, b) { return a + b; }, 0), o = v.slice().sort(function (a, b) { return a - b; });
    var med = n % 2 ? o[(n - 1) / 2] : (o[n / 2 - 1] + o[n / 2]) / 2, fr = {}; v.forEach(function (x) { fr[x] = (fr[x] || 0) + 1; });
    var mx = Math.max.apply(null, Object.keys(fr).map(function (k) { return fr[k]; })), modas = Object.keys(fr).filter(function (k) { return fr[k] === mx; }).map(Number).sort(function (a, b) { return a - b; });
    var top = Math.max.apply(null, v.concat([1])), w = Math.min(40, 360 / n), s = '';
    v.forEach(function (x, i) { var hh = Math.max(0, x) / top * 120; s += '<rect x="' + (20 + i * w) + '" y="' + (140 - hh) + '" width="' + (w - 4) + '" height="' + hh + '" fill="' + CSS.ac + '" opacity=".6"/>' + T(20 + i * w + (w - 4) / 2, 136 - hh, E(x, x % 1 ? 1 : 0), CSS.fg, 10); });
    var my = 140 - (sum / n) / top * 120; s += '<line x1="14" x2="' + (24 + n * w) + '" y1="' + my + '" y2="' + my + '" stroke="' + CSS.c4 + '" stroke-width="2" stroke-dasharray="6 4"/>';
    $(root, '[data-svg]').innerHTML = svgw(Math.max(200, 40 + n * w), 150, s);
    $(root, '[data-out]').innerHTML = n + ' datos · suma ' + E(sum, 2).replace(/,00$/, '') + '<br>Media: ' + E(sum, 2).replace(/,00$/, '') + ' : ' + n + ' = <b>' + E(sum / n, 2).replace(/,00$/, '') + '</b> (línea naranja)<br>Moda: <b>' + (mx === 1 ? 'no hay, todos se repiten igual' : modas.map(function (x) { return E(x, x % 1 ? 1 : 0); }).join(' y ')) + '</b>' +
      '<br>Ordenados: ' + o.map(function (x) { return E(x, x % 1 ? 1 : 0); }).join(', ') + ' → mediana <b>' + E(med, med % 1 ? 1 : 0) + '</b><br>Rango: ' + E(o[n - 1] - o[0], 1).replace(/,0$/, ''); });
};
/* 9 · polígonos */
S.poligono = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('n', 'lados', 3, 12, 1, 6) + '</div><div data-svg></div><div class="out" data-out></div>';
  var NOMB = { 3: 'triángulo equilátero', 4: 'cuadrado', 5: 'pentágono', 6: 'hexágono', 7: 'heptágono', 8: 'octógono', 9: 'eneágono', 10: 'decágono', 11: 'endecágono', 12: 'dodecágono' };
  wire(root, function () { var n = V(root, 'n'), cx = 110, cy = 105, r = 85, p = [], b = '';
    for (var i = 0; i < n; i++) p.push([cx + r * Math.cos(2 * Math.PI * i / n - Math.PI / 2), cy + r * Math.sin(2 * Math.PI * i / n - Math.PI / 2)]);
    b += '<polygon points="' + p.map(function (q) { return q[0].toFixed(1) + ',' + q[1].toFixed(1); }).join(' ') + '" fill="' + CSS.ac + '" fill-opacity=".15" stroke="' + CSS.ac + '" stroke-width="2"/>';
    for (var k = 2; k < n; k++) b += '<line x1="' + p[0][0].toFixed(1) + '" y1="' + p[0][1].toFixed(1) + '" x2="' + p[k][0].toFixed(1) + '" y2="' + p[k][1].toFixed(1) + '" stroke="' + CSS.c4 + '" stroke-dasharray="4 3"/>';
    $(root, '[data-svg]').innerHTML = svgw(220, 210, b);
    var suma = (n - 2) * 180, cada = suma / n;
    $(root, '[data-out]').innerHTML = '<b>' + NOMB[n] + '</b> regular · desde un vértice salen ' + (n - 3) + ' diagonales que forman <b>' + (n - 2) + ' triángulos</b><br>Suma de ángulos = (' + n + ' − 2) · 180° = <b>' + suma + '°</b> · cada ángulo = ' + E(cada, cada % 1 ? 2 : 0) + '°<br><span class="muted">' + (360 % cada === 0 ? '¡Este polígono rellena el plano sin huecos: ' + (360 / cada) + ' juntos suman 360°!' : 'Este polígono regular no rellena el plano él solo.') + '</span>'; });
};

/* 2 · suma y resta en columna */
function columna(a, b, op) { var sa = String(a), sb = String(b), n = Math.max(sa.length, sb.length) + 1, W = 40, x0 = 30, s = '', lleva = [], r = op === '+' ? a + b : a - b, sr = String(r);
  var c = 0;
  for (var i = 0; i < n; i++) { var da = Math.floor(a / Math.pow(10, i)) % 10, db = Math.floor(b / Math.pow(10, i)) % 10;
    if (op === '+') { var t = da + db + c; c = t >= 10 ? 1 : 0; lleva[i + 1] = c; } else { var u = da - c - db; c = u < 0 ? 1 : 0; lleva[i + 1] = c; } }
  function fila(str, y, col) { var t = ''; for (var k = 0; k < str.length; k++) t += T(x0 + (n - str.length + k) * W + W / 2, y, str[k], col || CSS.fg, 26, 'middle', true); return t; }
  for (var j = 1; j < n; j++) if (lleva[j]) s += T(x0 + (n - 1 - j) * W + W / 2, 22, op === '+' ? '1' : '−1', CSS.c4, 13, 'middle', true);
  s += fila(sa, 56) + fila(sb, 94) + T(x0 - 6, 94, op, CSS.fg, 26, 'middle', true) + '<line x1="' + (x0 - 18) + '" y1="106" x2="' + (x0 + n * W) + '" y2="106" stroke="' + CSS.fg + '" stroke-width="2"/>' + fila(sr, 142, CSS.ac);
  return svgw(x0 + n * W + 20, 155, s); }
S.suma = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('o', 'Operación', ['suma (+)', 'resta (−)']) + inp('a', 'Primer número', 4386) + inp('b', 'Segundo número', 2758) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var op = SV(root, 'o') ? '−' : '+', a = Math.round(Math.abs(num(root, 'a'))), b = Math.round(Math.abs(num(root, 'b')));
    if (a > 999999 || b > 999999) { $(root, '[data-out]').innerHTML = 'Usa números de hasta 6 cifras.'; return; }
    if (op === '−' && b > a) { $(root, '[data-svg]').innerHTML = ''; $(root, '[data-out]').innerHTML = 'En la resta, el primer número (minuendo) debe ser mayor que el segundo (sustraendo).'; return; }
    $(root, '[data-svg]').innerHTML = columna(a, b, op === '+' ? '+' : '-').replace('>-<', '>−<');
    var r = op === '+' ? a + b : a - b, est = op === '+' ? Math.round(a / 100) * 100 + Math.round(b / 100) * 100 : Math.round(a / 100) * 100 - Math.round(b / 100) * 100;
    $(root, '[data-out]').innerHTML = E(a) + ' ' + op + ' ' + E(b) + ' = <b>' + E(r) + '</b><br>Los números rojos de arriba son las <b>llevadas</b>.' +
      '<br>Estimación redondeando a las centenas: ' + E(est) + ' (el resultado debe estar cerca).' + (op === '−' ? '<br>Prueba: ' + E(r) + ' + ' + E(b) + ' = ' + E(a) + ' ✓' : ''); });
};

/* 3 · tablas de multiplicar */
S.tablas = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('a', 'filas', 1, 10, 1, 6) + slider('b', 'columnas', 1, 10, 1, 7) + '</div><div data-svg></div><div class="out" data-out></div><div data-q></div>';
  wire(root, function () { var a = V(root, 'a'), b = V(root, 'b'), s = ''; O(root, 'a', a); O(root, 'b', b);
    for (var i = 0; i < a; i++) for (var j = 0; j < b; j++) s += '<circle cx="' + (20 + j * 28) + '" cy="' + (18 + i * 28) + '" r="10" fill="' + (i % 2 ? CSS.c2 : CSS.ac) + '" opacity=".75"/>';
    $(root, '[data-svg]').innerHTML = svgw(300, 10 + a * 28, s);
    $(root, '[data-out]').innerHTML = a + ' filas de ' + b + ': <b>' + a + ' × ' + b + ' = ' + (a * b) + '</b><br>Y al revés: ' + b + ' × ' + a + ' = ' + (a * b) + ' (el orden no cambia el resultado: propiedad conmutativa).' +
      '<br>Sumando: ' + Array(a + 1).join(b + ' + ').slice(0, -3) + ' = ' + (a * b); });
  var items = []; for (var k = 0; k < 10; k++) { var x = 2 + Math.floor(Math.random() * 8), y = 2 + Math.floor(Math.random() * 8), p = x * y;
    items.push({ q: x + ' × ' + y + ' =', o: [String(p), String(p + x), String(p - y), String(p + 10)], a: 0, why: x + ' veces ' + y + ' son ' + p + '.' }); }
  quiz($(root, '[data-q]'), items, 'Cálculo');
};

/* 4 · reparto: división */
S.reparto = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('d', 'galletas (dividendo)', 1, 60, 1, 29) + slider('n', 'bolsas (divisor)', 1, 9, 1, 4) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var D = V(root, 'd'), n = V(root, 'n'), c = Math.floor(D / n), r = D % n, s = ''; O(root, 'd', D); O(root, 'n', n);
    for (var i = 0; i < n; i++) { var x = 10 + (i % 5) * 88, y = 10 + Math.floor(i / 5) * 110; s += '<rect x="' + x + '" y="' + y + '" width="80" height="100" rx="8" fill="none" stroke="' + CSS.mu + '"/>';
      for (var k = 0; k < c; k++) s += '<circle cx="' + (x + 14 + (k % 4) * 18) + '" cy="' + (y + 14 + Math.floor(k / 4) * 18) + '" r="7" fill="' + CSS.c3 + '"/>'; }
    var yr = 10 + Math.ceil(n / 5) * 110;
    for (var j = 0; j < r; j++) s += '<circle cx="' + (24 + j * 20) + '" cy="' + (yr + 14) + '" r="7" fill="' + CSS.c4 + '"/>';
    $(root, '[data-svg]').innerHTML = svgw(450, yr + 30, s);
    $(root, '[data-out]').innerHTML = D + ' : ' + n + ' → cociente <b>' + c + '</b> (galletas en cada bolsa) y resto <b>' + r + '</b> (sobran, en rojo).' +
      '<br>Prueba: ' + n + ' × ' + c + ' + ' + r + ' = ' + D + ' ✓' + (r === 0 ? '<br>Resto 0: es una <b>división exacta</b>.' : '<br>Resto distinto de 0: <b>división entera</b>. El resto siempre es menor que el divisor.'); });
};

/* 8 · reloj */
S.reloj = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('h', 'hora', 0, 23, 1, 16) + slider('m', 'minutos', 0, 55, 5, 45) + '</div><div data-svg></div><div class="out" data-out></div>';
  var NOM = ['doce', 'una', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete', 'ocho', 'nueve', 'diez', 'once'];
  wire(root, function () { var h = V(root, 'h'), m = V(root, 'm'), s = ''; O(root, 'h', h); O(root, 'm', m);
    s += '<circle cx="100" cy="100" r="88" fill="none" stroke="' + CSS.fg + '" stroke-width="3"/>';
    for (var k = 1; k <= 12; k++) { var a = (k * 30 - 90) * D; s += T(100 + 72 * Math.cos(a), 105 + 72 * Math.sin(a), k, CSS.fg, 15, 'middle', true); }
    var am = (m * 6 - 90) * D, ah = ((h % 12) * 30 + m / 2 - 90) * D;
    s += '<line x1="100" y1="100" x2="' + (100 + 48 * Math.cos(ah)) + '" y2="' + (100 + 48 * Math.sin(ah)) + '" stroke="' + CSS.c4 + '" stroke-width="6" stroke-linecap="round"/>';
    s += '<line x1="100" y1="100" x2="' + (100 + 70 * Math.cos(am)) + '" y2="' + (100 + 70 * Math.sin(am)) + '" stroke="' + CSS.ac + '" stroke-width="3.5" stroke-linecap="round"/><circle cx="100" cy="100" r="5" fill="' + CSS.fg + '"/>';
    $(root, '[data-svg]').innerHTML = svgw(200, 200, s);
    var h12 = h % 12, sig = (h12 + 1) % 12, texto;
    if (m === 0) texto = 'las ' + NOM[h12] + ' en punto'; else if (m === 15) texto = 'las ' + NOM[h12] + ' y cuarto'; else if (m === 30) texto = 'las ' + NOM[h12] + ' y media';
    else if (m === 45) texto = 'las ' + NOM[sig] + ' menos cuarto'; else if (m < 30) texto = 'las ' + NOM[h12] + ' y ' + m; else texto = 'las ' + NOM[sig] + ' menos ' + (60 - m);
    texto = texto.replace(/las una/g, 'la una');
    var parte = h < 6 ? 'de la madrugada' : h < 13 ? 'de la mañana' : h < 21 ? 'de la tarde' : 'de la noche';
    $(root, '[data-out]').innerHTML = 'Reloj digital: <b>' + (h < 10 ? '0' : '') + h + ':' + (m < 10 ? '0' : '') + m + '</b><br>Se dice: <b>' + texto + ' ' + parte + '</b>' +
      '<br><span class="muted">Aguja corta (roja) = horas · aguja larga = minutos. Cada número del reloj son 5 minutos.</span>'; });
};
})();
