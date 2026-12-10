/* Simuladores propios de Educación Artística (1.º de Primaria). El sonido se genera en el navegador con Web Audio. Se registran en window.AE_SIMS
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
var NOAUDIO = '<span class="muted">Sube el volumen para oírlo.</span>';
/* 2 · composición */
S.tecnicas = function (root) {
  quiz(root, [
    { q: 'Pintura con agua, transparente: se ve el papel por debajo.', o: ['acuarela', 'témpera', 'ceras', 'rotulador'], a: 0, why: 'La acuarela no cubre: se pinta de claro a oscuro.' },
    { q: 'Pintura con agua que cubre bien lo que hay debajo; la usamos mucho en el cole.', o: ['témpera', 'acuarela', 'lápiz', 'collage'], a: 0, why: 'Es opaca: tapa el papel.' },
    { q: 'Barras de colores que no necesitan agua y dan colores intensos.', o: ['ceras', 'acuarela', 'témpera', 'barro'], a: 0, why: 'Es una técnica seca.' },
    { q: 'Pegar trozos de papel, telas o revistas para hacer una imagen.', o: ['collage', 'modelado', 'acuarela', 'dibujo'], a: 0, why: 'Collage viene de «pegar» en francés.' },
    { q: 'Dar forma con las manos a la plastilina o al barro.', o: ['modelado', 'collage', 'estampado', 'témpera'], a: 0, why: 'Crea figuras con volumen.' },
    { q: 'Poner un papel sobre una moneda y frotar con una cera.', o: ['frotado (frottage)', 'collage', 'acuarela', 'modelado'], a: 0, why: 'Aparece la textura de la moneda.' },
    { q: 'Mojar una esponja o una patata cortada en pintura y presionarla sobre el papel.', o: ['estampado', 'acuarela', 'modelado', 'dibujo a lápiz'], a: 0, why: 'Se repite la misma forma muchas veces.' },
    { q: 'Construir un robot con cajas y tapones usados.', o: ['construcción con reciclaje', 'acuarela', 'ceras', 'fotografía'], a: 0, why: 'Crear y cuidar el planeta a la vez.' }
  ], 'Técnica');
};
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

/* 2 · punto, línea y forma */
S.formas = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('l', 'Línea', ['recta', 'curva', 'en zigzag', 'en espiral', 'de puntos']) + sel('c', 'Color', ['rojo', 'azul', 'verde', 'naranja']) + slider('g', 'grosor', 1, 12, 1, 4) + '</div><div data-svg></div><div class="out" data-out></div>';
  var COL = ['#dc2626', '#1d4ed8', '#16a34a', '#f97316'];
  wire(root, function () { var l = SV(root, 'l'), c = COL[SV(root, 'c')], g = V(root, 'g'), s = ''; O(root, 'g', g);
    if (l === 0) s = '<line x1="20" y1="60" x2="300" y2="60" stroke="' + c + '" stroke-width="' + g + '"/>';
    if (l === 1) s = '<path d="M20 60 Q 90 0 160 60 T 300 60" fill="none" stroke="' + c + '" stroke-width="' + g + '"/>';
    if (l === 2) s = '<polyline points="20,90 60,30 100,90 140,30 180,90 220,30 260,90 300,30" fill="none" stroke="' + c + '" stroke-width="' + g + '"/>';
    if (l === 3) { var p = []; for (var a = 0; a < 6 * Math.PI; a += .2) p.push((160 + 4 * a * Math.cos(a)).toFixed(1) + ',' + (60 + 4 * a * Math.sin(a)).toFixed(1)); s = '<polyline points="' + p.join(' ') + '" fill="none" stroke="' + c + '" stroke-width="' + Math.min(g, 5) + '"/>'; }
    if (l === 4) for (var x = 20; x <= 300; x += 20) s += '<circle cx="' + x + '" cy="60" r="' + (g / 2 + 1) + '" fill="' + c + '"/>';
    $(root, '[data-svg]').innerHTML = svgw(320, 120, s);
    $(root, '[data-out]').innerHTML = ['La línea <b>recta</b> es tranquila, como el horizonte del mar.', 'La línea <b>curva</b> es suave, como las olas.', 'La línea en <b>zigzag</b> da sensación de movimiento, como un rayo o unas montañas.', 'La <b>espiral</b> gira y gira, como un caracol.', 'Muchos <b>puntos</b> seguidos también forman una línea.'][l]; });
};

