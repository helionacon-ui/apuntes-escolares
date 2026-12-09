/* Simuladores propios de Matemáticas de 5.º de Primaria. Se registran en window.AE_SIMS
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
  root.innerHTML += '<div class="ctl">' + inp('n', 'Número (hasta 999 999 999)', 3048517) + '</div><div class="out" data-out></div>';
  wire(root, function () { var n = Math.round(Math.abs(num(root, 'n')));
    if (n < 1 || n > 999999999) { $(root, '[data-out]').innerHTML = 'Escribe un número entre 1 y 999 999 999.'; return; }
    var s = String(n), partes = [], k;
    for (k = 0; k < s.length; k++) { var d = +s[k], pos = s.length - 1 - k; if (d) partes.push(E(d * Math.pow(10, pos))); }
    var red = [10, 100, 1000, 1000000].filter(function (p) { return p < n * 10; }).map(function (p) { return 'a las ' + (p === 10 ? 'decenas' : p === 100 ? 'centenas' : p === 1000 ? 'unidades de millar' : 'unidades de millón') + ': <b>' + E(Math.round(n / p) * p) + '</b>'; });
    var cif = s.split('').map(function (d, i) { return '<b>' + d + '</b> ' + LUG[s.length - 1 - i]; });
    $(root, '[data-out]').innerHTML = 'Se escribe <b style="font-size:1.2em">' + E(n) + '</b> (' + s.length + ' cifras)<br>Descomposición: ' + partes.join(' + ') +
      '<br><span class="muted">' + cif.join(' · ') + '</span><br>Redondeo ' + red.join(' · ') +
      '<br>En números romanos: ' + (n < 4000 ? '<b>' + romano(n) + '</b>' : '<span class="muted">los romanos escribían los números muy grandes con rayas encima; aquí solo hasta 3 999.</span>'); });
};

/* 2 · operaciones combinadas */
S.jerarquia = function (root) {
  var cur;
  root.innerHTML += '<div data-q style="font-size:1.25em;margin:6px 0"></div><div class="ctl">' + inp('r', 'Tu resultado', '') + btn('Comprobar', 'data-c') + btn('Otra', 'data-n') + '</div><div class="out" data-out></div>';
  function R(a, b) { return a + Math.floor(Math.random() * (b - a + 1)); }
  function nueva() { var t = R(0, 4), a = R(2, 9), b = R(2, 9), c = R(2, 9), d = R(1, 5), x, p;
    if (t === 0) { x = a + b * c; p = [a + ' + ' + b + ' × ' + c, 'Primero la multiplicación: ' + b + ' × ' + c + ' = ' + b * c, 'Luego la suma: ' + a + ' + ' + b * c + ' = ' + x]; }
    else if (t === 1) { x = (a + b) * c; p = ['(' + a + ' + ' + b + ') × ' + c, 'Primero el paréntesis: ' + a + ' + ' + b + ' = ' + (a + b), 'Luego: ' + (a + b) + ' × ' + c + ' = ' + x]; }
    else if (t === 2) { var m = b * c + 20; x = m - b * c + d; p = [m + ' − ' + b + ' × ' + c + ' + ' + d, 'Multiplicación: ' + b + ' × ' + c + ' = ' + b * c, 'De izquierda a derecha: ' + m + ' − ' + b * c + ' = ' + (m - b * c) + '; ' + (m - b * c) + ' + ' + d + ' = ' + x]; }
    else if (t === 3) { var q = a * b; x = q / a + c * d; p = [q + ' : ' + a + ' + ' + c + ' × ' + d, 'División: ' + q + ' : ' + a + ' = ' + b, 'Multiplicación: ' + c + ' × ' + d + ' = ' + c * d, 'Suma: ' + b + ' + ' + c * d + ' = ' + x]; }
    else { x = a * a + b; p = [a + '² + ' + b, 'Potencia: ' + a + '² = ' + a + ' × ' + a + ' = ' + a * a, 'Suma: ' + a * a + ' + ' + b + ' = ' + x]; }
    cur = { x: x, p: p }; $(root, '[data-q]').innerHTML = '<b>' + p[0] + ' = ?</b>'; $(root, '[data-k="r"]').value = ''; $(root, '[data-out]').innerHTML = 'Recuerda el orden: paréntesis, potencias, × y ÷, + y −.'; }
  $(root, '[data-c]').addEventListener('click', function () { var r = num(root, 'r'), ok = r === cur.x;
    $(root, '[data-out]').innerHTML = (ok ? '✓ <b>¡Correcto!</b>' : '✗ <b>Casi.</b> El resultado es <b>' + cur.x + '</b>.') + '<br>' + cur.p.slice(1).join('<br>'); });
  $(root, '[data-n]').addEventListener('click', nueva); nueva();
};

