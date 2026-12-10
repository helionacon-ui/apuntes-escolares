/* Simuladores propios de Lengua Castellana y Literatura (2.º de Primaria). Se registran en window.AE_SIMS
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

function silabas(w) {
  w = w.toLowerCase().replace(/[^a-záéíóúüñ]/g, '');
  if (!w) return [];
  var V = 'aeiouáéíóúü', FUE = 'aeoáéóíú', s = w;
  // map letters to tokens (digraphs)
  var t = [], i = 0;
  while (i < s.length) { var d = s.substr(i, 2); if (d === 'ch' || d === 'll' || d === 'rr' || ((d === 'qu' || d === 'gu') && /[eiéí]/.test(s[i + 2] || ''))) { t.push(d); i += 2; } else { t.push(s[i]); i++; } }
  // y as vowel at end of word or between consonants
  var isV = function (k) { var c = t[k]; if (c === 'y') return k === t.length - 1 || (k > 0 && V.indexOf(t[k - 1]) < 0 && !(k + 1 < t.length && V.indexOf(t[k + 1]) >= 0)); return c.length === 1 && V.indexOf(c) >= 0; };
  var strong = function (c) { return FUE.indexOf(c) >= 0; };
  // group nuclei
  var units = [], k = 0;
  while (k < t.length) {
    if (isV(k)) { var nuc = [t[k]]; k++;
      while (k < t.length && isV(k)) { var p = nuc[nuc.length - 1], c = t[k];
        if (strong(p) && strong(c)) break;
        nuc.push(c); k++; }
      units.push({ v: true, s: nuc.join('') });
    } else { units.push({ v: false, s: t[k] }); k++; }
  }
  var INS = ['pl', 'bl', 'cl', 'gl', 'fl', 'kl', 'pr', 'br', 'cr', 'gr', 'fr', 'dr', 'tr', 'kr'];
  var syl = [], cur = '', idx = [];
  for (var u = 0; u < units.length; u++) if (units[u].v) idx.push(u);
  if (!idx.length) return [w];
  for (var n = 0; n < idx.length; n++) {
    var vi = idx[n];
    if (n === 0) { cur = units.slice(0, vi + 1).map(function (x) { return x.s; }).join(''); }
    else { var cons = units.slice(idx[n - 1] + 1, vi).map(function (x) { return x.s; }), L = cons.length, cut;
      if (L <= 1) cut = 0; else if (L === 2) cut = INS.indexOf(cons.join('')) >= 0 ? 0 : 1; else if (L === 3) cut = INS.indexOf(cons[1] + cons[2]) >= 0 ? 1 : 2; else cut = 2;
      cur += cons.slice(0, cut).join(''); syl.push(cur); cur = cons.slice(cut).join('') + units[vi].s; }
  }
  cur += units.slice(idx[idx.length - 1] + 1).map(function (x) { return x.s; }).join('');
  syl.push(cur);
  return syl;
}
function tonica(w, syl) {
  for (var i = 0; i < syl.length; i++) if (/[áéíóú]/.test(syl[i])) return i;
  if (syl.length === 1) return 0;
  return /[aeiouns]$/.test(w.toLowerCase().replace(/[^a-záéíóúüñ]/g, '')) ? syl.length - 2 : syl.length - 1;
}
function quizL(root, items, titulo) {
  var i = 0, ok = 0, done = 0;
  items = items.map(function (it) { var ix = it.o.map(function (_, k) { return k; }); for (var k = ix.length - 1; k > 0; k--) { var j = Math.floor(Math.random() * (k + 1)), t = ix[k]; ix[k] = ix[j]; ix[j] = t; } return { q: it.q, o: ix.map(function (k) { return it.o[k]; }), a: ix.indexOf(it.a), why: it.why }; });
  var d = document.createElement('div'); root.appendChild(d);
  d.innerHTML = '<div data-q></div><div class="out" data-out></div>';
  function bt(t, a) { return '<button type="button" class="btn" ' + a + ' style="margin:4px 6px 4px 0">' + t + '</button>'; }
  function draw() { var it = items[i % items.length];
    $(d, '[data-q]').innerHTML = '<p><b>' + (titulo || 'Pregunta') + ' ' + (i % items.length + 1) + '/' + items.length + '.</b> ' + it.q + '</p><div>' + it.o.map(function (o, j) { return bt(esc(o), 'data-j="' + j + '"'); }).join('') + '</div>';
    $$(d, '[data-j]').forEach(function (b) { b.addEventListener('click', function () { var j = +b.getAttribute('data-j'), bien = j === it.a; done++; if (bien) ok++;
      $(d, '[data-out]').innerHTML = (bien ? '✓ <b>Correcto.</b> ' : '✗ <b>No.</b> Es <b>' + esc(it.o[it.a]) + '</b>. ') + it.why + '<br><span class="muted">Aciertos: ' + ok + ' de ' + done + '</span> ' + bt('Siguiente →', 'data-next');
      $(d, '[data-next]').addEventListener('click', function () { i++; draw(); $(d, '[data-out]').innerHTML = ''; }); }); }); }
  draw();
}

/* 1 · normas para hablar */
S.normas = function (root) {
  quizL(root, [
    { q: 'Tu compañera está hablando. ¿Qué haces?', o: ['escucho y espero mi turno', 'hablo más alto', 'me pongo a jugar', 'me voy'], a: 0, why: 'Primero escuchamos; después hablamos.' },
    { q: 'Quieres hablar en clase. ¿Qué haces?', o: ['levanto la mano', 'grito mi idea', 'interrumpo', 'me enfado'], a: 0, why: 'Así todos pueden hablar por turnos.' },
    { q: 'Entras en la panadería. ¿Qué dices primero?', o: ['buenos días', 'dame pan', 'nada', 'adiós'], a: 0, why: 'Saludar es lo primero.' },
    { q: 'Te dan un regalo. ¿Qué dices?', o: ['gracias', 'otro', 'ya lo tengo', 'nada'], a: 0, why: 'Dar las gracias es de buena educación.' },
    { q: 'Un niño nuevo habla otra lengua en casa. ¿Qué piensas?', o: ['¡qué bien, sabe dos lenguas!', 'que hable como yo', 'que se calle', 'que es raro'], a: 0, why: 'Todas las lenguas son valiosas.' },
    { q: 'Para pedir algo, decimos…', o: ['por favor', 'ya', 'rápido', 'dame'], a: 0, why: 'Pedimos con amabilidad.' }
  ], 'Situación');
};

