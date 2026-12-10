/* Simuladores propios de Conocimiento del Medio (4.º de Primaria). Se registran en window.AE_SIMS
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

function ordena(root, E, intro) {
  var d = document.createElement('div'); root.appendChild(d); var k, fallos;
  d.innerHTML = '<p class="muted">' + (intro || 'Pulsa los hechos del más antiguo al más reciente.') + '</p><div data-b></div><div class="out" data-out></div>' + btn('Barajar de nuevo', 'data-r');
  function start() { k = 0; fallos = 0; var orden = E.map(function (x, i) { return i; }).sort(function () { return Math.random() - .5; });
    $(d, '[data-b]').innerHTML = orden.map(function (i) { return btn(esc(E[i][0]), 'data-i="' + i + '"'); }).join('');
    $(d, '[data-out]').innerHTML = 'Empieza por el más antiguo.';
    $$(d, '[data-i]').forEach(function (b) { b.addEventListener('click', function () { var i = +b.getAttribute('data-i');
      if (i === k) { b.disabled = true; b.innerHTML = (k + 1) + '. ' + esc(E[i][0]) + ' <span class="muted">(' + E[i][1] + ')</span>'; b.style.borderColor = CSS.c6; k++;
        $(d, '[data-out]').innerHTML = (k === E.length ? '✓ <b>¡Completo!</b> Errores: ' + fallos + '. ' : '✓ ') + (E[i][2] || ''); }
      else { fallos++; $(d, '[data-out]').innerHTML = '✗ «' + esc(E[i][0]) + '» fue en ' + E[i][1] + ': todavía no toca.'; } }); }); }
  $(d, '[data-r]').addEventListener('click', start); start();
}

/* 1 · experimento */

/* 1 · experimento */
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

/* 2 · clave */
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

/* 6 · plato */
S.plato = function (root) {
  var G = [['verduras y hortalizas', 'v', 35, CSS.c6], ['fruta', 'f', 15, CSS.c4], ['cereales integrales', 'c', 25, CSS.c2], ['proteínas (legumbres, pescado, huevos, carne)', 'p', 25, CSS.c5], ['dulces y ultraprocesados', 'd', 0, CSS.c3]];
  root.innerHTML += '<div class="ctl">' + G.map(function (g) { return slider(g[1], g[0] + ' (partes)', 0, 10, 1, Math.round(g[2] / 10)); }).join('') + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var v = G.map(function (g) { var x = V(root, g[1]); O(root, g[1], x); return x; }), tot = v.reduce(function (a, b) { return a + b; }, 0) || 1, s = '', a0 = -Math.PI / 2, cx = 100, cy = 100, r = 90;
    v.forEach(function (x, i) { if (!x) return; var a1 = a0 + 2 * Math.PI * x / tot, big = a1 - a0 > Math.PI ? 1 : 0;
      s += x === tot ? '<circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="' + G[i][3] + '" fill-opacity=".5"/>' : '<path d="M' + cx + ',' + cy + ' L' + (cx + r * Math.cos(a0)) + ',' + (cy + r * Math.sin(a0)) + ' A' + r + ',' + r + ' 0 ' + big + ' 1 ' + (cx + r * Math.cos(a1)) + ',' + (cy + r * Math.sin(a1)) + ' Z" fill="' + G[i][3] + '" fill-opacity=".5" stroke="var(--bg,#fff)" stroke-width="2"/>'; a0 = a1; });
    $(root, '[data-svg]').innerHTML = svgw(200, 200, s);
    var p = v.map(function (x) { return Math.round(100 * x / tot); }), msg = [];
    if (p[0] + p[1] < 45) msg.push('Faltan verduras y fruta: deberían ocupar la mitad del plato.');
    if (p[0] < p[1]) msg.push('Mejor más verdura que fruta.');
    if (p[2] > 35) msg.push('Demasiados cereales.'); if (p[2] < 15) msg.push('Añade cereales integrales: dan energía.');
    if (p[3] > 35) msg.push('Demasiada proteína.'); if (p[3] < 15) msg.push('Añade proteínas, mejor legumbres o pescado.');
    if (p[4] > 0) msg.push('Los dulces y ultraprocesados, solo de vez en cuando.');
    $(root, '[data-out]').innerHTML = G.map(function (g, i) { return '<span style="color:' + g[3] + ';font-weight:700">■</span> ' + g[0] + ': ' + p[i] + ' %'; }).join('<br>') +
      '<br>' + (msg.length ? '✗ ' + msg.join(' ') : '✓ <b>¡Plato saludable!</b> Acompáñalo con agua.'); });
};

