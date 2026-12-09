/* Simuladores propios de Historia del Arte. Se registran en window.AE_SIMS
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

/* 1 · ordena el comentario */
S.comenta = function (root) {
  var P = ['Catalogación', 'Análisis formal', 'Significado', 'Contexto y función', 'Valoración'];
  var OB = [
    ['Las Meninas', ['Diego Velázquez, 1656, óleo sobre lienzo, Barroco español, Museo del Prado.', 'Perspectiva aérea, luz de varias ventanas, pincelada suelta y un espejo al fondo.', 'La infanta Margarita y su séquito; los reyes reflejados en el espejo; el pintor trabajando.', 'Pintor de cámara de Felipe IV; reivindica la pintura como arte noble en la corte.', 'Obra maestra que inspiró a Goya, a Picasso y a la pintura moderna.']],
    ['Partenón', ['Ictino y Calícrates, 447-432 a. C., Acrópolis de Atenas, arte griego clásico.', 'Templo dórico, períptero, octástilo, de mármol, con correcciones ópticas.', 'Dedicado a Atenea Parthenos; frontones y friso con mitos y las Panateneas.', 'Atenas de Pericles tras las guerras médicas: poder y orgullo cívico.', 'Modelo de la arquitectura clásica, imitado hasta el Neoclasicismo.']],
    ['Guernica', ['Pablo Picasso, 1937, óleo sobre lienzo, Museo Reina Sofía.', 'Blanco, negro y grises; figuras fragmentadas; composición triangular.', 'Toro, caballo herido, madre con hijo muerto, guerrero caído, lámpara.', 'Encargo de la República para la Exposición de París tras el bombardeo de Gernika.', 'Símbolo universal contra la guerra.']]];
  var o = 0, k = 0, ok = 0;
  root.innerHTML += '<div class="ctl">' + sel('o', 'Obra', OB.map(function (x) { return x[0]; })) + '</div><div data-q></div><div class="out" data-out></div>';
  function draw() { var ob = OB[o];
    if (k >= 5) { $(root, '[data-q]').innerHTML = ''; $(root, '[data-out]').innerHTML = '✓ <b>Comentario completo.</b> Aciertos a la primera: ' + ok + ' de 5.<br>' + P.map(function (p, i) { return '<b>' + (i + 1) + '. ' + p + ':</b> ' + esc(ob[1][i]); }).join('<br>') + '<br>' + btn('Otra vez', 'data-re'); $(root, '[data-re]').addEventListener('click', function () { k = 0; ok = 0; draw(); }); return; }
    var orden = [0, 1, 2, 3, 4].map(function (i) { return [(i * 7 + k * 3 + o) % 5, i]; }).sort(function (a, b) { return a[0] - b[0]; }).map(function (x) { return x[1]; });
    $(root, '[data-q]').innerHTML = '<p><b>Paso ' + (k + 1) + ': ' + P[k] + '.</b> ¿Qué frase va aquí?</p>' + orden.map(function (i) { return '<div>' + btn(esc(ob[1][i]), 'data-i="' + i + '"') + '</div>'; }).join('');
    $(root, '[data-out]').innerHTML = '';
    var primera = true;
    $$(root, '[data-i]').forEach(function (b) { b.addEventListener('click', function () { var i = +b.getAttribute('data-i');
      if (i === k) { if (primera) ok++; k++; draw(); } else { primera = false; $(root, '[data-out]').innerHTML = '✗ Esa frase corresponde a <b>' + P[i] + '</b>. Prueba otra.'; } }); }); }
  $(root, '[data-k="o"]').addEventListener('input', function () { o = SV(root, 'o'); k = 0; ok = 0; draw(); });
  draw();
};

