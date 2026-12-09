/* Simuladores propios de Inglés de 2.º de ESO. Se registran en window.AE_SIMS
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
S.tobe = function (root) {
  quiz(root, [
    { q: 'My name ___ Lucía. I ___ 13.', o: ['is / am', 'are / have', 'is / have', 'am / is'], a: 0, why: 'La edad se dice con be: I am 13.' },
    { q: 'They ___ got two cats.', o: ['have', 'has', 'are', 'is'], a: 0, why: 'They → have got.' },
    { q: '___ your sister got a bike?', o: ['Has', 'Have', 'Is', 'Does'], a: 0, why: 'Pregunta con have got: Has she got…?' },
    { q: 'We ___ from Cartagena.', o: ['are', 'is', 'am', 'have'], a: 0, why: 'We → are.' },
    { q: 'He ___ got blue eyes.', o: ['has', 'have', 'is', 'are'], a: 0, why: 'He → has got.' },
    { q: 'I ___ hungry. Let’s eat!', o: ['am', 'have', 'is', 'has'], a: 0, why: 'Tener hambre = be hungry.' },
    { q: 'Is it cold? — No, it ___.', o: ['isn’t', 'hasn’t', 'doesn’t', 'aren’t'], a: 0, why: 'Respuesta corta con be.' }
  ], 'Pregunta');
};

/* 2 · present simple: tercera persona */
var VB = [['play', 'plays', 'regla general: + -s'], ['watch', 'watches', 'acaba en -ch: + -es'], ['go', 'goes', 'acaba en -o: + -es'], ['study', 'studies', 'consonante + y: -ies'], ['have', 'has', 'irregular'], ['swim', 'swims', 'regla general: + -s'], ['finish', 'finishes', 'acaba en -sh: + -es'], ['fly', 'flies', 'consonante + y: -ies']];
var SJ = ['I', 'You', 'He', 'She', 'We', 'They'];
S.routine = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('s', 'Sujeto', SJ, 2) + sel('v', 'Verbo', VB.map(function (v) { return v[0]; })) + sel('t', 'Frase', ['afirmativa', 'negativa', 'pregunta']) + '</div><div class="out" data-out></div>';
  wire(root, function () { var s = SJ[SV(root, 's')], v = VB[SV(root, 'v')], t = SV(root, 't'), tres = s === 'He' || s === 'She', f, r;
    if (t === 0) { f = s + ' ' + (tres ? v[1] : v[0]) + ' every day.'; r = tres ? 'Tercera persona: ' + v[2] + '.' : 'Con ' + s + ' el verbo no cambia.'; }
    if (t === 1) { f = s + ' ' + (tres ? 'doesn’t' : 'don’t') + ' ' + v[0] + ' every day.'; r = 'Negativa: ' + (tres ? 'doesn’t' : 'don’t') + ' + verbo base (sin -s).'; }
    if (t === 2) { f = (tres ? 'Does ' : 'Do ') + s.toLowerCase().replace(/^i$/, 'I') + ' ' + v[0] + ' every day?'; r = 'Pregunta: ' + (tres ? 'Does' : 'Do') + ' + sujeto + verbo base.'; }
    $(root, '[data-out]').innerHTML = '<span style="font-size:1.3em"><b>' + esc(f) + '</b></span><br><span class="muted">' + r + '</span>'; });
};

/* 3 · simple o continuous */
S.now = function (root) {
  quiz(root, [
    { q: 'Look! The dog ___ in the garden.', o: ['is running', 'runs', 'run', 'running'], a: 0, why: 'Look! indica que ocurre ahora.' },
    { q: 'My dad ___ to work by bus every day.', o: ['goes', 'is going', 'go', 'going'], a: 0, why: 'Every day: rutina, present simple.' },
    { q: 'I ___ this song. It’s great!', o: ['like', 'am liking', 'likes', 'liking'], a: 0, why: 'Like es un verbo de estado: no va en -ing.' },
    { q: 'Shh! The baby ___.', o: ['is sleeping', 'sleeps', 'sleep', 'are sleeping'], a: 0, why: 'Ahora mismo.' },
    { q: 'We usually ___ pizza on Fridays.', o: ['have', 'are having', 'has', 'having'], a: 0, why: 'Usually: rutina.' },
    { q: 'What ___ you ___ at the moment?', o: ['are / doing', 'do / do', 'does / do', 'are / do'], a: 0, why: 'At the moment: continuous.' },
    { q: 'She ___ the answer.', o: ['knows', 'is knowing', 'know', 'knowing'], a: 0, why: 'Know es un verbo de estado.' }
  ], 'Frase');
};

