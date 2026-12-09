/* Simuladores propios de Biología, Geología y Ciencias Ambientales (1.º ESO). Se registran en window.AE_SIMS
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
function note(P, x, y, t, a) { P.s += '<text x="' + P.X(x) + '" y="' + P.Y(y) + '" fill="' + CSS.mu + '" font-size="11" text-anchor="' + (a || 'end') + '">' + t + '</text>'; }
function f1(x) { return (Math.round(x * 10) / 10).toString().replace('.', ','); }
/* fichas + quiz para literatura: items [nombre, {campo: texto}] */
function fichas(root, etiqueta, items, campos) {
  var d = document.createElement('div'); root.appendChild(d);
  d.innerHTML = '<div class="ctl">' + sel('i', etiqueta, items.map(function (x) { return x[0]; })) + '</div><div class="out" data-out></div>';
  wire(d, function () { var it = items[SV(d, 'i')];
    $(d, '[data-out]').innerHTML = '<b style="font-size:1.1em">' + esc(it[0]) + '</b>' + campos.map(function (c) { return it[1][c[0]] ? '<br><b>' + c[1] + ':</b> ' + it[1][c[0]] : ''; }).join(''); });
}
function quizAbajo(root, items, t) { var q = document.createElement('div'); q.style.marginTop = '12px'; root.appendChild(q); quiz(q, items, t); }

/* 1 · diseña un experimento */
S.experimento = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('vi', 'Variable que cambias', ['Horas de luz al día', 'Horas de luz y cantidad de riego a la vez', 'Nada (todas iguales)']) + sel('ct', 'Grupo control', ['Sí: plantas con luz normal (12 h)', 'No']) + slider('n', 'plantas por grupo', 1, 20, 1, 1) + sel('ag', 'Agua, tierra y temperatura', ['Iguales en todos los grupos', 'Cada grupo distinto']) + '</div><div data-fig></div><div class="out" data-out></div>';
  wire(root, function () { var vi = SV(root, 'vi'), ct = SV(root, 'ct'), n = V(root, 'n'), ag = SV(root, 'ag'); O(root, 'n', n);
    var hs = [4, 8, 12, 16], alt = hs.map(function (h) { return 6 + 1.4 * h - 0.03 * h * h; });
    var P = Plot(420, 200, [0, 18], [0, 30], 30).axes();
    hs.forEach(function (h, i) { var y = alt[i]; P.rect(h - 1, 0, 2, y, h === 12 && ct === 0 ? CSS.mu : CSS.ac, .35); if (n < 3) P.seg(h, y - 6, h, y + 6, CSS.c5, 2); });
    note(P, 17.5, 28, 'altura media (cm) según horas de luz');
    $(root, '[data-fig]').innerHTML = vi === 0 ? P.svg('Resultados simulados') : '';
    var prob = [];
    if (vi === 1) prob.push('Cambias <b>dos variables</b> a la vez: no sabrás si el efecto se debe a la luz o al agua.');
    if (vi === 2) prob.push('Si no cambias nada, no estás investigando el efecto de ningún factor.');
    if (ct === 1) prob.push('Sin <b>grupo control</b> no tienes con qué comparar.');
    if (n < 5) prob.push('Con ' + n + ' planta' + (n > 1 ? 's' : '') + ' por grupo el azar pesa mucho (barras rojas = incertidumbre). Usa al menos 5 réplicas.');
    if (ag === 1) prob.push('Si el agua, la tierra o la temperatura cambian entre grupos, no son <b>variables controladas</b>.');
    $(root, '[data-out]').innerHTML = prob.length ? '✗ <b>Diseño mejorable:</b><br>• ' + prob.join('<br>• ') : '✓ <b>Buen diseño.</b> Independiente: horas de luz. Dependiente: altura. Controladas: agua, tierra, temperatura. Con ' + n + ' réplicas los datos son fiables: las plantas crecen más con más luz, aunque el efecto se va frenando por encima de 12 h.'; });
};

