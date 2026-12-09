/* Simuladores propios de Historia de la Filosofía. Se registran en window.AE_SIMS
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

/* explorador genérico: items [[nombre, {campo: texto}]], campos [[clave, etiqueta]] */
function explorador(root, etiqueta, items, campos) {
  root.innerHTML += '<div class="ctl">' + sel('i', etiqueta, items.map(function (x) { return x[0]; })) + '</div><div class="out" data-out></div>';
  wire(root, function () { var it = items[SV(root, 'i')];
    $(root, '[data-out]').innerHTML = '<b style="font-size:1.1em">' + esc(it[0]) + '</b>' + campos.map(function (c) { return it[1][c[0]] ? '<br><b>' + c[1] + ':</b> ' + it[1][c[0]] : ''; }).join(''); });
}

/* 1 · ¿antes o después? */

function barra(partes) { return '<div style="display:flex;height:28px;border-radius:8px;overflow:hidden;margin:8px 0">' + partes.map(function (p) { return '<div style="width:' + p[0] + '%;background:' + p[1] + ';color:#fff;font-size:12px;display:flex;align-items:center;justify-content:center;white-space:nowrap;overflow:hidden">' + p[2] + '</div>'; }).join('') + '</div>'; }

/* 1 · presocráticos */
S.presocraticos = function (root) {
  explorador(root, 'Filósofo', [
    ['Tales de Mileto', { arje: 'el agua', cambio: 'todo procede del agua y vuelve a ella', arg: 'la humedad es necesaria para la vida y las semillas', rel: 'primer paso del mito al logos' }],
    ['Anaximandro', { arje: 'el ápeiron, lo indeterminado e ilimitado', cambio: 'de él se separan los contrarios (caliente y frío, seco y húmedo)', arg: 'si el principio fuera un elemento concreto, destruiría a los demás', rel: 'primera idea abstracta de principio' }],
    ['Pitágoras', { arje: 'el número', cambio: 'la realidad tiene estructura matemática y armonía', arg: 'las notas musicales dependen de proporciones numéricas', rel: 'Platón: la matemática como paso hacia las Ideas' }],
    ['Heráclito', { arje: 'el fuego; todo es devenir regido por el logos', cambio: 'todo fluye; los contrarios luchan y se equilibran', arg: 'nadie se baña dos veces en el mismo río', rel: 'Nietzsche lo admira; Platón lo usa para describir el mundo sensible' }],
    ['Parménides', { arje: 'el ser, uno, eterno e inmóvil', cambio: 'es imposible: sería pasar del no ser al ser', arg: 'el ser es y el no ser no es; solo la razón conoce la verdad', rel: 'Platón: el mundo de las Ideas es inmutable; Descartes: razón frente a sentidos' }],
    ['Empédocles', { arje: 'cuatro raíces: tierra, agua, aire y fuego', cambio: 'mezcla y separación por amor y odio', arg: 'concilia la permanencia (elementos) con el cambio (mezclas)', rel: 'teoría de los cuatro elementos de Aristóteles' }],
    ['Demócrito', { arje: 'átomos indivisibles y vacío', cambio: 'los átomos se mueven, chocan y se combinan mecánicamente', arg: 'si dividiéramos sin fin, no quedaría nada; debe haber partículas últimas', rel: 'mecanicismo moderno (Descartes) y materialismo (Marx estudió a Demócrito en su tesis)' }],
    ['Protágoras (sofista)', { arje: 'no busca un arjé: se interesa por el ser humano', cambio: '—', arg: 'el hombre es la medida de todas las cosas (relativismo)', rel: 'Sócrates y Platón lo critican; Nietzsche y el perspectivismo lo recuperan en parte' }],
    ['Sócrates', { arje: 'no busca un arjé: busca definiciones universales de las virtudes', cambio: '—', arg: 'solo sé que no sé nada; quien conoce el bien lo hace', rel: 'Platón (Ideas); Aristóteles critica su intelectualismo (acrasia)' }]],
    [['arje', 'Principio'], ['cambio', 'El cambio'], ['arg', 'Idea o argumento clave'], ['rel', 'Para relacionar']]);
};

