/* Simuladores propios de Música (1.º ESO). El sonido se genera en el navegador con Web Audio. Se registran en window.AE_SIMS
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

/* 2 · escalas y acordes */
var TIPOS = [['Acorde mayor', [0, 4, 7], 'tercera mayor + quinta justa: suena luminoso'], ['Acorde menor', [0, 3, 7], 'tercera menor + quinta justa: suena más triste o íntimo'],
  ['Escala mayor', [0, 2, 4, 5, 7, 9, 11, 12], 'tono-tono-semitono-tono-tono-tono-semitono'], ['Escala menor natural', [0, 2, 3, 5, 7, 8, 10, 12], 'tono-semitono-tono-tono-semitono-tono-tono'],
  ['Escala pentatónica mayor', [0, 2, 4, 7, 9, 12], 'cinco notas, sin semitonos: muy usada en músicas populares'], ['Escala de blues', [0, 3, 5, 6, 7, 10, 12], 'pentatónica menor con la «nota blue»']];
S.acordes = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('t', 'Tónica', NOM) + sel('k', 'Tipo', TIPOS.map(function (t) { return t[0]; })) + btn('▶ Escuchar', 'data-play') + '</div><div data-svg></div><div class="out" data-out></div>';
  function notas() { var t = SV(root, 't'), k = TIPOS[SV(root, 'k')]; return k[1].map(function (i) { return t + i; }); }
  function calc() { var n = notas(), k = TIPOS[SV(root, 'k')], g = '', blancas = [0, 2, 4, 5, 7, 9, 11], x = 0, pos = {};
    for (var o = 0; o < 2; o++) blancas.forEach(function (b) { var m = o * 12 + b; pos[m] = x; var on = n.indexOf(m) >= 0;
      g += '<rect x="' + (10 + x * 26) + '" y="10" width="26" height="100" fill="' + (on ? CSS.ac : '#fff') + '" fill-opacity="' + (on ? .55 : 1) + '" stroke="' + CSS.mu + '"/>'; x++; });
    for (o = 0; o < 2; o++) [1, 3, 6, 8, 10].forEach(function (b) { var m = o * 12 + b, xb = 10 + pos[m - 1] * 26 + 18, on = n.indexOf(m) >= 0;
      g += '<rect x="' + xb + '" y="10" width="16" height="62" fill="' + (on ? CSS.c4 : '#222') + '" stroke="#222"/>'; });
    $(root, '[data-svg]').innerHTML = svgw(10 + 14 * 26 + 10, 120, g);
    $(root, '[data-out]').innerHTML = '<b>' + k[0] + ' de ' + NOM[SV(root, 't')] + '</b>: ' + n.map(function (m) { return NOM[m % 12]; }).join(' · ') + '<br>Estructura: ' + k[2] + '<br>' + NOAUDIO; }
  wire(root, calc);
  $(root, '[data-play]').addEventListener('click', function () { var n = notas(), acorde = SV(root, 'k') < 2;
    n.forEach(function (m, i) { tono(frec(60 + m), acorde ? i * .35 : i * .3, acorde ? 1.2 : .35); }); if (acorde) n.forEach(function (m) { tono(frec(60 + m), n.length * .35 + .1, 1.5, 'triangle', .12); }); });
};

/* 3 · forma y textura */
S.forma = function (root) {
  quiz(root, [
    { q: 'Una canción alterna partes con letra distinta y una parte que se repite igual. Forma:', o: ['estrofa-estribillo', 'tema y variaciones', 'canon', 'binaria AB'], a: 0, why: 'El estribillo vuelve con la misma letra.' },
    { q: 'Esquema A B A C A D A:', o: ['rondó', 'ternaria', 'binaria', 'libre'], a: 0, why: 'El tema A vuelve entre episodios distintos.' },
    { q: 'Esquema A B A:', o: ['ternaria', 'binaria', 'rondó', 'variaciones'], a: 0, why: 'Exposición, contraste y vuelta.' },
    { q: 'Una melodía y, debajo, acordes que la acompañan:', o: ['melodía acompañada', 'monodía', 'polifonía contrapuntística', 'heterofonía'], a: 0, why: 'Es la textura más común en la música actual.' },
    { q: 'Una sola línea melódica, sin acompañamiento:', o: ['monodía', 'homofonía', 'polifonía', 'melodía acompañada'], a: 0, why: 'Como el canto gregoriano.' },
    { q: 'Varias voces independientes que entran una tras otra imitándose:', o: ['contrapunto imitativo (canon)', 'homofonía', 'monodía', 'ostinato'], a: 0, why: 'Cada voz tiene su propia línea.' },
    { q: 'Un motivo rítmico o melódico que se repite sin parar:', o: ['ostinato', 'cadencia', 'coda', 'puente'], a: 0, why: 'Muy usado en el pop y en la música electrónica.' },
    { q: 'La parte final que cierra una obra:', o: ['coda', 'introducción', 'puente', 'estribillo'], a: 0, why: 'Coda = «cola».' }
  ], 'Pregunta');
};

