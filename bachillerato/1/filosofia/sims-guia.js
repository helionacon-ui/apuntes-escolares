/* Simuladores propios de Filosofía (1.º Bach). Se registran en window.AE_SIMS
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

/* 1 · mito o logos */
S.mitologos = function (root) {
  quiz(root, [
    { q: 'Los terremotos ocurren porque Poseidón golpea la tierra con su tridente cuando se enfada.', o: ['Mito', 'Logos'], a: 0, why: 'Recurre a la voluntad de un dios, no a causas naturales comprobables.' },
    { q: 'Tales: todo procede del agua, porque la humedad es necesaria para la vida.', o: ['Mito', 'Logos'], a: 1, why: 'Busca un principio natural (arjé) y da una razón.' },
    { q: 'Las estaciones existen porque Perséfone pasa parte del año en el inframundo.', o: ['Mito', 'Logos'], a: 0, why: 'Relato sobrenatural; no se puede discutir ni comprobar.' },
    { q: 'Anaxímenes: el aire se condensa y forma el agua y la tierra; se enrarece y forma el fuego.', o: ['Mito', 'Logos'], a: 1, why: 'Explica el cambio con procesos naturales (condensación y rarefacción).' },
    { q: 'El rayo es el arma de Zeus contra quien lo ofende.', o: ['Mito', 'Logos'], a: 0, why: 'Personifica la naturaleza y apela al castigo divino.' },
    { q: 'Demócrito: todo está formado por átomos indivisibles que se mueven en el vacío.', o: ['Mito', 'Logos'], a: 1, why: 'Explicación racional y universal; anticipa la ciencia moderna.' }], '¿Mito o logos?');
  fichas(root, 'Filósofo', [
    ['Tales', { a: 'el agua', i: 'Primer filósofo; predijo un eclipse en 585 a. C.' }], ['Anaximandro', { a: 'el ápeiron (lo indeterminado)', i: 'Principio abstracto, no un elemento.' }],
    ['Heráclito', { a: 'el fuego; todo fluye', i: 'Nadie se baña dos veces en el mismo río.' }], ['Parménides', { a: 'el ser, inmóvil', i: 'El cambio es apariencia; solo la razón conoce.' }],
    ['Sócrates', { a: 'busca definiciones de las virtudes', i: 'Solo sé que no sé nada; mayéutica.' }]], [['a', 'Principio'], ['i', 'Idea clave']]);
};

/* 2 · tablas de verdad */
S.validez = function (root) {
  var F = [
    ['Modus ponens: p→q, p ⊢ q', function (p, q) { return [!p || q, p]; }, function (p, q) { return q; }],
    ['Modus tollens: p→q, ¬q ⊢ ¬p', function (p, q) { return [!p || q, !q]; }, function (p, q) { return !p; }],
    ['Silogismo disyuntivo: p∨q, ¬p ⊢ q', function (p, q) { return [p || q, !p]; }, function (p, q) { return q; }],
    ['Falacia: afirmar el consecuente p→q, q ⊢ p', function (p, q) { return [!p || q, q]; }, function (p, q) { return p; }],
    ['Falacia: negar el antecedente p→q, ¬p ⊢ ¬q', function (p, q) { return [!p || q, !p]; }, function (p, q) { return !q; }]];
  root.innerHTML += '<div class="ctl">' + sel('f', 'Forma', F.map(function (x) { return x[0]; })) + '</div><div class="out" data-out></div>';
  wire(root, function () { var f = F[SV(root, 'f')], bad = 0, T = function (b) { return b ? 'V' : 'F'; };
    var h = '<table style="border-collapse:collapse;text-align:center"><tr><th>p</th><th>q</th><th>Premisa 1</th><th>Premisa 2</th><th>Conclusión</th></tr>';
    [[true, true], [true, false], [false, true], [false, false]].forEach(function (r) { var pr = f[1](r[0], r[1]), c = f[2](r[0], r[1]), mal = pr[0] && pr[1] && !c; if (mal) bad++;
      h += '<tr style="' + (mal ? 'background:rgba(239,68,68,.22)' : pr[0] && pr[1] ? 'background:rgba(34,197,94,.16)' : '') + '">' + [r[0], r[1], pr[0], pr[1], c].map(function (x) { return '<td style="padding:3px 12px;border:1px solid #8884">' + T(x) + '</td>'; }).join('') + '</tr>'; });
    h += '</table><p>' + (bad ? '✗ <b>Inválido:</b> hay una fila con las premisas verdaderas y la conclusión falsa (en rojo).' : '✓ <b>Válido:</b> siempre que las premisas son verdaderas (filas sombreadas), la conclusión también.') + '</p>';
    $(root, '[data-out]').innerHTML = h; });
};