/* 2 · pirámide */
S.piramide = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('e', 'energía de los productores (kJ/m²·año)', 1000, 50000, 1000, 20000) + slider('f', 'eficiencia de transferencia (%)', 5, 20, 1, 10) + '</div><div data-fig></div><div class="out" data-out></div>';
  wire(root, function () { var e = V(root, 'e'), f = V(root, 'f') / 100; O(root, 'e', E(e)); O(root, 'f', V(root, 'f') + ' %');
    var nv = ['Productores', 'Consumidores 1.º', 'Consumidores 2.º', 'Consumidores 3.º', 'Consumidores 4.º'], cs = [CSS.c6, CSS.c3, CSS.c2, CSS.c5, CSS.c4], s = '', vals = [];
    for (var i = 0; i < 5; i++) { var v = e * Math.pow(f, i); vals.push(v); var w = Math.max(6, 400 * Math.pow(v / e, 0.25)); s += '<rect x="' + (220 - w / 2) + '" y="' + (200 - i * 40) + '" width="' + w + '" height="34" fill="' + cs[i] + '" opacity=".3" stroke="' + cs[i] + '"/>' + T(220, 222 - i * 40, nv[i] + ': ' + E(v, v < 10 ? 1 : 0) + ' kJ', CSS.fg, 12, 'middle', true); }
    $(root, '[data-fig]').innerHTML = svgw(440, 240, s);
    $(root, '[data-out]').innerHTML = 'El nivel 4.º recibe solo el <b>' + E(100 * Math.pow(f, 4), 3) + ' %</b> de la energía de los productores. El resto se pierde como calor en la respiración y en restos no comidos. Por eso hay pocos superdepredadores y las cadenas raramente pasan de 4 o 5 eslabones (escala de anchuras comprimida para que se vea).'; });
};

/* 3 · huella de carbono */

/* 4 · datación */

/* 5 · ondas */

/* 6 · placas */

/* 7 · clave de rocas */

/* 8 · riesgo */
S.riesgo = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('p', 'peligrosidad', 1, 10, 1, 7) + slider('e', 'exposición (población y bienes)', 1, 10, 1, 8) + slider('v', 'vulnerabilidad', 1, 10, 1, 6) + '</div><div><label><input type="checkbox" data-m="0"> Norma sismorresistente</label> <label><input type="checkbox" data-m="1"> No edificar en zonas inundables</label> <label><input type="checkbox" data-m="2"> Plan de emergencia y simulacros</label></div><div class="out" data-out></div>';
  function calc() { var p = V(root, 'p'), e = V(root, 'e'), v = V(root, 'v'); O(root, 'p', p); O(root, 'e', e); O(root, 'v', v);
    var m = $$(root, '[data-m]').map(function (c) { return c.checked; }); var ve = v * (m[0] ? .5 : 1) * (m[2] ? .8 : 1), ee = e * (m[1] ? .6 : 1), r = p * ee * ve / 10;
    $(root, '[data-out]').innerHTML = bar('Riesgo', r, 100, r > 40 ? CSS.c5 : r > 15 ? CSS.c4 : CSS.c6, E(r, 0) + ' / 100') + 'Riesgo = P × E × V. La <b>peligrosidad</b> no se puede cambiar (no evitamos terremotos ni DANAs), pero sí la <b>exposición</b> (ordenación del territorio) y la <b>vulnerabilidad</b> (construcción y preparación).'; }
  $$(root, '[data-m]').forEach(function (c) { c.addEventListener('change', calc); }); wire(root, calc);
};

/* 9 · nutrición comparada */

/* 10 · reflejos */


/* 12 · bacterias */
/* 11 · fotosíntesis */

/* 1 · ósmosis */

/* 4 · complementaria */

/* 6 · ciclo: cromosomas y ADN */

/* 10 · Punnett */

/* 11 · PCR */

/* · selección natural */

/* 2 · niveles de organización */


/* 3 · energía de los alimentos */


/* 4 · viaje de un bocadillo */


/* 5 · corazón */


/* 6 · balance de agua */


/* 8 · glucosa e insulina */


/* 9 · embarazo semana a semana */


/* 10 · inmunidad de grupo */


/* 2 · planetas */
var PL = [['Mercurio', .39, .24, 'rocoso, sin atmósfera apreciable'], ['Venus', .72, .62, 'rocoso, atmósfera densa y muy caliente'], ['Tierra', 1, 1, 'rocoso, con agua líquida y vida'], ['Marte', 1.52, 1.88, 'rocoso, «planeta rojo»'],
  ['Júpiter', 5.2, 11.9, 'gigante gaseoso, el mayor'], ['Saturno', 9.54, 29.5, 'gigante gaseoso con anillos'], ['Urano', 19.2, 84, 'gigante helado, gira tumbado'], ['Neptuno', 30.1, 165, 'gigante helado, vientos muy fuertes']];
