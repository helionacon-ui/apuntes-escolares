/* Simuladores propios de Geografía e Historia de 1.º de ESO. Se registran en window.AE_SIMS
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

/* fichas + quiz para literatura: items [nombre, {campo: texto}] */
function fichas(root, etiqueta, items, campos) {
  var d = document.createElement('div'); root.appendChild(d);
  d.innerHTML = '<div class="ctl">' + sel('i', etiqueta, items.map(function (x) { return x[0]; })) + '</div><div class="out" data-out></div>';
  wire(d, function () { var it = items[SV(d, 'i')];
    $(d, '[data-out]').innerHTML = '<b style="font-size:1.1em">' + esc(it[0]) + '</b>' + campos.map(function (c) { return it[1][c[0]] ? '<br><b>' + c[1] + ':</b> ' + it[1][c[0]] : ''; }).join(''); });
}
function quizAbajo(root, items, t) { var q = document.createElement('div'); q.style.marginTop = '12px'; root.appendChild(q); quiz(q, items, t); }

/* ordenar hechos: E [[hecho, fecha, nota]] en orden cronológico */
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

function E(v, d) { d = d || 0; var s = Math.abs(v).toFixed(d).split('.'); s[0] = s[0].replace(/\B(?=(\d{3})+(?!\d))/g, ' '); return (v < 0 ? '−' : '') + s.join(','); }
function num(root, k) { var x = parseFloat(String($(root, '[data-k="' + k + '"]').value).replace(',', '.')); return isFinite(x) ? x : 0; }
function inp(k, lab, v) { return '<label>' + lab + ' <input type="number" data-k="' + k + '" value="' + v + '" style="width:7em"></label>'; }

/* 1 · ordenar la Alta Edad Media */


/* 2 · Bizancio o carolingios */


/* 3 · islam */


/* 4 · ordenar al-Ándalus */


/* 5 · sociedad feudal */


/* 6 · ordenar la expansión cristiana */


/* 7 · personajes y lugares del reino de Murcia */


/* 8 · taller del gremio */


/* 9 · cultura medieval */


/* 10 · románico o gótico */


/* 11 · partes de la catedral gótica */


/* 12 · peste en una ciudad */



var MES = 'EFMAMJJASOND';
S.escala = function (root) {
  var ES = [10000, 25000, 50000, 200000, 1000000, 5000000];
  root.innerHTML += '<div class="ctl">' + sel('e', 'Escala', ES.map(function (e) { return '1:' + E(e); }), 2) + slider('cm', 'Distancia en el mapa (cm)', .5, 30, .1, 1.6) + '</div><div class="out" data-out></div>';
  wire(root, function () { var e = ES[SV(root, 'e')], cm = V(root, 'cm'); O(root, 'cm', E(cm, 1) + ' cm');
    var real = cm * e, m = real / 100, km = real / 100000;
    $(root, '[data-out]').innerHTML = E(cm, 1) + ' cm × ' + E(e) + ' = ' + E(real) + ' cm = <b>' + (m < 1000 ? E(m, 0) + ' m' : E(km, 2) + ' km') + '</b><br>1 cm del mapa = ' + (e < 100000 ? E(e / 100) + ' m' : E(e / 100000, 1) + ' km') + ' en la realidad.<br>' +
      (e <= 50000 ? 'Escala <b>grande</b>: mucho detalle, poco territorio (planos, mapas topográficos).' : e <= 200000 ? 'Escala <b>media</b>: mapas provinciales o de carreteras.' : 'Escala <b>pequeña</b>: poco detalle, mucho territorio (mapas de España o del mundo).'); });
};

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

/* 2 · relieve */
S.relievequiz = function (root) {
  var F = ['montaña', 'llanura', 'meseta', 'depresión', 'cabo', 'golfo', 'península', 'laguna costera'];
  quiz(root, [
    { q: 'Terreno llano y elevado, como el centro de la península.', o: F, a: 2, why: 'Meseta.' },
    { q: 'Tierra que se adentra en el mar, como el de Palos.', o: F, a: 4, why: 'Cabo.' },
    { q: 'Entrante del mar en la tierra, como el de Mazarrón.', o: F, a: 5, why: 'Golfo.' },
    { q: 'Agua salada casi cerrada por una franja de arena, como el Mar Menor.', o: F, a: 7, why: 'Laguna costera o albufera.' },
    { q: 'Tierra rodeada de agua por todas partes menos por una.', o: F, a: 6, why: 'Península, como la ibérica.' },
    { q: 'Zona hundida respecto a lo que la rodea, como la del Guadalquivir.', o: F, a: 3, why: 'Depresión.' },
    { q: 'Gran elevación del terreno, como Sierra Espuña.', o: F, a: 0, why: 'Montaña.' },
    { q: 'Terreno llano a poca altitud, como el Campo de Cartagena.', o: F, a: 1, why: 'Llanura.' }
  ], 'Pista');
};