/* 4 · contables e incontables */
var FOOD = [['apples', 1], ['water', 0], ['eggs', 1], ['bread', 0], ['tomatoes', 1], ['rice', 0], ['oranges', 1], ['milk', 0], ['cheese', 0], ['bananas', 1]];
S.quantity = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('f', 'Alimento', FOOD.map(function (x) { return x[0]; })) + sel('t', 'Frase', ['afirmativa', 'negativa', 'pregunta', 'cuánto/s']) + '</div><div class="out" data-out></div>';
  wire(root, function () { var x = FOOD[SV(root, 'f')], t = SV(root, 't'), c = x[1], f;
    f = [ (c ? 'There are some ' : 'There is some ') + x[0] + ' in the fridge.', (c ? 'There aren’t any ' : 'There isn’t any ') + x[0] + '.', (c ? 'Are there any ' : 'Is there any ') + x[0] + '?', (c ? 'How many ' : 'How much ') + x[0] + ' do we need?' ][t];
    $(root, '[data-out]').innerHTML = chip(c ? 'contable' : 'incontable', c ? CSS.ac : CSS.c4) + '<br><span style="font-size:1.25em"><b>' + esc(f) + '</b></span><br><span class="muted">' + (c ? 'Contable en plural: there are, many, a few.' : 'Incontable: there is, much, a little; para contarlo usa a bottle of, a loaf of, a piece of…') + ' Afirmativa: some; negativa y pregunta: any; a lot of vale para los dos.</span>'; });
};

/* 5 · -ed */
var ED = [['play', 'played', '/d/', 'vocal + y: solo -ed'], ['walk', 'walked', '/t/', 'regla general: + -ed'], ['live', 'lived', '/d/', 'acaba en -e: solo -d'], ['study', 'studied', '/d/', 'consonante + y: -ied'], ['stop', 'stopped', '/t/', 'CVC: dobla la consonante'], ['want', 'wanted', '/ɪd/', 'regla general; tras t o d suena /ɪd/'], ['need', 'needed', '/ɪd/', 'regla general; tras t o d suena /ɪd/'], ['watch', 'watched', '/t/', 'regla general: + -ed'], ['travel', 'travelled', '/d/', 'en inglés británico dobla la l'], ['visit', 'visited', '/ɪd/', 'tras t suena /ɪd/']];
S.ed = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('v', 'Verbo', ED.map(function (x) { return x[0]; })) + btn('🔊 Escuchar', 'data-say') + '</div><div class="out" data-out></div>';
  wire(root, function () { var x = ED[SV(root, 'v')];
    $(root, '[data-out]').innerHTML = '<span style="font-size:1.4em"><b>' + x[1] + '</b></span> ' + chip('suena ' + x[2], x[2] === '/ɪd/' ? CSS.c4 : x[2] === '/t/' ? CSS.ac : CSS.c3) + '<br><span class="muted">Ortografía: ' + x[3] + '. Ejemplo: Yesterday I ' + x[1] + '…</span>'; });
  $(root, '[data-say]').addEventListener('click', function () { var x = ED[SV(root, 'v')]; if (!speak(x[0] + '. ' + x[1])) $(root, '[data-out]').innerHTML += '<br>Tu navegador no tiene voz sintética.'; });
};