S.planetas = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('p', 'Planeta', PL.map(function (x) { return x[0]; }), 2) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var p = PL[SV(root, 'p')], km = p[1] * 149.6e6, luz = km / 300000, b = '';
    var X = function (d) { return 30 + 470 * Math.log(1 + d * 3) / Math.log(1 + 30.1 * 3); };
    b += '<circle cx="30" cy="40" r="14" fill="' + CSS.c4 + '"/>';
    PL.forEach(function (q, i) { b += '<circle cx="' + X(q[1]).toFixed(0) + '" cy="40" r="' + (q === p ? 8 : 4) + '" fill="' + (q === p ? CSS.ac : 'var(--mu)') + '"/>'; });
    $(root, '[data-svg]').innerHTML = svgw(520, 70, b);
    $(root, '[data-out]').innerHTML = '<b>' + p[0] + '</b>: ' + p[3] + '<br>Distancia media al Sol: <b>' + E(p[1], 2) + ' UA</b> ≈ ' + E(km / 1e6, 0) + ' millones de km<br>La luz del Sol tarda <b>' + (luz < 3600 ? E(luz / 60, 1) + ' min' : E(luz / 3600, 1) + ' h') + '</b> en llegar · su año dura <b>' + (p[2] < 2 ? E(p[2] * 365, 0) + ' días' : E(p[2], 1) + ' años terrestres') + '</b><br><span class="muted">Escala logarítmica en el dibujo: las distancias reales crecen mucho más.</span>'; });
};

/* 3 · Mohs */
var MOHS = [['Talco', 1], ['Yeso', 2], ['Calcita', 3], ['Fluorita', 4], ['Apatito', 5], ['Ortosa', 6], ['Cuarzo', 7], ['Topacio', 8], ['Corindón', 9], ['Diamante', 10]];
var OBJ = [[2.5, 'la uña'], [3.5, 'una moneda de cobre'], [5.5, 'el vidrio o una navaja'], [6.5, 'una lima de acero']];
S.mohs = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('a', 'Mineral A', MOHS.map(function (x) { return x[0] + ' (' + x[1] + ')'; }), 6) + sel('b', 'Mineral B', MOHS.map(function (x) { return x[0] + ' (' + x[1] + ')'; }), 2) + '</div><div class="out" data-out></div>';
  wire(root, function () { var a = MOHS[SV(root, 'a')], b = MOHS[SV(root, 'b')], t;
    t = a[1] > b[1] ? '<b>' + a[0] + '</b> raya a ' + b[0] + '.' : a[1] < b[1] ? '<b>' + b[0] + '</b> raya a ' + a[0] + '.' : 'Tienen la misma dureza: se rayan con dificultad entre sí.';
    var o = OBJ.filter(function (x) { return x[0] > a[1]; })[0];
    $(root, '[data-out]').innerHTML = t + '<br>' + a[0] + ': ' + (o ? 'lo raya ' + o[1] + '.' : 'no lo raya ningún objeto cotidiano; raya el vidrio y el acero.') + '<br><span class="muted">La escala de Mohs ordena, no mide proporciones: el diamante es mucho más que 10 veces más duro que el talco.</span>'; });
};

/* 4 · atmósfera */
S.altitud = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('h', 'altitud (km)', 0, 120, 1, 2) + '</div><div class="out" data-out></div>';
  wire(root, function () { var h = V(root, 'h'), capa, T;
    if (h <= 12) { capa = 'Troposfera'; T = 15 - 6.5 * h; } else if (h <= 50) { capa = 'Estratosfera'; T = h < 20 ? -56 : -56 + (h - 20) * 1.8; } else if (h <= 85) { capa = 'Mesosfera'; T = -2 - (h - 50) * 2.5; } else { capa = 'Termosfera'; T = -90 + (h - 85) * 8; }
    var p = 100 * Math.exp(-h / 8);
    var ej = h < 1 ? 'nivel del mar' : h < 2.1 ? 'como Revolcadores, el techo de la Región (unos 2000 m)' : h < 9 ? 'altura de las montañas más altas' : h < 13 ? 'altura de crucero de un avión' : h < 35 ? 'capa de ozono' : h < 85 ? 'aquí se queman las estrellas fugaces' : 'auroras y algunos satélites';
    $(root, '[data-out]').innerHTML = 'Capa: <b>' + capa + '</b> · ' + ej + '<br>Temperatura aproximada: <b>' + E(T, 0) + ' °C</b><br>Aire por encima: <b>' + E(p, p < 1 ? 2 : 0) + ' %</b> del total' + (h <= 12 ? '<br><span class="muted">En la troposfera la temperatura baja unos 6,5 °C por cada km.</span>' : ''); });
};

