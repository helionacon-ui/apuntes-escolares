/* Simuladores propios de Inglés de 3.º de Primaria. Se registran en window.AE_SIMS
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


/* 1 · be / have got */

/* 1 · be / have got */
S.tobe = function (root) {
  quiz(root, [
    { q: 'My name ___ Lucía. I ___ 9.', o: ['is / am', 'are / have', 'is / have', 'am / is'], a: 0, why: 'La edad se dice con be: I am 9.' },
    { q: 'I ___ got a dog.', o: ['have', 'has', 'am', 'is'], a: 0, why: 'I → have got.' },
    { q: 'We ___ from Cartagena.', o: ['are', 'is', 'am', 'have'], a: 0, why: 'We → are.' },
    { q: 'He ___ got a sister.', o: ['has', 'have', 'is', 'are'], a: 0, why: 'He → has got.' },
    { q: 'This is my mum. ___ name is Rosa.', o: ['Her', 'His', 'My', 'Your'], a: 0, why: 'De ella: her.' },
    { q: 'This is my dad. ___ name is Juan.', o: ['His', 'Her', 'My', 'Your'], a: 0, why: 'De él: his.' },
    { q: 'They ___ my cousins.', o: ['are', 'is', 'am', 'has'], a: 0, why: 'They → are.' }
  ], 'Pregunta');
};

/* 2 · números con voz */
var NUM = [['12', 'twelve'], ['13', 'thirteen'], ['30', 'thirty'], ['15', 'fifteen'], ['50', 'fifty'], ['21', 'twenty-one'], ['47', 'forty-seven'], ['68', 'sixty-eight'], ['99', 'ninety-nine'], ['100', 'one hundred'], ['80', 'eighty'], ['14', 'fourteen']];
S.numeros = function (root) {
  var i = Math.floor(Math.random() * NUM.length), ok = 0, done = 0;
  root.innerHTML += '<div class="ctl">' + btn('🔊 Escuchar', 'data-say') + btn('Otro →', 'data-n') + '</div><p class="muted">Escribe con cifras el número que oyes, o pulsa «Ver».</p><input data-k="r" inputmode="numeric" style="font:inherit;padding:6px;width:8em" autocomplete="off"> ' + btn('Comprobar', 'data-chk') + btn('Ver', 'data-ver') + '<div class="out" data-out></div>';
  var inp = $(root, '[data-k="r"]');
  function norm(s) { return s.toLowerCase().replace(/\s+/g, ' ').trim(); }
  $(root, '[data-say]').addEventListener('click', function () { if (!speak(NUM[i][1])) $(root, '[data-out]').innerHTML = 'Tu navegador no tiene voz sintética: pulsa «Ver».'; });
  $(root, '[data-chk]').addEventListener('click', function () { var b = norm(inp.value) === norm(NUM[i][0]) || norm(inp.value) === norm(NUM[i][1]); done++; if (b) ok++;
    $(root, '[data-out]').innerHTML = (b ? '✓ <b>Correct!</b> ' : '✗ Era <b>' + NUM[i][0] + '</b> ') + '= <i>' + NUM[i][1] + '</i>. <span class="muted">Aciertos: ' + ok + ' de ' + done + '</span>'; });
  $(root, '[data-ver]').addEventListener('click', function () { $(root, '[data-out]').innerHTML = '<b>' + NUM[i][0] + '</b> = <i>' + NUM[i][1] + '</i>'; });
  $(root, '[data-n]').addEventListener('click', function () { i = (i + 1 + Math.floor(Math.random() * (NUM.length - 1))) % NUM.length; inp.value = ''; $(root, '[data-out]').innerHTML = ''; });
};

