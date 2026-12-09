/* Simuladores propios de Educación Artística (5.º de Primaria). El sonido se genera en el navegador con Web Audio. Se registran en window.AE_SIMS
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
function ok(b) { return b ? '<b style="color:var(--c6)">✓</b>' : '<b style="color:var(--c4)">✗</b>'; }

/* ---------- audio ---------- */
var AC = null;
function ctx() { if (!AC) { var K = window.AudioContext || window.webkitAudioContext; if (!K) return null; AC = new K(); } if (AC.state === 'suspended') AC.resume(); return AC; }
function tono(f, t0, dur, tipo, vol) { var c = ctx(); if (!c) return; var o = c.createOscillator(), g = c.createGain(); o.type = tipo || 'triangle'; o.frequency.value = f;
  var t = c.currentTime + (t0 || 0); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol || .2, t + .01); g.gain.exponentialRampToValueAtTime(.001, t + dur);
  o.connect(g); g.connect(c.destination); o.start(t); o.stop(t + dur + .02); }
function ruido(t0, dur, vol, hp) { var c = ctx(); if (!c) return; var n = c.sampleRate * dur, b = c.createBuffer(1, n, c.sampleRate), d = b.getChannelData(0);
  for (var i = 0; i < n; i++) d[i] = Math.random() * 2 - 1; var s = c.createBufferSource(), g = c.createGain(), f = c.createBiquadFilter(); f.type = 'highpass'; f.frequency.value = hp || 1000;
  var t = c.currentTime + t0; g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(.001, t + dur); s.buffer = b; s.connect(f); f.connect(g); g.connect(c.destination); s.start(t); }
function bombo(t0) { var c = ctx(); if (!c) return; var o = c.createOscillator(), g = c.createGain(), t = c.currentTime + t0; o.frequency.setValueAtTime(140, t); o.frequency.exponentialRampToValueAtTime(45, t + .15);
  g.gain.setValueAtTime(.6, t); g.gain.exponentialRampToValueAtTime(.001, t + .3); o.connect(g); g.connect(c.destination); o.start(t); o.stop(t + .32); }
