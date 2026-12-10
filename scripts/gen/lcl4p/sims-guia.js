/* Simuladores propios de Lengua Castellana y Literatura I. Se registran en window.AE_SIMS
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
S.registro = function (root) {
  var SIT = [
    ['Pedir más plazo para un trabajo', [
      ['Profe, q no me da tiempo, déjame hasta el lunes porfa', 'abreviaturas, tuteo, «porfa», sin saludo'],
      ['Oye, ¿me dejas entregarlo el lunes? Es que voy fatal de tiempo.', 'tuteo, «oye», «voy fatal»: coloquial'],
      ['Hola, ¿podría entregar el trabajo el lunes? He tenido varios exámenes esta semana.', 'cortesía con condicional, motivo claro'],
      ['Estimada profesora: le escribo para solicitarle una prórroga hasta el lunes para la entrega del trabajo, debido a la coincidencia de varios exámenes. Agradezco de antemano su comprensión.', 'saludo formal, usted, léxico preciso, cierre']]],
    ['Quejarse del autobús al instituto', [
      ['El bus llega tarde siempre, es un asco y paso de todo', 'expresiones despectivas, generalización, sin propuesta'],
      ['Tío, el autobús llega tardísimo todos los días, ¡qué rollo!', 'vocativo «tío», intensificadores, exclamación'],
      ['El autobús de la línea 44 suele llegar con veinte minutos de retraso y perdemos la primera clase.', 'dato concreto y consecuencia'],
      ['Por la presente, los alumnos usuarios de la línea 44 desean comunicar que el servicio acumula retrasos de unos veinte minutos, lo que les impide asistir a la primera sesión. Solicitamos que se revise el horario.', 'fórmula de escrito oficial, tercera persona, petición']]],
    ['Invitar a un acto de fin de curso', [
      ['Venid a la fiesta q va a estar to guapa', 'abreviatura, vulgarismo «to»'],
      ['¡Venid el viernes a la fiesta de fin de curso, que va a estar genial!', 'imperativo, exclamación, «genial»'],
      ['Os invitamos a la fiesta de fin de curso, el viernes a las 19:00 en el patio.', 'información completa, tono neutro'],
      ['La dirección del centro tiene el placer de invitarles al acto de clausura del curso, que se celebrará el viernes a las 19:00 en el patio del instituto.', 'fórmula protocolaria, usted, tercera persona']]]];
  var NIV = ['vulgar / descuidado', 'coloquial', 'estándar', 'formal'];
  root.innerHTML += '<div class="ctl">' + sel('s', 'Situación', SIT.map(function (x) { return x[0]; })) + slider('n', 'formalidad', 0, 3, 1, 3) + '</div><div class="out" data-out></div>';
  wire(root, function () { var s = SIT[SV(root, 's')], n = V(root, 'n'), m = s[1][n]; O(root, 'n', NIV[n]);
    var col = [CSS.c4, CSS.c3, CSS.c6, CSS.ac][n];
    $(root, '[data-out]').innerHTML = '<p style="border-left:5px solid ' + col + ';padding:6px 12px;font-size:1.05em">' + esc(m[0]) + '</p><b>Rasgos:</b> ' + esc(m[1]) + '<br>' + (n === 3 ? '✓ Adecuado para un escrito a una institución o a una persona a la que tratas de usted.' : n === 2 ? '✓ Adecuado en la mayoría de situaciones escritas cotidianas.' : n === 1 ? 'Adecuado solo con amigos o familia.' : '✗ Inadecuado casi siempre por escrito: cuida la ortografía y el léxico.'); });
};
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
S.tipotexto = function (root) {
  var O5 = ['narración', 'descripción', 'diálogo', 'exposición', 'argumentación'];
  function q(t, a, why) { return { q: '«' + t + '»', o: O5, a: a, why: why }; }
  quizL(root, [
    q('Aquella mañana, Irene salió temprano. Cruzó la plaza, compró el pan y, de pronto, se encontró con su antiguo profesor.', 0, 'Acciones en pasado ordenadas en el tiempo.'),
    q('La cala es pequeña y tranquila: arena dorada, rocas oscuras a los lados y un agua tan clara que se ven los peces.', 1, 'Dice cómo es un lugar, con adjetivos.'),
    q('—¿Vienes al cine? —Hoy no puedo. —¿Y mañana? —Mañana sí.', 2, 'Intervenciones con raya.'),
    q('Las salinas son lugares donde se obtiene sal al evaporarse el agua del mar por la acción del sol y del viento.', 3, 'Explica con objetividad.'),
    q('Creo que el instituto debería tener más zonas verdes, porque mejoran la concentración y reducen el calor.', 4, 'Opinión y una razón que la apoya.'),
    q('Mi abuelo es alto y delgado, con las manos grandes y una sonrisa tranquila; nunca se enfada.', 1, 'Retrato: aspecto y carácter.'),
    q('El corazón tiene cuatro cavidades: dos aurículas y dos ventrículos.', 3, 'Informa de un tema.')
  ], 'Fragmento');
};
S.noticia = function (root) {
  var Q = { que: ['inaugura una biblioteca', 'limpia una playa', 'gana un concurso de robótica'], quien: ['El ayuntamiento de Lorca', 'Un grupo de 60 estudiantes', 'Un equipo de 1.º de ESO de Cartagena'], cuando: ['este lunes', 'el pasado sábado', 'ayer'],
    donde: ['en el barrio de San Cristóbal', 'en la cala de El Gorguel', 'en Murcia'], como: ['con 5.000 libros nuevos', 'con bolsas y guantes donados', 'con un robot que separa residuos'], porque: ['para acercar la lectura a los jóvenes', 'dentro de una campaña escolar', 'tras meses de trabajo'] };
  var K = [['que', 'Qué'], ['quien', 'Quién'], ['cuando', 'Cuándo'], ['donde', 'Dónde'], ['como', 'Cómo'], ['porque', 'Por qué']];
  root.innerHTML += '<div class="ctl">' + K.map(function (k) { return sel(k[0], k[1], Q[k[0]]); }).join('') + '</div><div class="out" data-out></div>';
  wire(root, function () { var v = {}; K.forEach(function (k) { v[k[0]] = Q[k[0]][SV(root, k[0])]; });
    var tit = v.quien.replace(/^(El|Un) /, function (m) { return m; }) + ' ' + v.que;
    var ent = v.quien + ' ' + v.que.replace(/^inaugura/, 'inauguró').replace(/^limpia/, 'limpió').replace(/^gana/, 'ganó') + ' ' + v.cuando + ' ' + v.donde + ' ' + v.como + ' ' + v.porque + '.';
    $(root, '[data-out]').innerHTML = '<div style="border:1.5px solid var(--line);border-radius:10px;padding:10px"><div style="font-size:1.25em;font-weight:700">' + esc(tit) + '</div><p><i>' + esc(ent) + '</i></p></div><span class="muted">El titular va en presente y sin detalles; la entradilla, en pasado, responde a las seis preguntas. Noticia inventada para practicar.</span>'; });
};
S.tilde = function (root) {
  var EJ = ['arbol', 'cancion', 'examen', 'pajaro', 'reloj', 'lapiz', 'murcia', 'telefono', 'raton', 'facil', 'cesped', 'cartagena', 'adios', 'compas', 'movil'];
  root.innerHTML += '<div class="ctl">' + sel('e', 'Ejemplo', EJ) + '<label>o escribe <input data-k="w" style="font:inherit;width:9em" value="arbol" autocomplete="off"></label></div><p class="muted">Pulsa la sílaba que suena más fuerte:</p><div data-s style="font-size:1.3em"></div><div class="out" data-out></div>';
  function tildar(s) { var m = s.match(/[aeo]/); if (m) return s.slice(0, m.index) + 'áéó'['aeo'.indexOf(m[0])] + s.slice(m.index + 1);
    var k = Math.max(s.lastIndexOf('i'), s.lastIndexOf('u')); return k < 0 ? s : s.slice(0, k) + (s[k] === 'i' ? 'í' : 'ú') + s.slice(k + 1); }
  function draw() { var w = $(root, '[data-k="w"]').value.toLowerCase().replace(/[áéíóú]/g, function (c) { return 'aeiou'['áéíóú'.indexOf(c)]; }).replace(/[^a-zñü]/g, ''), syl = silabas(w);
    $(root, '[data-out]').innerHTML = '';
    if (!syl.length) { $(root, '[data-s]').innerHTML = ''; return; }
    $(root, '[data-s]').innerHTML = syl.map(function (s, i) { return '<button type="button" class="btn" data-i="' + i + '" style="margin:3px">' + esc(s) + '</button>'; }).join('<span class="muted">-</span>');
    $$(root, '[data-i]').forEach(function (b) { b.addEventListener('click', function () { var i = +b.getAttribute('data-i'), pos = syl.length - 1 - i, fin = w.slice(-1), vns = /[aeiouns]$/.test(w), lleva, tipo, regla;
      if (syl.length === 1) { tipo = 'monosílaba'; lleva = false; regla = 'Los monosílabos no llevan tilde, salvo la diacrítica (tú, él, sí, más…).'; }
      else if (pos === 0) { tipo = 'aguda'; lleva = vns; regla = 'Las agudas llevan tilde si acaban en vocal, -n o -s. Esta acaba en «' + fin + '».'; }
      else if (pos === 1) { tipo = 'llana'; lleva = !vns; regla = 'Las llanas llevan tilde si NO acaban en vocal, -n o -s. Esta acaba en «' + fin + '».'; }
      else { tipo = pos === 2 ? 'esdrújula' : 'sobresdrújula'; lleva = true; regla = 'Las ' + tipo + 's llevan tilde siempre.'; }
      var out = syl.map(function (s, j) { return j === i && lleva ? tildar(s) : s; }).join('');
      $(root, '[data-out]').innerHTML = 'Es <b>' + tipo + '</b>. ' + regla + '<br>Se escribe: <b style="font-size:1.3em">' + esc(out) + '</b><br><span class="muted">Ojo: el simulador no detecta hiatos como dí-a o ba-úl, que llevan tilde siempre.</span>'; }); }); }
  $(root, '[data-k="e"]').addEventListener('input', function () { $(root, '[data-k="w"]').value = EJ[SV(root, 'e')]; draw(); });
  $(root, '[data-k="w"]').addEventListener('input', draw); draw();
};
S.escena = function (root) {
  var O4 = ['diálogo', 'acotación', 'aparte', 'monólogo'];
  function q(t, a, why) { return { q: t, o: O4, a: a, why: why }; }
  quizL(root, [
    q('(Un salón con una ventana al fondo. Es de noche.)', 1, 'Entre paréntesis: describe el decorado.'),
    q('ELENA.— ¿Has visto mis llaves? — JORGE.— Están en la mesa.', 0, 'Dos personajes hablan entre sí.'),
    q('JORGE.— (Al público.) Si supiera que las escondí yo…', 2, 'Habla al público sin que el otro le oiga.'),
    q('ELENA.— (Sola en escena.) Otra vez tarde. Siempre igual. ¿Qué hago ahora? Quizá debería salir sin él…', 3, 'Un personaje habla solo en voz alta.'),
    q('(Se apagan las luces. Suena un teléfono.)', 1, 'Indica luz y sonido.')
  ], 'Línea');
};
S.refranes = function (root) {
  quizL(root, [
    { q: 'Más vale tarde…', o: ['que nunca', 'que pronto', 'que mañana', 'que siempre'], a: 0, why: 'Es mejor hacer algo con retraso que no hacerlo.' },
    { q: 'Al que madruga…', o: ['Dios le ayuda', 'le da sueño', 'le sale caro', 'nadie le espera'], a: 0, why: 'El esfuerzo temprano tiene recompensa.' },
    { q: 'En boca cerrada…', o: ['no entran moscas', 'no hay palabras', 'no cabe pan', 'nadie habla'], a: 0, why: 'A veces conviene callar.' },
    { q: 'Quien mucho abarca…', o: ['poco aprieta', 'mucho gana', 'nada pierde', 'bien duerme'], a: 0, why: 'Si haces demasiadas cosas a la vez, no haces bien ninguna.' },
    { q: 'No por mucho madrugar…', o: ['amanece más temprano', 'se gana más', 'se duerme menos', 'llega la suerte'], a: 0, why: 'Las cosas tienen su tiempo; las prisas no lo cambian.' },
    { q: 'Dime con quién andas…', o: ['y te diré quién eres', 'y te diré dónde vas', 'y te acompaño', 'y no me lo digas'], a: 0, why: 'Las compañías dicen mucho de una persona.' },
    { q: 'A buen entendedor…', o: ['pocas palabras bastan', 'mucho que contar', 'buen maestro', 'nada le sobra'], a: 0, why: 'Quien entiende rápido no necesita explicaciones largas.' }
  ], 'Refrán');
};

/* 2 · exposición oral */
S.exposicion = function (root) {
  var TEMAS = ['El Mar Menor', 'Mi deporte favorito', 'Un animal de la Región', 'Un libro que me gustó', 'Un invento importante', 'Mi pueblo o mi barrio'];
  root.innerHTML += '<div class="ctl">' + sel('t', 'Tema', TEMAS) + slider('m', 'minutos', 1, 5, 1, 2) + '</div><div class="out" data-out></div>';
  var IDEAS = [['qué es y dónde está', 'animales y plantas', 'problemas y cómo cuidarlo'], ['cómo se juega', 'qué necesitas', 'por qué te gusta'], ['cómo es', 'dónde vive y qué come', 'cómo protegerlo'],
    ['título y autor', 'de qué trata (sin destripar el final)', 'qué te gustó'], ['qué es y quién lo inventó', 'cómo funciona', 'cómo cambió la vida'], ['dónde está', 'qué lugares tiene', 'tradiciones y fiestas']];
  wire(root, function () { var t = SV(root, 't'), m = V(root, 'm'), s = m * 60, intro = Math.round(s * .15), concl = Math.round(s * .15), des = s - intro - concl, I = IDEAS[t];
    O(root, 'm', m);
    function mmss(x) { return Math.floor(x / 60) + ':' + ('0' + (x % 60)).slice(-2); }
    $(root, '[data-out]').innerHTML = '<b>' + TEMAS[t] + '</b> · ' + m + ' min · unas <b>' + (m * 120) + ' palabras</b> si hablas a ritmo tranquilo (≈120 por minuto)' +
      '<br>1. <b>Introducción</b> (' + mmss(intro) + '): saluda y di de qué vas a hablar.' +
      '<br>2. <b>Desarrollo</b> (' + mmss(des) + '): ' + I.map(function (x, k) { return '<br>&nbsp;&nbsp;· idea ' + (k + 1) + ': ' + x + ' (' + mmss(Math.round(des / 3)) + ')'; }).join('') +
      '<br>3. <b>Conclusión</b> (' + mmss(concl) + '): resume y da las gracias.<br><span class="muted">Escribe solo palabras clave en tu guion y ensaya con un reloj.</span>'; });
};

