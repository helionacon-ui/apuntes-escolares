/* Simuladores propios de Educación en Valores Cívicos y Éticos (3.º ESO). Se registran en window.AE_SIMS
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

/* ordenar hechos: E [[hecho, fecha, nota]] en orden cronológico */
function ordena(root, E, intro) {
  var d = document.createElement('div'); root.appendChild(d); var k, fallos;
  d.innerHTML = '<p class="muted">' + (intro || 'Pulsa los hechos del más antiguo al más reciente.') + '</p><div data-b></div><div class="out" data-out></div>' + btn('Barajar de nuevo', 'data-r');
  function start() { k = 0; fallos = 0; var orden = E.map(function (x, i) { return i; }).sort(function () { return Math.random() - .5; });
    $(d, '[data-b]').innerHTML = orden.map(function (i) { return btn(esc(E[i][0]), 'data-i="' + i + '"'); }).join('');
    $(d, '[data-out]').innerHTML = 'Empieza por el más antiguo.';
    $$(d, '[data-i]').forEach(function (b) { b.addEventListener('click', function () { var i = +b.getAttribute('data-i');
      if (i === k) { b.disabled = true; b.innerHTML = (k + 1) + '. ' + esc(E[i][0]) + ' <span class="muted">(' + E[i][1] + ')</span>'; b.style.borderColor = CSS.c6; k++;
        $(d, '[data-out]').innerHTML = (k === E.length ? '✓ <b>¡Completo!</b> Errores: ' + fallos + '. ' : '✓ ') + (E[i][2] || ''); }
      else { fallos++; $(d, '[data-out]').innerHTML = '✗ «' + esc(E[i][0]) + '» fue en ' + E[i][1] + ': todavía no toca.'; } }); }); }
  $(d, '[data-r]').addEventListener('click', start); start();
}

function E(v, d) { d = d || 0; var s = Math.abs(v).toFixed(d).split('.'); s[0] = s[0].replace(/\B(?=(\d{3})+(?!\d))/g, ' '); return (v < 0 ? '−' : '') + s.join(','); }
function num(root, k) { var x = parseFloat(String($(root, '[data-k="' + k + '"]').value).replace(',', '.')); return isFinite(x) ? x : 0; }
function inp(k, lab, v) { return '<label>' + lab + ' <input type="number" data-k="' + k + '" value="' + v + '" style="width:7em"></label>'; }

/* 1 · analizar un dilema */
S.dilema = function (root) {
  var D = [
    ['El amigo que copia', 'Tu mejor amigo copia en un examen y el profesor pregunta a la clase si alguien ha visto algo.', ['Lealtad', 'Honestidad', 'Justicia con la clase'],
      [['Callar', 'Proteges a tu amigo, pero el resto de la clase sale perjudicado y él no aprende.', 1], ['Decirlo en público', 'Eres honesto, pero lo expones delante de todos.', 1], ['Hablar con tu amigo y animarle a reconocerlo', 'Combina lealtad y honestidad: le das la oportunidad de responder él mismo.', 3]]],
    ['La cartera en el autobús', 'Encuentras una cartera con 50 € y un DNI en un autobús de Cartagena.', ['Honestidad', 'Interés propio', 'Respeto a los demás'],
      [['Quedarte el dinero', 'Ganas 50 €, pero otra persona pierde lo suyo: no lo querrías para ti.', 0], ['Entregarla al conductor o a la Policía Local', 'Lo justo: el dueño puede recuperarla.', 3], ['Dejarla donde estaba', 'Evitas el problema, pero alguien menos honesto podría quedársela.', 1]]],
    ['El vídeo del grupo', 'En el grupo de clase circula un vídeo que ridiculiza a una compañera.', ['Diversión del grupo', 'Dignidad', 'Valentía'],
      [['Reenviarlo', 'Aumentas el daño: participas en el acoso.', 0], ['No hacer nada', 'No lo empeoras, pero el acoso sigue.', 1], ['No reenviar, apoyarla y avisar a un adulto', 'Proteges su dignidad: eres testigo activo.', 3]]]];
  root.innerHTML += '<div class="ctl">' + sel('d', 'Dilema', D.map(function (x) { return x[0]; })) + '</div><div data-c></div><div class="out" data-out></div>';
  function draw() { var d = D[SV(root, 'd')];
    $(root, '[data-c]').innerHTML = '<p>' + d[1] + '</p><p class="muted">Valores en juego: ' + d[2].map(function (v, i) { return chip(v, [CSS.ac, CSS.c2, CSS.c5][i]); }).join('') + '</p><p><b>¿Qué harías?</b></p>' + d[3].map(function (o, j) { return btn(esc(o[0]), 'data-j="' + j + '"'); }).join('');
    $(root, '[data-out]').innerHTML = 'Elige una opción para ver sus consecuencias.';
    $$(root, '[data-j]').forEach(function (b) { b.addEventListener('click', function () { var o = d[3][+b.getAttribute('data-j')];
      $(root, '[data-out]').innerHTML = '<b>' + esc(o[0]) + '</b>: ' + o[1] + '<br>Respeto a los valores en juego: ' + '★'.repeat(o[2]) + '☆'.repeat(3 - o[2]) + '<p class="muted">No hay una única respuesta, pero sí razones mejores y peores. Pregúntate: ¿qué pasaría si todos hicieran lo mismo?</p>'; }); }); }
  $(root, '[data-k="d"]').addEventListener('input', draw); draw();
};