var NOM = ['Do', 'Do♯', 'Re', 'Re♯', 'Mi', 'Fa', 'Fa♯', 'Sol', 'Sol♯', 'La', 'La♯', 'Si'];
function frec(m) { return 440 * Math.pow(2, (m - 69) / 12); }
var NOAUDIO = '<span class="muted">Pulsa ▶ para oír (sube el volumen).</span>';
/* 2 · composición */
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
/* 4 · técnicas */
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
/* 5 · planos */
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
/* 6 · animación */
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
/* 9 · compás y tempo */
/* 1 · compás y tempo */
var COMP = [['2/4', 2, 1], ['3/4', 3, 1], ['4/4', 4, 1], ['6/8', 2, 1.5]];
S.ritmo = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('c', 'Compás', COMP.map(function (c) { return c[0]; }), 2) + slider('b', 'tempo (pulsos por minuto)', 40, 200, 1, 90) + btn('▶ Metrónomo (2 compases)', 'data-play') + '</div><div data-svg></div><div class="out" data-out></div>';
  function calc() { var c = COMP[SV(root, 'c')], b = V(root, 'b'); O(root, 'b', b + ' ppm'); var p = 60 / b, g = '';
    for (var i = 0; i < c[1]; i++) { var x = 30 + i * 90, fuerte = i === 0; g += '<circle cx="' + x + '" cy="40" r="' + (fuerte ? 22 : 14) + '" fill="' + (fuerte ? CSS.ac : CSS.c2) + '" fill-opacity=".7"/>' + T(x, 80, fuerte ? 'fuerte' : (c[1] === 4 && i === 2 ? 'semifuerte' : 'débil'), CSS.mu, 11); }
    $(root, '[data-svg]').innerHTML = svgw(30 + c[1] * 90, 90, g);
    var tempo = b < 60 ? 'Lento (largo, adagio)' : b < 76 ? 'Adagio–andante' : b < 108 ? 'Andante–moderato' : b < 140 ? 'Allegro' : 'Presto';
    $(root, '[data-out]').innerHTML = 'Compás <b>' + c[0] + '</b>: ' + c[1] + ' pulsos' + (c[0] === '6/8' ? ' (cada uno = negra con puntillo, se divide en 3 corcheas: compás compuesto)' : ' (cada uno = negra, se divide en 2: compás simple)') +
      '<br>Un pulso dura <b>' + E(p, 2) + ' s</b> · un compás, <b>' + E(p * c[1], 2) + ' s</b> · indicación aproximada: <b>' + tempo + '</b>' +
      '<br>Negra = ' + E(c[2] === 1 ? p : p / 1.5, 2) + ' s · corchea = ' + E((c[2] === 1 ? p : p / 1.5) / 2, 2) + ' s · blanca = ' + E((c[2] === 1 ? p : p / 1.5) * 2, 2) + ' s<br>' + NOAUDIO; }
  wire(root, calc);
  $(root, '[data-play]').addEventListener('click', function () { var c = COMP[SV(root, 'c')], p = 60 / V(root, 'b');
    for (var k = 0; k < 2 * c[1]; k++) tono(k % c[1] === 0 ? 1320 : 880, k * p, .08, 'square', k % c[1] === 0 ? .2 : .1); });
};
/* 11 · folclore */
S.folclore = function (root) {
  explorador(root, 'Tradición', [
    ['Auroros', { q: 'Hermandades que cantan salves y despertadores, sin instrumentos o con campana', d: 'Huerta de Murcia, Campo de Cartagena y otras comarcas', m: 'Canto a varias voces, solista y coro que responde', v: 'Música de tradición oral religiosa; algunas hermandades tienen siglos de historia.' }],
    ['Cuadrillas', { q: 'Grupos con guitarras, laúdes, bandurrias, violín, platillos y castañuelas', d: 'Noroeste, Altiplano y otras zonas; Fiesta de las Cuadrillas de Barranda (Caravaca)', m: 'Parrandas, malagueñas, jotas y aguilandos de Navidad', v: 'Recorren los pueblos en fiestas y Navidad.' }],
    ['Parranda', { q: 'Baile suelto en compás ternario', d: 'Toda la Región', m: 'Copla de cuatro versos con estribillo instrumental', v: 'Una de las formas más características del folclore murciano.' }],
    ['Cantes de las minas', { q: 'Cantes flamencos de la sierra minera', d: 'La Unión y Cartagena', m: 'Taranta, cartagenera, minera; ritmo libre', v: 'Su festival internacional en La Unión es uno de los más importantes del flamenco.' }],
    ['Bando de la Huerta', { q: 'Desfile de las Fiestas de Primavera con trajes huertanos', d: 'Murcia', m: 'Grupos de coros y danzas, jotas y parrandas', v: 'Fiesta de interés turístico; el traje huertano y la música se transmiten en peñas y grupos.' }]
  ], [['q', 'Qué es'], ['d', 'Dónde'], ['m', 'Música'], ['v', 'Para saber más']]);
};
/* 8 · pentagrama */
var WN = [['Do', 60, -2], ['Re', 62, -1], ['Mi', 64, 0], ['Fa', 65, 1], ['Sol', 67, 2], ['La', 69, 3], ['Si', 71, 4], ['Do', 72, 5], ['Re', 74, 6], ['Mi', 76, 7], ['Fa', 77, 8], ['Sol', 79, 9]];
function staff(k, col) { var b = '', base = 110, sp = 12;
  for (var l = 0; l < 5; l++) b += '<line x1="20" y1="' + (base - l * sp) + '" x2="300" y2="' + (base - l * sp) + '" stroke="var(--fg)" stroke-width="1.2"/>';
  b += T(40, base + 6, '𝄞', 'var(--fg)', 58, 'middle');
  if (k != null) { var st = WN[k][2], y = base - st * sp / 2;
    if (st <= -2) b += '<line x1="168" y1="' + (base + sp) + '" x2="200" y2="' + (base + sp) + '" stroke="var(--fg)" stroke-width="1.2"/>';
    if (st >= 10) b += '<line x1="168" y1="' + (base - 6 * sp) + '" x2="200" y2="' + (base - 6 * sp) + '" stroke="var(--fg)" stroke-width="1.2"/>';
    b += '<ellipse cx="184" cy="' + y + '" rx="8" ry="6" fill="' + (col || CSS.ac) + '" transform="rotate(-20 184 ' + y + ')"/>'; }
  return svgw(320, 140, b); }