/* 4 · timbre y armónicos */
var INST = [['Flauta (casi pura)', [1, .12, .05, .02, 0, 0, 0, 0]], ['Clarinete (armónicos impares)', [1, 0, .6, 0, .35, 0, .2, 0]], ['Violín (muchos armónicos)', [1, .5, .35, .25, .2, .15, .1, .08]],
  ['Trompeta (brillante)', [1, .8, .7, .6, .5, .35, .25, .15]], ['Onda sinusoidal (tono puro)', [1, 0, 0, 0, 0, 0, 0, 0]]];
S.armonicos = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('i', 'Timbre', INST.map(function (x) { return x[0]; })) + sel('n', 'Nota', ['La 220 Hz', 'La 440 Hz', 'Do 262 Hz']) + btn('▶ Escuchar', 'data-play') + '</div><div data-svg></div><div class="out" data-out></div>';
  function calc() { var a = INST[SV(root, 'i')][1], f0 = [220, 440, 262][SV(root, 'n')], g = '', d = '';
    a.forEach(function (v, k) { g += '<rect x="' + (14 + k * 26) + '" y="' + (110 - v * 90) + '" width="18" height="' + (v * 90) + '" fill="' + CSS.ac + '" fill-opacity=".7"/>' + T(23 + k * 26, 126, k + 1, CSS.mu, 10); });
    for (var x = 0; x <= 220; x++) { var t = x / 220 * 2 * 2 * Math.PI, y = 0; a.forEach(function (v, k) { y += v * Math.sin((k + 1) * t); }); d += (x ? 'L' : 'M') + (250 + x) + ',' + (65 - y * 22).toFixed(1); }
    g += '<path d="' + d + '" fill="none" stroke="' + CSS.c2 + '" stroke-width="2"/>' + T(360, 126, 'forma de onda (2 periodos)', CSS.mu, 10) + T(110, 140, 'armónicos', CSS.mu, 10);
    $(root, '[data-svg]').innerHTML = svgw(480, 146, g);
    $(root, '[data-out]').innerHTML = 'Fundamental: <b>' + f0 + ' Hz</b> · armónicos: ' + a.map(function (v, k) { return v ? (k + 1) * f0 : null; }).filter(Boolean).slice(0, 6).join(', ') + ' Hz…' +
      '<br>La <b>altura</b> la marca la fundamental; el <b>timbre</b>, la mezcla de armónicos. Por eso una flauta y un violín que tocan la misma nota suenan distinto.<br>' + NOAUDIO; }
  wire(root, calc);
  $(root, '[data-play]').addEventListener('click', function () { var c = ctx(); if (!c) return; var a = INST[SV(root, 'i')][1], f0 = [220, 440, 262][SV(root, 'n')];
    var re = new Float32Array(a.length + 1), im = new Float32Array(a.length + 1); a.forEach(function (v, k) { im[k + 1] = v; });
    var w = c.createPeriodicWave(re, im), o = c.createOscillator(), g = c.createGain(), t = c.currentTime; o.setPeriodicWave(w); o.frequency.value = f0;
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.15, t + .05); g.gain.setValueAtTime(.15, t + 1.1); g.gain.linearRampToValueAtTime(0, t + 1.3); o.connect(g); g.connect(c.destination); o.start(t); o.stop(t + 1.35); });
};

/* 5 · decibelios y salud auditiva */
var FUENTES = [['Biblioteca', 35], ['Conversación', 60], ['Aula ruidosa', 75], ['Tráfico intenso', 85], ['Moto sin silenciador', 95], ['Auriculares al máximo', 100], ['Concierto cerca de los altavoces', 110], ['Petardo cercano', 130]];
S.decibelios = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('a', 'Fuente', FUENTES.map(function (f) { return f[0] + ' (' + f[1] + ' dB)'; }), 3) + slider('n', 'número de fuentes iguales', 1, 10, 1, 1) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var f = FUENTES[SV(root, 'a')], n = V(root, 'n'); O(root, 'n', n); var L = f[1] + 10 * Math.log10(n);
    var h = 8 * Math.pow(2, -(L - 85) / 3), tiempo = L < 85 ? 'sin límite diario por este motivo' : (h >= 1 ? E(h, 1) + ' h' : E(h * 60, h * 60 < 1 ? 1 : 0) + ' min');
    var g = '<rect x="10" y="20" width="400" height="18" rx="9" fill="' + CSS.ln + '"/><rect x="10" y="20" width="' + Math.min(400, L / 140 * 400) + '" height="18" rx="9" fill="' + (L < 70 ? CSS.c6 : L < 85 ? CSS.c3 : CSS.c4) + '"/>';
    [0, 35, 70, 85, 120, 140].forEach(function (v) { g += T(10 + v / 140 * 400, 56, v, CSS.mu, 10); }); g += T(10 + 85 / 140 * 400, 14, 'riesgo', CSS.c4, 10);
    $(root, '[data-svg]').innerHTML = svgw(420, 62, g);
    $(root, '[data-out]').innerHTML = 'Nivel total: ' + f[1] + ' + 10·log₁₀(' + n + ') = <b>' + E(L, 1) + ' dB</b>' + (n > 1 ? ' (dos fuentes iguales suman solo 3 dB más)' : '') +
      '<br>Exposición diaria orientativa sin riesgo: <b>' + tiempo + '</b><br><span class="muted">Criterio habitual: 85 dB durante 8 horas; cada 3 dB más, la mitad de tiempo. Usa auriculares a menos del 60 % del volumen y descansa los oídos.</span>'; });
};