/* 2 · órdenes griegos */
S.ordenes = function (root) {
  var OR = [['Dórico', 6, 'sin basa; capitel de equino y ábaco; friso de triglifos y metopas', 'Partenón, templos de Paestum', CSS.ac],
            ['Jónico', 9, 'basa; capitel de volutas; friso corrido', 'Erecteion, templo de Atenea Niké', CSS.c2],
            ['Corintio', 10, 'basa; capitel de hojas de acanto', 'Monumento de Lisícrates; muy usado por Roma', CSS.c3]];
  root.innerHTML += '<div class="ctl">' + sel('o', 'Orden', OR.map(function (x) { return x[0]; })) + slider('d', 'Diámetro de la columna (m)', .8, 2, .05, 1.9) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var r = OR[SV(root, 'o')], d = V(root, 'd'); O(root, 'd', E(d, 2) + ' m');
    var H = d * r[1], w, x = 120, base = 250, top = base - r[1] * 19, c = r[4], s = '';
    w = r[0] === 'Dórico' ? 34 : r[0] === 'Jónico' ? 24 : 22;
    if (r[0] !== 'Dórico') s += '<rect x="' + (x - w / 2 - 7) + '" y="' + (base - 10) + '" width="' + (w + 14) + '" height="10" fill="' + c + '" opacity=".4"/>';
    s += '<rect x="' + (x - w / 2) + '" y="' + (top + 22) + '" width="' + w + '" height="' + (base - top - 22 - (r[0] !== 'Dórico' ? 10 : 0)) + '" fill="' + c + '" opacity=".2" stroke="' + c + '"/>';
    if (r[0] === 'Dórico') s += '<path d="M' + (x - w / 2 - 4) + ',' + (top + 22) + ' Q' + x + ',' + (top + 8) + ' ' + (x + w / 2 + 4) + ',' + (top + 22) + ' Z" fill="' + c + '" opacity=".4"/><rect x="' + (x - w / 2 - 9) + '" y="' + (top + 2) + '" width="' + (w + 18) + '" height="10" fill="' + c + '" opacity=".55"/>';
    else if (r[0] === 'Jónico') s += '<rect x="' + (x - w / 2 - 10) + '" y="' + (top + 10) + '" width="' + (w + 20) + '" height="10" fill="' + c + '" opacity=".35"/><circle cx="' + (x - w / 2 - 8) + '" cy="' + (top + 20) + '" r="7" fill="none" stroke="' + c + '" stroke-width="2"/><circle cx="' + (x + w / 2 + 8) + '" cy="' + (top + 20) + '" r="7" fill="none" stroke="' + c + '" stroke-width="2"/>';
    else for (var k = 0; k < 3; k++) for (var j = -1; j <= 1; j++) s += '<path d="M' + (x + j * 9 - 6) + ',' + (top + 22 - k * 8) + ' Q' + (x + j * 9) + ',' + (top + 8 - k * 8) + ' ' + (x + j * 9 + 6) + ',' + (top + 22 - k * 8) + '" fill="' + c + '" opacity=".4"/>';
    var te = r[0] === 'Corintio' ? top - 6 : top + 2; s += '<rect x="' + (x - 70) + '" y="' + (te - 26) + '" width="140" height="26" fill="' + c + '" opacity=".15" stroke="' + c + '"/>' + T(x, te - 32, 'entablamento', c, 11);
    s += '<rect x="30" y="' + base + '" width="180" height="8" fill="' + CSS.mu + '" opacity=".35"/>' + T(120, base + 22, 'estilóbato', CSS.mu, 10);
    s += '<line x1="200" y1="' + base + '" x2="200" y2="' + (top + 2) + '" stroke="' + CSS.mu + '" stroke-dasharray="3 3"/>' + T(210, (base + top) / 2, E(H, 1) + ' m', CSS.fg, 13, 'start', 1) + T(210, (base + top) / 2 + 16, r[1] + ' diámetros', CSS.mu, 11, 'start');
    $(root, '[data-svg]').innerHTML = svgw(320, 280, s);
    $(root, '[data-out]').innerHTML = '<b>' + r[0] + '</b>: altura ≈ ' + r[1] + ' veces el diámetro (proporción orientativa), así que con ' + E(d, 2) + ' m de diámetro la columna mide unos <b>' + E(H, 1) + ' m</b>.<br>Rasgos: ' + r[2] + '.<br>Ejemplos: ' + r[3] + '.<p class="muted">Las proporciones reales varían de un templo a otro: las del Partenón (dórico) rondan 5,5 diámetros.</p>'; });
};

