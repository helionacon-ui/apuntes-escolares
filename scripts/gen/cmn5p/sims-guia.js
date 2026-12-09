/* Simuladores propios de Conocimiento del Medio (5.º de Primaria). Se registran en window.AE_SIMS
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

/* 10 · huella */
S.huella = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('km', 'Km en coche a la semana', 0, 300, 10, 80) + slider('bus', 'Km en bus o tren a la semana', 0, 200, 10, 20) + slider('carne', 'Comidas con carne roja a la semana', 0, 14, 1, 4) +
    slider('luz', 'Consumo eléctrico de casa (kWh/mes, por persona)', 50, 400, 10, 120) + slider('avion', 'Vuelos de ida y vuelta al año', 0, 6, 1, 1) + '</div><div class="out" data-out></div>';
  wire(root, function () { var km = V(root, 'km'), bus = V(root, 'bus'), ca = V(root, 'carne'), luz = V(root, 'luz'), av = V(root, 'avion');
    ['km', 'bus', 'carne', 'luz', 'avion'].forEach(function (k) { O(root, k, V(root, k)); });
    var c = [km * 52 * 0.17, bus * 52 * 0.05, ca * 52 * 3, luz * 12 * 0.15, av * 300], tot = c[0] + c[1] + c[2] + c[3] + c[4] + 1500, L = ['Coche', 'Transporte público', 'Carne roja', 'Electricidad', 'Aviones', 'Resto (base)'];
    c.push(1500); var col = [CSS.ac, CSS.c6, CSS.c4, CSS.c3, CSS.c5, CSS.mu];
    $(root, '[data-out]').innerHTML = '<div style="display:flex;height:24px;border-radius:8px;overflow:hidden;margin:8px 0">' + c.map(function (x, i) { return '<div title="' + L[i] + '" style="width:' + (x / tot * 100) + '%;background:' + col[i] + '"></div>'; }).join('') + '</div>' +
      L.map(function (l, i) { return chip(l + ': ' + E(c[i] / 1000, 2) + ' t', col[i]); }).join('') + '<br>Total estimado: <b>' + E(tot / 1000, 1) + ' t de CO₂ al año</b> ' + (tot < 4000 ? '(por debajo de la media española)' : tot < 6500 ? '(cerca de la media española)' : '(por encima de la media española)') +
      '<p class="muted">Estimación orientativa con factores medios (coche 0,17 kg/km, bus o tren 0,05 kg/km, comida con carne roja 3 kg, electricidad 0,15 kg/kWh, vuelo 300 kg) y una base de 1,5 t por servicios y bienes.</p>'; });
};

/* 12 · poderes */
S.poderes = function (root) {
  var P = ['Legislativo', 'Ejecutivo', 'Judicial'];
  quiz(root, [
    { q: 'El Congreso aprueba una nueva ley de educación.', o: P, a: 0, why: 'Hacer leyes.' },
    { q: 'Un tribunal juzga un caso de corrupción.', o: P, a: 2, why: 'Juzgar.' },
    { q: 'El Gobierno aprueba las becas del curso que viene.', o: P, a: 1, why: 'Gobernar y aplicar las leyes.' },
    { q: 'La Asamblea Regional vota una ley sobre el Mar Menor.', o: P, a: 0, why: 'Legislativo autonómico.' },
    { q: 'El presidente de la Comunidad Autónoma nombra a sus consejeros.', o: P, a: 1, why: 'Ejecutivo autonómico.' },
    { q: 'El Tribunal Constitucional revisa si una ley respeta la Constitución.', o: P, a: 2, why: 'Control jurídico (aunque no forma parte del poder judicial ordinario, juzga).' }], 'Noticia');
};

/* 3 · aparatos */
S.aparatos = function (root) {
  var A = ['digestivo', 'respiratorio', 'circulatorio', 'excretor'];
  quiz(root, [
    { q: 'Los nutrientes pasan del intestino a la sangre.', o: A, a: 0, why: 'Ocurre en el intestino delgado.' },
    { q: 'El aire llega a los alvéolos de los pulmones.', o: A, a: 1, why: 'Allí se intercambian los gases.' },
    { q: 'El corazón late más rápido al correr.', o: A, a: 2, why: 'Bombea más sangre con oxígeno a los músculos.' },
    { q: 'Los riñones filtran la sangre y forman orina.', o: A, a: 3, why: 'La orina se guarda en la vejiga.' },
    { q: 'La saliva empieza a deshacer el pan en la boca.', o: A, a: 0, why: 'La digestión empieza en la boca.' },
    { q: 'Expulsamos dióxido de carbono al soplar.', o: A, a: 1, why: 'Lo dejamos salir al espirar.' },
    { q: 'Las venas devuelven la sangre al corazón.', o: A, a: 2, why: 'Arterias salen, venas vuelven.' },
    { q: 'Sudamos en un día de mucho calor.', o: A, a: 3, why: 'El sudor elimina agua y sales.' }
  ], 'Situación');
};

/* 4 · plato saludable */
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

