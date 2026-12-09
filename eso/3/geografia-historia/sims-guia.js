/* Simuladores propios de Geografía e Historia de 3.º de ESO. Se registran en window.AE_SIMS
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

/* 7 · tasas demográficas */
S.tasas = function (root) {
  root.innerHTML += '<div class="ctl">' + inp('pob', 'Población', 20000) + inp('n', 'Nacimientos', 180) + inp('d', 'Defunciones', 210) + inp('i', 'Inmigrantes', 600) + inp('e', 'Emigrantes', 350) + '</div><div class="out" data-out></div>';
  wire(root, function () { var pob = num(root, 'pob'), n = num(root, 'n'), d = num(root, 'd'), i = num(root, 'i'), e = num(root, 'e');
    var tbn = n / pob * 1000, tbm = d / pob * 1000, cn = n - d, sm = i - e, cr = cn + sm;
    $(root, '[data-out]').innerHTML = 'TBN = ' + E(n) + ' / ' + E(pob) + ' × 1 000 = <b>' + E(tbn, 2) + ' ‰</b> (' + (tbn < 10 ? 'baja' : tbn < 20 ? 'moderada' : 'alta') + ')<br>TBM = <b>' + E(tbm, 2) + ' ‰</b><br>Crecimiento natural = ' + E(cn) + ' personas (<b>' + E(tbn - tbm, 2) + ' ‰</b>)<br>Saldo migratorio = ' + E(sm) + ' personas<br>Crecimiento real = <b>' + E(cr) + ' personas (' + E(cr / pob * 100, 2) + ' %)</b><br>' +
      (cn < 0 && cr > 0 ? 'Como en muchos municipios españoles: la población crece solo gracias a la inmigración.' : cn < 0 && cr <= 0 ? 'Pierde población: riesgo de despoblación y envejecimiento.' : cn >= 0 && sm >= 0 ? 'Crece por las dos vías: población dinámica.' : 'Crece de forma natural pero pierde población por emigración.'); });
};

/* 8 · densidad y evolución */
S.densidad = function (root) {
  root.innerHTML += '<div class="ctl">' + inp('p', 'Habitantes', 3200) + inp('s', 'Superficie (km²)', 640) + slider('cn', 'Crec. natural anual (‰)', -15, 10, .5, -8) + slider('sm', 'Saldo migratorio anual (‰)', -20, 30, .5, -5) + '</div><div class="out" data-out></div>';
  wire(root, function () { var p = num(root, 'p'), s = num(root, 's'), cn = V(root, 'cn'), sm = V(root, 'sm'); O(root, 'cn', E(cn, 1)); O(root, 'sm', E(sm, 1));
    var d = p / s, f = p * Math.pow(1 + (cn + sm) / 1000, 10);
    $(root, '[data-out]').innerHTML = 'Densidad = ' + E(p) + ' / ' + E(s) + ' = <b>' + E(d, 1) + ' hab/km²</b> (' + (d < 10 ? 'muy baja: riesgo de despoblación' : d < 50 ? 'baja' : d < 200 ? 'media' : 'alta') + '; media española ≈ 97)<br>Dentro de 10 años, con estas tasas: <b>' + E(f) + ' habitantes</b> (' + E((f / p - 1) * 100, 1) + ' %) → densidad ' + E(f / s, 1) + ' hab/km².'; });
};

/* 9 · partes de la ciudad */
S.plano = function (root) {
  var Z = ['Casco histórico', 'Ensanche', 'Periferia obrera', 'Urbanización de baja densidad', 'Área industrial o comercial'];
  quiz(root, [
    { q: 'Calles estrechas y quebradas, plazas pequeñas, catedral e iglesias; muchos edificios rehabilitados y pisos turísticos.', o: Z, a: 0, why: 'Plano irregular heredado.' },
    { q: 'Calles anchas en cuadrícula con manzanas regulares, edificios de finales del XIX y comienzos del XX, hoy oficinas y comercios.', o: Z, a: 1, why: 'Ensanche burgués.' },
    { q: 'Bloques de pisos de los años sesenta y setenta, construidos deprisa para recibir a quienes llegaban del campo.', o: Z, a: 2, why: 'Crecimiento por el éxodo rural.' },
    { q: 'Chalés adosados con jardín y piscina, lejos del centro, donde casi todo el mundo va en coche.', o: Z, a: 3, why: 'Ciudad dispersa.' },
    { q: 'Naves, almacenes y un gran centro comercial junto al enlace de la autovía.', o: Z, a: 4, why: 'Periferia funcional.' },
    { q: 'Antiguas murallas, restos romanos y un puerto histórico en el centro de la ciudad.', o: Z, a: 0, why: 'Es el caso del centro de Cartagena.' }], 'Barrio');
};