/* 2 · caverna */
S.caverna = function (root) {
  var N = [['Sombras en la pared', 'eikasía (imaginación)', 'imágenes, sombras, reflejos', 'opinión (doxa)', 'Creer lo primero que vemos en un vídeo recortado.'],
    ['Objetos que pasan tras el muro', 'pístis (creencia)', 'cosas sensibles', 'opinión (doxa)', 'Fiarse de lo que se ve, sin preguntar por qué es así.'],
    ['Reflejos fuera de la caverna', 'diánoia (razonamiento)', 'entes matemáticos', 'ciencia (episteme)', 'Demostrar el teorema de Pitágoras con un dibujo, que solo es una ayuda.'],
    ['Las cosas a la luz y el sol', 'nóesis (inteligencia)', 'Ideas y la Idea de Bien', 'ciencia (episteme)', 'Comprender qué es la justicia en sí, no solo casos justos.']];
  root.innerHTML += '<div class="ctl">' + slider('n', 'nivel', 1, 4, 1, 1) + '</div><div class="out" data-out></div>';
  wire(root, function () { var k = V(root, 'n'), x = N[k - 1]; O(root, 'n', k);
    var esc4 = [0, 1, 2, 3].map(function (i) { return '<div style="flex:1;padding:6px;text-align:center;border-radius:6px;margin:2px;background:' + (i < k ? CSS.ac : '#8882') + ';color:' + (i < k ? '#fff' : 'inherit') + ';font-size:12px">' + (i + 1) + '</div>'; }).join('');
    $(root, '[data-out]').innerHTML = '<div style="display:flex">' + esc4 + '</div><p><b>' + x[0] + '</b></p><b>Conocimiento:</b> ' + x[1] + '<br><b>Objeto:</b> ' + x[2] + '<br><b>Grupo:</b> ' + x[3] + '<br><b>Hoy:</b> ' + x[4] + (k === 4 ? '<p class="muted">Y el filósofo debe volver a bajar para ayudar a los demás: es la tarea política de la República.</p>' : ''); });
};

/* 3 · término medio */
S['termino-medio'] = function (root) {
  var VS = [['Valentía', 'cobardía', 'temeridad', 'ante el peligro'], ['Templanza', 'insensibilidad', 'desenfreno', 'ante los placeres'], ['Generosidad', 'tacañería', 'derroche', 'con el dinero'],
    ['Amabilidad', 'antipatía', 'adulación', 'en el trato'], ['Veracidad', 'falsa modestia', 'jactancia', 'al hablar de uno mismo'], ['Mansedumbre', 'indolencia', 'irascibilidad', 'ante la ofensa']];
  root.innerHTML += '<div class="ctl">' + sel('v', 'Virtud', VS.map(function (x) { return x[0]; })) + slider('x', 'grado', 0, 100, 1, 50) + '</div><div class="out" data-out></div>';
  wire(root, function () { var v = VS[SV(root, 'v')], x = V(root, 'x'); O(root, 'x', x);
    var zona = x < 35 ? 'def' : x > 65 ? 'exc' : 'med';
    var col = zona === 'med' ? CSS.ac : CSS.c5;
    var h = '<div style="position:relative;height:34px;margin:10px 0;display:flex"><div style="flex:35;background:' + CSS.c5 + ';opacity:.25"></div><div style="flex:30;background:' + CSS.ac + ';opacity:.25"></div><div style="flex:35;background:' + CSS.c5 + ';opacity:.25"></div><div style="position:absolute;left:calc(' + x + '% - 7px);top:3px;width:14px;height:28px;border-radius:7px;background:' + col + '"></div></div>';
    h += '<div style="display:flex;justify-content:space-between;font-size:12px"><span>' + v[1] + '</span><b>' + v[0].toLowerCase() + '</b><span>' + v[2] + '</span></div>';
    h += '<p>' + (zona === 'med' ? '✓ <b>Término medio:</b> ' + v[0].toLowerCase() + ' ' + v[3] + '.' : '✗ <b>Vicio por ' + (zona === 'def' ? 'defecto' : 'exceso') + ':</b> ' + (zona === 'def' ? v[1] : v[2]) + '.') + '</p>';
    h += '<p class="muted">El medio no es una media aritmética: lo fija la prudencia según la persona y la situación. Para un bombero, la valentía exige más que para un estudiante en un examen.</p>';
    $(root, '[data-out]').innerHTML = h; });
};

