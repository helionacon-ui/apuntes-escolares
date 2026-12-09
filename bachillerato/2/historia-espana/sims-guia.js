/* Simuladores propios de Historia de España. Se registran en window.AE_SIMS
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
S.cronologia = function (root) {
  var HH = [['Fundación de Carthago Nova', -227, 'Asdrúbal, cartaginés'], ['Desembarco romano en Ampurias', -218, 'Segunda Guerra Púnica'], ['Fin de las guerras cántabras', -19, 'Augusto completa la conquista'],
    ['Conversión de Recaredo', 589, 'III Concilio de Toledo'], ['Batalla de Guadalete', 711, 'fin del reino visigodo'], ['Proclamación del califato de Córdoba', 929, 'Abderramán III'],
    ['Conquista de Toledo', 1085, 'Alfonso VI'], ['Batalla de las Navas de Tolosa', 1212, 'derrota almohade'], ['Jaime I toma Murcia', 1266, 'y la entrega a Castilla'],
    ['Boda de Isabel y Fernando', 1469, 'en Valladolid'], ['Conquista de Granada', 1492, 'fin del reino nazarí'], ['Batalla de Villalar', 1521, 'derrota comunera'],
    ['Batalla de Lepanto', 1571, 'Felipe II contra los turcos'], ['Expulsión de los moriscos', 1609, 'Felipe III'], ['Paz de Utrecht', 1713, 'fin de la guerra de Sucesión'],
    ['Expulsión de los jesuitas', 1767, 'Carlos III'], ['Constitución de Cádiz', 1812, '«la Pepa»'], ['Desamortización de Mendizábal', 1836, 'bienes del clero'],
    ['Revolución «La Gloriosa»', 1868, 'cae Isabel II'], ['Cantón de Cartagena', 1873, 'I República'], ['Tratado de París', 1898, 'el «Desastre»'],
    ['Golpe de Primo de Rivera', 1923, '13 de septiembre'], ['Proclamación de la II República', 1931, '14 de abril'], ['Plan de Estabilización', 1959, 'fin de la autarquía'],
    ['Constitución de 1978', 1978, 'referéndum del 6 de diciembre'], ['Entrada en la CEE', 1986, '1 de enero']];
  var a, b, ok = 0, n = 0, racha = 0;
  function fecha(y) { return y < 0 ? (-y) + ' a. C.' : String(y); }
  root.innerHTML += '<p class="muted">¿Cuál ocurrió antes?</p><div data-q></div><div class="out" data-out></div>';
  function nuevo() { do { a = HH[Math.floor(Math.random() * HH.length)]; b = HH[Math.floor(Math.random() * HH.length)]; } while (a === b);
    $(root, '[data-q]').innerHTML = btn(esc(a[0]), 'data-x="0"') + ' <span class="muted">o</span> ' + btn(esc(b[0]), 'data-x="1"');
    $$(root, '[data-x]').forEach(function (e) { e.addEventListener('click', function () { var p = e.getAttribute('data-x') === '0' ? a : b, q = p === a ? b : a, bien = p[1] < q[1]; n++; if (bien) { ok++; racha++; } else racha = 0;
      $(root, '[data-out]').innerHTML = (bien ? '✓ <b>Correcto.</b> ' : '✗ <b>No.</b> ') + '<b>' + esc(a[0]) + '</b>: ' + fecha(a[1]) + ' (' + a[2] + ') · <b>' + esc(b[0]) + '</b>: ' + fecha(b[1]) + ' (' + b[2] + ').<br><span class="muted">Aciertos: ' + ok + ' de ' + n + ' · racha: ' + racha + '</span> ' + btn('Otra pareja →', 'data-n');
      $(root, '[data-n]').addEventListener('click', function () { $(root, '[data-out]').innerHTML = ''; nuevo(); }); }); }); }
  nuevo();
};

/* 2 · frontera */
S.frontera = function (root) {
  var C = [['Toledo', 1085, 'Castilla (Alfonso VI)'], ['Zaragoza', 1118, 'Aragón (Alfonso I)'], ['Lisboa', 1147, 'Portugal'], ['Mallorca', 1229, 'Aragón (Jaime I)'],
    ['Córdoba', 1236, 'Castilla (Fernando III)'], ['Valencia', 1238, 'Aragón (Jaime I)'], ['Murcia', 1243, 'protectorado castellano (Alcaraz); conquista definitiva por Jaime I en 1266'],
    ['Cartagena', 1245, 'Castilla (infante Alfonso)'], ['Jaén', 1246, 'Castilla'], ['Sevilla', 1248, 'Castilla (Fernando III)'], ['Granada', 1492, 'Reyes Católicos']];
  var ET = [[711, 'Conquista y emirato dependiente de Damasco'], [756, 'Emirato independiente (Abderramán I)'], [929, 'Califato de Córdoba'], [1031, 'Primeros reinos de taifas'],
    [1086, 'Almorávides (Sagrajas)'], [1147, 'Segundas taifas y almohades'], [1212, 'Derrota almohade en las Navas de Tolosa; terceras taifas'], [1238, 'Reino nazarí de Granada'], [1492, 'Fin de al-Ándalus']];
  root.innerHTML += '<div class="ctl">' + slider('y', 'año', 711, 1492, 1, 1100) + '</div><div class="out" data-out></div>';
  wire(root, function () { var y = V(root, 'y'), e = ET.filter(function (x) { return x[0] <= y; }).pop(); O(root, 'y', y);
    var h = '<b>Al-Ándalus en ' + y + ':</b> ' + e[1] + '<div style="margin-top:8px">';
    C.forEach(function (c) { var cr = y >= c[1];
      h += chip((cr ? '✝ ' : '☾ ') + '<b>' + c[0] + '</b> <span class="muted">' + (cr ? 'cristiana desde ' + c[1] : 'andalusí') + '</span>', cr ? CSS.ac : CSS.c6); });
    var ult = C.filter(function (c) { return c[1] <= y; }).sort(function (p, q) { return q[1] - p[1]; })[0];
    $(root, '[data-out]').innerHTML = h + '</div>' + (ult ? '<p class="muted">Última gran conquista: ' + ult[0] + ' (' + ult[1] + '), ' + ult[2] + '.</p>' : '<p class="muted">Los reinos cristianos son aún pequeños territorios en el norte.</p>') + (y >= 1094 && y <= 1102 ? '<p class="muted">Ojo: entre 1094 y 1102 Valencia estuvo en manos del Cid; después volvió a al-Ándalus.</p>' : ''); });
};