/* 2 · emociones */
S.emociones = function (root) {
  var Em = ['Alegría', 'Tristeza', 'Miedo', 'Ira', 'Asco', 'Sorpresa'];
  quiz(root, [
    { q: 'Mañana tienes que hablar delante de toda la clase y te sudan las manos.', o: Em, a: 2, why: 'Miedo o nervios: prepárate y respira.' },
    { q: 'Te acusan de algo que no has hecho y notas calor en la cara.', o: Em, a: 3, why: 'Ira ante la injusticia: explícalo con calma.' },
    { q: 'Tu mejor amiga se muda a otra ciudad.', o: Em, a: 1, why: 'Tristeza por una pérdida: habla de ello y busca apoyo.' },
    { q: 'Te llaman para decirte que has entrado en el equipo.', o: Em, a: 0, why: 'Alegría: compártela.' },
    { q: 'Al abrir la nevera encuentras comida podrida.', o: Em, a: 4, why: 'El asco nos protege de lo dañino.' },
    { q: 'Entras en casa y te han preparado una fiesta que no esperabas.', o: Em, a: 5, why: 'Sorpresa ante lo inesperado.' }], 'Situación');
  quizAbajo(root, [
    { q: 'Un compañero te quita el sitio en la fila sin preguntar. ¿Qué respuesta es asertiva?', o: ['«Perdona, estaba yo aquí; ¿me dejas pasar?»', 'No decir nada y enfadarte por dentro', '«¡Quítate, idiota!»', 'Empujarle'], a: 0, why: 'Expresas lo que necesitas con respeto.' },
    { q: 'Tu amiga quiere ver tus mensajes «para saber con quién hablas».', o: ['«Prefiero no enseñarlos; confía en mí»', 'Dárselos para evitar problemas', 'Insultarla', 'Bloquearla sin hablar'], a: 0, why: 'Pones un límite sano.' },
    { q: 'Te piden que hagas algo que no te apetece en grupo.', o: ['«No me apetece, pero os espero en el parque»', 'Hacerlo para no quedar mal', 'Burlarte de ellos', 'Irte sin decir nada'], a: 0, why: 'Decir no también es asertivo.' }], 'Responde');
};

