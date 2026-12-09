/* Simuladores propios de Geografía e Historia de 4.º de ESO. Se registran en window.AE_SIMS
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

/* 1 · estamentos */
S.estamentos = function (root) {
  fichas(root, 'Personaje (h. 1780)', [
    ['Conde con tierras en la huerta', { e: 'Nobleza (privilegiado)', p: 'No paga la mayoría de impuestos; cobra rentas señoriales; cargos en el ejército y la corte.', i: 'Desconfía: la igualdad ante la ley acabaría con sus privilegios.' }],
    ['Obispo de Cartagena', { e: 'Clero alto (privilegiado)', p: 'Exento de impuestos; recibe el diezmo; tribunales propios.', i: 'Rechaza la crítica ilustrada a la Iglesia, aunque algunos clérigos fueron ilustrados.' }],
    ['Comerciante del puerto', { e: 'Tercer estado: burguesía', p: 'Paga impuestos; rico pero sin derechos políticos ni honores.', i: 'Entusiasta: libertad económica, mérito y fin de privilegios.' }],
    ['Maestro carpintero del Arsenal', { e: 'Tercer estado: artesano', p: 'Paga impuestos; controlado por su gremio.', i: 'Le interesa si mejora su vida; recela de la libre competencia.' }],
    ['Jornalero de la huerta', { e: 'Tercer estado: campesino', p: 'Paga impuestos reales, diezmo y rentas al señor; pasa hambre si hay mala cosecha.', i: 'Casi no conoce sus ideas: no sabe leer.' }]],
    [['e', 'Estamento'], ['p', 'Derechos y cargas'], ['i', 'Ante la Ilustración']]);
  quizAbajo(root, [
    { q: '¿Quién pagaba el diezmo?', o: ['El tercer estado', 'La nobleza', 'El clero'], a: 0, why: 'Lo pagaban los campesinos a la Iglesia.' },
    { q: 'Un burgués rico, ¿era privilegiado?', o: ['Sí', 'No'], a: 1, why: 'Pertenecía al tercer estado.' },
    { q: '«El poder debe frenar al poder». ¿Quién lo defendió?', o: ['Montesquieu', 'Luis XIV', 'Adam Smith'], a: 0, why: 'Separación de poderes.' }], 'Comprueba');
};

/* 2 · revolución */
S.revolucion = function (root) {
  ordena(root, [['Declaración de Independencia de EE. UU.', '1776', 'Jefferson: derechos a la vida, la libertad y la búsqueda de la felicidad.'], ['Constitución de EE. UU.', '1787', 'Primera constitución escrita moderna.'],
    ['Toma de la Bastilla', 'julio de 1789', 'Símbolo del fin del absolutismo.'], ['Declaración de los Derechos del Hombre', 'agosto de 1789', 'Igualdad ante la ley.'],
    ['Constitución francesa', '1791', 'Monarquía constitucional, sufragio censitario.'], ['Ejecución de Luis XVI', 'enero de 1793', 'La república se radicaliza.'],
    ['Golpe de Napoleón (18 Brumario)', '1799', 'Fin del Directorio.'], ['Napoleón, emperador', '1804', 'Código Civil.'], ['Batalla de Waterloo', '1815', 'Fin del Imperio napoleónico.']]);
};