/* 5 · célula */
S.celula = function (root) {
  explorador(root, 'Orgánulo', [
    ['Membrana', { f: 'Envuelve la célula y controla lo que entra y sale', d: 'Animal y vegetal', e: 'Como la puerta de un edificio' }],
    ['Núcleo', { f: 'Guarda el ADN y dirige la célula', d: 'Animal y vegetal (eucariotas)', e: 'Como la dirección de una empresa' }],
    ['Mitocondria', { f: 'Obtiene energía de la glucosa (respiración celular)', d: 'Animal y vegetal', e: 'Las células del músculo tienen muchas' }],
    ['Cloroplasto', { f: 'Hace la fotosíntesis gracias a la clorofila', d: 'Solo vegetal (y algas)', e: 'Da el color verde a las hojas' }],
    ['Pared celular', { f: 'Capa rígida de celulosa que da forma y protege', d: 'Solo vegetal (también hongos y bacterias, con otra composición)', e: 'Por eso las plantas mantienen su forma' }],
    ['Vacuola', { f: 'Almacena agua y sustancias', d: 'Grande en la vegetal; pequeñas en la animal', e: 'Una planta sin agua se marchita porque sus vacuolas se vacían' }],
    ['Citoplasma', { f: 'Medio acuoso donde están los orgánulos', d: 'Animal y vegetal', e: 'Casi todo es agua' }]
  ], [['f', 'Función'], ['d', 'Dónde'], ['e', 'Ejemplo']]);
};

/* 6 · clave dicotómica */
S.clave = function (root) {
  var K = { 0: ['¿Tiene columna vertebral?', 1, 5], 1: ['¿Tiene plumas?', 'Águila perdicera (ave)', 2], 2: ['¿Tiene pelo?', 'Zorro (mamífero)', 3], 3: ['¿Vive siempre en el agua y respira por branquias?', 'Fartet (pez)', 4],
    4: ['¿Tiene caparazón?', 'Tortuga mora (reptil)', 'Sapo corredor (anfibio)'], 5: ['¿Tiene patas articuladas?', 6, 'Caracol (molusco)'], 6: ['¿Tiene 6 patas?', 'Abeja (insecto)', 7], 7: ['¿Tiene 8 patas?', 'Escorpión (arácnido)', 'Langostino del Mar Menor (crustáceo)'] };
  var paso = 0, ruta = [];
  root.innerHTML += '<div data-q></div><div class="out" data-out></div>';
  function draw() { var k = K[paso];
    $(root, '[data-q]').innerHTML = '<p><b>' + k[0] + '</b></p>' + btn('Sí', 'data-r="1"') + btn('No', 'data-r="2"') + (ruta.length ? btn('↺ Empezar de nuevo', 'data-z') : '');
    $(root, '[data-out]').innerHTML = ruta.length ? 'Camino: ' + ruta.join(' → ') : 'Piensa en un animal de la Región (por ejemplo, de la lista: águila, zorro, fartet, tortuga, sapo, caracol, abeja, escorpión, langostino) y responde.';
    $$(root, '[data-r]').forEach(function (b) { b.addEventListener('click', function () { var r = +b.getAttribute('data-r'), nx = k[r]; ruta.push((r === 1 ? 'sí' : 'no'));
      if (typeof nx === 'number') { paso = nx; draw(); } else { $(root, '[data-q]').innerHTML = '<p style="font-size:1.25em">Es: <b>' + nx + '</b></p>' + btn('↺ Otro animal', 'data-z'); $(root, '[data-out]').innerHTML = 'Camino: ' + ruta.join(' → '); $(root, '[data-z]').addEventListener('click', reset); } }); });
    var z = $(root, '[data-z]'); if (z) z.addEventListener('click', reset); }
  function reset() { paso = 0; ruta = []; draw(); }
  draw();
};

/* 7 · bacterias */
S.bacterias = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('t', 'tiempo (h)', 0, 8, .5, 2) + slider('g', 'minutos por división', 20, 240, 10, 20) + '</div><div class="out" data-out></div>';
  wire(root, function () { var t = V(root, 't'), g = V(root, 'g'), n = Math.floor(t * 60 / g), N = Math.pow(2, n);
    $(root, '[data-out]').innerHTML = 'Divisiones: <b>' + n + '</b> · bacterias: <b>' + (N < 1e9 ? E(N, 0) : E(N / 1e9, 1) + ' mil millones') + '</b> (2<sup>' + n + '</sup>)<br><span class="muted">' + (g <= 30 ? 'A temperatura ambiente algunas bacterias se dividen cada 20-30 min.' : g >= 120 ? 'En la nevera se dividen mucho más despacio: así se conserva la comida.' : 'Velocidad intermedia.') + '</span>'; });
};

