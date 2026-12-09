/* Simuladores propios de Biología, Geología y Ciencias Ambientales (3.º ESO). Se registran en window.AE_SIMS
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
/* 11 · fotosíntesis */

/* 1 · ósmosis */

/* 4 · complementaria */

/* 6 · ciclo: cromosomas y ADN */

/* 10 · Punnett */

/* 11 · PCR */

/* · selección natural */

/* 2 · niveles de organización */
S.niveles = function (root) {
  fichas(root, 'Nivel', [
    ['Átomo y molécula', { e: 'carbono, oxígeno; agua, glucosa, ADN', t: '≈ 0,1-10 nm', f: 'forman toda la materia, viva o no' }],
    ['Orgánulo', { e: 'mitocondria, ribosoma, núcleo', t: '≈ 0,02-10 µm', f: 'tareas dentro de la célula' }],
    ['Célula', { e: 'neurona, glóbulo rojo, célula muscular', t: '≈ 7 µm (glóbulo rojo) a 1 m de largo (neurona)', f: 'unidad básica de la vida' }],
    ['Tejido', { e: 'epitelial, conectivo, muscular, nervioso', t: 'variable', f: 'células parecidas con una misma función' }],
    ['Órgano', { e: 'corazón, estómago, piel, encéfalo', t: 'cm a casi 2 m² (la piel)', f: 'varios tejidos que cooperan' }],
    ['Aparato o sistema', { e: 'digestivo, circulatorio, nervioso', t: 'todo el cuerpo', f: 'órganos coordinados para una función' }],
    ['Organismo', { e: 'tú', t: '≈ 3 · 10¹³ células', f: 'nutrición, relación y reproducción' }]], [['e', 'Ejemplos'], ['t', 'Tamaño'], ['f', 'Qué hace']]);
  quizAbajo(root, [
    { q: 'El tejido muscular cardíaco es un nivel de…', o: ['tejido', 'órgano', 'aparato'], a: 0, why: 'Células iguales con una función.' },
    { q: 'La piel es…', o: ['un órgano', 'un tejido', 'una célula'], a: 0, why: 'Tiene epitelio, conectivo, nervios y vasos.' }], 'Comprueba');
};

/* 3 · energía de los alimentos */
S.dieta = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('h', 'hidratos (g)', 0, 150, 1, 60) + slider('p', 'proteínas (g)', 0, 80, 1, 20) + slider('g', 'grasas (g)', 0, 80, 1, 15) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var h = V(root, 'h'), p = V(root, 'p'), g = V(root, 'g'); O(root, 'h', h); O(root, 'p', p); O(root, 'g', g);
    var kh = 4 * h, kp = 4 * p, kg = 9 * g, K = kh + kp + kg || 1, s = '', x = 10, W = 400;
    [[kh, CSS.ac, 'hidratos'], [kp, CSS.c3, 'proteínas'], [kg, CSS.c2, 'grasas']].forEach(function (z) { var w = (W - 20) * z[0] / K; s += '<rect x="' + x + '" y="10" width="' + w + '" height="34" fill="' + z[1] + '" opacity=".5"/>' + (w > 50 ? T(x + w / 2, 32, Math.round(100 * z[0] / K) + ' %', CSS.fg, 12) : ''); x += w; });
    $(root, '[data-svg]').innerHTML = svgw(W, 54, s);
    var ph = 100 * kh / K, pp = 100 * kp / K, pg = 100 * kg / K, li = [];
    li.push((ph >= 45 && ph <= 60 ? '✓' : '·') + ' Hidratos: ' + E(ph, 0) + ' % (recomendado 45-60 %)');
    li.push((pp >= 10 && pp <= 15 ? '✓' : '·') + ' Proteínas: ' + E(pp, 0) + ' % (10-15 %)');
    li.push((pg >= 20 && pg <= 35 ? '✓' : '·') + ' Grasas: ' + E(pg, 0) + ' % (20-35 %)');
    $(root, '[data-out]').innerHTML = 'Energía: ' + h + '·4 + ' + p + '·4 + ' + g + '·9 = <b>' + E(kh + kp + kg, 0) + ' kcal</b><br>' + li.join('<br>') + '<br><span class="muted">Los porcentajes recomendados se refieren a la dieta del día entero, no a cada alimento.</span>'; });
};

