/* Simuladores propios de Educación Plástica, Visual y Audiovisual (1.º ESO). Se registran en window.AE_SIMS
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


/* 1 · composición y regla de los tercios */
S.tercios = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('x', 'posición horizontal del motivo (%)', 5, 95, 1, 50) + slider('y', 'posición vertical (%)', 5, 95, 1, 50) + slider('t', 'tamaño del motivo', 10, 80, 1, 30) +
    '<label><input type="checkbox" data-k="g" checked> ver cuadrícula de tercios</label></div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var x = V(root, 'x'), y = V(root, 'y'), t = V(root, 't'), g = $(root, '[data-k="g"]').checked, W = 360, Hh = 240;
    O(root, 'x', x + ' %'); O(root, 'y', y + ' %'); O(root, 't', t);
    var s = '<rect width="' + W + '" height="' + Hh + '" fill="#e0f2fe"/><rect y="' + (Hh * .62) + '" width="' + W + '" height="' + (Hh * .38) + '" fill="#fde68a"/>';
    if (g) [1, 2].forEach(function (k) { s += '<line x1="' + (W * k / 3) + '" y1="0" x2="' + (W * k / 3) + '" y2="' + Hh + '" stroke="' + CSS.c4 + '" stroke-dasharray="5 4"/><line x1="0" y1="' + (Hh * k / 3) + '" x2="' + W + '" y2="' + (Hh * k / 3) + '" stroke="' + CSS.c4 + '" stroke-dasharray="5 4"/>'; });
    s += '<circle cx="' + (W * x / 100) + '" cy="' + (Hh * y / 100) + '" r="' + t + '" fill="' + CSS.ac + '" fill-opacity=".85"/>';
    $(root, '[data-svg]').innerHTML = svgw(W, Hh, s);
    var dx = Math.min(Math.abs(x - 33.3), Math.abs(x - 66.7)), dy = Math.min(Math.abs(y - 33.3), Math.abs(y - 66.7)), centro = Math.abs(x - 50) < 6 && Math.abs(y - 50) < 6;
    var msg = dx < 5 && dy < 5 ? '<b>Punto fuerte</b>: el motivo está en un cruce de tercios. La composición resulta dinámica y equilibrada.' :
      centro ? '<b>Composición centrada</b>: transmite estabilidad y calma, pero puede resultar estática.' :
      (x < 12 || x > 88 || y < 12 || y > 88) ? '<b>Motivo en el borde</b>: crea tensión, como si fuera a salir del cuadro. Úsalo con intención.' : 'Composición libre: prueba a llevar el motivo a uno de los cuatro puntos fuertes.';
    $(root, '[data-out]').innerHTML = msg + '<br>Peso visual: ' + (t > 55 ? 'muy grande, domina la imagen' : t > 30 ? 'importante' : 'pequeño, deja mucho espacio alrededor (aire)') + '.<br><span class="muted">El horizonte también funciona mejor en un tercio que en el centro.</span>'; });
};

/* 2 · color luz (RGB) */
S.rgb = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('r', 'rojo (R)', 0, 255, 1, 230) + slider('g', 'verde (G)', 0, 255, 1, 120) + slider('b', 'azul (B)', 0, 255, 1, 40) + '</div><div data-svg></div><div class="out" data-out></div>';
  function hx(v) { return ('0' + v.toString(16)).slice(-2).toUpperCase(); }
  wire(root, function () { var r = V(root, 'r'), g = V(root, 'g'), b = V(root, 'b'); O(root, 'r', r); O(root, 'g', g); O(root, 'b', b);
    var c = 'rgb(' + r + ',' + g + ',' + b + ')', k = 'rgb(' + (255 - r) + ',' + (255 - g) + ',' + (255 - b) + ')';
    var mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 510, sat = mx === mn ? 0 : (mx - mn) / (255 - Math.abs(mx + mn - 255)), h = 0;
    if (mx !== mn) { if (mx === r) h = 60 * (((g - b) / (mx - mn)) % 6); else if (mx === g) h = 60 * ((b - r) / (mx - mn) + 2); else h = 60 * ((r - g) / (mx - mn) + 4); } if (h < 0) h += 360;
    var s = '<rect x="10" y="10" width="160" height="120" rx="8" fill="' + c + '"/><rect x="190" y="10" width="160" height="120" rx="8" fill="' + k + '"/>' + T(90, 150, 'tu color', CSS.fg, 12) + T(270, 150, 'complementario', CSS.fg, 12);
    $(root, '[data-svg]').innerHTML = svgw(360, 158, s);
    $(root, '[data-out]').innerHTML = 'Código: <b>#' + hx(r) + hx(g) + hx(b) + '</b> · rgb(' + r + ', ' + g + ', ' + b + ')<br>Tono ≈ <b>' + E(h, 0) + '°</b> · saturación ≈ <b>' + E(sat * 100, 0) + ' %</b> · luminosidad ≈ <b>' + E(l * 100, 0) + ' %</b>' +
      '<br>Complementario (opuesto en el círculo): #' + hx(255 - r) + hx(255 - g) + hx(255 - b) +
      '<br><span class="muted">Síntesis aditiva: en una pantalla, R + G + B al máximo dan blanco. Con pigmentos (síntesis sustractiva, CMY) la mezcla tiende al negro.</span>'; });
};