/* 3 · edificios romanos */
S.romano = function (root) {
  explorador(root, 'Edificio', [
    ['Teatro', { f: 'semicírculo de gradas (cávea), orquestra semicircular y escena monumental', u: 'representaciones teatrales y propaganda', e: 'Cartagena (época de Augusto), Mérida' }],
    ['Anfiteatro', { f: 'elipse de gradas alrededor de una arena', u: 'luchas de gladiadores y fieras', e: 'Coliseo (Roma), Itálica, Tarragona' }],
    ['Circo', { f: 'pista alargada con la spina en el centro', u: 'carreras de carros', e: 'Circo Máximo, Mérida' }],
    ['Termas', { f: 'salas frías, templadas y calientes, gimnasio, calefacción por suelo (hipocausto)', u: 'baño, higiene y vida social', e: 'Termas de Caracalla; Termas del Foro de Cartagena' }],
    ['Basílica', { f: 'planta rectangular con naves y ábside', u: 'tribunales y negocios; modelo de las iglesias cristianas', e: 'Basílica de Majencio' }],
    ['Templo', { f: 'sobre podio, escalinata frontal, a menudo pseudoperíptero', u: 'culto a los dioses y al emperador', e: 'Maison Carrée (Nimes), templo de Diana (Mérida)' }],
    ['Arco de triunfo', { f: 'uno o tres vanos con relieves e inscripción', u: 'conmemorar victorias de un emperador o un general', e: 'Arco de Tito, Arco de Bará' }],
    ['Acueducto', { f: 'arquerías superpuestas que llevan el agua con pendiente', u: 'abastecer de agua a la ciudad', e: 'Segovia, Los Milagros (Mérida)' }],
    ['Foro', { f: 'plaza en el cruce del cardo y el decumano, rodeada de templo, basílica y curia', u: 'centro político, religioso y comercial', e: 'Foro Romano; foro de Carthago Nova (Molinete)' }]],
    [['f', 'Forma'], ['u', 'Función'], ['e', 'Ejemplos']]);
};

/* 4 · arcos */
S.arcos = function (root) {
  var A = [['Medio punto', 'Roma, románico, Renacimiento', 'acueducto de Segovia, San Martín de Frómista'],
           ['Herradura', 'visigodo, califal, mozárabe', 'San Juan de Baños, Mezquita de Córdoba'],
           ['Apuntado', 'gótico, almohade', 'catedral de León, Giralda'],
           ['Lobulado', 'califal (al-Hakam II), nazarí', 'ampliación de la Mezquita de Córdoba, Aljafería'],
           ['Peraltado', 'bizantino, islámico', 'arcos de algunos claustros y mezquitas'],
           ['Carpanel', 'gótico tardío, Renacimiento', 'puertas de la Universidad de Salamanca']];
  root.innerHTML += '<div class="ctl">' + sel('a', 'Arco', A.map(function (x) { return x[0]; })) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var i = SV(root, 'a'), cx = 160, b = 200, r = 70, d, c = CSS.ac;
    if (i === 0) d = 'M' + (cx - r) + ',' + b + ' L' + (cx - r) + ',' + (b - 60) + ' A' + r + ',' + r + ' 0 0 1 ' + (cx + r) + ',' + (b - 60) + ' L' + (cx + r) + ',' + b;
    else if (i === 1) d = 'M' + (cx - r * .8) + ',' + b + ' L' + (cx - r * .8) + ',' + (b - 50) + ' A' + r + ',' + r + ' 0 1 1 ' + (cx + r * .8) + ',' + (b - 50) + ' L' + (cx + r * .8) + ',' + b;
    else if (i === 2) d = 'M' + (cx - r) + ',' + b + ' L' + (cx - r) + ',' + (b - 60) + ' A' + (2 * r) + ',' + (2 * r) + ' 0 0 1 ' + cx + ',' + (b - 60 - r * 1.73) + ' A' + (2 * r) + ',' + (2 * r) + ' 0 0 1 ' + (cx + r) + ',' + (b - 60) + ' L' + (cx + r) + ',' + b;
    else if (i === 3) { d = 'M' + (cx - r) + ',' + b + ' L' + (cx - r) + ',' + (b - 60); for (var k = 1; k <= 5; k++) { var a = Math.PI - Math.PI * k / 5; d += ' A' + (r / 3.2) + ',' + (r / 3.2) + ' 0 0 1 ' + (cx + r * Math.cos(a)).toFixed(1) + ',' + (b - 60 - r * Math.sin(a)).toFixed(1); } d += ' L' + (cx + r) + ',' + b; }
    else if (i === 4) d = 'M' + (cx - r) + ',' + b + ' L' + (cx - r) + ',' + (b - 100) + ' A' + r + ',' + r + ' 0 0 1 ' + (cx + r) + ',' + (b - 100) + ' L' + (cx + r) + ',' + b;
    else d = 'M' + (cx - r) + ',' + b + ' L' + (cx - r) + ',' + (b - 60) + ' A' + r + ',' + (r * .55) + ' 0 0 1 ' + (cx + r) + ',' + (b - 60) + ' L' + (cx + r) + ',' + b;
    $(root, '[data-svg]').innerHTML = svgw(320, 215, '<path d="' + d + '" fill="' + c + '" fill-opacity=".12" stroke="' + c + '" stroke-width="3"/>' + T(cx, 212, A[i][0], c, 13, 'middle', 1));
    $(root, '[data-out]').innerHTML = '<b>' + A[i][0] + '</b><br><b>Estilos:</b> ' + A[i][1] + '<br><b>Ejemplos:</b> ' + A[i][2] + (i === 1 ? '<br><span class="muted">El califal es más cerrado (alrededor de 2/3 del radio) y se enmarca con un alfiz.</span>' : i === 2 ? '<br><span class="muted">Empuja menos hacia los lados: por eso el gótico pudo elevar las naves.</span>' : ''); });
};

