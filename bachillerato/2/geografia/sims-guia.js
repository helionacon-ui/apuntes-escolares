/* Simuladores propios de Geografía. Se registran en window.AE_SIMS
   y usan los ayudantes de comun/sims.js (window.AE_SIMS_H). */
(function () {
'use strict';
var H = window.AE_SIMS_H, S = window.AE_SIMS; if (!H || !S) return;
var N = H.N, $ = H.$, $$ = H.$$, slider = H.slider, V = H.V, O = H.O, CSS = H.CSS;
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
var MES = 'EFMAMJJASOND';

/* 1 · escalas */
S.escala = function (root) {
  var ES = [10000, 25000, 50000, 200000, 1000000, 5000000];
  root.innerHTML += '<div class="ctl">' + sel('e', 'Escala', ES.map(function (e) { return '1:' + E(e); }), 2) + slider('cm', 'Distancia en el mapa (cm)', .5, 30, .1, 1.6) + '</div><div class="out" data-out></div>';
  wire(root, function () { var e = ES[SV(root, 'e')], cm = V(root, 'cm'); O(root, 'cm', E(cm, 1) + ' cm');
    var real = cm * e, m = real / 100, km = real / 100000;
    $(root, '[data-out]').innerHTML = E(cm, 1) + ' cm × ' + E(e) + ' = ' + E(real) + ' cm = <b>' + (m < 1000 ? E(m, 0) + ' m' : E(km, 2) + ' km') + '</b><br>1 cm del mapa = ' + (e < 100000 ? E(e / 100) + ' m' : E(e / 100000, 1) + ' km') + ' en la realidad.<br>' +
      (e <= 50000 ? 'Escala <b>grande</b>: mucho detalle, poco territorio (planos, mapas topográficos).' : e <= 200000 ? 'Escala <b>media</b>: mapas provinciales o de carreteras.' : 'Escala <b>pequeña</b>: poco detalle, mucho territorio (mapas de España o del mundo).'); });
};

/* 2 · relieve */
S.relieve = function (root) {
  explorador(root, 'Unidad', [
    ['Meseta (submesetas norte y sur)', { loc: 'centro peninsular', ori: 'zócalo herciniano rejuvenecido; cuencas sedimentarias terciarias', roc: 'silíceo en el oeste; arcillas y calizas en las cuencas', ej: 'páramos y campiñas de Castilla; penillanura de Extremadura' }],
    ['Sistema Central', { loc: 'divide la Meseta en dos', ori: 'bloque del zócalo levantado por la orogenia alpina', roc: 'silíceo (granito, gneis)', ej: 'Gredos, Guadarrama; berrocal de La Pedriza' }],
    ['Cordillera Cantábrica', { loc: 'reborde norte de la Meseta', ori: 'zócalo (oeste) y plegamiento alpino (este)', roc: 'silíceo al oeste, calizo en Picos de Europa', ej: 'Picos de Europa, relieve kárstico' }],
    ['Sistema Ibérico', { loc: 'reborde oriental de la Meseta', ori: 'plegamiento alpino de materiales secundarios', roc: 'calizo', ej: 'Moncayo, Serranía de Cuenca (Ciudad Encantada)' }],
    ['Sierra Morena', { loc: 'reborde sur de la Meseta', ori: 'flexión del zócalo; escalón hacia el Guadalquivir', roc: 'silíceo, rico en minerales', ej: 'Despeñaperros' }],
    ['Pirineos', { loc: 'norte, frontera con Francia', ori: 'plegamiento alpino; glaciarismo cuaternario', roc: 'silíceo en el eje, calizo en los prepirineos', ej: 'Aneto (3 404 m), circos y lagos glaciares' }],
    ['Cordilleras Béticas', { loc: 'sur y sureste, incluida la Región de Murcia', ori: 'plegamiento alpino; Subbético y Penibético', roc: 'calizo dominante; silíceo en Sierra Nevada', ej: 'Sierra Nevada (Mulhacén, 3 479 m), Sierra Espuña' }],
    ['Depresión del Ebro', { loc: 'nordeste, entre Pirineos, Ibérico y Costero-Catalana', ori: 'fosa alpina rellena de sedimentos terciarios', roc: 'arcilloso, yesos, calizas', ej: 'Bardenas Reales (badlands), muelas' }],
    ['Depresión del Guadalquivir', { loc: 'sur, entre Sierra Morena y las Béticas', ori: 'fosa alpina abierta al Atlántico, rellena de sedimentos', roc: 'arcilloso', ej: 'campiñas, marismas de Doñana' }],
    ['Canarias', { loc: 'Atlántico, frente a África', ori: 'volcánico (Terciario y Cuaternario)', roc: 'volcánico', ej: 'Teide (3 715 m), Timanfaya, erupción de La Palma (2021)' }],
    ['Campo de Cartagena', { loc: 'sureste de la Región de Murcia', ori: 'llanura litoral bética con relleno sedimentario y volcanismo', roc: 'sedimentos recientes; edificios volcánicos', ej: 'Mar Menor y sus islas volcánicas, cabezo del Carmolí' }]],
    [['loc', 'Localización'], ['ori', 'Origen'], ['roc', 'Roquedo'], ['ej', 'Ejemplo']]);
};

/* 3 · climograma */
var CL = { 'Murcia': [[10.6, 12.2, 14.3, 16.5, 20.0, 24.2, 27.2, 27.6, 24.2, 19.8, 14.6, 11.5], [27, 27, 30, 25, 28, 18, 3, 8, 32, 36, 32, 29]],
  'A Coruña': [[10.8, 11.1, 12.4, 13.0, 15.0, 17.4, 19.0, 19.6, 18.6, 16.1, 13.3, 11.5], [112, 88, 75, 88, 74, 44, 34, 35, 64, 130, 138, 131]],
  'Madrid (Retiro)': [[6.3, 7.9, 11.2, 12.9, 16.7, 22.2, 25.6, 25.1, 20.9, 15.1, 9.9, 6.9], [33, 34, 25, 45, 50, 21, 12, 10, 22, 60, 58, 51]] };
S.climograma = function (root) {
  var nm = Object.keys(CL);
  root.innerHTML += '<div class="ctl">' + sel('s', 'Estación (AEMET 1981-2010)', nm) + slider('dt', 'Cambio de temperatura (°C)', -2, 4, .5, 0) + slider('dp', 'Cambio de lluvia (%)', -40, 40, 5, 0) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var k = nm[SV(root, 's')], dt = V(root, 'dt'), dp = V(root, 'dp'); O(root, 'dt', (dt > 0 ? '+' : '') + E(dt, 1)); O(root, 'dp', (dp > 0 ? '+' : '') + dp + ' %');
    var T = CL[k][0].map(function (t) { return t + dt; }), P = CL[k][1].map(function (p) { return p * (1 + dp / 100); });
    var pmax = Math.max(80, Math.ceil(Math.max.apply(null, P) / 20) * 20), w = 440, h = 250, x0 = 44, y0 = 220, x1 = 396, y1 = 24, bw = (x1 - x0) / 12;
    var Y = function (v, m) { return y0 - v / m * (y0 - y1); }, s = '';
    for (var g = 0; g <= pmax; g += 20) s += '<line x1="' + x0 + '" x2="' + x1 + '" y1="' + Y(g, pmax) + '" y2="' + Y(g, pmax) + '" stroke="' + CSS.ln + '" stroke-width=".7"/><text x="' + (x1 + 6) + '" y="' + (Y(g, pmax) + 4) + '" font-size="10" fill="' + CSS.ac + '">' + g + '</text><text x="' + (x0 - 6) + '" y="' + (Y(g, pmax) + 4) + '" font-size="10" text-anchor="end" fill="' + CSS.c4 + '">' + g / 2 + '</text>';
    var seco = 0;
    for (var i = 0; i < 12; i++) { var d = P[i] < 2 * T[i]; if (d) seco++;
      s += '<rect x="' + (x0 + i * bw + 3) + '" y="' + Y(P[i], pmax) + '" width="' + (bw - 6) + '" height="' + (y0 - Y(P[i], pmax)) + '" fill="' + CSS.ac + '" opacity="' + (d ? .35 : .8) + '"/><text x="' + (x0 + (i + .5) * bw) + '" y="' + (y0 + 14) + '" font-size="10.5" text-anchor="middle" fill="' + CSS.fg + '">' + MES[i] + '</text>'; }
    s += '<polyline points="' + T.map(function (t, i) { return (x0 + (i + .5) * bw) + ',' + Y(t, pmax / 2); }).join(' ') + '" fill="none" stroke="' + CSS.c4 + '" stroke-width="2.5"/>';
    $(root, '[data-svg]').innerHTML = '<svg viewBox="0 0 ' + w + ' ' + h + '" role="img" aria-label="Climograma">' + s + '</svg>';
    var tm = T.reduce(function (a, b) { return a + b; }, 0) / 12, mn = Math.min.apply(null, T), mx = Math.max.apply(null, T), pt = P.reduce(function (a, b) { return a + b; }, 0), amp = mx - mn;
    var tipo = pt >= 800 && seco <= 2 ? 'oceánico' : pt < 300 && seco >= 5 ? 'mediterráneo seco (subdesértico)' : amp >= 17 && mn <= 7 ? 'mediterráneo continentalizado' : 'mediterráneo típico';
    $(root, '[data-out]').innerHTML = 'T media <b>' + E(tm, 1) + ' °C</b> · mes más frío ' + E(mn, 1) + ' °C · más cálido ' + E(mx, 1) + ' °C · amplitud <b>' + E(amp, 1) + ' °C</b> (' + (amp < 10 ? 'suave' : amp < 18 ? 'moderada' : 'acusada') + ')<br>P anual <b>' + E(pt) + ' mm</b> (' + (pt >= 800 ? 'España húmeda' : pt >= 300 ? 'España seca' : 'España árida') + ') · meses secos (P < 2T): <b>' + seco + '</b><br>Propuesta: clima <b>' + tipo + '</b>.' + (dt || dp ? '<p class="muted">Has modificado los datos reales: observa cómo un clima más cálido o con menos lluvia aumenta los meses secos.</p>' : ''); });
};