/* 3 · técnicas gráfico-plásticas */
S.tecnicas = function (root) {
  quiz(root, [
    { q: 'Técnica al agua, transparente: los blancos se consiguen dejando el papel sin pintar.', o: ['acuarela', 'témpera', 'óleo', 'pastel'], a: 0, why: 'La acuarela no cubre: se trabaja de claro a oscuro.' },
    { q: 'Pintura al agua opaca y cubriente, muy usada en el colegio.', o: ['témpera (gouache)', 'acuarela', 'tinta china', 'carboncillo'], a: 0, why: 'Cubre lo que hay debajo.' },
    { q: 'Pigmento con aceite; seca lentamente y permite corregir durante días.', o: ['óleo', 'acrílico', 'acuarela', 'cera'], a: 0, why: 'Técnica de los grandes maestros desde el siglo XV.' },
    { q: 'Pintura con resina sintética; seca rápido y resiste al agua una vez seca.', o: ['acrílico', 'óleo', 'témpera', 'pastel'], a: 0, why: 'Muy versátil, se diluye con agua.' },
    { q: 'Barras de pigmento casi puro que se difuminan con los dedos; técnica seca.', o: ['pastel', 'acuarela', 'óleo', 'linograbado'], a: 0, why: 'Hay pastel blando y pastel al óleo.' },
    { q: 'Rama de sauce carbonizada para bocetos rápidos y manchas de sombra.', o: ['carboncillo', 'grafito', 'sanguina', 'rotulador'], a: 0, why: 'Se fija con fijador para que no se borre.' },
    { q: 'Pegar papeles, telas o fotografías sobre un soporte para componer una imagen.', o: ['collage', 'grabado', 'esgrafiado', 'frottage'], a: 0, why: 'Lo popularizaron los cubistas.' },
    { q: 'Frotar un lápiz sobre un papel colocado encima de una superficie con relieve.', o: ['frottage', 'collage', 'estarcido', 'puntillismo'], a: 0, why: 'Recoge la textura de la superficie.' }
  ], 'Técnica');
};

/* 4 · estampación */
S.estampacion = function (root) {
  explorador(root, 'Técnica', [
    ['Monotipo', { c: 'Se pinta sobre una plancha lisa y se presiona el papel encima', n: 'Una sola copia', m: 'Plancha de metacrilato, tinta o témpera', d: 'Ideal para empezar: cada estampa es única.' }],
    ['Linograbado', { c: 'Se talla con gubias una plancha de linóleo; lo que queda en relieve recibe la tinta', n: 'Muchas copias', m: 'Linóleo, gubias, rodillo, tinta', d: 'Grabado en relieve, como la xilografía en madera. Cuidado: la gubia se usa siempre alejándola del cuerpo.' }],
    ['Xilografía', { c: 'Se talla una tabla de madera; se entinta el relieve', n: 'Muchas copias', m: 'Madera, gubias', d: 'La técnica de estampación más antigua; muy usada en Japón (ukiyo-e).' }],
    ['Grabado calcográfico', { c: 'Se hacen surcos en una plancha de metal; la tinta queda dentro de los surcos', n: 'Muchas copias numeradas', m: 'Cobre o zinc, punta seca, prensa', d: 'Grabado en hueco: aguafuerte, punta seca. Goya lo usó en sus series de grabados.' }],
    ['Serigrafía', { c: 'La tinta pasa a través de una malla fina con zonas tapadas', n: 'Muchas copias', m: 'Bastidor con malla, racleta', d: 'Se usa para camisetas y carteles; el pop art la llevó a los museos.' }],
    ['Estarcido (plantilla)', { c: 'Se aplica color sobre una plantilla recortada', n: 'Muchas copias', m: 'Cartulina o acetato, esponja o pulverizador', d: 'Base de muchas obras de arte urbano.' }]
  ], [['c', 'Cómo se hace'], ['n', 'Copias'], ['m', 'Materiales'], ['d', 'Dato']]);
};

