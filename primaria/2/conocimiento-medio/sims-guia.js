/* Simuladores propios de Conocimiento del Medio (2.º de Primaria). Se registran en window.AE_SIMS
   y usan los ayudantes de comun/sims.js (window.AE_SIMS_H). */
(function () {
'use strict';
var H = window.AE_SIMS_H, S = window.AE_SIMS; if (!H || !S) return;
var N = H.N, $ = H.$, $$ = H.$$, slider = H.slider, V = H.V, O = H.O, CSS = H.CSS, Plot = H.Plot;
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
var D = Math.PI / 180;
function fr(v) { var s = E(v, 3); if (s.indexOf(',') >= 0) s = s.replace(/0+$/, '').replace(/,$/, ''); return s; }
var g0 = 9.8;
function bar(lab, v, max, c, u) { var w = Math.max(0, Math.min(100, 100 * v / (max || 1))); return '<div style="display:flex;align-items:center;gap:8px;margin:3px 0"><span style="width:11em;font-size:.92em">' + lab + '</span><span style="flex:1;background:var(--line);border-radius:6px;height:14px;overflow:hidden"><span style="display:block;height:100%;width:' + w.toFixed(1) + '%;background:' + c + '"></span></span><span style="width:6.5em;text-align:right">' + u + '</span></div>'; }
function sub(f) { return f.replace(/(\d+)/g, '<sub>$1</sub>'); }
function note(P, x, y, t, a) { P.s += '<text x="' + P.X(x) + '" y="' + P.Y(y) + '" fill="' + CSS.mu + '" font-size="11" text-anchor="' + (a || 'end') + '">' + t + '</text>'; }
function f1(x) { return (Math.round(x * 10) / 10).toString().replace('.', ','); }
/* fichas + quiz para literatura: items [nombre, {campo: texto}] */
function fichas(root, etiqueta, items, campos) {
  var d = document.createElement('div'); root.appendChild(d);
  d.innerHTML = '<div class="ctl">' + sel('i', etiqueta, items.map(function (x) { return x[0]; })) + '</div><div class="out" data-out></div>';
  wire(d, function () { var it = items[SV(d, 'i')];
    $(d, '[data-out]').innerHTML = '<b style="font-size:1.1em">' + esc(it[0]) + '</b>' + campos.map(function (c) { return it[1][c[0]] ? '<br><b>' + c[1] + ':</b> ' + it[1][c[0]] : ''; }).join(''); });
}
function quizAbajo(root, items, t) { var q = document.createElement('div'); q.style.marginTop = '12px'; root.appendChild(q); quiz(q, items, t); }

function ordena(root, E, intro) {
  var d = document.createElement('div'); root.appendChild(d); var k, fallos;
  d.innerHTML = '<p class="muted">' + (intro || 'Pulsa los hechos del más antiguo al más reciente.') + '</p><div data-b></div><div class="out" data-out></div>' + btn('Barajar de nuevo', 'data-r');
  function start() { k = 0; fallos = 0; var orden = E.map(function (x, i) { return i; }).sort(function () { return Math.random() - .5; });
    $(d, '[data-b]').innerHTML = orden.map(function (i) { return btn(esc(E[i][0]), 'data-i="' + i + '"'); }).join('');
    $(d, '[data-out]').innerHTML = 'Empieza por el primero.';
    $$(d, '[data-i]').forEach(function (b) { b.addEventListener('click', function () { var i = +b.getAttribute('data-i');
      if (i === k) { b.disabled = true; b.innerHTML = (k + 1) + '. ' + esc(E[i][0]) + ' <span class="muted">(' + E[i][1] + ')</span>'; b.style.borderColor = CSS.c6; k++;
        $(d, '[data-out]').innerHTML = (k === E.length ? '✓ <b>¡Completo!</b> Errores: ' + fallos + '. ' : '✓ ') + (E[i][2] || ''); }
      else { fallos++; $(d, '[data-out]').innerHTML = '✗ «' + esc(E[i][0]) + '» todavía no toca. Piensa cuál va antes.'; } }); }); }
  $(d, '[data-r]').addEventListener('click', start); start();
}


/* 1 · ¿flota o se hunde? */
S.flota = function (root) {
  var O = [['corcho', 1, 'El corcho es muy ligero para su tamaño.'], ['piedra', 0, 'La piedra es pesada para su tamaño.'], ['manzana', 1, 'Tiene aire dentro: flota.'], ['llave de metal', 0, 'El metal macizo se hunde.'], ['hoja de árbol', 1, 'Es fina y ligera.'], ['canica de cristal', 0, 'Es pequeña pero pesada.'], ['pelota de plástico', 1, 'Está llena de aire.'], ['moneda', 0, 'El metal se hunde.']];
  root.innerHTML += '<div class="ctl">' + sel('o', 'Objeto', O.map(function (x) { return x[0]; })) + sel('p', 'Yo creo que…', ['flota', 'se hunde']) + btn('🔬 ¡Probar!', 'data-go') + '</div><div data-svg></div><div class="out" data-out>Elige un objeto, piensa qué pasará y pulsa «Probar».</div>';
  function draw(y, lab) { var s = '<rect x="20" y="40" width="220" height="130" rx="8" fill="' + CSS.c2 + '" opacity=".25"/><line x1="20" y1="70" x2="240" y2="70" stroke="' + CSS.c2 + '" stroke-width="2"/>';
    if (y != null) s += '<circle cx="130" cy="' + y + '" r="16" fill="' + CSS.c4 + '"/>' + T(130, y - 22, lab, CSS.fg, 13, 'middle', true);
    $(root, '[data-svg]').innerHTML = svgw(260, 180, s); }
  draw(null);
  $(root, '[data-go]').addEventListener('click', function () { var o = O[SV(root, 'o')], p = SV(root, 'p') === 0 ? 1 : 0;
    draw(o[1] ? 66 : 152, o[0]);
    $(root, '[data-out]').innerHTML = 'El ' + esc(o[0]) + ' <b>' + (o[1] ? 'flota' : 'se hunde') + '</b>. ' + o[2] + '<br>' + (p === o[1] ? '✓ ¡Tu predicción era correcta!' : '✗ Tu predicción no se cumplió. ¡Así aprenden los científicos!'); });
};

/* 2 · ser vivo o no */
S.vivo = function (root) {
  var A = ['ser vivo', 'no es un ser vivo'];
  function q(t, a, why) { return { q: '¿' + t + '?', o: A, a: a, why: why }; }
  quiz(root, [
    q('Un perro', 0, 'Nace, crece, come, se reproduce y muere.'),
    q('Una piedra', 1, 'No nace, no come, no crece.'),
    q('Un pino', 0, 'Las plantas también son seres vivos.'),
    q('Un coche', 1, 'Se mueve, pero porque tiene motor: no nace ni crece.'),
    q('Una seta', 0, 'Los hongos son seres vivos.'),
    q('El agua del mar', 1, 'No es un ser vivo, aunque en ella viven muchos.'),
    q('Una hormiga', 0, 'Es un animal pequeño, pero vivo.'),
    q('Un robot', 1, 'Es una máquina.')
  ], 'Pregunta');
};

/* 3 · animales */
S.animales = function (root) {
  quiz(root, [
    { q: '¿Qué animal es doméstico (vive con las personas)?', o: ['el gato', 'el lobo', 'el águila', 'el jabalí'], a: 0, why: 'Los animales domésticos viven con las personas.' },
    { q: '¿Cómo se desplaza el pez?', o: ['nada', 'vuela', 'repta', 'salta'], a: 0, why: 'Tiene aletas.' },
    { q: '¿Qué come la vaca?', o: ['hierba', 'carne', 'peces', 'insectos'], a: 0, why: 'Es herbívora.' },
    { q: '¿Qué animal nace de un huevo?', o: ['la gallina', 'el perro', 'el caballo', 'la vaca'], a: 0, why: 'Las aves nacen de huevos: son ovíparas.' },
    { q: '¿Qué tiene el cuerpo cubierto de plumas?', o: ['el pájaro', 'el pez', 'la serpiente', 'el conejo'], a: 0, why: 'Las aves tienen plumas.' },
    { q: '¿Cómo se desplaza la serpiente?', o: ['repta', 'vuela', 'nada solo', 'corre con patas'], a: 0, why: 'Se arrastra por el suelo.' },
    { q: '¿Qué animal salvaje vive en las sierras de Murcia?', o: ['el jabalí', 'el león', 'el pingüino', 'el oso polar'], a: 0, why: 'El jabalí vive en nuestros montes.' }
  ], 'Pregunta');
};

/* 4 · ¿qué necesita una planta? */
S.planta2 = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('a', 'Agua', ['sí', 'no']) + sel('l', 'Luz', ['sí', 'no']) + sel('t', 'Tierra', ['sí', 'no']) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var a = SV(root, 'a') === 0, l = SV(root, 'l') === 0, t = SV(root, 't') === 0, ok = a && l && t, h = ok ? 90 : 45;
    var verde = ok ? CSS.c6 : CSS.mu;
    var s = '<rect x="80" y="150" width="100" height="40" rx="6" fill="' + CSS.c4 + '" opacity=".55"/>' + (t ? '<rect x="84" y="150" width="92" height="10" fill="#7c4a21" opacity=".7"/>' : '');
    s += '<line x1="130" y1="150" x2="130" y2="' + (150 - h) + '" stroke="' + verde + '" stroke-width="5"/>';
    s += ok ? '<ellipse cx="110" cy="' + (150 - h * .6) + '" rx="18" ry="8" fill="' + verde + '"/><ellipse cx="150" cy="' + (150 - h * .75) + '" rx="18" ry="8" fill="' + verde + '"/><circle cx="130" cy="' + (150 - h - 8) + '" r="11" fill="' + CSS.c3 + '"/>' : '<path d="M130 ' + (150 - h) + ' q 20 5 25 25" stroke="' + verde + '" stroke-width="5" fill="none"/>';
    if (l) s += '<circle cx="225" cy="30" r="16" fill="#facc15"/>';
    if (a) s += T(40, 60, '💧', CSS.c2, 26);
    $(root, '[data-svg]').innerHTML = svgw(260, 195, s);
    var falta = []; if (!a) falta.push('agua'); if (!l) falta.push('luz'); if (!t) falta.push('tierra');
    $(root, '[data-out]').innerHTML = ok ? '✓ <b>¡La planta crece sana y da una flor!</b> Tiene agua, luz y tierra (y aire).' : '✗ La planta se pone mustia. Le falta: <b>' + falta.join(', ') + '</b>.'; });
};