/* 3 · herencia de Carlos I */
S.herencia = function (root) {
  explorador(root, 'Territorio', [
    ['Corona de Castilla', { de: 'Isabel la Católica, a través de su madre Juana', cuando: '1516 (reina junto a su madre)', conf: 'Revuelta de las Comunidades (1520-1521)' }],
    ['Indias (América)', { de: 'Isabel la Católica (Castilla)', cuando: '1516; conquista de México (1521) y Perú (desde 1532) durante su reinado', conf: 'Debate sobre el trato a los indígenas: Leyes Nuevas (1542)' }],
    ['Corona de Aragón', { de: 'Fernando el Católico', cuando: '1516', conf: 'Germanías de Valencia y Mallorca (1519-1523)' }],
    ['Nápoles, Sicilia y Cerdeña', { de: 'Fernando el Católico', cuando: '1516', conf: 'Guerras con Francia por Italia' }],
    ['Navarra', { de: 'Fernando el Católico (conquistada en 1512)', cuando: '1516', conf: 'Intento francés de recuperarla (1521)' }],
    ['Países Bajos y Franco Condado', { de: 'María de Borgoña, a través de su padre Felipe el Hermoso', cuando: '1506', conf: 'Rivalidad con Francia; más tarde, protestantismo' }],
    ['Austria y derechos al Imperio', { de: 'Maximiliano de Austria', cuando: 'elegido emperador en 1519', conf: 'Lucha contra los príncipes protestantes (Mühlberg, 1547) y contra los turcos' }],
    ['Milanesado', { de: 'No fue herencia: lo ganó en las guerras con Francia', cuando: 'tras Pavía (1525); lo entregó a su hijo Felipe en 1540', conf: 'Clave de las guerras con Francisco I' }]],
    [['de', 'Procedía de'], ['cuando', 'Cuándo'], ['conf', 'Conflicto asociado']]);
};