/* 3 · in, on, under, next to (clase) */
S.prep = function (root) {
  var P = [['in', 'dentro de'], ['on', 'encima de'], ['under', 'debajo de'], ['next to', 'al lado de'], ['behind', 'detrás de']];
  var X = [['The pencil is ___ the pencil case.', 0], ['The book is ___ the desk.', 1], ['The bag is ___ the chair.', 2], ['The bin is ___ the door.', 3], ['The ball is ___ the box.', 0], ['The cat is ___ the table.', 2], ['The map is ___ the wall.', 1], ['The teacher is ___ her desk.', 4]];
  var i = 0, ok = 0, n = 0, d = document.createElement('div'); root.appendChild(d);
  function draw() { var it = X[i % X.length];
    d.innerHTML = '<p><b>' + (i % X.length + 1) + '/' + X.length + '.</b> ' + it[0] + '</p>' + P.map(function (p, j) { return btn(p[0], 'data-a="' + j + '"'); }).join('') + '<div class="out" data-out></div>';
    $$(d, '[data-a]').forEach(function (b) { b.addEventListener('click', function () { var a = +b.getAttribute('data-a'), bien = a === it[1], f = it[0].replace('___', P[it[1]][0]); n++; if (bien) ok++;
      $(d, '[data-out]').innerHTML = (bien ? '✓ <b>Yes!</b> ' : '✗ <b>No.</b> ') + '<b>' + esc(f) + '</b> <span class="muted">(' + P[it[1]][0] + ' = ' + P[it[1]][1] + ')</span><br><span class="muted">Score: ' + ok + '/' + n + '</span> ' + btn('Next →', 'data-n');
      speak(f);
      $(d, '[data-n]').addEventListener('click', function () { i++; draw(); }); }); }); }
  draw();
};

/* 4 · cuerpo: have got / has got */
S.body = function (root) {
  quiz(root, [
    { q: 'A spider ___ got eight legs.', o: ['has', 'have', 'is', 'are'], a: 0, why: 'It → has got.' },
    { q: 'I ___ got brown eyes.', o: ['have', 'has', 'am', 'is'], a: 0, why: 'I → have got.' },
    { q: 'My sister has got long ___.', o: ['hair', 'hairs', 'hand', 'nose'], a: 0, why: 'Hair (pelo de la cabeza) no lleva -s.' },
    { q: 'We have got ten ___.', o: ['fingers', 'finger', 'eye', 'mouth'], a: 0, why: 'Plural: fingers.' },
    { q: '___ your dad got a beard? — Yes, he has.', o: ['Has', 'Have', 'Is', 'Does'], a: 0, why: 'Pregunta: Has he got…?' },
    { q: 'My grandad ___ got curly hair. It’s straight.', o: ['hasn’t', 'haven’t', 'isn’t', 'doesn’t'], a: 0, why: 'Negativa: hasn’t got.' },
    { q: 'You hear with your…', o: ['ears', 'eyes', 'feet', 'knees'], a: 0, why: 'Ears = orejas, oídos.' }
  ], 'Body');
};

/* 5 · present simple: tercera persona */
var VB = [['get up', 'gets up', 'regla general: + -s'], ['play', 'plays', 'regla general: + -s'], ['watch TV', 'watches TV', 'acaba en -ch: + -es'], ['go to school', 'goes to school', 'acaba en -o: + -es'], ['have breakfast', 'has breakfast', 'irregular'], ['brush my teeth', 'brushes my teeth', 'acaba en -sh: + -es'], ['do homework', 'does homework', 'acaba en -o: + -es']];
var SJ = ['I', 'You', 'He', 'She', 'We', 'They'];
S.routine = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('s', 'Who?', SJ, 2) + sel('v', 'What?', VB.map(function (v) { return v[0]; })) + sel('h', 'When?', ['at 8 o’clock', 'every day', 'in the morning', 'after school']) + btn('🔊 Listen', 'data-l') + '</div><div class="out" data-out></div>';
  function frase() { var s = SJ[SV(root, 's')], v = VB[SV(root, 'v')], h = ['at 8 o’clock', 'every day', 'in the morning', 'after school'][SV(root, 'h')], tres = s === 'He' || s === 'She', vb = tres ? v[1] : v[0];
    vb = vb.replace('my teeth', { I: 'my', You: 'your', He: 'his', She: 'her', We: 'our', They: 'their' }[s] + ' teeth');
    return [s + ' ' + vb + ' ' + h + '.', tres ? 'He / she: ' + v[2] + '.' : 'Con ' + s + ' el verbo no cambia.']; }
  wire(root, function () { var f = frase(); $(root, '[data-out]').innerHTML = '<span style="font-size:1.3em"><b>' + esc(f[0]) + '</b></span><br><span class="muted">' + f[1] + '</span>'; });
  $(root, '[data-l]').addEventListener('click', function () { speak(frase()[0]); });
};

