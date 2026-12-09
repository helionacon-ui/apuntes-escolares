/* Simuladores propios de Geografía e Historia de 2.º de ESO. Se registran en window.AE_SIMS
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
S.edades = function (root) {
  ordena(root, [['División del Imperio romano', 395, 'Oriente y Occidente.'], ['Fin del Imperio romano de Occidente', 476, 'Inicio convencional de la Edad Media.'],
    ['Justiniano, emperador bizantino', 527, 'Quiere recuperar el Mediterráneo.'], ['Recaredo se hace católico', 589, 'III Concilio de Toledo.'],
    ['Batalla de Guadalete', 711, 'Fin del reino visigodo.'], ['Pacto de Teodomiro', 713, 'Nace Tudmir.'], ['Carlomagno, emperador', 800, 'Coronado en Roma.']]);
};

/* 2 · Bizancio o carolingios */
S.imperios = function (root) {
  var Z = ['Bizancio', 'Imperio carolingio'];
  quiz(root, [
    { q: 'Su capital era Constantinopla.', o: Z, a: 0, why: 'Hoy Estambul.' },
    { q: 'Su emperador fue coronado por el papa en el año 800.', o: Z, a: 1, why: 'Carlomagno.' },
    { q: 'Se hablaba griego en la administración.', o: Z, a: 0, why: 'Herencia griega.' },
    { q: 'Organizó la Marca Hispánica.', o: Z, a: 1, why: 'Frontera al sur de los Pirineos.' },
    { q: 'Justiniano mandó recopilar el derecho romano.', o: Z, a: 0, why: 'Corpus iuris civilis.' },
    { q: 'Unos inspectores, los missi dominici, vigilaban a los condes.', o: Z, a: 1, why: 'Organización carolingia.' },
    { q: 'Dominó Cartagena durante unas décadas.', o: Z, a: 0, why: 'Provincia bizantina de Spania, siglo VI.' },
    { q: 'Duró hasta 1453.', o: Z, a: 0, why: 'Conquista otomana.' }], 'Pista');
};

/* 3 · islam */
S.islam = function (root) {
  quiz(root, [
    { q: '¿Qué ocurrió en el año 622?', o: ['La Hégira', 'La muerte de Mahoma', 'La llegada a la península', 'El califato de Córdoba'], a: 0, why: 'Inicio del calendario musulmán.' },
    { q: '¿Hacia dónde se orienta el muro de la quibla?', o: ['La Meca', 'Jerusalén', 'Damasco', 'Córdoba'], a: 0, why: 'Los fieles rezan mirando a La Meca.' },
    { q: 'La torre de la mezquita desde la que se llama a la oración es el…', o: ['alminar', 'mihrab', 'zoco', 'patio'], a: 0, why: 'También llamado minarete.' },
    { q: '¿Cuál NO es uno de los cinco pilares?', o: ['Construir una mezquita', 'La limosna', 'El ayuno en Ramadán', 'La peregrinación a La Meca'], a: 0, why: 'Los pilares son fe, oración, limosna, ayuno y peregrinación.' },
    { q: 'El álgebra debe su nombre a una obra de…', o: ['al-Juarismi', 'Averroes', 'Mahoma', 'Abderramán III'], a: 0, why: 'Matemático de Bagdad.' },
    { q: 'La dinastía que gobernaba desde Damasco era la…', o: ['omeya', 'abasí', 'nazarí', 'almohade'], a: 0, why: 'Los abasíes gobernaron desde Bagdad.' }], 'Pregunta');
};

/* 4 · ordenar al-Ándalus */
S.alandalus = function (root) {
  ordena(root, [['Llegada de los musulmanes', 711, ''], ['Pacto de Teodomiro', 713, 'Cora de Tudmir.'], ['Emirato independiente (Abderramán I)', 756, ''], ['Fundación de Murcia', 825, 'Abderramán II.'],
    ['Califato de Córdoba', 929, 'Abderramán III.'], ['Fin del califato: taifas', 1031, ''], ['Ibn Mardanish, rey de Murcia', 1147, 'El «Rey Lobo».'], ['Navas de Tolosa', 1212, 'Derrota almohade.'], ['Fin del reino nazarí', 1492, 'Granada.']]);
};