/* 4 · viaje de un bocadillo */
S.digestion = function (root) {
  fichas(root, 'Órgano', [
    ['Boca', { p: 'Los dientes lo trituran; la amilasa de la saliva empieza a romper el almidón.', j: 'Solo se tritura.', a: 'Solo se tritura y se mezcla.' }],
    ['Esófago', { p: 'Baja empujado por el peristaltismo.', j: 'Igual.', a: 'Igual.' }],
    ['Estómago', { p: 'La amilasa se inactiva con el ácido; el almidón espera.', j: 'La pepsina empieza a romper las proteínas.', a: 'Casi no cambia: se forma el quimo.' }],
    ['Intestino delgado', { p: 'Las enzimas del páncreas y del intestino lo convierten en glucosa, que se absorbe.', j: 'Las proteínas pasan a aminoácidos y se absorben.', a: 'La bilis lo emulsiona y la lipasa lo rompe en ácidos grasos y glicerina.' }],
    ['Intestino grueso', { p: 'La fibra del pan integral alimenta a la microbiota.', j: 'Casi nada llega.', a: 'Casi nada llega.' }],
    ['Sangre', { p: 'La glucosa llega a las células: energía.', j: 'Los aminoácidos sirven para fabricar proteínas propias.', a: 'Los lípidos se usan como energía o reserva.' }]], [['p', 'Pan (almidón)'], ['j', 'Jamón (proteínas)'], ['a', 'Aceite (grasas)']]);
  quizAbajo(root, [
    { q: '¿Dónde termina la digestión del almidón?', o: ['Intestino delgado', 'Estómago', 'Boca'], a: 0, why: 'Con las enzimas pancreáticas e intestinales.' },
    { q: '¿Qué emulsiona las grasas?', o: ['La bilis', 'La saliva', 'El ácido clorhídrico'], a: 0, why: 'La produce el hígado.' }], 'Comprueba');
};

/* 5 · corazón */
S.corazon = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('f', 'frecuencia (latidos/min)', 40, 200, 1, 70) + slider('v', 'volumen por latido (mL)', 40, 140, 5, 70) + slider('s', 'volumen de sangre (L)', 3, 6, .5, 5) + '</div><div data-z style="height:60px;display:flex;align-items:center;justify-content:center;font-size:40px">❤️</div><div class="out" data-out></div>';
  var z = $(root, '[data-z]'), anim;
  wire(root, function () { var f = V(root, 'f'), v = V(root, 'v'), s = V(root, 's'); O(root, 'f', f); O(root, 'v', v); O(root, 's', E(s, 1));
    var gc = f * v / 1000, vuelta = s / gc * 60;
    if (z.animate) { if (anim) anim.cancel(); anim = z.animate([{ transform: 'scale(1)' }, { transform: 'scale(1.25)' }, { transform: 'scale(1)' }], { duration: 60000 / f, iterations: Infinity }); }
    $(root, '[data-out]').innerHTML = 'Gasto cardíaco: ' + f + ' × ' + v + ' mL = <b>' + E(gc, 1) + ' L/min</b><br>Latidos al día: <b>' + E(f * 60 * 24, 0) + '</b> · Toda la sangre da la vuelta en unos <b>' + E(vuelta, 0) + ' s</b>' +
      '<br><span class="muted">' + (f < 60 ? 'Menos de 60 en reposo es frecuente en deportistas entrenados.' : f > 100 ? 'Más de 100: típico durante el ejercicio.' : 'Valores de reposo habituales: 60-100 latidos por minuto.') + '</span>'; });
};