/* 3 · teorías éticas */
S.teorias = function (root) {
  var Tt = ['Aristóteles (virtud)', 'Kant (deber)', 'Utilitarismo', 'Ética del cuidado', 'Epicuro (placer moderado)'];
  quiz(root, [
    { q: '«No hay que mentir nunca, aunque convenga: si todos mintieran, nadie podría confiar.»', o: Tt, a: 1, why: 'Kant: lo que no se puede universalizar no es un deber.' },
    { q: '«Elijamos el plan de la excursión que haga más felices a más alumnos.»', o: Tt, a: 2, why: 'El mayor bienestar para el mayor número.' },
    { q: '«Ni cobarde ni temerario: valiente, en su justa medida.»', o: Tt, a: 0, why: 'La virtud como término medio.' },
    { q: '«Antes de decidir, pensemos en mi abuela, que depende de nosotros.»', o: Tt, a: 3, why: 'Atender a quien es vulnerable.' },
    { q: '«Disfruta de una buena comida con amigos, pero sin excesos que luego te hagan sufrir.»', o: Tt, a: 4, why: 'Placeres sencillos y moderados.' },
    { q: '«Usar a alguien solo para conseguir algo es tratarlo como una cosa.»', o: Tt, a: 1, why: 'Las personas son fines, no solo medios.' },
    { q: '«La felicidad se alcanza con buenos hábitos repetidos.»', o: Tt, a: 0, why: 'Las virtudes se adquieren practicando.' }], 'Razonamiento');
};

/* 4 · bulos */
S.bulo = function (root) {
  var B = ['Fiable', 'Dudoso: comprobar', 'Bulo probable'];
  quiz(root, [
    { q: 'Audio de WhatsApp sin autor: «Mañana cierran todos los institutos. ¡Reenvíalo a todos!»', o: B, a: 2, why: 'Sin fuente, urgente y alarmista.' },
    { q: 'Noticia en la web oficial de la Consejería de Educación con fecha y firma.', o: B, a: 0, why: 'Fuente oficial identificable.' },
    { q: 'Captura de un supuesto tuit de un famoso sin enlace al original.', o: B, a: 1, why: 'Una captura se puede falsificar: busca el original.' },
    { q: 'Vídeo de una inundación que dicen que es «de hoy en Murcia», pero la gente lleva abrigo en agosto.', o: B, a: 2, why: 'Imagen probablemente fuera de contexto.' },
    { q: 'Un reportaje que aparece en varios medios fiables y cita a la AEMET.', o: B, a: 0, why: 'Contrastado y con fuente experta.' },
    { q: 'Web con nombre parecido a un periódico conocido, llena de anuncios y titulares en mayúsculas.', o: B, a: 1, why: 'Podría ser una imitación: revisa la dirección.' }], 'Caso');
};

/* 5 · derechos humanos */
S.ddhh = function (root) {
  var Dd = ['Educación', 'Libertad de expresión', 'Intimidad y propia imagen', 'Igualdad y no discriminación', 'Salud', 'Protección frente a la explotación'];
  quiz(root, [
    { q: 'Una niña de 10 años trabaja en un taller textil en lugar de ir a la escuela.', o: Dd, a: 5, why: 'Trabajo infantil (y también educación).' },
    { q: 'Un periodista es encarcelado por criticar al gobierno.', o: Dd, a: 1, why: 'Se castiga una opinión.' },
    { q: 'Publican fotos tuyas sin permiso en una cuenta de burlas.', o: Dd, a: 2, why: 'Tu imagen te pertenece.' },
    { q: 'A una persona no le alquilan un piso por su origen.', o: Dd, a: 3, why: 'Discriminación.' },
    { q: 'Un municipio sin agua potable ni centro de salud.', o: Dd, a: 4, why: 'Derecho a la salud y a un nivel de vida digno.' },
    { q: 'Un alumno inmigrante sin papeles se matricula en el instituto.', o: Dd, a: 0, why: 'En España la educación obligatoria es un derecho de todos los menores.' }], 'Caso');
};