/* 6 · audio digital */
S.muestreo = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('f', 'Frecuencia de muestreo', ['22 050 Hz', '44 100 Hz (CD)', '48 000 Hz (vídeo)', '96 000 Hz (estudio)'], 1) + sel('b', 'Bits por muestra', ['8 bits', '16 bits (CD)', '24 bits'], 1) +
    sel('c', 'Canales', ['mono', 'estéreo'], 1) + slider('d', 'duración (min)', .5, 10, .5, 3.5) + sel('m', 'MP3 a', ['128 kb/s', '192 kb/s', '320 kb/s'], 0) + '</div><div class="out" data-out></div>';
  wire(root, function () { var f = [22050, 44100, 48000, 96000][SV(root, 'f')], b = [8, 16, 24][SV(root, 'b')], c = SV(root, 'c') + 1, d = V(root, 'd') * 60, m = [128, 192, 320][SV(root, 'm')];
    O(root, 'd', E(d / 60, 1) + ' min'); var bps = f * b * c, wav = bps * d / 8 / 1e6, mp3 = m * 1000 * d / 8 / 1e6;
    $(root, '[data-out]').innerHTML = 'Sin comprimir (WAV): ' + E(f, 0) + ' × ' + b + ' × ' + c + ' = <b>' + E(bps / 1000, 0) + ' kb/s</b> → <b>' + E(wav, 1) + ' MB</b>' +
      '<br>MP3 a ' + m + ' kb/s: <b>' + E(mp3, 1) + ' MB</b>, unas <b>' + E(wav / mp3, 1) + ' veces</b> menos' +
      '<br>Frecuencia más aguda que se puede grabar: la mitad de la de muestreo = <b>' + E(f / 2, 0) + ' Hz</b> ' + (f / 2 >= 20000 ? '(cubre el oído humano, hasta unos 20 000 Hz)' : '(se pierden los agudos)') +
      '<br><span class="muted">El MP3 es un formato con pérdida: elimina sonidos que apenas percibimos. FLAC comprime sin pérdida.</span>'; });
};

/* 7 · blues de 12 compases */


/* 8 · tempo y estilos */


/* 9 · palos del flamenco */


/* 10 · folclore de la Región de Murcia */
S.folclore = function (root) {
  explorador(root, 'Tradición', [
    ['Auroros', { q: 'Hermandades que cantan salves y despertadores, sin instrumentos o con campana', d: 'Huerta de Murcia, Campo de Cartagena y otras comarcas', m: 'Canto a varias voces, solista y coro que responde', v: 'Música de tradición oral religiosa; algunas hermandades tienen siglos de historia.' }],
    ['Cuadrillas', { q: 'Grupos con guitarras, laúdes, bandurrias, violín, platillos y castañuelas', d: 'Noroeste, Altiplano y otras zonas; Fiesta de las Cuadrillas de Barranda (Caravaca)', m: 'Parrandas, malagueñas, jotas y aguilandos de Navidad', v: 'Recorren los pueblos en fiestas y Navidad.' }],
    ['Parranda', { q: 'Baile suelto en compás ternario', d: 'Toda la Región', m: 'Copla de cuatro versos con estribillo instrumental', v: 'Una de las formas más características del folclore murciano.' }],
    ['Cantes de las minas', { q: 'Cantes flamencos de la sierra minera', d: 'La Unión y Cartagena', m: 'Taranta, cartagenera, minera; ritmo libre', v: 'Su festival internacional en La Unión es uno de los más importantes del flamenco.' }],
    ['Bando de la Huerta', { q: 'Desfile de las Fiestas de Primavera con trajes huertanos', d: 'Murcia', m: 'Grupos de coros y danzas, jotas y parrandas', v: 'Fiesta de interés turístico; el traje huertano y la música se transmiten en peñas y grupos.' }]
  ], [['q', 'Qué es'], ['d', 'Dónde'], ['m', 'Música'], ['v', 'Para saber más']]);
};

