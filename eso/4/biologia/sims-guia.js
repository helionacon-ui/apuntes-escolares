/* Simuladores propios de Biología, Geología y Ciencias Ambientales (4.º ESO). Se registran en window.AE_SIMS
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
S.huella = function (root) {
  var Q = [['tr', 'Transporte diario', ['A pie o bici', 'Autobús', 'Coche (15 km/día)', 'Coche (40 km/día)'], [0, 0.3, 1.1, 2.9]],
    ['di', 'Dieta', ['Vegetariana', 'Poca carne', 'Carne casi a diario', 'Mucha carne roja'], [1.4, 1.8, 2.5, 3.3]],
    ['en', 'Energía en casa', ['Renovable y ahorro', 'Normal', 'Mucho aire acondicionado'], [0.4, 1.2, 2]],
    ['vu', 'Vuelos al año', ['Ninguno', 'Uno corto', 'Varios largos'], [0, 0.3, 3]],
    ['co', 'Consumo (ropa, aparatos)', ['Segunda mano y reparar', 'Normal', 'Mucho y nuevo'], [0.5, 1.2, 2.2]]];
  root.innerHTML += '<div class="ctl">' + Q.map(function (q) { return sel(q[0], q[1], q[2], 1); }).join('') + '</div><div class="out" data-out></div>';
  wire(root, function () { var tot = 0, h = ''; Q.forEach(function (q) { var v = q[3][SV(root, q[0])]; tot += v; h += bar(q[1], v, 3.3, CSS.ac, E(v, 1) + ' t'); });
    $(root, '[data-out]').innerHTML = h + '<p><b>Total estimado: ' + E(tot, 1) + ' t de CO₂ al año.</b> ' + (tot < 3 ? 'Por debajo de la media española. ¡Bien!' : tot < 6 ? 'En torno a la media de un español (unas 5-6 t).' : 'Por encima de la media: revisa el apartado más alto.') + ' Para cumplir el Acuerdo de París, hacia 2050 deberíamos rondar 2 t por persona.</p><p class="muted">Cifras orientativas y redondeadas, solo para comparar hábitos.</p>'; });
};

/* 4 · datación */
S.datacion = function (root) {
  var ISO = [['Carbono-14 → nitrógeno-14', 5730, 'años'], ['Potasio-40 → argón-40', 1.25e9, 'años'], ['Uranio-238 → plomo-206', 4.47e9, 'años']];
  root.innerHTML += '<div class="ctl">' + sel('i', 'Isótopo', ISO.map(function (x) { return x[0]; })) + slider('p', '% de isótopo que queda', 1, 99, 1, 25) + '</div><div data-fig></div><div class="out" data-out></div>';
  wire(root, function () { var is = ISO[SV(root, 'i')], p = V(root, 'p') / 100, n = Math.log(1 / p) / Math.log(2), t = n * is[1]; O(root, 'p', V(root, 'p') + ' %');
    var P = Plot(420, 200, [0, 6], [0, 100], 30).axes().fn(function (k) { return 100 * Math.pow(.5, k); }, CSS.ac, 3).dot(n, 100 * p, CSS.c4);
    note(P, 5.9, 92, 'eje X: semividas transcurridas');
    $(root, '[data-fig]').innerHTML = P.svg('Curva de desintegración');
    var ts = t > 1e6 ? E(t / 1e6, 0) + ' millones de años' : E(t, 0) + ' años';
    $(root, '[data-out]').innerHTML = 'Semividas transcurridas: <b>' + E(n, 2) + '</b> · edad ≈ <b>' + ts + '</b>.<br>' + (SV(root, 'i') === 0 && t > 50000 ? '⚠ El carbono-14 no es fiable más allá de unos 50 000 años: queda demasiado poco.' : SV(root, 'i') > 0 && t < 1e5 ? '⚠ Con isótopos tan lentos, edades tan recientes no se miden bien.' : 'Fórmula: t = semivida × log₂(N₀/N).'); });
};

