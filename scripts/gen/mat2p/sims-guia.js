/* Simuladores propios de Matemáticas de 2.º de Primaria. Se registran en window.AE_SIMS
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

function columna(a, b, op) { var sa = String(a), sb = String(b), n = Math.max(sa.length, sb.length) + 1, W = 40, x0 = 30, s = '', lleva = [], r = op === '+' ? a + b : a - b, sr = String(r);
  var c = 0;
  for (var i = 0; i < n; i++) { var da = Math.floor(a / Math.pow(10, i)) % 10, db = Math.floor(b / Math.pow(10, i)) % 10;
    if (op === '+') { var t = da + db + c; c = t >= 10 ? 1 : 0; lleva[i + 1] = c; } else { var u = da - c - db; c = u < 0 ? 1 : 0; lleva[i + 1] = c; } }
  function fila(str, y, col) { var t = ''; for (var k = 0; k < str.length; k++) t += T(x0 + (n - str.length + k) * W + W / 2, y, str[k], col || CSS.fg, 26, 'middle', true); return t; }
  for (var j = 1; j < n; j++) if (lleva[j]) s += T(x0 + (n - 1 - j) * W + W / 2, 22, op === '+' ? '1' : '−1', CSS.c4, 13, 'middle', true);
  s += fila(sa, 56) + fila(sb, 94) + T(x0 - 6, 94, op, CSS.fg, 26, 'middle', true) + '<line x1="' + (x0 - 18) + '" y1="106" x2="' + (x0 + n * W) + '" y2="106" stroke="' + CSS.fg + '" stroke-width="2"/>' + fila(sr, 142, CSS.ac);
  return svgw(x0 + n * W + 20, 155, s); }

/* número en palabras (hasta 999) */
var UNI = ['cero', 'uno', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete', 'ocho', 'nueve', 'diez', 'once', 'doce', 'trece', 'catorce', 'quince', 'dieciséis', 'diecisiete', 'dieciocho', 'diecinueve', 'veinte',
  'veintiuno', 'veintidós', 'veintitrés', 'veinticuatro', 'veinticinco', 'veintiséis', 'veintisiete', 'veintiocho', 'veintinueve'];
var DEC = ['', '', '', 'treinta', 'cuarenta', 'cincuenta', 'sesenta', 'setenta', 'ochenta', 'noventa'];
var CEN = ['', 'ciento', 'doscientos', 'trescientos', 'cuatrocientos', 'quinientos', 'seiscientos', 'setecientos', 'ochocientos', 'novecientos'];
function dos(n) { if (n < 30) return UNI[n]; var d = Math.floor(n / 10), u = n % 10; return DEC[d] + (u ? ' y ' + UNI[u] : ''); }
function palabras(n) { if (n === 100) return 'cien'; if (n < 100) return dos(n); var c = Math.floor(n / 100), r = n % 100; return CEN[c] + (r ? ' ' + dos(r) : ''); }

/* 1 · número hasta 999 con bloques */
S.numeros = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('n', 'número', 1, 999, 1, 243) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var n = V(root, 'n'), c = Math.floor(n / 100), d = Math.floor(n / 10) % 10, u = n % 10, s = '', x = 10; O(root, 'n', n);
    for (var i = 0; i < c; i++) { s += '<rect x="' + x + '" y="10" width="50" height="50" fill="' + CSS.c4 + '" fill-opacity=".35" stroke="' + CSS.c4 + '"/>'; x += 56; }
    for (i = 0; i < d; i++) { s += '<rect x="' + x + '" y="10" width="10" height="50" fill="' + CSS.ac + '" fill-opacity=".45" stroke="' + CSS.ac + '"/>'; x += 14; }
    for (i = 0; i < u; i++) { s += '<rect x="' + x + '" y="50" width="10" height="10" fill="' + CSS.c6 + '" fill-opacity=".6" stroke="' + CSS.c6 + '"/>'; x += 14; }
    $(root, '[data-svg]').innerHTML = svgw(Math.max(200, x + 10), 70, s);
    $(root, '[data-out]').innerHTML = 'Se lee: <b style="font-size:1.2em">' + palabras(n) + '</b><br>' + c + ' centenas (cuadrados) + ' + d + ' decenas (barras) + ' + u + ' unidades (cubitos)<br>' + n + ' = ' + (c * 100) + ' + ' + (d * 10) + ' + ' + u +
      '<br><span class="muted">Anterior: ' + (n - 1) + ' · posterior: ' + (n + 1) + ' · es ' + (n % 2 ? 'impar' : 'par') + '</span>'; });
};