/* 4 · cadena */
S.cadena = function (root) {
  var EC = [
    ['Mar Menor', ['algas', 'pequeños crustáceos', 'dorada', 'cormorán']],
    ['Sierra Espuña', ['hierba y bellotas', 'conejo', 'zorro', 'águila real']],
    ['Huerta', ['hojas de lechuga', 'pulgón', 'mariquita', 'golondrina']],
    ['Calblanque', ['matorral', 'saltamontes', 'lagartija', 'cernícalo']]
  ];
  root.innerHTML += '<div class="ctl">' + sel('e', 'Ecosistema', EC.map(function (x) { return x[0]; })) + '<span data-q></span></div><div class="out" data-out></div>';
  function quitar() { var e = EC[SV(root, 'e')]; $(root, '[data-q]').innerHTML = sel('x', 'Quitar', ['(nada)'].concat(e[1]));
    $(root, '[data-k="x"]').addEventListener('input', calc); calc(); }
  function calc() { var e = EC[SV(root, 'e')], c = e[1], x = SV(root, 'x') - 1, h = '';
    h = c.map(function (s, i) { var st = i === x ? 'text-decoration:line-through;opacity:.45' : ''; return '<span style="' + st + '">' + s + '</span>'; }).join(' <b>→</b> ');
    var ef = '';
    if (x === 0) ef = 'Sin productores, los herbívoros no tienen alimento y <b>toda la cadena se derrumba</b>.';
    else if (x > 0 && x < c.length - 1) ef = 'Sin <b>' + c[x] + '</b>, aumentan los <b>' + c[x - 1] + '</b> (nadie se los come) y disminuyen los <b>' + c[x + 1] + '</b> (les falta alimento).';
    else if (x === c.length - 1) ef = 'Sin el depredador final, aumentan los <b>' + c[x - 1] + '</b> y eso hace que disminuyan los <b>' + c[x - 2] + '</b>.';
    $(root, '[data-out]').innerHTML = h + '<br>' + (ef || 'Productor → consumidor 1.º → consumidor 2.º → consumidor 3.º. Las flechas significan «es comido por».') + '<br><span class="muted">Los descomponedores (hongos y bacterias) transforman los restos de todos.</span>'; }
  $(root, '[data-k="e"]').addEventListener('input', quitar); quitar();
};

/* 7 · energías */
S.energias = function (root) {
  var C = ['renovable', 'no renovable'];
  quiz(root, [
    { q: 'Placas solares en el tejado del colegio.', o: C, a: 0, why: 'El Sol no se agota.' },
    { q: 'Gasolina de un coche.', o: C, a: 1, why: 'Viene del petróleo, que se agota.' },
    { q: 'Aerogeneradores en una sierra.', o: C, a: 0, why: 'Energía eólica, del viento.' },
    { q: 'Una central que quema carbón.', o: C, a: 1, why: 'El carbón tarda millones de años en formarse.' },
    { q: 'Una presa en un río.', o: C, a: 0, why: 'Energía hidráulica.' },
    { q: 'Gas natural de la cocina.', o: C, a: 1, why: 'Es un combustible fósil.' },
    { q: 'Restos de poda para producir calor.', o: C, a: 0, why: 'Biomasa: se renueva si se gestiona bien.' }
  ], 'Fuente');
};