/* 11 · mezcla eléctrica */
S.energia = function (root) {
  var F = [['eo', 'Eólica', 22, 0], ['so', 'Solar', 18, 0], ['hi', 'Hidráulica', 12, 0], ['nu', 'Nuclear', 20, 0], ['gc', 'Gas (ciclo combinado)', 15, .37], ['ot', 'Otras fósiles (cogeneración, carbón…)', 13, .5]];
  root.innerHTML += '<div class="ctl">' + F.map(function (f) { return slider(f[0], f[1] + ' (%)', 0, 60, 1, f[2]); }).join('') + '</div><div class="out" data-out></div>';
  wire(root, function () { var tot = 0, ren = 0, co2 = 0;
    F.forEach(function (f) { var v = V(root, f[0]); O(root, f[0], v); tot += v; if (f[0] === 'eo' || f[0] === 'so' || f[0] === 'hi') ren += v; co2 += v * f[3]; });
    var h = tot ? '<div style="display:flex;height:26px;border-radius:8px;overflow:hidden;margin:8px 0">' + F.map(function (f, i) { var v = V(root, f[0]); return '<div title="' + f[1] + '" style="width:' + (v / tot * 100) + '%;background:' + [CSS.c6, CSS.c4, CSS.ac, CSS.c3, CSS.mu, CSS.c5][i] + '"></div>'; }).join('') + '</div>' : '';
    $(root, '[data-out]').innerHTML = h + 'Total = ' + tot + ' %' + (tot !== 100 ? ' <b>(ajusta para que sume 100)</b>' : '') + '<br>Renovable: <b>' + E(tot ? ren / tot * 100 : 0, 1) + ' %</b> · Libre de CO₂ (renovable + nuclear): ' + E(tot ? (ren + V(root, 'nu')) / tot * 100 : 0, 1) + ' %<br>Emisiones estimadas: <b>' + E(tot ? co2 / tot * 1000 : 0) + ' g CO₂/kWh</b>' +
      '<p class="muted">Modelo simplificado: factores aproximados de 370 g/kWh para el gas y 500 g/kWh para otras fósiles. Los datos reales de cada hora están en la web de Red Eléctrica.</p>'; });
};

/* 12 · índice de función turística */
S.turismo = function (root) {
  root.innerHTML += '<div class="ctl">' + inp('pl', 'Plazas turísticas', 45000) + inp('h', 'Habitantes', 18000) + '</div><div class="out" data-out></div>';
  wire(root, function () { var pl = num(root, 'pl'), h = num(root, 'h'), ift = h ? pl / h * 100 : 0;
    var nv = ift < 4 ? 'muy baja: municipio no turístico' : ift < 10 ? 'baja' : ift < 40 ? 'media' : ift < 100 ? 'alta' : 'muy alta: el turismo domina el municipio';
    $(root, '[data-out]').innerHTML = 'IFT = ' + E(pl) + ' / ' + E(h) + ' × 100 = <b>' + E(ift, 1) + '</b><br>Función turística <b>' + nv + '</b>.<br>En temporada alta, si se ocupan todas las plazas, la población real sería ' + E(pl + h) + ' personas (×' + E((pl + h) / (h || 1), 1) + ').<p class="muted">Clasificación orientativa (escala de Defert). Piensa en el agua, los residuos y la vivienda en verano.</p>'; });
};