/* 5 · sociedad feudal */
S.feudal = function (root) {
  var Z = ['Nobleza', 'Clero', 'Campesinos', 'Vasallaje'];
  quiz(root, [
    { q: 'Vive en un castillo, combate a caballo y no paga impuestos.', o: Z, a: 0, why: 'Estamento privilegiado.' },
    { q: 'Copia manuscritos en el scriptorium de un monasterio.', o: Z, a: 1, why: 'Clero regular.' },
    { q: 'Trabaja la reserva del señor tres días por semana.', o: Z, a: 2, why: 'Prestaciones de trabajo.' },
    { q: 'Un noble arrodillado jura fidelidad a otro y recibe un feudo.', o: Z, a: 3, why: 'Ceremonia de homenaje.' },
    { q: 'Cobra el diezmo de las cosechas.', o: Z, a: 1, why: 'La Iglesia.' },
    { q: 'Paga por usar el molino y el horno del señor.', o: Z, a: 2, why: 'Monopolios señoriales.' }], 'Situación');
};

/* 6 · ordenar la expansión cristiana */
S.reconquista = function (root) {
  ordena(root, [['Covadonga', 722, 'Reino de Asturias.'], ['Toma de Toledo', 1085, 'Alfonso VI.'], ['Nace la Corona de Aragón', 1137, ''], ['Navas de Tolosa', 1212, ''],
    ['Unión de Castilla y León', 1230, 'Fernando III.'], ['Toma de Córdoba', 1236, ''], ['Jaime I conquista Valencia', 1238, ''], ['Toma de Sevilla', 1248, ''], ['Murcia, definitivamente castellana', 1266, '']]);
};

/* 7 · personajes y lugares del reino de Murcia */
S.murcia = function (root) {
  fichas(root, 'Elige', [
    ['Alfonso X el Sabio', { q: 'Rey de Castilla (1252-1284)', p: 'Incorporó el reino de Murcia como infante (1243); concedió la feria (1266); su corazón está en la catedral.' }],
    ['Jaime I de Aragón', { q: 'Rey de Aragón (1213-1276)', p: 'Sofocó la revuelta mudéjar y entregó Murcia a Castilla en 1266.' }],
    ['Ibn Mardanish', { q: 'Rey andalusí de Murcia (1147-1172)', p: 'El «Rey Lobo»; resistió a los almohades; construyó el Castillejo de Monteagudo.' }],
    ['Ibn Arabi', { q: 'Sabio y poeta nacido en Murcia (1165)', p: 'Uno de los grandes místicos del islam.' }],
    ['Al-Riquti', { q: 'Sabio musulmán murciano', p: 'Enseñó en Murcia con apoyo de Alfonso X a alumnos de las tres religiones.' }],
    ['La Arrixaca', { q: 'Arrabal de Murcia', p: 'Barrio donde vivieron los mudéjares tras 1266.' }],
    ['Castillo de Lorca', { q: 'Fortaleza de frontera', p: 'Torre Alfonsina; defendía el reino frente a Granada.' }],
    ['Caravaca', { q: 'Villa de las órdenes militares', p: 'Templarios y después la Orden de Santiago; frontera con Granada.' }]],
    [['q', 'Quién o qué'], ['p', 'Papel']]);
  quizAbajo(root, [
    { q: '¿Quién concedió a Murcia su feria anual?', o: ['Alfonso X', 'Jaime I', 'Ibn Mardanish', 'Fernando III'], a: 0, why: 'En 1266.' },
    { q: '¿Dónde vivieron los mudéjares de Murcia?', o: ['En la Arrixaca', 'En el castillo de Lorca', 'En Caravaca', 'En Cartagena'], a: 0, why: 'Arrabal al norte de la ciudad.' },
    { q: '¿Quién era el «Rey Lobo»?', o: ['Ibn Mardanish', 'Ibn Arabi', 'Alfonso X', 'Teodomiro'], a: 0, why: 'Siglo XII.' }], 'Pregunta');
};

