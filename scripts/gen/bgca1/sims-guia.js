/* Simuladores propios de Biología, Geología y Ciencias Ambientales (1.º Bach). Se registran en window.AE_SIMS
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
})();
