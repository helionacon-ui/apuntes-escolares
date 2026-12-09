/* Simuladores propios de Literatura Universal. Se registran en window.AE_SIMS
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
function E(v, d) { d = d || 0; var s = Math.abs(v).toFixed(d).split('.'); s[0] = s[0].replace(/\B(?=(\d{3})+(?!\d))/g, ' '); return (v < 0 ? '−' : '') + s.join(','); }
function num(root, k) { var x = parseFloat(String($(root, '[data-k="' + k + '"]').value).replace(',', '.')); return isFinite(x) ? x : 0; }
function inp(k, lab, v) { return '<label>' + lab + ' <input type="number" data-k="' + k + '" value="' + v + '" style="width:7em"></label>'; }
function svgw(w, h, s) { return '<svg viewBox="0 0 ' + w + ' ' + h + '" style="max-width:' + w + 'px;width:100%;display:block;margin:6px auto" role="img">' + s + '</svg>'; }
function T(x, y, s, c, sz, an, b) { return '<text x="' + x + '" y="' + y + '" font-size="' + (sz || 12) + '" text-anchor="' + (an || 'middle') + '" fill="' + (c || CSS.fg) + '"' + (b ? ' font-weight="700"' : '') + '>' + s + '</text>'; }
function tablaH(cab, filas) { return '<table style="border-collapse:collapse;margin:6px 0;font-size:.95em"><tr><th></th>' + cab.map(function (c) { return '<th style="padding:3px 10px;color:var(--tc)">' + c + '</th>'; }).join('') + '</tr>' + filas.map(function (f) { return '<tr><td style="padding:3px 8px;color:var(--muted);font-weight:700">' + f[0] + '</td>' + f.slice(1).map(function (x) { return '<td style="padding:3px 10px;border-top:1px solid var(--line)">' + x + '</td>'; }).join('') + '</tr>'; }).join('') + '</table>'; }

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

function quizAbajo(root, items, t) { var q = document.createElement('div'); q.style.marginTop = '12px'; root.appendChild(q); quiz(q, items, t); }
function exploraYQuiz(root, et, items, campos, qs, t) { var d = document.createElement('div'); root.appendChild(d); explorador(d, et, items, campos); quizAbajo(root, qs, t); }

/* 1 · epopeyas */
S.epopeyas = function (root) {
  exploraYQuiz(root, 'Epopeya', [
    ['Poema de Gilgamesh', { e: 'Mesopotamia; versiones entre h. 2100 y 1200 a. C., en tablillas de arcilla.', h: 'Gilgamesh, rey de Uruk, y su amigo Enkidu.', a: 'Tras la muerte de Enkidu, Gilgamesh busca la inmortalidad y vuelve aceptando ser mortal.', t: 'amistad, muerte, límites humanos', p: 'El relato del diluvio; la búsqueda de la inmortalidad en la fantasía actual.' }],
    ['Ilíada', { e: 'Grecia, atribuida a Homero, s. VIII a. C.', h: 'Aquiles; frente a él, Héctor.', a: 'La cólera de Aquiles en el último año de la guerra de Troya, hasta la entrega del cadáver de Héctor.', t: 'honor, gloria, ira, compasión', p: 'Películas y novelas sobre Troya; expresiones como «talón de Aquiles».' }],
    ['Odisea', { e: 'Grecia, atribuida a Homero.', h: 'Ulises (Odiseo), el astuto.', a: 'Diez años de viaje de regreso a Ítaca y venganza contra los pretendientes de Penélope.', t: 'astucia, hogar, fidelidad, hospitalidad', p: '«Una odisea»; el Ulises de Joyce; innumerables viajes en el cine.' }],
    ['Eneida', { e: 'Roma, Virgilio, s. I a. C.', h: 'Eneas, el piadoso.', a: 'Eneas huye de Troya, ama y abandona a Dido en Cartago y llega a Italia para fundar el linaje de Roma.', t: 'deber, destino, patria', p: 'Dido abandonada en la ópera; Virgilio como guía de Dante.' }],
    ['Mahabharata', { e: 'India, compuesto durante siglos, en sánscrito.', h: 'Los cinco hermanos Pándavas, con Arjuna.', a: 'La guerra entre dos ramas de una familia real; incluye el Bhagavad Gita, diálogo entre Arjuna y el dios Krishna.', t: 'deber (dharma), guerra justa, destino', p: 'Una de las obras más largas del mundo; adaptaciones teatrales y televisivas.' }],
    ['Cantar de Roldán', { e: 'Francia, s. XI-XII.', h: 'Roldán, sobrino de Carlomagno.', a: 'Traicionado por Ganelón, Roldán muere en Roncesvalles por no querer pedir ayuda a tiempo con su cuerno.', t: 'honor feudal, fe, traición', p: 'Leyendas de los Pirineos; el modelo del caballero orgulloso.' }]],
    [['e', 'Época'], ['h', 'Héroe'], ['a', 'Argumento'], ['t', 'Temas'], ['p', 'Pervivencia']],
    [{ q: 'Busca la inmortalidad y fracasa:', o: ['Gilgamesh', 'Aquiles', 'Eneas', 'Roldán'], a: 0, why: 'Tras la muerte de Enkidu.' },
     { q: 'Abandona a Dido para cumplir su destino:', o: ['Eneas', 'Ulises', 'Arjuna', 'Héctor'], a: 0, why: 'Eneida, libro IV.' },
     { q: 'Héroe de la astucia que vuelve a casa:', o: ['Ulises', 'Aquiles', 'Roldán', 'Gilgamesh'], a: 0, why: 'Odisea.' },
     { q: 'Muere en Roncesvalles:', o: ['Roldán', 'Héctor', 'Patroclo', 'Enkidu'], a: 0, why: 'Cantar de Roldán.' },
     { q: 'Contiene el Bhagavad Gita:', o: ['Mahabharata', 'Ilíada', 'Eneida', 'Gilgamesh'], a: 0, why: 'Diálogo de Arjuna y Krishna.' }], 'Pregunta');
};