/* 4 · ríos */
S.rio = function (root) {
  var R = [['Nalón (Asturias)', 'cantábrica', 'pluvial oceánico', [9, 8, 8, 7, 5, 3, 2, 2, 3, 6, 8, 9], 'corto, caudaloso y regular por las lluvias abundantes'],
    ['Duero', 'atlántica', 'pluvionival', [7, 8, 8, 7, 6, 3, 1, 1, 1, 3, 5, 7], 'largo; máximo en invierno y primavera, estiaje en verano; muy regulado por embalses'],
    ['Ebro', 'mediterránea', 'pluvionival con aportes pirenaicos', [7, 8, 8, 7, 7, 5, 2, 2, 2, 4, 6, 7], 'el más caudaloso de los mediterráneos por los aportes del Pirineo'],
    ['Segura', 'mediterránea', 'pluvial mediterráneo (muy alterado)', [5, 5, 5, 5, 4, 3, 3, 3, 3, 5, 5, 5], 'caudal escaso; embalses, regadío y trasvase suavizan el régimen natural'],
    ['Rambla del Albujón', 'mediterránea (al Mar Menor)', 'esporádico', [0, 0, 1, 0, 0, 0, 0, 0, 3, 6, 2, 0], 'seca casi siempre; crecidas violentas con lluvias torrenciales de otoño'],
    ['Río de alta montaña pirenaica', 'mediterránea', 'nival', [2, 2, 3, 5, 8, 9, 7, 4, 2, 2, 2, 2], 'máximo en primavera y comienzo del verano por el deshielo']];
  root.innerHTML += '<div class="ctl">' + sel('r', 'Río', R.map(function (x) { return x[0]; })) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var r = R[SV(root, 'r')], s = '';
    for (var i = 0; i < 12; i++) s += '<rect x="' + (20 + i * 32) + '" y="' + (150 - r[3][i] * 14) + '" width="24" height="' + r[3][i] * 14 + '" fill="' + CSS.ac + '" opacity=".75"/><text x="' + (32 + i * 32) + '" y="168" font-size="11" text-anchor="middle" fill="' + CSS.fg + '">' + MES[i] + '</text>';
    $(root, '[data-svg]').innerHTML = '<svg viewBox="0 0 420 175" role="img" aria-label="Régimen esquemático">' + s + '</svg>';
    $(root, '[data-out]').innerHTML = '<b>' + r[0] + '</b><br><b>Vertiente:</b> ' + r[1] + '<br><b>Régimen:</b> ' + r[2] + '<br>' + r[4] + '<p class="muted">Barras: caudal relativo esquemático, solo para comparar formas; no son datos de aforo.</p>'; });
};