/* 11 · música en los medios */


/* 12 · secuenciador de ritmos */



/* 2 · pentagrama */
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

/* 7 · monodia, organum, polifonía */
S.organum = function (root) {
  var M = [62, 64, 65, 67, 65, 64, 62, 64, 62], P = [69, 67, 69, 71, 69, 67, 69, 67, 69];
  var MOD = [['Monodia (una voz)', function () { return [M]; }], ['Organum paralelo (5.ª por debajo)', function () { return [M, M.map(function (m) { return m - 7; })]; }], ['Polifonía (segunda voz independiente)', function () { return [M, P]; }]];
  root.innerHTML += '<div class="ctl">' + sel('m', 'Textura', MOD.map(function (x) { return x[0]; })) + btn('▶ Escuchar', 'data-p') + '</div><div data-svg></div><div class="out" data-out></div>';
  function draw() { var v = MOD[SV(root, 'm')][1](), cols = [CSS.ac, CSS.c4], b = '';
    v.forEach(function (voz, k) { b += '<polyline fill="none" stroke="' + cols[k] + '" stroke-width="4" stroke-linejoin="round" points="' + voz.map(function (m, i) { return (20 + i * 45) + ',' + (150 - (m - 52) * 6); }).join(' ') + '"/>'; });
    $(root, '[data-svg]').innerHTML = svgw(420, 160, b);
    $(root, '[data-out]').innerHTML = ['Una sola melodía, como el canto gregoriano.', 'Dos voces que se mueven a la vez y a la misma distancia: así empezó la polifonía (siglo IX).', 'Cada voz tiene su propio dibujo: a veces suben juntas, a veces en direcciones opuestas.'][SV(root, 'm')] + '<br>' + NOAUDIO; }
  $(root, '[data-p]').addEventListener('click', function () { MOD[SV(root, 'm')][1]().forEach(function (voz) { voz.forEach(function (m, i) { tono(frec(m), i * .55, .6, 'sine', .15); }); }); });
  wire(root, draw);
};

/* 8 · barroco */
S.barroco = function (root) {
  var O5 = ['ópera', 'concierto', 'oratorio', 'fuga', 'suite'];
  quiz(root, [
    { q: 'Teatro cantado con decorados, recitativos y arias.', o: O5, a: 0, why: 'La ópera nace hacia 1600.' },
    { q: 'Un violín solista dialoga con la orquesta en tres movimientos.', o: O5, a: 1, why: 'Concierto para solista, como los de Vivaldi.' },
    { q: 'Obra religiosa para solistas, coro y orquesta, sin escenario.', o: O5, a: 2, why: 'Oratorio, como El Mesías de Händel.' },
    { q: 'Un tema breve entra en una voz y luego lo imitan las demás.', o: O5, a: 3, why: 'Fuga: Bach fue su gran maestro.' },
    { q: 'Una serie de danzas: allemande, courante, zarabanda, giga.', o: O5, a: 4, why: 'Suite de danzas.' }
  ], 'Pista');
};

/* 9 · orquesta */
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

/* 10 · épocas */
S.epocas = function (root) {
  var E6 = ['Edad Media', 'Renacimiento', 'Barroco', 'Clasicismo', 'Romanticismo', 'Siglo XX'];
  quiz(root, [
    { q: 'Monjes cantan en latín, al unísono y sin instrumentos.', o: E6, a: 0, why: 'Canto gregoriano.' },
    { q: 'Polifonía religiosa equilibrada de Tomás Luis de Victoria.', o: E6, a: 1, why: 'Siglo XVI.' },
    { q: 'Bajo continuo y Las cuatro estaciones.', o: E6, a: 2, why: 'Vivaldi, primera mitad del XVIII.' },
    { q: 'Mozart compone sinfonías en forma sonata.', o: E6, a: 3, why: 'Segunda mitad del XVIII.' },
    { q: 'Chopin escribe nocturnos para piano llenos de nostalgia.', o: E6, a: 4, why: 'Siglo XIX.' },
    { q: 'Debussy busca colores sonoros: impresionismo.', o: E6, a: 5, why: 'Finales del XIX y principios del XX.' },
    { q: 'Alfonso X reúne las Cantigas de Santa María.', o: E6, a: 0, why: 'Siglo XIII.' },
    { q: 'Verdi estrena grandes óperas en Italia.', o: E6, a: 4, why: 'Siglo XIX.' }
  ], 'Pista');
};
})();