/* 3 · oleadas y unificaciones */
S.olas = function (root) {
  fichas(root, 'Proceso', [
    ['Oleada de 1820', { d: 'Sur de Europa', q: 'Riego en España (Trienio Liberal); Portugal, Nápoles; independencia de Grecia', r: 'Aplastada salvo en Grecia (independiente en 1830)' }],
    ['Oleada de 1830', { d: 'Francia y Bélgica', q: 'Cae Carlos X; Luis Felipe de Orleans, monarquía liberal', r: 'Bélgica independiente; triunfa el liberalismo moderado en el oeste' }],
    ['Oleada de 1848', { d: 'Casi toda Europa', q: 'II República francesa; Viena, Berlín, Milán, Budapest', r: 'Sufragio universal masculino en Francia; fin de la servidumbre en Austria; la mayoría fracasa' }],
    ['Unificación italiana', { d: 'Piamonte-Cerdeña', q: 'Víctor Manuel II, Cavour, Garibaldi', r: 'Reino de Italia (1861); Roma capital (1870)' }],
    ['Unificación alemana', { d: 'Prusia', q: 'Guillermo I y Bismarck', r: 'Guerras con Dinamarca, Austria y Francia; II Reich (1871)' }]],
    [['d', 'Dónde'], ['q', 'Quién y qué'], ['r', 'Resultado']]);
  quizAbajo(root, [
    { q: '¿Qué oleada trajo el sufragio universal masculino a Francia?', o: ['1820', '1830', '1848'], a: 2, why: 'II República francesa.' },
    { q: '¿Qué Estado dirigió la unificación alemana?', o: ['Austria', 'Prusia', 'Baviera'], a: 1, why: 'Bismarck era ministro prusiano.' }], 'Comprueba');
};

/* 4 · industria */
S.industria = function (root) {
  quiz(root, [
    { q: 'Máquina de vapor de Watt', o: ['1.ª Revolución', '2.ª Revolución'], a: 0, why: 'Finales del siglo XVIII.' },
    { q: 'Bombilla eléctrica y centrales', o: ['1.ª Revolución', '2.ª Revolución'], a: 1, why: 'Electricidad, hacia 1880.' },
    { q: 'Telar mecánico algodonero', o: ['1.ª Revolución', '2.ª Revolución'], a: 0, why: 'Primer sector industrializado.' },
    { q: 'Motor de explosión y automóvil', o: ['1.ª Revolución', '2.ª Revolución'], a: 1, why: 'Petróleo como energía.' },
    { q: 'Ferrocarril Liverpool-Mánchester', o: ['1.ª Revolución', '2.ª Revolución'], a: 0, why: '1830.' },
    { q: 'Cadena de montaje de Ford', o: ['1.ª Revolución', '2.ª Revolución'], a: 1, why: '1913.' },
    { q: 'Líderes: Alemania y EE. UU.', o: ['1.ª Revolución', '2.ª Revolución'], a: 1, why: 'Desde 1870.' },
    { q: 'Carbón de coque en la siderurgia británica', o: ['1.ª Revolución', '2.ª Revolución'], a: 0, why: 'Siglo XVIII.' }], 'Clasifica');
};

/* 5 · ideologías */
S.ideologias = function (root) {
  quiz(root, [
    { q: 'El Estado debe desaparecer ya, sin pasar por un gobierno obrero.', o: ['Marxismo', 'Anarquismo', 'Liberalismo'], a: 1, why: 'Bakunin.' },
    { q: 'El proletariado debe organizarse en un partido y conquistar el Estado.', o: ['Marxismo', 'Anarquismo', 'Liberalismo'], a: 0, why: 'Dictadura del proletariado como etapa.' },
    { q: 'El mercado libre, sin intervención del Estado, es la mejor forma de crear riqueza.', o: ['Marxismo', 'Anarquismo', 'Liberalismo'], a: 2, why: 'Adam Smith, liberalismo económico.' },
    { q: 'El beneficio del capitalista procede del trabajo no pagado (plusvalía).', o: ['Marxismo', 'Anarquismo', 'Liberalismo'], a: 0, why: 'El capital de Marx.' },
    { q: 'La huelga general revolucionaria y la acción directa son el camino.', o: ['Marxismo', 'Anarquismo', 'Liberalismo'], a: 1, why: 'Muy influyente en España (CNT).' }], '¿Quién lo diría?');
  fichas(root, 'Etapa', [
    ['Ludismo', { c: 'h. 1811-1816, Inglaterra', x: 'Destruir máquinas; se castigó con dureza.' }], ['Cartismo', { c: '1838-1848', x: 'Carta del Pueblo: sufragio universal masculino, voto secreto.' }],
    ['I Internacional', { c: '1864-1876', x: 'Unió obreros de varios países; se rompió entre marxistas y anarquistas.' }], ['II Internacional', { c: '1889-1914', x: 'Partidos socialistas; 1.º de Mayo; jornada de 8 horas.' }]],
    [['c', 'Cuándo'], ['x', 'Qué fue']]);
};