/* 2 · abecedario */
S.abc = function (root) {
  var A = 'abcdefghijklmnñopqrstuvwxyz'.split('');
  var d = document.createElement('div'); root.appendChild(d);
  d.innerHTML = '<div style="font-size:1.25em;letter-spacing:.15em;margin:6px 0">' + A.map(function (l) { return '<span data-l="' + l + '" style="display:inline-block;padding:2px 4px;border-radius:6px">' + l + '</span>'; }).join('') + '</div><div data-q></div><div class="out" data-out></div>';
  var ok = 0, n = 0;
  function draw() { var i = 1 + Math.floor(Math.random() * (A.length - 2)), modo = Math.random() < .5 ? 'después' : 'antes', sol = modo === 'después' ? A[i + 1] : A[i - 1];
    var op = [sol]; while (op.length < 4) { var x = A[Math.floor(Math.random() * A.length)]; if (op.indexOf(x) < 0 && x !== A[i]) op.push(x); }
    op.sort();
    $$(d, '[data-l]').forEach(function (s) { s.style.background = s.getAttribute('data-l') === A[i] ? 'var(--line)' : ''; });
    $(d, '[data-q]').innerHTML = '<p>¿Qué letra va <b>' + modo + '</b> de la <b style="font-size:1.4em">' + A[i] + '</b>?</p>' + op.map(function (o) { return btn(o, 'data-o="' + o + '"'); }).join('');
    $(d, '[data-out]').innerHTML = '<span class="muted">Aciertos: ' + ok + ' de ' + n + '</span>';
    $$(d, '[data-o]').forEach(function (b) { b.addEventListener('click', function () { var bien = b.getAttribute('data-o') === sol; n++; if (bien) ok++;
      $(d, '[data-out]').innerHTML = (bien ? '✓ <b>¡Muy bien!</b> ' : '✗ Es la <b>' + sol + '</b>. ') + A[i - 1] + ' · ' + A[i] + ' · ' + A[i + 1] + '<br><span class="muted">Aciertos: ' + ok + ' de ' + n + '</span> ' + btn('Otra →', 'data-n');
      $(d, '[data-n]').addEventListener('click', draw); }); }); }
  draw();
};