/* 4 · reformas del siglo XVIII */
S.reformas = function (root) {
  explorador(root, 'Medida', [
    ['Decretos de Nueva Planta (1707-1716)', { q: 'Felipe V', obj: 'Castigar a los territorios austracistas y unificar el Estado según el modelo castellano', res: 'Abolición de fueros e instituciones de Aragón, Valencia, Mallorca y Cataluña; capitanes generales, audiencias, intendentes' }],
    ['Secretarías de Despacho', { q: 'Felipe V', obj: 'Gobierno más ágil que el sistema de consejos', res: 'Antecedente de los ministerios' }],
    ['Catastro de Ensenada (1749)', { q: 'Fernando VI (marqués de la Ensenada)', obj: 'Conocer la riqueza para crear una contribución única', res: 'Gran fuente histórica; la contribución única no llegó a aplicarse' }],
    ['Motín de Esquilache (1766)', { q: 'Reacción popular contra un ministro de Carlos III', obj: 'Protesta por la subida del pan y el bando sobre capas y sombreros', res: 'Caída de Esquilache; expulsión de los jesuitas al año siguiente' }],
    ['Expulsión de los jesuitas (1767)', { q: 'Carlos III (Campomanes)', obj: 'Regalismo: someter a la Iglesia al poder real', res: 'Reforma de la enseñanza y venta de sus bienes' }],
    ['Nuevas Poblaciones de Sierra Morena', { q: 'Carlos III (Olavide)', obj: 'Poner en cultivo tierras despobladas y dar seguridad al camino de Andalucía', res: 'Fundación de La Carolina y otras localidades con colonos centroeuropeos' }],
    ['Libre comercio con América (1778)', { q: 'Carlos III', obj: 'Acabar con el monopolio de Cádiz y aumentar el comercio', res: 'Crecimiento del tráfico desde varios puertos españoles' }],
    ['Sociedades Económicas de Amigos del País', { q: 'Ilustrados, con apoyo real (Campomanes)', obj: 'Difundir conocimientos útiles: agricultura, industria, educación', res: 'Se fundaron en muchas ciudades, también en Murcia' }],
    ['Arsenal de Cartagena', { q: 'Felipe V a Carlos III', obj: 'Base naval del Mediterráneo (capital de departamento marítimo desde 1726)', res: 'Construido en el siglo XVIII; transformó la ciudad' }]],
    [['q', 'Quién'], ['obj', 'Objetivo'], ['res', 'Resultado']]);
};