/* 3 · racionalista o empirista */
S.conocimiento = function (root) {
  quiz(root, [
    { q: 'Nada hay en el entendimiento que no haya pasado antes por los sentidos.', o: ['Racionalismo', 'Empirismo'], a: 1, why: 'Locke: la mente es una tabla rasa.' },
    { q: 'Hay ideas innatas, como la de infinito, que no vienen de la experiencia.', o: ['Racionalismo', 'Empirismo'], a: 0, why: 'Descartes: la razón posee ideas claras y distintas.' },
    { q: 'Que el Sol salga mañana es solo un hábito de nuestra mente, no una certeza.', o: ['Racionalismo', 'Empirismo'], a: 1, why: 'Hume critica la causalidad y la inducción.' },
    { q: 'Las matemáticas nos dan verdades necesarias sin necesidad de observar el mundo.', o: ['Racionalismo', 'Empirismo'], a: 0, why: 'Conocimiento a priori, modelo racionalista.' }], 'Clasifica');
  fichas(root, 'Teoría de la verdad', [
    ['Correspondencia', { d: 'un enunciado es verdadero si coincide con los hechos', e: '«Llueve en Cartagena» es verdad si llueve en Cartagena.' }],
    ['Coherencia', { d: 'verdadero si encaja sin contradicción con el resto de creencias', e: 'Un teorema que se deriva de los axiomas.' }],
    ['Pragmatista', { d: 'verdadero lo que funciona y resulta útil (James)', e: 'Una teoría que permite predecir y construir.' }],
    ['Consenso', { d: 'verdadero lo que aceptaría un diálogo racional libre (Habermas)', e: 'Acuerdo de la comunidad científica tras debatir.' }]], [['d', 'Definición'], ['e', 'Ejemplo']]);
};

