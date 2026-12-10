/* Simuladores propios de Educación Física (2.º de Primaria). Se registran en window.AE_SIMS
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

/* 1 · Simón dice */
S.simon = function (root) {
  var P = ['la cabeza', 'la nariz', 'la rodilla', 'el hombro', 'el codo', 'la oreja', 'el pie', 'la tripa'], L = ['derecha', 'izquierda'];
  var d = document.createElement('div'); root.appendChild(d); var ok = 0, n = 0;
  function draw() { var p = P[Math.floor(Math.random() * P.length)], s = Math.random() < .7, lado = '';
    if (/rodilla|oreja/.test(p)) lado = ' ' + L[Math.floor(Math.random() * 2)];
    if (/hombro|codo|pie/.test(p)) lado = ' ' + ['derecho', 'izquierdo'][Math.floor(Math.random() * 2)];
    var orden = (s ? 'Simón dice: ' : '') + 'tócate ' + p + lado + '.';
    d.innerHTML = '<p style="font-size:1.4em"><b>' + orden + '</b></p><p class="muted">¿Lo haces o no? Solo si empieza con «Simón dice».</p>' + btn('✋ Lo hago', 'data-a="1"') + btn('🙅 No lo hago', 'data-a="0"') + '<div class="out" data-out><span class="muted">Aciertos: ' + ok + ' de ' + n + '</span></div>';
    $$(d, '[data-a]').forEach(function (b) { b.addEventListener('click', function () { var bien = (b.getAttribute('data-a') === '1') === s; n++; if (bien) ok++;
      $(d, '[data-out]').innerHTML = (bien ? '✓ <b>¡Bien!</b> ' : '✗ ¡Te pillé! ') + (s ? 'Empezaba con «Simón dice»: había que hacerlo.' : 'No decía «Simón dice»: había que quedarse quieto.') + '<br><span class="muted">Aciertos: ' + ok + ' de ' + n + '</span> ' + btn('Otra →', 'data-n');
      $(d, '[data-n]').addEventListener('click', draw); }); }); }
  draw();
};

/* 2-3 · formas de moverse */
S.habilidades = function (root) {
  var Z = ['desplazamiento', 'salto', 'giro'];
  quiz(root, [
    { q: 'Correr a por la pelota.', o: Z, a: 0, why: 'Vas de un sitio a otro.' },
    { q: 'Saltar a la comba.', o: Z, a: 1, why: 'Los pies se despegan del suelo.' },
    { q: 'Dar una voltereta en la colchoneta.', o: Z, a: 2, why: 'El cuerpo da una vuelta.' },
    { q: 'Ir a la pata coja hasta la línea.', o: Z, a: 1, why: 'Saltitos con un pie.' },
    { q: 'Andar a cuatro patas como un gato.', o: Z, a: 0, why: 'Es una forma de desplazarse.' },
    { q: 'Dar vueltas como una peonza.', o: Z, a: 2, why: 'Giras sobre ti.' },
    { q: 'Reptar como una serpiente.', o: Z, a: 0, why: 'Te desplazas por el suelo.' }
  ], 'Acción');
};

/* 4 · lanzar y atrapar */
S.lanzar = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('f', 'fuerza', 1, 10, 1, 5) + slider('a', 'altura del lanzamiento', 1, 5, 1, 3) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var f = V(root, 'f'), a = V(root, 'a'); O(root, 'f', f); O(root, 'a', a);
    var dist = f * 30 * (0.6 + 0.2 * Math.min(a, 6 - a)), meta = 230, pts = [], s = '';
    for (var t = 0; t <= 1.001; t += .05) { var x = 30 + dist * t, y = 150 - a * 28 * 4 * t * (1 - t); pts.push(x.toFixed(0) + ',' + y.toFixed(0)); }
    s += '<line x1="10" y1="152" x2="390" y2="152" stroke="' + CSS.c6 + '" stroke-width="3"/><rect x="' + (meta - 20) + '" y="120" width="40" height="32" fill="none" stroke="' + CSS.c4 + '" stroke-width="3"/>' + T(meta, 112, 'cesta', CSS.c4, 12);
    s += '<polyline points="' + pts.join(' ') + '" fill="none" stroke="' + CSS.ac + '" stroke-width="2" stroke-dasharray="5 4"/><circle cx="' + (30 + dist).toFixed(0) + '" cy="146" r="7" fill="' + CSS.ac + '"/>';
    $(root, '[data-svg]').innerHTML = svgw(400, 165, s);
    var xf = 30 + dist, dentro = Math.abs(xf - meta) < 20;
    $(root, '[data-out]').innerHTML = dentro ? '✓ <b>¡Dentro de la cesta!</b> Has medido bien la fuerza.' : xf < meta ? 'Se queda corta: lanza con un poco más de fuerza.' : 'Se pasa: lanza más suave.'; });
};