/* 5 · sentidos */
S.sentidos = function (root) {
  quiz(root, [
    { q: 'Ves los colores del arcoíris con…', o: ['los ojos', 'la nariz', 'las orejas', 'la lengua'], a: 0, why: 'La vista.' },
    { q: 'Oyes una canción con…', o: ['los oídos', 'los ojos', 'la piel', 'la nariz'], a: 0, why: 'El oído.' },
    { q: 'Hueles el pan recién hecho con…', o: ['la nariz', 'la lengua', 'las manos', 'los ojos'], a: 0, why: 'El olfato.' },
    { q: 'Notas que el limón está ácido con…', o: ['la lengua', 'las orejas', 'los ojos', 'los pies'], a: 0, why: 'El gusto.' },
    { q: 'Notas que el agua está fría con…', o: ['la piel', 'la nariz', 'los ojos', 'las orejas'], a: 0, why: 'El tacto.' },
    { q: '¿Cuántos sentidos tenemos?', o: ['cinco', 'dos', 'diez', 'tres'], a: 0, why: 'Vista, oído, olfato, gusto y tacto.' },
    { q: 'Para cuidar los ojos…', o: ['no miro al sol directamente', 'leo a oscuras', 'me froto con las manos sucias', 'miro la pantalla muy de cerca'], a: 0, why: 'El sol puede dañar los ojos.' }
  ], 'Pregunta');
};