/* 3 · sílabas */
S.silabas = function (root) {
  var EJ = ['casa', 'mesa', 'pelota', 'mariposa', 'sol', 'murcia', 'cartagena', 'tomate', 'limón', 'flor', 'bicicleta', 'mar'];
  root.innerHTML += '<div class="ctl">' + sel('e', 'Palabra', EJ) + '<label>o escribe <input data-k="w" style="font:inherit;width:9em" value="casa" autocomplete="off"></label></div><div class="out" data-out></div>';
  function draw() { var w = $(root, '[data-k="w"]').value.trim(), s = silabas(w), C = [CSS.ac, CSS.c4, CSS.c3, CSS.c6, CSS.c2];
    if (!s.length) { $(root, '[data-out]').innerHTML = 'Escribe una palabra.'; return; }
    $(root, '[data-out]').innerHTML = '<div style="font-size:1.8em;margin:6px 0">' + s.map(function (x, i) { return '<span style="color:' + C[i % C.length] + ';font-weight:700">' + esc(x) + '</span>'; }).join('<span class="muted"> - </span>') + '</div>' +
      'Tiene <b>' + s.length + '</b> sílaba' + (s.length > 1 ? 's' : '') + ': ' + s.map(function () { return '👏'; }).join(' ') + '<br><span class="muted">Da una palmada por cada sílaba mientras la dices.</span>'; }
  $(root, '[data-k="e"]').addEventListener('input', function () { $(root, '[data-k="w"]').value = EJ[SV(root, 'e')]; draw(); });
  $(root, '[data-k="w"]').addEventListener('input', draw); draw();
};

/* 4 · lectura */
S.lectura = function (root) {
  root.innerHTML += '<div style="border-left:4px solid var(--tc);padding:6px 12px;margin:8px 0;line-height:1.9"><b>El barco de Pablo</b><br>Pablo vive en Cartagena, cerca del puerto. El sábado fue con su abuela a ver los barcos. Había un barco muy grande y blanco. Pablo hizo un barquito de papel y lo puso en una fuente. ¡El barquito flotaba! Pablo se puso muy contento.</div><p class="muted">Texto escrito para esta guía.</p>';
  quizL(root, [
    { q: '¿Dónde vive Pablo?', o: ['en Cartagena', 'en Lorca', 'en un barco', 'en el campo'], a: 0, why: 'Lo dice la primera frase.' },
    { q: '¿Con quién fue al puerto?', o: ['con su abuela', 'con su padre', 'solo', 'con su clase'], a: 0, why: 'Fue con su abuela.' },
    { q: '¿Cómo era el barco grande?', o: ['grande y blanco', 'pequeño y rojo', 'de papel', 'viejo'], a: 0, why: 'Grande y blanco.' },
    { q: '¿Qué hizo Pablo?', o: ['un barquito de papel', 'un dibujo', 'un castillo', 'un avión'], a: 0, why: 'Hizo un barquito de papel.' },
    { q: '¿Cómo se sintió Pablo?', o: ['contento', 'triste', 'enfadado', 'cansado'], a: 0, why: 'Se puso muy contento.' }
  ], 'Pregunta');
};