/* 6 · gustos */
S.likes = function (root) {
  quiz(root, [
    { q: 'I ___ oranges. They’re delicious!', o: ['like', 'likes', 'liking', 'am like'], a: 0, why: 'I → like.' },
    { q: 'My brother ___ fish.', o: ['likes', 'like', 'liking', 'is like'], a: 0, why: 'He → likes, con -s.' },
    { q: '___ you like tomatoes? — Yes, I do.', o: ['Do', 'Does', 'Are', 'Have'], a: 0, why: 'Pregunta con you: Do…?' },
    { q: 'I ___ like milk. 😝', o: ['don’t', 'doesn’t', 'not', 'isn’t'], a: 0, why: 'Negativa con I: don’t like.' },
    { q: 'Does she like pizza? — Yes, she ___.', o: ['does', 'do', 'is', 'likes'], a: 0, why: 'Respuesta corta: Yes, she does.' },
    { q: 'Can I have some water, ___?', o: ['please', 'thanks', 'sorry', 'hello'], a: 0, why: 'Para pedir: please.' },
    { q: 'An apple, a banana and ___ orange.', o: ['an', 'a', 'the two', 'some'], a: 0, why: 'Delante de vocal: an.' }
  ], 'Food');
};

/* 7 · there is / there are */
var CASA = [['bed', 'beds'], ['sofa', 'sofas'], ['window', 'windows'], ['chair', 'chairs'], ['lamp', 'lamps'], ['plant', 'plants'], ['table', 'tables']];
var NUMS = ['no', 'one', 'two', 'three', 'four', 'five'];
S.thereis = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('c', 'Cosa', CASA.map(function (x) { return x[0]; })) + sel('n', '¿Cuántos?', ['0', '1', '2', '3', '4', '5'], 1) + sel('r', 'Habitación', ['in the bedroom', 'in the living room', 'in the kitchen']) + sel('t', 'Frase', ['afirmativa', 'pregunta']) + btn('🔊', 'data-l') + '</div><div class="out" data-out></div>';
  function frase() { var c = CASA[SV(root, 'c')], n = SV(root, 'n'), r = ['in the bedroom', 'in the living room', 'in the kitchen'][SV(root, 'r')], t = SV(root, 't'), s, ex;
    if (t === 1) { s = n === 1 ? 'Is there a ' + c[0] + ' ' + r + '? — Yes, there is.' : 'Are there any ' + c[1] + ' ' + r + '? — ' + (n ? 'Yes, there are ' + NUMS[n] + '.' : 'No, there aren’t.'); ex = n === 1 ? 'Pregunta en singular: Is there a…?' : 'Pregunta en plural: Are there any…?'; }
    else if (n === 0) { s = 'There aren’t any ' + c[1] + ' ' + r + '.'; ex = 'Ninguno: there aren’t any + plural.'; }
    else if (n === 1) { s = 'There is a ' + c[0] + ' ' + r + '.'; ex = 'Uno: there is (there’s) a + singular.'; }
    else { s = 'There are ' + NUMS[n] + ' ' + c[1] + ' ' + r + '.'; ex = 'Varios: there are + plural (con -s).'; }
    return [s, ex]; }
  wire(root, function () { var f = frase(); $(root, '[data-out]').innerHTML = '<span style="font-size:1.25em"><b>' + esc(f[0]) + '</b></span><br><span class="muted">' + f[1] + '</span>'; });
  $(root, '[data-l]').addEventListener('click', function () { speak(frase()[0]); });
};