/* 2 · comparar */
S.compara = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('a', 'número A', 0, 999, 1, 352) + slider('b', 'número B', 0, 999, 1, 325) + '</div><div class="out" data-out></div>';
  wire(root, function () { var a = V(root, 'a'), b = V(root, 'b'), r = a > b ? '>' : a < b ? '<' : '='; O(root, 'a', a); O(root, 'b', b);
    var why;
    if (a === b) why = 'Son iguales.';
    else if (Math.floor(a / 100) !== Math.floor(b / 100)) why = 'Miro las centenas: ' + Math.floor(a / 100) + ' y ' + Math.floor(b / 100) + '.';
    else if (Math.floor(a / 10) % 10 !== Math.floor(b / 10) % 10) why = 'Las centenas son iguales; miro las decenas: ' + (Math.floor(a / 10) % 10) + ' y ' + (Math.floor(b / 10) % 10) + '.';
    else why = 'Centenas y decenas iguales; miro las unidades: ' + (a % 10) + ' y ' + (b % 10) + '.';
    $(root, '[data-out]').innerHTML = '<span style="font-size:1.6em"><b>' + a + ' ' + r + ' ' + b + '</b></span><br>' + why + '<br><span class="muted">El pico de &lt; o &gt; apunta siempre al número menor.</span>'; });
};

/* 3 y 4 · suma y resta en columna (hasta 999) */
function columnaSim(root, op0) {
  root.innerHTML += '<div class="ctl">' + sel('o', 'Operación', ['suma (+)', 'resta (−)'], op0) + inp('a', 'Primer número', op0 ? 352 : 247) + inp('b', 'Segundo número', op0 ? 127 : 138) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var op = SV(root, 'o') ? '−' : '+', a = Math.round(Math.abs(num(root, 'a'))), b = Math.round(Math.abs(num(root, 'b')));
    if (a > 999 || b > 999) { $(root, '[data-svg]').innerHTML = ''; $(root, '[data-out]').innerHTML = 'Usa números de hasta 3 cifras (hasta 999).'; return; }
    if (op === '−' && b > a) { $(root, '[data-svg]').innerHTML = ''; $(root, '[data-out]').innerHTML = 'En la resta, el primer número tiene que ser mayor que el segundo.'; return; }
    $(root, '[data-svg]').innerHTML = columna(a, b, op === '+' ? '+' : '-').replace('>-<', '>−<');
    var r = op === '+' ? a + b : a - b;
    $(root, '[data-out]').innerHTML = a + ' ' + op + ' ' + b + ' = <b>' + r + '</b><br>' + (op === '+' ? 'Se empieza por las unidades. Si pasa de 9, «me llevo una» (número rojo).' : 'Se empieza por las unidades. Si arriba hay menos, se pide prestada una decena (número rojo).') +
      (op === '−' ? '<br>Prueba: ' + r + ' + ' + b + ' = ' + a + ' ✓' : ''); });
}
S.suma = function (root) { columnaSim(root, 0); };
S.resta = function (root) { columnaSim(root, 1); };

/* 5 · tablas */
S.tablas = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('a', 'filas (veces)', 1, 10, 1, 3) + slider('b', 'en cada fila', 1, 10, 1, 5) + '</div><div data-svg></div><div class="out" data-out></div><div data-q></div>';
  wire(root, function () { var a = V(root, 'a'), b = V(root, 'b'), s = ''; O(root, 'a', a); O(root, 'b', b);
    for (var i = 0; i < a; i++) for (var j = 0; j < b; j++) s += '<circle cx="' + (20 + j * 28) + '" cy="' + (18 + i * 28) + '" r="10" fill="' + (i % 2 ? CSS.c2 : CSS.ac) + '" opacity=".75"/>';
    $(root, '[data-svg]').innerHTML = svgw(300, 10 + a * 28, s);
    $(root, '[data-out]').innerHTML = a + ' veces ' + b + ': ' + Array(a + 1).join(b + ' + ').slice(0, -3) + ' = <b>' + (a * b) + '</b><br>Se escribe: <b>' + a + ' × ' + b + ' = ' + (a * b) + '</b>'; });
  var T5 = [2, 3, 4, 5, 10], items = [];
  for (var k = 0; k < 10; k++) { var x = T5[Math.floor(Math.random() * T5.length)], y = 1 + Math.floor(Math.random() * 10), p = x * y;
    items.push({ q: x + ' × ' + y + ' =', o: [String(p), String(p + x), String(Math.max(0, p - x)), String(p + 1)], a: 0, why: y + ' veces ' + x + ' son ' + p + '.' }); }
  quiz($(root, '[data-q]'), items, 'Cálculo');
};