/* 6 · irregulares */
var IRR = [['go', 'went', 'ir'], ['have', 'had', 'tener'], ['see', 'saw', 'ver'], ['eat', 'ate', 'comer'], ['buy', 'bought', 'comprar'], ['take', 'took', 'coger'], ['make', 'made', 'hacer'], ['get', 'got', 'conseguir, llegar'], ['come', 'came', 'venir'], ['write', 'wrote', 'escribir'], ['swim', 'swam', 'nadar'], ['find', 'found', 'encontrar'], ['think', 'thought', 'pensar'], ['speak', 'spoke', 'hablar'], ['give', 'gave', 'dar']];
S.irregular = function (root) {
  var i = 0, ok = 0, done = 0;
  root.innerHTML += '<div data-c style="font-size:1.3em;margin:8px 0"></div><input data-k="r" placeholder="past simple…" style="font:inherit;padding:6px;width:12em" autocomplete="off"> ' + btn('Comprobar', 'data-chk') + btn('🔊', 'data-say') + btn('Otra →', 'data-n') + '<div class="out" data-out></div>';
  var inp = $(root, '[data-k="r"]');
  function draw() { var x = IRR[i % IRR.length]; $(root, '[data-c]').innerHTML = '<b>' + x[0] + '</b> <span class="muted">(' + x[2] + ')</span> → ?'; inp.value = ''; $(root, '[data-out]').innerHTML = ''; }
  $(root, '[data-chk]').addEventListener('click', function () { var x = IRR[i % IRR.length], b = inp.value.trim().toLowerCase() === x[1]; done++; if (b) ok++;
    $(root, '[data-out]').innerHTML = (b ? '✓ <b>Correct!</b> ' : '✗ Es <b>' + x[1] + '</b>. ') + 'Yesterday I ' + x[1] + '… <span class="muted">Aciertos: ' + ok + ' de ' + done + '</span>'; });
  $(root, '[data-say]').addEventListener('click', function () { var x = IRR[i % IRR.length]; speak(x[0] + ', ' + x[1]); });
  $(root, '[data-n]').addEventListener('click', function () { i++; draw(); });
  draw();
};

/* 8 · modales */
S.modals = function (root) {
  quiz(root, [
    { q: 'Señal en la piscina: «You ___ run.»', o: ['mustn’t', 'don’t have to', 'should', 'can'], a: 0, why: 'Prohibición.' },
    { q: 'It’s a free museum. You ___ pay.', o: ['don’t have to', 'mustn’t', 'can’t', 'should'], a: 0, why: 'No hace falta pagar.' },
    { q: 'I’ve got a headache. — You ___ take a rest.', o: ['should', 'mustn’t', 'can’t', 'don’t have to'], a: 0, why: 'Consejo.' },
    { q: 'My grandma ___ speak three languages.', o: ['can', 'must', 'should', 'has'], a: 0, why: 'Habilidad.' },
    { q: 'When I was four, I ___ swim.', o: ['couldn’t', 'can’t', 'mustn’t', 'shouldn’t'], a: 0, why: 'Habilidad en el pasado.' },
    { q: 'In class you ___ put up your hand to speak.', o: ['must', 'can’t', 'mustn’t', 'could'], a: 0, why: 'Norma, obligación.' },
    { q: '___ I go to the toilet, please?', o: ['Can', 'Must', 'Should', 'Have'], a: 0, why: 'Pedir permiso.' }
  ], 'Situation');
};

/* 9 · futuro */
S.futuro = function (root) {
  quiz(root, [
    { q: 'I’ve bought the paint. I ___ paint my room this weekend.', o: ['’m going to', '’ll', 'paint', 'going'], a: 0, why: 'Plan ya decidido.' },
    { q: 'The bag looks heavy. — I ___ help you!', o: ['’ll', '’m going to', 'help', 'am help'], a: 0, why: 'Ofrecimiento en el momento.' },
    { q: 'Careful! That glass ___ fall!', o: ['is going to', 'will', 'falls', 'is fall'], a: 0, why: 'Predicción con pruebas.' },
    { q: 'I think Real Murcia ___ win on Sunday.', o: ['will', 'is winning', 'wins', 'are going'], a: 0, why: 'Opinión: I think + will.' },
    { q: 'We ___ the dentist at 5 tomorrow. It’s booked.', o: ['are seeing', 'will see', 'see', 'seeing'], a: 0, why: 'Cita organizada: present continuous.' },
    { q: 'Don’t worry, I ___ forget your birthday.', o: ['won’t', 'don’t', 'am not', 'willn’t'], a: 0, why: 'Promesa negativa.' }
  ], 'Situation');
};

/* 10 · preposiciones */
S.prep = function (root) {
  quiz(root, [
    { q: '___ 9 o’clock', o: ['at', 'on', 'in'], a: 0, why: 'Horas: at.' },
    { q: '___ Friday', o: ['on', 'in', 'at'], a: 0, why: 'Días: on.' },
    { q: '___ August', o: ['in', 'on', 'at'], a: 0, why: 'Meses: in.' },
    { q: '___ the morning', o: ['in', 'on', 'at'], a: 0, why: 'Partes del día: in (pero at night).' },
    { q: '___ night', o: ['at', 'in', 'on'], a: 0, why: 'Expresión fija: at night.' },
    { q: '___ my birthday', o: ['on', 'in', 'at'], a: 0, why: 'Día concreto: on.' },
    { q: '___ summer', o: ['in', 'on', 'at'], a: 0, why: 'Estaciones: in.' },
    { q: 'The keys are ___ the table.', o: ['on', 'in', 'at'], a: 0, why: 'Encima: on.' },
    { q: 'I live ___ Murcia.', o: ['in', 'on', 'at'], a: 0, why: 'Ciudades: in.' },
    { q: 'She’s ___ school now.', o: ['at', 'in', 'on'], a: 0, why: 'Expresión fija: at school, at home.' }
  ], 'Expression');
};