/* 4 · dos ciudades */
S.ciudades = function (root) {
  quiz(root, [
    { q: 'Alguien dona parte de su sueldo a Cáritas sin que nadie lo sepa, por amor al prójimo.', o: ['Ciudad de Dios', 'Ciudad terrena'], a: 0, why: 'Amor a Dios y al prójimo, ordenado; Agustín: «ama y haz lo que quieras».' },
    { q: 'Un político usa su cargo para enriquecerse y que lo admiren.', o: ['Ciudad de Dios', 'Ciudad terrena'], a: 1, why: 'Amor a sí mismo y a la gloria: es la ciudad terrena.' },
    { q: 'Un estudiante copia para sacar mejor nota que su amigo.', o: ['Ciudad de Dios', 'Ciudad terrena'], a: 1, why: 'Prefiere un bien inferior (la nota, quedar por encima): mal uso del libre albedrío.' },
    { q: 'Una persona reconoce que quiere hacer el bien pero no lo consigue y pide ayuda.', o: ['Ciudad de Dios', 'Ciudad terrena'], a: 0, why: 'Para Agustín la voluntad herida necesita la gracia; reconocerlo es humildad.' },
    { q: '¿Es el mal una sustancia creada por Dios?', o: ['Sí', 'No'], a: 1, why: 'El mal es privación de bien; Dios no lo crea.' },
    { q: 'Según Agustín, ¿el Imperio romano era la ciudad terrena?', o: ['Sí, exactamente', 'No: las ciudades son dos amores mezclados'], a: 1, why: 'En todo Estado conviven ciudadanos de ambas ciudades hasta el final de la historia.' }], 'Situación');
};

/* 5 · cinco vías */
S.vias = function (root) {
  var VI = [['1. Movimiento', 'Las cosas se mueven (pasan de potencia a acto).', 'Todo lo que se mueve es movido por otro.', 'No se puede seguir al infinito en la serie de motores.', 'Primer motor inmóvil.'],
    ['2. Causalidad eficiente', 'Hay un orden de causas eficientes.', 'Nada es causa de sí mismo.', 'No se puede seguir al infinito en la serie de causas.', 'Primera causa eficiente.'],
    ['3. Contingencia', 'Hay seres que pueden ser y no ser.', 'Si todo fuera contingente, alguna vez no habría habido nada.', 'De la nada no sale nada; tampoco hay serie infinita de seres necesarios causados.', 'Ser necesario por sí mismo.'],
    ['4. Grados de perfección', 'Hay cosas más y menos buenas, verdaderas, nobles.', 'El más y el menos se dicen respecto a un máximo.', 'El máximo en un género es causa de todo lo de ese género.', 'Ser perfectísimo, causa de toda perfección.'],
    ['5. Orden o finalidad', 'Seres sin inteligencia actúan por un fin.', 'Lo que no conoce no tiende a un fin si no lo dirige alguien que conoce.', 'Como la flecha dirigida por el arquero.', 'Inteligencia ordenadora del universo.']];
  root.innerHTML += '<div class="ctl">' + sel('v', 'Vía', VI.map(function (x) { return x[0]; })) + slider('p', 'paso', 1, 4, 1, 1) + '</div><div class="out" data-out></div>';
  wire(root, function () { var v = VI[SV(root, 'v')], p = V(root, 'p'); O(root, 'p', p);
    var L = ['Hecho de experiencia', 'Principio', 'Sin serie infinita', 'Conclusión'];
    $(root, '[data-out]').innerHTML = L.map(function (l, i) { return '<p style="opacity:' + (i < p ? 1 : .25) + '"><b>' + (i + 1) + '. ' + l + ':</b> ' + v[i + 1] + '</p>'; }).join('') + (p === 4 ? '<p class="muted">«Y a esto todos lo llaman Dios.» Observa que la vía no demuestra la Trinidad: eso es materia de fe.</p>' : ''); });
};