/* 6 · reparto */
S.reparto = function (root) {
  fichas(root, 'Potencia', [
    ['Reino Unido', { t: 'India, Egipto, Sudán, Sudáfrica, Kenia, Australia, Canadá', m: 'Mercados para su industria y ruta a la India (canal de Suez)', c: 'El mayor imperio: «donde nunca se pone el sol»' }],
    ['Francia', { t: 'Argelia, Túnez, Marruecos (protectorado), África occidental, Madagascar, Indochina', m: 'Prestigio tras 1871 y materias primas', c: 'Política de asimilación cultural' }],
    ['Alemania', { t: 'Camerún, Togo, Namibia, Tanganica', m: 'Llegó tarde: buscaba su «lugar bajo el sol»', c: 'Genocidio de hereros y namas (1904)' }],
    ['Bélgica', { t: 'Congo', m: 'Caucho y marfil para Leopoldo II', c: 'Trabajos forzados y mutilaciones; millones de muertos' }],
    ['España', { t: 'Cuba, Puerto Rico y Filipinas (hasta 1898); norte de Marruecos y Guinea', m: 'Restos del antiguo imperio', c: 'Guerra de Marruecos, muy impopular' }],
    ['Japón', { t: 'Corea, Taiwán', m: 'Materias primas para su industria', c: 'Vence a China (1895) y Rusia (1905)' }]],
    [['t', 'Territorios'], ['m', 'Motivos'], ['c', 'Para recordar']]);
  quizAbajo(root, [
    { q: 'Marruecos para España y Francia (1912) fue un…', o: ['protectorado', 'dominio', 'concesión'], a: 0, why: 'Se mantuvo al sultán.' },
    { q: '¿Qué potencia perdió sus últimas colonias americanas en 1898?', o: ['España', 'Francia', 'Alemania'], a: 0, why: 'Cuba, Puerto Rico y Filipinas.' }], 'Comprueba');
};

/* 7 · alianzas */
S.alianzas = function (root) {
  var P = [['28 de junio de 1914', 'Gavrilo Princip asesina en Sarajevo al archiduque Francisco Fernando, heredero de Austria-Hungría.'],
    ['23 de julio', 'Austria-Hungría lanza un ultimátum a Serbia, con el apoyo alemán.'], ['28 de julio', 'Austria-Hungría declara la guerra a Serbia.'],
    ['30 de julio', 'Rusia, protectora de los eslavos, moviliza su ejército.'], ['1 de agosto', 'Alemania declara la guerra a Rusia.'],
    ['3 de agosto', 'Alemania declara la guerra a Francia, aliada de Rusia.'], ['4 de agosto', 'Alemania invade Bélgica neutral; Reino Unido declara la guerra a Alemania.']];
  root.innerHTML += '<div class="ctl">' + slider('p', 'paso', 1, P.length, 1, 1) + '</div><div class="out" data-out></div>';
  wire(root, function () { var k = V(root, 'p'); O(root, 'p', k);
    $(root, '[data-out]').innerHTML = P.slice(0, k).map(function (x, i) { return '<div style="' + (i === k - 1 ? 'font-weight:700' : 'opacity:.7') + '">' + x[0] + ': ' + x[1] + '</div>'; }).join('') + (k === P.length ? '<p class="muted">En cinco semanas, un atentado local se convirtió en guerra europea por el sistema de alianzas. Italia, de la Triple Alianza, se declaró neutral y en 1915 entró con la Entente.</p>' : ''); });
};