/* 5 · equilibrio */
S.equilibrio = function (root) {
  quiz(root, [
    { q: 'Para mantener el equilibrio sobre un banco, abro…', o: ['los brazos', 'la boca', 'mucho los ojos', 'las piernas del todo'], a: 0, why: 'Los brazos abiertos ayudan a no caerse.' },
    { q: 'Es más fácil mantener el equilibrio…', o: ['con los dos pies', 'con un pie', 'de puntillas en un pie', 'con los ojos cerrados'], a: 0, why: 'Más apoyo, más estable.' },
    { q: 'Al andar por una línea, miro…', o: ['al frente', 'hacia atrás', 'al cielo', 'con los ojos cerrados'], a: 0, why: 'Mirar al frente ayuda.' },
    { q: 'La «estatua» es un juego de…', o: ['quedarse quieto', 'correr', 'lanzar', 'nadar'], a: 0, why: 'Hay que aguantar sin moverse.' },
    { q: 'Si me caigo en la colchoneta…', o: ['me levanto y lo intento otra vez', 'lloro y me voy', 'me enfado', 'no vuelvo a jugar'], a: 0, why: '¡Así se aprende!' },
    { q: 'Una buena postura al estar de pie es…', o: ['espalda recta y pies separados', 'encogido', 'de lado', 'de puntillas siempre'], a: 0, why: 'Estable y cómoda.' }
  ], 'Pregunta');
};

/* 7 · juegos con normas */
S.normas = function (root) {
  quiz(root, [
    { q: 'En el pilla-pilla te han tocado. ¿Qué haces?', o: ['ahora pillo yo', 'digo que no me han tocado', 'me enfado', 'me voy'], a: 0, why: 'Respetamos las normas.' },
    { q: 'Tu equipo pierde.', o: ['felicito al otro equipo', 'me enfado', 'culpo a un compañero', 'tiro el material'], a: 0, why: 'Se gana y se pierde jugando.' },
    { q: 'Un compañero nuevo quiere jugar.', o: ['le invito a jugar', 'no le dejo', 'me río de él', 'cambio de juego'], a: 0, why: 'Todos jugamos.' },
    { q: 'Al terminar la clase, el material…', o: ['lo recogemos entre todos', 'lo dejamos tirado', 'nos lo llevamos', 'lo escondemos'], a: 0, why: 'Cuidamos el material.' },
    { q: 'En un juego en equipo…', o: ['paso la pelota a todos', 'me la quedo siempre', 'solo juego con mis amigos', 'no hago nada'], a: 0, why: 'Cooperamos.' },
    { q: 'Si alguien se cae…', o: ['le ayudo a levantarse', 'sigo jugando', 'me río', 'le culpo'], a: 0, why: 'Juego limpio.' }
  ], 'Situación');
};

/* 9 · expresión corporal */
S.mimica = function (root) {
  var A = [['😀', 'alegría', 'saltamos y sonreímos'], ['😢', 'tristeza', 'andamos despacio y con la cabeza baja'], ['😠', 'enfado', 'pisamos fuerte y cerramos los puños'], ['😨', 'miedo', 'nos encogemos y temblamos'], ['😲', 'sorpresa', 'abrimos mucho los ojos y la boca'], ['🐘', 'un elefante', 'pasos lentos y pesados, con el brazo como trompa'], ['🐇', 'un conejo', 'saltitos rápidos con los pies juntos'], ['🦀', 'un cangrejo', 'andar de lado a cuatro patas']];
  root.innerHTML += '<div class="ctl">' + sel('a', '¿Qué representas?', A.map(function (x) { return x[1]; })) + '</div><div class="out" data-out></div>';
  wire(root, function () { var x = A[SV(root, 'a')]; $(root, '[data-out]').innerHTML = '<div style="font-size:3.4em">' + x[0] + '</div>Para representar <b>' + x[1] + '</b>: ' + x[2] + '.<br><span class="muted">Juega con tu familia: uno lo representa sin hablar y los demás adivinan.</span>'; });
};