/* 9 · robot */
S.robot = function (root) {
  var Nn = 6, rocas = { '2,1': 1, '2,2': 1, '4,3': 1, '1,4': 1, '3,4': 1 }, meta = [5, 5], prog = [];
  root.innerHTML += '<div data-svg></div><div class="ctl">' + btn('⬆ avanza', 'data-c="F"') + btn('⟲ gira izq.', 'data-c="L"') + btn('⟳ gira der.', 'data-c="R"') + btn('Borrar último', 'data-b') + btn('▶ Ejecutar', 'data-go') + btn('Reiniciar', 'data-r') + '</div><div data-p class="muted"></div><div class="out" data-out></div>';
  var DX = [1, 0, -1, 0], DY = [0, 1, 0, -1], NOM = { F: 'avanza', L: 'gira izquierda', R: 'gira derecha' };
  function draw(st, path) { var u = 40, s = '';
    for (var x = 0; x < Nn; x++) for (var y = 0; y < Nn; y++) { var r = rocas[x + ',' + y]; s += '<rect x="' + (10 + x * u) + '" y="' + (10 + y * u) + '" width="' + (u - 2) + '" height="' + (u - 2) + '" rx="4" fill="' + (r ? CSS.mu : 'var(--line)') + '" opacity="' + (r ? .6 : .35) + '"/>'; }
    (path || []).forEach(function (p) { s += '<circle cx="' + (29 + p[0] * u) + '" cy="' + (29 + p[1] * u) + '" r="4" fill="' + CSS.ac + '"/>'; });
    s += T(29 + meta[0] * u, 36 + meta[1] * u, '★', CSS.c4, 22, 'middle', true);
    var ang = [90, 180, 270, 0][st[2]]; s += '<g transform="translate(' + (29 + st[0] * u) + ',' + (29 + st[1] * u) + ') rotate(' + ang + ')"><polygon points="0,-13 11,10 -11,10" fill="' + CSS.ac + '"/></g>';
    $(root, '[data-svg]').innerHTML = svgw(10 + Nn * 40 + 10, 10 + Nn * 40 + 10, s); }
  function lista() { $(root, '[data-p]').innerHTML = prog.length ? 'Programa: ' + prog.map(function (c, i) { return (i + 1) + '. ' + NOM[c]; }).join(' · ') : 'Programa vacío: añade órdenes. El robot empieza arriba a la izquierda mirando a la derecha.'; }
  function run() { var st = [0, 0, 0], path = [[0, 0]], i;
    for (i = 0; i < prog.length; i++) { var c = prog[i];
      if (c === 'L') st[2] = (st[2] + 3) % 4; else if (c === 'R') st[2] = (st[2] + 1) % 4;
      else { var nx = st[0] + DX[st[2]], ny = st[1] + DY[st[2]];
        if (nx < 0 || ny < 0 || nx >= Nn || ny >= Nn) { draw(st, path); return $(root, '[data-out]').innerHTML = '✗ En el paso ' + (i + 1) + ' el robot se sale del tablero. ¡Depura tu programa!'; }
        if (rocas[nx + ',' + ny]) { draw(st, path); return $(root, '[data-out]').innerHTML = '✗ En el paso ' + (i + 1) + ' el robot choca con una roca. ¡Depura tu programa!'; }
        st[0] = nx; st[1] = ny; path.push([nx, ny]); } }
    draw(st, path);
    $(root, '[data-out]').innerHTML = st[0] === meta[0] && st[1] === meta[1] ? '✓ <b>¡Llegaste a la estrella en ' + prog.length + ' órdenes!</b> ¿Puedes hacerlo con menos? Busca órdenes que se repitan: serían un bucle.' : 'El robot se ha parado en (' + st[0] + ', ' + st[1] + '). Aún no está en la estrella.'; }
  $$(root, '[data-c]').forEach(function (b) { b.addEventListener('click', function () { if (prog.length < 30) prog.push(b.getAttribute('data-c')); lista(); }); });
  $(root, '[data-b]').addEventListener('click', function () { prog.pop(); lista(); });
  $(root, '[data-go]').addEventListener('click', run);
  $(root, '[data-r]').addEventListener('click', function () { prog = []; lista(); draw([0, 0, 0]); $(root, '[data-out]').innerHTML = ''; });
  lista(); draw([0, 0, 0]);
};