/* 8 · exposición fotográfica */
var DIAF = [1.8, 2.8, 4, 5.6, 8, 11, 16], VEL = [1 / 1000, 1 / 500, 1 / 250, 1 / 125, 1 / 60, 1 / 30, 1 / 15, 1 / 8], ISOS = [100, 200, 400, 800, 1600, 3200];
S.exposicion = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('f', 'Diafragma (f/)', DIAF.map(function (d) { return 'f/' + E(d, d < 10 && d % 1 ? 1 : 0); }), 4) + sel('v', 'Velocidad (s)', VEL.map(function (v) { return '1/' + Math.round(1 / v); }), 1) + sel('i', 'ISO', ISOS.map(String), 0) +
    sel('e', 'Escena', ['Playa al sol (Calblanque)', 'Día nublado', 'Interior del aula', 'Atardecer']) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var f = DIAF[SV(root, 'f')], v = VEL[SV(root, 'v')], iso = ISOS[SV(root, 'i')], esc = SV(root, 'e');
    var EVesc = [15, 12, 7, 9][esc], EV = Math.log2(f * f / v) - Math.log2(iso / 100), dif = EVesc - EV;
    var br = Math.max(0, Math.min(255, 128 + dif * 45)), blur = SV(root, 'v') >= 5 ? 3 : 0, prof = f >= 8;
    var s = '<defs><filter id="bl"><feGaussianBlur stdDeviation="' + blur + '"/></filter><filter id="bk"><feGaussianBlur stdDeviation="' + (prof ? 0 : 3) + '"/></filter></defs>' +
      '<rect width="320" height="200" fill="rgb(' + br + ',' + br + ',' + Math.min(255, br + 20) + ')"/><g filter="url(#bk)"><rect x="200" y="40" width="80" height="120" fill="rgb(' + (br * .5) + ',' + (br * .7) + ',' + (br * .5) + ')"/></g>' +
      '<g filter="url(#bl)"><circle cx="110" cy="110" r="45" fill="rgb(' + br + ',' + (br * .4) + ',' + (br * .3) + ')"/></g>';
    for (var k = 0; k < Math.min(60, iso / 50); k++) s += '<circle cx="' + (Math.sin(k * 12.9) * 160 + 160) + '" cy="' + (Math.cos(k * 7.3) * 100 + 100) + '" r="1.3" fill="#fff" opacity=".5"/>';
    $(root, '[data-svg]').innerHTML = svgw(320, 200, s);
    var res = Math.abs(dif) < .7 ? '<b style="color:' + CSS.c6 + '">Exposición correcta</b>' : dif > 0 ? '<b style="color:' + CSS.c4 + '">Sobreexpuesta</b>: entra demasiada luz (cierra el diafragma, acelera o baja el ISO)' : '<b style="color:' + CSS.c4 + '">Subexpuesta</b>: falta luz (abre el diafragma, ralentiza o sube el ISO)';
    $(root, '[data-out]').innerHTML = res + '<br>Diafragma f/' + E(f, f % 1 ? 1 : 0) + ': ' + (prof ? 'mucha profundidad de campo (fondo nítido)' : 'poca profundidad de campo (fondo desenfocado)') +
      ' · velocidad 1/' + Math.round(1 / v) + ': ' + (blur ? 'riesgo de imagen movida, usa trípode' : 'congela el movimiento') + ' · ISO ' + iso + ': ' + (iso >= 1600 ? 'mucho ruido (granos)' : 'poco ruido') +
      '<br><span class="muted">Modelo simplificado del triángulo de exposición.</span>'; });
};

/* 9 · resolución e imagen digital */
S.resolucion = function (root) {
  root.innerHTML += '<div class="ctl">' + inp('w', 'ancho (píxeles)', 4000) + inp('h', 'alto (píxeles)', 3000) + sel('p', 'Uso', ['Pantalla (72-96 ppp)', 'Impresión doméstica (150 ppp)', 'Impresión de calidad (300 ppp)']) + '</div><div class="out" data-out></div>';
  wire(root, function () { var w = num(root, 'w'), h = num(root, 'h'), p = [96, 150, 300][SV(root, 'p')];
    var mp = w * h / 1e6, cw = w / p * 2.54, ch = h / p * 2.54, mb = w * h * 3 / 1e6;
    $(root, '[data-out]').innerHTML = 'Resolución: <b>' + E(mp, 1) + ' megapíxeles</b> · proporción ' + E(w / h, 2) + ' (' + (Math.abs(w / h - 4 / 3) < .02 ? '4:3' : Math.abs(w / h - 16 / 9) < .02 ? '16:9' : Math.abs(w / h - 3 / 2) < .02 ? '3:2' : Math.abs(w / h - 1) < .02 ? '1:1' : 'otra') + ')' +
      '<br>A ' + p + ' ppp se imprime a <b>' + E(cw, 1) + ' × ' + E(ch, 1) + ' cm</b>' + (p === 300 ? (cw >= 29.7 || ch >= 29.7 ? ' (llega a un A4 o más)' : ' (más pequeña que un A4)') : '') +
      '<br>Sin comprimir (24 bits por píxel): <b>' + E(mb, 1) + ' MB</b>; en JPG ocuparía unas diez veces menos (con pérdida); en PNG, sin pérdida.' +
      '<br><span class="muted">Si amplías un mapa de bits aparecen los píxeles; una imagen vectorial (SVG) se amplía sin perder calidad.</span>'; });
};