/* 5 · cómic */
S.comic = function (root) {
  quiz(root, [
    { q: 'Cada cuadro de un cómic se llama…', o: ['viñeta', 'bocadillo', 'título', 'página'], a: 0, why: 'Las viñetas se leen en orden.' },
    { q: 'Lo que dicen los personajes va dentro de…', o: ['un bocadillo', 'una viñeta vacía', 'un marco', 'una flecha'], a: 0, why: 'Tiene un rabito que señala quién habla.' },
    { q: 'Un bocadillo con forma de nube y burbujas significa que el personaje…', o: ['piensa', 'grita', 'canta', 'duerme'], a: 0, why: 'Así se dibujan los pensamientos.' },
    { q: '«¡BOOM!» en grande es…', o: ['una onomatopeya', 'un título', 'un bocadillo', 'una viñeta'], a: 0, why: 'Imita un sonido.' },
    { q: 'Las viñetas se leen…', o: ['de izquierda a derecha y de arriba abajo', 'al revés', 'en cualquier orden', 'solo la última'], a: 0, why: 'Como un libro.' },
    { q: '«ZZZ» en un cómic quiere decir que alguien…', o: ['duerme', 'corre', 'come', 'llora'], a: 0, why: 'Es el sonido de dormir.' }
  ], 'Pregunta');
};

/* 6 · animación sencilla */
S.anima = function (root) { var timer = null, fr = 0;
  var F = [function () { return '<circle cx="80" cy="120" r="14" fill="#facc15"/>'; }, function () { return '<circle cx="130" cy="80" r="18" fill="#facc15"/>'; }, function () { return '<circle cx="180" cy="50" r="22" fill="#facc15"/>'; }, function () { return '<circle cx="230" cy="80" r="18" fill="#f97316"/>'; }, function () { return '<circle cx="280" cy="120" r="14" fill="#dc2626"/>'; }];
  root.innerHTML += '<div class="ctl">' + sel('v', 'Velocidad', ['lenta', 'normal', 'rápida']) + btn('▶ Animar / ■ parar', 'data-play') + '</div><div data-svg></div><div class="out" data-out>Son solo 5 dibujos. Si los ves muy seguidos, ¡parece que el sol se mueve!</div><div data-tiras></div>';
  function cuadro(k) { return '<rect x="0" y="0" width="360" height="150" fill="' + CSS.c2 + '" opacity=".12"/><line x1="0" y1="140" x2="360" y2="140" stroke="' + CSS.c6 + '" stroke-width="4"/>' + F[k]() + T(350, 20, (k + 1) + '/5', CSS.mu, 12, 'end'); }
  $(root, '[data-svg]').innerHTML = svgw(360, 150, cuadro(0));
  $(root, '[data-tiras]').innerHTML = '<div style="display:flex;gap:4px;flex-wrap:wrap">' + F.map(function (_, k) { return '<div style="width:68px">' + svgw(360, 150, cuadro(k)) + '</div>'; }).join('') + '</div>';
  $(root, '[data-play]').addEventListener('click', function () { if (timer) { clearInterval(timer); timer = null; return; } fr = 0;
    timer = setInterval(function () { $(root, '[data-svg]').innerHTML = svgw(360, 150, cuadro(fr % 5)); fr++; }, [600, 300, 120][SV(root, 'v')]); });
};