/* 3 · criba */
S.criba = function (root) {
  var tach = {}, usados = [];
  root.innerHTML += '<div data-g style="display:grid;grid-template-columns:repeat(10,1fr);gap:3px;max-width:440px"></div><div class="out" data-out></div>' + btn('Empezar de nuevo', 'data-r');
  function esPrimo(n) { if (n < 2) return false; for (var d = 2; d * d <= n; d++) if (n % d === 0) return false; return true; }
  function draw() { var h = '';
    for (var n = 1; n <= 100; n++) { var t = tach[n], u = usados.indexOf(n) >= 0;
      h += '<button type="button" data-n="' + n + '" style="padding:5px 0;border-radius:6px;border:1.5px solid ' + (u ? CSS.c6 : 'var(--line)') + ';background:' + (u ? 'var(--c6,#17804f)' : 'transparent') + ';color:' + (u ? '#fff' : t ? 'var(--muted)' : 'var(--fg)') + ';' + (t ? 'text-decoration:line-through;opacity:.45' : 'font-weight:700') + '">' + n + '</button>'; }
    $(root, '[data-g]').innerHTML = h;
    var quedan = []; for (n = 2; n <= 100; n++) if (!tach[n] && usados.indexOf(n) < 0) quedan.push(n);
    var todos = quedan.every(esPrimo);
    $(root, '[data-out]').innerHTML = usados.length ? 'Has usado: ' + usados.join(', ') + '. ' + (todos ? '✓ <b>¡Ya solo quedan primos!</b> Hay 25 primos menores que 100.' : 'Quedan números compuestos: pulsa el siguiente número sin tachar.') : 'El 1 no es primo. Pulsa el <b>2</b> para tachar sus múltiplos.';
    $$(root, '[data-n]').forEach(function (b) { b.addEventListener('click', function () { var n = +b.getAttribute('data-n');
      if (n < 2 || tach[n] || usados.indexOf(n) >= 0) return;
      usados.push(n); for (var m = 2 * n; m <= 100; m += n) tach[m] = 1; draw(); }); }); }
  $(root, '[data-r]').addEventListener('click', function () { tach = { 1: 1 }; usados = []; draw(); });
  tach = { 1: 1 }; draw();
};

/* 4 · comparar fracciones */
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

/* 5 · compra */
S.compra = function (root) {
  var P = [['Tomates (kg)', 1.85], ['Pan (barra)', 0.9], ['Leche (L)', 1.05], ['Manzanas (kg)', 2.2], ['Huevos (docena)', 2.6], ['Limones (kg)', 1.4]];
  root.innerHTML += '<p class="muted">Precios inventados para practicar.</p><div class="ctl">' + P.map(function (p, i) { return slider('p' + i, p[0] + ' · ' + E(p[1], 2) + ' €', 0, 5, 1, i < 2 ? 1 : 0); }).join('') + sel('b', 'Pagas con', ['5 €', '10 €', '20 €', '50 €'], 1) + '</div><div class="out" data-out></div>';
  wire(root, function () { var tot = 0, lin = [];
    P.forEach(function (p, i) { var q = V(root, 'p' + i); O(root, 'p' + i, q); if (q) { tot += q * p[1]; lin.push(q + ' × ' + E(p[1], 2) + ' = ' + E(q * p[1], 2) + ' €'); } });
    tot = Math.round(tot * 100) / 100; var pago = [5, 10, 20, 50][SV(root, 'b')], c = Math.round((pago - tot) * 100) / 100;
    $(root, '[data-out]').innerHTML = (lin.length ? lin.join('<br>') : 'Tu cesta está vacía.') + '<br>Total: <b>' + E(tot, 2) + ' €</b><br>' +
      (c >= 0 ? 'Pagas con ' + pago + ' € y te devuelven <b>' + E(c, 2) + ' €</b>.' : '✗ Con ' + pago + ' € no llega: faltan <b>' + E(-c, 2) + ' €</b>. Quita algo o paga con más.'); });
};

