/* Simuladores propios de Educación Física (4.º de Primaria). Se registran en window.AE_SIMS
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
function ok(b) { return b ? '<b style="color:var(--c6)">✓</b>' : '<b style="color:var(--c4)">✗</b>'; }

function eur(v, d) { return E(v, d === undefined ? 2 : d) + ' €'; }
/* ordenar hechos: E [[hecho, fecha, nota]] en orden cronológico */
function ordena(root, E, intro, pasos) {
  var d = document.createElement('div'); root.appendChild(d); var k, fallos;
  d.innerHTML = '<p class="muted">' + (intro || 'Pulsa los hechos del más antiguo al más reciente.') + '</p><div data-b></div><div class="out" data-out></div>' + btn('Barajar de nuevo', 'data-r');
  function start() { k = 0; fallos = 0; var orden = E.map(function (x, i) { return i; }).sort(function () { return Math.random() - .5; });
    $(d, '[data-b]').innerHTML = orden.map(function (i) { return btn(esc(E[i][0]), 'data-i="' + i + '"'); }).join('');
    $(d, '[data-out]').innerHTML = pasos ? 'Empieza por el primer paso.' : 'Empieza por el más antiguo.';
    $$(d, '[data-i]').forEach(function (b) { b.addEventListener('click', function () { var i = +b.getAttribute('data-i');
      if (i === k) { b.disabled = true; b.innerHTML = (k + 1) + '. ' + esc(E[i][0]) + ' <span class="muted">(' + E[i][1] + ')</span>'; b.style.borderColor = CSS.c6; k++;
        $(d, '[data-out]').innerHTML = (k === E.length ? '✓ <b>¡Completo!</b> Errores: ' + fallos + '. ' : '✓ ') + (E[i][2] || ''); }
      else { fallos++; $(d, '[data-out]').innerHTML = '✗ «' + esc(E[i][0]) + (pasos ? '» es el paso ' : '» fue en ') + E[i][1] + ': todavía no toca.'; } }); }); }
  $(d, '[data-r]').addEventListener('click', start); start();
}


/* 1 · mi semana activa */
var DIAS = ['L', 'M', 'X', 'J', 'V', 'S', 'D'];
S.minutos = function (root) {
  var h = '<p class="muted">Minutos de actividad moderada o vigorosa y horas sentado (fuera de dormir) cada día.</p><div class="ctl">';
  DIAS.forEach(function (d, i) { h += inp('m' + i, d + ' min', [30, 60, 20, 60, 30, 90, 0][i]); });
  h += '</div><div class="ctl">' + slider('s', 'horas sentado al día (media)', 2, 14, .5, 8) + slider('f', 'días con fuerza o actividad vigorosa', 0, 7, 1, 2) + '</div><div data-svg></div><div class="out" data-out></div>';
  root.innerHTML += h;
  wire(root, function () { var m = DIAS.map(function (_, i) { return Math.max(0, num(root, 'm' + i)); }), tot = m.reduce(function (a, b) { return a + b; }, 0), med = tot / 7, s = V(root, 's'), f = V(root, 'f');
    O(root, 's', E(s, 1) + ' h'); O(root, 'f', f);
    var mx = Math.max(90, Math.max.apply(null, m)) * 1.1, b = '';
    m.forEach(function (v, i) { var x = 40 + i * 55, hh = 150 * v / mx; b += '<rect x="' + x + '" y="' + (170 - hh) + '" width="36" height="' + hh + '" fill="' + (v >= 60 ? CSS.c6 : CSS.c3) + '" opacity=".75"/>' + T(x + 18, 186, DIAS[i], CSS.fg, 12) + T(x + 18, 165 - hh, v, CSS.fg, 11); });
    var y60 = 170 - 150 * 60 / mx; b += '<line x1="30" x2="430" y1="' + y60 + '" y2="' + y60 + '" stroke="' + CSS.c4 + '" stroke-dasharray="5 4" stroke-width="2"/>' + T(432, y60 + 4, '60', CSS.c4, 11, 'start');
    $(root, '[data-svg]').innerHTML = svgw(460, 195, b);
    $(root, '[data-out]').innerHTML = 'Total semanal: <b>' + tot + ' min</b> · media diaria: <b>' + E(med, 0) + ' min</b> ' + ok(med >= 60) + ' (recomendado: media de 60)' +
      '<br>Días de fuerza o vigorosa: <b>' + f + '</b> ' + ok(f >= 3) + ' (recomendado: al menos 3)' +
      '<br>Tiempo sentado: <b>' + E(s, 1) + ' h/día</b> ' + (s > 8 ? '<span style="color:var(--c4)">· muy alto: añade pausas activas cada hora</span>' : '· intenta romperlo con pausas activas') +
      (med < 60 ? '<br><span class="muted">Te faltan unos ' + E(Math.max(0, 420 - tot), 0) + ' min a la semana: por ejemplo, ' + E(Math.ceil(Math.max(0, 420 - tot) / 7), 0) + ' min más al día.</span>' : ''); });
};