/* 3 · plantas */
S.planta = function (root) {
  quiz(root, [
    { q: '¿Qué parte de la planta absorbe el agua del suelo?', o: ['la raíz', 'la flor', 'la hoja', 'el fruto'], a: 0, why: 'La raíz sujeta la planta y absorbe agua y sales minerales.' },
    { q: '¿Dónde fabrica la planta su alimento?', o: ['en las hojas', 'en la raíz', 'en las semillas', 'en las flores'], a: 0, why: 'Las hojas hacen la fotosíntesis con la luz del Sol.' },
    { q: 'Para hacer la fotosíntesis, la planta necesita…', o: ['luz, agua y aire', 'solo tierra', 'solo agua', 'oscuridad'], a: 0, why: 'Con luz, agua, sales y dióxido de carbono fabrica su alimento y suelta oxígeno.' },
    { q: 'Las semillas están dentro del…', o: ['fruto', 'tallo', 'raíz', 'polen'], a: 0, why: 'La flor se convierte en fruto, que guarda las semillas.' },
    { q: 'Un pino es un árbol porque…', o: ['tiene un tronco leñoso y alto', 'tiene flores grandes', 'es pequeño y blando', 'no tiene hojas'], a: 0, why: 'Árbol: un solo tronco leñoso; arbusto: varios tallos leñosos; hierba: tallo blando.' },
    { q: 'El romero del monte murciano es…', o: ['un arbusto', 'un árbol', 'una hierba', 'un hongo'], a: 0, why: 'Tiene tallos leñosos que salen desde el suelo.' },
    { q: 'Al hacer la fotosíntesis, las plantas expulsan…', o: ['oxígeno', 'humo', 'agua salada', 'arena'], a: 0, why: 'El oxígeno que respiramos lo fabrican las plantas.' }
  ], 'Pregunta');
};

/* 5 · cuerpo y sentidos */
S.sentidos = function (root) {
  quiz(root, [
    { q: 'Oyes el timbre del recreo con…', o: ['el oído', 'la vista', 'el tacto', 'el gusto'], a: 0, why: 'El órgano es la oreja.' },
    { q: 'Notas que la arena de la playa quema con…', o: ['el tacto', 'el olfato', 'el oído', 'la vista'], a: 0, why: 'El órgano del tacto es la piel.' },
    { q: 'Hueles las flores de azahar con…', o: ['el olfato', 'el gusto', 'el tacto', 'el oído'], a: 0, why: 'El órgano es la nariz.' },
    { q: '¿Qué órgano da las órdenes a todo el cuerpo?', o: ['el cerebro', 'el corazón', 'el estómago', 'los pulmones'], a: 0, why: 'El cerebro recibe la información de los sentidos y manda las órdenes.' },
    { q: 'Los huesos se unen entre sí por…', o: ['las articulaciones', 'los dientes', 'las uñas', 'la piel'], a: 0, why: 'Rodilla, codo y hombro son articulaciones.' },
    { q: 'Para mover los huesos necesitamos…', o: ['los músculos', 'el pelo', 'los ojos', 'la sangre'], a: 0, why: 'Los músculos tiran de los huesos.' },
    { q: 'El cráneo protege…', o: ['el cerebro', 'el corazón', 'los pies', 'el estómago'], a: 0, why: 'Es la caja de huesos de la cabeza.' }
  ], 'Pregunta');
};

/* 8 · máquinas */
S.maquinas = function (root) {
  quiz(root, [
    { q: 'Un balancín del parque es…', o: ['una palanca', 'una polea', 'una rueda', 'un plano inclinado'], a: 0, why: 'Una barra que gira sobre un punto de apoyo.' },
    { q: 'Una rampa para subir una silla de ruedas es…', o: ['un plano inclinado', 'una palanca', 'una polea', 'un engranaje'], a: 0, why: 'Cuesta menos subir por una pendiente suave.' },
    { q: 'Para subir un cubo de agua de un pozo se usa…', o: ['una polea', 'un plano inclinado', 'unas tijeras', 'un tornillo'], a: 0, why: 'Una rueda con una cuerda que cambia la dirección de la fuerza.' },
    { q: 'Unas tijeras son…', o: ['dos palancas unidas', 'una polea', 'una rueda', 'un motor'], a: 0, why: 'Las dos hojas giran sobre un eje.' },
    { q: 'Una bicicleta es una máquina…', o: ['compuesta', 'simple', 'sin piezas', 'eléctrica siempre'], a: 0, why: 'Tiene ruedas, palancas (pedales), cadena y engranajes.' },
    { q: 'Una fuerza puede…', o: ['mover, parar o deformar un objeto', 'solo romper cosas', 'solo calentar', 'nada'], a: 0, why: 'Empujar o tirar cambia el movimiento o la forma.' },
    { q: 'Un imán atrae…', o: ['un clavo de hierro', 'un lápiz de madera', 'un vaso de cristal', 'una goma'], a: 0, why: 'Los imanes atraen objetos de hierro.' }
  ], 'Pregunta');
};