/* 8 · fotosíntesis */
S.fotosintesis = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('l', 'luz (%)', 0, 100, 5, 60) + slider('c', 'CO₂ (%)', 0, 100, 5, 40) + slider('t', 'temperatura (°C)', 0, 45, 1, 25) + '</div><div data-b></div><div class="out" data-out></div>';
  wire(root, function () { var l = V(root, 'l'), c = V(root, 'c'), t = V(root, 't'), ft = Math.max(0, 1 - Math.pow((t - 25) / 18, 2)) * 100, v = Math.min(l, c, ft);
    var lim = v === l ? 'la luz' : v === c ? 'el CO₂' : 'la temperatura';
    $(root, '[data-b]').innerHTML = '<div style="height:18px;border-radius:9px;background:var(--line);margin:8px 0"><div style="height:18px;border-radius:9px;width:' + v + '%;background:' + CSS.c6 + '"></div></div>';
    $(root, '[data-out]').innerHTML = 'Velocidad de fotosíntesis: <b>' + E(v, 0) + ' %</b> del máximo<br>Factor limitante: <b>' + lim + '</b><br><span class="muted">El factor que está más bajo frena todo el proceso; por encima de unos 40 °C las enzimas se estropean.</span>'; });
};

/* 9 · invertebrados */
S.invertebrado = function (root) {
  var G = ['insecto', 'arácnido', 'crustáceo', 'molusco', 'cnidario', 'equinodermo'];
  quiz(root, [
    { q: 'Seis patas, dos antenas y alas transparentes.', o: G, a: 0, why: 'Insecto, como la abeja.' },
    { q: 'Ocho patas, sin antenas, con una cola acabada en aguijón.', o: G, a: 1, why: 'Escorpión: arácnido.' },
    { q: 'Diez patas y dos pares de antenas; vive en el Mar Menor.', o: G, a: 2, why: 'Langostino: crustáceo.' },
    { q: 'Cuerpo blando y dos valvas que se cierran.', o: G, a: 3, why: 'Mejillón o almeja: molusco bivalvo.' },
    { q: 'Cuerpo gelatinoso con tentáculos urticantes.', o: G, a: 4, why: 'Medusa: cnidario.' },
    { q: 'Cuerpo con púas y simetría de cinco partes.', o: G, a: 5, why: 'Erizo o estrella de mar: equinodermo.' },
    { q: 'Ocho brazos con ventosas, sin concha externa.', o: G, a: 3, why: 'El pulpo es un molusco cefalópodo.' }
  ], 'Animal');
};

/* 10 · vertebrados */
S.vertebrado = function (root) {
  explorador(root, 'Animal', [
    ['Fartet', { g: 'Pez óseo', r: 'Branquias', p: 'Huevos en el agua', c: 'Pez pequeño del Mar Menor y saladares, en peligro de extinción' }],
    ['Sapo corredor', { g: 'Anfibio', r: 'Branquias (renacuajo) y pulmones y piel (adulto)', p: 'Huevos en charcas; metamorfosis', c: 'Corre en vez de saltar; aprovecha charcas temporales tras las lluvias' }],
    ['Tortuga mora', { g: 'Reptil', r: 'Pulmones', p: 'Huevos con cáscara enterrados', c: 'Especie protegida; no se debe coger ni llevar a casa' }],
    ['Flamenco', { g: 'Ave', r: 'Pulmones con sacos aéreos', p: 'Huevos con cáscara', c: 'Se ve en las salinas de San Pedro del Pinatar; su color viene de los crustáceos que come' }],
    ['Delfín mular', { g: 'Mamífero', r: 'Pulmones (sale a respirar)', p: 'Vivíparo; la cría mama', c: 'A veces se ve frente a la costa de la Región' }],
    ['Murciélago', { g: 'Mamífero', r: 'Pulmones', p: 'Vivíparo; la cría mama', c: 'Se orienta por ecolocalización y come muchos insectos' }]
  ], [['g', 'Grupo'], ['r', 'Respiración'], ['p', 'Reproducción'], ['c', 'Curiosidad']]);
};
})();