/* 5 · construir frases */
S.frase = function (root) {
  var Q = { quien: ['mi perro', 'la maestra', 'mis primos', 'el pescador', 'Lucía'], que: ['juega', 'come', 'lee un cuento', 'canta', 'corre'], donde: ['en el parque', 'en casa', 'en la playa', 'en el cole', 'en el puerto'] };
  var PL = { 'mis primos': 1 };
  var VP = { juega: 'juegan', come: 'comen', 'lee un cuento': 'leen un cuento', canta: 'cantan', corre: 'corren' };
  root.innerHTML += '<div class="ctl">' + sel('quien', '¿Quién?', Q.quien) + sel('que', '¿Qué hace?', Q.que) + sel('donde', '¿Dónde?', Q.donde) + sel('tipo', 'Tipo', ['cuenta algo', 'pregunta', 'exclamación']) + '</div><div class="out" data-out></div>';
  wire(root, function () { var a = Q.quien[SV(root, 'quien')], v = Q.que[SV(root, 'que')], c = Q.donde[SV(root, 'donde')], t = SV(root, 'tipo');
    if (PL[a]) v = VP[v];
    var f = a + ' ' + v + ' ' + c; f = f.charAt(0).toUpperCase() + f.slice(1);
    var out = t === 0 ? f + '.' : t === 1 ? '¿' + f + '?' : '¡' + f + '!';
    $(root, '[data-out]').innerHTML = '<div style="font-size:1.4em;margin:6px 0">' + esc(out) + '</div>' + '<span class="muted">Empieza con <b>mayúscula</b>. ' + (t === 0 ? 'Acaba en <b>punto</b>.' : t === 1 ? 'Las preguntas llevan <b>¿ ?</b>' : 'Las exclamaciones llevan <b>¡ !</b>') + (PL[a] ? ' Si son varios, la acción también va en plural.' : '') + '</span>'; });
};

/* 6 · el nombre */
S.genero = function (root) {
  quizL(root, [
    { q: 'El femenino de «niño» es…', o: ['niña', 'niños', 'niñito', 'nene'], a: 0, why: 'Cambia la -o por -a.' },
    { q: 'El plural de «flor» es…', o: ['flores', 'flors', 'flora', 'florecita'], a: 0, why: 'Si acaba en consonante, añadimos -es.' },
    { q: 'El plural de «casa» es…', o: ['casas', 'cases', 'casita', 'casón'], a: 0, why: 'Si acaba en vocal, añadimos -s.' },
    { q: '¿Qué nombre es propio?', o: ['Cartagena', 'ciudad', 'perro', 'mesa'], a: 0, why: 'Es el nombre de una ciudad concreta: va con mayúscula.' },
    { q: '«Gato» es…', o: ['masculino y singular', 'femenino y singular', 'masculino y plural', 'femenino y plural'], a: 0, why: 'El gato: uno solo.' },
    { q: '«Las mesas» es…', o: ['femenino y plural', 'masculino y plural', 'femenino y singular', 'masculino y singular'], a: 0, why: 'Las: femenino; mesas: varias.' },
    { q: 'El femenino de «león» es…', o: ['leona', 'leóna', 'leones', 'leoncito'], a: 0, why: 'Añadimos -a y quitamos la tilde.' }
  ], 'Reto');
};

/* 7 · nombre, cómo es, acción */
S.clases = function (root) {
  var C = ['nombre (cosa, persona, animal)', 'cómo es', 'acción'];
  function q(a, b, c, k, why) { return { q: a + '<b>' + b + '</b>' + c, o: C, a: k, why: why }; }
  quizL(root, [
    q('El ', 'perro', ' ladra.', 0, 'Nombra un animal.'),
    q('La pelota es ', 'roja', '.', 1, 'Dice cómo es la pelota.'),
    q('Los niños ', 'saltan', ' en el patio.', 2, 'Dice qué hacen.'),
    q('Mi abuela hace un ', 'pastel', '.', 0, 'Nombra una cosa.'),
    q('El mar está ', 'tranquilo', '.', 1, 'Dice cómo está el mar.'),
    q('Ana ', 'pinta', ' un sol.', 2, 'Dice qué hace Ana.'),
    q('Tengo un gato ', 'pequeño', '.', 1, 'Dice cómo es el gato.'),
    q('Ayer ', 'nadamos', ' en la playa.', 2, 'Es una acción en el pasado.')
  ], 'Palabra');
};