/* 11 · números y fechas con voz */
var NUM = [['13', 'thirteen'], ['30', 'thirty'], ['15', 'fifteen'], ['50', 'fifty'], ['the 3rd of May', 'the third of May'], ['the 12th of October', 'the twelfth of October'], ['the 21st of June', 'the twenty-first of June'], ['1492', 'fourteen ninety-two'], ['2025', 'twenty twenty-five'], ['7:30', 'half past seven'], ['9:45', 'quarter to ten'], ['4:15', 'quarter past four']];
S.numeros = function (root) {
  var i = Math.floor(Math.random() * NUM.length), ok = 0, done = 0;
  root.innerHTML += '<div class="ctl">' + btn('🔊 Escuchar', 'data-say') + btn('Otro →', 'data-n') + '</div><p class="muted">Escribe con cifras lo que oyes (por ejemplo 13, 7:30, 1492 o «the 3rd of May»), o elige ver la solución.</p><input data-k="r" style="font:inherit;padding:6px;width:14em" autocomplete="off"> ' + btn('Comprobar', 'data-chk') + btn('Ver', 'data-ver') + '<div class="out" data-out></div>';
  var inp = $(root, '[data-k="r"]');
  function norm(s) { return s.toLowerCase().replace(/\s+/g, ' ').trim(); }
  $(root, '[data-say]').addEventListener('click', function () { if (!speak(NUM[i][1])) $(root, '[data-out]').innerHTML = 'Tu navegador no tiene voz sintética: pulsa «Ver».'; });
  $(root, '[data-chk]').addEventListener('click', function () { var b = norm(inp.value) === norm(NUM[i][0]) || norm(inp.value) === norm(NUM[i][1]); done++; if (b) ok++;
    $(root, '[data-out]').innerHTML = (b ? '✓ <b>Correct!</b> ' : '✗ Era <b>' + NUM[i][0] + '</b> ') + '= <i>' + NUM[i][1] + '</i>. <span class="muted">Aciertos: ' + ok + ' de ' + done + '</span>'; });
  $(root, '[data-ver]').addEventListener('click', function () { $(root, '[data-out]').innerHTML = '<b>' + NUM[i][0] + '</b> = <i>' + NUM[i][1] + '</i>'; });
  $(root, '[data-n]').addEventListener('click', function () { i = (i + 1 + Math.floor(Math.random() * (NUM.length - 1))) % NUM.length; inp.value = ''; $(root, '[data-out]').innerHTML = ''; });
};

/* 12 · constructor de correos */
S.email = function (root) {
  var G = ['Hi Sam,', 'Dear Sam,', 'Hello Sam,'], A = ['How are you? Thanks for your email!', 'Sorry I didn’t write sooner.', 'It was great to hear from you.'],
    B = ['I live in Cartagena, a port city with a Roman Theatre.', 'Last weekend I went to the beach with my cousins.', 'Next summer I’m going to visit you in Leeds!', 'I’ve got a new dog. He’s small and very funny.', 'What do you usually do at the weekend?'],
    C = ['Write soon!', 'See you soon!', 'That’s all for now.'], D = ['Love,', 'Best wishes,', 'Bye for now,'];
  root.innerHTML += '<div class="ctl">' + sel('g', 'Saludo', G) + sel('a', 'Apertura', A) + '</div><div class="ctl">' + B.map(function (b, j) { return '<label style="display:block"><input type="checkbox" data-b="' + j + '"' + (j < 2 ? ' checked' : '') + '> ' + esc(b) + '</label>'; }).join('') + '</div><div class="ctl">' + sel('c', 'Cierre', C) + sel('d', 'Despedida', D) + '<label>Nombre <input data-k="n" value="Marta" style="font:inherit;width:7em"></label></div><div class="out" data-out></div>';
  wire(root, function () { var cuerpo = $$(root, '[data-b]').filter(function (x) { return x.checked; }).map(function (x) { return B[+x.getAttribute('data-b')]; }), n = $(root, '[data-k="n"]').value || '…';
    var ch = [[cuerpo.length >= 2, 'Al menos dos ideas en el cuerpo'], [cuerpo.some(function (s) { return /\?$/.test(s); }), 'Una pregunta para que te contesten'], [cuerpo.some(function (s) { return /went|was/.test(s); }) && cuerpo.some(function (s) { return /going to/.test(s); }), 'Pasado y futuro mezclados']];
    $(root, '[data-out]').innerHTML = '<div style="border:1.5px solid var(--line);border-radius:10px;padding:10px;margin-bottom:8px">' + esc(G[SV(root, 'g')]) + '<br><br>' + esc(A[SV(root, 'a')]) + ' ' + esc(cuerpo.join(' ')) + '<br><br>' + esc(C[SV(root, 'c')]) + '<br>' + esc(D[SV(root, 'd')]) + '<br>' + esc(n) + '</div>' + ch.map(function (c) { return (c[0] ? '✓ ' : '○ ') + c[1]; }).join('<br>') + '<br><span class="muted">Recuerda: nunca escribas tu dirección o contraseñas a desconocidos.</span>'; });
};