/* 10 · planos y lenguaje audiovisual */
S.planos = function (root) {
  quiz(root, [
    { q: 'Muestra un paisaje amplio en el que la persona apenas se ve: sitúa la acción.', o: ['gran plano general', 'primer plano', 'plano detalle', 'plano medio'], a: 0, why: 'Plano descriptivo de ambiente.' },
    { q: 'Encuadra a la persona de cintura para arriba: ideal para conversaciones.', o: ['plano medio', 'plano general', 'plano detalle', 'gran plano general'], a: 0, why: 'Equilibra gesto y entorno.' },
    { q: 'Solo el rostro: transmite emociones.', o: ['primer plano', 'plano americano', 'plano general', 'plano entero'], a: 0, why: 'El espectador se acerca al personaje.' },
    { q: 'Una mano que gira una llave ocupa toda la pantalla.', o: ['plano detalle', 'plano medio', 'plano general', 'contrapicado'], a: 0, why: 'Destaca un objeto o gesto clave.' },
    { q: 'La cámara mira desde abajo: el personaje parece poderoso.', o: ['contrapicado', 'picado', 'cenital', 'normal'], a: 0, why: 'Engrandece.' },
    { q: 'La cámara mira desde arriba: el personaje parece pequeño o vulnerable.', o: ['picado', 'contrapicado', 'nadir', 'travelling'], a: 0, why: 'Empequeñece.' },
    { q: 'La cámara se desplaza físicamente siguiendo al personaje.', o: ['travelling', 'panorámica', 'zoom', 'plano fijo'], a: 0, why: 'La panorámica gira sobre su eje sin desplazarse.' },
    { q: 'Dibujos con los planos de cada escena antes de rodar.', o: ['guion gráfico (storyboard)', 'montaje', 'sinopsis', 'claqueta'], a: 0, why: 'Planifica el rodaje.' }
  ], 'Plano');
};

/* 11 · animación */
S.animacion = function (root) { var timer = null, fr = 0;
  root.innerHTML += '<div class="ctl">' + slider('f', 'fotogramas por segundo', 2, 30, 1, 12) + slider('n', 'dibujos distintos del ciclo', 4, 16, 1, 8) + slider('s', 'duración del corto (s)', 5, 120, 5, 30) + btn('▶ Animar / ■ parar', 'data-play') + '</div><div data-svg></div><div class="out" data-out></div>';
  function frame(k, n) { var t = k / n, y = 150 - 120 * Math.abs(Math.sin(Math.PI * t)), sq = y > 140 ? 1.25 : 1;
    return '<line x1="20" y1="172" x2="300" y2="172" stroke="' + CSS.mu + '"/><ellipse cx="160" cy="' + (y + 20 * (1 - 1 / sq)) + '" rx="' + (20 * sq) + '" ry="' + (20 / sq) + '" fill="' + CSS.ac + '"/>' + T(300, 20, (k + 1) + '/' + n, CSS.mu, 11, 'end'); }
  function info() { var f = V(root, 'f'), n = V(root, 'n'), s = V(root, 's'); O(root, 'f', f); O(root, 'n', n); O(root, 's', s + ' s');
    $(root, '[data-out]').innerHTML = 'Fotogramas necesarios: ' + f + ' × ' + s + ' = <b>' + E(f * s, 0) + '</b>' + (f >= 24 ? ' (como el cine)' : f >= 12 ? ' (habitual en animación: cada dibujo se muestra dos veces a 24 fps)' : ' (movimiento a saltos)') +
      '<br>Un rebote completo dura <b>' + E(n / f, 2) + ' s</b>. Fíjate en cómo la pelota se aplasta al tocar el suelo: es el principio de «estirar y encoger».'; if (!timer) $(root, '[data-svg]').innerHTML = svgw(320, 180, frame(0, n)); }
  wire(root, info);
  $(root, '[data-play]').addEventListener('click', function () { if (timer) { clearInterval(timer); timer = null; return; } fr = 0;
    timer = setInterval(function () { var n = V(root, 'n'); $(root, '[data-svg]').innerHTML = svgw(320, 180, frame(fr % n, n)); fr++; }, 1000 / V(root, 'f')); });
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