/* 8 · ordenar la frase */
S.ordena = function (root) {
  var F = ['El gato duerme en el sofá.', 'Mi hermana come fruta.', 'Los barcos salen del puerto.', 'Hoy hace mucho sol.', 'Pedro juega al fútbol.', '¿Vienes al parque?'];
  var i = 0, d = document.createElement('div'); root.appendChild(d);
  function draw() { var f = F[i % F.length], w = f.split(' '), mez = w.slice(); 
    for (var k = mez.length - 1; k > 0; k--) { var j = Math.floor(Math.random() * (k + 1)), t = mez[k]; mez[k] = mez[j]; mez[j] = t; }
    var hecho = [];
    d.innerHTML = '<p><b>Frase ' + (i % F.length + 1) + '/' + F.length + '.</b> Pulsa las palabras en orden:</p><div data-p>' + mez.map(function (x, k) { return btn(esc(x), 'data-w="' + k + '"'); }).join('') + '</div><div style="font-size:1.35em;min-height:1.6em;margin:6px 0" data-f></div><div class="out" data-out></div>';
    $$(d, '[data-w]').forEach(function (b) { b.addEventListener('click', function () { var x = mez[+b.getAttribute('data-w')];
      if (x === w[hecho.length]) { hecho.push(x); b.disabled = true; b.style.opacity = .35; $(d, '[data-f]').textContent = hecho.join(' ');
        if (hecho.length === w.length) { $(d, '[data-out]').innerHTML = '✓ <b>¡Muy bien!</b> Empieza con mayúscula y acaba con ' + (f.slice(-1) === '?' ? 'signo de pregunta' : 'punto') + '. ' + btn('Siguiente →', 'data-n'); $(d, '[data-n]').addEventListener('click', function () { i++; draw(); }); } }
      else $(d, '[data-out]').innerHTML = 'Esa no va ahora. Piensa: ¿qué palabra viene después?'; }); }); }
  draw();
};

/* 9 · vocabulario */
S.lexico = function (root) {
  quizL(root, [
    { q: 'Lo contrario de «grande» es…', o: ['pequeño', 'alto', 'gordo', 'largo'], a: 0, why: 'Son antónimos.' },
    { q: 'Lo contrario de «día» es…', o: ['noche', 'tarde', 'sol', 'luz'], a: 0, why: 'Día y noche son contrarios.' },
    { q: '«Contento» significa lo mismo que…', o: ['alegre', 'triste', 'cansado', 'enfadado'], a: 0, why: 'Son sinónimos.' },
    { q: 'El diminutivo de «casa» es…', o: ['casita', 'casona', 'casas', 'caserío'], a: 0, why: 'Con -ita decimos que es pequeña. En Murcia también decimos «casica».' },
    { q: '¿Qué palabra es de la familia de «pan»?', o: ['panadero', 'pantalón', 'pantalla', 'panda'], a: 0, why: 'El panadero hace pan.' },
    { q: '¿Qué palabra va primero en el diccionario?', o: ['árbol', 'bota', 'cama', 'dedo'], a: 0, why: 'Empieza por a.' },
    { q: 'Lo contrario de «abrir» es…', o: ['cerrar', 'subir', 'entrar', 'mirar'], a: 0, why: 'Son contrarios.' }
  ], 'Reto');
};

/* 10 · ortografía */
S.orto = function (root) {
  quizL(root, [
    { q: 'Completa: ___eso (para el bocadillo)', o: ['que', 'ke', 'qe', 'ce'], a: 0, why: 'Con e e i usamos «que», «qui».' },
    { q: 'Completa: ___sa (donde vives)', o: ['ca', 'ka', 'qa', 'cua'], a: 0, why: 'Con a, o, u usamos «ca», «co», «cu».' },
    { q: 'Completa: pe___o (el animal que ladra)', o: ['rr', 'r', 'rrr', 'l'], a: 0, why: 'Entre vocales, el sonido fuerte se escribe rr.' },
    { q: 'Completa: ca___o (donde crece el trigo)', o: ['mp', 'np', 'nb', 'mm'], a: 0, why: 'Antes de p y b se escribe m.' },
    { q: 'Completa: ___uitarra', o: ['g', 'j', 'gü', 'k'], a: 0, why: 'Con e, i: «gue», «gui». La u no suena.' },
    { q: '¿Cuál está bien escrita?', o: ['Me llamo Sara.', 'me llamo sara.', 'Me llamo sara', 'me llamo Sara'], a: 0, why: 'Mayúscula al empezar y en los nombres; punto al final.' },
    { q: 'Completa: ___atón (el animal)', o: ['r', 'rr', 'l', 'rh'], a: 0, why: 'Al principio de palabra se escribe una sola r, aunque suene fuerte.' }
  ], 'Palabra');
};