/* 7 · mitos */
S.mitos = function (root) {
  var Z = ['Mito', 'Realidad'];
  quiz(root, [
    { q: 'Sudar mucho con ropa de plástico ayuda a adelgazar.', o: Z, a: 0, why: 'Se pierde agua, no grasa, y aumenta el riesgo de golpe de calor.' },
    { q: 'Para actividades de menos de una hora, el agua suele bastar.', o: Z, a: 1, why: 'Las isotónicas son para esfuerzos largos e intensos.' },
    { q: 'Las bebidas energéticas son buenas para rendir en clase y en el deporte.', o: Z, a: 0, why: 'Tienen mucha cafeína y azúcar: no se recomiendan a niños ni adolescentes.' },
    { q: 'Dormir poco empeora el rendimiento y aumenta el riesgo de lesión.', o: Z, a: 1, why: 'El sueño es parte de la recuperación.' },
    { q: 'Para ganar músculo a tu edad hacen falta suplementos de proteína.', o: Z, a: 0, why: 'Con una dieta variada y suficiente basta.' },
    { q: 'Saltarse el desayuno antes de entrenar mejora el rendimiento.', o: Z, a: 0, why: 'Falta energía; mejor algo ligero.' },
    { q: 'La dieta mediterránea es un modelo saludable.', o: Z, a: 1, why: 'Verduras, legumbres, aceite de oliva, fruta, pescado.' },
    { q: 'Un alimento «light» adelgaza por sí solo.', o: Z, a: 0, why: 'Solo tiene menos de algún componente.' },
    { q: 'Hay que beber también después del ejercicio para reponer líquidos.', o: Z, a: 1, why: 'Antes, durante y después.' }], 'Afirmación');
};

/* 9 · táctica */
S.tactica = function (root) {
  quiz(root, [
    { q: 'Tu compañero con balón está presionado y tú estás tapado detrás de un rival.', o: ['Desmarcarte a un espacio libre para ofrecer pase', 'Quedarte quieto', 'Pedir el balón a gritos sin moverte', 'Ir también hacia el balón'], a: 0, why: 'Desmarque y apoyo.' },
    { q: 'Tu equipo pierde el balón en campo contrario.', o: ['Presionar al poseedor o replegarse rápido', 'Protestar al árbitro', 'Esperar en ataque', 'Pararse a descansar'], a: 0, why: 'Transición defensiva.' },
    { q: 'En bádminton, el rival está junto a la red.', o: ['Enviar el volante al fondo de su campo', 'Dejarlo corto junto a la red', 'Golpear a su cuerpo con fuerza', 'Fallar a propósito'], a: 0, why: 'Envía el móvil lejos del rival.' },
    { q: 'Atacáis y todo tu equipo está en el centro del campo.', o: ['Abrirte a la banda para dar amplitud', 'Meterte también en el centro', 'Volver a defender', 'Sentarte'], a: 0, why: 'Amplitud.' },
    { q: 'Defensa en zona y un rival entra por tu lado con ventaja.', o: ['Ayudar a tu compañero y cerrar la línea de pase', 'Dejarle pasar', 'Hacer una falta violenta', 'Mirar'], a: 0, why: 'Ayudas defensivas.' },
    { q: 'Voleibol: el balón viene alto y fácil al segundo toque.', o: ['El colocador lo pone para que ataque un compañero', 'Pasarlo directamente de cualquier manera', 'Dejarlo caer', 'Golpearlo fuera'], a: 0, why: 'Recepción, colocación, ataque.' },
    { q: 'Te quedan 2 rivales delante y un compañero libre a tu lado.', o: ['Pasar al compañero libre', 'Intentar regatear a los dos', 'Parar el juego', 'Tirar desde lejísimos'], a: 0, why: 'Aprovechar la superioridad.' }], 'Situación');
};