/* 6 · hábitos sanos */
S.sano = function (root) {
  quiz(root, [
    { q: '¿Qué desayuno es más sano?', o: ['leche, pan con tomate y fruta', 'bollos y refresco', 'solo galletas de chocolate', 'nada'], a: 0, why: 'Variado y con fruta.' },
    { q: 'Antes de comer…', o: ['me lavo las manos', 'juego con tierra', 'no hago nada', 'toco al perro'], a: 0, why: 'Así quitamos los microbios.' },
    { q: 'Después de comer…', o: ['me lavo los dientes', 'me acuesto en el suelo', 'como chucherías', 'corro mucho'], a: 0, why: 'Cuidamos los dientes.' },
    { q: 'La mejor bebida es…', o: ['el agua', 'el refresco', 'el zumo de bote', 'el batido con azúcar'], a: 0, why: 'El agua es la más sana.' },
    { q: 'Para crecer bien hay que dormir…', o: ['unas 10 horas', '2 horas', 'nada', 'solo la siesta'], a: 0, why: 'Los niños necesitan dormir mucho.' },
    { q: 'Las chucherías se comen…', o: ['muy de vez en cuando', 'todos los días', 'en cada comida', 'en el desayuno'], a: 0, why: 'Tienen mucho azúcar.' },
    { q: 'Hacer ejercicio cada día…', o: ['nos hace fuertes y alegres', 'es malo', 'cansa siempre', 'no sirve'], a: 0, why: 'Jugar y moverse es salud.' }
  ], 'Pregunta');
};