/* 6 · duda */
S.duda = function (root) {
  var CR = [['El bastón metido en el agua está torcido', 1], ['Estoy sentado junto al fuego', 2], ['Tengo manos y cuerpo', 2], ['2 + 3 = 5', 3], ['Un cuadrado tiene cuatro lados', 3], ['Ahora estoy pensando', 4]];
  var D = ['ninguna duda', 'los sentidos engañan', 'quizá estoy soñando', 'un genio maligno me engaña'];
  root.innerHTML += '<div class="ctl">' + slider('d', 'nivel de duda', 0, 3, 1, 0) + '</div><div class="out" data-out></div>';
  wire(root, function () { var d = V(root, 'd'); O(root, 'd', d);
    var h = '<p><b>Duda activa:</b> ' + D[d] + '</p>';
    CR.forEach(function (c) { var cae = c[1] <= d; h += chip((cae ? '✗ ' : '✓ ') + esc(c[0]), cae ? CSS.c5 : CSS.ac, cae ? 'text-decoration:line-through;opacity:.6' : ''); });
    h += d === 3 ? '<p>Solo resiste <b>«estoy pensando»</b>: aunque el genio me engañe, para ser engañado tengo que existir. <b>Pienso, luego existo.</b></p>' : '<p class="muted">Sube el nivel de duda para ver qué creencias caen.</p>';
    $(root, '[data-out]').innerHTML = h; });
};

/* 7 · impresiones */
S.impresiones = function (root) {
  explorador(root, 'Idea', [
    ['Rojo', { tipo: 'idea simple', imp: 'impresión de color rojo (ver una amapola)', ver: '✓ Tiene contenido: procede de una impresión.' }],
    ['Caballo', { tipo: 'idea compleja', imp: 'forma, color, tamaño, relincho… impresiones de caballos vistos', ver: '✓ Legítima: se compone de ideas simples con impresiones.' }],
    ['Unicornio', { tipo: 'idea compleja inventada', imp: 'caballo + cuerno, combinadas por la imaginación', ver: '✓ Tiene contenido (sus partes vienen de impresiones), pero no corresponde a un hecho.' }],
    ['Conexión causal necesaria', { tipo: 'idea de relación', imp: 'no hay impresión externa; solo sucesión y conjunción constante. La impresión es interna: el hábito de esperar', ver: '⚠ No conocemos la necesidad: creemos en ella por costumbre.' }],
    ['Sustancia material', { tipo: 'idea metafísica', imp: 'solo percibimos cualidades (color, dureza), no un soporte', ver: '✗ No hay impresión: no podemos demostrar que exista.' }],
    ['Yo (alma)', { tipo: 'idea metafísica', imp: 'cuando miro dentro solo encuentro percepciones que se suceden', ver: '✗ El yo es un haz de percepciones.' }],
    ['Dios', { tipo: 'idea metafísica', imp: 'ampliamos sin límite ideas de bondad y sabiduría', ver: '✗ No se puede demostrar con la razón; es objeto de creencia.' }],
    ['Bueno (moral)', { tipo: 'idea moral', imp: 'impresión interna de aprobación (sentimiento)', ver: '✓ Procede del sentimiento, no de la razón: emotivismo.' }]],
    [['tipo', 'Tipo'], ['imp', 'Impresión de origen'], ['ver', 'Veredicto de Hume']]);
};