/* 6 · descuento */
S.descuento = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('p', 'precio (€)', 5, 200, 5, 40) + slider('d', 'descuento (%)', 0, 100, 5, 25) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var p = V(root, 'p'), d = V(root, 'd'); O(root, 'p', p + ' €'); O(root, 'd', d + ' %');
    var s = ''; for (var k = 0; k < 100; k++) { var f = Math.floor(k / 10), c = k % 10; s += '<rect x="' + (4 + c * 18) + '" y="' + (4 + f * 18) + '" width="16" height="16" rx="2" fill="' + (k < d ? CSS.c4 : 'var(--line)') + '" opacity="' + (k < d ? .75 : .5) + '"/>'; }
    $(root, '[data-svg]').innerHTML = svgw(190, 190, s);
    var de = p * d / 100;
    $(root, '[data-out]').innerHTML = 'Descuento: ' + p + ' × ' + d + ' : 100 = <b>' + E(de, 2) + ' €</b> (cuadros naranjas: ' + d + ' de cada 100)<br>Pagas: ' + p + ' − ' + E(de, 2) + ' = <b>' + E(p - de, 2) + ' €</b>' +
      (d === 50 ? '<br>50 % = la mitad.' : d === 25 ? '<br>25 % = la cuarta parte.' : d === 10 ? '<br>10 % = dividir entre 10.' : ''); });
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

/* 11 · tesoro */
S.tesoro = function (root) {
  var tx, ty, intentos;
  root.innerHTML += '<div data-svg></div><div class="ctl">' + inp('x', 'x (derecha)', 0) + inp('y', 'y (arriba)', 0) + btn('Cavar aquí', 'data-c') + btn('Nuevo tesoro', 'data-n') + '</div><div class="out" data-out></div>';
  var u = 30, ox = 30, oy = 250, marks = [];
  function draw(fin) { var s = '';
    for (var i = 0; i <= 8; i++) { s += '<line x1="' + (ox + i * u) + '" y1="' + (oy - 7 * u) + '" x2="' + (ox + i * u) + '" y2="' + oy + '" stroke="var(--line)"/>' + T(ox + i * u, oy + 16, i, CSS.mu, 11); }
    for (i = 0; i <= 7; i++) { s += '<line x1="' + ox + '" y1="' + (oy - i * u) + '" x2="' + (ox + 8 * u) + '" y2="' + (oy - i * u) + '" stroke="var(--line)"/>' + T(ox - 12, oy - i * u + 4, i, CSS.mu, 11); }
    marks.forEach(function (m) { s += T(ox + m[0] * u, oy - m[1] * u + 5, '✗', CSS.c4, 16, 'middle', true); });
    if (fin) s += T(ox + tx * u, oy - ty * u + 7, '💎', CSS.fg, 20);
    $(root, '[data-svg]').innerHTML = svgw(300, 275, s); }
  function nuevo() { tx = Math.floor(Math.random() * 9); ty = Math.floor(Math.random() * 8); intentos = 0; marks = []; draw(false); $(root, '[data-out]').innerHTML = 'El tesoro está en un cruce de la cuadrícula. ¡Escribe unas coordenadas y cava!'; }
  $(root, '[data-c]').addEventListener('click', function () { var x = Math.round(num(root, 'x')), y = Math.round(num(root, 'y'));
    if (x < 0 || x > 8 || y < 0 || y > 7) { $(root, '[data-out]').innerHTML = 'x va de 0 a 8 e y de 0 a 7.'; return; }
    intentos++;
    if (x === tx && y === ty) { draw(true); $(root, '[data-out]').innerHTML = '✓ <b>¡Tesoro en (' + x + ', ' + y + ')!</b> Lo has encontrado en ' + intentos + ' intento' + (intentos > 1 ? 's' : '') + '.'; return; }
    marks.push([x, y]); draw(false);
    var p = []; if (tx > x) p.push('más a la derecha'); if (tx < x) p.push('más a la izquierda'); if (ty > y) p.push('más arriba'); if (ty < y) p.push('más abajo');
    $(root, '[data-out]').innerHTML = '✗ En (' + x + ', ' + y + ') no hay nada. Pista: ' + p.join(' y ') + '.'; });
  $(root, '[data-n]').addEventListener('click', nuevo); nuevo();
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
})();