/* 2 · tragedia */
S.tragedia = function (root) {
  exploraYQuiz(root, 'Tragedia', [
    ['Edipo rey (Sófocles)', { c: 'Edipo busca al asesino del antiguo rey para librar a Tebas de la peste.', h: 'Su confianza en poder escapar del destino y descubrir toda la verdad.', a: 'Descubre que mató a su padre y se casó con su madre.', f: 'Yocasta se quita la vida; Edipo se arranca los ojos y se exilia.', p: 'El complejo de Edipo de Freud; novelas policíacas en las que el detective es el culpable.' }],
    ['Antígona (Sófocles)', { c: 'Antígona entierra a su hermano contra la orden del rey Creonte.', h: 'La obstinación de Creonte, que no escucha a nadie.', a: 'Creonte comprende su error demasiado tarde.', f: 'Mueren Antígona, el hijo de Creonte y su esposa.', p: 'Adaptaciones de Anouilh y Brecht; debates sobre la desobediencia civil.' }],
    ['Medea (Eurípides)', { c: 'Jasón abandona a Medea para casarse con una princesa.', h: 'La pasión de Medea, que lo sacrifica todo por la venganza.', a: 'Jasón descubre hasta dónde llega el odio de Medea.', f: 'Medea mata a la princesa y a sus propios hijos y huye en un carro del Sol.', p: 'Óperas, películas y versiones que reinterpretan su figura.' }],
    ['Agamenón (Esquilo)', { c: 'Agamenón vuelve victorioso de Troya.', h: 'El orgullo del vencedor, que pisa un tapiz púrpura reservado a los dioses.', a: 'La profetisa Casandra anuncia el crimen, pero nadie la cree.', f: 'Su esposa Clitemnestra lo asesina; la venganza seguirá con Orestes.', p: 'El ciclo de venganzas como tema de dramas y series.' }]],
    [['c', 'Conflicto'], ['h', 'Hybris o error'], ['a', 'Anagnórisis o revelación'], ['f', 'Final'], ['p', 'Pervivencia']],
    [{ q: 'Un futbolista, convencido de ser invencible, desprecia a su entrenador y lo pierde todo. Es un ejemplo de…', o: ['hybris', 'catarsis', 'coro', 'anagnórisis'], a: 0, why: 'Desmesura que provoca la caída.' },
     { q: 'Al final de la película, la protagonista descubre que su mejor amigo era el traidor:', o: ['anagnórisis', 'hybris', 'catarsis', 'prólogo'], a: 0, why: 'Reconocimiento de la verdad.' },
     { q: 'Salimos del cine conmovidos y aliviados tras una historia muy dura:', o: ['catarsis', 'peripecia', 'hamartía', 'estásimo'], a: 0, why: 'Efecto en el espectador.' },
     { q: 'La suerte del héroe cambia bruscamente de la dicha a la desgracia:', o: ['peripecia', 'anagnórisis', 'coro', 'éxodo'], a: 0, why: 'Giro de fortuna.' },
     { q: 'Grupo que canta y comenta la acción en la tragedia griega:', o: ['coro', 'protagonista', 'mensajero', 'deus ex machina'], a: 0, why: 'Voz de la ciudad.' }], 'Situación');
};