/* 5 · cadena alimentaria */
S.cadena = function (root) {
  var EC = [
    ['Mar Menor', ['algas y posidonia', 'caballito de mar', 'dorada', 'delfín']],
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

/* 6 · separar mezclas */
S.separa = function (root) {
  var M = ['filtrar', 'imantar', 'evaporar', 'decantar', 'tamizar'];
  quiz(root, [
    { q: 'Arena y agua.', o: M, a: 0, why: 'El filtro deja pasar el agua y retiene la arena.' },
    { q: 'Clips de hierro mezclados con serrín.', o: M, a: 1, why: 'El imán atrae el hierro.' },
    { q: 'Sal disuelta en agua de mar.', o: M, a: 2, why: 'Como en las salinas de San Pedro del Pinatar.' },
    { q: 'Aceite y agua.', o: M, a: 3, why: 'El aceite queda encima y se puede separar.' },
    { q: 'Piedras pequeñas y arena fina.', o: M, a: 4, why: 'El tamiz deja pasar lo fino.' },
    { q: 'Café molido y agua (al hacer café).', o: M, a: 0, why: 'El filtro de la cafetera retiene el café molido.' },
    { q: 'Harina con grumos.', o: M, a: 4, why: 'Se tamiza para hacer bizcochos.' }
  ], 'Mezcla');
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

/* 8 · bombillas */
S.bombillas = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('t', 'Conexión', ['en serie', 'en paralelo']) + slider('n', 'bombillas', 1, 4, 1, 2) + sel('f', 'Bombilla fundida', ['ninguna', 'la 1', 'la 2', 'la 3', 'la 4']) + sel('i', 'Interruptor', ['cerrado', 'abierto']) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var t = SV(root, 't'), n = V(root, 'n'), f = SV(root, 'f'), ab = SV(root, 'i') === 1; O(root, 'n', n); if (f > n) f = 0;
    var luz = [], k; for (k = 1; k <= n; k++) { var on = !ab && (t === 1 ? k !== f : f === 0); luz.push(on ? (t === 1 ? 1 : 1 / n) : 0); }
    var s = '', W = 60 + n * 80;
    s += '<rect x="10" y="60" width="20" height="40" fill="' + CSS.c2 + '" opacity=".5"/>' + T(20, 118, 'pila', CSS.mu, 11);
    if (t === 0) { s += '<path d="M20,60 V20 H' + (W - 10) + ' V140 H20 V100" fill="none" stroke="' + CSS.fg + '" stroke-width="2"/>';
      for (k = 0; k < n; k++) { var x = 70 + k * 80; s += bulb(x, 20, luz[k], k + 1 === f); } }
    else { s += '<path d="M20,60 V20 H' + (W - 10) + ' M20,100 V140 H' + (W - 10) + '" fill="none" stroke="' + CSS.fg + '" stroke-width="2"/>';
      for (k = 0; k < n; k++) { var x2 = 70 + k * 80; s += '<line x1="' + x2 + '" y1="20" x2="' + x2 + '" y2="140" stroke="' + CSS.fg + '" stroke-width="2"/>' + bulb(x2, 80, luz[k], k + 1 === f); } }
    s += ab ? '<line x1="' + (W - 40) + '" y1="140" x2="' + (W - 20) + '" y2="128" stroke="' + CSS.c4 + '" stroke-width="3"/>' : '<line x1="' + (W - 40) + '" y1="140" x2="' + (W - 20) + '" y2="140" stroke="' + CSS.c6 + '" stroke-width="3"/>';
    $(root, '[data-svg]').innerHTML = svgw(W + 10, 160, s);
    var enc = luz.filter(function (x) { return x > 0; }).length;
    $(root, '[data-out]').innerHTML = (ab ? 'Interruptor abierto: el circuito está cortado y <b>no pasa corriente</b>.' : enc === 0 ? 'No se enciende ninguna: ' + (t === 0 ? 'en serie, una bombilla fundida corta el único camino.' : '') : 'Se encienden <b>' + enc + ' de ' + n + '</b>. ' + (t === 0 ? (n > 1 ? 'En serie se reparten la energía: cada una luce menos (brillo ≈ 1/' + n + ').' : 'Con una sola, luce al máximo.') : 'En paralelo cada una tiene su camino y luce al máximo.')) +
      '<br><span class="muted">Modelo simplificado para comparar; en la realidad el brillo depende de cada bombilla y de la pila.</span>'; });
  function bulb(x, y, b, fund) { return '<circle cx="' + x + '" cy="' + y + '" r="14" fill="' + (b > 0 ? '#facc15' : 'none') + '" fill-opacity="' + (0.15 + 0.85 * b) + '" stroke="' + CSS.fg + '" stroke-width="2"/>' + (fund ? T(x, y + 5, '✗', CSS.c4, 16, 'middle', true) : ''); }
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

/* 11 · línea del tiempo */
S.linea = function (root) {
  ordena(root, [['Llegada de los musulmanes a la península', '711', 'Empieza al-Ándalus.'], ['Fundación de Murcia (Mursiya)', '825', 'Por orden del emir Abderramán II.'],
    ['Murcia se incorpora a Castilla', '1266', 'Con Alfonso X el Sabio.'], ['Conquista de Granada y llegada a América', '1492', 'Fin de la Edad Media.'],
    ['Llegan los Borbones', '1700', 'Felipe V.'], ['Constitución de Cádiz', '1812', 'La primera de España.'], ['Segunda República', '1931', ''],
    ['Constitución actual', '1978', 'Democracia.'], ['Estatuto de Autonomía de la Región de Murcia', '1982', '']], 'Pulsa los hechos del más antiguo al más reciente.');
};
})();