S.pentagrama = function (root) {
  var reto = null, ok_ = 0, done = 0;
  root.innerHTML += '<div data-st></div><div data-kb style="display:flex;gap:3px;flex-wrap:wrap;margin:6px 0"></div><div class="ctl">' + btn('🎯 Modo reto', 'data-r') + '</div><div class="out" data-out>' + NOAUDIO + '</div>';
  $(root, '[data-st]').innerHTML = staff(null);
  $(root, '[data-kb]').innerHTML = WN.map(function (n, i) { return '<button type="button" class="btn" data-n="' + i + '" style="min-width:42px;padding:18px 4px 6px">' + n[0] + '</button>'; }).join('');
  $$(root, '[data-n]').forEach(function (b) { b.addEventListener('click', function () { var i = +b.getAttribute('data-n'); tono(frec(WN[i][1]), 0, .8);
    if (reto === null) { $(root, '[data-st]').innerHTML = staff(i); var st = WN[i][2]; $(root, '[data-out]').innerHTML = '<b>' + WN[i][0] + '</b>: ' + (st === -2 ? 'primera línea adicional inferior (Do central)' : st === -1 ? 'debajo de la 1.ª línea' : st === 9 ? 'encima de la 5.ª línea' : st % 2 === 0 ? (st / 2 + 1) + '.ª línea' : (st + 1) / 2 + '.º espacio') + ' · ' + Math.round(frec(WN[i][1])) + ' Hz'; }
    else { done++; var bien = WN[i][0] === WN[reto][0] && i === reto; if (bien) ok_++; $(root, '[data-st]').innerHTML = staff(reto, bien ? CSS.c6 : CSS.c4);
      $(root, '[data-out]').innerHTML = (bien ? '✓ <b>¡Bien!</b> ' : '✗ Era <b>' + WN[reto][0] + '</b>. ') + 'Aciertos: ' + ok_ + ' de ' + done + '. Pulsa «Modo reto» para otra.'; reto = null; } }); });
  $(root, '[data-r]').addEventListener('click', function () { reto = Math.floor(Math.random() * WN.length); $(root, '[data-st]').innerHTML = staff(reto); $(root, '[data-out]').innerHTML = '¿Qué nota es? Púlsala en el teclado.'; });
};
/* 10 · instrumentos */
var ORQ = [['Violín', 'Cuerda frotada', 'agudo', 'arco sobre cuatro cuerdas', 76, 'sawtooth'], ['Viola', 'Cuerda frotada', 'medio', 'algo mayor que el violín', 64, 'sawtooth'], ['Violonchelo', 'Cuerda frotada', 'grave', 'se toca sentado, entre las piernas', 48, 'sawtooth'],
  ['Contrabajo', 'Cuerda frotada', 'muy grave', 'de pie; también pizzicato', 36, 'sawtooth'], ['Flauta', 'Viento madera', 'agudo', 'se sopla en el bisel', 79, 'sine'], ['Oboe', 'Viento madera', 'medio-agudo', 'lengüeta doble; da el La para afinar', 69, 'square'],
  ['Clarinete', 'Viento madera', 'medio', 'lengüeta simple', 62, 'square'], ['Fagot', 'Viento madera', 'grave', 'lengüeta doble, tubo largo doblado', 45, 'square'], ['Trompa', 'Viento metal', 'medio', 'tubo enrollado, boquilla', 57, 'triangle'],
  ['Trompeta', 'Viento metal', 'agudo', 'tres pistones', 67, 'triangle'], ['Timbales', 'Percusión', 'grave', 'membrana afinada', 41, 'sine']];
S.orquesta = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('i', 'Instrumento', ORQ.map(function (x) { return x[0]; })) + btn('▶ Oír una nota', 'data-p') + '</div><div class="out" data-out></div>';
  wire(root, function () { var x = ORQ[SV(root, 'i')];
    $(root, '[data-out]').innerHTML = chip(x[1], x[1] === 'Percusión' ? CSS.c4 : /metal/.test(x[1]) ? CSS.c3 : /madera/.test(x[1]) ? CSS.c6 : CSS.ac) + ' Registro <b>' + x[2] + '</b> · ' + x[3] + '.<br><span class="muted">El sonido es sintético y aproximado: el timbre real es mucho más rico.</span>'; });
  $(root, '[data-p]').addEventListener('click', function () { var x = ORQ[SV(root, 'i')]; tono(frec(x[4]), 0, 1.2, x[5], .12); });
};