/* 10 · metrónomo de ochos */
S.ritmo = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('b', 'tempo (bpm)', 60, 160, 2, 120) + btn('▶ Iniciar / parar', 'data-go') + '</div><div data-v></div><div class="out" data-out></div>';
  var timer = null, k = -1;
  function draw() { var c = ''; for (var i = 0; i < 8; i++) { var x = 30 + i * 52, on = i === k, fuerte = i === 0 || i === 4;
      c += '<circle cx="' + x + '" cy="45" r="' + (on ? 22 : fuerte ? 16 : 12) + '" fill="' + (fuerte ? CSS.ac : CSS.c3) + '" opacity="' + (on ? .95 : .35) + '"/>' + T(x, 50, i + 1, on ? '#fff' : CSS.fg, 14, 'middle', true); }
    $(root, '[data-v]').innerHTML = svgw(440, 90, c); }
  function info() { var b = V(root, 'b'); O(root, 'b', b); $(root, '[data-out]').innerHTML = 'Un pulso cada ' + E(60 / b, 2) + ' s · una frase de 8 tiempos dura <b>' + E(480 / b, 1) + ' s</b> · 4 ochos ≈ ' + E(1920 / b, 0) + ' s.'; }
  $(root, '[data-k="b"]').addEventListener('input', function () { info(); if (timer) { clearInterval(timer); timer = null; $(root, '[data-go]').click(); } });
  $(root, '[data-go]').addEventListener('click', function () { if (timer) { clearInterval(timer); timer = null; k = -1; draw(); return; }
    timer = setInterval(function () { k = (k + 1) % 8; draw(); }, 60000 / V(root, 'b')); });
  draw(); info();
};

/* 11 · escala */
S.escala = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('e', 'Escala', ['1:10 000', '1:25 000', '1:50 000']) + inp('c', 'distancia medida en el mapa (cm)', 8) + inp('s', 'desnivel de subida (m)', 300) + slider('v', 'velocidad en llano (km/h)', 3, 6, .5, 4) + '</div><div class="out" data-out></div>';
  wire(root, function () { var e = [10000, 25000, 50000][SV(root, 'e')], c = Math.max(0, num(root, 'c')), s = Math.max(0, num(root, 's')), v = V(root, 'v'); O(root, 'v', E(v, 1));
    var km = c * e / 100000, tl = km / v, ts = s / 400, tt = tl + ts, h = Math.floor(tt), m = Math.round((tt - h) * 60);
    $(root, '[data-out]').innerHTML = '1 cm del mapa = <b>' + E(e / 100, 0) + ' m</b><br>Distancia real: <b>' + E(km, 2) + ' km</b><br>Tiempo en llano: ' + E(tl, 2) + ' h · por la subida: ' + E(ts, 2) + ' h<br><b>Tiempo estimado: ' + h + ' h ' + m + ' min</b> sin paradas' +
      '<br><span class="muted">Estimación orientativa (unos 400 m de subida por hora). Con calor, grupo numeroso o terreno difícil, cuenta más tiempo.</span>'; });
};

/* 12 · juego limpio */
S.juegolimpio = function (root) {
  quiz(root, [
    { q: 'Un rival se lesiona mientras tu equipo ataca.', o: ['Echar el balón fuera para que lo atiendan', 'Aprovechar para marcar', 'Seguir como si nada', 'Reírte'], a: 0, why: 'Deportividad por encima del resultado.' },
    { q: 'Tu equipo pierde y un compañero culpa a gritos al portero.', o: ['Calmarle y recordar que se gana y se pierde en equipo', 'Unirte a las críticas', 'Irte del campo', 'Ignorarlo todo'], a: 0, why: 'Gestión emocional y cohesión.' },
    { q: 'En clase, siempre se pasan el balón entre los mismos.', o: ['Proponer una regla: todos deben tocar el balón antes de tirar', 'Dejarlo así', 'Jugar solo con los buenos', 'No participar'], a: 0, why: 'Inclusión.' },
    { q: 'Desde la grada alguien insulta al árbitro.', o: ['No seguirle y, si es posible, pedirle respeto', 'Insultar también', 'Grabarlo para reírse', 'Aplaudirle'], a: 0, why: 'El insulto no es parte del deporte.' },
    { q: 'Te sientes muy nervioso antes de una prueba.', o: ['Respirar despacio y centrarte en tu primer objetivo', 'Pensar en todo lo que puede salir mal', 'No presentarte', 'Tomar una bebida energética'], a: 0, why: 'Autorregulación.' },
    { q: 'Se forma un equipo mixto y alguien dice que las chicas no saben jugar.', o: ['Rebatir el estereotipo y repartir juego por igual', 'Darle la razón', 'Separar por sexos', 'No decir nada nunca'], a: 0, why: 'Igualdad.' },
    { q: 'Ganas el partido.', o: ['Celebrarlo y saludar al rival', 'Burlarte del rival', 'Irte sin saludar', 'Presumir en redes humillando al otro equipo'], a: 0, why: 'Saber ganar.' }], 'Situación');
};