/* 5 · vegetación */
S.vegetacion = function (root) {
  var F = ['Bosque caducifolio', 'Bosque perennifolio', 'Maquia', 'Garriga', 'Laurisilva', 'Vegetación de ribera', 'Estepa / matorral árido'];
  quiz(root, [
    { q: 'Hayas y robles de hoja ancha que se tiñen de rojo en otoño, en una ladera asturiana muy lluviosa.', o: F, a: 0, why: 'Clima oceánico: hoja ancha que cae.' },
    { q: 'Encinas de hoja pequeña y dura en una dehesa de Extremadura.', o: F, a: 1, why: 'Perennifolio esclerófilo.' },
    { q: 'Matorral alto y denso de lentisco, madroño y coscoja tras un incendio de un encinar.', o: F, a: 2, why: 'Degradación del bosque mediterráneo.' },
    { q: 'Matorral bajo de romero y tomillo sobre suelo calizo pobre.', o: F, a: 3, why: 'Garriga.' },
    { q: 'Bosque húmedo de laurel en las medianías del norte de La Gomera, envuelto en nieblas.', o: F, a: 4, why: 'Alisios y mar de nubes.' },
    { q: 'Chopos, sauces y tarajes en la orilla del Segura.', o: F, a: 5, why: 'Bosque en galería.' },
    { q: 'Esparto, palmito y matorral disperso en un cabezo árido del sureste.', o: F, a: 6, why: 'Aridez extrema.' },
    { q: 'Alcornoques descorchados en la sierra de Cádiz.', o: F, a: 1, why: 'Perennifolio en suelo silíceo y algo húmedo.' }], 'Paisaje');
};