/* 6 · repartir */
S.reparto = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('d', 'caramelos', 1, 30, 1, 12) + slider('n', 'niños', 1, 6, 1, 3) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var D = V(root, 'd'), n = V(root, 'n'), c = Math.floor(D / n), r = D % n, s = ''; O(root, 'd', D); O(root, 'n', n);
    for (var i = 0; i < n; i++) { var x = 10 + i * 74; s += '<rect x="' + x + '" y="10" width="68" height="110" rx="8" fill="none" stroke="' + CSS.mu + '"/>' + T(x + 34, 135, 'niño ' + (i + 1), CSS.mu, 11);
      for (var k = 0; k < c; k++) s += '<circle cx="' + (x + 14 + (k % 3) * 20) + '" cy="' + (24 + Math.floor(k / 3) * 20) + '" r="8" fill="' + CSS.c3 + '"/>'; }
    for (var j = 0; j < r; j++) s += '<circle cx="' + (24 + j * 20) + '" cy="160" r="8" fill="' + CSS.c4 + '"/>';
    $(root, '[data-svg]').innerHTML = svgw(Math.max(240, 20 + n * 74), 175, s);
    $(root, '[data-out]').innerHTML = D + ' caramelos entre ' + n + (n > 1 ? ' niños' : ' niño') + ': a cada uno le tocan <b>' + c + '</b>' + (r ? ' y sobran <b>' + r + '</b> (en rojo).' : ' y no sobra ninguno.') +
      (n === 2 ? '<br>Repartir entre 2 es hacer la <b>mitad</b>.' : ''); });
};

/* 7 · dinero */
S.compra = function (root) {
  var P = [['Barra de pan', 1], ['Bolsa de naranjas', 3], ['Cuaderno', 2], ['Pelota', 5], ['Lápices de colores', 4]];
  root.innerHTML += '<p class="muted">Precios inventados para practicar.</p><div class="ctl">' + P.map(function (p, i) { return slider('p' + i, p[0] + ' · ' + p[1] + ' €', 0, 3, 1, i < 2 ? 1 : 0); }).join('') + sel('b', 'Pagas con', ['un billete de 5 €', 'un billete de 10 €', 'un billete de 20 €'], 1) + '</div><div class="out" data-out></div>';
  wire(root, function () { var tot = 0, lin = [];
    P.forEach(function (p, i) { var q = V(root, 'p' + i); O(root, 'p' + i, q); if (q) { tot += q * p[1]; lin.push(q + ' × ' + p[1] + ' € = ' + (q * p[1]) + ' €'); } });
    var pago = [5, 10, 20][SV(root, 'b')], c = pago - tot;
    $(root, '[data-out]').innerHTML = (lin.length ? lin.join('<br>') : 'Tu cesta está vacía.') + '<br>Total: <b>' + tot + ' €</b><br>' +
      (c >= 0 ? 'Pagas con ' + pago + ' € y te devuelven <b>' + c + ' €</b>.' : '✗ Con ' + pago + ' € no llega: faltan <b>' + (-c) + ' €</b>.'); });
};