/* 5 · comentario guiado */
S.comentario = function (root) {
  var TX = '<blockquote class="texto"><p>«Art. 1. La Nación española es la reunión de todos los españoles de ambos hemisferios.<br>Art. 2. La Nación española es libre e independiente, y no es ni puede ser patrimonio de ninguna familia ni persona.<br>Art. 3. La soberanía reside esencialmente en la Nación, y por lo mismo pertenece a ésta exclusivamente el derecho de establecer sus leyes fundamentales.<br>Art. 12. La religión de la Nación española es y será perpetuamente la católica, apostólica, romana, única verdadera. La Nación la protege por leyes sabias y justas, y prohíbe el ejercicio de cualquiera otra.»</p><p class="muted">Constitución política de la Monarquía española, Cádiz, 19 de marzo de 1812.</p></blockquote>';
  var P = [
    ['1 · Clasificación', 'Naturaleza, autor, destinatario, fecha y lugar.', 'Fuente primaria, de naturaleza jurídico-política: artículos de una constitución. Autor colectivo: las Cortes de Cádiz, como representantes de la nación. Destinatarios: todos los españoles de ambos hemisferios. Fecha: 19 de marzo de 1812, en Cádiz, durante la guerra de la Independencia.'],
    ['2 · Ideas principales', 'Qué dice cada artículo, con tus palabras.', 'Art. 1: la nación la forman los españoles de la Península y de América. Art. 2: la nación es libre y no pertenece a ningún rey ni dinastía. Art. 3: la soberanía reside en la nación, que es la única que puede hacer las leyes fundamentales. Art. 12: el catolicismo es la religión oficial y única; se prohíben las demás.'],
    ['3 · Contexto', 'Qué pasaba en España en ese momento.', 'Invasión napoleónica y abdicaciones de Bayona (1808); vacío de poder; juntas y Junta Suprema Central; reunión de las Cortes en Cádiz (1810), ciudad sitiada. Los diputados liberales impulsaron una constitución frente a los absolutistas.'],
    ['4 · Valoración', 'Importancia histórica y límites.', 'Es la primera constitución española aprobada por representantes de la nación y la base del liberalismo español: soberanía nacional, división de poderes, derechos. Fue modelo en Europa y América. Límites: confesionalidad católica excluyente. Estuvo vigente poco tiempo (1812-1814, 1820-1823 y 1836-1837): Fernando VII la anuló en 1814.']];
  var k = 0;
  root.innerHTML += TX + '<div data-p></div><div class="ctl">' + btn('← Anterior', 'data-a') + btn('Ver modelo', 'data-m') + btn('Siguiente →', 'data-s') + '</div><div class="out" data-out></div>';
  function draw() { var p = P[k];
    $(root, '[data-p]').innerHTML = '<p><b>' + p[0] + '.</b> <span class="muted">' + p[1] + '</span></p><textarea rows="4" style="width:100%;font:inherit;padding:8px" placeholder="Escribe tu respuesta…"></textarea>';
    $(root, '[data-out]').innerHTML = 'Escribe tu respuesta y pulsa «Ver modelo» para compararla.'; }
  $(root, '[data-m]').addEventListener('click', function () { var t = $(root, '[data-p] textarea').value.trim();
    $(root, '[data-out]').innerHTML = '<b>Modelo:</b> ' + P[k][2] + (t ? '<br><span class="muted">Tu respuesta tiene ' + t.split(/\s+/).length + ' palabras. Comprueba si incluye las palabras clave en negrita del tema: soberanía nacional, liberalismo, Cortes de Cádiz…</span>' : ''); });
  $(root, '[data-s]').addEventListener('click', function () { if (k < P.length - 1) { k++; draw(); } });
  $(root, '[data-a]').addEventListener('click', function () { if (k > 0) { k--; draw(); } });
  draw();
};

/* 6 · constituciones */
S.constituciones = function (root) {
  var K = ['1812', '1837', '1845', '1869', '1876', '1931', '1978'];
  var A = ['Soberanía', 'Sufragio', 'Cortes', 'Religión', 'Derechos', 'Forma de Estado'];
  var D = {
    '1812': ['Nacional', 'Universal masculino indirecto', 'Unicamerales', 'Católica, única; se prohíben las demás', 'Libertad de imprenta, igualdad ante la ley, propiedad', 'Monarquía con poderes separados'],
    '1837': ['Nacional (en el preámbulo), con amplios poderes del rey', 'Censitario', 'Bicamerales: Congreso y Senado (el rey elige senadores de una terna)', 'El Estado mantiene el culto católico; no prohíbe otros', 'Declaración de derechos', 'Monarquía constitucional'],
    '1845': ['Compartida: Cortes con el rey', 'Censitario muy restringido (ley de 1846)', 'Bicamerales; Senado vitalicio nombrado por el rey', 'Católica oficial', 'Limitados por leyes posteriores', 'Monarquía constitucional moderada'],
    '1869': ['Nacional: de ella emanan todos los poderes', 'Universal masculino directo', 'Bicamerales; Senado electivo', 'Libertad de cultos; el Estado mantiene el culto católico', 'Amplios: reunión, asociación, expresión', 'Monarquía democrática'],
    '1876': ['Compartida: Cortes con el rey', 'No lo fija: censitario (1878) y universal masculino desde 1890', 'Bicamerales; senadores por derecho propio, vitalicios y electivos', 'Católica oficial; tolerancia de otros cultos en privado', 'Reconocidos, pero regulados por leyes ordinarias', 'Monarquía constitucional'],
    '1931': ['Popular: los poderes emanan del pueblo', 'Universal, también femenino, desde los 23 años', 'Unicamerales', 'Estado laico, sin religión oficial', 'Muy amplios, también sociales; divorcio', 'República democrática; autonomías regionales'],
    '1978': ['Nacional, reside en el pueblo español', 'Universal desde los 18 años', 'Bicamerales: Congreso y Senado', 'Aconfesional, con cooperación con las confesiones', 'Amplios derechos fundamentales; abolición de la pena de muerte', 'Monarquía parlamentaria; Estado de las autonomías']};
  var TIPO = { '1812': 'liberal', '1837': 'progresista', '1845': 'moderada', '1869': 'democrática', '1876': 'conservadora, de la Restauración', '1931': 'democrática republicana', '1978': 'democrática (vigente)' };
  root.innerHTML += '<div class="ctl">' + sel('a', 'Constitución A', K, 0) + sel('b', 'Constitución B', K, 3) + sel('c', 'Aspecto', A.concat(['Todos'])) + '</div><div class="out" data-out></div>';
  wire(root, function () { var a = K[SV(root, 'a')], b = K[SV(root, 'b')], c = SV(root, 'c');
    var filas = c === A.length ? A.map(function (x, i) { return i; }) : [c];
    var h = '<table class="tabla"><tr><th></th><th>' + a + ' <span class="muted">(' + TIPO[a] + ')</span></th><th>' + b + ' <span class="muted">(' + TIPO[b] + ')</span></th></tr>';
    filas.forEach(function (i) { var x = D[a][i], y = D[b][i]; h += '<tr><td><b>' + A[i] + '</b></td><td' + (x !== y ? ' style="color:' + CSS.c4 + '"' : '') + '>' + x + '</td><td' + (x !== y ? ' style="color:' + CSS.ac + '"' : '') + '>' + y + '</td></tr>'; });
    $(root, '[data-out]').innerHTML = h + '</table>'; });
};