/* 4 · calentamiento */
S.calentamiento = function (root) {
  ordena(root, [['Trote suave', '1', 'El corazón se acelera poco a poco.'], ['Movilidad articular', '2', 'Círculos de tobillos, rodillas, caderas, hombros y cuello.'], ['Estiramientos dinámicos', '3', 'Movimientos amplios y controlados, sin rebotes.'],
    ['Juego de activación', '4', 'Un pilla-pilla o pases a ritmo creciente.'], ['Actividad principal', '5', 'El juego o deporte de la sesión.'],
    ['Caminar suave', '6', 'Las pulsaciones bajan.'], ['Estiramientos suaves', '7', 'Unos 20 segundos cada uno, sin dolor.'], ['Respirar y beber agua', '8', 'Comentamos la sesión.']],
    'Pulsa las fases de una sesión en orden: calentamiento, parte principal y vuelta a la calma.', true);
};

/* 2 · habilidades motrices */
S.habilidades = function (root) {
  var Z = ['desplazamiento', 'salto', 'giro', 'lanzamiento', 'recepción'];
  quiz(root, [
    { q: 'Correr a por el balón en un partido.', o: Z, a: 0, why: 'Te mueves de un sitio a otro.' },
    { q: 'Saltar a la comba.', o: Z, a: 1, why: 'Los pies dejan el suelo.' },
    { q: 'Dar una voltereta en la colchoneta.', o: Z, a: 2, why: 'El cuerpo rota sobre un eje.' },
    { q: 'Tirar la pelota a canasta.', o: Z, a: 3, why: 'Impulsas un objeto.' },
    { q: 'Atrapar un balón que te pasa un compañero.', o: Z, a: 4, why: 'Controlas un objeto que llega.' },
    { q: 'Reptar por debajo de una cuerda.', o: Z, a: 0, why: 'Es un desplazamiento, aunque sea por el suelo.' },
    { q: 'Hacer la rueda (rueda lateral).', o: Z, a: 2, why: 'Giro sobre el eje que va de delante atrás.' },
    { q: 'Parar con el pie un balón de fútbol.', o: Z, a: 4, why: 'Recepción con el pie.' }
  ], 'Acción');
};

/* 3 · mis pulsaciones */
S.pulso = function (root) {
  root.innerHTML += '<p class="muted">Ponte dos dedos en la muñeca o en el cuello y cuenta los latidos durante 15 segundos.</p><div class="ctl">' + slider('r', 'latidos en 15 s en reposo', 12, 30, 1, 20) + slider('a', 'latidos en 15 s después de correr', 20, 55, 1, 38) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var r = V(root, 'r') * 4, a = V(root, 'a') * 4; O(root, 'r', V(root, 'r')); O(root, 'a', V(root, 'a'));
    var b = '', mx = 220;
    [[r, 'reposo', CSS.c6], [a, 'tras correr', CSS.c4]].forEach(function (p, i) { var w = 320 * p[0] / mx; b += '<rect x="100" y="' + (14 + i * 44) + '" width="' + w + '" height="30" fill="' + p[2] + '" opacity=".7"/>' + T(92, 34 + i * 44, p[1], CSS.fg, 12, 'end') + T(106 + w, 34 + i * 44, p[0], CSS.fg, 12, 'start', 1); });
    $(root, '[data-svg]').innerHTML = svgw(460, 104, b);
    var z = a < 120 ? 'suave: puedes hablar sin problema' : a < 160 ? 'moderada: respiras más deprisa, pero puedes hablar' : a < 190 ? 'intensa: te cuesta hablar' : 'muy intensa: solo un rato corto';
    $(root, '[data-out]').innerHTML = 'Reposo: <b>' + r + '</b> pulsaciones por minuto (latidos × 4) · tras correr: <b>' + a + '</b><br>Intensidad <b>' + z + '</b>.' +
      '<br>El corazón ha subido <b>' + (a - r) + '</b> pulsaciones para llevar más oxígeno a los músculos.<br><span class="muted">Valores orientativos. En reposo, a tu edad, lo habitual es entre unas 70 y 100 pulsaciones por minuto.</span>'; });
};

