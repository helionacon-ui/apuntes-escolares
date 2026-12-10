/* Simuladores propios de Inglés de 2.º de Primaria. Se registran en window.AE_SIMS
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



function speak(t) { if (!window.speechSynthesis) return false; var u = new SpeechSynthesisUtterance(t); u.lang = 'en-GB'; u.rate = .85; speechSynthesis.cancel(); speechSynthesis.speak(u); return true; }


/* escuchar y elegir: items [{e, w, o:[...]}] (la correcta es w) */
function pick(root, items, titulo) {
  var i = 0, ok = 0, n = 0, d = document.createElement('div'); root.appendChild(d);
  items = items.slice().sort(function () { return Math.random() - .5; });
  function draw() { var it = items[i % items.length], op = [it.w].concat(it.o).sort(function () { return Math.random() - .5; });
    d.innerHTML = '<p><b>' + titulo + ' ' + (i % items.length + 1) + '/' + items.length + '.</b> What is it? ' + btn('🔊 Listen', 'data-say') + '</p><div style="font-size:4em;line-height:1.2;text-align:center">' + it.e + '</div><div>' + op.map(function (o) { return btn(esc(o), 'data-o="' + esc(o) + '"'); }).join('') + '</div><div class="out" data-out></div>';
    $(d, '[data-say]').addEventListener('click', function () { if (!speak(it.w)) $(d, '[data-out]').innerHTML = 'Tu navegador no tiene voz: lee las palabras.'; });
    $$(d, '[data-o]').forEach(function (b) { b.addEventListener('click', function () { var bien = b.getAttribute('data-o') === esc(it.w); n++; if (bien) ok++; speak(it.w);
      $(d, '[data-out]').innerHTML = (bien ? '✓ <b>Well done!</b> ' : '✗ It’s <b>' + esc(it.w) + '</b>. ') + (it.es ? '<span class="muted">(' + it.es + ')</span> ' : '') + '<br><span class="muted">Aciertos: ' + ok + ' de ' + n + '</span> ' + btn('Next →', 'data-n');
      $(d, '[data-n]').addEventListener('click', function () { i++; draw(); }); }); }); }
  draw();
}

/* 1 · hello */
S.hello = function (root) {
  quiz(root, [
    { q: 'Por la mañana dices…', o: ['Good morning!', 'Good night!', 'Goodbye!', 'Thank you!'], a: 0, why: 'Good morning = buenos días.' },
    { q: '«What’s your name?» Respondes…', o: ['I’m Lucía.', 'I’m fine.', 'I’m seven.', 'Bye!'], a: 0, why: 'Dices tu nombre.' },
    { q: '«How are you?» Respondes…', o: ['I’m fine, thank you.', 'I’m Pablo.', 'Hello!', 'Seven.'], a: 0, why: 'Fine = bien.' },
    { q: '«How old are you?» Respondes…', o: ['I’m seven.', 'I’m fine.', 'I’m Ana.', 'Good night.'], a: 0, why: 'Old = edad.' },
    { q: 'Al irte dices…', o: ['Goodbye!', 'Hello!', 'Please!', 'Good morning!'], a: 0, why: 'Goodbye = adiós.' },
    { q: 'Te dan un regalo. Dices…', o: ['Thank you!', 'Sorry!', 'Hello!', 'Please!'], a: 0, why: 'Thank you = gracias.' }
  ], 'Situación');
};

/* 2 · números 1-20 */
var NUM = [['1','one'],['2','two'],['3','three'],['4','four'],['5','five'],['6','six'],['7','seven'],['8','eight'],['9','nine'],['10','ten'],['11','eleven'],['12','twelve'],['13','thirteen'],['15','fifteen'],['18','eighteen'],['20','twenty']];
S.numeros = function (root) {
  var i = Math.floor(Math.random() * NUM.length), ok = 0, n = 0, d = document.createElement('div'); root.appendChild(d);
  function draw() { var sol = NUM[i], op = [sol]; while (op.length < 4) { var x = NUM[Math.floor(Math.random() * NUM.length)]; if (op.indexOf(x) < 0) op.push(x); } op.sort(function (a, b) { return a[0] - b[0]; });
    d.innerHTML = '<p>' + btn('🔊 Listen', 'data-say') + ' Escucha y pulsa el número.</p><div>' + op.map(function (o) { return '<button type="button" class="btn" data-o="' + o[0] + '" style="font-size:1.6em;min-width:2.4em;margin:4px">' + o[0] + '</button>'; }).join('') + '</div><div class="out" data-out></div>';
    $(d, '[data-say]').addEventListener('click', function () { if (!speak(sol[1])) $(d, '[data-out]').innerHTML = 'Tu navegador no tiene voz. Lee: <b>' + sol[1] + '</b>'; });
    $$(d, '[data-o]').forEach(function (b) { b.addEventListener('click', function () { var bien = b.getAttribute('data-o') === sol[0]; n++; if (bien) ok++;
      $(d, '[data-out]').innerHTML = (bien ? '✓ <b>Great!</b> ' : '✗ It’s <b>' + sol[0] + '</b>. ') + sol[0] + ' = <i>' + sol[1] + '</i><br><span class="muted">Aciertos: ' + ok + ' de ' + n + '</span> ' + btn('Next →', 'data-n');
      $(d, '[data-n]').addEventListener('click', function () { i = Math.floor(Math.random() * NUM.length); draw(); }); }); }); }
  draw();
};