/* 12 · adivinanzas y rimas */
S.adivinanzas = function (root) {
  quizL(root, [
    { q: 'Tengo agujas y no sé coser, tengo números y no sé leer. ¿Qué soy?', o: ['el reloj', 'el libro', 'la regla', 'el teléfono'], a: 0, why: 'El reloj tiene agujas y números.' },
    { q: 'Salgo de día, me escondo de noche, doy luz y calor. ¿Qué soy?', o: ['el sol', 'la luna', 'una vela', 'una nube'], a: 0, why: 'El sol da luz y calor de día.' },
    { q: 'Soy salada y muy grande, los barcos navegan en mí. ¿Qué soy?', o: ['el mar', 'un río', 'una piscina', 'un vaso'], a: 0, why: 'El agua del mar es salada.' },
    { q: '¿Qué palabra rima con «ratón»?', o: ['camión', 'gato', 'queso', 'casa'], a: 0, why: 'Ra-tón, ca-mión: terminan igual.' },
    { q: '¿Qué palabra rima con «estrella»?', o: ['botella', 'luna', 'cielo', 'noche'], a: 0, why: 'Estr-ella, bot-ella.' },
    { q: 'Un trabalenguas es…', o: ['una frase difícil de decir rápido', 'un cuento largo', 'una canción triste', 'un dibujo'], a: 0, why: 'Juega con sonidos parecidos.' }
  ], 'Reto');
};

/* 11 · partes del cuento */
S.cuento = function (root) {
  var P = ['principio', 'problema', 'final'];
  root.innerHTML += '<div style="border-left:4px solid var(--tc);padding:6px 12px;margin:8px 0;line-height:1.8"><b>La tortuga del Mar Menor</b><br>Había una vez una tortuga llamada Lola que vivía tranquila entre las praderas de algas del Mar Menor. ' +
    'Un día de verano, se enredó en una bolsa de plástico y no podía nadar. Por más que tiraba, la bolsa la apretaba cada vez más. ' +
    'Entonces pasó una niña en kayak con su padre, la vio y llamaron al centro de recuperación de fauna. Unos biólogos liberaron a Lola, que volvió nadando feliz. Desde ese día, la niña recoge cada plástico que ve en la playa.</div>';
  quizL(root, [
    { q: '«Había una vez una tortuga llamada Lola que vivía tranquila…»', o: P, a: 0, why: 'Presenta al personaje y el lugar.' },
    { q: '«Un día de verano, se enredó en una bolsa de plástico…»', o: P, a: 1, why: 'Aparece el problema.' },
    { q: '«Unos biólogos liberaron a Lola, que volvió nadando feliz.»', o: P, a: 2, why: 'Se resuelve el problema.' },
    { q: '¿Quién es la protagonista?', o: ['la tortuga Lola', 'el padre', 'los biólogos', 'la bolsa'], a: 0, why: 'La historia gira en torno a ella.' },
    { q: '¿Dónde ocurre la historia?', o: ['en el Mar Menor', 'en Sierra Espuña', 'en un río', 'en un acuario'], a: 0, why: 'Lo dice el planteamiento.' },
    { q: '¿Qué enseñanza deja el cuento?', o: ['no hay que dejar plásticos en el mar', 'las tortugas son lentas', 'el kayak es divertido', 'el verano es largo'], a: 0, why: 'La niña recoge plásticos desde entonces.' }
  ], 'Pregunta');
};
})();