/* 10 · universo y Tierra */
S.universo = function (root) {
  quiz(root, [
    { q: '¿Qué movimiento de la Tierra produce el día y la noche?', o: ['la rotación', 'la traslación', 'las mareas', 'el viento'], a: 0, why: 'La Tierra gira sobre sí misma en 24 horas.' },
    { q: 'La Tierra tarda en dar una vuelta al Sol…', o: ['un año', 'un día', 'un mes', 'una semana'], a: 0, why: 'Es la traslación: 365 días y unas horas.' },
    { q: '¿Cuál es el planeta más cercano al Sol?', o: ['Mercurio', 'Marte', 'Júpiter', 'la Tierra'], a: 0, why: 'Mercurio, Venus, Tierra, Marte, Júpiter, Saturno, Urano y Neptuno.' },
    { q: 'La Luna es…', o: ['un satélite de la Tierra', 'una estrella', 'un planeta', 'un cometa'], a: 0, why: 'Gira alrededor de la Tierra.' },
    { q: 'El aire que rodea la Tierra se llama…', o: ['atmósfera', 'hidrosfera', 'geosfera', 'biosfera'], a: 0, why: 'La hidrosfera es el agua y la geosfera, las rocas.' },
    { q: 'Para medir la temperatura usamos…', o: ['el termómetro', 'el pluviómetro', 'la veleta', 'el anemómetro'], a: 0, why: 'El pluviómetro mide la lluvia; la veleta, la dirección del viento.' },
    { q: 'Cuando el agua del mar se calienta y sube como vapor, se llama…', o: ['evaporación', 'condensación', 'precipitación', 'congelación'], a: 0, why: 'Es el primer paso del ciclo del agua.' }
  ], 'Pregunta');
};

/* 11 · paisaje y organización */
S.paisaje = function (root) {
  quiz(root, [
    { q: 'Sierra Espuña es un paisaje de…', o: ['montaña', 'costa', 'llanura', 'ciudad'], a: 0, why: 'Es una sierra con bosques de pinos.' },
    { q: 'El Mar Menor es…', o: ['una laguna salada', 'un río', 'un lago de agua dulce', 'un embalse'], a: 0, why: 'Está separada del Mediterráneo por La Manga.' },
    { q: 'El río más importante de la Región es…', o: ['el Segura', 'el Ebro', 'el Tajo', 'el Guadalquivir'], a: 0, why: 'Pasa por Calasparra, Cieza y Murcia.' },
    { q: 'Un paisaje con casas, fábricas y carreteras es un paisaje…', o: ['humanizado', 'natural', 'salvaje', 'de alta montaña'], a: 0, why: 'Las personas lo han transformado.' },
    { q: '¿Quién dirige el ayuntamiento?', o: ['el alcalde o la alcaldesa', 'el rey', 'el director del colegio', 'un juez'], a: 0, why: 'Con los concejales, forma el gobierno del municipio.' },
    { q: 'La capital de la Región de Murcia es…', o: ['Murcia', 'Cartagena', 'Lorca', 'Caravaca'], a: 0, why: 'Aunque la Asamblea Regional está en Cartagena.' },
    { q: 'La Región de Murcia tiene…', o: ['45 municipios', '5 municipios', '200 municipios', '1 municipio'], a: 0, why: 'Cada municipio tiene su ayuntamiento.' }
  ], 'Pregunta');
};

/* 12 · Prehistoria y Edad Antigua */
S.linea = function (root) {
  ordena(root, [['Los primeros humanos viven de la caza y la recolección (Paleolítico)', 'hace más de 1 millón de años', 'En la Región, la Sima de las Palomas (Torre Pacheco) tiene restos de neandertales.'],
    ['Empiezan la agricultura y la ganadería (Neolítico)', 'hace unos 7000 años', 'Las personas se hacen sedentarias.'],
    ['Se trabajan los metales: cobre, bronce y hierro', 'hace unos 5000 años', 'En Totana está el yacimiento argárico de La Bastida.'],
    ['Los íberos viven en poblados', 'hace unos 2500 años', 'Como el santuario de La Encarnación (Caravaca) o El Cigarralejo (Mula).'],
    ['Los cartagineses fundan Qart Hadasht', '227 a. C.', 'La actual Cartagena.'],
    ['Los romanos la llaman Carthago Nova', '209 a. C.', 'Construyen el Teatro Romano.'],
    ['Fin del Imperio romano de Occidente', '476', 'Empieza la Edad Media.']], 'Pulsa los hechos del más antiguo al más reciente.');
};
})();