/* 5 · ondas */
S.ondas = function (root) {
  var C = [[0, 35, 'Corteza continental', 6, 3.5], [35, 670, 'Manto superior (litosfera y astenosfera)', 8.5, 4.6], [670, 2900, 'Manto inferior', 13, 7.2], [2900, 5150, 'Núcleo externo (líquido)', 9, 0], [5150, 6371, 'Núcleo interno (sólido)', 11, 3.5]];
  root.innerHTML += '<div class="ctl">' + slider('z', 'profundidad (km)', 0, 6370, 10, 100) + '</div><div data-fig></div><div class="out" data-out></div>';
  wire(root, function () { var z = V(root, 'z'), c = C.filter(function (x) { return z >= x[0] && z <= x[1]; })[0]; O(root, 'z', E(z));
    var vp = c[3] + (c[4] ? 0 : 0), s = '';
    C.forEach(function (x, i) { var r = 130 * (6371 - x[0]) / 6371; s += '<circle cx="140" cy="140" r="' + r + '" fill="' + [CSS.c3, CSS.c3, CSS.c2, CSS.c4, CSS.c5][i] + '" fill-opacity="' + (.12 + i * .06) + '" stroke="' + CSS.mu + '"/>'; });
    s += '<circle cx="140" cy="' + (10 + 130 * z / 6371) + '" r="5" fill="' + CSS.c4 + '"/>';
    $(root, '[data-fig]').innerHTML = svgw(280, 280, s);
    $(root, '[data-out]').innerHTML = '<b>' + c[2] + '</b><br>' + bar('Ondas P', c[3], 14, CSS.ac, '≈ ' + E(c[3], 1) + ' km/s') + bar('Ondas S', c[4], 14, CSS.c4, c[4] ? '≈ ' + E(c[4], 1) + ' km/s' : 'no pasan') + (c[4] ? '' : '<p>Las ondas S <b>no atraviesan líquidos</b>: por eso sabemos que el núcleo externo es líquido. Las P se frenan bruscamente al entrar en él (Gutenberg).</p>') + '<p class="muted">Velocidades aproximadas en la parte media de cada capa.</p>'; });
};

/* 6 · placas */
S.placas = function (root) {
  var B = [['Divergente', 'Se crea litosfera oceánica: dorsal, rift, volcanes de lava fluida, terremotos superficiales.', 'Dorsal mesoatlántica (Islandia); rift de África oriental.', 1],
    ['Convergente: oceánica bajo continental', 'Subducción: fosa, cordillera con volcanes explosivos, terremotos profundos.', 'Andes y fosa de Perú-Chile.', -1],
    ['Convergente: oceánica bajo oceánica', 'Subducción: fosa y arco de islas volcánicas.', 'Japón, Marianas.', -1],
    ['Convergente: colisión continental', 'Ninguna subduce del todo: gran cordillera sin apenas volcanes.', 'Himalaya; en menor escala, las Béticas.', -1],
    ['Transformante', 'Se deslizan: ni se crea ni se destruye litosfera; terremotos fuertes.', 'Falla de San Andrés (California).', 0]];
  root.innerHTML += '<div class="ctl">' + sel('b', 'Borde', B.map(function (x) { return x[0]; })) + slider('v', 'velocidad (cm/año)', 0.5, 10, 0.5, 2.5) + slider('t', 'tiempo (millones de años)', 1, 200, 1, 50) + '</div><div class="out" data-out></div>';
  wire(root, function () { var b = B[SV(root, 'b')], v = V(root, 'v'), t = V(root, 't'); O(root, 'v', E(v, 1)); O(root, 't', t);
    var d = v * t * 1e6 / 1e5;
    $(root, '[data-out]').innerHTML = '<b>' + b[0] + '</b><br>' + b[1] + '<br><b>Ejemplo:</b> ' + b[2] + '<br>' + (b[3] === 0 ? 'Desplazamiento lateral' : b[3] > 0 ? 'Separación' : 'Acercamiento') + ' en ' + t + ' Ma: <b>' + E(d, 0) + ' km</b> (v × t = ' + E(v, 1) + ' cm/año × ' + t + ' × 10⁶ años).'; });
};

/* 7 · clave de rocas */
S.rocas = function (root) {
  var K = { q: '¿Se ven cristales entrelazados o bandas por presión?', o: [['Cristales visibles e iguales en todas direcciones', { q: '¿Los cristales son grandes?', o: [['Sí, de cuarzo, feldespato y mica', 'Granito: magmática plutónica (enfriamiento lento en profundidad).'], ['No, casi no se ven; roca oscura y densa', 'Basalto: magmática volcánica (enfriamiento rápido). Como en el Campo de Cartagena.']] }],
    ['Bandas o láminas por presión', { q: '¿Cómo es?', o: [['Se separa en láminas finas y planas', 'Pizarra: metamórfica de bajo grado, procede de arcillas.'], ['Bandas claras y oscuras alternas', 'Gneis: metamórfica de alto grado.'], ['Cristales de calcita, hace efervescencia con ácido', 'Mármol: metamórfica, procede de la caliza.']] }],
    ['Granos o capas sedimentarias, a veces con fósiles', { q: '¿Hace efervescencia con ácido clorhídrico diluido?', o: [['Sí', 'Caliza: sedimentaria de carbonato cálcico, a veces con fósiles.'], ['No; granos de arena unidos', 'Arenisca: sedimentaria detrítica.'], ['No; cantos redondeados unidos', 'Conglomerado: sedimentaria detrítica de cantos rodados.']] }]] };
  var cur;
  root.innerHTML += '<div data-q></div><div class="out" data-out></div>' + btn('Empezar de nuevo', 'data-r');
  function draw(n) { cur = n;
    if (typeof n === 'string') { $(root, '[data-q]').innerHTML = ''; $(root, '[data-out]').innerHTML = '✓ <b>' + n + '</b>'; return; }
    $(root, '[data-out]').innerHTML = ''; $(root, '[data-q]').innerHTML = '<p><b>' + n.q + '</b></p>' + n.o.map(function (o, i) { return btn(esc(o[0]), 'data-o="' + i + '"'); }).join('');
    $$(root, '[data-o]').forEach(function (b) { b.addEventListener('click', function () { draw(cur.o[+b.getAttribute('data-o')][1]); }); }); }
  $(root, '[data-r]').addEventListener('click', function () { draw(K); }); draw(K);
};