/* 5 · románico o gótico */
S.romgot = function (root) {
  var Z = ['Románico', 'Gótico'];
  quiz(root, [
    { q: 'Bóveda de cañón reforzada con arcos fajones.', o: Z, a: 0, why: 'Cubierta románica típica.' },
    { q: 'Arbotantes que llevan el empuje a contrafuertes exteriores con pináculos.', o: Z, a: 1, why: 'Sistema gótico.' },
    { q: 'Muros gruesos con ventanas pequeñas: interior en penumbra.', o: Z, a: 0, why: 'Los muros cargan con el peso.' },
    { q: 'Grandes vidrieras y rosetones que llenan de luz de colores el interior.', o: Z, a: 1, why: 'El muro ya no es necesario.' },
    { q: 'Virgen sedente, frontal, como trono de Cristo niño, que no le mira.', o: Z, a: 0, why: 'Theotokos.' },
    { q: 'Virgen de pie, con la cadera curvada, que sonríe al Niño.', o: Z, a: 1, why: 'Humanización gótica.' },
    { q: 'Cristo crucificado con cuatro clavos, vivo y sereno, como rey.', o: Z, a: 0, why: 'Majestad románica.' },
    { q: 'Cristo crucificado con tres clavos, muerto, el cuerpo curvado por el dolor.', o: Z, a: 1, why: 'Patetismo gótico.' },
    { q: 'Edificios civiles como lonjas y ayuntamientos en ciudades comerciales.', o: Z, a: 1, why: 'Arte urbano y burgués.' },
    { q: 'Monasterios en el campo y pequeñas iglesias rurales a lo largo del Camino de Santiago.', o: Z, a: 0, why: 'Mundo feudal y rural.' }], 'Rasgo');
};