/* 6 · poderes */
S.poderes = function (root) {
  var P = ['Legislativo', 'Ejecutivo', 'Judicial'];
  quiz(root, [
    { q: 'El Congreso aprueba una nueva ley de educación.', o: P, a: 0, why: 'Hacer leyes.' },
    { q: 'Un tribunal juzga un caso de corrupción.', o: P, a: 2, why: 'Juzgar.' },
    { q: 'El Gobierno aprueba las becas del curso que viene.', o: P, a: 1, why: 'Gobernar y aplicar las leyes.' },
    { q: 'La Asamblea Regional vota una ley sobre el Mar Menor.', o: P, a: 0, why: 'Legislativo autonómico.' },
    { q: 'El presidente de la Comunidad Autónoma nombra a sus consejeros.', o: P, a: 1, why: 'Ejecutivo autonómico.' },
    { q: 'El Tribunal Constitucional revisa si una ley respeta la Constitución.', o: P, a: 2, why: 'Control jurídico (aunque no forma parte del poder judicial ordinario, juzga).' }], 'Noticia');
};

/* 7 · brecha salarial */
S.brecha = function (root) {
  root.innerHTML += '<div class="ctl">' + inp('m', 'Salario medio mujeres (€/año)', 22000) + inp('h', 'Salario medio hombres (€/año)', 26000) + '</div><div class="out" data-out></div>';
  wire(root, function () { var m = num(root, 'm'), h = num(root, 'h'), b = h ? (h - m) / h * 100 : 0, dias = b / 100 * 365;
    var w = 300, mx = Math.max(m, h, 1);
    $(root, '[data-out]').innerHTML = '<svg viewBox="0 0 ' + w + ' 70" style="width:100%;max-width:420px"><rect x="70" y="8" height="20" width="' + (m / mx * (w - 80)) + '" fill="' + CSS.c2 + '"/><text x="2" y="23" font-size="12" fill="' + CSS.fg + '">Mujeres</text>' +
      '<rect x="70" y="38" height="20" width="' + (h / mx * (w - 80)) + '" fill="' + CSS.ac + '"/><text x="2" y="53" font-size="12" fill="' + CSS.fg + '">Hombres</text></svg>' +
      'Brecha = (' + E(h) + ' − ' + E(m) + ') / ' + E(h) + ' × 100 = <b>' + E(b, 1) + ' %</b><br>' +
      (b > 0 ? 'Es como si una mujer trabajara <b>' + E(dias) + ' días al año</b> sin cobrar.' : b < 0 ? 'En este caso la brecha es a favor de las mujeres.' : 'No hay brecha.') +
      '<p class="muted">La brecha media no siempre significa que se pague distinto por el mismo puesto (eso es ilegal): también refleja jornadas parciales, sectores peor pagados y menos mujeres en puestos de dirección.</p>'; });
};

/* 8 · escalera de la discriminación */
S.prejuicio = function (root) {
  var Z = ['Estereotipo', 'Prejuicio', 'Discriminación'];
  quiz(root, [
    { q: '«Todos los chicos son buenos en fútbol.»', o: Z, a: 0, why: 'Idea simplificada sobre un grupo.' },
    { q: '«No me fío de los de ese barrio: seguro que roban.»', o: Z, a: 1, why: 'Juicio negativo sin conocer a la persona.' },
    { q: 'No dejar jugar a una compañera en el recreo por su religión.', o: Z, a: 2, why: 'Trato desigual: excluye.' },
    { q: '«Los de ese país son todos vagos.»', o: Z, a: 1, why: 'Estereotipo con valoración negativa.' },
    { q: 'Una empresa descarta currículos de personas con discapacidad.', o: Z, a: 2, why: 'Discriminación laboral, prohibida por ley.' },
    { q: '«Las chicas son más ordenadas.»', o: Z, a: 0, why: 'Aunque parezca positivo, encasilla.' }], 'Situación');
};