/* 7 · cualidades del sonido */
S.sonidos = function (root) {
  var P = [['fuerte', 'suave', function (a) { tono(440, 0, .7, 'triangle', a ? .3 : .04); }], ['largo', 'corto', function (a) { tono(523, 0, a ? 1.6 : .15, 'triangle', .15); }], ['agudo', 'grave', function (a) { tono(a ? 1046 : 131, 0, .7, 'triangle', .18); }]];
  root.innerHTML += '<p>Pulsa los botones y escucha la diferencia. ' + NOAUDIO + '</p>' + P.map(function (p, i) { return '<div style="margin:6px 0">' + btn('🔊 ' + p[0], 'data-p="' + i + '-1"') + btn('🔉 ' + p[1], 'data-p="' + i + '-0"') + '</div>'; }).join('') + '<div class="out" data-out></div>';
  var EX = { fuerte: 'un trueno, un tambor', suave: 'un susurro, la lluvia fina', largo: 'la sirena de un barco', corto: 'una palmada', agudo: 'un pajarito, un silbato', grave: 'un león, la bocina de un barco' };
  $$(root, '[data-p]').forEach(function (b) { b.addEventListener('click', function () { var k = b.getAttribute('data-p').split('-'), p = P[+k[0]], a = k[1] === '1', n = a ? p[0] : p[1]; p[2](a);
    $(root, '[data-out]').innerHTML = 'Sonido <b>' + n + '</b>. Como ' + EX[n] + '.'; }); });
};

/* 8 · pulso */
S.pulso = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('v', 'Velocidad', ['lenta (como andar despacio)', 'normal (como andar)', 'rápida (como correr)']) + btn('▶ Escuchar 8 pulsos', 'data-play') + '</div><div data-svg></div><div class="out" data-out>El pulso es como el latido del corazón de la música: siempre igual. Da una palmada en cada pulso.</div>';
  function dots(on) { var s = ''; for (var i = 0; i < 8; i++) s += '<circle cx="' + (25 + i * 42) + '" cy="30" r="' + (i === on ? 16 : 11) + '" fill="' + (i === on ? CSS.ac : CSS.c2) + '" fill-opacity=".75"/>'; return svgw(360, 60, s); }
  $(root, '[data-svg]').innerHTML = dots(-1);
  $(root, '[data-play]').addEventListener('click', function () { var p = [.9, .6, .35][SV(root, 'v')];
    for (var k = 0; k < 8; k++) { tono(k % 4 === 0 ? 1046 : 784, k * p, .07, 'square', .12); (function (k) { setTimeout(function () { $(root, '[data-svg]').innerHTML = dots(k); }, k * p * 1000); })(k); }
    setTimeout(function () { $(root, '[data-svg]').innerHTML = dots(-1); }, 8 * p * 1000); });
};

/* 9 · la voz */
S.voz = function (root) {
  quiz(root, [
    { q: 'Para cantar bien, antes de empezar…', o: ['respiro hondo', 'grito mucho', 'como chicle', 'hablo rápido'], a: 0, why: 'El aire es la gasolina de la voz.' },
    { q: 'Para cuidar la voz…', o: ['no grito y bebo agua', 'grito en el recreo', 'hablo sin parar', 'bebo muy frío siempre'], a: 0, why: 'Las cuerdas vocales se cansan.' },
    { q: 'Cuando cantamos todos juntos somos…', o: ['un coro', 'una orquesta', 'un cuadro', 'un cómic'], a: 0, why: 'Coro = grupo que canta.' },
    { q: 'Una nana es una canción para…', o: ['dormir a un bebé', 'correr', 'un partido', 'el recreo'], a: 0, why: 'Suave y tranquila.' },
    { q: 'Los villancicos se cantan en…', o: ['Navidad', 'verano', 'Carnaval', 'el cumpleaños'], a: 0, why: 'Canciones de Navidad.' },
    { q: 'Hablar muy bajito al oído es…', o: ['susurrar', 'gritar', 'cantar', 'silbar'], a: 0, why: 'Sonido suave.' }
  ], 'Pregunta');
};