/* 6 · riesgo */
S.riesgo = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('p', 'Peligro (lluvia torrencial)', 1, 5, 1, 4) + slider('e', 'Exposición (viviendas en la rambla)', 1, 5, 1, 4) + slider('v', 'Vulnerabilidad', 1, 5, 1, 3) +
    '<label><input type="checkbox" data-k="m1"> Mapa de zonas inundables y no construir</label><label><input type="checkbox" data-k="m2"> Alerta temprana y plan de emergencia</label><label><input type="checkbox" data-k="m3"> Restaurar vegetación y zonas de laminación</label></div><div class="out" data-out></div>';
  var ck = function (k) { return $(root, '[data-k="' + k + '"]').checked; };
  wire(root, function () { var p = V(root, 'p'), e = V(root, 'e'), v = V(root, 'v'); O(root, 'p', p); O(root, 'e', e); O(root, 'v', v);
    var pe = p - (ck('m3') ? 1 : 0), ee = e - (ck('m1') ? 2 : 0), ve = v - (ck('m2') ? 1 : 0); pe = Math.max(pe, 1); ee = Math.max(ee, 1); ve = Math.max(ve, 1);
    var r = pe * ee * ve, max = 125, nivel = r >= 48 ? ['muy alto', CSS.c5] : r >= 24 ? ['alto', CSS.c4] : r >= 8 ? ['moderado', CSS.c3] : ['bajo', CSS.c6];
    $(root, '[data-out]').innerHTML = 'Riesgo = ' + pe + ' × ' + ee + ' × ' + ve + ' = <b style="color:' + nivel[1] + '">' + r + ' (' + nivel[0] + ')</b>' +
      '<div style="height:16px;background:var(--line);border-radius:8px;overflow:hidden;margin:8px 0"><div style="height:100%;width:' + (r / max * 100) + '%;background:' + nivel[1] + '"></div></div>' +
      '<p class="muted">Modelo didáctico (escala de 1 a 5). La ordenación del territorio reduce la exposición; la alerta, la vulnerabilidad; la restauración de cuencas, el peligro efectivo. Ninguna medida lo elimina del todo.</p>'; });
  $$(root, 'input[type=checkbox]').forEach(function (c) { c.addEventListener('change', function () { $(root, '[data-k="p"]').dispatchEvent(new Event('input')); }); });
};