/* 9 · mediación */
S.mediacion = function (root) {
  var C = [['El balón del recreo', 'Dos grupos quieren usar la pista a la vez.'], ['El trabajo en grupo', 'Ana dice que Luis no hace nada; Luis dice que nadie le explica qué hacer.']];
  var P = [
    ['Empezar', ['«Cada uno va a contar lo que ha pasado sin interrupciones.»', 3], ['«A ver, ¿quién empezó?»', 0], ['«Esto es una tontería, haced las paces.»', 0]],
    ['Escuchar', ['«Entonces te sentiste apartado, ¿es así?»', 3], ['«Bueno, pero tú también tienes la culpa.»', 0], ['«Vale, siguiente.»', 1]],
    ['Necesidades', ['«¿Qué necesita cada uno para estar bien?»', 3], ['«¿Quién tiene razón?»', 0], ['«Decidid rápido.»', 1]],
    ['Acuerdo', ['«¿Qué proponéis los dos? Lo escribimos y lo revisamos en una semana.»', 3], ['«Os propongo yo la solución y punto.»', 1], ['«Si no os ponéis de acuerdo, se lo digo a dirección.»', 0]]];
  root.innerHTML += '<div class="ctl">' + sel('c', 'Conflicto', C.map(function (x) { return x[0]; })) + '</div><div data-c></div><div class="out" data-out></div>';
  var k, pts;
  function start() { k = 0; pts = 0; step(); }
  function step() { var c = C[SV(root, 'c')];
    if (k >= P.length) { $(root, '[data-c]').innerHTML = '<p>' + c[1] + '</p>'; $(root, '[data-out]').innerHTML = '<b>Resultado:</b> ' + pts + ' de 12 puntos. ' + (pts >= 11 ? '¡Acuerdo conseguido! Has guiado el diálogo sin juzgar.' : pts >= 7 ? 'Acuerdo frágil: revisa los pasos en los que juzgaste o tuviste prisa.' : 'No hay acuerdo: el mediador no decide ni busca culpables.') + ' ' + btn('Empezar de nuevo', 'data-r'); $(root, '[data-r]').addEventListener('click', start); return; }
    var p = P[k], ops = [p[1], p[2], p[3]].sort(function () { return Math.random() - .5; });
    $(root, '[data-c]').innerHTML = '<p>' + c[1] + '</p><p><b>Paso ' + (k + 1) + ': ' + p[0] + '.</b> ¿Qué dice el mediador?</p>' + ops.map(function (o, j) { return btn(esc(o[0]), 'data-j="' + j + '"'); }).join('');
    $$(root, '[data-j]').forEach(function (b) { b.addEventListener('click', function () { var o = ops[+b.getAttribute('data-j')]; pts += o[1];
      $(root, '[data-out]').innerHTML = (o[1] === 3 ? '✓ Ayuda al diálogo.' : o[1] === 1 ? '◐ No ayuda mucho.' : '✗ Aleja el acuerdo: juzga o impone.'); k++; step(); }); }); }
  $(root, '[data-k="c"]').addEventListener('input', start); start();
};

/* 10 · igualdad o equidad */
S.reparto = function (root) {
  var F = [['Familia A', 'dos adultos con trabajo', 10], ['Familia B', 'un adulto en paro y dos hijos', 50], ['Familia C', 'una abuela sola con pensión mínima', 40]];
  root.innerHTML += '<div class="ctl">' + F.map(function (f, i) { return slider('f' + i, f[0] + ' · ' + f[1] + ' (€)', 0, 100, 5, 35 - (i === 0 ? 2 : 0) - (i === 2 ? 3 : 0)); }).join('') + '</div><div class="out" data-out></div>';
  wire(root, function () { var v = F.map(function (f, i) { var x = V(root, 'f' + i); O(root, 'f' + i, x); return x; }), tot = v[0] + v[1] + v[2];
    var cub = F.map(function (f, i) { return Math.min(1, v[i] / f[2]); }), media = (cub[0] + cub[1] + cub[2]) / 3;
    $(root, '[data-out]').innerHTML = 'Total repartido: <b>' + tot + ' €</b>' + (tot !== 100 ? ' (ajusta para que sume 100)' : '') + '<br>' +
      F.map(function (f, i) { return f[0] + ': necesita ' + f[2] + ' €, recibe ' + v[i] + ' € → necesidad cubierta ' + E(cub[i] * 100) + ' %'; }).join('<br>') +
      '<br>Necesidades cubiertas de media: <b>' + E(media * 100) + ' %</b><p class="muted">Repartir 33 € a cada familia es <b>igualdad</b>; repartir según la necesidad (10, 50 y 40) es <b>equidad</b> y cubre el 100 % con el mismo dinero.</p>'; });
};