/* 8 · taller del gremio */
S.gremio = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('n', 'Pares de zapatos al mes', 10, 80, 5, 30) + slider('p', 'Precio por par (maravedís)', 10, 60, 1, 30) + slider('a', 'Aprendices', 0, 3, 1, 1) + '</div><div class="out" data-out></div>';
  wire(root, function () { var n = V(root, 'n'), p = V(root, 'p'), a = V(root, 'a'); O(root, 'n', n); O(root, 'p', p); O(root, 'a', a);
    var cap = 25 + a * 10, vend = Math.min(n, cap), cuero = n * 12, ing = vend * p, gan = ing - cuero - a * 20, ok = [];
    if (p < 25) ok.push('✗ Precio por debajo del mínimo del gremio (25): competencia desleal.'); if (p > 40) ok.push('✗ Precio por encima del máximo (40): el concejo te multa.');
    if (n > cap) ok.push('⚠ Solo puedes fabricar ' + cap + ' pares con tu taller: el resto del cuero se pierde.'); if (a > 2) ok.push('✗ El gremio permite como mucho 2 aprendices por maestro.');
    $(root, '[data-out]').innerHTML = 'Fabricas ' + vend + ' pares · ingresos ' + ing + ' · cuero ' + cuero + ' · mantenimiento de aprendices ' + a * 20 + '<br>Ganancia: <b>' + gan + ' maravedís</b><br>' + (ok.length ? ok.join('<br>') : '✓ Cumples las ordenanzas del gremio.') +
      '<p class="muted">Modelo inventado para entender las normas gremiales: los gremios fijaban precios, calidad y número de aprendices para evitar la competencia entre sus miembros.</p>'; });
};

/* 9 · cultura medieval */
S.cultura = function (root) {
  fichas(root, 'Concepto', [
    ['Scriptorium', { d: 'Sala del monasterio donde los monjes copiaban e iluminaban libros a mano.' }],
    ['Universidad', { d: 'Asociación de maestros y estudiantes; Salamanca, 1218. Se estudiaba teología, derecho, medicina y artes.' }],
    ['Camino de Santiago', { d: 'Peregrinación a la tumba del apóstol Santiago; ruta de intercambio de arte e ideas.' }],
    ['Escuela de Traductores', { d: 'En Toledo: traducción de obras árabes, griegas y hebreas al latín y al castellano.' }],
    ['Glosas Emilianenses', { d: 'Notas en los márgenes de un códice de San Millán con palabras en romance y en euskera.' }],
    ['Cantar de mio Cid', { d: 'Poema épico castellano sobre Rodrigo Díaz de Vivar.' }],
    ['Órdenes mendicantes', { d: 'Franciscanos y dominicos: pobreza y predicación en las ciudades.' }]],
    [['d', 'Qué es']]);
  quizAbajo(root, [
    { q: '¿Dónde se copiaban los libros?', o: ['En el scriptorium', 'En la universidad', 'En el castillo', 'En el zoco'], a: 0, why: 'De los monasterios.' },
    { q: '¿Qué ciudad tenía la Escuela de Traductores?', o: ['Toledo', 'Santiago', 'Salamanca', 'Murcia'], a: 0, why: 'Siglos XII-XIII.' },
    { q: 'El Cantar de mio Cid es…', o: ['un poema épico', 'una ley', 'una crónica árabe', 'un tratado científico'], a: 0, why: 'Narra hazañas de un héroe.' }], 'Pregunta');
};