/* 6 · balance de agua */
S.rinon = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('b', 'agua bebida (L/día)', .5, 4, .1, 1.5) + slider('t', 'temperatura (°C)', 10, 40, 1, 25) + slider('e', 'ejercicio (min)', 0, 120, 10, 30) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var b = V(root, 'b'), t = V(root, 't'), e = V(root, 'e'); O(root, 'b', E(b, 1)); O(root, 'e', e); O(root, 't', t);
    var ent = b + .8 + .3, resp = .4, heces = .1, sudor = .4 + Math.max(0, t - 25) * .08 + e / 60 * (.5 + Math.max(0, t - 20) * .03), orina = ent - resp - heces - sudor;
    var col = orina < .5 ? '#b45309' : orina < 1 ? '#d97706' : orina < 1.8 ? '#facc15' : '#fde68a';
    var s = '<rect x="160" y="10" width="80" height="110" rx="30" fill="' + col + '" opacity=".75" stroke="' + CSS.fg + '"/>' + T(200, 140, 'color aproximado', CSS.mu, 11);
    $(root, '[data-svg]').innerHTML = svgw(400, 150, s);
    $(root, '[data-out]').innerHTML = 'Entradas: bebida ' + E(b, 1) + ' L + alimentos ≈ 0,8 L + agua metabólica ≈ 0,3 L = <b>' + E(ent, 1) + ' L</b><br>Salidas: respiración ' + E(resp, 1) + ' · heces ' + E(heces, 1) + ' · sudor <b>' + E(sudor, 1) + '</b> · orina <b>' + E(Math.max(orina, 0), 1) + ' L</b>' +
      '<br>' + (orina < .5 ? '✗ Deshidratación: los riñones no pueden ahorrar tanto. Bebe más.' : orina < 1 ? '· Orina concentrada: conviene beber algo más.' : '✓ Buena hidratación.') + '<br><span class="muted">Modelo orientativo con valores medios de un adolescente.</span>'; });
};

/* 8 · glucosa e insulina */
S.glucosa = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('c', 'Comida', ['bollería y refresco', 'bocadillo de pan integral', 'fruta y yogur', 'nada (ayuno)']) + sel('d', 'Páncreas', ['sano', 'sin insulina (diabetes tipo 1)']) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var c = SV(root, 'c'), dia = SV(root, 'd') === 1, pico = [80, 40, 30, 0][c], vel = [.08, .03, .04, 0][c];
    var P = Plot(420, 220, [0, 4], [50, 300], 30).axes(), f = function (t) { var sube = pico * (1 - Math.exp(-t / (vel ? 1 / (vel * 25) : 1))); return dia ? 90 + pico * 1.8 * Math.min(1, t / 1.5) + (c === 3 ? 30 : 60) : 90 + sube * Math.exp(-t * 1.2) * 2.2; };
    P.fn(f, dia ? CSS.c4 : CSS.ac, 3).fn(function () { return 140; }, CSS.mu, 1).fn(function () { return 70; }, CSS.mu, 1);
    note(P, 4, 145, 'límite alto tras comer'); note(P, 4, 75, 'límite bajo');
    $(root, '[data-svg]').innerHTML = P.svg('Glucosa en sangre (mg/dL) frente a horas');
    $(root, '[data-out]').innerHTML = dia ? '✗ Sin insulina, la glucosa sube y no baja: las células no pueden tomarla. Por eso las personas con diabetes tipo 1 se inyectan insulina y controlan lo que comen.' :
      (c === 0 ? 'Subida rápida y alta: el páncreas libera mucha insulina de golpe. Después puede llegar una bajada brusca con hambre y cansancio.' : c === 3 ? 'En ayunas, el glucagón libera glucosa del hígado y la mantiene estable.' : '✓ Subida suave: la fibra y las proteínas hacen que la glucosa entre poco a poco.') +
      '<br><span class="muted">Curvas cualitativas, solo para comparar.</span>'; });
};