/* 10 · instrumentos */
S.instrumentos = function (root) {
  var I = [['🥁', 'tambor', 'percusión: se golpea', function () { bombo(0); bombo(.35); }], ['🪇', 'maracas', 'percusión: se agita', function () { ruido(0, .12, .25, 3000); ruido(.25, .12, .25, 3000); }], ['🎸', 'guitarra', 'cuerda: se pulsan las cuerdas', function () { tono(196, 0, 1, 'sawtooth', .07); tono(247, .05, 1, 'sawtooth', .05); }], ['🎻', 'violín', 'cuerda: se frota con un arco', function () { tono(659, 0, 1.2, 'sawtooth', .06); }], ['🎺', 'trompeta', 'viento: se sopla', function () { tono(523, 0, .9, 'square', .06); }], ['🪈', 'flauta', 'viento: se sopla', function () { tono(880, 0, .9, 'sine', .15); }]];
  root.innerHTML += '<div style="display:flex;flex-wrap:wrap;gap:6px">' + I.map(function (x, k) { return '<button type="button" class="btn" data-k="' + k + '" style="font-size:2em;min-width:2em">' + x[0] + '</button>'; }).join('') + '</div><div class="out" data-out>Pulsa un instrumento. ' + NOAUDIO + '</div>';
  $$(root, '[data-k]').forEach(function (b) { b.addEventListener('click', function () { var x = I[+b.getAttribute('data-k')]; x[3]();
    $(root, '[data-out]').innerHTML = '<b style="font-size:1.3em">' + x[1] + '</b> · instrumento de ' + x[2] + '.<br><span class="muted">Sonido sintético y aproximado.</span>'; }); });
};

/* 11 · fiestas de la Región */
S.fiestas = function (root) {
  quiz(root, [
    { q: 'En el Bando de la Huerta de Murcia la gente se viste de…', o: ['huertanos', 'astronautas', 'piratas', 'futbolistas'], a: 0, why: 'Con el traje tradicional de la huerta.' },
    { q: 'En Cartagena, en septiembre, se celebran las fiestas de…', o: ['Carthagineses y Romanos', 'las Fallas', 'San Fermín', 'la Tomatina'], a: 0, why: 'Recuerdan la historia antigua de la ciudad.' },
    { q: 'Los grupos que cantan y tocan aguilandos en Navidad se llaman…', o: ['cuadrillas', 'orquestas de rock', 'coros de ópera', 'bandas de jazz'], a: 0, why: 'Con guitarras, laúdes, bandurrias y castañuelas.' },
    { q: 'La parranda es…', o: ['un baile tradicional de la Región', 'un tipo de pintura', 'un instrumento', 'un plato de comida'], a: 0, why: 'Se baila en fiestas y romerías.' },
    { q: 'En Caravaca de la Cruz, en mayo, corren los…', o: ['Caballos del Vino', 'toros', 'camellos', 'barcos'], a: 0, why: 'Caballos enjaezados con mantos bordados.' },
    { q: 'En las fiestas de Moros y Cristianos hay…', o: ['desfiles con trajes y música', 'carreras de coches', 'partidos de tenis', 'exámenes'], a: 0, why: 'Se celebran en muchos pueblos.' }
  ], 'Pregunta');
};

/* 12 · teatro y títeres */
S.titeres = function (root) {
  quiz(root, [
    { q: 'Un muñeco que se mueve metiendo la mano dentro es…', o: ['un títere de guante', 'una marioneta de hilos', 'un dibujo', 'una estatua'], a: 0, why: 'La mano hace de cabeza y brazos.' },
    { q: 'Una marioneta se mueve con…', o: ['hilos', 'pilas', 'viento', 'agua'], a: 0, why: 'Desde arriba.' },
    { q: 'Las personas que hacen teatro se llaman…', o: ['actores y actrices', 'pintores', 'futbolistas', 'cocineros'], a: 0, why: 'Interpretan personajes.' },
    { q: 'Para que el público entienda al personaje usamos…', o: ['la voz, la cara y el cuerpo', 'solo los pies', 'nada', 'solo la ropa'], a: 0, why: 'Gestos y voz.' },
    { q: 'Al terminar la función, el público…', o: ['aplaude', 'se va sin mirar', 'grita', 'se duerme'], a: 0, why: 'Así da las gracias.' },
    { q: 'La ropa de los personajes se llama…', o: ['vestuario', 'decorado', 'telón', 'guion'], a: 0, why: 'Disfraces y trajes.' }
  ], 'Pregunta');
};
})();