/* 10 · la clase paso a paso */
S.habitos = function (root) {
  ordena(root, [['Ponerme ropa y zapatillas de deporte', '1', 'Cómodas y bien atadas.'], ['Calentar: mover las articulaciones y trotar', '2', 'El cuerpo se prepara.'], ['Jugar y moverme', '3', '¡La parte más divertida!'], ['Vuelta a la calma: andar y respirar', '4', 'El corazón se tranquiliza.'], ['Beber agua y lavarme', '5', 'Higiene después del ejercicio.']], 'Ordena los pasos de una clase de Educación Física.', true);
};

/* 12 · pedir ayuda */
S.ayuda = function (root) {
  quiz(root, [
    { q: 'Un compañero se cae y se hace daño. ¿Qué haces?', o: ['aviso a la maestra o a un adulto', 'lo dejo', 'lo muevo a la fuerza', 'me río'], a: 0, why: 'Primero avisar.' },
    { q: 'El teléfono de emergencias es el…', o: ['112', '123', '000', '999'], a: 0, why: '1-1-2: gratis y desde cualquier teléfono.' },
    { q: 'Si llamas al 112, dices…', o: ['qué pasa y dónde estás', 'un chiste', 'nada', 'tu comida favorita'], a: 0, why: 'Así pueden ayudar rápido.' },
    { q: 'Para no hacernos daño en el patio…', o: ['jugamos sin empujar', 'empujamos', 'corremos sin mirar', 'subimos a las porterías'], a: 0, why: 'Juego seguro.' },
    { q: 'Si tengo mucho calor y estoy cansado…', o: ['descanso a la sombra y bebo agua', 'sigo corriendo al sol', 'no bebo', 'me tumbo al sol'], a: 0, why: 'Cuidamos el cuerpo.' },
    { q: 'Una herida pequeña se lava con…', o: ['agua y jabón, con un adulto', 'tierra', 'saliva', 'nada'], a: 0, why: 'Limpia y con ayuda.' }
  ], 'Situación');
};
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
S.ritmo = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('b', 'velocidad', 60, 160, 2, 120) + btn('▶ Iniciar / parar', 'data-go') + '</div><div data-v></div><div class="out" data-out></div>';
  var timer = null, k = -1;
  function draw() { var c = ''; for (var i = 0; i < 8; i++) { var x = 30 + i * 52, on = i === k, fuerte = i === 0 || i === 4;
      c += '<circle cx="' + x + '" cy="45" r="' + (on ? 22 : fuerte ? 16 : 12) + '" fill="' + (fuerte ? CSS.ac : CSS.c3) + '" opacity="' + (on ? .95 : .35) + '"/>' + T(x, 50, i + 1, on ? '#fff' : CSS.fg, 14, 'middle', true); }
    $(root, '[data-v]').innerHTML = svgw(440, 90, c); }
  function info() { var b = V(root, 'b'); O(root, 'b', b); $(root, '[data-out]').innerHTML = (b < 90 ? 'Ritmo <b>lento</b>: pasos largos.' : b < 130 ? 'Ritmo <b>normal</b>: como andar.' : 'Ritmo <b>rápido</b>: ¡como correr!') + ' Da un paso en cada círculo y una palmada en los grandes.'; }
  $(root, '[data-k="b"]').addEventListener('input', function () { info(); if (timer) { clearInterval(timer); timer = null; $(root, '[data-go]').click(); } });
  $(root, '[data-go]').addEventListener('click', function () { if (timer) { clearInterval(timer); timer = null; k = -1; draw(); return; }
    timer = setInterval(function () { k = (k + 1) % 8; draw(); }, 60000 / V(root, 'b')); });
  draw(); info();
};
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