/* 8 · crac */
S.crack = function (root) {
  var precio, dinero, acc, deuda, dia, fin;
  root.innerHTML += '<p class="muted">Empiezas en 1928 con 1000 $. Puedes comprar acciones pagando solo el 10 % y pidiendo prestado el resto.</p><div data-c></div><div class="out" data-out></div>';
  function pinta(msg) { var valor = acc * precio, neto = dinero + valor - deuda;
    $(root, '[data-c]').innerHTML = btn('Comprar 10 acciones (10 % al contado)', 'data-b') + btn('Vender todo', 'data-v') + btn('Pasar un mes', 'data-m') + btn('Reiniciar', 'data-r');
    $(root, '[data-out]').innerHTML = '<b>Mes ' + dia + '</b> · precio: ' + precio.toFixed(0) + ' $ · acciones: ' + acc + ' · efectivo: ' + dinero.toFixed(0) + ' $ · deuda: ' + deuda.toFixed(0) + ' $<br><b>Patrimonio neto: ' + neto.toFixed(0) + ' $</b>' + (msg ? '<br>' + msg : '');
    $(root, '[data-b]').addEventListener('click', function () { if (fin) return; var c = 10 * precio; if (dinero < c * .1) { pinta('No tienes efectivo para la entrada.'); return; } dinero -= c * .1; deuda += c * .9; acc += 10; pinta(); });
    $(root, '[data-v]').addEventListener('click', function () { dinero += acc * precio - deuda; acc = 0; deuda = 0; pinta(dinero < 0 ? 'Vendes, pero no cubres la deuda.' : 'Has vendido.'); });
    $(root, '[data-m]').addEventListener('click', function () { if (fin) return; dia++;
      if (dia < 10) { precio *= 1.06 + Math.random() * .04; pinta('La bolsa sube. ¡Todo el mundo compra!'); }
      else if (dia === 10) { precio *= .6; pinta('<b>Octubre de 1929:</b> pánico. Todos venden a la vez y el precio se hunde un 40 %. ' + (deuda > 0 ? 'El banco te exige devolver el préstamo.' : '')); }
      else { precio *= .85; if (dia >= 14) { fin = true; var n = dinero + acc * precio - deuda; pinta('<b>1932.</b> La bolsa ha perdido casi el 90 % desde el máximo. ' + (n < 0 ? 'Estás en la ruina: debes más de lo que tienes. Como tú, muchos bancos quebraron al no cobrar sus préstamos.' : 'Has salvado parte de tu dinero.')); } else pinta('La caída continúa: los bancos quiebran.'); } });
    $(root, '[data-r]').addEventListener('click', start); }
  function start() { precio = 100; dinero = 1000; acc = 0; deuda = 0; dia = 1; fin = false; pinta(); }
  start();
};

/* 9 · ordena la guerra */
S.frentes = function (root) {
  ordena(root, [['Acuerdos de Múnich', 'septiembre de 1938', 'Apaciguamiento: Hitler obtiene los Sudetes.'], ['Invasión de Polonia', 'septiembre de 1939', 'Comienza la guerra.'],
    ['Caída de Francia', 'junio de 1940', 'Guerra relámpago.'], ['Operación Barbarroja contra la URSS', 'junio de 1941', 'Frente oriental.'], ['Pearl Harbor', 'diciembre de 1941', 'EE. UU. entra en la guerra.'],
    ['Rendición alemana en Stalingrado', 'febrero de 1943', 'Giro de la guerra.'], ['Desembarco de Normandía', 'junio de 1944', 'Segundo frente en Europa.'],
    ['Liberación de Auschwitz', 'enero de 1945', 'El mundo descubre el Holocausto.'], ['Rendición de Alemania', 'mayo de 1945', 'Fin en Europa.'], ['Hiroshima', 'agosto de 1945', 'Primera bomba atómica en una guerra.']]);
};