/* 6 · juegos tradicionales */
S.juegos = function (root) {
  explorador(root, 'Juego', [
    ['El pañuelo', { c: 'Dos equipos numerados; quien sostiene el pañuelo dice un número y salen a cogerlo.', m: 'Un pañuelo', t: 'Velocidad de reacción y estrategia' }],
    ['La comba', { c: 'Dos dan a la cuerda y los demás entran a saltar al ritmo de una canción.', m: 'Una cuerda larga', t: 'Salto, ritmo y coordinación' }],
    ['Las chapas', { c: 'Se empujan chapas con el dedo por un circuito dibujado en el suelo.', m: 'Chapas y tiza', t: 'Precisión y control' }],
    ['La peonza', { c: 'Se enrolla la cuerda, se lanza la peonza y se intenta que baile el mayor tiempo.', m: 'Peonza y cuerda', t: 'Coordinación ojo-mano' }],
    ['La rayuela', { c: 'Se lanza una piedra a una casilla y se recorre el dibujo a la pata coja sin pisarla.', m: 'Tiza y una piedra', t: 'Equilibrio y salto' }],
    ['Las cuatro esquinas', { c: 'Cuatro jugadores en las esquinas cambian de sitio y el del centro intenta ocupar una.', m: 'Ninguno', t: 'Velocidad y atención' }]
  ], [['c', 'Cómo se juega'], ['m', 'Material'], ['t', 'Qué trabaja']]);
};

/* 8 · velocidad */
S.velocidad = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('d', 'Distancia', ['50 m', '60 m', '100 m', '1000 m']) + slider('t', 'tiempo (s)', 6, 400, 1, 10) + '</div><div class="out" data-out></div>';
  wire(root, function () { var d = [50, 60, 100, 1000][SV(root, 'd')], t = V(root, 't'), v = d / t; O(root, 't', t + ' s');
    $(root, '[data-out]').innerHTML = 'Velocidad media: ' + d + ' m ÷ ' + t + ' s = <b>' + E(v, 2) + ' m/s</b> · ×3,6 = <b>' + E(v * 3.6, 1) + ' km/h</b>' +
      '<br>' + (v * 3.6 < 6 ? 'Ritmo de paseo.' : v * 3.6 < 12 ? 'Trote: ritmo de carrera continua.' : v * 3.6 < 22 ? 'Carrera rápida.' : 'Muy rápido: ¡revisa el tiempo!') +
      '<br><span class="muted">En carreras cortas se sale con la «salida de pie» o agachado, y se corre sin frenar hasta pasar la meta.</span>'; });
};