/* 6 · empuje del arco */
S.empuje = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('L', 'Luz del arco (m)', 4, 16, .5, 10) + slider('f', 'Flecha (m)', 1, 16, .5, 5) + slider('w', 'Carga (kN por metro)', 50, 300, 10, 120) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var L = V(root, 'L'), f = V(root, 'f'), w = V(root, 'w'); O(root, 'L', E(L, 1) + ' m'); O(root, 'f', E(f, 1) + ' m'); O(root, 'w', w);
    var Hh = w * L * L / (8 * f), Vv = w * L / 2, sc = Math.min(18, 180 / f, 240 / L), x0 = 160 - L / 2 * sc, x1 = 160 + L / 2 * sc, yb = 220, pts = [];
    for (var i = 0; i <= 40; i++) { var x = -L / 2 + L * i / 40, y = f * (1 - 4 * x * x / (L * L)); pts.push((160 + x * sc).toFixed(1) + ',' + (yb - y * sc).toFixed(1)); }
    var la = Math.min(120, Hh / 15), tipo = f / L < .45 ? 'rebajado' : f / L <= .55 ? 'de medio punto' : 'apuntado (peraltado)';
    var s = '<polyline points="' + pts.join(' ') + '" fill="none" stroke="' + CSS.ac + '" stroke-width="4"/>' +
      '<line x1="' + x0 + '" y1="' + yb + '" x2="' + (x0 - la) + '" y2="' + yb + '" stroke="' + CSS.c4 + '" stroke-width="4"/><line x1="' + x1 + '" y1="' + yb + '" x2="' + (x1 + la) + '" y2="' + yb + '" stroke="' + CSS.c4 + '" stroke-width="4"/>' +
      T(160, yb + 18, 'empuje horizontal en cada apoyo', CSS.c4, 11) + T(160, 16, 'arco ' + tipo, CSS.ac, 12, 'middle', 1);
    $(root, '[data-svg]').innerHTML = svgw(320, 240, s);
    $(root, '[data-out]').innerHTML = 'Empuje horizontal H = w·L² / (8·f) = ' + E(w) + ' × ' + E(L, 1) + '² / (8 × ' + E(f, 1) + ') = <b>' + E(Hh) + ' kN</b><br>Carga vertical en cada apoyo = w·L/2 = ' + E(Vv) + ' kN<br>Relación flecha/luz = ' + E(f / L, 2) + ' → arco <b>' + tipo + '</b>.<br>' + (f / L > .55 ? 'Con un arco alto el empuje lateral baja: el gótico necesita contrafuertes más ligeros y puede abrir vidrieras.' : f / L < .45 ? 'Un arco rebajado empuja mucho hacia los lados: necesita apoyos muy robustos.' : 'Con medio punto el empuje es importante: el románico lo compensa con muros gruesos.') + '<p class="muted">Modelo de arco parabólico con carga repartida: aproximación didáctica.</p>'; });
};

/* 7 · perspectiva */
S.perspectiva = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('x', 'Punto de fuga (horizontal)', 40, 360, 5, 200) + slider('y', 'Línea de horizonte (altura)', 30, 200, 5, 90) + slider('n', 'Filas de baldosas', 3, 12, 1, 7) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var fx = V(root, 'x'), fy = V(root, 'y'), n = V(root, 'n'), W = 400, Hb = 260; O(root, 'x', fx); O(root, 'y', fy); O(root, 'n', n);
    var s = '<rect x="0" y="0" width="' + W + '" height="' + Hb + '" fill="none" stroke="' + CSS.ln + '"/><line x1="0" y1="' + fy + '" x2="' + W + '" y2="' + fy + '" stroke="' + CSS.c4 + '" stroke-dasharray="6 4"/>';
    for (var i = 0; i <= 8; i++) { var xb = i * W / 8; s += '<line x1="' + xb + '" y1="' + Hb + '" x2="' + fx + '" y2="' + fy + '" stroke="' + CSS.ac + '" stroke-width="1"/>'; }
    var d = 1.6; for (var k = 0; k <= n; k++) { var t = 1 / (1 + k * d * .25), y = fy + (Hb - fy) * t; s += '<line x1="' + (fx + (0 - fx) * t) + '" y1="' + y + '" x2="' + (fx + (W - fx) * t) + '" y2="' + y + '" stroke="' + CSS.ac + '" stroke-width="1"/>'; }
    s += '<circle cx="' + fx + '" cy="' + fy + '" r="5" fill="' + CSS.c5 + '"/>';
    $(root, '[data-svg]').innerHTML = svgw(W, Hb, s);
    $(root, '[data-out]').innerHTML = 'Todas las líneas que se alejan del espectador (ortogonales) convergen en el <b>punto de fuga</b>, situado en la <b>línea de horizonte</b>, a la altura de los ojos del espectador. Las baldosas se acortan cada vez más deprisa al alejarse.<br>' + (fy < 80 ? 'Horizonte alto: vemos el suelo desde arriba, como en muchos cuadros del Quattrocento.' : fy > 160 ? 'Horizonte bajo: las figuras se ven desde abajo y parecen monumentales (Masaccio en la Trinidad usa un punto de vista bajo).' : 'Horizonte medio: la escena está a la altura de nuestros ojos.') + (Math.abs(fx - 200) > 100 ? ' Punto de fuga desplazado: la composición pierde simetría, algo raro en el Renacimiento clásico y frecuente en el Barroco.' : ' Punto de fuga centrado: composición simétrica, como en La Última Cena (sobre la cabeza de Cristo).'); });
};