/* 3 · comprensión lectora */
S.lectura = function (root) {
  root.innerHTML += '<div style="border-left:4px solid var(--tc);padding:6px 12px;margin:8px 0;line-height:1.8"><b>El faro de Cabo de Palos</b><br>En lo alto de un cabo rocoso, al sur de La Manga, se levanta un faro de piedra de más de cincuenta metros de altura. Desde el siglo XIX, su luz avisa a los barcos de que cerca hay rocas y bajos peligrosos. Antes, un farero vivía allí con su familia y subía cada noche la escalera de caracol para encender la lámpara. Hoy el faro funciona de forma automática, pero sigue siendo el vigilante de una costa con mucho tráfico de barcos.</div><p class="muted">Texto escrito para esta guía.</p>';
  quizL(root, [
    { q: '(Literal) ¿Dónde está el faro?', o: ['en un cabo rocoso al sur de La Manga', 'en el puerto de Cartagena', 'en una isla del Mar Menor', 'en la sierra de Cartagena'], a: 0, why: 'Lo dice la primera oración.' },
    { q: '(Literal) ¿Para qué sirve su luz?', o: ['para avisar a los barcos de las rocas', 'para iluminar la playa', 'para decorar el pueblo', 'para pescar de noche'], a: 0, why: 'Avisa de rocas y bajos peligrosos.' },
    { q: '(Inferencia) ¿Por qué hoy no hace falta un farero que suba cada noche?', o: ['porque el faro funciona solo', 'porque ya no hay barcos', 'porque se ha apagado', 'porque se cayó la escalera'], a: 0, why: 'El texto dice que funciona de forma automática.' },
    { q: '(Inferencia) Si la costa tiene «mucho tráfico de barcos», el faro es…', o: ['todavía muy necesario', 'inútil', 'un museo cerrado', 'peligroso'], a: 0, why: 'Muchos barcos, más riesgo de choque con las rocas.' },
    { q: '(Idea principal) ¿Qué frase resume mejor el texto?', o: ['El faro de Cabo de Palos protege a los barcos desde el siglo XIX.', 'Los fareros subían escaleras.', 'La Manga es muy larga.', 'Las rocas son peligrosas.'], a: 0, why: 'Las demás son detalles.' },
    { q: '(Vocabulario) En el texto, «bajos» significa…', o: ['zonas de poca profundidad', 'personas bajitas', 'pisos de abajo', 'sonidos graves'], a: 0, why: 'Palabra polisémica: aquí, fondos poco profundos.' }
  ], 'Pregunta');
};