/* 5 · comparatives */
var ADJ = [['old', 'older', 'the oldest', 'Cartagena', 'Murcia', 'Cartagena is one of the oldest cities in Spain.'], ['hot', 'hotter', 'the hottest', 'August', 'May', 'August is usually the hottest month of the year.'],
  ['big', 'bigger', 'the biggest', 'the Mar Menor', 'the Albufera lagoon', 'The Mar Menor is the biggest saltwater lagoon in Spain.'], ['busy', 'busier', 'the busiest', 'La Manga in summer', 'La Manga in winter', 'August is the busiest time of the year in La Manga.'],
  ['good', 'better', 'the best', 'this paparajote', 'the last one', 'This is the best paparajote I have ever eaten.'], ['bad', 'worse', 'the worst', 'the traffic at 8 am', 'the traffic at 11 am', '8 am is the worst time to drive into Murcia.'],
  ['far', 'further', 'the furthest', 'Caravaca', 'Molina de Segura', 'Of Caravaca, Lorca and Molina, Caravaca is the furthest from Cartagena.'], ['beautiful', 'more beautiful', 'the most beautiful', 'Calblanque', 'many other beaches', 'Many people think Calblanque is the most beautiful beach in the Region.'],
  ['expensive', 'more expensive', 'the most expensive', 'the train', 'the bus', 'Flying is often the most expensive way to travel.']];
S.compare = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('a', 'Adjetivo', ADJ.map(function (x) { return x[0]; })) + sel('g', 'Grado', ['comparativo de superioridad', 'igualdad (as … as)', 'inferioridad (not as … as)', 'superlativo']) + '</div><div class="out" data-out></div>';
  wire(root, function () { var a = ADJ[SV(root, 'a')], g = SV(root, 'g'), f, ex, reg;
    if (g === 0) { f = a[1] + ' than'; ex = a[3] + ' is ' + a[1] + ' than ' + a[4] + '.'; }
    if (g === 1) { f = 'as ' + a[0] + ' as'; ex = a[3] + ' is as ' + a[0] + ' as ' + a[4] + '.'; }
    if (g === 2) { f = 'not as ' + a[0] + ' as'; ex = a[4] + ' is not as ' + a[0] + ' as ' + a[3] + '.'; }
    if (g === 3) { f = a[2]; ex = a[5]; }
    reg = /^more /.test(a[1]) ? 'Adjetivo largo: more / the most.' : /ier$/.test(a[1]) ? 'Termina en -y: cambia a -ier / -iest.' : (a[0] === 'good' || a[0] === 'bad' || a[0] === 'far') ? 'Irregular: hay que memorizarlo.' : /(.)\1er$/.test(a[1]) ? 'Una sílaba con consonante-vocal-consonante: dobla la consonante.' : 'Una sílaba: -er / -est.';
    ex = ex.charAt(0).toUpperCase() + ex.slice(1);
    $(root, '[data-out]').innerHTML = 'Forma: <b>' + esc(f) + '</b><br><i>' + esc(ex) + '</i><br><span class="muted">' + reg + ' Intensifica con much / far / a lot; suaviza con a bit / slightly.</span>'; });
};

})();