/* 8 · canon */
S.canon = function (root) {
  var C = [[7, 'Policleto (Doríforo, siglo V a. C.)'], [8, 'Lisipo (siglo IV a. C.) y el Renacimiento'], [10, 'Manierismo y El Greco']];
  root.innerHTML += '<div class="ctl">' + slider('c', 'Altura en cabezas', 5, 11, .5, 7) + slider('a', 'Altura de la figura (cm)', 140, 200, 1, 175) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var c = V(root, 'c'), a = V(root, 'a'); O(root, 'c', E(c, 1)); O(root, 'a', a + ' cm');
    var H = 240, hh = H / c, x = 120, y0 = 10, s = '';
    for (var k = 0; k <= Math.ceil(c); k++) { var yy = y0 + k * hh; if (yy <= y0 + H + .1) s += '<line x1="40" y1="' + yy + '" x2="200" y2="' + yy + '" stroke="' + CSS.ln + '"/>' + T(30, yy + 4, k, CSS.mu, 10, 'end'); }
    var cy = y0 + hh / 2, sh = y0 + hh * 1.3, hip = y0 + H * .52, ft = y0 + H, sw = hh * .95;
    s += '<ellipse cx="' + x + '" cy="' + cy + '" rx="' + (hh * .36) + '" ry="' + (hh * .48) + '" fill="' + CSS.c4 + '" opacity=".4" stroke="' + CSS.c4 + '"/>';
    s += '<path d="M' + (x - sw) + ',' + sh + ' L' + (x + sw) + ',' + sh + ' L' + (x + sw * .6) + ',' + hip + ' L' + (x - sw * .6) + ',' + hip + ' Z" fill="' + CSS.ac + '" opacity=".25" stroke="' + CSS.ac + '"/>';
    s += '<line x1="' + (x - sw * .4) + '" y1="' + hip + '" x2="' + (x - sw * .5) + '" y2="' + ft + '" stroke="' + CSS.ac + '" stroke-width="6" stroke-linecap="round"/><line x1="' + (x + sw * .4) + '" y1="' + hip + '" x2="' + (x + sw * .5) + '" y2="' + ft + '" stroke="' + CSS.ac + '" stroke-width="6" stroke-linecap="round"/>';
    s += '<line x1="' + (x - sw) + '" y1="' + sh + '" x2="' + (x - sw * 1.1) + '" y2="' + (hip + hh * .3) + '" stroke="' + CSS.ac + '" stroke-width="5" stroke-linecap="round"/><line x1="' + (x + sw) + '" y1="' + sh + '" x2="' + (x + sw * 1.1) + '" y2="' + (hip + hh * .3) + '" stroke="' + CSS.ac + '" stroke-width="5" stroke-linecap="round"/>';
    var best = C.reduce(function (p, q) { return Math.abs(q[0] - c) < Math.abs(p[0] - c) ? q : p; });
    $(root, '[data-svg]').innerHTML = svgw(260, 260, s);
    $(root, '[data-out]').innerHTML = 'Con un canon de ' + E(c, 1) + ' cabezas, una figura de ' + a + ' cm tiene la cabeza de <b>' + E(a / c, 1) + ' cm</b>.<br>Más cercano a: <b>' + best[1] + '</b>.<br>' + (c < 6.5 ? 'Figura achaparrada: canon de niños o de algunas figuras medievales.' : c <= 8.5 ? 'Proporción natural e idealizada, la del clasicismo.' : 'Figura muy alargada y estilizada: busca elegancia o espiritualidad, no realismo.') + '<p class="muted">Una persona adulta real mide entre 7 y 7,5 cabezas.</p>'; });
};