/* 11 · huella de carbono */
S.huella = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('km', 'Km en coche a la semana', 0, 300, 10, 80) + slider('bus', 'Km en bus o tren a la semana', 0, 200, 10, 20) + slider('carne', 'Comidas con carne roja a la semana', 0, 14, 1, 4) +
    slider('luz', 'Consumo eléctrico de casa (kWh/mes, por persona)', 50, 400, 10, 120) + slider('avion', 'Vuelos de ida y vuelta al año', 0, 6, 1, 1) + '</div><div class="out" data-out></div>';
  wire(root, function () { var km = V(root, 'km'), bus = V(root, 'bus'), ca = V(root, 'carne'), luz = V(root, 'luz'), av = V(root, 'avion');
    ['km', 'bus', 'carne', 'luz', 'avion'].forEach(function (k) { O(root, k, V(root, k)); });
    var c = [km * 52 * 0.17, bus * 52 * 0.05, ca * 52 * 3, luz * 12 * 0.15, av * 300], tot = c[0] + c[1] + c[2] + c[3] + c[4] + 1500, L = ['Coche', 'Transporte público', 'Carne roja', 'Electricidad', 'Aviones', 'Resto (base)'];
    c.push(1500); var col = [CSS.ac, CSS.c6, CSS.c4, CSS.c3, CSS.c5, CSS.mu];
    $(root, '[data-out]').innerHTML = '<div style="display:flex;height:24px;border-radius:8px;overflow:hidden;margin:8px 0">' + c.map(function (x, i) { return '<div title="' + L[i] + '" style="width:' + (x / tot * 100) + '%;background:' + col[i] + '"></div>'; }).join('') + '</div>' +
      L.map(function (l, i) { return chip(l + ': ' + E(c[i] / 1000, 2) + ' t', col[i]); }).join('') + '<br>Total estimado: <b>' + E(tot / 1000, 1) + ' t de CO₂ al año</b> ' + (tot < 4000 ? '(por debajo de la media española)' : tot < 6500 ? '(cerca de la media española)' : '(por encima de la media española)') +
      '<p class="muted">Estimación orientativa con factores medios (coche 0,17 kg/km, bus o tren 0,05 kg/km, comida con carne roja 3 kg, electricidad 0,15 kg/kWh, vuelo 300 kg) y una base de 1,5 t por servicios y bienes.</p>'; });
};

/* 12 · consumo responsable */
S.consumo = function (root) {
  var R = ['Responsable', 'Mejorable', 'Poco responsable'];
  quiz(root, [
    { q: 'Comprar fruta de temporada de la huerta en el mercado del barrio.', o: R, a: 0, why: 'Menos transporte y apoyo a la economía local (ODS 12).' },
    { q: 'Comprar cinco camisetas muy baratas que solo usarás una vez.', o: R, a: 2, why: 'Moda rápida: residuos y salarios bajos (ODS 8 y 12).' },
    { q: 'Cambiar de móvil cada año aunque funcione bien.', o: R, a: 2, why: 'Residuos electrónicos y minerales escasos (ODS 12).' },
    { q: 'Comprar ropa de segunda mano.', o: R, a: 0, why: 'Reutilizar alarga la vida de los productos.' },
    { q: 'Llevar una botella reutilizable al instituto.', o: R, a: 0, why: 'Menos plástico de un solo uso (ODS 14).' },
    { q: 'Reciclar las latas, pero comprar bebidas en lata a diario.', o: R, a: 1, why: 'Reciclar está bien, reducir es mejor.' },
    { q: 'Adoptar un gato en una protectora y ponerle microchip.', o: R, a: 0, why: 'Tenencia responsable (ODS 15).' }], 'Decisión');
};

})();