/* 4 · latitud */
S.latitud = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('l', 'latitud (°, negativa = sur)', -90, 90, 1, 38) + '</div><div class="out" data-out></div>';
  wire(root, function () { var l = V(root, 'l'), a = Math.abs(l), z, p, ej, hs = l >= 0 ? 'norte' : 'sur';
    if (a < 10) { z = 'cálida'; p = 'selva ecuatorial: calor y lluvia todo el año'; ej = l >= 0 ? 'Amazonía, Congo' : 'Amazonía, Indonesia'; }
    else if (a < 23.5) { z = 'cálida'; p = 'sabana tropical o desierto: calor con estación seca'; ej = l >= 0 ? 'Sahel, Sáhara' : 'Kalahari, norte de Australia'; }
    else if (a < 30) { z = 'templada (borde)'; p = 'desierto subtropical'; ej = l >= 0 ? 'Sáhara, Arabia' : 'Atacama, Australia central'; }
    else if (a < 45) { z = 'templada'; p = 'clima mediterráneo: verano seco'; ej = l >= 0 ? 'Región de Murcia (38° N), Italia, California' : 'Chile central, Sudáfrica'; }
    else if (a < 66.5) { z = 'templada'; p = 'oceánico o continental: bosques caducifolios, praderas, taiga'; ej = l >= 0 ? 'Francia, Polonia, Siberia' : 'Patagonia'; }
    else { z = 'fría (polar)'; p = 'tundra y hielos'; ej = l >= 0 ? 'Groenlandia, norte de Siberia' : 'Antártida'; }
    $(root, '[data-out]').innerHTML = 'Latitud <b>' + a + '° ' + hs + '</b> · zona <b>' + z + '</b><br>Paisaje típico: ' + p + '<br>Ejemplos: ' + ej + '<br><span class="muted">La altitud, el mar y las corrientes cambian mucho el clima real de cada lugar.</span>'; });
};

/* 6 · Prehistoria */
S.prehistoria = function (root) {
  ordena(root, [['Australopithecus en África', 'hace unos 4 millones de años', 'Bipedismo.'], ['Primeros útiles de piedra (Homo habilis)', 'hace unos 2,4 millones', 'Empieza el Paleolítico.'],
    ['Homo erectus sale de África y usa el fuego', 'hace unos 1,9 millones', ''], ['Aparece Homo sapiens', 'hace unos 300 000 años', 'En África.'],
    ['Neandertales en la Cueva de los Aviones', 'hace más de 100 000 años', 'Adornos y pigmentos.'], ['Pinturas de Altamira', 'hace unos 36 000-13 000 años', 'Arte paleolítico.'],
    ['Agricultura en Oriente Próximo', 'hace unos 10 000 años', 'Neolítico.'], ['Cultura de El Argar', 'hacia 2200-1550 a. C.', 'Edad del Bronce.']], 'Pulsa los hechos del más antiguo al más reciente.');
};

/* 7 · yacimientos */
S.yacimientos = function (root) {
  fichas(root, 'Yacimiento', [
    ['Sima de las Palomas (Torre Pacheco)', { e: 'Paleolítico medio', l: 'Cabezo Gordo', i: 'Restos de neandertales, algunos de los mejor conservados de la península' }],
    ['Cueva de los Aviones (Cartagena)', { e: 'Paleolítico medio (más de 100 000 años)', l: 'Junto al puerto de Cartagena', i: 'Conchas perforadas y pigmentos usados por neandertales' }],
    ['Cañaica del Calar (Moratalla)', { e: 'Neolítico (arte levantino)', l: 'Noroeste de la Región', i: 'Pinturas con figuras humanas y animales; Patrimonio Mundial' }],
    ['Monte Arabí (Yecla)', { e: 'Arte rupestre levantino y esquemático', l: 'Altiplano', i: 'Abrigos con pinturas y grabados; Patrimonio Mundial' }],
    ['La Bastida (Totana)', { e: 'Edad del Bronce (El Argar)', l: 'Sierra de la Tercia', i: 'Poblado fortificado con una gran muralla y torres' }],
    ['La Almoloya (Pliego)', { e: 'Edad del Bronce (El Argar)', l: 'Entre Mula y Pliego', i: 'Gran edificio de reuniones y tumbas con ricos ajuares' }]
  ], [['e', 'Época'], ['l', 'Dónde'], ['i', 'Por qué es importante']]);
};