/* 9 · luz tenebrista */
S.luz = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('a', 'Dirección del foco (grados)', -80, 80, 5, -45) + slider('c', 'Contraste (0 = luz homogénea, 100 = tenebrismo)', 0, 100, 5, 20) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var a = V(root, 'a'), c = V(root, 'c'); O(root, 'a', a + '°'); O(root, 'c', c);
    var rad = a * Math.PI / 180, fx = 50 + 40 * Math.sin(rad), fy = 50 - 40 * Math.cos(rad) * .6, fondo = Math.round(235 - c * 2.1), sombra = 1 - c / 130;
    var s = '<defs><radialGradient id="lz" cx="' + fx + '%" cy="' + fy + '%" r="75%"><stop offset="0" stop-color="#f6e7c8"/><stop offset=".5" stop-color="#c79a62" stop-opacity="' + (.6 + c / 250) + '"/><stop offset="1" stop-color="#2a1d12" stop-opacity="' + (1 - sombra * .8) + '"/></radialGradient></defs>' +
      '<rect width="300" height="220" fill="rgb(' + fondo + ',' + Math.round(fondo * .93) + ',' + Math.round(fondo * .85) + ')"/>' +
      '<ellipse cx="150" cy="80" rx="34" ry="42" fill="url(#lz)"/><path d="M80,220 Q90,130 150,125 Q210,130 220,220 Z" fill="url(#lz)"/>' +
      '<line x1="' + (150 + 160 * Math.sin(rad)) + '" y1="' + (90 - 160 * Math.cos(rad) * .6) + '" x2="' + (150 + 60 * Math.sin(rad)) + '" y2="' + (90 - 60 * Math.cos(rad) * .6) + '" stroke="#f5c542" stroke-width="3" stroke-dasharray="6 4" opacity="' + (.3 + c / 140) + '"/>';
    $(root, '[data-svg]').innerHTML = svgw(300, 220, s);
    $(root, '[data-out]').innerHTML = (c < 30 ? '<b>Luz homogénea</b>: todo se ve con claridad, como en la pintura del Renacimiento clásico (Rafael).' : c < 70 ? '<b>Claroscuro</b>: luces y sombras modelan el volumen (Leonardo, Rubens).' : '<b>Tenebrismo</b>: un foco intenso y dirigido recorta la figura sobre un fondo casi negro (Caravaggio, Ribera, primer Velázquez).') +
      '<br>El foco llega desde la ' + (a < -10 ? 'izquierda' : a > 10 ? 'derecha' : 'parte superior') + (Math.abs(a) > 30 && c >= 60 ? ', en diagonal: con tanto contraste crea dramatismo, como el rayo de luz de La vocación de San Mateo.' : Math.abs(a) > 30 ? ', en diagonal; sube el contraste para ver el efecto tenebrista.' : '.'); });
};

/* 10 · movimientos del siglo XIX */
S.estilos = function (root) {
  var Z = ['Neoclasicismo', 'Romanticismo', 'Realismo', 'Goya'];
  quiz(root, [
    { q: 'Tres hermanos juran ante su padre luchar por Roma; composición en friso, dibujo nítido y colores sobrios.', o: Z, a: 0, why: 'El juramento de los Horacios, David.' },
    { q: 'Un naufragio real: los supervivientes en una balsa, en una pirámide de cuerpos que se alza hacia un barco lejano.', o: Z, a: 1, why: 'La balsa de la Medusa, Géricault.' },
    { q: 'Dos mujeres recogen las espigas que quedan en un campo segado; dignidad del trabajo humilde.', o: Z, a: 2, why: 'Las espigadoras, Millet.' },
    { q: 'Un dios devora a su hijo; manchas oscuras pintadas en la pared de una casa de campo.', o: Z, a: 3, why: 'Saturno, Pinturas negras.' },
    { q: 'Un viajero de espaldas contempla un paisaje de montañas cubierto de niebla: lo sublime.', o: Z, a: 1, why: 'Friedrich.' },
    { q: 'Escultura de mármol pulido de una mujer recostada como una diosa, belleza ideal y serena.', o: Z, a: 0, why: 'Paulina Bonaparte, Canova.' },
    { q: 'Una familia real retratada sin adularla, con el pintor al fondo trabajando.', o: Z, a: 3, why: 'La familia de Carlos IV.' },
    { q: 'Un entierro de pueblo con vecinos anónimos, en un lienzo enorme reservado antes a la historia.', o: Z, a: 2, why: 'Entierro en Ornans, Courbet.' },
    { q: 'Una mujer con bandera tricolor avanza sobre una barricada seguida de obreros y burgueses.', o: Z, a: 1, why: 'Delacroix, 1830.' }], 'Obra');
};