/* 3 · colours */
S.colours = function (root) {
  var C = [['red', '#d62828', 'rojo'], ['blue', '#1d4ed8', 'azul'], ['yellow', '#facc15', 'amarillo'], ['green', '#16a34a', 'verde'], ['orange', '#f97316', 'naranja'], ['pink', '#f472b6', 'rosa'], ['purple', '#7e22ce', 'morado'], ['brown', '#7c4a21', 'marrón'], ['black', '#111111', 'negro'], ['white', '#ffffff', 'blanco'], ['grey', '#9ca3af', 'gris']];
  root.innerHTML += '<div data-c style="display:flex;flex-wrap:wrap;gap:8px;margin:8px 0">' + C.map(function (c, k) { return '<button type="button" data-k="' + k + '" aria-label="' + c[0] + '" style="width:58px;height:58px;border-radius:12px;border:2px solid var(--line);background:' + c[1] + ';cursor:pointer"></button>'; }).join('') + '</div><div class="out" data-out>Pulsa un color.</div>';
  $$(root, '[data-c] button').forEach(function (b) { b.addEventListener('click', function () { var c = C[+b.getAttribute('data-k')]; speak(c[0]);
    $(root, '[data-out]').innerHTML = '<span style="display:inline-block;width:1.2em;height:1.2em;border-radius:4px;vertical-align:middle;border:1px solid var(--line);background:' + c[1] + '"></span> <b style="font-size:1.6em">' + c[0] + '</b> <span class="muted">= ' + c[2] + '</span><br>It’s <b>' + c[0] + '</b>!'; }); });
};

/* 4 · school things */
S.school = function (root) {
  pick(root, [
    { e: '✏️', w: 'pencil', o: ['book', 'chair'], es: 'lápiz' },
    { e: '📕', w: 'book', o: ['pen', 'bag'], es: 'libro' },
    { e: '🎒', w: 'schoolbag', o: ['ruler', 'table'], es: 'mochila' },
    { e: '📏', w: 'ruler', o: ['rubber', 'pencil'], es: 'regla' },
    { e: '🖍️', w: 'crayon', o: ['chair', 'book'], es: 'cera' },
    { e: '✂️', w: 'scissors', o: ['glue', 'pen'], es: 'tijeras' },
    { e: '🪑', w: 'chair', o: ['table', 'door'], es: 'silla' }
  ], 'Classroom');
};

/* 5 · family */
S.family = function (root) {
  pick(root, [
    { e: '👩', w: 'mum', o: ['dad', 'brother'], es: 'mamá' },
    { e: '👨', w: 'dad', o: ['sister', 'grandma'], es: 'papá' },
    { e: '👵', w: 'grandma', o: ['mum', 'baby'], es: 'abuela' },
    { e: '👴', w: 'grandpa', o: ['dad', 'brother'], es: 'abuelo' },
    { e: '👦', w: 'brother', o: ['sister', 'grandpa'], es: 'hermano' },
    { e: '👧', w: 'sister', o: ['brother', 'mum'], es: 'hermana' },
    { e: '👶', w: 'baby', o: ['grandma', 'dad'], es: 'bebé' }
  ], 'Family');
};

/* 6 · body */
S.body = function (root) {
  pick(root, [
    { e: '👀', w: 'eyes', o: ['ears', 'hands'], es: 'ojos' },
    { e: '👂', w: 'ear', o: ['nose', 'foot'], es: 'oreja' },
    { e: '👃', w: 'nose', o: ['mouth', 'leg'], es: 'nariz' },
    { e: '👄', w: 'mouth', o: ['head', 'arm'], es: 'boca' },
    { e: '✋', w: 'hand', o: ['foot', 'eye'], es: 'mano' },
    { e: '🦶', w: 'foot', o: ['hand', 'nose'], es: 'pie' },
    { e: '🦵', w: 'leg', o: ['arm', 'ear'], es: 'pierna' }
  ], 'Body');
};

/* 7 · animals */
S.animals = function (root) {
  pick(root, [
    { e: '🐶', w: 'dog', o: ['cat', 'fish'], es: 'perro' },
    { e: '🐱', w: 'cat', o: ['dog', 'bird'], es: 'gato' },
    { e: '🐟', w: 'fish', o: ['frog', 'horse'], es: 'pez' },
    { e: '🐦', w: 'bird', o: ['fish', 'cow'], es: 'pájaro' },
    { e: '🐴', w: 'horse', o: ['cow', 'duck'], es: 'caballo' },
    { e: '🐮', w: 'cow', o: ['horse', 'sheep'], es: 'vaca' },
    { e: '🐢', w: 'turtle', o: ['frog', 'dolphin'], es: 'tortuga' },
    { e: '🐬', w: 'dolphin', o: ['fish', 'turtle'], es: 'delfín' }
  ], 'Animal');
};