/* 4 · sectores económicos */
S.sectores = function (root) {
  var Z = ['Primario', 'Secundario', 'Terciario'];
  quiz(root, [
    { q: 'Una agricultora que cultiva limones en la vega del Segura.', o: Z, a: 0, why: 'Obtiene recursos de la naturaleza.' },
    { q: 'Un operario de una fábrica de conservas de Molina de Segura.', o: Z, a: 1, why: 'Transforma materias primas.' },
    { q: 'Una enfermera del hospital Santa Lucía de Cartagena.', o: Z, a: 2, why: 'Presta un servicio público.' },
    { q: 'Un pescador de San Pedro del Pinatar.', o: Z, a: 0, why: 'La pesca es sector primario.' },
    { q: 'Un albañil que construye un bloque de pisos.', o: Z, a: 1, why: 'La construcción es sector secundario.' },
    { q: 'Una guía turística en el Teatro Romano de Cartagena.', o: Z, a: 2, why: 'El turismo es un servicio.' },
    { q: 'Un trabajador de la refinería del valle de Escombreras.', o: Z, a: 1, why: 'Industria energética.' },
    { q: 'Una programadora que diseña una app de reparto.', o: Z, a: 2, why: 'Servicio TIC (algunos lo llaman cuaternario).' }], 'Empleo');
};

/* 7 · fichas del Renacimiento */
S.renacimiento = function (root) {
  fichas(root, 'Elige', [
    ['Leonardo da Vinci', { q: 'Pintor, ingeniero y científico', o: 'La Gioconda, La última cena', c: 'Ejemplo del «hombre del Renacimiento» que domina muchas disciplinas.' }],
    ['Miguel Ángel', { q: 'Escultor, pintor y arquitecto', o: 'David, techo de la Capilla Sixtina, cúpula de San Pedro', c: 'Fuerza y estudio del cuerpo humano.' }],
    ['Rafael', { q: 'Pintor', o: 'La escuela de Atenas, Madonnas', c: 'Equilibrio, armonía y belleza serena.' }],
    ['Brunelleschi', { q: 'Arquitecto (Quattrocento)', o: 'Cúpula de Santa María del Fiore, Florencia', c: 'Recupera la arquitectura clásica y estudia la perspectiva.' }],
    ['Botticelli', { q: 'Pintor (Quattrocento)', o: 'El nacimiento de Venus, La primavera', c: 'Temas mitológicos y línea elegante.' }],
    ['Erasmo de Róterdam', { q: 'Humanista', o: 'Elogio de la locura', c: 'Crítica a los abusos de la Iglesia y defensa de la educación.' }],
    ['Antonio de Nebrija', { q: 'Humanista español', o: 'Gramática castellana (1492)', c: 'Primera gramática de una lengua europea moderna.' }],
    ['El Greco', { q: 'Pintor en Toledo', o: 'El entierro del señor de Orgaz', c: 'Figuras alargadas y colores intensos; un estilo muy personal.' }]],
    [['q', 'Quién'], ['o', 'Obras'], ['c', 'Clave']]);
  quizAbajo(root, [
    { q: 'Pintó La Gioconda.', o: ['Leonardo', 'Miguel Ángel', 'Rafael', 'Botticelli'], a: 0, why: 'Hacia 1503-1519.' },
    { q: 'Escribió la primera gramática del castellano.', o: ['Nebrija', 'Erasmo', 'Tomás Moro', 'Garcilaso'], a: 0, why: 'En 1492.' },
    { q: 'Levantó la cúpula de la catedral de Florencia.', o: ['Brunelleschi', 'Bramante', 'Juan de Herrera', 'Bernini'], a: 0, why: 'Obra clave del Quattrocento.' },
    { q: 'Pintó El nacimiento de Venus.', o: ['Botticelli', 'Rafael', 'El Greco', 'Leonardo'], a: 0, why: 'Florencia, hacia 1485.' }], 'Pista');
};

/* 8 · ordenar viajes */
S.viajes = function (root) {
  ordena(root, [['Dias dobla el cabo de Buena Esperanza', 1488, 'Portugal abre la ruta africana.'], ['Primer viaje de Colón', 1492, 'Llega a Guanahani, en las Bahamas.'],
    ['Tratado de Tordesillas', 1494, 'Reparto entre Castilla y Portugal.'], ['Vasco da Gama llega a la India', 1498, 'Ruta marítima de las especias.'],
    ['Cabral llega a Brasil', 1500, 'Queda en la zona portuguesa.'], ['Núñez de Balboa ve el Pacífico', 1513, 'Cruza el istmo de Panamá.'],
    ['Cortés conquista Tenochtitlan', 1521, 'Fin del imperio azteca.'], ['Elcano completa la vuelta al mundo', 1522, 'La Tierra es redonda y mayor de lo que se creía.'],
    ['Pizarro entra en Cuzco', 1533, 'Conquista del imperio inca.']], 'Pulsa los viajes y conquistas del más antiguo al más reciente.');
};

