/* Simuladores propios de Inglés de 3.º de ESO. Se registran en window.AE_SIMS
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

/* 1 · registro */

function words(t) { return t.toLowerCase().replace(/[’']/g, "'").replace(/[^a-z0-9'\s-]/g, ' ').split(/\s+/).filter(Boolean); }

/* 1 · true / false con justificación */
S.truefalse = function (root) {
  var TX = ['The Roman Theatre of Cartagena is one of the most visited monuments in the Region of Murcia.',
    'For centuries, nobody knew it was there: houses, a market and later the old cathedral were built on top of its ruins.',
    'In 1988, workers preparing the site for a new crafts centre found the first remains, and archaeologists soon realised how important they were.',
    'The theatre was built at the end of the first century BC and could hold about 6,000 spectators.',
    'Excavating it took many years, because several buildings had to be removed without damaging the cathedral.',
    'Since 2008, visitors have entered through a museum designed by the architect Rafael Moneo, which connects the street with the ancient seats.'];
  var IT = [
    ['The theatre was discovered on purpose by a team of archaeologists.', false, 2, 'Lo encontraron trabajadores que preparaban otra obra: no lo buscaban.'],
    ['Other buildings were built over the theatre over the centuries.', true, 1, '«houses, a market and later the old cathedral were built on top of its ruins».'],
    ['The excavation was quick and simple.', false, 4, '«took many years» contradice «quick».'],
    ['The theatre had room for around six thousand people.', true, 3, '«could hold about 6,000 spectators».'],
    ['The museum opened before the remains were found.', false, 5, 'El museo es de 2008 y el hallazgo de 1988.']];
  var i = 0, paso = 0, resp = null, ok = 0, done = 0;
  root.innerHTML += '<div data-t style="line-height:1.8;margin:6px 0"></div><div data-q></div><div class="out" data-out></div>';
  function texto(clic) { $(root, '[data-t]').innerHTML = TX.map(function (s, j) { return '<span data-s="' + j + '" style="' + (clic ? 'cursor:pointer;border-bottom:2px dotted var(--line);' : '') + 'padding:1px 2px">' + esc(s) + '</span>'; }).join(' ');
    if (clic) $$(root, '[data-s]').forEach(function (e) { e.addEventListener('click', function () { justif(+e.getAttribute('data-s'), e); }); }); }
  function draw() { var it = IT[i % IT.length]; paso = 0; texto(false);
    $(root, '[data-q]').innerHTML = '<p><b>Statement ' + (i % IT.length + 1) + '/' + IT.length + '.</b> ' + esc(it[0]) + '</p>' + btn('TRUE', 'data-v="1"') + btn('FALSE', 'data-v="0"');
    $(root, '[data-out]').innerHTML = '';
    $$(root, '[data-v]').forEach(function (b) { b.addEventListener('click', function () { resp = b.getAttribute('data-v') === '1'; paso = 1; texto(true);
      $(root, '[data-out]').innerHTML = 'Has elegido <b>' + (resp ? 'TRUE' : 'FALSE') + '</b>. Ahora pulsa en el texto la frase que lo justifica.'; }); }); }
  function justif(j, e) { if (paso !== 1) return; var it = IT[i % IT.length]; paso = 2; done++;
    var bienV = resp === it[1], bienJ = j === it[2]; if (bienV && bienJ) ok++;
    e.style.background = bienJ ? 'color-mix(in srgb,' + CSS.c6 + ' 20%,transparent)' : 'color-mix(in srgb,' + CSS.c4 + ' 20%,transparent)';
    if (!bienJ) { var c = $(root, '[data-s="' + it[2] + '"]'); c.style.background = 'color-mix(in srgb,' + CSS.c6 + ' 20%,transparent)'; }
    $(root, '[data-out]').innerHTML = (bienV ? '✓ Respuesta correcta: ' : '✗ La respuesta era ') + '<b>' + (it[1] ? 'TRUE' : 'FALSE') + '</b>. ' + (bienJ ? '✓ Buena justificación.' : '✗ La frase que lo prueba está marcada en verde.') + '<br>' + esc(it[3]) + '<br><span class="muted">Completas: ' + ok + ' de ' + done + '</span> ' + btn('Next →', 'data-next');
    $(root, '[data-next]').addEventListener('click', function () { i++; draw(); }); }
  draw();
};

/* 2 · paraphrase */
S.paraphrase = function (root) {
  var F = [['Tourists have stopped visiting the beach because the water is dirty.', 'Because of…'],
    ['The number of cyclists in Murcia has doubled since the new bike lanes were built.', 'Since the bike lanes were built,…'],
    ['Many young people find it impossible to rent a flat in the city centre.', 'For a lot of young people,…'],
    ['Scientists believe that rising temperatures are damaging the seagrass meadows.', 'According to scientists,…']];
  root.innerHTML += '<div class="ctl">' + sel('f', 'Original', F.map(function (x) { return x[0]; })) + '</div><p data-ini class="muted"></p><textarea data-k="t" rows="3" style="width:100%;font:inherit;padding:8px" placeholder="Write your version here…"></textarea><div class="out" data-out></div>';
  wire(root, function () { var f = F[SV(root, 'f')], o = words(f[0]), t = $(root, '[data-k="t"]').value, p = words(t);
    $(root, '[data-ini]').innerHTML = 'Puedes empezar, por ejemplo, con: <i>' + esc(f[1]) + '</i>';
    if (!p.length) { $(root, '[data-out]').innerHTML = 'Escribe tu paráfrasis. Objetivo: 10–15 palabras y ninguna secuencia de 3 palabras copiada.'; return; }
    var g = {}, k; for (k = 0; k + 2 < o.length; k++) g[o.slice(k, k + 3).join(' ')] = 1;
    var mark = p.map(function () { return 0; }), cop = 0;
    for (k = 0; k + 2 < p.length; k++) if (g[p.slice(k, k + 3).join(' ')]) { cop++; mark[k] = mark[k + 1] = mark[k + 2] = 1; }
    var html = p.map(function (w, j) { return mark[j] ? '<b style="color:' + CSS.c4 + ';text-decoration:underline">' + esc(w) + '</b>' : esc(w); }).join(' ');
    var n = p.length, comun = p.filter(function (w) { return o.indexOf(w) >= 0 && w.length > 3; }).length;
    $(root, '[data-out]').innerHTML = '<p>' + html + '</p><b>' + n + ' palabras.</b> ' + (n < 8 ? 'Demasiado corta: ¿está toda la idea?' : n > 18 ? 'Algo larga: intenta ir al grano.' : '✓ Extensión adecuada.') + '<br>' +
      (cop ? '✗ Hay ' + cop + ' secuencia(s) de tres palabras copiadas (en rojo). Cambia una palabra o la estructura.' : '✓ Sin secuencias copiadas de tres palabras.') + '<br><span class="muted">Palabras largas que repites del original: ' + comun + '. Los nombres propios y términos técnicos pueden quedarse.</span>'; });
};

/* 3 · word builder */
S.wordbuilder = function (root) {
  /* raíz: [prefijo, sufijo, palabra, categoría, significado] */
  var R = {
    employ: [['', 'er', 'employer', 'n.', 'persona o empresa que da trabajo'], ['', 'ee', 'employee', 'n.', 'persona que trabaja para otra'], ['', 'ment', 'employment', 'n.', 'empleo'], ['un', 'ed', 'unemployed', 'adj.', 'en paro'], ['un', 'ment', 'unemployment', 'n.', 'desempleo'], ['', 'able', 'employable', 'adj.', 'que puede encontrar trabajo']],
    care: [['', 'ful', 'careful', 'adj.', 'cuidadoso'], ['', 'less', 'careless', 'adj.', 'descuidado'], ['', 'fully', 'carefully', 'adv.', 'con cuidado'], ['', 'lessly', 'carelessly', 'adv.', 'sin cuidado'], ['', 'lessness', 'carelessness', 'n.', 'descuido'], ['', 'er', 'carer', 'n.', 'cuidador']],
    rely: [['', 'able', 'reliable', 'adj.', 'fiable'], ['un', 'able', 'unreliable', 'adj.', 'poco fiable'], ['', 'ance', 'reliance', 'n.', 'dependencia'], ['', 'ly', 'reliably', 'adv.', 'de forma fiable (rely → reliable → reliably)']],
    happy: [['un', '', 'unhappy', 'adj.', 'infeliz'], ['', 'ness', 'happiness', 'n.', 'felicidad (y → i)'], ['', 'ly', 'happily', 'adv.', 'felizmente (y → i)'], ['un', 'ness', 'unhappiness', 'n.', 'infelicidad']],
    develop: [['', 'ment', 'development', 'n.', 'desarrollo'], ['', 'er', 'developer', 'n.', 'desarrollador, promotor'], ['', 'ing', 'developing', 'adj.', 'en desarrollo'], ['re', '', 'redevelop', 'v.', 'reurbanizar'], ['under', 'ed', 'underdeveloped', 'adj.', 'poco desarrollado']],
    danger: [['', 'ous', 'dangerous', 'adj.', 'peligroso'], ['en', '', 'endanger', 'v.', 'poner en peligro'], ['en', 'ed', 'endangered', 'adj.', 'en peligro (especie)']],
    able: [['un', '', 'unable', 'adj.', 'incapaz'], ['', 'ity', 'ability', 'n.', 'capacidad (able → abil-)'], ['dis', 'ity', 'disability', 'n.', 'discapacidad'], ['en', '', 'enable', 'v.', 'permitir, hacer posible']],
    understand: [['mis', '', 'misunderstand', 'v.', 'entender mal'], ['mis', 'ing', 'misunderstanding', 'n.', 'malentendido'], ['', 'able', 'understandable', 'adj.', 'comprensible']]
  };
  var PRE = ['', 'un', 'dis', 're', 'en', 'under', 'mis'], SUF = ['', 'er', 'ee', 'ment', 'ness', 'ity', 'ful', 'less', 'able', 'ous', 'ly', 'ed', 'ing', 'ance', 'fully', 'lessly', 'lessness'];
  root.innerHTML += '<div class="ctl">' + sel('p', 'Prefijo', PRE.map(function (x) { return x ? x + '-' : '(ninguno)'; })) + sel('r', 'Raíz', Object.keys(R)) + sel('s', 'Sufijo', SUF.map(function (x) { return x ? '-' + x : '(ninguno)'; })) + '</div><div data-w style="font-size:1.4em;margin:10px 0"></div><div class="out" data-out></div>';
  wire(root, function () { var p = PRE[SV(root, 'p')], r = Object.keys(R)[SV(root, 'r')], s = SUF[SV(root, 's')];
    var d = R[r].filter(function (x) { return x[0] === p && x[1] === s; })[0], w = d ? d[2] : p + r + s, fam = R[r].map(function (x) { return x[2]; }).join(', ');
    $(root, '[data-w]').innerHTML = (p ? chip(p, CSS.c4) + '+' : '') + chip('<b>' + r + '</b>', CSS.ac) + (s ? '+' + chip(s, CSS.c6) : '') + ' → <b>' + esc(w) + '</b>';
    $(root, '[data-out]').innerHTML = !p && !s ? 'Elige un prefijo o un sufijo. Palabras de esta familia: <i>' + fam + '</i>.' :
      d ? '✓ <b>' + esc(w) + '</b> (' + d[3] + '): ' + d[4] + '.' : '✗ «' + esc(w) + '» no es una palabra de uso normal. Prueba con: <i>' + fam + '</i>.'; });
};

/* 4 · tenses */
S.tenses = function (root) {
  var TS = [
    ['Present simple', 'hábito o hecho general', 'S + verb(s)', 'She works at the port.', 'hab'],
    ['Present continuous', 'acción en curso ahora', 'am/is/are + -ing', 'She is working now.', 'now'],
    ['Past simple', 'acción terminada en el pasado', 'verb-ed / irregular', 'She worked there in 2019.', 'past'],
    ['Past continuous', 'acción en curso en un momento pasado', 'was/were + -ing', 'She was working when I called.', 'pastprog'],
    ['Present perfect', 'del pasado hasta ahora', 'have/has + participle', 'She has worked there since 2019.', 'pp'],
    ['Present perfect continuous', 'duración hasta ahora', 'have/has been + -ing', 'She has been working all day.', 'pp'],
    ['Past perfect', 'antes de otro momento pasado', 'had + participle', 'She had left when I arrived.', 'pastperf'],
    ['Future: will', 'predicción o decisión', 'will + verb', 'I think she will get the job.', 'fut'],
    ['Future: be going to', 'plan o evidencia', 'am/is/are going to + verb', 'She is going to apply.', 'fut'],
    ['Future perfect', 'terminado antes de un futuro', 'will have + participle', 'She will have finished by June.', 'futperf']];
  root.innerHTML += '<div class="ctl">' + sel('t', 'Tense', TS.map(function (t) { return t[0]; })) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var t = TS[SV(root, 't')], X = function (v) { return 30 + v * 3.6; }, b = '';
    b += '<line x1="20" y1="60" x2="400" y2="60" stroke="var(--fg)" stroke-width="2"/>';
    [[25, 'past'], [55, 'NOW'], [85, 'future']].forEach(function (m) { b += '<line x1="' + X(m[0]) + '" y1="54" x2="' + X(m[0]) + '" y2="66" stroke="var(--fg)" stroke-width="2"/><text x="' + X(m[0]) + '" y="88" text-anchor="middle" font-size="13" fill="' + (m[1] === 'NOW' ? CSS.c4 : CSS.mu) + '">' + m[1] + '</text>'; });
    function bar(a, z, c) { b += '<rect x="' + X(a) + '" y="46" width="' + (X(z) - X(a)) + '" height="10" rx="5" fill="' + c + '" opacity=".7"/>'; }
    function dot(v, c) { b += '<circle cx="' + X(v) + '" cy="51" r="7" fill="' + c + '"/>'; }
    var k = t[4];
    if (k === 'hab') { [10, 25, 40, 55, 70, 85].forEach(function (v) { dot(v, CSS.ac); }); }
    else if (k === 'now') bar(48, 62, CSS.c3);
    else if (k === 'past') dot(25, CSS.c6);
    else if (k === 'pastprog') { bar(18, 32, CSS.c3); b += '<line x1="' + X(25) + '" y1="30" x2="' + X(25) + '" y2="70" stroke="' + CSS.c4 + '" stroke-dasharray="3 3"/><text x="' + X(25) + '" y="24" text-anchor="middle" font-size="11" fill="' + CSS.c4 + '">I called</text>'; }
    else if (k === 'pp') bar(20, 55, CSS.c5);
    else if (k === 'pastperf') { dot(14, CSS.c5); b += '<line x1="' + X(30) + '" y1="30" x2="' + X(30) + '" y2="70" stroke="' + CSS.c4 + '" stroke-dasharray="3 3"/><text x="' + X(30) + '" y="24" text-anchor="middle" font-size="11" fill="' + CSS.c4 + '">I arrived</text>'; }
    else if (k === 'fut') dot(80, CSS.c6);
    else if (k === 'futperf') { dot(72, CSS.c6); b += '<line x1="' + X(88) + '" y1="30" x2="' + X(88) + '" y2="70" stroke="' + CSS.c4 + '" stroke-dasharray="3 3"/><text x="' + X(88) + '" y="24" text-anchor="middle" font-size="11" fill="' + CSS.c4 + '">June</text>'; }
    $(root, '[data-svg]').innerHTML = '<svg viewBox="0 0 420 100" style="max-width:560px;width:100%">' + b + '</svg>';
    $(root, '[data-out]').innerHTML = '<b>' + t[0] + '</b>: ' + t[1] + '<br><b>Form:</b> <code>' + t[2] + '</code><br><b>Example:</b> <i>' + t[3] + '</i>'; });
};

/* 5 · conditionals */
S.conditional = function (root) {
  var SIT = [
    ['study / pass the exam', { 0: ['If you study, you pass.', 'verdad general'], 1: ['If you study, you will pass the exam.', 'posible y real'], 2: ['If you studied, you would pass the exam.', 'imaginario: ahora no estudias'], 3: ['If you had studied, you would have passed the exam.', 'pasado irreal: no estudiaste y suspendiste'], 4: ['If you had studied, you would be at university now.', 'mixta: pasado → consecuencia presente'] }],
    ['it rain / we stay at home', { 0: ['If it rains, the streets get wet.', 'verdad general'], 1: ['If it rains, we will stay at home.', 'posible'], 2: ['If it rained, we would stay at home.', 'hipotético'], 3: ['If it had rained, we would have stayed at home.', 'pasado irreal: no llovió'], 4: ['If it had rained last night, the garden would look greener now.', 'mixta'] }],
    ['I have a car / drive to Cabo de Palos', { 0: ['If you have a car, you can drive.', 'general'], 1: ['If I have a car next summer, I will drive to Cabo de Palos.', 'posible'], 2: ['If I had a car, I would drive to Cabo de Palos.', 'imaginario: no tengo coche'], 3: ['If I had had a car, I would have driven to Cabo de Palos.', 'pasado irreal'], 4: ['If I had bought a car, I would be driving to Cabo de Palos now.', 'mixta'] }]];
  var TY = ['Zero', 'First', 'Second', 'Third', 'Mixed'], FORM = ['If + present, present', 'If + present, will + verb', 'If + past, would + verb', 'If + past perfect, would have + participle', 'If + past perfect, would + verb'];
  root.innerHTML += '<div class="ctl">' + sel('s', 'Situation', SIT.map(function (x) { return x[0]; })) + sel('t', 'Type', TY, 1) + '</div><div class="out" data-out></div>';
  wire(root, function () { var s = SIT[SV(root, 's')], t = SV(root, 't'), f = s[1][t], parts = f[0].split(', ');
    $(root, '[data-out]').innerHTML = '<p style="font-size:1.15em">' + chip(esc(parts[0]) + ',', CSS.c3) + ' ' + chip(esc(parts.slice(1).join(', ')), CSS.c6) + '</p><b>' + TY[t] + ' conditional</b>: <code>' + FORM[t] + '</code><br><b>Significado:</b> ' + f[1] + '<br><span class="muted">Morado: condición · verde: resultado. Nunca will ni would en la parte del if.</span>'; });
};

/* 6 · passive */
S.passive = function (root) {
  var F = [
    { sj: 'The council', s3: true, v: ['restore', 'restores', 'restoring', 'restored', 'restored'], o: 'the castle', s: 'The castle', ag: 'by the council', pl: false },
    { sj: 'Volunteers', s3: false, v: ['clean', 'cleans', 'cleaning', 'cleaned', 'cleaned'], o: 'the beaches', s: 'The beaches', ag: 'by volunteers', pl: true },
    { sj: 'They', s3: false, v: ['build', 'builds', 'building', 'built', 'built'], o: 'a new hospital', s: 'A new hospital', ag: '', pl: false },
    { sj: 'Somebody', s3: true, v: ['write', 'writes', 'writing', 'wrote', 'written'], o: 'these songs', s: 'These songs', ag: '', pl: true }];
  var TN = ['Present simple', 'Present continuous', 'Past simple', 'Present perfect', 'Past perfect', 'Future (will)', 'Modal (must)', 'Going to'];
  function be(t, pl) { return [pl ? 'are' : 'is', pl ? 'are being' : 'is being', pl ? 'were' : 'was', pl ? 'have been' : 'has been', 'had been', 'will be', 'must be', pl ? 'are going to be' : 'is going to be'][t]; }
  function act(f, t) { var v = f.v, s3 = f.s3;
    return [s3 ? v[1] : v[0], (s3 ? 'is ' : 'are ') + v[2], v[3], (s3 ? 'has ' : 'have ') + v[4], 'had ' + v[4], 'will ' + v[0], 'must ' + v[0], (s3 ? 'is going to ' : 'are going to ') + v[0]][t]; }
  root.innerHTML += '<div class="ctl">' + sel('f', 'Sentence', F.map(function (f) { return f.sj + ' ' + (f.s3 ? f.v[1] : f.v[0]) + ' ' + f.o; })) + sel('t', 'Tense', TN) + '</div><div class="out" data-out></div>';
  wire(root, function () { var f = F[SV(root, 'f')], t = SV(root, 't');
    var ac = f.sj + ' <b style="color:' + CSS.c4 + '">' + act(f, t) + '</b> <span style="color:' + CSS.c6 + ';font-weight:700">' + f.o + '</span>.';
    var pas = '<span style="color:' + CSS.c6 + ';font-weight:700">' + f.s + '</span> <b style="color:' + CSS.c4 + '">' + be(t, f.pl) + ' ' + f.v[4] + '</b>' + (f.ag ? ' <span style="color:' + CSS.ac + '">' + f.ag + '</span>' : '') + '.';
    $(root, '[data-out]').innerHTML = '<b>Active:</b> ' + ac + '<br><b>Passive:</b> <span style="font-size:1.1em">' + pas + '</span><ol><li>El objeto <b>' + f.o + '</b> pasa a sujeto.</li><li><i>be</i> en ' + TN[t].toLowerCase() + ': <b>' + be(t, f.pl) + '</b> (' + (f.pl ? 'plural' : 'singular') + ').</li><li>Participio: <b>' + f.v[4] + '</b>.</li><li>' + (f.ag ? 'Agente: <b>' + f.ag + '</b> (aporta información).' : 'Sin agente: «' + f.sj.toLowerCase() + '» no aporta nada.') + '</li></ol>'; });
};

/* 7 · reported speech */
S.reported = function (root) {
  var F = [
    { d: '«I am tired today,» Ana said.', st: [['Ana said (that) I am tired today.', 'Verbo introductor + that (opcional).'], ['Ana said (that) she am tired today.', 'Pronombre: I → she.'], ['Ana said (that) she was tired today.', 'Tiempo: am → was.'], ['Ana said (that) she was tired that day.', 'Tiempo: today → that day.']] },
    { d: '«We will visit Lorca tomorrow,» they said.', st: [['They said (that) we will visit Lorca tomorrow.', 'Verbo introductor.'], ['They said (that) they will visit Lorca tomorrow.', 'Pronombre: we → they.'], ['They said (that) they would visit Lorca tomorrow.', 'Tiempo: will → would.'], ['They said (that) they would visit Lorca the next day.', 'tomorrow → the next day.']] },
    { d: '«Where do you live?» he asked me.', st: [['He asked me where do you live?', 'Verbo introductor: asked.'], ['He asked me where you live.', 'Orden afirmativo: sin do y sin interrogación.'], ['He asked me where I live.', 'Pronombre: you → I.'], ['He asked me where I lived.', 'Tiempo: live → lived.']] },
    { d: '«Have you finished the project?» the teacher asked us.', st: [['The teacher asked us if…', 'Pregunta de sí/no → if / whether.'], ['The teacher asked us if you have finished the project.', 'Orden afirmativo.'], ['The teacher asked us if we have finished the project.', 'Pronombre: you → we.'], ['The teacher asked us if we had finished the project.', 'Tiempo: have finished → had finished.']] },
    { d: '«Don’t swim here,» the lifeguard told us.', st: [['The lifeguard told us…', 'Orden: tell + persona.'], ['The lifeguard told us not to swim here.', 'not to + infinitivo.'], ['The lifeguard told us not to swim there.', 'Lugar: here → there.']] }];
  var k = 0;
  root.innerHTML += '<div class="ctl">' + sel('f', 'Direct speech', F.map(function (f) { return f.d; })) + btn('Siguiente cambio →', 'data-n') + btn('Reiniciar', 'data-r') + '</div><div class="out" data-out></div>';
  function draw() { var f = F[SV(root, 'f')], h = '<p><b>Direct:</b> ' + esc(f.d) + '</p><ol>';
    for (var j = 0; j < k && j < f.st.length; j++) h += '<li><span style="' + (j === k - 1 ? 'color:' + CSS.c4 + ';font-weight:700' : '') + '">' + esc(f.st[j][0]) + '</span> <span class="muted">· ' + f.st[j][1] + '</span></li>';
    h += '</ol>' + (k >= f.st.length ? '✓ <b>Reported:</b> ' + esc(f.st[f.st.length - 1][0]) : '<span class="muted">Pulsa «Siguiente cambio».</span>');
    $(root, '[data-out]').innerHTML = h; }
  $(root, '[data-k="f"]').addEventListener('input', function () { k = 0; draw(); });
  $(root, '[data-n]').addEventListener('click', function () { k++; draw(); });
  $(root, '[data-r]').addEventListener('click', function () { k = 0; draw(); });
  draw();
};

/* 8 · relatives */
S.relatives = function (root) {
  var O_ = ['who', 'which', 'that', 'whose', 'where', 'when', '— (ninguno)'];
  var it = [
    ['The woman ___ lives next door is a nurse.', [0, 2], 'Persona, sujeto, especificativa: who o that.'],
    ['Cartagena, ___ is on the coast, has a Roman theatre.', [1], 'Cosa, explicativa (con comas): solo which.'],
    ['That is the girl ___ father plays for FC Cartagena.', [3], 'Posesión: whose.'],
    ['The village ___ I grew up is near Caravaca.', [4], 'Lugar donde ocurre algo: where.'],
    ['I still remember the day ___ we met.', [5, 2, 6], 'Tiempo: when; también that o nada en registro informal.'],
    ['The book ___ you lent me was great.', [1, 2, 6], 'Cosa, objeto: which, that o nada.'],
    ['My sister, ___ studies in Valencia, is coming home.', [0], 'Persona, explicativa: solo who.'],
    ['He failed the test, ___ surprised everyone.', [1], 'Which se refiere a toda la oración anterior.']];
  var i = 0, ok = 0, done = 0;
  root.innerHTML += '<div data-q></div><div class="out" data-out></div>';
  function draw() { var x = it[i % it.length];
    $(root, '[data-q]').innerHTML = '<p><b>' + (i % it.length + 1) + '/' + it.length + '.</b> ' + esc(x[0]) + '</p>' + O_.map(function (o, j) { return btn(esc(o), 'data-j="' + j + '"'); }).join('');
    $$(root, '[data-j]').forEach(function (b) { b.addEventListener('click', function () { var j = +b.getAttribute('data-j'), bien = x[1].indexOf(j) >= 0; done++; if (bien) ok++;
      $(root, '[data-out]').innerHTML = (bien ? '✓ <b>Correct.</b> ' : '✗ <b>No.</b> Válido: <b>' + x[1].map(function (q) { return O_[q]; }).join(', ') + '</b>. ') + x[2] + '<br><span class="muted">Aciertos: ' + ok + ' de ' + done + '</span> ' + btn('Next →', 'data-next');
      $(root, '[data-next]').addEventListener('click', function () { i++; $(root, '[data-out]').innerHTML = ''; draw(); }); }); }); }
  draw();
};

/* 9 · certainty */
S.certainty = function (root) {
  var SIT = [['Her car isn’t here.', 'she / be at work', 'she / leave early'], ['The lights are off.', 'they / be at home', 'they / go to bed'], ['He’s smiling.', 'he / be happy', 'he / get good news']];
  function modal(c, pa) { if (c < 15) return pa ? "can't have" : "can't"; if (c < 45) return pa ? 'might have' : 'might'; if (c < 65) return pa ? 'may have' : 'may'; if (c < 88) return pa ? 'may well have' : 'should'; return pa ? 'must have' : 'must'; }
  var PP = { be: 'been', leave: 'left', go: 'gone', get: 'got', pass: 'passed' };
  root.innerHTML += '<div class="ctl">' + slider('c', 'certeza (%)', 0, 100, 1, 95) + sel('p', 'Tiempo', ['present', 'past']) + '</div><div class="out" data-out></div>';
  wire(root, function () { var c = V(root, 'c'), pa = SV(root, 'p') === 1, m = modal(c, pa); O(root, 'c', c + ' %');
    var col = c < 15 ? CSS.c5 : c < 65 ? CSS.c3 : c < 88 ? CSS.ac : CSS.c6;
    var ej = SIT.map(function (s) { var x = (pa ? s[2] : s[1]).split(' / '), v = x[1].split(' '), vb = pa ? PP[v[0]] + (v.length > 1 ? ' ' + v.slice(1).join(' ') : '') : x[1];
      return '<li>' + esc(s[0]) + ' → <i>' + x[0].charAt(0).toUpperCase() + x[0].slice(1) + ' <b style="color:' + col + '">' + m + '</b> ' + esc(vb) + '.</i></li>'; }).join('');
    $(root, '[data-out]').innerHTML = '<span style="font-size:1.3em;color:' + col + ';font-weight:700">' + m + (pa ? ' + participle' : ' + verb') + '</span><ul>' + ej + '</ul><span class="muted">' + (c < 15 ? 'Seguro que no: can’t (nunca mustn’t).' : c >= 88 ? 'Seguro que sí: must.' : c >= 65 ? (pa ? 'May well have: muy probable. (Should have en pasado suena a crítica: «deberías haber…».)' : 'Should: lo esperable, aunque no seguro.') : 'Posibilidad: may, might o could.') + '</span>'; });
};

/* 10 · cloze */
S.cloze = function (root) {
  var G = [['For centuries, the huerta of Murcia has ', ['fed', 'feeding', 'feed'], 0, 'has + participio: present perfect.'],
    [' thousands of families. ', ['Although', 'Despite', 'However'], 1, 'Detrás viene un sustantivo (the growth): despite.'],
    [' the growth of the city, many orchards still survive, ', ['which', 'who', 'where'], 0, 'Explicativa sobre cosas: which.'],
    [' are watered by an ancient network of channels. Farmers are proud ', ['of', 'for', 'about'], 0, 'proud of: colocación fija.'],
    [' keeping this tradition alive, but young people are less interested in ', ['to work', 'working', 'work'], 1, 'Preposición + -ing.'],
    [' the land. ', ['As a result', 'For instance', 'Moreover'], 0, 'Introduce una consecuencia.'],
    [', some fields ', ['have been abandoned', 'have abandoned', 'are abandoning'], 0, 'Pasiva: los campos no abandonan, son abandonados.'],
    [' in recent years. If nothing ', ['is done', 'will be done', 'was done'], 0, 'Primer condicional: presente tras if, nunca will.'],
    [', this landscape could disappear.', null]];
  var h = '<p style="line-height:2.4">';
  G.forEach(function (g, i) { h += esc(g[0]); if (g[1]) h += '<select data-g="' + i + '"><option value="-1">…</option>' + g[1].map(function (o, j) { return '<option value="' + j + '">' + (String.fromCharCode(65 + j)) + ') ' + esc(o) + '</option>'; }).join('') + '</select>'; });
  root.innerHTML += h + '</p>' + btn('Corregir', 'data-c') + btn('Borrar', 'data-r') + '<div class="out" data-out>Elige una opción en cada hueco y pulsa «Corregir».</div>';
  $(root, '[data-c]').addEventListener('click', function () { var ok = 0, n = 0, li = '';
    G.forEach(function (g, i) { if (!g[1]) return; n++; var s = $(root, '[data-g="' + i + '"]'), v = +s.value, bien = v === g[2]; if (bien) ok++;
      s.style.outline = '2px solid ' + (bien ? CSS.c6 : CSS.c4);
      if (!bien) li += '<li>Hueco ' + n + ': <b>' + esc(g[1][g[2]]) + '</b>. ' + g[3] + '</li>'; });
    $(root, '[data-out]').innerHTML = '<b>' + ok + ' / ' + n + '</b> correctas.' + (li ? '<ul>' + li + '</ul>' : ' ✓ ¡Perfecto!'); });
  $(root, '[data-r]').addEventListener('click', function () { $$(root, '[data-g]').forEach(function (s) { s.value = '-1'; s.style.outline = ''; }); $(root, '[data-out]').innerHTML = 'Elige una opción en cada hueco y pulsa «Corregir».'; });
};

/* 11 · essay checker */
var LINK = ['moreover', 'furthermore', 'in addition', 'besides', 'however', 'although', 'despite', 'in spite of', 'whereas', 'nevertheless', 'on the one hand', 'on the other hand', 'therefore', 'as a result', 'consequently', 'because of', 'due to', 'for example', 'for instance', 'such as', 'firstly', 'secondly', 'finally', 'to begin with', 'in conclusion', 'to sum up', 'all in all', 'in my opinion', 'since', 'as long as', 'even though', 'what is more'];
var INF = [["don't", 'do not'], ["doesn't", 'does not'], ["can't", 'cannot'], ["won't", 'will not'], ["it's", 'it is'], ["i'm", 'I am'], ["isn't", 'is not'], ["aren't", 'are not'], ["didn't", 'did not'], ["they're", 'they are'], ["we're", 'we are'], ["i'd", 'I would'], ["shouldn't", 'should not'], ['gonna', 'going to'], ['wanna', 'want to'], ['kids', 'children / young people'], ['stuff', 'things'], ['a lot of', 'many / a large number of'], ['really', 'extremely / particularly'], ['get', 'obtain / become (según el caso)'], ['ok', 'acceptable'], ['cool', 'positive / interesting'], ['u', 'you'], ["'cause", 'because'], ['thanks', 'thank you'], ['info', 'information'], ['i want', 'I would like'], ['hi', 'Dear…'], ['hey', 'Dear…']];
function revisa(t) { var lw = ' ' + t.toLowerCase().replace(/[’]/g, "'").replace(/[^a-z0-9'\s]/g, ' ').replace(/\s+/g, ' ') + ' ';
  var con = LINK.filter(function (l) { return lw.indexOf(' ' + l + ' ') >= 0; });
  var inf = INF.filter(function (x) { return lw.indexOf(' ' + x[0] + ' ') >= 0; });
  return { n: words(t).length, par: t.split(/\n\s*\n|\n/).filter(function (p) { return p.trim(); }).length, con: con, inf: inf, exc: (t.match(/!/g) || []).length }; }
S.essay = function (root) {
  root.innerHTML += '<textarea data-k="t" rows="10" style="width:100%;font:inherit;padding:8px" placeholder="Write your text here (100–150 words). Separate paragraphs with a blank line."></textarea><div class="out" data-out></div>';
  wire(root, function () { var t = $(root, '[data-k="t"]').value, r = revisa(t), li = [];
    if (!r.n) { $(root, '[data-out]').innerHTML = 'Escribe o pega tu redacción. Objetivo: 100–150 palabras, 3 o 4 párrafos y al menos 4 conectores distintos.'; return; }
    var okN = r.n >= 100 && r.n <= 150, bar = '<div style="height:12px;background:var(--line);border-radius:6px;overflow:hidden;margin:6px 0;max-width:420px"><div style="height:12px;width:' + Math.min(100, r.n / 2) + '%;background:' + (okN ? CSS.c6 : CSS.c4) + '"></div></div>';
    li.push((okN ? '✓ ' : '✗ ') + '<b>' + r.n + ' palabras</b>' + (r.n < 100 ? ': te faltan ' + (100 - r.n) + '.' : r.n > 150 ? ': te sobran ' + (r.n - 150) + '.' : '.'));
    li.push((r.par >= 4 ? '✓ ' : '✗ ') + r.par + ' párrafo(s)' + (r.par < 4 ? ': organiza en introducción, dos de desarrollo y conclusión.' : '.'));
    li.push((r.con.length >= 5 ? '✓ ' : '✗ ') + r.con.length + ' conectores distintos' + (r.con.length ? ': <i>' + r.con.join(', ') + '</i>' : '') + (r.con.length < 5 ? '. Añade más (moreover, however, as a result…).' : '.'));
    if (r.inf.length) li.push('✗ Registro informal: ' + r.inf.map(function (x) { return '<b>' + esc(x[0]) + '</b> → ' + esc(x[1]); }).join('; ') + '.'); else li.push('✓ Sin contracciones ni coloquialismos detectados.');
    if (r.exc) li.push('✗ ' + r.exc + ' signo(s) de exclamación: evítalos en un ensayo.');
    if (!/in conclusion|to sum up|all in all|to conclude/i.test(t)) li.push('✗ No hay conector de conclusión (in conclusion, to sum up…).');
    $(root, '[data-out]').innerHTML = bar + '<ul><li>' + li.join('</li><li>') + '</li></ul><span class="muted">Revisión automática orientativa: no sustituye la corrección de gramática y contenido.</span>'; });
};

/* 12 · formal email */
S.formal = function (root) {
  var EJ = 'Dear Ms Collins,\n\nI am writing to apply for a place on the summer volunteer programme.\n\nCould you tell me whether accommodation is provided?\n\nI look forward to hearing from you.\n\nYours sincerely,\nLucía Martínez';
  root.innerHTML += '<textarea data-k="t" rows="10" style="width:100%;font:inherit;padding:8px">' + esc(EJ) + '</textarea><div class="out" data-out></div>';
  wire(root, function () { var t = $(root, '[data-k="t"]').value, r = revisa(t), li = [], lw = t.toLowerCase();
    var sinNombre = /dear sir or madam|dear sir|dear madam/.test(lw), conNombre = /dear (mr|ms|mrs|miss|dr)\.? [a-z]/.test(lw), inf = /^\s*(hi|hello|hey)\b/.test(lw);
    var fa = /yours faithfully/.test(lw), si = /yours sincerely/.test(lw);
    if (inf) li.push('✗ Saludo informal (Hi / Hello): usa Dear…');
    else if (!sinNombre && !conNombre) li.push('✗ Falta un saludo formal: «Dear Sir or Madam,» o «Dear Ms + apellido,».');
    else li.push('✓ Saludo formal.');
    if (sinNombre && si) li.push('✗ Con «Dear Sir or Madam» la despedida es «Yours faithfully».');
    else if (conNombre && fa) li.push('✗ Con nombre («Dear Ms…») la despedida es «Yours sincerely».');
    else if ((fa || si) && (sinNombre || conNombre)) li.push('✓ La despedida casa con el saludo.');
    else if (fa || si) li.push('· Revisa la despedida cuando corrijas el saludo.');
    else li.push('✗ Falta la despedida (Yours faithfully / Yours sincerely).');
    li.push((/i am writing/.test(lw) ? '✓ ' : '✗ ') + 'Motivo con «I am writing to / about…».');
    li.push((/look forward to hearing/.test(lw) ? '✓ ' : '✗ ') + 'Fórmula de cierre «I look forward to hearing from you».');
    if (/look forward to hear\b/.test(lw)) li.push('✗ «look forward to hear» → «look forward to hearing».');
    var dq = (t.match(/[^.?!\n]+\?/g) || []).filter(function (q) { return !/could you|would you|i would|i wonder|whether|\bif\b/i.test(q); });
    if (dq.length) li.push('✗ Pregunta directa: «' + esc(dq[0].trim()) + '». Mejor indirecta: «Could you tell me whether…?»');
    if (r.inf.length) li.push('✗ Informal: ' + r.inf.map(function (x) { return '<b>' + esc(x[0]) + '</b> → ' + esc(x[1]); }).join('; ') + '.'); else li.push('✓ Sin contracciones ni coloquialismos.');
    if (r.exc) li.push('✗ Evita los signos de exclamación.');
    $(root, '[data-out]').innerHTML = '<b>' + r.n + ' palabras</b> (en 3.º de ESO, unas 100–150)<ul><li>' + li.join('</li><li>') + '</li></ul>'; });
};

/* 2 · narrative tenses */
S.narrative = function (root) {
  var q = document.createElement('div'); root.appendChild(q);
  quiz(q, [
    { q: 'It was a hot night in Cartagena. Everybody ___ (sleep).', o: ['was sleeping', 'slept', 'had slept', 'sleeps'], a: 0, why: 'Fondo de la escena: past continuous.' },
    { q: 'Suddenly, a loud noise ___ (wake) me up.', o: ['woke', 'was waking', 'had woken', 'wakes'], a: 0, why: 'Acción breve que interrumpe: past simple.' },
    { q: 'I looked out of the window: someone ___ (leave) the gate open.', o: ['had left', 'left', 'was leaving', 'has left'], a: 0, why: 'Ocurrió antes: past perfect.' },
    { q: 'While I ___ (go) downstairs, the lights went out.', o: ['was going', 'went', 'had gone', 'go'], a: 0, why: 'While + acción larga.' },
    { q: 'When I was little, I ___ be afraid of the dark.', o: ['used to', 'would', 'was used to', 'use to'], a: 0, why: 'Estado pasado: used to (would no va con estados).' },
    { q: 'Every summer my grandfather ___ take us fishing in Mazarrón.', o: ['would', 'was', 'had', 'is used to'], a: 0, why: 'Acción repetida en el pasado: would o used to.' },
    { q: 'In the end, it ___ only the neighbour’s cat!', o: ['was', 'had been being', 'is', 'has been'], a: 0, why: 'Final de la historia: past simple.' }], 'Hueco');
};

/* 3 · future forms */
S.future = function (root) {
  var q = document.createElement('div'); root.appendChild(q);
  quiz(q, [
    { q: '«The phone is ringing.» — «OK, I ___ answer it.»', o: ['’ll', '’m going to', '’m answering', 'answer'], a: 0, why: 'Decisión espontánea: will.' },
    { q: '«Look at that car! It ___ crash!»', o: ['’s going to', 'will', 'crashes', '’ll be crashing'], a: 0, why: 'Predicción con pruebas: going to.' },
    { q: '«I ___ my grandparents in Lorca on Saturday. We arranged it last week.»', o: ['’m visiting', '’ll visit', 'visit', '’ll have visited'], a: 0, why: 'Plan acordado: present continuous.' },
    { q: '«The train to Águilas ___ at 10.15.»', o: ['leaves', 'is going to leave', 'will be leaving', 'is leave'], a: 0, why: 'Horario: present simple.' },
    { q: '«By the end of June we ___ all the exams.»', o: ['will have finished', 'will finish', 'are finishing', 'finish'], a: 0, why: 'By + momento futuro: future perfect.' },
    { q: '«Don’t call at 8. I ___ dinner then.»', o: ['’ll be having', '’ll have', 'have', '’m going to have had'], a: 0, why: 'En curso en un momento futuro: future continuous.' },
    { q: '«I’ll text you as soon as I ___.»', o: ['arrive', 'will arrive', '’m going to arrive', 'would arrive'], a: 0, why: 'Tras as soon as: presente.' }], 'Situación');
};

/* 5 · comparatives */
var ADJ = [['old', 'older', 'the oldest', 'Cartagena', 'Murcia', 'Cartagena is one of the oldest cities in Spain.'], ['hot', 'hotter', 'the hottest', 'August', 'May', 'August is usually the hottest month of the year.'],
  ['big', 'bigger', 'the biggest', 'the Mar Menor', 'the Albufera lagoon', 'The Mar Menor is the biggest saltwater lagoon in Spain.'], ['busy', 'busier', 'the busiest', 'La Manga in summer', 'La Manga in winter', 'August is the busiest time of the year in La Manga.'],
  ['good', 'better', 'the best', 'this paparajote', 'the last one', 'This is the best paparajote I have ever eaten.'], ['bad', 'worse', 'the worst', 'the traffic at 8 am', 'the traffic at 11 am', '8 am is the worst time to drive into Murcia.'],
  ['far', 'further', 'the furthest', 'Caravaca', 'Molina de Segura', 'Of these three towns, Caravaca is the furthest from Cartagena.'], ['beautiful', 'more beautiful', 'the most beautiful', 'Calblanque', 'many other beaches', 'Many people think Calblanque is the most beautiful beach in the Region.'],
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

/* 3 · present perfect o past simple */
S.perfect = function (root) {
  quiz(root, [
    { q: 'I ___ (live) in Cartagena since 2019.', o: ['have lived', 'lived', 'am living', 'live'], a: 0, why: '«since» + punto de inicio: la acción sigue hasta ahora → present perfect.' },
    { q: 'We ___ (go) to Calblanque last weekend.', o: ['went', 'have gone', 'have been', 'go'], a: 0, why: '«last weekend» es un momento terminado → past simple.' },
    { q: 'Have you ___ been to London?', o: ['ever', 'yet', 'ago', 'last'], a: 0, why: '«ever» = alguna vez, en preguntas.' },
    { q: 'She hasn\'t finished her homework ___.', o: ['yet', 'already', 'just', 'ever'], a: 0, why: '«yet» va al final en negativas y preguntas.' },
    { q: 'I ___ seen that film. It\'s great!', o: ['have already', 'already', 'did already', 'have yet'], a: 0, why: '«already» entre have y el participio.' },
    { q: 'They have known each other ___ ten years.', o: ['for', 'since', 'ago', 'during'], a: 0, why: '«for» + duración; «since» + punto de inicio.' },
    { q: 'When ___ you start playing the guitar?', o: ['did', 'have', 'were', 'has'], a: 0, why: 'Pregunta con «when» → past simple.' },
    { q: 'He\'s ___ arrived: he\'s taking off his coat.', o: ['just', 'yet', 'ever', 'for'], a: 0, why: '«just» = acaba de.' }], 'Choose');
};
})();