/* 7 · turno */
S.turno = function (root) {
  var P = [
    ['Crisis de Gobierno', 'El Gobierno conservador está desgastado. El rey decide que es el turno de los liberales y nombra presidente a su jefe.', [0, 0]],
    ['Disolución de las Cortes', 'El nuevo presidente obtiene del rey el decreto de disolución y convoca elecciones. El Gobierno ya está nombrado antes de votar.', [0, 0]],
    ['Encasillado', 'El ministro de la Gobernación reparte los escaños de la provincia: 5 para el partido del Gobierno y 2 para la oposición dinástica, para que siga participando del sistema.', [5, 2]],
    ['Caciques', 'Los caciques de cada distrito movilizan el voto: favores, empleos, amenazas a jornaleros y arrendatarios.', [5, 2]],
    ['Pucherazo', 'Donde un candidato independiente o republicano podría ganar, se falsean las actas: votan muertos, se cambian urnas.', [5, 2]],
    ['Resultado', 'El Gobierno obtiene una cómoda mayoría. Dentro de unos años, el turno se repetirá a la inversa.', [5, 2]]];
  var k = 0;
  root.innerHTML += '<p class="muted">Provincia imaginaria con 7 escaños. Los números son ilustrativos.</p><div data-p></div><div class="ctl">' + btn('Siguiente paso →', 'data-s') + btn('Reiniciar', 'data-r') + '</div>';
  function draw() { var p = P[k], seats = '';
    for (var i = 0; i < 7; i++) { var c = i < p[2][0] ? CSS.ac : i < p[2][0] + p[2][1] ? CSS.c4 : 'var(--line)'; seats += '<span style="display:inline-block;width:26px;height:26px;border-radius:50%;margin:3px;background:' + c + '"></span>'; }
    $(root, '[data-p]').innerHTML = '<p><b>Paso ' + (k + 1) + ' de ' + P.length + ': ' + p[0] + '.</b> ' + p[1] + '</p><div>' + seats + '</div><p class="muted">' + (p[2][0] ? 'Azul: partido del Gobierno · naranja: oposición dinástica' : 'Escaños todavía sin asignar') + '</p>'; }
  $(root, '[data-s]').addEventListener('click', function () { if (k < P.length - 1) { k++; draw(); } });
  $(root, '[data-r]').addEventListener('click', function () { k = 0; draw(); });
  draw();
};