/* 9 · confesiones */
S.reforma = function (root) {
  var C = ['Católicos', 'Luteranos', 'Calvinistas', 'Anglicanos'];
  quiz(root, [
    { q: 'La salvación se alcanza solo por la fe.', o: C, a: 1, why: 'Idea central de Lutero.' },
    { q: 'Dios ya ha decidido quién se salva: predestinación.', o: C, a: 2, why: 'Calvino.' },
    { q: 'El rey es la cabeza de la Iglesia.', o: C, a: 3, why: 'Desde Enrique VIII (1534).' },
    { q: 'Hay siete sacramentos y el papa es la autoridad suprema.', o: C, a: 0, why: 'Lo reafirmó Trento.' },
    { q: 'Fe y buenas obras son necesarias para salvarse.', o: C, a: 0, why: 'Doctrina católica.' },
    { q: 'Iglesias austeras, sin imágenes, y gobierno por pastores y ancianos en Ginebra.', o: C, a: 2, why: 'Calvinismo.' },
    { q: 'La Biblia traducida al alemán para que todos la lean.', o: C, a: 1, why: 'Traducción de Lutero.' },
    { q: 'Nacen los seminarios para formar a los sacerdotes.', o: C, a: 0, why: 'Concilio de Trento.' }], 'Afirmación');
};

/* 10 · ordenar el reinado */
S.austrias = function (root) {
  ordena(root, [['Boda de Isabel y Fernando', 1469, 'Unión dinástica.'], ['Conquista de Granada', 1492, 'Fin del último reino musulmán.'],
    ['Incorporación de Navarra', 1512, 'Por Fernando el Católico.'], ['Carlos I, rey', 1516, 'Llega desde Flandes.'], ['Batalla de Villalar', 1521, 'Derrota de los comuneros.'],
    ['Abdicación de Carlos I', 1556, 'Se retira a Yuste.'], ['Madrid, sede de la corte', 1561, 'Decisión de Felipe II.'], ['Batalla de Lepanto', 1571, 'Victoria sobre los otomanos.'],
    ['Unión con Portugal', 1580, 'Felipe II hereda el trono portugués.'], ['Armada Invencible', 1588, 'Fracaso contra Inglaterra.']], 'Pulsa los hechos del más antiguo al más reciente.');
};