/* 4 · falsación */
S.falsacion = function (root) {
  var n = 0, negro = false;
  root.innerHTML += '<p><b>Hipótesis:</b> «Todos los cisnes son blancos».</p><div>' + btn('Observar un cisne', 'data-obs') + btn('Reiniciar', 'data-rs') + '</div><div data-cis style="font-size:26px;line-height:1.2;margin:6px 0"></div><div class="out" data-out></div>';
  function pinta() { $(root, '[data-out]').innerHTML = negro ? '✗ <b>Hipótesis refutada</b> tras ' + n + ' observaciones: un solo cisne negro (como los de Australia) basta. Esto es la <b>falsación</b> de Popper: la ciencia avanza eliminando errores.' : n ? 'Confirmaciones: <b>' + n + '</b>. La hipótesis está <b>corroborada</b>, pero no probada: la inducción nunca da certeza.' : 'Pulsa para observar.'; }
  $(root, '[data-obs]').addEventListener('click', function () { if (negro) return; n++; var esNegro = n > 6 && Math.random() < 0.15; if (esNegro) negro = true;
    $(root, '[data-cis]').innerHTML += esNegro ? '<span style="filter:brightness(0)">🦢</span>' : '🦢'; pinta(); });
  $(root, '[data-rs]').addEventListener('click', function () { n = 0; negro = false; $(root, '[data-cis]').innerHTML = ''; pinta(); });
  pinta();
  quizAbajo(root, [
    { q: '«Mañana lloverá o no lloverá». ¿Es falsable?', o: ['Sí', 'No'], a: 1, why: 'Es compatible con cualquier resultado: no dice nada del mundo.' },
    { q: '«El agua hierve a 100 °C a 1 atm». ¿Es falsable?', o: ['Sí', 'No'], a: 0, why: 'Una medida distinta en esas condiciones la refutaría.' },
    { q: '«Tu horóscopo: esta semana vivirás cambios». ¿Es falsable?', o: ['Sí', 'No'], a: 1, why: 'Tan vago que siempre se cumple: rasgo de pseudociencia.' }], 'Falsable');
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

/* 6 · mente */
S.mente = function (root) {
  quiz(root, [
    { q: 'La mente es una sustancia distinta del cuerpo que puede existir sin él.', o: ['Dualismo', 'Materialismo'], a: 0, why: 'Descartes: res cogitans y res extensa.' },
    { q: 'Los pensamientos son procesos del cerebro, nada más.', o: ['Dualismo', 'Materialismo'], a: 1, why: 'Teoría de la identidad mente-cerebro.' },
    { q: 'El alma es inmortal y estuvo en el mundo de las Ideas antes de nacer.', o: ['Dualismo', 'Materialismo'], a: 0, why: 'Platón.' },
    { q: 'Una lesión cerebral cambia la personalidad: la mente depende del cerebro.', o: ['Dualismo', 'Materialismo'], a: 1, why: 'Argumento neurocientífico (caso Phineas Gage).' }], 'Clasifica');
  fichas(root, 'Experimento mental', [
    ['El barco de Teseo', { p: 'Si cambias todas las tablas de un barco, ¿sigue siendo el mismo?', r: 'Nuestras células se renuevan: ¿qué nos hace la misma persona?' }],
    ['Teletransporte', { p: 'Una máquina te destruye aquí y crea una copia exacta en Marte. ¿Eres tú?', r: 'Continuidad física frente a continuidad psicológica (Parfit).' }],
    ['Cerebro en una cubeta', { p: '¿Y si tu cerebro estuviera conectado a un ordenador que simula el mundo?', r: 'Versión actual del genio maligno de Descartes.' }],
    ['La habitación de Mary', { p: 'Una científica sabe todo sobre el color pero nunca lo ha visto. Al ver el rojo, ¿aprende algo?', r: 'Las experiencias conscientes (qualia) desafían al materialismo.' }]], [['p', 'Planteamiento'], ['r', 'Qué discute']]);
};

/* 7 · IA */
S.ia = function (root) {
  fichas(root, 'Argumento', [
    ['Test de Turing', { t: 'Si una máquina conversa como un humano sin que la distingamos, debemos llamarla inteligente.', c: 'Solo mide conducta; podría ser un buen imitador.' }],
    ['Habitación china', { t: 'Seguir reglas para manipular símbolos no produce comprensión.', c: 'Respuesta del sistema: quizá entiende el conjunto, no la persona dentro.' }],
    ['Argumento biológico', { t: 'La consciencia depende de la biología del cerebro.', c: '¿Por qué solo el carbono y no el silicio?' }],
    ['Funcionalismo', { t: 'La mente es lo que hace, no de qué está hecha: una máquina podría tenerla.', c: 'Deja fuera la experiencia subjetiva (qualia).' }]], [['t', 'Tesis'], ['c', 'Objeción']]);
  quizAbajo(root, [
    { q: 'Un sistema de contratación descarta más currículos de mujeres porque aprendió de datos antiguos. ¿Problema?', o: ['Sesgo', 'Privacidad', 'Responsabilidad'], a: 0, why: 'Reproduce discriminaciones del pasado.' },
    { q: 'Una app recoge tu ubicación y la vende sin decírtelo. ¿Problema?', o: ['Sesgo', 'Privacidad', 'Responsabilidad'], a: 1, why: 'Uso de datos personales sin consentimiento.' },
    { q: 'Un coche autónomo causa un accidente. ¿Quién responde?', o: ['Sesgo', 'Privacidad', 'Responsabilidad'], a: 2, why: '¿Fabricante, programador, propietario?' },
    { q: 'Un vídeo falso muestra a un político diciendo algo que nunca dijo.', o: ['Desinformación', 'Privacidad', 'Sesgo'], a: 0, why: 'Ultrafalsificación (deepfake).' }], 'Ética de la IA');
};

/* 8 · tranvía */
S.tranvia = function (root) {
  var C = [
    ['Palanca', 'Un tranvía sin frenos va a atropellar a 5 personas. Si mueves una palanca, irá a otra vía donde hay 1 persona.', 'Mover la palanca', 'No hacer nada',
      'Salvar 5 vidas en vez de 1: la mayor felicidad para el mayor número.', 'Hay dudas: no matas como medio, la muerte es un efecto secundario; muchos kantianos lo admiten, otros prefieren no intervenir.', 'Una persona prudente sopesa y suele actuar con dolor por la pérdida.'],
    ['Pasarela', 'Puedes detener el tranvía empujando desde un puente a una persona corpulenta. Morirá, pero salvarás a 5.', 'Empujar', 'No empujar',
      'Las cuentas son las mismas: 5 frente a 1; un utilitarista estricto empujaría.', 'Prohibido: usarías a una persona solo como medio.', 'La mayoría siente que empujar sería cruel: la virtud no es solo calcular.'],
    ['Trasplante', 'Un médico podría salvar a 5 pacientes con los órganos de un visitante sano.', 'Operar', 'No operar',
      'El utilitarismo de reglas lo rechaza: si se permitiera, nadie iría al hospital.', 'Prohibido: viola la dignidad del visitante.', 'Un médico virtuoso nunca traicionaría la confianza.']];
  root.innerHTML += '<div class="ctl">' + sel('c', 'Caso', C.map(function (x) { return x[0]; })) + '</div><div data-p></div><div class="out" data-out></div>';
  function draw() { var c = C[SV(root, 'c')]; $(root, '[data-p]').innerHTML = '<p>' + c[1] + '</p>' + btn(c[2], 'data-a="1"') + btn(c[3], 'data-a="0"'); $(root, '[data-out]').innerHTML = '';
    $$(root, '[data-a]').forEach(function (b) { b.addEventListener('click', function () { $(root, '[data-out]').innerHTML = 'Has elegido: <b>' + esc(b.textContent) + '</b>.<br><b>Utilitarismo:</b> ' + c[4] + '<br><b>Kant:</b> ' + c[5] + '<br><b>Ética de la virtud:</b> ' + c[6]; }); }); }
  $(root, '[data-k="c"]').addEventListener('input', draw); draw();
};

/* 9 · bioética */
S.bioetica = function (root) {
  var P = ['Autonomía', 'Beneficencia', 'No maleficencia', 'Justicia'];
  quiz(root, [
    { q: 'Antes de operarte, el médico te explica los riesgos y pide tu firma.', o: P, a: 0, why: 'Consentimiento informado.' },
    { q: 'Hay un solo órgano y dos pacientes: se decide por criterios médicos y de lista de espera, no por dinero.', o: P, a: 3, why: 'Reparto equitativo de recursos escasos.' },
    { q: 'No se prescribe un fármaco experimental con efectos secundarios graves sin pruebas suficientes.', o: P, a: 2, why: 'Primero, no dañar.' },
    { q: 'La enfermera anima a un paciente a seguir la rehabilitación porque le hará bien.', o: P, a: 1, why: 'Busca el bien del paciente.' },
    { q: 'Los vertidos agrícolas dañan el Mar Menor y afectan a pescadores y vecinos.', o: ['Responsabilidad ambiental', 'Autonomía', 'Ética del cuidado', 'Especismo'], a: 0, why: 'Jonas: responder por los efectos de nuestras acciones sobre la naturaleza.' },
    { q: 'Una hija reduce su jornada para atender a su padre dependiente.', o: ['Ética del cuidado', 'Utilitarismo', 'Justicia', 'Especismo'], a: 0, why: 'Gilligan: relaciones y vulnerabilidad.' }], 'Caso');
};

/* 10 · contrato social */
S.contrato = function (root) {
  fichas(root, 'Autor', [
    ['Hobbes', { n: 'Guerra de todos contra todos; vida «breve y brutal».', p: 'Se cede todo el poder a un soberano.', g: 'Monarquía absoluta (Leviatán).' }],
    ['Locke', { n: 'Libertad e igualdad con derechos naturales, pero sin juez imparcial.', p: 'Se cede solo el poder de juzgar y castigar.', g: 'Gobierno limitado y división de poderes; derecho de resistencia.' }],
    ['Rousseau', { n: 'Buen salvaje, libre y feliz; la propiedad lo corrompe.', p: 'Cada uno se entrega a la voluntad general.', g: 'Soberanía popular, democracia.' }]], [['n', 'Estado de naturaleza'], ['p', 'Pacto'], ['g', 'Gobierno resultante']]);
  quizAbajo(root, [
    { q: 'El hombre es un lobo para el hombre.', o: ['Hobbes', 'Locke', 'Rousseau'], a: 0, why: 'Estado de naturaleza violento.' },
    { q: 'El gobierno que viola la vida, la libertad o la propiedad pierde su legitimidad.', o: ['Hobbes', 'Locke', 'Rousseau'], a: 1, why: 'Derecho de resistencia.' },
    { q: 'Al obedecer la ley común, cada uno se obedece a sí mismo.', o: ['Hobbes', 'Locke', 'Rousseau'], a: 2, why: 'Voluntad general.' },
    { q: 'El soberano no puede ser desobedecido, pues sin él volveríamos al caos.', o: ['Hobbes', 'Locke', 'Rousseau'], a: 0, why: 'Poder absoluto a cambio de seguridad.' }], '¿Quién lo dice?');
};

/* 11 · velo de ignorancia */
S.rawls = function (root) {
  var M = [['Igualitaria', [40, 40, 40, 40, 40]], ['Rawlsiana', [46, 52, 60, 75, 100]], ['Utilitarista (máximo total)', [15, 30, 55, 100, 160]], ['Muy desigual', [5, 10, 25, 60, 250]]];
  root.innerHTML += '<div class="ctl">' + sel('m', 'Elige sociedad', M.map(function (x) { return x[0]; }), 1) + '</div><div class="out" data-out></div><div>' + btn('Levantar el velo', 'data-v') + '</div><div class="out" data-r></div>';
  wire(root, function () { var m = M[SV(root, 'm')][1], tot = m.reduce(function (a, b) { return a + b; }, 0), mx = 250;
    $(root, '[data-out]').innerHTML = 'Renta de cada quinto de la población (miles de €/año):' + m.map(function (v, i) { return '<div style="display:flex;align-items:center;gap:6px;font-size:12px"><span style="width:58px">Grupo ' + (i + 1) + '</span><div style="height:14px;width:' + (v / mx * 70) + '%;background:' + CSS.ac + ';border-radius:4px"></div>' + v + '</div>'; }).join('') + '<p class="muted">Total: ' + tot + ' · El peor situado recibe ' + m[0] + '.</p>'; $(root, '[data-r]').innerHTML = ''; });
  $(root, '[data-v]').addEventListener('click', function () { var m = M[SV(root, 'm')][1], g = Math.floor(Math.random() * 5);
    $(root, '[data-r]').innerHTML = 'Te ha tocado el <b>grupo ' + (g + 1) + '</b>: ' + m[g] + ' mil €. ' + (g === 0 ? 'Eres de los peor situados: ¿te alegras de tu elección?' : '') + '<br>Rawls: sin saber tu lugar, lo racional es elegir la sociedad donde al peor situado le vaya lo mejor posible (<b>maximin</b>). Aquí es la rawlsiana: hay desigualdades, pero incentivan producir más y el grupo 1 recibe 46, más que en la igualitaria (40). La utilitarista tiene más riqueza total, pero el peor situado solo recibe 15.'; });
};

/* 12 · estética */
S.estetica = function (root) {
  quiz(root, [
    { q: 'Un retrato realista de un pescador de Santa Lucía.', o: ['Mímesis', 'Expresión', 'Teoría institucional'], a: 0, why: 'Imita fielmente la realidad.' },
    { q: 'Un cuadro abstracto de manchas que transmite angustia.', o: ['Mímesis', 'Expresión', 'Teoría institucional'], a: 1, why: 'No imita: expresa emociones.' },
    { q: 'Un urinario firmado y expuesto en un museo.', o: ['Mímesis', 'Expresión', 'Teoría institucional'], a: 2, why: 'Es arte porque el mundo del arte lo acepta (Duchamp).' },
    { q: 'Ver desde Cabo de Palos una tormenta gigantesca sobre el mar.', o: ['Bello', 'Sublime', 'Agradable'], a: 1, why: 'Lo inmenso y poderoso que sobrecoge (Kant).' },
    { q: 'Me gusta el helado de turrón.', o: ['Bello', 'Sublime', 'Agradable'], a: 2, why: 'Gusto personal, sin pretensión de universalidad.' },
    { q: 'Una melodía armoniosa que creemos que debería gustar a todos.', o: ['Bello', 'Sublime', 'Agradable'], a: 0, why: 'Lo bello aspira a un acuerdo universal.' }], '¿Qué teoría?');
};
})();