/* 8 · Mesopotamia o Egipto */
S.antiguos = function (root) {
  var C = ['Mesopotamia', 'Egipto'];
  quiz(root, [
    { q: 'Escritura en tablillas de barro con forma de cuña.', o: C, a: 0, why: 'Cuneiforme.' },
    { q: 'Un rey considerado dios, enterrado en una pirámide.', o: C, a: 1, why: 'El faraón.' },
    { q: 'Templos escalonados de adobe llamados zigurats.', o: C, a: 0, why: 'Mesopotamia.' },
    { q: 'Crecidas anuales de un solo río que fertilizan el valle.', o: C, a: 1, why: 'El Nilo.' },
    { q: 'Código de leyes de Hammurabi.', o: C, a: 0, why: 'Babilonia.' },
    { q: 'Momificación y libro de los muertos.', o: C, a: 1, why: 'Vida tras la muerte.' },
    { q: 'Ciudades-estado como Ur y Uruk.', o: C, a: 0, why: 'Sumer.' }
  ], 'Pista');
};

/* 9 · Atenas */
S.atenas = function (root) {
  fichas(root, 'Habitante', [
    ['Ciudadano varón, hijo de atenienses', { v: 'Sí', p: 'Votaba en la Asamblea, podía ser sorteado para cargos y jurados', n: 'Era una minoría de la población' }],
    ['Mujer ateniense', { v: 'No', p: 'Sin derechos políticos; dependía de su padre o marido', n: 'Hoy sería inaceptable' }],
    ['Meteco (extranjero libre)', { v: 'No', p: 'Pagaba impuestos y luchaba en el ejército, pero no votaba', n: 'Muchos eran comerciantes y artesanos' }],
    ['Esclavo', { v: 'No', p: 'Sin libertad ni derechos', n: 'Había decenas de miles en Atenas' }],
    ['Joven ateniense de 15 años', { v: 'Todavía no', p: 'Debía alcanzar la mayoría de edad y hacer el servicio militar', n: 'Hoy en España se vota a los 18' }]
  ], [['v', '¿Vota?'], ['p', 'Su situación'], ['n', 'Para pensar']]);
};

/* 10 · Roma */
S.roma = function (root) {
  ordena(root, [['Fundación legendaria de Roma', '753 a. C.', 'Rómulo y Remo.'], ['Comienza la República', '509 a. C.', 'Cónsules y Senado.'], ['Escipión toma Qart Hadasht', '209 a. C.', 'Nace Carthago Nova.'],
    ['Augusto, primer emperador', '27 a. C.', 'Empieza el Imperio.'], ['Edicto de Milán', '313', 'Libertad para los cristianos.'], ['Cristianismo, religión oficial', '380', 'Teodosio.'], ['División del Imperio', '395', 'Oriente y Occidente.'], ['Fin del Imperio de Occidente', '476', 'Fin de la Edad Antigua.']]);
};

/* 11 · Carthago Nova */
S.carthago = function (root) {
  fichas(root, 'Lugar', [
    ['Muralla púnica', { e: 'Finales del siglo III a. C. (cartaginesa)', f: 'Defender Qart Hadasht', h: 'Centro de interpretación junto al cerro de San José' }],
    ['Teatro romano', { e: 'Finales del siglo I a. C.', f: 'Representaciones teatrales para unos 6 000 espectadores', h: 'Museo; se descubrió en 1988' }],
    ['Foro romano', { e: 'Siglo I', f: 'Plaza pública: política, comercio y religión', h: 'Parque arqueológico del Molinete' }],
    ['Augusteum', { e: 'Siglo I', f: 'Culto al emperador', h: 'Restos visitables en el centro' }],
    ['Casa de la Fortuna', { e: 'Siglos I a. C.-II d. C.', f: 'Vivienda (domus) de una familia acomodada', h: 'Pinturas y mosaicos' }],
    ['Anfiteatro', { e: 'Siglo I', f: 'Luchas de gladiadores y espectáculos', h: 'Bajo la antigua plaza de toros; en excavación' }]
  ], [['e', 'Época'], ['f', 'Función'], ['h', 'Hoy']]);
};

/* 12 · griego o romano */
S.ordenes = function (root) {
  var C = ['griego', 'romano'];
  quiz(root, [
    { q: 'Templo del Partenón, con columnas dóricas.', o: C, a: 0, why: 'Atenas, siglo V a. C.' },
    { q: 'Acueducto de Segovia, con arcos de piedra.', o: C, a: 1, why: 'Ingeniería romana.' },
    { q: 'Escultura de un atleta con un cuerpo ideal, el Discóbolo.', o: C, a: 0, why: 'Belleza ideal griega.' },
    { q: 'Retrato realista de un emperador con arrugas.', o: C, a: 1, why: 'Realismo romano.' },
    { q: 'Anfiteatro para luchas de gladiadores.', o: C, a: 1, why: 'El Coliseo.' },
    { q: 'Cúpula de hormigón del Panteón.', o: C, a: 1, why: 'Bóveda romana.' },
    { q: 'Sistema adintelado: columnas y vigas horizontales.', o: C, a: 0, why: 'Característico de Grecia (Roma también lo usó, pero su aportación es el arco).' }
  ], 'Obra');
};
})();