/* 8 · riesgo */
S.riesgo = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('p', 'peligrosidad', 1, 10, 1, 7) + slider('e', 'exposición (población y bienes)', 1, 10, 1, 8) + slider('v', 'vulnerabilidad', 1, 10, 1, 6) + '</div><div><label><input type="checkbox" data-m="0"> Norma sismorresistente</label> <label><input type="checkbox" data-m="1"> No edificar en zonas inundables</label> <label><input type="checkbox" data-m="2"> Plan de emergencia y simulacros</label></div><div class="out" data-out></div>';
  function calc() { var p = V(root, 'p'), e = V(root, 'e'), v = V(root, 'v'); O(root, 'p', p); O(root, 'e', e); O(root, 'v', v);
    var m = $$(root, '[data-m]').map(function (c) { return c.checked; }); var ve = v * (m[0] ? .5 : 1) * (m[2] ? .8 : 1), ee = e * (m[1] ? .6 : 1), r = p * ee * ve / 10;
    $(root, '[data-out]').innerHTML = bar('Riesgo', r, 100, r > 40 ? CSS.c5 : r > 15 ? CSS.c4 : CSS.c6, E(r, 0) + ' / 100') + 'Riesgo = P × E × V. La <b>peligrosidad</b> no se puede cambiar (no evitamos terremotos ni DANAs), pero sí la <b>exposición</b> (ordenación del territorio) y la <b>vulnerabilidad</b> (construcción y preparación).'; }
  $$(root, '[data-m]').forEach(function (c) { c.addEventListener('change', calc); }); wire(root, calc);
};

/* 9 · nutrición comparada */
S.nutricion = function (root) {
  fichas(root, 'Animal', [
    ['Lombriz de tierra', { r: 'cutánea (piel húmeda)', c: 'cerrada, con «corazones» laterales', e: 'metanefridios; amoniaco y urea' }],
    ['Saltamontes', { r: 'traqueal', c: 'abierta (hemolinfa)', e: 'túbulos de Malpighi; ácido úrico' }],
    ['Pulpo', { r: 'branquial', c: 'cerrada (excepción entre moluscos)', e: 'nefridios; amoniaco' }],
    ['Dorada', { r: 'branquial a contracorriente', c: 'cerrada, simple (corazón de 2 cavidades)', e: 'riñones y branquias; amoniaco' }],
    ['Rana', { r: 'pulmonar y cutánea (branquial en el renacuajo)', c: 'doble e incompleta (3 cavidades)', e: 'riñones; urea en el adulto' }],
    ['Flamenco', { r: 'pulmonar con sacos aéreos, flujo unidireccional', c: 'doble y completa (4 cavidades)', e: 'riñones; ácido úrico' }],
    ['Ser humano', { r: 'pulmonar con alveolos', c: 'doble y completa (4 cavidades)', e: 'riñones con nefronas; urea' }]], [['r', 'Respiración'], ['c', 'Circulación'], ['e', 'Excreción']]);
  quizAbajo(root, [
    { q: '¿Qué grupo excreta ácido úrico para ahorrar agua?', o: ['Aves e insectos', 'Peces óseos', 'Mamíferos'], a: 0, why: 'Poco soluble, casi sin agua.' },
    { q: '¿Qué animal tiene circulación abierta?', o: ['Saltamontes', 'Pulpo', 'Rana'], a: 0, why: 'Artrópodo.' }], 'Comprueba');
};