/* 6 · clases de palabras */
S.clases = function (root) {
  var C = ['sustantivo', 'adjetivo', 'determinante', 'pronombre', 'verbo', 'adverbio', 'preposición', 'conjunción'];
  function q(a, b, c, k, why) { return { q: a + '<b>' + b + '</b>' + c, o: C, a: k, why: why }; }
  quizL(root, [
    q('El ', 'puerto', ' de Cartagena es muy antiguo.', 0, 'Nombra un lugar.'),
    q('Compramos unas sandalias ', 'cómodas', '.', 1, 'Dice cómo son las sandalias.'),
    q('', 'Nuestra', ' clase ganó el concurso.', 2, 'Posesivo que acompaña a «clase».'),
    q('Lucía no vino porque ', 'ella', ' estaba enferma.', 3, 'Sustituye a «Lucía».'),
    q('Los delfines ', 'saltaban', ' junto al barco.', 4, 'Expresa una acción.'),
    q('Mañana iremos ', 'allí', '.', 5, 'Dice dónde.'),
    q('Fuimos ', 'hacia', ' el castillo.', 6, 'Une «fuimos» con «el castillo».'),
    q('Quería salir, ', 'pero', ' llovía.', 7, 'Une dos oraciones y las opone.'),
    q('', 'Aquella', ' gaviota tiene una pata herida.', 2, 'Demostrativo que acompaña a «gaviota».'),
    q('Me gusta mucho ', 'esa', '.', 3, 'Va sola, sin sustantivo: es pronombre.'),
    q('Habló ', 'tranquilamente', ' con su amiga.', 5, 'Dice cómo; acaba en -mente.'),
    q('La ', 'amistad', ' es importante.', 0, 'Sustantivo abstracto.')
  ], 'Palabra');
};