/* 3 · marco */
S.marco = function (root) {
  exploraYQuiz(root, 'Obra', [
    ['Las mil y una noches', { n: 'Sherezade', m: 'Cuenta cada noche una historia al sultán y la deja a medias para que no la mate.', r: 'Aventuras, amor, magia, genios y viajes como los de Simbad; Aladino y Alí Babá se añadieron en la traducción francesa del siglo XVIII.', s: 'Contar salva la vida.' }],
    ['Decamerón (Boccaccio)', { n: 'Diez jóvenes florentinos', m: 'Huyen de la peste de 1348 a una villa y cuentan diez relatos cada día durante diez días.', r: 'Amor, ingenio, burlas, engaños, finales felices y desgraciados.', s: 'La inteligencia y el placer de vivir frente a la muerte.' }],
    ['Cuentos de Canterbury (Chaucer)', { n: 'Peregrinos de todas las clases sociales', m: 'De camino a Canterbury compiten por contar la mejor historia.', r: 'Caballerescos, pícaros, piadosos, cómicos; cada uno según su narrador.', s: 'Retrato de toda la sociedad medieval.' }],
    ['El conde Lucanor (don Juan Manuel)', { n: 'Patronio, el consejero', m: 'El conde le plantea un problema y Patronio responde con un cuento y una moraleja.', r: 'Ejemplos morales, de origen oriental y clásico.', s: 'Enseñar deleitando.' }]],
    [['n', 'Narrador'], ['m', 'Marco'], ['r', 'Tipo de relatos'], ['s', 'Sentido']],
    [{ q: 'El marco con una amenaza de muerte es el de…', o: ['Las mil y una noches', 'Canterbury', 'El conde Lucanor', 'Decamerón'], a: 0, why: 'Sherezade.' },
     { q: 'Los narradores huyen de una epidemia en…', o: ['el Decamerón', 'Canterbury', 'Las mil y una noches', 'El conde Lucanor'], a: 0, why: 'La peste de Florencia.' },
     { q: 'Cada relato termina con una moraleja en…', o: ['El conde Lucanor', 'el Decamerón', 'Canterbury', 'Las mil y una noches'], a: 0, why: 'Patronio enseña al conde.' },
     { q: 'Un concurso entre peregrinos aparece en…', o: ['los Cuentos de Canterbury', 'el Decamerón', 'El conde Lucanor', 'Las mil y una noches'], a: 0, why: 'Chaucer.' }], 'Pregunta');
};

/* 4 · soneto */
S.soneto = function (root) {
  var Z = ['Soneto petrarquista', 'Soneto isabelino', 'Otra estrofa'];
  quiz(root, [
    { q: '14 endecasílabos: ABBA ABBA CDE CDE', o: Z, a: 0, why: 'Dos cuartetos y dos tercetos.' },
    { q: '14 versos: ABAB CDCD EFEF GG', o: Z, a: 1, why: 'Tres cuartetos y un pareado.' },
    { q: '14 endecasílabos: ABBA ABBA CDC DCD', o: Z, a: 0, why: 'Tercetos con rima alterna, también petrarquista.' },
    { q: '8 octosílabos con rima solo en los pares', o: Z, a: 2, why: 'Es un romance.' },
    { q: '3 endecasílabos encadenados ABA BCB CDC…', o: Z, a: 2, why: 'Tercetos encadenados, la estrofa de Dante.' },
    { q: '14 versos: ABBA ABBA CDE DCE', o: Z, a: 0, why: 'Dos cuartetos ABBA y tercetos variados.' },
    { q: '14 versos agrupados 4 + 4 + 4 + 2 con pareado final', o: Z, a: 1, why: 'Estructura isabelina.' },
    { q: '4 versos de 8 sílabas con rima abba', o: Z, a: 2, why: 'Es una redondilla.' }], 'Esquema');
};