/* 11 · población en crisis */
S.crisis = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('n', 'Natalidad (‰)', 25, 45, 1, 38) + slider('m', 'Mortalidad normal (‰)', 20, 40, 1, 32) + slider('h', 'Años de mala cosecha (de 50)', 0, 15, 1, 5) +
    slider('p', 'Brotes de peste (de 50 años)', 0, 4, 1, 1) + slider('g', 'Años de guerra (de 50)', 0, 20, 1, 6) + '</div><div class="out" data-out></div>';
  wire(root, function () { var n = V(root, 'n'), m = V(root, 'm'), h = V(root, 'h'), p = V(root, 'p'), g = V(root, 'g');
    ['n', 'm', 'h', 'p', 'g'].forEach(function (k) { O(root, k, V(root, k)); });
    var P = 10000, pts = [P], mal = {}, pes = {}, gue = {}, i;
    for (i = 0; i < h; i++) mal[Math.floor((i + .5) * 50 / Math.max(h, 1)) % 50] = 1;
    for (i = 0; i < p; i++) pes[Math.floor((i + .7) * 50 / Math.max(p, 1)) % 50] = 1;
    for (i = 0; i < g; i++) gue[(Math.floor(50 / Math.max(g, 1) * i) + 3) % 50] = 1;
    for (var y = 0; y < 50; y++) { var mort = m + (mal[y] ? 25 : 0) + (pes[y] ? 150 : 0) + (gue[y] ? 8 : 0), nat = n - (mal[y] ? 8 : 0);
      P = Math.max(0, P * (1 + (nat - mort) / 1000)); pts.push(P); }
    var mx = Math.max.apply(null, pts), mn = Math.min.apply(null, pts), lo = Math.max(0, mn - (mx - mn) * .2 - 100), w = 330, hh = 140, path = pts.map(function (v, k) { return (k ? 'L' : 'M') + (20 + k * 6) + ' ' + (hh - 10 - (v - lo) / (mx - lo || 1) * (hh - 30)); }).join(' ');
    $(root, '[data-out]').innerHTML = '<svg viewBox="0 0 ' + w + ' ' + hh + '" style="width:100%;max-width:420px"><line x1="20" y1="' + (hh - 10) + '" x2="' + (w - 0) + '" y2="' + (hh - 10) + '" stroke="' + CSS.ln + '"/><path d="' + path + '" fill="none" stroke="' + CSS.ac + '" stroke-width="2.5"/><text x="22" y="14" font-size="11" fill="' + CSS.mu + '">población: de ' + E(lo) + ' a ' + E(mx) + '</text><text x="' + (w - 60) + '" y="' + (hh - 14) + '" font-size="11" fill="' + CSS.mu + '">50 años</text></svg>' +
      'Población inicial: 10 000 · final: <b>' + E(P) + '</b> (' + E((P / 10000 - 1) * 100, 1) + ' %)<br>' +
      (P < 10000 ? 'La ciudad pierde población: así fue el siglo XVII en buena parte de Castilla.' : 'La población crece lentamente: la natalidad alta compensa las crisis.') +
      '<p class="muted">Modelo de demografía antigua simplificado: una mala cosecha sube la mortalidad 25 ‰ y baja la natalidad; un brote de peste mata un 15 % ese año; la guerra añade 8 ‰.</p>'; });
};

/* 12 · Renacimiento o Barroco */
S.barroco = function (root) {
  fichas(root, 'Obra o artista', [
    ['Las Meninas (Velázquez)', { e: 'Barroco, hacia 1656', r: 'Perspectiva aérea, juego de miradas y espejos; el pintor se retrata en el cuadro.' }],
    ['Columnata de San Pedro (Bernini)', { e: 'Barroco, Roma', r: 'Dos brazos curvos que «abrazan» a los fieles.' }],
    ['La vocación de san Mateo (Caravaggio)', { e: 'Barroco, tenebrismo', r: 'Un haz de luz atraviesa la escena oscura.' }],
    ['Fachada de la catedral de Murcia (Jaime Bort)', { e: 'Barroco del siglo XVIII', r: 'Fachada-retablo con curvas, columnas y esculturas; parece moverse.' }],
    ['La Oración en el Huerto (Salzillo)', { e: 'Barroco, imaginería del siglo XVIII', r: 'Madera policromada, gestos expresivos; sale en procesión el Viernes Santo murciano.' }],
    ['La escuela de Atenas (Rafael)', { e: 'Renacimiento', r: 'Composición simétrica y equilibrada, perspectiva central.' }],
    ['El Escorial (Juan de Herrera)', { e: 'Renacimiento (clasicismo)', r: 'Líneas rectas, sobriedad y casi sin decoración.' }]],
    [['e', 'Estilo'], ['r', 'Rasgos']]);
  quizAbajo(root, [
    { q: 'Composición en diagonal, figuras en movimiento y luz violenta.', o: ['Barroco', 'Renacimiento'], a: 0, why: 'Dinamismo y claroscuro.' },
    { q: 'Simetría, calma y luz uniforme.', o: ['Renacimiento', 'Barroco'], a: 0, why: 'Ideal clásico de equilibrio.' },
    { q: 'Columnas salomónicas y fachadas curvas.', o: ['Barroco', 'Renacimiento'], a: 0, why: 'Movimiento en la arquitectura.' },
    { q: 'Pasos de Semana Santa que buscan emocionar al público.', o: ['Barroco', 'Renacimiento'], a: 0, why: 'Arte para conmover (Contrarreforma).' }], 'Pista');
};

})();