/* 7 · verbos */
var TIEMPOS = {
  'presente': { ar: ['o', 'as', 'a', 'amos', 'áis', 'an'], er: ['o', 'es', 'e', 'emos', 'éis', 'en'], ir: ['o', 'es', 'e', 'imos', 'ís', 'en'] },
  'pretérito perfecto simple': { ar: ['é', 'aste', 'ó', 'amos', 'asteis', 'aron'], er: ['í', 'iste', 'ió', 'imos', 'isteis', 'ieron'], ir: ['í', 'iste', 'ió', 'imos', 'isteis', 'ieron'] },
  'pretérito imperfecto': { ar: ['aba', 'abas', 'aba', 'ábamos', 'abais', 'aban'], er: ['ía', 'ías', 'ía', 'íamos', 'íais', 'ían'], ir: ['ía', 'ías', 'ía', 'íamos', 'íais', 'ían'] },
  'futuro': { ar: ['aré', 'arás', 'ará', 'aremos', 'aréis', 'arán'], er: ['eré', 'erás', 'erá', 'eremos', 'eréis', 'erán'], ir: ['iré', 'irás', 'irá', 'iremos', 'iréis', 'irán'] },
  'condicional': { ar: ['aría', 'arías', 'aría', 'aríamos', 'aríais', 'arían'], er: ['ería', 'erías', 'ería', 'eríamos', 'eríais', 'erían'], ir: ['iría', 'irías', 'iría', 'iríamos', 'iríais', 'irían'] },
  'presente de subjuntivo': { ar: ['e', 'es', 'e', 'emos', 'éis', 'en'], er: ['a', 'as', 'a', 'amos', 'áis', 'an'], ir: ['a', 'as', 'a', 'amos', 'áis', 'an'] }
};
var PERS = ['yo', 'tú', 'él / ella', 'nosotros/as', 'vosotros/as', 'ellos / ellas'];
var IRREG = { ser: 1, ir: 1, estar: 1, tener: 1, hacer: 1, decir: 1, poder: 1, querer: 1, venir: 1, poner: 1, saber: 1, haber: 1, dar: 1, ver: 1, andar: 1, oír: 1, salir: 1, traer: 1, caber: 1, conducir: 1, pedir: 1, dormir: 1, jugar: 1, pensar: 1, contar: 1, volver: 1, sentir: 1, empezar: 1, seguir: 1, leer: 1, caer: 1, oir: 1 };
S.verbo = function (root) {
  var TT = Object.keys(TIEMPOS);
  root.innerHTML += '<div class="ctl"><label>Infinitivo <input data-k="v" value="saltar" style="font:inherit;width:9em" autocomplete="off"></label>' + sel('t', 'Tiempo', TT) + '</div><div class="out" data-out></div>';
  wire(root, function () { var v = $(root, '[data-k="v"]').value.trim().toLowerCase(), t = TT[SV(root, 't')], m = v.match(/^([a-záéíóúñü]+)(ar|er|ir)$/);
    if (!m) { $(root, '[data-out]').innerHTML = 'Escribe un verbo en infinitivo: acabado en -ar, -er o -ir.'; return; }
    var raiz = m[1], c = m[2], conj = c === 'ar' ? '1.ª' : c === 'er' ? '2.ª' : '3.ª', D = TIEMPOS[t][c];
    var aviso = IRREG[v] ? '<br>⚠ <b>' + esc(v) + '</b> es irregular: algunas formas reales son distintas (por ejemplo, ' + ({ ser: 'soy, fui', ir: 'voy, fui', tener: 'tengo, tuve', hacer: 'hago, hice', decir: 'digo, dije', jugar: 'juego', pensar: 'pienso', dormir: 'duermo, durmió', andar: 'anduve', poder: 'puedo, pude', querer: 'quiero, quise', venir: 'vengo, vine', poner: 'pongo, puse', saber: 'sé, supe', estar: 'estoy, estuve', dar: 'doy, di', ver: 'veo, vi', salir: 'salgo, saldré' }[v] || 'mira el diccionario') + '). Aquí ves cómo sería si fuera regular.' : '';
    $(root, '[data-out]').innerHTML = '<b>' + esc(v) + '</b> · ' + conj + ' conjugación · ' + t + (t === 'presente de subjuntivo' ? ' (modo subjuntivo)' : ' (modo indicativo)') + '<br>' +
      PERS.map(function (p, i) { return '<span class="muted" style="display:inline-block;width:8.5em">' + p + '</span><span style="color:var(--fg);font-weight:700">' + esc(raiz) + '</span><span style="color:' + CSS.c4 + ';font-weight:700">' + D[i] + '</span>'; }).join('<br>') +
      '<br><span class="muted">En negro, la raíz; en naranja, la desinencia (persona, número, tiempo y modo).</span>' + aviso; });
};