/* 5 · Shakespeare */
S.shakespeare = function (root) {
  exploraYQuiz(root, 'Obra', [
    ['Hamlet', { g: 'Tragedia', a: 'El fantasma del rey revela a su hijo que lo asesinó su hermano, ahora casado con la reina.', t: 'duda, venganza, locura, muerte', k: 'Hamlet, que piensa demasiado para actuar.', d: 'Innumerables versiones teatrales y películas; también inspiró relatos animados de reyes y leones.' }],
    ['Romeo y Julieta', { g: 'Tragedia', a: 'Dos jóvenes de familias enemigas de Verona se casan en secreto; una cadena de malentendidos los lleva a la muerte.', t: 'amor juvenil, odio heredado, prisa, destino', k: 'Fray Lorenzo, que intenta ayudar con un plan arriesgado.', d: 'West Side Story; ballet de Prokófiev.' }],
    ['Macbeth', { g: 'Tragedia', a: 'Unas brujas profetizan a Macbeth que será rey; con su esposa asesina al rey Duncan.', t: 'ambición, culpa, poder', k: 'Lady Macbeth, que no puede lavar la sangre de sus manos.', d: 'Trono de sangre de Kurosawa; ópera de Verdi.' }],
    ['Otelo', { g: 'Tragedia', a: 'Yago convence a Otelo de que su esposa Desdémona le es infiel.', t: 'celos, manipulación, racismo', k: 'Yago, el gran manipulador.', d: 'Ópera de Verdi; adaptaciones en institutos y ejércitos modernos.' }],
    ['El sueño de una noche de verano', { g: 'Comedia', a: 'Dos parejas de enamorados y unos artesanos se pierden en un bosque donde las hadas siembran el caos con un filtro de amor.', t: 'amor caprichoso, magia, teatro dentro del teatro', k: 'Puck, el duende travieso.', d: 'Música de Mendelssohn; versiones de ballet y cine.' }],
    ['La tempestad', { g: 'Romance', a: 'El mago Próspero, desterrado en una isla, provoca un naufragio para atraer a sus enemigos.', t: 'poder, perdón, libertad, colonialismo', k: 'Calibán y Ariel, los seres que sirven a Próspero.', d: 'Relecturas poscoloniales; ciencia ficción en el cine.' }]],
    [['g', 'Género'], ['a', 'Argumento'], ['t', 'Temas'], ['k', 'Personaje clave'], ['d', 'Adaptaciones']],
    [{ q: 'Un príncipe duda si vengar a su padre:', o: ['Hamlet', 'Macbeth', 'Otelo', 'La tempestad'], a: 0, why: 'La duda.' },
     { q: 'Un general mata por celos a su esposa inocente:', o: ['Otelo', 'Hamlet', 'Macbeth', 'Romeo y Julieta'], a: 0, why: 'Manipulado por Yago.' },
     { q: 'Un mago perdona a sus enemigos en una isla:', o: ['La tempestad', 'El sueño de una noche de verano', 'Hamlet', 'Macbeth'], a: 0, why: 'Próspero.' },
     { q: 'Unas brujas despiertan la ambición de un general:', o: ['Macbeth', 'Otelo', 'Hamlet', 'Romeo y Julieta'], a: 0, why: 'Escocia.' }], 'Conflicto');
};

/* 6 · clasicismo e Ilustración */
S.ilustrados = function (root) {
  var Z = ['Clasicismo francés (s. XVII)', 'Ilustración (s. XVIII)', 'Romanticismo'];
  quiz(root, [
    { q: 'Respetar las tres unidades de acción, tiempo y lugar.', o: Z, a: 0, why: 'Racine, Molière.' },
    { q: 'La Enciclopedia quiere reunir todo el saber para combatir la ignorancia.', o: Z, a: 1, why: 'Diderot y D\'Alembert.' },
    { q: 'Un joven ingenuo descubre que el mundo no es «el mejor de los posibles».', o: Z, a: 1, why: 'Cándido de Voltaire.' },
    { q: 'Una comedia ridiculiza a un hipócrita religioso.', o: Z, a: 0, why: 'Tartufo de Molière.' },
    { q: 'El poeta se deja llevar por la pasión y busca la naturaleza salvaje.', o: Z, a: 2, why: 'Eso ya es romántico.' },
    { q: 'Un náufrago sobrevive en una isla con trabajo y razón.', o: Z, a: 1, why: 'Robinson Crusoe, 1719.' },
    { q: 'Una reina se consume por una pasión prohibida en una tragedia en verso muy regulada.', o: Z, a: 0, why: 'Fedra de Racine.' },
    { q: 'Un viajero llega a un país de seres diminutos que se pelean por tonterías.', o: Z, a: 1, why: 'Gulliver de Swift.' }], 'Rasgo');
};