/* 7 · tasas demográficas */
S.tasas = function (root) {
  root.innerHTML += '<div class="ctl">' + inp('pob', 'Población', 20000) + inp('n', 'Nacimientos', 180) + inp('d', 'Defunciones', 210) + inp('i', 'Inmigrantes', 600) + inp('e', 'Emigrantes', 350) + '</div><div class="out" data-out></div>';
  wire(root, function () { var pob = num(root, 'pob'), n = num(root, 'n'), d = num(root, 'd'), i = num(root, 'i'), e = num(root, 'e');
    var tbn = n / pob * 1000, tbm = d / pob * 1000, cn = n - d, sm = i - e, cr = cn + sm;
    $(root, '[data-out]').innerHTML = 'TBN = ' + E(n) + ' / ' + E(pob) + ' × 1 000 = <b>' + E(tbn, 2) + ' ‰</b> (' + (tbn < 10 ? 'baja' : tbn < 20 ? 'moderada' : 'alta') + ')<br>TBM = <b>' + E(tbm, 2) + ' ‰</b><br>Crecimiento natural = ' + E(cn) + ' personas (<b>' + E(tbn - tbm, 2) + ' ‰</b>)<br>Saldo migratorio = ' + E(sm) + ' personas<br>Crecimiento real = <b>' + E(cr) + ' personas (' + E(cr / pob * 100, 2) + ' %)</b><br>' +
      (cn < 0 && cr > 0 ? 'Como en muchos municipios españoles: la población crece solo gracias a la inmigración.' : cn < 0 && cr <= 0 ? 'Pierde población: riesgo de despoblación y envejecimiento.' : cn >= 0 && sm >= 0 ? 'Crece por las dos vías: población dinámica.' : 'Crece de forma natural pero pierde población por emigración.'); });
};

/* 8 · densidad y evolución */
S.densidad = function (root) {
  root.innerHTML += '<div class="ctl">' + inp('p', 'Habitantes', 3200) + inp('s', 'Superficie (km²)', 640) + slider('cn', 'Crec. natural anual (‰)', -15, 10, .5, -8) + slider('sm', 'Saldo migratorio anual (‰)', -20, 30, .5, -5) + '</div><div class="out" data-out></div>';
  wire(root, function () { var p = num(root, 'p'), s = num(root, 's'), cn = V(root, 'cn'), sm = V(root, 'sm'); O(root, 'cn', E(cn, 1)); O(root, 'sm', E(sm, 1));
    var d = p / s, f = p * Math.pow(1 + (cn + sm) / 1000, 10);
    $(root, '[data-out]').innerHTML = 'Densidad = ' + E(p) + ' / ' + E(s) + ' = <b>' + E(d, 1) + ' hab/km²</b> (' + (d < 10 ? 'muy baja: riesgo de despoblación' : d < 50 ? 'baja' : d < 200 ? 'media' : 'alta') + '; media española ≈ 97)<br>Dentro de 10 años, con estas tasas: <b>' + E(f) + ' habitantes</b> (' + E((f / p - 1) * 100, 1) + ' %) → densidad ' + E(f / s, 1) + ' hab/km².'; });
};

/* 9 · partes de la ciudad */
S.plano = function (root) {
  var Z = ['Casco histórico', 'Ensanche', 'Periferia obrera', 'Urbanización de baja densidad', 'Área industrial o comercial'];
  quiz(root, [
    { q: 'Calles estrechas y quebradas, plazas pequeñas, catedral e iglesias; muchos edificios rehabilitados y pisos turísticos.', o: Z, a: 0, why: 'Plano irregular heredado.' },
    { q: 'Calles anchas en cuadrícula con manzanas regulares, edificios de finales del XIX y comienzos del XX, hoy oficinas y comercios.', o: Z, a: 1, why: 'Ensanche burgués.' },
    { q: 'Bloques de pisos de los años sesenta y setenta, construidos deprisa para recibir a quienes llegaban del campo.', o: Z, a: 2, why: 'Crecimiento por el éxodo rural.' },
    { q: 'Chalés adosados con jardín y piscina, lejos del centro, donde casi todo el mundo va en coche.', o: Z, a: 3, why: 'Ciudad dispersa.' },
    { q: 'Naves, almacenes y un gran centro comercial junto al enlace de la autovía.', o: Z, a: 4, why: 'Periferia funcional.' },
    { q: 'Antiguas murallas, restos romanos y un puerto histórico en el centro de la ciudad.', o: Z, a: 0, why: 'Es el caso del centro de Cartagena.' }], 'Barrio');
};