/* 8 · sujeto */
S.sujeto = function (root) {
  var O = [
    [['Las gaviotas', 'vuelan', 'sobre el puerto'], 0, 'Las gaviotas vuelan: el verbo está en plural como el sujeto.'],
    [['En verano', 'mis primos', 'visitan Cartagena'], 1, '¿Quién visita? Mis primos.'],
    [['Por la mañana', 'llegaron', 'los barcos de pesca'], 2, 'El sujeto puede ir al final: ¿quién llegó? Los barcos.'],
    [['Me', 'encantan', 'los paparajotes'], 2, '¿Qué me encanta? Los paparajotes: «encantan» concuerda con ellos.'],
    [['Ayer', 'comimos', 'en la playa', '(sujeto omitido: nosotros)'], 3, 'No aparece, pero el verbo nos dice que es «nosotros».'],
    [['El faro de Cabo de Palos', 'ilumina', 'el mar'], 0, '¿Quién ilumina? El faro de Cabo de Palos: todo el grupo es el sujeto.'],
    [['¿Vendrá', 'tu hermana', 'a la fiesta?'], 1, '¿Quién vendrá? Tu hermana.']
  ];
  var i = 0, ok = 0, n = 0, d = document.createElement('div'); root.appendChild(d);
  function draw() { var it = O[i % O.length];
    d.innerHTML = '<p><b>Oración ' + (i % O.length + 1) + '/' + O.length + '.</b> Pulsa el sujeto:</p><div>' + it[0].map(function (g, k) { return btn(esc(g), 'data-g="' + k + '"'); }).join('') + '</div><div class="out" data-out></div>';
    $$(d, '[data-g]').forEach(function (b) { b.addEventListener('click', function () { var k = +b.getAttribute('data-g'), bien = k === it[1]; n++; if (bien) ok++;
      $(d, '[data-out]').innerHTML = (bien ? '✓ <b>¡Bien!</b> ' : '✗ <b>No.</b> El sujeto es <b>' + esc(it[0][it[1]]) + '</b>. ') + it[2] + '<br><span class="muted">Aciertos: ' + ok + ' de ' + n + '</span> ' + btn('Siguiente →', 'data-n');
      $(d, '[data-n]').addEventListener('click', function () { i++; draw(); }); }); }); }
  draw();
};