/* 7 · movimientos */
S.movimientos = function (root) {
  var Z = ['Ilustración', 'Romanticismo', 'Realismo', 'Simbolismo'];
  quiz(root, [
    { q: 'Un joven se suicida por un amor imposible y la naturaleza refleja su tormenta interior.', o: Z, a: 1, why: 'Werther.' },
    { q: 'Una novela describe con detalle el precio del pan, las deudas y la vida de provincias.', o: Z, a: 2, why: 'Objetividad y vida cotidiana.' },
    { q: 'Un poema sugiere estados de ánimo con perfumes, colores y música, sin explicarlos.', o: Z, a: 3, why: 'Sugerencia y sinestesia.' },
    { q: 'Un cuento filosófico critica el fanatismo y defiende la tolerancia.', o: Z, a: 0, why: 'Voltaire.' },
    { q: 'Un científico crea una criatura y la abandona en una noche de tormenta.', o: Z, a: 1, why: 'Frankenstein, novela gótica.' },
    { q: 'El narrador omnisciente analiza la sociedad como un espejo.', o: Z, a: 2, why: 'Balzac, Stendhal.' },
    { q: 'El poeta es un albatros incomprendido entre los hombres.', o: Z, a: 3, why: 'Baudelaire, precursor del simbolismo.' },
    { q: 'Leyendas medievales, ruinas y castillos en la noche.', o: Z, a: 1, why: 'Evasión al pasado.' }], 'Rasgo');
};

/* 8 · narrador */
S.narrador = function (root) {
  var Z = ['Omnisciente', 'Protagonista', 'Testigo', 'Objetivo', 'Estilo indirecto libre'];
  quiz(root, [
    { q: '«Aquella tarde salí del instituto sin saber que mi vida iba a cambiar.»', o: Z, a: 1, why: 'Primera persona, cuenta su historia.' },
    { q: '«Luis temía el examen; su madre, en cambio, pensaba en el alquiler; y el profesor ya había decidido aprobarlo.»', o: Z, a: 0, why: 'Entra en la mente de todos.' },
    { q: '«Mi vecino Andrés salía cada noche con una maleta. Nunca supe adónde iba.»', o: Z, a: 2, why: 'Primera persona, pero la historia es de otro.' },
    { q: '«El hombre entra. Se sienta. Pide un café. Mira el reloj dos veces.»', o: Z, a: 3, why: 'Como una cámara: solo lo visible.' },
    { q: '«Marta cerró el libro. ¡Qué aburrimiento, otra vez Historia! ¿Para qué servía todo aquello?»', o: Z, a: 4, why: 'Tercera persona con la voz y las exclamaciones de Marta.' },
    { q: '«Nadie en el pueblo sabía que el panadero escribía poemas por las noches, ni siquiera su mujer.»', o: Z, a: 0, why: 'Sabe más que todos los personajes.' }], 'Fragmento');
};

/* 9 · figuras */
S.figuras = function (root) {
  var Z = ['Metáfora', 'Símil', 'Sinestesia', 'Personificación', 'Anáfora', 'Antítesis'];
  quiz(root, [
    { q: '«El puerto es un reloj de grúas y gaviotas.»', o: Z, a: 0, why: 'Identifica el puerto con un reloj.' },
    { q: '«Tu risa suena como el agua en verano.»', o: Z, a: 1, why: 'Comparación con «como».' },
    { q: '«Un grito amarillo cruzó la plaza.»', o: Z, a: 2, why: 'Oído y vista mezclados.' },
    { q: '«El viento se queja en las esquinas.»', o: Z, a: 3, why: 'El viento hace algo humano.' },
    { q: '«Ven con la luz, / ven con la lluvia, / ven aunque no quieras.»', o: Z, a: 4, why: 'Repetición al inicio de verso.' },
    { q: '«Me quemo de frío, me hielo en el fuego.»', o: Z, a: 5, why: 'Opone ideas contrarias.' },
    { q: '«Un perfume áspero de sal y hierro.»', o: Z, a: 2, why: 'Olfato y tacto.' },
    { q: '«La ciudad dormía con los ojos abiertos.»', o: Z, a: 3, why: 'La ciudad duerme y tiene ojos.' }], 'Verso');
};