/* 10 · románico o gótico */
S.romanico = function (root) {
  var Z = ['Románico', 'Gótico'];
  quiz(root, [
    { q: 'Arco de medio punto y bóveda de cañón.', o: Z, a: 0, why: 'Semicircular.' },
    { q: 'Arbotantes y pináculos en el exterior.', o: Z, a: 1, why: 'Para llevar el empuje fuera.' },
    { q: 'Muros gruesos con pocas ventanas; interior oscuro.', o: Z, a: 0, why: 'Para soportar la bóveda.' },
    { q: 'Grandes vidrieras y rosetones de colores.', o: Z, a: 1, why: 'La luz como símbolo.' },
    { q: 'Pantocrátor rígido en el tímpano y pintura al fresco en el ábside.', o: Z, a: 0, why: 'Figuras simbólicas.' },
    { q: 'Catedral de León.', o: Z, a: 1, why: 'Famosa por sus vidrieras.' },
    { q: 'San Martín de Frómista.', o: Z, a: 0, why: 'En el Camino de Santiago.' },
    { q: 'Capilla de los Vélez, en Murcia.', o: Z, a: 1, why: 'Gótico flamígero.' }], 'Rasgo u obra');
};

/* 11 · partes de la catedral gótica */
S.gotico = function (root) {
  fichas(root, 'Elemento', [
    ['Bóveda de crucería', { f: 'Cubre el espacio con nervios que se cruzan y concentran el peso en los pilares.', r: 'En el románico, bóveda de cañón, que carga sobre todo el muro.' }],
    ['Arbotante', { f: 'Medio arco exterior que lleva el empuje de la bóveda al contrafuerte.', r: 'No existe en el románico.' }],
    ['Contrafuerte', { f: 'Refuerzo de piedra adosado al muro, separado de él en el gótico.', r: 'En el románico va pegado al muro.' }],
    ['Pináculo', { f: 'Remate en punta del contrafuerte; su peso ayuda a estabilizarlo.', r: 'No existe en el románico.' }],
    ['Vidriera', { f: 'Ventanal de vidrios de colores unidos con plomo; cuenta historias con luz.', r: 'En el románico, ventanas pequeñas.' }],
    ['Rosetón', { f: 'Gran ventana circular en la fachada.', r: 'En el románico, óculos pequeños.' }],
    ['Girola', { f: 'Pasillo que rodea el altar mayor (como en la catedral de Murcia).', r: 'Ya existía en las iglesias románicas de peregrinación.' }]],
    [['f', 'Función'], ['r', 'Comparado con el románico']]);
};

/* 12 · peste en una ciudad */
S.peste = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('c', 'Personas contagiadas (%)', 10, 90, 5, 60) + slider('m', 'Mortalidad de los contagiados (%)', 10, 90, 5, 60) + slider('h', 'Huida al campo (%)', 0, 30, 5, 10) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var c = V(root, 'c'), m = V(root, 'm'), h = V(root, 'h'); O(root, 'c', c); O(root, 'm', m); O(root, 'h', h);
    var P = 10000, quedan = P * (1 - h / 100), mu = quedan * c / 100 * m / 100, fin = P - mu, pct = mu / P * 100;
    var bar = '<div style="display:flex;height:26px;border-radius:8px;overflow:hidden;margin:8px 0"><div style="width:' + (fin / P * 100) + '%;background:' + CSS.c6 + '"></div><div style="width:' + pct + '%;background:' + CSS.c4 + '"></div></div>';
    $(root, '[data-svg]').innerHTML = bar;
    $(root, '[data-out]').innerHTML = 'Mueren <b>' + E(mu) + '</b> personas (' + E(pct, 1) + ' %). Sobreviven ' + E(fin) + '.<br>' +
      (pct >= 33 ? 'Una mortalidad como la de muchas ciudades europeas en 1348: faltarán brazos para el campo y los oficios.' : 'Un brote menos grave, pero aún devastador.') +
      '<p class="muted">Modelo muy simplificado. Los historiadores estiman que murió entre un tercio y la mitad de la población europea entre 1347 y 1351.</p>'; });
};

})();