/* 10 · paisajes agrarios */
S.agrario = function (root) {
  var A = ['Oceánico', 'Mediterráneo de interior', 'Litoral mediterráneo de regadío', 'Montaña', 'Canario'];
  quiz(root, [
    { q: 'Prados verdes cercados con setos, vacas lecheras y caseríos dispersos.', o: A, a: 0, why: 'Bocage y ganadería bovina.' },
    { q: 'Grandes parcelas abiertas de trigo y cebada, pueblos concentrados, clima de inviernos fríos.', o: A, a: 1, why: 'Secano cerealista de la Meseta.' },
    { q: 'Invernaderos, riego por goteo, lechugas y brócoli para exportar, agua desalada y del trasvase.', o: A, a: 2, why: 'Campo de Cartagena.' },
    { q: 'Ganadería trashumante, prados de altura y bosques en las laderas.', o: A, a: 3, why: 'Usos de montaña.' },
    { q: 'Plataneras en bancales de la costa y cultivos tradicionales en las medianías.', o: A, a: 4, why: 'Canarias.' },
    { q: 'Olivar en hileras sobre lomas y viñedo en secano en La Mancha.', o: A, a: 1, why: 'Trilogía mediterránea.' }], 'Paisaje');
};

/* 11 · mezcla eléctrica */
S.energia = function (root) {
  var F = [['eo', 'Eólica', 22, 0], ['so', 'Solar', 18, 0], ['hi', 'Hidráulica', 12, 0], ['nu', 'Nuclear', 20, 0], ['gc', 'Gas (ciclo combinado)', 15, .37], ['ot', 'Otras fósiles (cogeneración, carbón…)', 13, .5]];
  root.innerHTML += '<div class="ctl">' + F.map(function (f) { return slider(f[0], f[1] + ' (%)', 0, 60, 1, f[2]); }).join('') + '</div><div class="out" data-out></div>';
  wire(root, function () { var tot = 0, ren = 0, co2 = 0;
    F.forEach(function (f) { var v = V(root, f[0]); O(root, f[0], v); tot += v; if (f[0] === 'eo' || f[0] === 'so' || f[0] === 'hi') ren += v; co2 += v * f[3]; });
    var h = tot ? '<div style="display:flex;height:26px;border-radius:8px;overflow:hidden;margin:8px 0">' + F.map(function (f, i) { var v = V(root, f[0]); return '<div title="' + f[1] + '" style="width:' + (v / tot * 100) + '%;background:' + [CSS.c6, CSS.c4, CSS.ac, CSS.c3, CSS.mu, CSS.c5][i] + '"></div>'; }).join('') + '</div>' : '';
    $(root, '[data-out]').innerHTML = h + 'Total = ' + tot + ' %' + (tot !== 100 ? ' <b>(ajusta para que sume 100)</b>' : '') + '<br>Renovable: <b>' + E(tot ? ren / tot * 100 : 0, 1) + ' %</b> · Libre de CO₂ (renovable + nuclear): ' + E(tot ? (ren + V(root, 'nu')) / tot * 100 : 0, 1) + ' %<br>Emisiones estimadas: <b>' + E(tot ? co2 / tot * 1000 : 0) + ' g CO₂/kWh</b>' +
      '<p class="muted">Modelo simplificado: factores aproximados de 370 g/kWh para el gas y 500 g/kWh para otras fósiles. Los datos reales de cada hora están en la web de Red Eléctrica.</p>'; });
};

/* 12 · índice de función turística */
S.turismo = function (root) {
  root.innerHTML += '<div class="ctl">' + inp('pl', 'Plazas turísticas', 45000) + inp('h', 'Habitantes', 18000) + '</div><div class="out" data-out></div>';
  wire(root, function () { var pl = num(root, 'pl'), h = num(root, 'h'), ift = h ? pl / h * 100 : 0;
    var nv = ift < 4 ? 'muy baja: municipio no turístico' : ift < 10 ? 'baja' : ift < 40 ? 'media' : ift < 100 ? 'alta' : 'muy alta: el turismo domina el municipio';
    $(root, '[data-out]').innerHTML = 'IFT = ' + E(pl) + ' / ' + E(h) + ' × 100 = <b>' + E(ift, 1) + '</b><br>Función turística <b>' + nv + '</b>.<br>En temporada alta, si se ocupan todas las plazas, la población real sería ' + E(pl + h) + ' personas (×' + E((pl + h) / (h || 1), 1) + ').<p class="muted">Clasificación orientativa (escala de Defert). Piensa en el agua, los residuos y la vivienda en verano.</p>'; });
};

})();