/* 10 · técnicas */
S.tecnicas = function (root) {
  var Z = ['Monólogo interior', 'Analepsis (salto atrás)', 'Perspectivismo', 'Estilo indirecto libre', 'Prolepsis (salto adelante)'];
  quiz(root, [
    { q: '«llueve otra vez y yo sin paraguas y mañana el examen y si suspendo qué le digo a mi padre»', o: Z, a: 0, why: 'Pensamiento en bruto, sin narrador.' },
    { q: 'Capítulo 1: Ana cuenta la boda. Capítulo 2: su hermano cuenta la misma boda de otra manera.', o: Z, a: 2, why: 'Varios puntos de vista.' },
    { q: '«Diez años antes, en aquella misma estación, había visto por primera vez a Clara.»', o: Z, a: 1, why: 'Vuelta al pasado.' },
    { q: '«Años después, cuando ya nadie recordaba el pueblo, ella volvería a pensar en aquella tarde.»', o: Z, a: 4, why: 'Anticipa el futuro.' },
    { q: '«Pedro miró el móvil. Nada. ¿Por qué no contestaba? Seguro que estaba enfadada.»', o: Z, a: 3, why: 'Tercera persona con su forma de pensar.' }], 'Fragmento');
};

/* 11 · distopías */
S.distopias = function (root) {
  exploraYQuiz(root, 'Obra', [
    ['Un mundo feliz (Huxley, 1932)', { c: 'Placer: personas fabricadas en laboratorio, divididas en castas, felices con una droga y con diversiones.', r: 'Un «salvaje» criado fuera del sistema.', a: 'El peligro de renunciar a la libertad a cambio de comodidad.', h: 'Debates sobre biotecnología, consumo y entretenimiento constante.' }],
    ['1984 (Orwell, 1949)', { c: 'Miedo: vigilancia permanente, propaganda, reescritura del pasado y un idioma reducido.', r: 'Winston Smith, funcionario que escribe un diario secreto.', a: 'El totalitarismo y la manipulación de la verdad y del lenguaje.', h: 'Expresiones como «Gran Hermano» y «orwelliano»; debates sobre la vigilancia digital.' }],
    ['Fahrenheit 451 (Bradbury, 1953)', { c: 'Prohibición de los libros, que queman los bomberos; pantallas que llenan las casas.', r: 'Montag, un bombero que empieza a leer.', a: 'La pérdida del pensamiento crítico y de la memoria cultural.', h: 'La temperatura del título alude a la combustión del papel; debates sobre la atención y la censura.' }],
    ['El cuento de la criada (Atwood, 1985)', { c: 'Una teocracia que priva a las mujeres de sus derechos y las clasifica por su función.', r: 'Defred, una «criada» que recuerda su vida anterior.', a: 'La fragilidad de los derechos conquistados.', h: 'Serie de televisión; su vestimenta roja se ha usado en protestas.' }]],
    [['c', 'Forma de control'], ['r', 'Quién se rebela'], ['a', 'Advertencia'], ['h', 'Huella actual']],
    [{ q: 'Control mediante el placer y la distracción:', o: ['Un mundo feliz', '1984', 'Fahrenheit 451', 'El cuento de la criada'], a: 0, why: 'Huxley.' },
     { q: 'Un funcionario reescribe el pasado:', o: ['1984', 'Un mundo feliz', 'Fahrenheit 451', 'El extranjero'], a: 0, why: 'Winston Smith.' },
     { q: 'Los bomberos queman libros:', o: ['Fahrenheit 451', '1984', 'Un mundo feliz', 'La metamorfosis'], a: 0, why: 'Bradbury.' },
     { q: 'La utopía es una sociedad ideal; la distopía es…', o: ['una sociedad opresiva que advierte de un peligro', 'una sociedad del pasado', 'una novela de amor', 'un poema épico'], a: 0, why: 'Advertencia.' }], 'Pregunta');
};

/* 12 · cronología de obras */
S.cronologia = function (root) {
  ordena(root, [['Poema de Gilgamesh', 'h. 2100-1200 a. C.', 'Mesopotamia.'], ['Ilíada y Odisea', 's. VIII a. C.', 'Homero.'], ['Edipo rey', 's. V a. C.', 'Sófocles.'],
    ['Divina Comedia', 'principios del s. XIV', 'Dante.'], ['Decamerón', 'h. 1350', 'Boccaccio.'], ['Hamlet', 'h. 1600', 'Shakespeare.'],
    ['Cándido', '1759', 'Voltaire.'], ['Frankenstein', '1818', 'Mary Shelley.'], ['Madame Bovary', '1857', 'Flaubert.'],
    ['La metamorfosis', '1915', 'Kafka.'], ['1984', '1949', 'Orwell.'], ['Cien años de soledad', '1967', 'García Márquez.']],
    'Pulsa las obras de la más antigua a la más reciente.');
};

})();