/* 9 · vocabulario */
S.lexico = function (root) {
  quizL(root, [
    { q: 'Sinónimo de «comenzar»:', o: ['empezar', 'terminar', 'comer', 'continuar'], a: 0, why: 'Significan lo mismo.' },
    { q: 'Antónimo de «generoso»:', o: ['egoísta', 'amable', 'simpático', 'rico'], a: 0, why: 'Significa lo contrario.' },
    { q: '¿Qué prefijo convierte «posible» en su contrario?', o: ['im-', 'des-', 're-', 'pre-'], a: 0, why: 'Imposible: ante p y b, in- se escribe im-.' },
    { q: '¿Qué sufijo indica oficio en «frutero»?', o: ['-ero', '-ito', '-mente', '-dad'], a: 0, why: 'Como panadero o pescadero.' },
    { q: '¿Cuál NO es de la familia de «mar»?', o: ['marcar', 'marinero', 'marea', 'marítimo'], a: 0, why: '«Marcar» no tiene relación de significado con el mar.' },
    { q: '«Banco» es una palabra…', o: ['polisémica', 'compuesta', 'antónima', 'esdrújula'], a: 0, why: 'Tiene varios significados.' },
    { q: '«Abrelatas» es una palabra…', o: ['compuesta', 'derivada con prefijo', 'primitiva', 'diminutiva'], a: 0, why: 'Abre + latas.' },
    { q: 'Completa: «Voy ___ ver la película».', o: ['a', 'ha', 'ah', 'hay'], a: 0, why: '«a» es preposición; «ha» es del verbo haber.' },
    { q: 'Diminutivo típico de la Región de Murcia de «pequeño»:', o: ['pequeñico', 'pequeñazo', 'pequeñez', 'empequeñecer'], a: 0, why: 'El sufijo -ico es muy murciano.' }
  ], 'Reto');
};

/* 11 · partes del cuento */
S.cuento = function (root) {
  var P = ['planteamiento', 'nudo', 'desenlace'];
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