/* 8 · can */
S.can = function (root) {
  var A = [['A dolphin', 'swim', 1], ['A dolphin', 'walk', 0], ['A seagull', 'fly', 1], ['A penguin', 'fly', 0], ['A tortoise', 'run fast', 0], ['A parrot', 'talk', 1], ['A fish', 'climb trees', 0], ['A monkey', 'climb trees', 1], ['A horse', 'jump', 1], ['A snake', 'walk', 0]];
  var i = 0, ok = 0, n = 0, d = document.createElement('div'); root.appendChild(d);
  function draw() { var it = A[i % A.length];
    d.innerHTML = '<p><b>' + (i % A.length + 1) + '/' + A.length + '.</b> ' + it[0] + ' ___ ' + it[1] + '.</p>' + btn('can', 'data-a="1"') + btn('can’t', 'data-a="0"') + btn('🔊', 'data-s') + '<div class="out" data-out></div>';
    $(d, '[data-s]').addEventListener('click', function () { speak(it[0] + (it[2] ? ' can ' : ' can’t ') + it[1] + '.'); });
    $$(d, '[data-a]').forEach(function (b) { b.addEventListener('click', function () { var a = +b.getAttribute('data-a'), bien = a === it[2]; n++; if (bien) ok++;
      var f = it[0] + ' <b>' + (it[2] ? 'can' : 'can’t') + '</b> ' + it[1] + '.';
      $(d, '[data-out]').innerHTML = (bien ? '✓ <b>Yes!</b> ' : '✗ <b>No.</b> ') + f + '<br><span class="muted">Score: ' + ok + '/' + n + '</span> ' + btn('Next →', 'data-n');
      speak(it[0] + (it[2] ? ' can ' : ' can’t ') + it[1] + '.');
      $(d, '[data-n]').addEventListener('click', function () { i++; draw(); }); }); }); }
  draw();
};

/* 9 · ropa y tiempo: present continuous */
var ROPA = ['a T-shirt', 'shorts', 'a coat', 'a hat', 'sandals', 'a scarf', 'boots', 'a jumper'];
var TIEMPO = [["It’s sunny", 'hot'], ["It’s rainy", 'wet'], ["It’s snowy", 'cold'], ["It’s windy", 'cool']];
S.now = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('s', 'Who?', ['I', 'He', 'She', 'We', 'They']) + sel('r', 'Wearing', ROPA) + sel('w', 'Weather', TIEMPO.map(function (x) { return x[0]; })) + btn('🔊', 'data-l') + '</div><div class="out" data-out></div>';
  function frase() { var s = ['I', 'He', 'She', 'We', 'They'][SV(root, 's')], be = s === 'I' ? 'am' : (s === 'He' || s === 'She') ? 'is' : 'are', w = TIEMPO[SV(root, 'w')];
    return [w[0] + ' today. ' + s + ' ' + be + ' wearing ' + ROPA[SV(root, 'r')] + '.', 'Ahora mismo: ' + be + ' + wearing. ' + s + ' → ' + be + '.']; }
  wire(root, function () { var f = frase(); $(root, '[data-out]').innerHTML = '<span style="font-size:1.25em"><b>' + esc(f[0]) + '</b></span><br><span class="muted">' + f[1] + '</span>'; });
  $(root, '[data-l]').addEventListener('click', function () { speak(frase()[0]); });
};