/* 7 · materiales */
S.materiales = function (root) {
  quiz(root, [
    { q: 'Una mesa de madera viene de…', o: ['los árboles', 'las rocas', 'el petróleo', 'los animales'], a: 0, why: 'La madera sale de los troncos.' },
    { q: 'Una botella transparente que se puede romper es de…', o: ['vidrio', 'madera', 'lana', 'papel'], a: 0, why: 'El vidrio es transparente y frágil.' },
    { q: 'Un jersey calentito es de…', o: ['lana', 'metal', 'vidrio', 'piedra'], a: 0, why: 'La lana viene de las ovejas.' },
    { q: 'Una cuchara que no se rompe y brilla es de…', o: ['metal', 'papel', 'lana', 'cartón'], a: 0, why: 'El metal es duro y resistente.' },
    { q: 'El hielo es agua…', o: ['sólida', 'líquida', 'en gas', 'caliente'], a: 0, why: 'Al enfriarse, el agua se congela.' },
    { q: 'Si calientas el hielo, se…', o: ['derrite', 'congela', 'rompe en piedras', 'vuelve madera'], a: 0, why: 'Pasa a agua líquida.' },
    { q: 'El envase de plástico va al contenedor…', o: ['amarillo', 'azul', 'verde', 'marrón'], a: 0, why: 'Amarillo: envases. Azul: papel. Verde: vidrio.' }
  ], 'Pregunta');
};

/* 8 · máquinas y seguridad */
S.maquinas2 = function (root) {
  quiz(root, [
    { q: '¿Qué máquina sirve para lavar la ropa?', o: ['la lavadora', 'la nevera', 'el horno', 'la tostadora'], a: 0, why: 'Lava la ropa.' },
    { q: '¿Qué máquina enfría la comida?', o: ['la nevera', 'el microondas', 'la plancha', 'el secador'], a: 0, why: 'La nevera conserva los alimentos fríos.' },
    { q: 'Unas tijeras son una máquina…', o: ['simple', 'eléctrica', 'de motor', 'digital'], a: 0, why: 'No necesitan electricidad.' },
    { q: '¿Qué hacemos con los enchufes?', o: ['no meter nada en ellos', 'meter los dedos', 'tocarlos mojados', 'jugar con ellos'], a: 0, why: 'La electricidad es peligrosa.' },
    { q: 'Para usar la tableta o internet…', o: ['pido ayuda a un adulto', 'hablo con desconocidos', 'doy mi dirección', 'lo uso toda la noche'], a: 0, why: 'Siempre con un adulto.' },
    { q: 'Una bicicleta funciona con…', o: ['la fuerza de mis piernas', 'gasolina', 'pilas', 'enchufe'], a: 0, why: 'Pedaleas tú.' },
    { q: 'Un imán atrae…', o: ['un clip de metal', 'un lápiz de madera', 'una goma', 'un papel'], a: 0, why: 'Atrae el hierro.' }
  ], 'Pregunta');
};