/* 8 · medida */
S.unidades = function (root) {
  quiz(root, [
    { q: '¿Con qué unidad medirías lo largo que es tu lápiz?', o: ['centímetros (cm)', 'kilos (kg)', 'litros (L)', 'horas'], a: 0, why: 'Para cosas cortas, el centímetro.' },
    { q: '¿Con qué unidad medirías lo largo que es el patio?', o: ['metros (m)', 'centímetros (cm)', 'litros (L)', 'kilos (kg)'], a: 0, why: 'Para distancias más grandes, el metro.' },
    { q: '¿Con qué unidad medirías cuánto pesa una sandía?', o: ['kilos (kg)', 'metros (m)', 'litros (L)', 'minutos'], a: 0, why: 'El peso (la masa) se mide en kilos.' },
    { q: '¿Con qué unidad medirías el agua de una botella?', o: ['litros (L)', 'metros (m)', 'kilos (kg)', 'días'], a: 0, why: 'La capacidad se mide en litros.' },
    { q: 'Un metro tiene…', o: ['100 centímetros', '10 centímetros', '1000 centímetros', '50 centímetros'], a: 0, why: '1 m = 100 cm.' },
    { q: '¿Qué pesa más?', o: ['una bolsa de patatas de 2 kg', 'una manzana', 'un lápiz', 'una hoja'], a: 0, why: '2 kg es mucho más que una manzana.' },
    { q: 'Medio litro es…', o: ['la mitad de un litro', 'dos litros', 'un metro', 'un kilo'], a: 0, why: 'Dos medios litros hacen un litro.' }
  ], 'Medida');
};

/* 9 · reloj (en punto, y cuarto, y media, menos cuarto) */
S.reloj = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('h', 'hora', 1, 12, 1, 4) + slider('m', 'minutos', 0, 45, 15, 30) + '</div><div data-svg></div><div class="out" data-out></div>';
  var NOM = ['doce', 'una', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete', 'ocho', 'nueve', 'diez', 'once', 'doce'];
  wire(root, function () { var h = V(root, 'h'), m = V(root, 'm'), s = ''; O(root, 'h', h); O(root, 'm', m);
    s += '<circle cx="100" cy="100" r="88" fill="none" stroke="' + CSS.fg + '" stroke-width="3"/>';
    for (var k = 1; k <= 12; k++) { var a = (k * 30 - 90) * D; s += T(100 + 72 * Math.cos(a), 105 + 72 * Math.sin(a), k, CSS.fg, 15, 'middle', true); }
    var am = (m * 6 - 90) * D, ah = ((h % 12) * 30 + m / 2 - 90) * D;
    s += '<line x1="100" y1="100" x2="' + (100 + 45 * Math.cos(ah)) + '" y2="' + (100 + 45 * Math.sin(ah)) + '" stroke="' + CSS.c4 + '" stroke-width="7" stroke-linecap="round"/>';
    s += '<line x1="100" y1="100" x2="' + (100 + 70 * Math.cos(am)) + '" y2="' + (100 + 70 * Math.sin(am)) + '" stroke="' + CSS.ac + '" stroke-width="4" stroke-linecap="round"/><circle cx="100" cy="100" r="5" fill="' + CSS.fg + '"/>';
    $(root, '[data-svg]').innerHTML = svgw(200, 200, s);
    var t = m === 0 ? 'las ' + NOM[h] + ' en punto' : m === 15 ? 'las ' + NOM[h] + ' y cuarto' : m === 30 ? 'las ' + NOM[h] + ' y media' : 'las ' + NOM[h + 1] + ' menos cuarto';
    t = t.replace(/las una/g, 'la una');
    $(root, '[data-out]').innerHTML = 'Son <b style="font-size:1.2em">' + t + '</b><br>Reloj digital: <b>' + h + ':' + (m < 10 ? '0' : '') + m + '</b><br><span class="muted">Aguja corta (roja) = la hora · aguja larga = los minutos.</span>'; });
};

/* 10 · posición */
S.posicion = function (root) {
  quiz(root, [
    { q: 'El balón está debajo de la mesa. ¿Dónde está la mesa?', o: ['encima del balón', 'debajo del balón', 'dentro del balón', 'detrás del balón'], a: 0, why: 'Si el balón está debajo, la mesa está encima.' },
    { q: 'Miras a la pizarra y la ventana está a tu derecha. Si te das la vuelta, la ventana queda a tu…', o: ['izquierda', 'derecha', 'encima', 'debajo'], a: 0, why: 'Al girarte, la derecha y la izquierda se cambian.' },
    { q: 'En la fila, Ana va delante de Luis. Luis va…', o: ['detrás de Ana', 'delante de Ana', 'encima de Ana', 'dentro de Ana'], a: 0, why: 'Delante y detrás son contrarios.' },
    { q: 'Una línea que no se tuerce es…', o: ['recta', 'curva', 'quebrada', 'redonda'], a: 0, why: 'Como el borde de una regla.' },
    { q: 'Una línea en zigzag es…', o: ['quebrada', 'recta', 'curva', 'abierta siempre'], a: 0, why: 'Está formada por trozos rectos.' },
    { q: 'Una línea que empieza y acaba en el mismo punto es…', o: ['cerrada', 'abierta', 'recta', 'quebrada siempre'], a: 0, why: 'Encierra un espacio, como un círculo.' },
    { q: 'Los peces están ___ de la pecera.', o: ['dentro', 'fuera', 'encima', 'detrás'], a: 0, why: 'Dentro y fuera son contrarios.' }
  ], 'Posición');
};