/* 10 · bloques */
S.bloques = function (root) {
  var B = ['Bloque occidental', 'Bloque oriental', 'No alineados'];
  quiz(root, [
    { q: 'OTAN', o: B, a: 0, why: '1949, liderada por EE. UU.' }, { q: 'Pacto de Varsovia', o: B, a: 1, why: '1955, liderado por la URSS.' },
    { q: 'Plan Marshall', o: B, a: 0, why: 'Ayuda de EE. UU. a Europa occidental.' }, { q: 'COMECON', o: B, a: 1, why: 'Cooperación económica soviética.' },
    { q: 'India de Nehru', o: B, a: 2, why: 'Líder de los no alineados.' }, { q: 'República Democrática Alemana', o: B, a: 1, why: 'Alemania del Este.' },
    { q: 'Yugoslavia de Tito', o: B, a: 2, why: 'Comunista pero independiente de Moscú.' }, { q: 'República Federal de Alemania', o: B, a: 0, why: 'Alemania occidental.' }], '¿De qué bloque?');
  fichas(root, 'Crisis', [
    ['Bloqueo de Berlín (1948-1949)', { q: 'La URSS corta los accesos terrestres a Berlín Oeste.', r: 'Puente aéreo occidental; nacen las dos Alemanias.' }],
    ['Guerra de Corea (1950-1953)', { q: 'Corea del Norte invade el Sur.', r: 'Intervienen EE. UU. (ONU) y China; frontera en el paralelo 38.' }],
    ['Misiles de Cuba (1962)', { q: 'La URSS instala misiles nucleares en Cuba.', r: 'Bloqueo naval; retirada a cambio de no invadir Cuba; teléfono rojo.' }],
    ['Vietnam (1955-1975)', { q: 'EE. UU. apoya al Sur contra el Norte comunista.', r: 'Derrota de EE. UU. y unificación comunista.' }]], [['q', 'Qué pasó'], ['r', 'Resultado']]);
};

/* 11 · Europa */
S.europa = function (root) {
  ordena(root, [['Declaración Schuman y CECA', '1950-1951', 'Carbón y acero en común.'], ['Tratados de Roma: CEE', '1957', 'Bélgica, Países Bajos, Luxemburgo, Francia, Italia y RFA.'],
    ['Entran Reino Unido, Irlanda y Dinamarca', '1973', 'Primera ampliación.'], ['Entran España y Portugal', '1986', 'Tras sus transiciones democráticas.'], ['Caída del muro de Berlín', '1989', 'Fin de la división de Europa.'],
    ['Tratado de Maastricht: UE', '1992', 'Ciudadanía europea.'], ['Euro en monedas y billetes', '2002', 'Moneda común.'], ['Ampliación a diez países', '2004', 'Europa del Este, Malta y Chipre.'], ['Brexit', '2020', 'Primer país que sale.']]);
};

/* 12 · retos */
S.retos = function (root) {
  quiz(root, [
    { q: 'El texto original de la Constitución española de 1931, que reconoce el voto a las mujeres.', o: ['Fuente primaria', 'Fuente secundaria'], a: 0, why: 'Documento de la época.' },
    { q: 'Un libro de 2020 que analiza el sufragio femenino.', o: ['Fuente primaria', 'Fuente secundaria'], a: 1, why: 'Estudio posterior.' },
    { q: 'Un mensaje en redes sin autor ni enlace que dice que «el Gobierno va a quitar el agua del trasvase mañana».', o: ['Fiable', 'Dudoso: hay que contrastar'], a: 1, why: 'Sin fuente ni fecha: comprueba en medios y organismos oficiales.' },
    { q: 'Un informe del INE con datos de población extranjera en la Región de Murcia.', o: ['Fiable', 'Dudoso: hay que contrastar'], a: 0, why: 'Organismo estadístico oficial y con metodología.' },
    { q: 'Recuperar las praderas marinas del Mar Menor.', o: ['ODS 14: vida submarina', 'ODS 4: educación', 'ODS 8: trabajo'], a: 0, why: 'Ecosistemas marinos.' },
    { q: 'Reducir la brecha salarial entre hombres y mujeres.', o: ['ODS 5: igualdad de género', 'ODS 13: clima', 'ODS 2: hambre cero'], a: 0, why: 'Igualdad de género.' }], 'Analiza');
};

/* 3 · España 1808-1874 */
S.espana19 = function (root) {
  ordena(root, [
    ['Levantamiento del 2 de mayo en Madrid y comienzo de la Guerra de la Independencia', '1808', 'El pueblo se alza contra las tropas de Napoleón.'],
    ['Las Cortes de Cádiz aprueban la primera Constitución española, «la Pepa»', '1812', 'Soberanía nacional, división de poderes, libertad de imprenta.'],
    ['Fernando VII vuelve y restablece el absolutismo', '1814', 'Anula la Constitución de 1812.'],
    ['Comienza el reinado de Isabel II y la primera guerra carlista', '1833', 'Liberales frente a carlistas absolutistas.'],
    ['La Gloriosa destrona a Isabel II', '1868', 'Empieza el Sexenio Democrático.'],
    ['Primera República; en Cartagena se proclama el Cantón', '1873', 'El Cantón de Cartagena resistió hasta enero de 1874.'],
    ['Pronunciamiento de Martínez Campos: restauración de los Borbones con Alfonso XII', '1874', 'Comienza la Restauración.']],
    'Ordena los grandes hechos de la España del siglo XIX.');
};