/* 10 · reflejos */
S.reflejo = function (root) {
  var t0 = 0, st = 0, tiempos = [], to;
  root.innerHTML += '<div data-z style="height:110px;border-radius:12px;display:flex;align-items:center;justify-content:center;font-weight:700;cursor:pointer;user-select:none;background:' + CSS.mu + '33">Pulsa aquí para empezar</div><div class="out" data-out></div>';
  var z = $(root, '[data-z]');
  z.addEventListener('click', function () {
    if (st === 0) { st = 1; z.textContent = 'Espera al verde…'; z.style.background = '#ef444455'; to = setTimeout(function () { st = 2; t0 = performance.now(); z.textContent = '¡YA!'; z.style.background = '#22c55e99'; }, 1200 + Math.random() * 2500); }
    else if (st === 1) { clearTimeout(to); st = 0; z.textContent = 'Demasiado pronto. Pulsa para repetir'; z.style.background = '#8883'; }
    else { var t = performance.now() - t0; tiempos.push(t); st = 0; z.textContent = Math.round(t) + ' ms · pulsa para repetir'; z.style.background = '#8883';
      var m = tiempos.reduce(function (a, b) { return a + b; }, 0) / tiempos.length;
      $(root, '[data-out]').innerHTML = 'Intentos: ' + tiempos.length + ' · media: <b>' + Math.round(m) + ' ms</b>.<br>Tu respuesta no es un reflejo: el estímulo va del ojo al encéfalo, se decide y la orden baja hasta el dedo (más de 1 m de recorrido nervioso y varias sinapsis). Un reflejo medular, como el rotuliano, tarda unos 30-50 ms. El tiempo típico de reacción a un estímulo visual es de unos 200-250 ms.'; } });
};

/* 12 · bacterias */
S.bacterias = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('d', 'tiempo de duplicación (min)', 10, 120, 5, 20) + slider('h', 'horas', 1, 12, 1, 4) + '</div><div data-fig></div><div class="out" data-out></div>';
  wire(root, function () { var d = V(root, 'd'), h = V(root, 'h'); O(root, 'd', d); O(root, 'h', h);
    var n = h * 60 / d, N = Math.pow(2, n), lim = 1e9, Nr = Math.min(N, lim);
    var P = Plot(420, 210, [0, h], [0, 9], 30).axes().fn(function (t) { return Math.min(Math.log10(Math.pow(2, t * 60 / d)), 9); }, CSS.c5, 3);
    note(P, h, 8.5, 'log₁₀ (bacterias)');
    $(root, '[data-fig]').innerHTML = P.svg('Crecimiento bacteriano en escala logarítmica');
    $(root, '[data-out]').innerHTML = 'Divisiones: <b>' + E(n, 1) + '</b> · bacterias a partir de una: <b>' + (N > 1e6 ? '≈ ' + E(Nr / Math.pow(10, Math.floor(Math.log10(Nr))), 1) + ' · 10<sup>' + Math.floor(Math.log10(Nr)) + '</sup>' : E(N, 0)) + '</b>' + (N > lim ? ' (en la realidad se frena antes: se agotan los nutrientes)' : '') + '.<br>Por eso hay que refrigerar los alimentos: el frío alarga mucho el tiempo de duplicación.'; });
};
/* 11 · fotosíntesis */
S.fotosintesis = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('l', 'Luz (% del máximo)', 0, 100, 1, 40) + slider('c', 'CO₂ (ppm)', 100, 1200, 10, 420) + slider('t', 'Temperatura (°C)', 0, 50, 1, 25) + '</div><div data-fig></div><div class="out" data-out></div>';
  wire(root, function () { var L = V(root, 'l'), C = V(root, 'c'), T = V(root, 't'); O(root, 'l', L); O(root, 'c', C); O(root, 't', T);
    var fT = Math.max(0, Math.exp(-Math.pow((T - 27) / 11, 2)));
    var techo = function (c) { return 100 * c / (c + 500) * 1.8 * fT; };
    var vel = function (l, c) { return Math.min(l * 1.2, techo(c)); };
    var P = Plot(440, 210, [0, 100], [0, 110], 30).axes();
    P.fn(function (l) { return vel(l, C); }, CSS.ac, 3).fn(function (l) { return vel(l, Math.min(1200, C * 2)); }, CSS.mu, 1.5, true).dot(L, vel(L, C), CSS.c4);
    note(P, 99, 4, 'discontinua: doble de CO₂');
    $(root, '[data-fig]').innerHTML = P.svg('Velocidad de la fotosíntesis frente a la intensidad de la luz');
    var v = vel(L, C), lim = L * 1.2 < techo(C) ? 'la <b>luz</b>' : (fT < 0.6 ? 'la <b>temperatura</b>' : 'el <b>CO₂</b>');
    $(root, '[data-out]').innerHTML = 'Velocidad: <b>' + f1(v) + '</b> (unidades relativas). Factor limitante ahora: ' + lim + '.' + (T > 40 ? ' Con tanto calor las enzimas, como la RuBisCO, empiezan a desnaturalizarse y la planta cierra los estomas.' : '') + (C < 200 ? ' Con tan poco CO₂ aumenta la fotorrespiración.' : ''); });
};