/* 11 · PAS */
S.pas = function (root) {
  quiz(root, [
    { q: 'Ves a un compañero caído y lo primero que haces es…', o: ['mirar que no haya peligro para ti ni para él (Proteger)', 'moverlo enseguida', 'darle agua', 'irte'], a: 0, why: 'P de Proteger.' },
    { q: 'El número de emergencias en toda Europa es el…', o: ['112', '091', '010', '012'], a: 0, why: 'Gratuito y funciona sin saldo.' },
    { q: 'Al llamar al 112 dices…', o: ['qué pasa, dónde estás y cuántas personas hay', 'solo tu nombre', 'nada, cuelgas', 'un chiste'], a: 0, why: 'Y no cuelgas hasta que te lo digan.' },
    { q: 'Una persona se tuerce el tobillo. Lo mejor es…', o: ['reposo, frío y avisar a un adulto', 'seguir corriendo', 'masajear fuerte', 'calentar mucho'], a: 0, why: 'Frío envuelto en un paño, nunca directo.' },
    { q: 'Sangra la nariz de un compañero.', o: ['inclinar la cabeza hacia delante y apretar la nariz', 'echar la cabeza atrás', 'tumbarse boca arriba', 'sonarse fuerte'], a: 0, why: 'Así no traga sangre.' },
    { q: 'Hace mucho calor en la clase de EF.', o: ['beber agua y buscar sombra', 'correr más', 'quitarse la gorra al sol', 'no beber'], a: 0, why: 'Evita el golpe de calor.' },
    { q: 'PAS significa…', o: ['Proteger, Avisar, Socorrer', 'Parar, Andar, Saltar', 'Pedir, Agarrar, Subir', 'Pensar, Atender, Sentarse'], a: 0, why: 'El orden importa.' }
  ], 'Situación');
};
/* 8 · atletismo */
S.atletismo = function (root) {
  quiz(root, [
    { q: 'En una carrera de relevos, los corredores se pasan…', o: ['el testigo', 'un balón', 'una cuerda', 'un aro'], a: 0, why: 'Un tubo corto que se entrega en la zona de relevo.' },
    { q: 'En el salto de longitud se cae en…', o: ['un foso de arena', 'una piscina', 'el asfalto', 'una red'], a: 0, why: 'La arena amortigua la caída.' },
    { q: 'En el salto de longitud se mide hasta…', o: ['la huella más cercana a la tabla', 'la huella más lejana', 'donde caen los pies siempre', 'la mitad del foso'], a: 0, why: 'Si tocas atrás con la mano, cuenta la mano.' },
    { q: 'Antes de lanzar una pelota o jabalina de espuma…', o: ['compruebo que nadie esté delante', 'lanzo sin mirar', 'grito y lanzo', 'cierro los ojos'], a: 0, why: 'Seguridad ante todo.' },
    { q: 'Correr suave durante mucho rato es una carrera de…', o: ['resistencia', 'velocidad', 'vallas', 'relevos'], a: 0, why: 'Hay que dosificar el esfuerzo.' },
    { q: 'Una carrera de 30 metros lo más rápido posible es de…', o: ['velocidad', 'resistencia', 'marcha', 'orientación'], a: 0, why: 'Distancia corta, máxima rapidez.' },
    { q: 'Ayer saltaste 1,80 m y hoy 1,95 m. Has mejorado…', o: ['15 cm', '5 cm', '50 cm', 'nada'], a: 0, why: '1,95 − 1,80 = 0,15 m = 15 cm.' }
  ], 'Pregunta');
};

/* 10 · excursión */
S.excursion = function (root) {
  quiz(root, [
    { q: 'Vais de excursión a Sierra Espuña en junio. ¿Qué no puede faltar en la mochila?', o: ['agua, gorra y crema solar', 'un abrigo de nieve', 'una consola', 'nada'], a: 0, why: 'Con calor, hay que protegerse del sol y beber.' },
    { q: 'Ves un atajo por el monte que no es sendero.', o: ['sigo por el sendero marcado', 'cojo el atajo solo', 'me separo del grupo', 'corro monte abajo'], a: 0, why: 'Así no te pierdes ni dañas las plantas.' },
    { q: 'Has terminado el almuerzo. ¿Qué haces con el envoltorio?', o: ['lo guardo en mi bolsa', 'lo dejo bajo una piedra', 'lo entierro', 'lo tiro al barranco'], a: 0, why: 'En la naturaleza no se deja nada.' },
    { q: 'Encuentras un nido con huevos.', o: ['lo miro de lejos sin tocarlo', 'me llevo un huevo', 'lo cambio de sitio', 'hago ruido para ver al pájaro'], a: 0, why: 'Los animales no deben ser molestados.' },
    { q: 'La aguja roja de la brújula señala…', o: ['el norte', 'el sur', 'el mar', 'la casa'], a: 0, why: 'Así orientamos el mapa.' },
    { q: 'El Sol sale, más o menos, por…', o: ['el este', 'el oeste', 'el norte', 'el sur'], a: 0, why: 'Y se pone por el oeste.' },
    { q: 'Te has separado del grupo y no lo ves.', o: ['me quedo quieto, llamo y espero', 'sigo andando sin rumbo', 'me escondo', 'me voy a casa solo'], a: 0, why: 'Quedarte quieto ayuda a que te encuentren.' }
  ], 'Situación');
};
})();