/* 6 · Restauración */
S.restauracion = function (root) {
  var q = document.createElement('div'); root.appendChild(q);
  quiz(q, [
    { q: 'Los dos partidos que se turnaban en el poder eran…', o: ['conservador y liberal', 'socialista y anarquista', 'carlista y republicano'], a: 0, why: 'Cánovas y Sagasta: turno pacífico.' },
    { q: 'El cacique era…', o: ['una persona influyente que controlaba el voto en su zona', 'un cargo elegido por sufragio universal', 'un militar de alta graduación'], a: 0, why: 'Clientelismo y fraude electoral.' },
    { q: 'En 1898 España perdió…', o: ['Cuba, Puerto Rico y Filipinas', 'Marruecos', 'Gibraltar'], a: 0, why: 'Guerra con EE. UU.: el «Desastre».' },
    { q: 'La Semana Trágica de Barcelona (1909) estalló por…', o: ['el envío de reservistas a Marruecos', 'una crisis de la bolsa', 'la muerte del rey'], a: 0, why: 'Protesta contra la guerra.' },
    { q: 'Primo de Rivera llegó al poder en 1923 mediante…', o: ['un golpe de Estado con el apoyo del rey', 'unas elecciones', 'una revolución obrera'], a: 0, why: 'Dictadura hasta 1930.' }], 'Pregunta');
  fichas(root, 'Personaje o concepto', [
    ['Cánovas del Castillo', { ep: '1828-1897', t: 'Artífice de la Restauración y de la Constitución de 1876; líder conservador.' }],
    ['Sagasta', { ep: '1825-1903', t: 'Líder liberal; con él llegó el sufragio universal masculino (1890).' }],
    ['Turno pacífico', { ep: '1876-1923', t: 'Alternancia pactada en el gobierno, con elecciones amañadas.' }],
    ['Regeneracionismo', { ep: 'Hacia 1900', t: 'Corriente que pedía modernizar España tras el Desastre del 98 (Joaquín Costa).' }],
    ['Crisis de 1917', { ep: '1917', t: 'Crisis militar, política y huelga general revolucionaria.' }],
    ['Desastre de Annual', { ep: '1921', t: 'Grave derrota del ejército español en Marruecos.' }]], [['ep', 'Época'], ['t', 'Qué fue']]);
};

/* 9 · II República y Guerra Civil */
S.republica = function (root) {
  ordena(root, [
    ['Elecciones municipales y proclamación de la Segunda República', 'abril de 1931', 'Alfonso XIII marcha al exilio.'],
    ['Constitución republicana: sufragio femenino y Estado laico', 'diciembre de 1931', 'Clara Campoamor defendió el voto de la mujer.'],
    ['Bienio radical-cedista', '1933-1935', 'Gobiernos de centro-derecha; revolución de Asturias en 1934.'],
    ['Victoria del Frente Popular', 'febrero de 1936', 'Gobierno de izquierdas y tensión creciente.'],
    ['Golpe de Estado militar y comienzo de la Guerra Civil', 'julio de 1936', 'El país queda dividido en dos zonas.'],
    ['Bombardeo de Guernica', 'abril de 1937', 'La aviación alemana destruye la villa vasca.'],
    ['Batalla del Ebro, la más larga de la guerra', '1938', 'Derrota decisiva del ejército republicano.'],
    ['Fin de la guerra y comienzo de la dictadura franquista', 'abril de 1939', 'Cartagena fue de las últimas ciudades en caer (marzo de 1939).']],
    'Ordena los hechos de la Segunda República y la Guerra Civil.');
};
})();