/* 10 · frecuencia */
S.frecuencia = function (root) {
  var ADV = ['always', 'usually', 'often', 'sometimes', 'never'], PC = [100, 80, 60, 40, 0];
  var ACT = [['play', 'football'], ['go', 'swimming'], ['do', 'karate'], ['read', 'comics'], ['ride', 'my bike'], ['play', 'the guitar']];
  var SUJ = ['I', 'You', 'He', 'She', 'We', 'They'];
  root.innerHTML += '<div class="ctl">' + sel('s', 'Who?', SUJ) + sel('a', 'How often?', ADV, 3) + sel('v', 'What?', ACT.map(function (x) { return x[0] + ' ' + x[1]; })) + btn('🔊 Listen', 'data-l') + '</div><div class="out" data-out></div>';
  function frase() { var s = SUJ[SV(root, 's')], a = ADV[SV(root, 'a')], v = ACT[SV(root, 'v')], t3 = s === 'He' || s === 'She', vb, obj = v[1];
    if (obj === 'my bike') obj = { I: 'my bike', You: 'your bike', He: 'his bike', She: 'her bike', We: 'our bikes', They: 'their bikes' }[s];
    vb = t3 ? (v[0] === 'go' ? 'goes' : v[0] === 'do' ? 'does' : v[0] + 's') : v[0];
    return [s + ' <b>' + a + '</b> ' + vb + ' ' + obj + '.', 'El adverbio va delante del verbo.' + (t3 ? ' Con ' + s.toLowerCase() + ', el verbo lleva -s: ' + vb + '.' : ''), s + ' ' + a + ' ' + vb + ' ' + obj + '.']; }
  function calc() { var f = frase(), p = PC[SV(root, 'a')];
    $(root, '[data-out]').innerHTML = '<span style="font-size:1.2em">' + f[0] + '</span><br>' + f[1] + '<br><span class="muted">' + ADV[SV(root, 'a')] + ' ≈ ' + p + ' % de las veces</span>'; }
  wire(root, calc);
  $(root, '[data-l]').addEventListener('click', function () { speak(frase()[2]); });
};

/* 11 · la ciudad */
S.town = function (root) {
  quiz(root, [
    { q: 'You buy bread at the…', o: ['bakery', 'library', 'hospital', 'park'], a: 0, why: 'Bakery = panadería.' },
    { q: 'You read books at the…', o: ['library', 'bakery', 'station', 'pool'], a: 0, why: 'Library = biblioteca (no librería).' },
    { q: 'You catch a train at the…', o: ['train station', 'supermarket', 'cinema', 'museum'], a: 0, why: 'Train station = estación.' },
    { q: 'The café is ___ the bank and the shop. (en medio)', o: ['between', 'next to', 'under', 'in'], a: 0, why: 'Between = entre.' },
    { q: 'The park is ___ the school. (enfrente)', o: ['opposite', 'between', 'on', 'under'], a: 0, why: 'Opposite = enfrente de.' },
    { q: '«Turn left» means…', o: ['gira a la izquierda', 'gira a la derecha', 'sigue recto', 'para'], a: 0, why: 'Left = izquierda; right = derecha.' },
    { q: '«Go straight on» means…', o: ['sigue recto', 'vuelve atrás', 'gira', 'espera'], a: 0, why: 'Straight on = todo recto.' }
  ], 'Town');
};

/* 12 · meses y fiestas */
S.months = function (root) {
  quiz(root, [
    { q: 'The month after March is…', o: ['April', 'May', 'February', 'June'], a: 0, why: 'March, April, May.' },
    { q: 'Halloween is on the 31st of…', o: ['October', 'November', 'December', 'September'], a: 0, why: '31 de octubre.' },
    { q: 'Christmas Day is on the 25th of…', o: ['December', 'January', 'November', 'July'], a: 0, why: '25 de diciembre.' },
    { q: 'In Spain, it’s hot in…', o: ['summer', 'winter', 'autumn', 'December'], a: 0, why: 'Summer = verano.' },
    { q: 'Leaves fall from the trees in…', o: ['autumn', 'spring', 'summer', 'July'], a: 0, why: 'Autumn = otoño (en EE. UU., fall).' },
    { q: 'My birthday is ___ May.', o: ['in', 'on', 'at', 'of'], a: 0, why: 'Meses: in.' },
    { q: 'How many months are there in a year?', o: ['twelve', 'ten', 'seven', 'four'], a: 0, why: 'Twelve months.' }
  ], 'Months');
};
})();