/* 8 · economía y sociedad */
S.focos = function (root) {
  quiz(root, [
    { q: '¿Qué región lideró la industria textil algodonera?', o: ['Cataluña', 'País Vasco', 'Asturias', 'Andalucía'], a: 0, why: 'Con fábricas movidas por vapor y protegidas por aranceles.' },
    { q: '¿Qué se extraía sobre todo en la Sierra de Cartagena-La Unión?', o: ['Plomo, plata y cinc', 'Carbón', 'Cobre', 'Hierro'], a: 0, why: 'Minería metálica orientada a la exportación.' },
    { q: 'La siderurgia vasca se basó en…', o: ['El hierro de Vizcaya exportado a Gran Bretaña, que traía carbón de vuelta', 'El carbón andaluz', 'El oro de América', 'El algodón catalán'], a: 0, why: 'Un intercambio que permitió acumular capital.' },
    { q: 'La desamortización de Madoz (1855) añadió la venta de…', o: ['Bienes municipales (propios y comunes)', 'Fábricas textiles', 'Ferrocarriles', 'Minas de carbón'], a: 0, why: 'Afectó gravemente a los campesinos pobres.' },
    { q: '¿Qué corriente obrera rechazaba la participación electoral?', o: ['Anarquismo', 'Socialismo', 'Liberalismo', 'Carlismo'], a: 0, why: 'Defendía la acción directa.' },
    { q: 'El sindicato socialista fundado en 1888 es…', o: ['UGT', 'CNT', 'CCOO', 'FAI'], a: 0, why: 'La CNT (anarquista) es de 1910; CCOO surgió en el franquismo.' },
    { q: 'La Ley General de Ferrocarriles es de…', o: ['1855', '1812', '1898', '1931'], a: 0, why: 'Bienio Progresista; atrajo capital extranjero.' },
    { q: 'El proteccionismo lo defendían sobre todo…', o: ['Industriales catalanes, siderúrgicos vascos y cerealistas castellanos', 'Los comerciantes importadores', 'Los consumidores urbanos', 'Los anarquistas'], a: 0, why: 'Querían aranceles frente a la competencia extranjera.' }], 'Pregunta');
};

/* 9 · república */
S.republica = function (root) {
  explorador(root, 'Elige', [
    ['Reforma agraria (1932)', { obj: 'Acabar con el latifundismo y el paro rural en el sur', med: 'Expropiación con indemnización de grandes fincas; Instituto de Reforma Agraria', apo: 'Jornaleros, socialistas', opo: 'Grandes propietarios, derecha', res: 'Lenta y con poco presupuesto; frenada en 1934-1935 y acelerada en 1936' }],
    ['Reforma militar', { obj: 'Un ejército más pequeño, moderno y fiel a la República', med: 'Retiro voluntario de oficiales con sueldo completo; cierre de la Academia de Zaragoza', apo: 'Republicanos de izquierda', opo: 'Parte de la oficialidad, sobre todo los africanistas', res: 'Malestar militar; golpe de Sanjurjo (1932)' }],
    ['Reforma religiosa', { obj: 'Separar la Iglesia y el Estado', med: 'Estado laico, matrimonio civil y divorcio, disolución de los jesuitas, Ley de Congregaciones (1933)', apo: 'Izquierdas', opo: 'Iglesia y católicos; motivo de la creación de la CEDA', res: 'Gran conflicto político y social' }],
    ['Reforma educativa', { obj: 'Escuela pública, gratuita y laica', med: 'Construcción de miles de escuelas, más maestros, Misiones Pedagógicas', apo: 'Gobierno y docentes', opo: 'Sectores católicos', res: 'Uno de los mayores logros del periodo' }],
    ['Estatuto de Cataluña (1932)', { obj: 'Dar autonomía a Cataluña según la Constitución', med: 'Generalitat con Parlamento y Gobierno propios', apo: 'Esquerra Republicana, izquierdas', opo: 'Derechas centralistas', res: 'Suspendido tras octubre de 1934 y restablecido en 1936' }],
    ['Voto femenino (1931)', { obj: 'Igualdad política de hombres y mujeres', med: 'Artículo 36 de la Constitución', apo: 'Clara Campoamor, parte de los socialistas, la derecha', opo: 'Victoria Kent y parte de los republicanos de izquierda, por temor a la influencia de la Iglesia', res: 'Las mujeres votaron por primera vez en noviembre de 1933' }],
    ['Revolución de octubre de 1934', { obj: 'Impedir la entrada de la CEDA en el Gobierno', med: 'Huelga general; insurrección en Asturias; proclamación del Estado catalán', apo: 'Socialistas, comunistas, anarquistas en Asturias', opo: 'Gobierno, ejército', res: 'Dura represión; miles de presos; polarización' }],
    ['Frente Popular (1936)', { obj: 'Coalición electoral de izquierdas: amnistía y vuelta a las reformas', med: 'Victoria en las elecciones de febrero de 1936; Azaña, presidente de la República', apo: 'Republicanos de izquierda, socialistas, comunistas; voto anarquista', opo: 'Derechas', res: 'Aumento de la violencia política y golpe militar de julio' }]],
    [['obj', 'Objetivo'], ['med', 'Medidas'], ['apo', 'Apoyos'], ['opo', 'Oposición'], ['res', 'Resultado']]);
};