/* 10 · cielo y tiempo */
S.cielo = function (root) {
  var Tm = [['☀️', 'soleado', 'gorra, agua y crema solar'], ['☁️', 'nublado', 'una chaqueta ligera'], ['🌧️', 'lluvioso', 'chubasquero, botas y paraguas'], ['💨', 'ventoso', 'cortavientos'], ['❄️', 'frío o nieve', 'abrigo, gorro, bufanda y guantes']];
  root.innerHTML += '<div class="ctl">' + sel('t', '¿Qué tiempo hace?', Tm.map(function (x) { return x[1]; })) + '</div><div class="out" data-out></div>';
  wire(root, function () { var t = Tm[SV(root, 't')]; $(root, '[data-out]').innerHTML = '<div style="font-size:3em">' + t[0] + '</div>Hoy está <b>' + t[1] + '</b>. Me pongo: <b>' + t[2] + '</b>.'; });
  var q = document.createElement('div'); q.style.marginTop = '12px'; root.appendChild(q);
  quiz(q, [
    { q: 'Cuando es de día, vemos…', o: ['el sol', 'muchas estrellas', 'la luna siempre', 'nada'], a: 0, why: 'El sol nos da luz y calor.' },
    { q: 'Por la noche vemos…', o: ['la luna y las estrellas', 'el sol', 'el arcoíris', 'nada nunca'], a: 0, why: 'Si no hay nubes.' },
    { q: 'La Tierra es…', o: ['redonda', 'plana', 'cuadrada', 'triangular'], a: 0, why: 'Es como una pelota.' }
  ], 'Pregunta');
};

/* 11 · semáforo */
S.semaforo = function (root) {
  var L = [['rojo', '#dc2626', '¡Para! No se cruza.'], ['ámbar', '#f59e0b', 'Los coches van a parar: espera.'], ['verde', '#16a34a', 'Puedes cruzar mirando a los dos lados.']];
  root.innerHTML += '<div class="ctl">' + sel('l', 'Luz para los coches', L.map(function (x) { return x[0]; })) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var i = SV(root, 'l'), s = '<rect x="30" y="10" width="60" height="170" rx="12" fill="#333"/>';
    L.forEach(function (l, k) { s += '<circle cx="60" cy="' + (40 + k * 55) + '" r="20" fill="' + l[1] + '" opacity="' + (k === i ? 1 : .2) + '"/>'; });
    var peat = i === 0 ? 2 : 0;
    s += '<rect x="150" y="40" width="50" height="110" rx="10" fill="#333"/><circle cx="175" cy="70" r="16" fill="#dc2626" opacity="' + (peat === 0 ? 1 : .2) + '"/><circle cx="175" cy="120" r="16" fill="#16a34a" opacity="' + (peat === 2 ? 1 : .2) + '"/>';
    s += T(60, 198, 'coches', CSS.mu, 12) + T(175, 168, 'peatones', CSS.mu, 12);
    $(root, '[data-svg]').innerHTML = svgw(240, 205, s);
    $(root, '[data-out]').innerHTML = 'Coches en <b>' + L[i][0] + '</b>: ' + L[i][2] + '<br>Peatones: <b>' + (peat === 2 ? 'verde: cruzo por el paso de cebra, mirando y de la mano de un adulto.' : 'rojo: espero en la acera.') + '</b>'; });
};

/* 12 · antes y ahora */
S.tiempo = function (root) {
  ordena(root, [['bebé', '0 años', 'Tomamos leche y dormimos mucho.'], ['niño o niña', '7 años', 'Vamos al cole y aprendemos.'], ['joven', '15 años', 'Estudiamos en el instituto.'], ['persona adulta', '35 años', 'Trabajamos y cuidamos a la familia.'], ['persona mayor', '75 años', 'Los abuelos saben muchas historias.']], 'Ordena las etapas de la vida, de la primera a la última.');
  var q = document.createElement('div'); q.style.marginTop = '12px'; root.appendChild(q);
  quiz(q, [
    { q: 'Antes, para escribir cartas se usaba…', o: ['papel y sobre', 'el móvil', 'la tableta', 'el ordenador'], a: 0, why: 'Ahora usamos también mensajes.' },
    { q: 'Antes, la ropa se lavaba…', o: ['a mano', 'con lavadora siempre', 'con robots', 'no se lavaba'], a: 0, why: 'La lavadora llegó después.' },
    { q: '¿Quién te puede contar cómo era tu pueblo antes?', o: ['tus abuelos', 'un bebé', 'un perro', 'nadie'], a: 0, why: 'Ellos lo vivieron.' }
  ], 'Pregunta');
};