/* 11 · colores complementarios */
S.color = function (root) {
  var CC = [['Rojo', '#dc2626', 'Verde', '#16a34a'], ['Naranja', '#f97316', 'Azul', '#2563eb'], ['Amarillo', '#eab308', 'Violeta', '#7c3aed'],
            ['Verde', '#16a34a', 'Rojo', '#dc2626'], ['Azul', '#2563eb', 'Naranja', '#f97316'], ['Violeta', '#7c3aed', 'Amarillo', '#eab308']];
  root.innerHTML += '<div class="ctl">' + sel('c', 'Color', CC.map(function (x) { return x[0]; })) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var k = CC[SV(root, 'c')];
    var s = '<rect x="10" y="10" width="140" height="140" fill="' + k[3] + '"/><rect x="55" y="55" width="50" height="50" fill="#888"/>' +
      '<rect x="170" y="10" width="140" height="140" fill="' + k[1] + '"/><rect x="215" y="55" width="50" height="50" fill="#888"/>' +
      '<rect x="10" y="165" width="300" height="40" fill="' + k[1] + '"/>';
    for (var i = 0; i < 15; i++) s += '<rect x="' + (10 + i * 20) + '" y="' + (165 + (i % 2) * 20) + '" width="20" height="20" fill="' + k[3] + '"/>';
    $(root, '[data-svg]').innerHTML = svgw(320, 215, s);
    $(root, '[data-out]').innerHTML = 'El complementario del <b>' + k[0].toLowerCase() + '</b> es el <b>' + k[2].toLowerCase() + '</b>.<br><b>Contraste simultáneo</b>: los dos cuadrados grises son iguales, pero el de la izquierda parece teñirse de ' + k[0].toLowerCase() + ' y el de la derecha de ' + k[2].toLowerCase() + '.<br>Abajo, pinceladas yuxtapuestas: juntos, los complementarios se exaltan y vibran. Los impresionistas pintaban las sombras con el complementario de la luz (sombras violetas bajo un sol amarillo) y Van Gogh los enfrentaba para expresar emoción.'; });
};

/* 12 · explorador de vanguardias */
S.ismos = function (root) {
  explorador(root, 'Movimiento', [
    ['Fauvismo', { f: '1905, París', a: 'Matisse, Derain, Vlaminck', o: 'La alegría de vivir (Matisse)', r: 'el color deja de imitar la realidad' }],
    ['Expresionismo', { f: '1905, Alemania (Die Brücke)', a: 'Munch (precursor), Kirchner, Nolde, Kokoschka', o: 'El grito (Munch, 1893)', r: 'deforma para expresar angustia' }],
    ['Cubismo', { f: '1907, París', a: 'Picasso, Braque, Juan Gris', o: 'Las señoritas de Avignon', r: 'abandona la perspectiva única' }],
    ['Futurismo', { f: '1909, Italia', a: 'Boccioni, Balla', o: 'Formas únicas de continuidad en el espacio', r: 'exalta velocidad y máquina; rechaza el pasado' }],
    ['Abstracción', { f: 'hacia 1910-1911', a: 'Kandinsky, Mondrian, Malévich', o: 'Composición VIII (Kandinsky)', r: 'renuncia a representar objetos' }],
    ['Dadá', { f: '1916, Zúrich', a: 'Duchamp, Tzara, Arp', o: 'Fuente (Duchamp, 1917)', r: 'niega el concepto mismo de obra de arte' }],
    ['Surrealismo', { f: '1924, París (Breton)', a: 'Dalí, Miró, Magritte, Maruja Mallo', o: 'La persistencia de la memoria (Dalí, 1931)', r: 'pinta el sueño y el subconsciente' }],
    ['Bauhaus y Movimiento Moderno', { f: '1919, Weimar', a: 'Gropius, Le Corbusier, Mies van der Rohe', o: 'Villa Savoye (1929)', r: 'función sin decoración, hormigón y vidrio' }],
    ['Expresionismo abstracto', { f: 'años cuarenta, Nueva York', a: 'Pollock, Rothko, De Kooning', o: 'Número 1 (Pollock)', r: 'el gesto de pintar es la obra' }],
    ['Pop art', { f: 'años cincuenta y sesenta, Londres y Nueva York', a: 'Warhol, Lichtenstein, Hamilton', o: 'Latas de sopa Campbell (Warhol)', r: 'lleva al arte la publicidad y el consumo' }]],
    [['f', 'Fecha y lugar'], ['a', 'Artistas'], ['o', 'Obra clave'], ['r', 'Qué rompe']]);
};

})();