/* 10 · guerra */
S.guerra = function (root) {
  explorador(root, 'Fase', [
    ['Julio-noviembre de 1936: golpe y avance hacia Madrid', { fr: 'El Ejército de África cruza el Estrecho con ayuda alemana e italiana, toma Badajoz y libera el Alcázar de Toledo. Madrid resiste en noviembre.', rep: 'Desaparece el poder del Estado; comités y milicias; revolución social; Gobierno de Largo Caballero (septiembre).', sub: 'Junta de Defensa Nacional; Franco, Generalísimo y jefe del Gobierno del Estado (octubre).', int: 'Comité de No Intervención; primeras ayudas alemanas, italianas y soviéticas; llegan las Brigadas Internacionales.' }],
    ['1937: Madrid y la campaña del Norte', { fr: 'Fracasan los intentos de rodear Madrid (Jarama, Guadalajara). Los sublevados conquistan Vizcaya, Santander y Asturias; bombardeo de Guernica.', rep: 'Sucesos de mayo en Barcelona; Negrín sustituye a Largo Caballero.', sub: 'Decreto de Unificación (FET de las JONS); la Iglesia publica una carta colectiva de apoyo.', int: 'La Legión Cóndor actúa en el Norte.' }],
    ['Diciembre 1937-junio 1938: Teruel y llegada al Mediterráneo', { fr: 'La República toma Teruel, que pierde después. Los sublevados avanzan por Aragón y llegan al mar en Vinaròs: la zona republicana queda partida.', rep: 'Negrín apuesta por resistir; el Gobierno está en Barcelona.', sub: 'Primer Gobierno de Franco (enero de 1938) y Fuero del Trabajo.', int: 'Anexión de Austria por Alemania; las democracias siguen sin intervenir.' }],
    ['Julio-noviembre de 1938: batalla del Ebro', { fr: 'Ofensiva republicana sobre el Ebro; tras meses de combate, el ejército republicano se retira agotado.', rep: 'Retirada de las Brigadas Internacionales.', sub: 'Superioridad material creciente.', int: 'Pacto de Múnich (septiembre): se desvanece la esperanza de una guerra europea que ayudase a la República.' }],
    ['Enero-abril de 1939: Cataluña y final', { fr: 'Caída de Barcelona (26 de enero) y exilio masivo hacia Francia. Golpe de Casado en Madrid contra Negrín; sublevación en Cartagena y salida de la flota (marzo). Último parte: 1 de abril.', rep: 'Desintegración; exilio de cientos de miles de personas.', sub: 'Ley de Responsabilidades Políticas (febrero de 1939).', int: 'Francia y Reino Unido reconocen a Franco (febrero).' }]],
    [['fr', 'Frente'], ['rep', 'Zona republicana'], ['sub', 'Zona sublevada'], ['int', 'Internacional']]);
};