/* 9 · robot */
S.robot = function (root) {
  var Nn = 6, rocas = { '2,1': 1, '2,2': 1, '4,3': 1, '1,4': 1, '3,4': 1 }, meta = [5, 5], prog = [];
  root.innerHTML += '<div data-svg></div><div class="ctl">' + btn('⬆ avanza', 'data-c="F"') + btn('⟲ gira izq.', 'data-c="L"') + btn('⟳ gira der.', 'data-c="R"') + btn('Borrar último', 'data-b') + btn('▶ Ejecutar', 'data-go') + btn('Reiniciar', 'data-r') + '</div><div data-p class="muted"></div><div class="out" data-out></div>';
  var DX = [1, 0, -1, 0], DY = [0, 1, 0, -1], NOM = { F: 'avanza', L: 'gira izquierda', R: 'gira derecha' };
  function draw(st, path) { var u = 40, s = '';
    for (var x = 0; x < Nn; x++) for (var y = 0; y < Nn; y++) { var r = rocas[x + ',' + y]; s += '<rect x="' + (10 + x * u) + '" y="' + (10 + y * u) + '" width="' + (u - 2) + '" height="' + (u - 2) + '" rx="4" fill="' + (r ? CSS.mu : 'var(--line)') + '" opacity="' + (r ? .6 : .35) + '"/>'; }
    (path || []).forEach(function (p) { s += '<circle cx="' + (29 + p[0] * u) + '" cy="' + (29 + p[1] * u) + '" r="4" fill="' + CSS.ac + '"/>'; });
    s += T(29 + meta[0] * u, 36 + meta[1] * u, '★', CSS.c4, 22, 'middle', true);
    var ang = [90, 180, 270, 0][st[2]]; s += '<g transform="translate(' + (29 + st[0] * u) + ',' + (29 + st[1] * u) + ') rotate(' + ang + ')"><polygon points="0,-13 11,10 -11,10" fill="' + CSS.ac + '"/></g>';
    $(root, '[data-svg]').innerHTML = svgw(10 + Nn * 40 + 10, 10 + Nn * 40 + 10, s); }
  function lista() { $(root, '[data-p]').innerHTML = prog.length ? 'Programa: ' + prog.map(function (c, i) { return (i + 1) + '. ' + NOM[c]; }).join(' · ') : 'Programa vacío: añade órdenes. El robot empieza arriba a la izquierda mirando a la derecha.'; }
  function run() { var st = [0, 0, 0], path = [[0, 0]], i;
    for (i = 0; i < prog.length; i++) { var c = prog[i];
      if (c === 'L') st[2] = (st[2] + 3) % 4; else if (c === 'R') st[2] = (st[2] + 1) % 4;
      else { var nx = st[0] + DX[st[2]], ny = st[1] + DY[st[2]];
        if (nx < 0 || ny < 0 || nx >= Nn || ny >= Nn) { draw(st, path); return $(root, '[data-out]').innerHTML = '✗ En el paso ' + (i + 1) + ' el robot se sale del tablero. ¡Depura tu programa!'; }
        if (rocas[nx + ',' + ny]) { draw(st, path); return $(root, '[data-out]').innerHTML = '✗ En el paso ' + (i + 1) + ' el robot choca con una roca. ¡Depura tu programa!'; }
        st[0] = nx; st[1] = ny; path.push([nx, ny]); } }
    draw(st, path);
    $(root, '[data-out]').innerHTML = st[0] === meta[0] && st[1] === meta[1] ? '✓ <b>¡Llegaste a la estrella en ' + prog.length + ' órdenes!</b> ¿Puedes hacerlo con menos? Busca órdenes que se repitan: serían un bucle.' : 'El robot se ha parado en (' + st[0] + ', ' + st[1] + '). Aún no está en la estrella.'; }
  $$(root, '[data-c]').forEach(function (b) { b.addEventListener('click', function () { if (prog.length < 30) prog.push(b.getAttribute('data-c')); lista(); }); });
  $(root, '[data-b]').addEventListener('click', function () { prog.pop(); lista(); });
  $(root, '[data-go]').addEventListener('click', run);
  $(root, '[data-r]').addEventListener('click', function () { prog = []; lista(); draw([0, 0, 0]); $(root, '[data-out]').innerHTML = ''; });
  lista(); draw([0, 0, 0]);
};
})();