/* 1 · ósmosis */
S.osmosis = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('c', 'NaCl del medio (%)', 0, 5, 0.1, 0.9) + '</div><div data-fig></div><div class="out" data-out></div>';
  wire(root, function () { var c = V(root, 'c'); O(root, 'c', f1(c));
    var t = c < 0.8 ? 'hipo' : (c > 1.0 ? 'hiper' : 'iso');
    var rA = t === 'hipo' ? Math.min(56, 40 + (0.9 - c) * 22) : (t === 'hiper' ? Math.max(26, 40 - (c - 0.9) * 4) : 40);
    var est = t === 'hipo' && c < 0.3;
    var s = '<svg viewBox="0 0 440 150" role="img" aria-label="Glóbulo rojo y célula vegetal en el medio elegido">';
    s += '<rect x="0" y="0" width="440" height="150" rx="10" fill="' + CSS.c6 + '" fill-opacity="' + (0.04 + c * 0.05) + '"/>';
    if (est) s += '<text x="110" y="80" text-anchor="middle" font-size="16" font-weight="700" fill="' + CSS.c4 + '">¡hemólisis!</text>' + [0, 1, 2, 3, 4, 5].map(function (k) { var a = k * 1.05; return '<path d="M' + (110 + 50 * Math.cos(a)) + ',' + (75 + 50 * Math.sin(a)) + ' l' + (8 * Math.cos(a)) + ',' + (8 * Math.sin(a)) + '" stroke="' + CSS.c4 + '" stroke-width="3"/>'; }).join('');
    else s += '<ellipse cx="110" cy="75" rx="' + rA + '" ry="' + (rA * (t === 'hiper' ? 0.8 : 0.62)) + '" fill="' + CSS.c4 + '" fill-opacity=".55" stroke="' + CSS.c4 + '" stroke-width="2"' + (t === 'hiper' ? ' stroke-dasharray="4 3"' : '') + '/>';
    s += '<text x="110" y="140" text-anchor="middle" font-size="12" font-weight="700" fill="' + CSS.fg + '">glóbulo rojo</text>';
    var m = t === 'hiper' ? Math.min(26, 6 + (c - 0.9) * 6) : 4;
    s += '<rect x="250" y="20" width="140" height="100" rx="6" fill="none" stroke="' + CSS.c6 + '" stroke-width="4"/>';
    s += '<rect x="' + (254 + m) + '" y="' + (24 + m) + '" width="' + (132 - 2 * m) + '" height="' + (92 - 2 * m) + '" rx="10" fill="' + CSS.c6 + '" fill-opacity=".35"/>';
    s += '<text x="320" y="140" text-anchor="middle" font-size="12" font-weight="700" fill="' + CSS.fg + '">célula vegetal</text></svg>';
    $(root, '[data-fig]').innerHTML = s;
    var msg = t === 'iso' ? '<b>Medio isotónico.</b> Entra y sale la misma cantidad de agua: las células no cambian. Por eso el suero fisiológico tiene un 0,9 % de NaCl.'
      : t === 'hipo' ? '<b>Medio hipotónico.</b> Hay menos soluto fuera: el agua <b>entra</b> por ósmosis. El glóbulo rojo se hincha' + (est ? ' y estalla (hemólisis)' : ' y puede llegar a estallar') + '; la célula vegetal queda <b>turgente</b>, porque la pared resiste.'
      : '<b>Medio hipertónico.</b> Hay más soluto fuera: el agua <b>sale</b>. El glóbulo rojo se arruga (<b>crenación</b>) y en la célula vegetal la membrana se separa de la pared (<b>plasmólisis</b>). Así se conservan los alimentos en salazón.';
    $(root, '[data-out]').innerHTML = msg; });
};