/* 8 · food */
S.food = function (root) {
  var F = [['🍎', 'apples'], ['🍌', 'bananas'], ['🍕', 'pizza'], ['🥛', 'milk'], ['🍅', 'tomatoes'], ['🍊', 'oranges'], ['🍞', 'bread'], ['🧀', 'cheese']];
  root.innerHTML += '<div class="ctl">' + sel('f', 'Food', F.map(function (f) { return f[1]; })) + sel('l', '¿Te gusta?', ['👍 sí', '👎 no']) + '</div><div class="out" data-out></div>';
  wire(root, function () { var f = F[SV(root, 'f')], l = SV(root, 'l') === 0, s = 'I ' + (l ? 'like' : 'don’t like') + ' ' + f[1] + '.';
    $(root, '[data-out]').innerHTML = '<div style="font-size:3em">' + f[0] + '</div><b style="font-size:1.4em">' + s + '</b> ' + btn('🔊', 'data-say') + '<br><span class="muted">' + (l ? 'I like = me gusta.' : 'I don’t like = no me gusta.') + '</span>';
    $(root, '[data-say]').addEventListener('click', function () { speak(s); }); });
};

/* 9 · toys */
S.toys = function (root) {
  pick(root, [
    { e: '⚽', w: 'ball', o: ['doll', 'kite'], es: 'pelota' },
    { e: '🪁', w: 'kite', o: ['car', 'ball'], es: 'cometa' },
    { e: '🚗', w: 'car', o: ['train', 'bike'], es: 'coche' },
    { e: '🚂', w: 'train', o: ['plane', 'car'], es: 'tren' },
    { e: '🚲', w: 'bike', o: ['kite', 'doll'], es: 'bici' },
    { e: '🧸', w: 'teddy bear', o: ['ball', 'train'], es: 'osito de peluche' },
    { e: '🪀', w: 'yo-yo', o: ['kite', 'bike'], es: 'yoyó' }
  ], 'Toy');
};

/* 10 · clothes and weather */
S.weather = function (root) {
  var W = [['☀️', 'It’s sunny.', 'T-shirt, shorts and a cap', 'soleado'], ['🌧️', 'It’s rainy.', 'a raincoat and boots', 'lluvioso'], ['❄️', 'It’s snowy.', 'a coat, a scarf and gloves', 'nieva'], ['💨', 'It’s windy.', 'a jacket', 'hace viento'], ['☁️', 'It’s cloudy.', 'a jumper', 'nublado'], ['🥶', 'It’s cold.', 'a coat and a hat', 'hace frío']];
  root.innerHTML += '<div class="ctl">' + sel('w', 'Weather', W.map(function (w) { return w[1]; })) + '</div><div class="out" data-out></div>';
  wire(root, function () { var w = W[SV(root, 'w')];
    $(root, '[data-out]').innerHTML = '<div style="font-size:3em">' + w[0] + '</div><b style="font-size:1.3em">' + w[1] + '</b> <span class="muted">(' + w[3] + ')</span> ' + btn('🔊', 'data-say') + '<br>I’m wearing <b>' + w[2] + '</b>.';
    $(root, '[data-say]').addEventListener('click', function () { speak(w[1] + ' I am wearing ' + w[2] + '.'); }); });
};

/* 11 · house */
S.house = function (root) {
  pick(root, [
    { e: '🛏️', w: 'bedroom', o: ['kitchen', 'garden'], es: 'dormitorio: aquí duermo' },
    { e: '🍳', w: 'kitchen', o: ['bathroom', 'bedroom'], es: 'cocina: aquí cocinamos' },
    { e: '🛁', w: 'bathroom', o: ['living room', 'kitchen'], es: 'cuarto de baño' },
    { e: '🛋️', w: 'living room', o: ['bathroom', 'garden'], es: 'salón' },
    { e: '🌳', w: 'garden', o: ['bedroom', 'kitchen'], es: 'jardín' }
  ], 'Room');
};

/* 12 · days and seasons */
S.days = function (root) {
  quiz(root, [
    { q: 'The day after Monday is…', o: ['Tuesday', 'Sunday', 'Friday', 'Wednesday'], a: 0, why: 'Monday, Tuesday, Wednesday…' },
    { q: 'There is no school on…', o: ['Saturday', 'Monday', 'Tuesday', 'Thursday'], a: 0, why: 'Saturday and Sunday: the weekend.' },
    { q: 'It’s hot. It’s…', o: ['summer', 'winter', 'autumn', 'Monday'], a: 0, why: 'Summer = verano.' },
    { q: 'Flowers grow in…', o: ['spring', 'winter', 'autumn', 'night'], a: 0, why: 'Spring = primavera.' },
    { q: 'Christmas is in…', o: ['winter', 'summer', 'spring', 'autumn'], a: 0, why: 'En diciembre, invierno en España.' },
    { q: 'How many days are there in a week?', o: ['seven', 'five', 'twelve', 'four'], a: 0, why: 'Seven days.' }
  ], 'Question');
};
})();