/* 1 · ¿qué arte es? */
S.museo = function (root) {
  quiz(root, [
    { q: 'Un pastor de madera pintada del belén de Salzillo.', o: ['escultura', 'pintura', 'arquitectura', 'música'], a: 0, why: 'Tiene volumen: se puede rodear.' },
    { q: 'El Teatro Romano de Cartagena.', o: ['arquitectura', 'escultura', 'cine', 'danza'], a: 0, why: 'Es un edificio para el público.' },
    { q: 'Un paisaje de la huerta pintado al óleo sobre lienzo.', o: ['pintura', 'escultura', 'fotografía', 'teatro'], a: 0, why: 'Imagen plana hecha con pigmentos.' },
    { q: 'Una cuadrilla tocando aguilandos en Navidad.', o: ['música', 'pintura', 'arquitectura', 'cómic'], a: 0, why: 'Se escucha.' },
    { q: 'Parejas que bailan una parranda en el Bando de la Huerta.', o: ['danza', 'escultura', 'fotografía', 'arquitectura'], a: 0, why: 'El cuerpo en movimiento al ritmo de la música.' },
    { q: 'Historia contada con viñetas y bocadillos.', o: ['cómic', 'escultura', 'danza', 'arquitectura'], a: 0, why: 'Une dibujo y texto.' },
    { q: 'Una película hecha moviendo muñecos de plastilina foto a foto.', o: ['animación (stop motion)', 'pintura', 'teatro', 'arquitectura'], a: 0, why: 'Muchas fotos seguidas dan movimiento.' },
    { q: 'En un museo, ¿qué es correcto?', o: ['mirar sin tocar las obras', 'tocar las esculturas', 'correr por las salas', 'usar flash siempre'], a: 0, why: 'Así las obras duran para todos.' }
  ], 'Tipo de arte');
};

/* 3 · mezcla de colores (pigmentos) */
var PIG = [['amarillo', [250, 204, 21]], ['rojo (magenta)', [219, 39, 119]], ['azul (cian)', [14, 165, 233]], ['blanco', [255, 255, 255]], ['negro', [30, 30, 30]]];
var MEZ = { '0-1': ['naranja', [249, 115, 22], 'Secundario: amarillo + rojo.'], '0-2': ['verde', [34, 160, 70], 'Secundario: amarillo + azul.'], '1-2': ['violeta', [124, 58, 237], 'Secundario: rojo + azul.'] };
function rgb(c) { return 'rgb(' + c.join(',') + ')'; }
function medio(a, b) { return a.map(function (v, i) { return Math.round((v + b[i]) / 2); }); }
S.paleta = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('a', 'Color 1', PIG.map(function (p) { return p[0]; }), 0) + sel('b', 'Color 2', PIG.map(function (p) { return p[0]; }), 2) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var a = SV(root, 'a'), b = SV(root, 'b'), i = Math.min(a, b), j = Math.max(a, b), ca = PIG[a][1], cb = PIG[b][1], r, nom, txt, tipo = '';
    if (i === j) { r = ca; nom = PIG[a][0]; txt = 'Has mezclado el mismo color: no cambia.'; }
    else if (MEZ[i + '-' + j]) { var m = MEZ[i + '-' + j]; r = m[1]; nom = m[0]; txt = m[2]; tipo = nom === 'naranja' ? 'cálido' : 'frío'; }
    else if (i === 3) { r = [150, 150, 150]; nom = 'gris'; txt = 'Blanco y negro dan gris.'; }
    else if (j === 3) { r = medio(PIG[i][1], [255, 255, 255]); nom = PIG[i][0] + ' más claro'; txt = 'El blanco aclara el color (un tono pastel).'; }
    else { r = medio(PIG[i][1], [30, 30, 30]); nom = PIG[i][0] + ' más oscuro'; txt = 'El negro oscurece el color: úsalo en poca cantidad.'; }
    var s = '<circle cx="70" cy="60" r="40" fill="' + rgb(ca) + '" stroke="var(--line)"/>' + T(140, 68, '+', CSS.fg, 26) +
      '<circle cx="210" cy="60" r="40" fill="' + rgb(cb) + '" stroke="var(--line)"/>' + T(280, 68, '=', CSS.fg, 26) +
      '<circle cx="350" cy="60" r="48" fill="' + rgb(r) + '" stroke="var(--line)"/>' + T(350, 130, nom, CSS.fg, 13, 'middle', 1);
    $(root, '[data-svg]').innerHTML = svgw(410, 140, s);
    $(root, '[data-out]').innerHTML = '<b>' + nom + '</b>. ' + txt + (tipo ? '<br>Es un color <b>' + tipo + '</b>' + (tipo === 'cálido' ? ': recuerda al sol y al fuego.' : ': recuerda al agua y a la vegetación.') : '') +
      '<br><span class="muted">Así se mezclan las pinturas. La luz de las pantallas se mezcla de otra forma.</span>'; });
};