/* 4 · complementaria */
S.complementaria = function (root) {
  root.innerHTML += '<div class="ctl"><label>Cadena 5′→3′ <input data-k="sq" value="ATGCCGTTAGCA" style="width:16em;font-family:monospace" maxlength="40"></label></div><div class="out" data-out></div>';
  var C = { A: 'T', T: 'A', G: 'C', C: 'G' }, R = { A: 'U', T: 'A', G: 'C', C: 'G' };
  wire(root, function () { var raw = $(root, '[data-k="sq"]').value.toUpperCase().replace(/[^ATGCU]/g, '');
    if (raw.indexOf('U') >= 0) { $(root, '[data-out]').innerHTML = '✗ Has escrito U: eso es ARN. Para el ADN usa A, T, G y C.'; return; }
    if (!raw) { $(root, '[data-out]').innerHTML = 'Escribe una secuencia con A, T, G y C.'; return; }
    var comp = raw.split('').map(function (b) { return C[b]; }).join('');
    var arn = raw.split('').map(function (b) { return R[b]; }).join('');
    var gc = raw.split('').filter(function (b) { return b === 'G' || b === 'C'; }).length / raw.length * 100;
    var n = { A: 0, T: 0, G: 0, C: 0 }; (raw + comp).split('').forEach(function (b) { n[b]++; });
    var tot = 2 * raw.length;
    $(root, '[data-out]').innerHTML = '<div style="font-family:monospace;font-size:1.05em;line-height:1.7">5′-' + raw + '-3′ <span class="muted">(tu cadena)</span><br>3′-' + comp + '-5′ <span class="muted">(complementaria)</span></div>' +
      'Complementaria escrita 5′→3′: <b style="font-family:monospace">5′-' + comp.split('').reverse().join('') + '-3′</b><br>' +
      'ARN que se obtendría usando tu cadena como molde: <b style="font-family:monospace">5′-' + arn.split('').reverse().join('') + '-3′</b><br>' +
      'G + C: <b>' + f1(gc) + ' %</b> ' + (gc > 55 ? '(cuesta más separar las cadenas)' : '') + '<br>' +
      'En el ADN doble: A ' + f1(n.A / tot * 100) + ' % = T ' + f1(n.T / tot * 100) + ' % · G ' + f1(n.G / tot * 100) + ' % = C ' + f1(n.C / tot * 100) + ' % → se cumple la regla de Chargaff.'; });
};

/* 6 · ciclo: cromosomas y ADN */
S.ciclo = function (root) {
  var MIT = [['G1', 4, 1, 2], ['S (replicando)', 4, '1→2', '2→4'], ['G2', 4, 2, 4], ['Profase', 4, 2, 4], ['Metafase', 4, 2, 4], ['Anafase (en toda la célula)', 8, 1, 4], ['Telofase: cada célula hija', 4, 1, 2]];
  var MEI = [['G1', 4, 1, 2], ['G2', 4, 2, 4], ['Profase I (bivalentes, sobrecruzamiento)', 4, 2, 4], ['Metafase I', 4, 2, 4], ['Anafase I (se separan homólogos)', 4, 2, 4], ['Tras la meiosis I: cada célula', 2, 2, 2], ['Metafase II', 2, 2, 2], ['Anafase II (en cada célula)', 4, 1, 2], ['Gameto', 2, 1, 1]];
  root.innerHTML += '<div class="ctl">' + sel('d', 'División', ['Mitosis', 'Meiosis']) + slider('f', 'Fase', 0, 8, 1, 0) + '</div><div data-fig></div><div class="out" data-out></div>';
  wire(root, function () { var L = SV(root, 'd') ? MEI : MIT, f = Math.min(V(root, 'f'), L.length - 1), it = L[f]; O(root, 'f', f + 1 + '/' + L.length);
    var n = it[1], cr = it[2], s = '<svg viewBox="0 0 440 90" role="img" aria-label="Cromosomas en esta fase">', cols = [CSS.ac, CSS.ac, CSS.c4, CSS.c4, CSS.ac, CSS.ac, CSS.c4, CSS.c4];
    for (var i = 0; i < n; i++) { var x = 30 + i * 50, c = cols[i % cols.length], two = cr === 2 || cr === '1→2';
      s += '<rect x="' + x + '" y="15" width="9" height="56" rx="4" fill="' + c + '"/>' + (two ? '<rect x="' + (x + 11) + '" y="15" width="9" height="56" rx="4" fill="' + c + '" fill-opacity=".7"/><circle cx="' + (x + 10) + '" cy="43" r="5" fill="' + CSS.fg + '"/>' : '<circle cx="' + (x + 4.5) + '" cy="43" r="4" fill="' + CSS.fg + '"/>'); }
    $(root, '[data-fig]').innerHTML = s + '</svg>';
    $(root, '[data-out]').innerHTML = '<b>' + it[0] + '</b><br>Cromosomas: <b>' + n + '</b> · cromátidas por cromosoma: <b>' + cr + '</b> · ADN: <b>' + it[3] + 'c</b><br><span class="muted">Célula con 2n = 4 (dos parejas de homólogos: azul y naranja). «c» es la cantidad de ADN de un juego haploide de cromosomas de una cromátida.</span>'; });
};