/* 11 · franquismo */
S.franquismo = function (root) {
  explorador(root, 'Etapa', [
    ['1939-1945: posguerra y Segunda Guerra Mundial', { pol: 'Dictadura totalitaria con fuerte peso de Falange; represión masiva; Ley Constitutiva de las Cortes (1942)', eco: 'Autarquía, racionamiento, estraperlo, hambre', soc: 'Nacionalcatolicismo; depuraciones; exilio', ext: 'Neutralidad, no beligerancia (1940), División Azul, vuelta a la neutralidad' }],
    ['1945-1959: aislamiento y reconocimiento', { pol: 'Se reduce la imagen falangista; Fuero de los Españoles, Ley de Sucesión (1947)', eco: 'Autarquía hasta los años cincuenta; fin del racionamiento (1952)', soc: 'Primeras huelgas (Barcelona, 1951) y protestas universitarias (1956)', ext: 'Condena de la ONU (1946); Concordato y Pactos con EE. UU. (1953); ONU (1955)' }],
    ['1959-1973: desarrollismo', { pol: 'Tecnócratas del Opus Dei en el Gobierno; Ley Orgánica del Estado (1967); Juan Carlos sucesor (1969)', eco: 'Plan de Estabilización (1959), Planes de Desarrollo, turismo, inversión extranjera', soc: 'Éxodo rural, emigración a Europa, clases medias; CCOO; ETA', ext: 'Solicitud de entrada en la CEE, rechazada por no ser democracia; acuerdo preferencial (1970)' }],
    ['1973-1975: crisis final', { pol: 'Asesinato de Carrero Blanco (1973); Arias Navarro; últimas ejecuciones (1975)', eco: 'Crisis del petróleo: inflación y paro', soc: 'Huelgas y movilizaciones; oposición organizada (Junta Democrática, Plataforma de Convergencia)', ext: 'Condena internacional por las ejecuciones; Marcha Verde y salida del Sáhara' }]],
    [['pol', 'Política'], ['eco', 'Economía'], ['soc', 'Sociedad y oposición'], ['ext', 'Exterior']]);
};

/* 12 · ordena la transición */
S.ordena = function (root) {
  var E = [['Proclamación de Juan Carlos I', 'noviembre de 1975'], ['Adolfo Suárez, presidente', 'julio de 1976'], ['Referéndum de la Ley para la Reforma Política', 'diciembre de 1976'],
    ['Legalización del PCE', 'abril de 1977'], ['Primeras elecciones democráticas', '15 de junio de 1977'], ['Pactos de la Moncloa', 'octubre de 1977'],
    ['Referéndum de la Constitución', '6 de diciembre de 1978'], ['Intento de golpe del 23-F', 'febrero de 1981'], ['Estatuto de Autonomía de la Región de Murcia', 'junio de 1982'],
    ['Victoria electoral del PSOE', 'octubre de 1982'], ['Entrada en la CEE', '1 de enero de 1986']];
  var k, fallos, orden;
  root.innerHTML += '<div data-b></div><div class="out" data-out></div>' + btn('Barajar de nuevo', 'data-r');
  function start() { k = 0; fallos = 0; orden = E.map(function (x, i) { return i; }).sort(function () { return Math.random() - .5; });
    $(root, '[data-b]').innerHTML = orden.map(function (i) { return btn(esc(E[i][0]), 'data-i="' + i + '"'); }).join('');
    $(root, '[data-out]').innerHTML = 'Pulsa primero el hecho más antiguo.';
    $$(root, '[data-i]').forEach(function (b) { b.addEventListener('click', function () { var i = +b.getAttribute('data-i');
      if (i === k) { b.disabled = true; b.innerHTML = (k + 1) + '. ' + esc(E[i][0]) + ' <span class="muted">(' + E[i][1] + ')</span>'; b.style.borderColor = CSS.c6; k++;
        $(root, '[data-out]').innerHTML = k === E.length ? '✓ <b>¡Completo!</b> Errores: ' + fallos + '.' : '✓ Bien. Siguiente…'; }
      else { fallos++; $(root, '[data-out]').innerHTML = '✗ «' + esc(E[i][0]) + '» fue en ' + E[i][1] + ': todavía no toca.'; } }); }); }
  $(root, '[data-r]').addEventListener('click', start);
  start();
};

})();