/* 8 · imperativo */
S.imperativo = function (root) {
  var M = [['Mentir para salir de un apuro', false, false, 'Si todos mintieran cuando les conviene, nadie creería a nadie y la mentira dejaría de funcionar.', 'Usa al otro solo como medio para mi fin.'],
    ['Prometer devolver un préstamo sabiendo que no lo haré', false, false, 'Las promesas desaparecerían: la máxima se destruye al universalizarse.', 'Trata al prestamista como instrumento.'],
    ['Ayudar a quien lo necesita cuando puedo', true, true, 'Se puede universalizar y además yo querría ese mundo, porque también puedo necesitar ayuda.', 'Reconoce la dignidad del otro.'],
    ['No desarrollar nunca mis talentos', true, false, 'Se puede pensar sin contradicción, pero no querer: como ser racional quiero que mis capacidades se desarrollen.', 'No trato a la humanidad en mí como fin.'],
    ['Copiar en un examen', false, false, 'Si todos copiaran, el examen no mediría nada y copiar no daría ventaja.', 'Engaña a profesores y compañeros.'],
    ['Decir la verdad aunque me perjudique', true, true, 'Universalizable: refuerza la confianza.', 'Respeta la racionalidad del otro.']];
  root.innerHTML += '<div class="ctl">' + sel('m', 'Máxima', M.map(function (x) { return x[0]; })) + '</div><div class="out" data-out></div>';
  wire(root, function () { var m = M[SV(root, 'm')], ok = m[1] && m[2];
    $(root, '[data-out]').innerHTML = '<p><b>1. ¿Puede ser ley universal?</b> ' + (m[1] ? '✓ ' : '✗ ') + m[3] + '</p><p><b>2. ¿Trata a las personas como fines?</b> ' + (m[2] ? '✓ ' : '✗ ') + m[4] + '</p><p>' + (ok ? '✓ <b>Conforme al deber.</b> Tiene valor moral si lo haces <i>por</i> deber, no por interés.' : '✗ <b>Contraria al deber.</b>') + '</p>'; });
};

/* 9 · plusvalía */
S.plusvalia = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('j', 'jornada (h)', 6, 14, 1, 10) + slider('n', 'trabajo necesario (h)', 1, 8, .5, 4) + slider('v', 'valor creado por hora (€)', 10, 40, 1, 20) + '</div><div class="out" data-out></div>';
  wire(root, function () { var j = V(root, 'j'), n = Math.min(V(root, 'n'), j), v = V(root, 'v'); O(root, 'j', j); O(root, 'n', n); O(root, 'v', v);
    var e = j - n, tasa = n ? e / n * 100 : 0;
    $(root, '[data-out]').innerHTML = barra([[n / j * 100, CSS.ac, 'pagado ' + n + ' h'], [e / j * 100, CSS.c5, e > 0 ? 'plusvalía ' + e + ' h' : '']]) +
      '<b>Valor creado en la jornada:</b> ' + (j * v) + ' € · <b>salario:</b> ' + (n * v) + ' € · <b>plusvalía:</b> ' + (e * v) + ' €<br><b>Tasa de plusvalía</b> = excedente / necesario = ' + e + ' / ' + n + ' = <b>' + tasa.toFixed(0) + ' %</b>' +
      '<p class="muted">Alargar la jornada aumenta la plusvalía absoluta; reducir el tiempo necesario (más productividad) aumenta la relativa.</p>'; });
};