/* 10 · Punnett */
S.punnett = function (root) {
  var TIPOS = ['Autosómica recesiva (p. ej., fenilcetonuria)', 'Autosómica dominante (p. ej., acondroplasia)', 'Ligada al X recesiva (p. ej., hemofilia, daltonismo)'];
  var GA = ['AA', 'Aa', 'aa'], GX = [['XᴬXᴬ', ['Xᴬ', 'Xᴬ']], ['XᴬXᵃ', ['Xᴬ', 'Xᵃ']], ['XᵃXᵃ', ['Xᵃ', 'Xᵃ']]], GY = [['XᴬY', ['Xᴬ', 'Y']], ['XᵃY', ['Xᵃ', 'Y']]];
  root.innerHTML += '<div class="ctl">' + sel('t', 'Herencia', TIPOS) + '<span data-g></span></div><div data-fig></div><div class="out" data-out></div>';
  function genSel() { var t = SV(root, 't');
    $(root, '[data-g]').innerHTML = t < 2 ? sel('m', 'Madre', GA, 1) + sel('p', 'Padre', GA, 1) : sel('m', 'Madre', GX.map(function (x) { return x[0]; }), 1) + sel('p', 'Padre', GY.map(function (x) { return x[0]; }), 0);
    $$(root, '[data-g] select').forEach(function (s) { s.addEventListener('input', calc); }); }
  function calc() { var t = SV(root, 't'), gm, gp;
    if (t < 2) { gm = GA[SV(root, 'm')].split(''); gp = GA[SV(root, 'p')].split(''); } else { gm = GX[SV(root, 'm')][1]; gp = GY[SV(root, 'p')][1]; }
    var cel = [], s = '<svg viewBox="0 0 300 200" role="img" aria-label="Cuadro de Punnett">';
    gm.forEach(function (a, j) { s += '<text x="' + (130 + j * 70) + '" y="30" text-anchor="middle" font-size="15" font-weight="700" fill="' + CSS.c5 + '">' + a + '</text>'; });
    gp.forEach(function (b, i) { s += '<text x="60" y="' + (75 + i * 70) + '" text-anchor="middle" font-size="15" font-weight="700" fill="' + CSS.ac + '">' + b + '</text>';
      gm.forEach(function (a, j) { var g, enf;
        if (t < 2) { g = [a, b].sort().join(''); enf = t === 0 ? g === 'aa' : g !== 'aa'; }
        else { g = b === 'Y' ? a + 'Y' : [a, b].sort().join(''); enf = b === 'Y' ? a === 'Xᵃ' : g === 'XᵃXᵃ'; }
        cel.push([g, enf, b === 'Y']);
        s += '<rect x="' + (95 + j * 70) + '" y="' + (40 + i * 70) + '" width="70" height="70" fill="' + (enf ? CSS.c4 : CSS.c6) + '" fill-opacity=".16" stroke="' + CSS.mu + '"/><text x="' + (130 + j * 70) + '" y="' + (81 + i * 70) + '" text-anchor="middle" font-size="16" font-weight="700" fill="' + (enf ? CSS.c4 : CSS.c6) + '">' + g + '</text>'; }); });
    $(root, '[data-fig]').innerHTML = s + '</svg>';
    var cnt = {}; cel.forEach(function (c) { cnt[c[0]] = (cnt[c[0]] || 0) + 1; });
    var gen = Object.keys(cnt).map(function (k) { return k + ': ' + cnt[k] + '/4'; }).join(' · '), ne = cel.filter(function (c) { return c[1]; }).length;
    var extra = '';
    if (t === 2) { var v = cel.filter(function (c) { return c[2]; }), m = cel.filter(function (c) { return !c[2]; });
      extra = '<br>Hijos varones afectados: <b>' + v.filter(function (c) { return c[1]; }).length + '/' + v.length + '</b> · hijas afectadas: <b>' + m.filter(function (c) { return c[1]; }).length + '/' + m.length + '</b> · hijas portadoras: <b>' + m.filter(function (c) { return c[0] === 'XᴬXᵃ'; }).length + '/' + m.length + '</b>'; }
    $(root, '[data-out]').innerHTML = 'Genotipos: <b>' + gen + '</b><br>Probabilidad de hijo/a afectado/a: <b>' + ne + '/4</b> (' + ne * 25 + ' %)' + extra; }
  $(root, '[data-k="t"]').addEventListener('input', function () { genSel(); calc(); });
  genSel(); calc();
};