/* 11 · figuras planas */
S.poligono = function (root) {
  var F = [['círculo', 0], ['triángulo', 3], ['cuadrado', 4], ['rectángulo', 4], ['pentágono', 5], ['hexágono', 6]];
  root.innerHTML += '<div class="ctl">' + sel('f', 'Figura', F.map(function (x) { return x[0]; }), 1) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var i = SV(root, 'f'), f = F[i], b = '', cx = 110, cy = 100, r = 75;
    if (f[1] === 0) b = '<circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="' + CSS.ac + '" fill-opacity=".2" stroke="' + CSS.ac + '" stroke-width="3"/>';
    else if (i === 3) b = '<rect x="30" y="55" width="160" height="90" fill="' + CSS.ac + '" fill-opacity=".2" stroke="' + CSS.ac + '" stroke-width="3"/>';
    else { var p = []; for (var k = 0; k < f[1]; k++) p.push((cx + r * Math.cos(2 * Math.PI * k / f[1] - Math.PI / 2 + (f[1] === 4 ? Math.PI / 4 : 0))).toFixed(1) + ',' + (cy + r * Math.sin(2 * Math.PI * k / f[1] - Math.PI / 2 + (f[1] === 4 ? Math.PI / 4 : 0))).toFixed(1));
      b = '<polygon points="' + p.join(' ') + '" fill="' + CSS.ac + '" fill-opacity=".2" stroke="' + CSS.ac + '" stroke-width="3"/>'; p.forEach(function (q) { var c = q.split(','); b += '<circle cx="' + c[0] + '" cy="' + c[1] + '" r="5" fill="' + CSS.c4 + '"/>'; }); }
    $(root, '[data-svg]').innerHTML = svgw(220, 200, b);
    $(root, '[data-out]').innerHTML = '<b style="font-size:1.2em">' + f[0] + '</b><br>' + (f[1] === 0 ? 'No tiene lados rectos ni vértices: su borde es una línea curva cerrada.' : 'Tiene <b>' + f[1] + ' lados</b> y <b>' + f[1] + ' vértices</b> (puntos rojos).' + (i === 2 ? ' Sus 4 lados son iguales.' : i === 3 ? ' Tiene 2 lados largos y 2 cortos.' : '')); });
};

/* 12 · datos */
S.datos = function (root) {
  var A = ['perro', 'gato', 'pez', 'pájaro'], COL = [CSS.ac, CSS.c4, CSS.c2, CSS.c6];
  root.innerHTML += '<p class="muted">¿Qué mascota prefiere la clase? Cambia los votos.</p><div class="ctl">' + A.map(function (a, i) { return slider('a' + i, a, 0, 10, 1, [6, 4, 2, 3][i]); }).join('') + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var v = A.map(function (a, i) { var x = V(root, 'a' + i); O(root, 'a' + i, x); return x; }), s = '', tot = v.reduce(function (a, b) { return a + b; }, 0);
    v.forEach(function (x, i) { var h = x * 12; s += '<rect x="' + (30 + i * 70) + '" y="' + (135 - h) + '" width="44" height="' + h + '" fill="' + COL[i] + '" opacity=".7"/>' + T(52 + i * 70, 130 - h, x, CSS.fg, 13, 'middle', true) + T(52 + i * 70, 152, A[i], CSS.fg, 12); });
    $(root, '[data-svg]').innerHTML = svgw(320, 160, s);
    var mx = Math.max.apply(null, v), gan = A.filter(function (a, i) { return v[i] === mx && mx > 0; });
    $(root, '[data-out]').innerHTML = 'Han votado <b>' + tot + '</b> niños y niñas.<br>' + (gan.length ? 'La más votada: <b>' + gan.join(' y ') + '</b> (' + mx + ' votos).' : 'Aún no hay votos.') +
      '<br><span class="muted">Cuanto más alta la barra, más votos.</span>'; });
};
})();