/* 7 · cualidades del sonido */
var TIMB = [['flauta', 'sine'], ['ocarina', 'triangle'], ['clarinete', 'square'], ['violín', 'sawtooth']];
S.cualidades = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('f', 'altura (vibraciones por segundo)', 130, 1000, 10, 440) + slider('d', 'duración (s)', .2, 2, .1, .8) + slider('v', 'intensidad', 1, 10, 1, 5) + sel('t', 'Timbre', TIMB.map(function (x) { return x[0]; })) + btn('▶ Escuchar', 'data-p') + '</div><div data-svg></div><div class="out" data-out></div>';
  function onda(tipo, ciclos, amp) { var pts = [], W = 360, c = 60;
    for (var x = 0; x <= W; x += 2) { var ph = (x / W * ciclos) % 1, y;
      y = tipo === 'sine' ? Math.sin(2 * Math.PI * ph) : tipo === 'square' ? (ph < .5 ? 1 : -1) : tipo === 'triangle' ? 1 - 4 * Math.abs(ph - .5) : 1 - 2 * ph;
      pts.push(x + ',' + (c - y * amp * 50).toFixed(1)); }
    return '<line x1="0" y1="' + c + '" x2="' + W + '" y2="' + c + '" stroke="var(--line)"/><polyline fill="none" stroke="' + CSS.ac + '" stroke-width="2" points="' + pts.join(' ') + '"/>'; }
  wire(root, function () { var f = V(root, 'f'), d = V(root, 'd'), v = V(root, 'v'), t = TIMB[SV(root, 't')]; O(root, 'f', f); O(root, 'd', E(d, 1) + ' s'); O(root, 'v', v);
    $(root, '[data-svg]').innerHTML = svgw(360, 120, onda(t[1], f / 80, v / 10));
    $(root, '[data-out]').innerHTML = '<b>Altura</b>: ' + (f < 300 ? 'grave' : f < 600 ? 'media' : 'aguda') + ' (más vibraciones = más agudo: ondas más juntas)<br><b>Duración</b>: ' + (d < .6 ? 'corta' : d < 1.3 ? 'media' : 'larga') +
      '<br><b>Intensidad</b>: ' + (v <= 3 ? 'piano (suave)' : v <= 7 ? 'mezzo (media)' : 'forte (fuerte)') + ' (ondas más altas)<br><b>Timbre</b>: ' + t[0] + ' (cambia la forma de la onda)<br>' + NOAUDIO; });
  $(root, '[data-p]').addEventListener('click', function () { tono(V(root, 'f'), 0, V(root, 'd'), TIMB[SV(root, 't')][1], .03 + V(root, 'v') * .025); });
};

/* 12 · fases del proyecto */
var FASES = [['Buscar una idea', 'Lluvia de ideas en grupo.'], ['Investigar', 'Mirar obras, escuchar músicas, buscar ejemplos.'], ['Planificar', 'Boceto, guion o partitura; repartir tareas.'],
  ['Crear y ensayar', 'Construir, pintar, ensayar; corregir lo que no funciona.'], ['Presentar', 'Mostrar el trabajo al público.'], ['Valorar', 'Qué salió bien y qué mejoraríamos.']];
S.proceso = function (root) {
  var k, fallos; root.innerHTML += '<p class="muted">Pulsa las fases del proyecto artístico en orden.</p><div data-b></div><div class="out" data-out></div>' + btn('Barajar de nuevo', 'data-r');
  function start() { k = 0; fallos = 0; var orden = FASES.map(function (x, i) { return i; }).sort(function () { return Math.random() - .5; });
    $(root, '[data-b]').innerHTML = orden.map(function (i) { return btn(esc(FASES[i][0]), 'data-i="' + i + '"'); }).join('');
    $(root, '[data-out]').innerHTML = '¿Por dónde se empieza?';
    $$(root, '[data-i]').forEach(function (b) { b.addEventListener('click', function () { var i = +b.getAttribute('data-i');
      if (i === k) { b.disabled = true; b.innerHTML = (k + 1) + '. ' + esc(FASES[i][0]); b.style.borderColor = CSS.c6; k++;
        $(root, '[data-out]').innerHTML = (k === FASES.length ? '✓ <b>¡Proyecto completo!</b> Errores: ' + fallos + '. ' : '✓ ') + FASES[i][1]; }
      else { fallos++; $(root, '[data-out]').innerHTML = '✗ «' + esc(FASES[i][0]) + '» todavía no toca.'; } }); }); }
  $(root, '[data-r]').addEventListener('click', start); start();
};
})();