/* 9 · embarazo semana a semana */
S.embarazo = function (root) {
  var D = [[4, '≈ 1 mm', 'un grano de sésamo', 'se implanta; empiezan a formarse las capas del embrión'], [8, '≈ 1,6 cm', 'una judía', 'late el corazón; se forman los esbozos de los órganos'],
    [12, '≈ 6 cm', 'un limón pequeño', 'ya es feto; tiene dedos y empieza a moverse'], [16, '≈ 12 cm', 'un aguacate', 'se puede ver el sexo en la ecografía'],
    [20, '≈ 25 cm (de la cabeza a los pies)', 'un plátano', 'la madre nota sus movimientos'], [24, '≈ 30 cm', 'una mazorca de maíz', 'oye sonidos del exterior'],
    [28, '≈ 37 cm', 'una berenjena', 'abre los ojos; los pulmones maduran'], [32, '≈ 42 cm', 'una calabaza pequeña', 'gana grasa bajo la piel'],
    [36, '≈ 47 cm', 'un melón', 'se coloca cabeza abajo'], [40, '≈ 50 cm y unos 3,3 kg', 'una sandía pequeña', 'listo para nacer']];
  root.innerHTML += '<div class="ctl">' + slider('s', 'semana', 4, 40, 4, 12) + '</div><div class="out" data-out></div>';
  wire(root, function () { var s = V(root, 's'), d = D.filter(function (x) { return x[0] <= s; }).pop(); O(root, 's', s);
    $(root, '[data-out]').innerHTML = '<b>Semana ' + d[0] + '</b> (' + (d[0] < 9 ? 'embrión' : 'feto') + ') · tamaño ' + d[1] + ', como ' + d[2] + '.<br>' + d[3] + '.<br><span class="muted">Valores medios aproximados: cada embarazo es diferente.</span>'; });
};

/* 10 · inmunidad de grupo */
S.rebano = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('v', 'vacunados (%)', 0, 100, 1, 60) + slider('r', 'R₀ (contagiosidad)', 1, 18, .5, 4) + btn('Simular brote', 'data-go') + '</div><div data-svg></div><div class="out" data-out></div>';
  var n = 20, cel = [];
  function sim() { var v = V(root, 'v') / 100, r0 = V(root, 'r'); O(root, 'v', Math.round(v * 100)); O(root, 'r', E(r0, 1));
    cel = []; for (var i = 0; i < n * n; i++) cel.push(Math.random() < v ? 2 : 0);
    var cola = [], inf = 0, p = Math.min(1, r0 / 24); for (var q = 0; q < 3; q++) { var ini = Math.floor(Math.random() * n * n); if (cel[ini] === 0) { cel[ini] = 1; inf++; cola.push(ini); } }
    while (cola.length) { var k = cola.shift(), x = k % n, y = Math.floor(k / n);
      for (var dx = -2; dx <= 2; dx++) for (var dy = -2; dy <= 2; dy++) { var xx = x + dx, yy = y + dy, j = yy * n + xx; if ((dx || dy) && xx >= 0 && yy >= 0 && xx < n && yy < n && cel[j] === 0 && Math.random() < p) { cel[j] = 1; inf++; cola.push(j); } } }
    var s = ''; cel.forEach(function (c, i) { s += '<rect x="' + (i % n) * 18 + '" y="' + Math.floor(i / n) * 18 + '" width="16" height="16" rx="3" fill="' + [CSS.mu, CSS.c4, CSS.c6][c] + '" opacity="' + (c === 0 ? .35 : .8) + '"/>'; });
    $(root, '[data-svg]').innerHTML = svgw(360, 360, s);
    var umbral = Math.max(0, 1 - 1 / r0) * 100, sus = cel.filter(function (c) { return c !== 2; }).length;
    $(root, '[data-out]').innerHTML = 'Contagiados: <b>' + inf + '</b> de ' + sus + ' no vacunados (' + Math.round(100 * inf / Math.max(1, sus)) + ' %).<br>Umbral teórico de inmunidad de grupo: 1 − 1/R₀ = <b>' + E(umbral, 0) + ' %</b>. ' + (v * 100 >= umbral ? '✓ Por encima: el brote tiende a apagarse.' : '✗ Por debajo: el brote puede extenderse.') +
      '<br><span class="muted">Verde: vacunados · rojo: contagiados · gris: sin vacunar y sanos. Modelo muy simplificado; pulsa varias veces.</span>'; }
  $$(root, 'input').forEach(function (i) { i.addEventListener('input', sim); }); $(root, '[data-go]').addEventListener('click', sim); sim();
};
})();