/* 11 · PCR */
S.pcr = function (root) {
  var PASOS = [['Desnaturalización', 95, 'el calor rompe los puentes de hidrógeno y separa las dos cadenas'], ['Hibridación', 55, 'los cebadores se unen a sus secuencias complementarias'], ['Extensión', 72, 'la Taq polimerasa alarga desde los cebadores en sentido 5′→3′']];
  root.innerHTML += '<div class="ctl">' + slider('n', 'Ciclos', 0, 35, 1, 10) + slider('i', 'Moléculas iniciales', 1, 100, 1, 1) + '</div><div class="out" data-out></div><div data-q></div><div class="out" data-r></div>';
  wire(root, function () { var n = V(root, 'n'), i = V(root, 'i'); O(root, 'n', n); O(root, 'i', i);
    var c = i * Math.pow(2, n), txtc = c >= 1e6 ? f1(c / 1e6) + ' millones' : c.toLocaleString('es-ES');
    $(root, '[data-out]').innerHTML = 'Tras <b>' + n + '</b> ciclos: ' + i + ' × 2<sup>' + n + '</sup> = <b>' + txtc + '</b> moléculas (eficacia ideal del 100 %).<br><span class="muted">Cada ciclo dura unos pocos minutos: 30 ciclos caben en una o dos horas.</span>'; });
  var k = 0;
  function preg() { var p = PASOS[k % 3], ops = [95, 55, 72, 37];
    $(root, '[data-q]').innerHTML = '<p><b>Paso ' + (k % 3 + 1) + ' · ' + p[0] + '.</b> ¿A qué temperatura pones el termociclador?</p>' + ops.map(function (t) { return btn(t + ' °C', 'data-t="' + t + '"'); }).join('');
    $$(root, '[data-t]').forEach(function (b) { b.addEventListener('click', function () { var t = +b.getAttribute('data-t');
      $(root, '[data-r]').innerHTML = t === p[1] ? '✓ <b>Bien:</b> ' + p[2] + '.' : '✗ No. ' + (t === 37 ? 'A 37 °C trabajan las enzimas humanas, pero la PCR usa ciclos de temperaturas más altas.' : 'Esa temperatura corresponde a otro paso.') + ' En la ' + p[0].toLowerCase() + ' se usan unos ' + p[1] + ' °C: ' + p[2] + '.';
      if (t === p[1]) { k++; setTimeout(preg, 900); } }); }); }
  preg();
};

/* · selección natural */
S.seleccion = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('f', 'Color de los troncos', ['claros (sin contaminación)', 'oscuros (con hollín)']) + slider('p', 'escarabajos oscuros al inicio (%)', 1, 99, 1, 5) + slider('s', 'presión de los pájaros (%)', 0, 60, 5, 30) + slider('g', 'generaciones', 1, 40, 1, 20) + '</div><div data-fig></div><div class="out" data-out></div>';
  wire(root, function () { var f = SV(root, 'f'), p0 = V(root, 'p') / 100, s = V(root, 's') / 100, g = V(root, 'g'); O(root, 'p', V(root, 'p')); O(root, 's', V(root, 's')); O(root, 'g', g);
    var wd = f === 1 ? 1 : 1 - s, wc = f === 1 ? 1 - s : 1;
    var ps = [p0]; for (var i = 0; i < 40; i++) { var p = ps[i]; ps.push(p * wd / (p * wd + (1 - p) * wc)); }
    var P = Plot(420, 210, [0, 40], [0, 100], 30).axes().fn(function (t) { var k = Math.min(39, Math.floor(t)), r = t - k; return 100 * (ps[k] + (ps[k + 1] - ps[k]) * r); }, CSS.c4, 3).dot(g, 100 * ps[g], CSS.ac);
    note(P, 40, 94, '% de escarabajos oscuros');
    $(root, '[data-fig]').innerHTML = P.svg('Porcentaje de escarabajos oscuros a lo largo de las generaciones');
    var pf = 100 * ps[g];
    $(root, '[data-out]').innerHTML = 'Tras <b>' + g + '</b> generaciones, oscuros: <b>' + f1(pf) + ' %</b> · claros: <b>' + f1(100 - pf) + ' %</b>.<br>' +
      (s === 0 ? 'Sin depredadores no hay selección: las proporciones no cambian.' : (f === 1 ? 'Sobre troncos oscuros los escarabajos claros se ven más y los pájaros se los comen: sobreviven y se reproducen más los oscuros.' : 'Sobre troncos claros los oscuros destacan y son cazados: la variante clara se mantiene.')) +
      ' Ningún escarabajo cambia de color: lo que cambia es la proporción de cada variante en la población.'; });
};

})();