/* 10 · valores */
S.valores = function (root) {
  quiz(root, [
    { q: 'Humildad', o: ['Moral de señores', 'Moral de esclavos'], a: 1, why: 'Para Nietzsche el débil convierte su impotencia en virtud.' },
    { q: 'Orgullo de uno mismo', o: ['Moral de señores', 'Moral de esclavos'], a: 0, why: 'El noble se valora a sí mismo y llama «bueno» a lo que afirma su vida.' },
    { q: 'Obediencia', o: ['Moral de señores', 'Moral de esclavos'], a: 1, why: 'Moral de rebaño: someterse a una norma ajena.' },
    { q: 'Creatividad', o: ['Moral de señores', 'Moral de esclavos'], a: 0, why: 'Crear valores propios es la tarea del superhombre.' },
    { q: 'Compasión', o: ['Moral de señores', 'Moral de esclavos'], a: 1, why: 'Nietzsche la ve como debilidad que multiplica el sufrimiento.' },
    { q: 'Salud y fuerza vital', o: ['Moral de señores', 'Moral de esclavos'], a: 0, why: 'Afirmación de la vida, lo dionisíaco.' },
    { q: 'Ascetismo (renunciar al cuerpo)', o: ['Moral de señores', 'Moral de esclavos'], a: 1, why: 'Ideal ascético: niega la vida en nombre de un más allá.' }], 'Valor');
};

/* 11 · perspectivas */
S.perspectivas = function (root) {
  var P = [['Desde el castillo de la Concepción', 'el puerto entero, la bahía y las murallas; los barcos se ven pequeños'],
    ['Desde un barco en la bocana', 'las fortalezas de la entrada, la ciudad al fondo, el arsenal'],
    ['Desde el muelle Alfonso XII', 'el paseo, el ARQUA, las terrazas; no se ve la bocana'],
    ['Para una arqueóloga', 'el puerto púnico y romano bajo las calles'],
    ['Para un estibador', 'contenedores, horarios, grúas y salarios']];
  root.innerHTML += '<p class="muted">Marca perspectivas: cuantas más sumes, más completa es la verdad sobre el puerto.</p><div data-c>' + P.map(function (p, i) { return '<label style="display:block"><input type="checkbox" data-k="p' + i + '"> ' + p[0] + '</label>'; }).join('') + '</div><div class="out" data-out></div>';
  function calc() { var on = P.filter(function (p, i) { return $(root, '[data-k="p' + i + '"]').checked; });
    $(root, '[data-out]').innerHTML = barra([[on.length / P.length * 100, CSS.ac, on.length + ' / ' + P.length]]) + (on.length ? on.map(function (p) { return '• <b>' + p[0] + ':</b> ' + p[1]; }).join('<br>') : 'Elige al menos una.') +
      '<p class="muted">' + (on.length === P.length ? 'Ni siquiera así está «todo»: siempre cabe otra perspectiva. Pero ninguna es falsa: la verdad se construye integrándolas (Ortega).' : 'Cada perspectiva es verdadera pero parcial.') + '</p>'; }
  $$(root, 'input').forEach(function (i) { i.addEventListener('change', calc); }); calc();
};

/* 12 · natural o aprendido */
S.feminismo = function (root) {
  quiz(root, [
    { q: 'Que a las niñas se les regalen muñecas y a los niños herramientas.', o: ['Biológico', 'Construido socialmente'], a: 1, why: 'Es un papel aprendido: Beauvoir, «se llega a ser mujer».' },
    { q: 'La capacidad de gestar.', o: ['Biológico', 'Construido socialmente'], a: 0, why: 'Es un hecho biológico; lo que Beauvoir niega es que de él se deduzca un destino social.' },
    { q: 'Que el cuidado de los mayores recaiga más en las mujeres.', o: ['Biológico', 'Construido socialmente'], a: 1, why: 'Reparto social del trabajo de cuidados.' },
    { q: 'Que en el siglo XVIII se educara a las chicas solo para agradar.', o: ['Biológico', 'Construido socialmente'], a: 1, why: 'Es lo que denuncia Wollstonecraft frente al Emilio de Rousseau.' },
    { q: 'Que haya pocas ingenieras.', o: ['Biológico', 'Construido socialmente'], a: 1, why: 'No hay diferencias de capacidad que lo expliquen; influyen estereotipos y referentes.' },
    { q: 'Que las mujeres no votaran en España antes de 1931.', o: ['Biológico', 'Construido socialmente'], a: 1, why: 'Una ley; la Constitución de 1931 la cambió gracias a Clara Campoamor.' }], 'Rasgo');
};

})();
