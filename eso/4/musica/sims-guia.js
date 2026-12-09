/* Simuladores propios de Música (4.º ESO). El sonido se genera en el navegador con Web Audio. Se registran en window.AE_SIMS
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
var GRADOS = ['I', 'I', 'I', 'I', 'IV', 'IV', 'I', 'I', 'V', 'IV', 'I', 'V'];
S.blues = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('t', 'Tonalidad', ['Do', 'Fa', 'Sol', 'La', 'Mi']) + slider('b', 'tempo', 60, 160, 1, 100) + btn('▶ Escuchar los 12 compases', 'data-play') + '</div><div data-svg></div><div class="out" data-out></div>';
  var TON = [0, 5, 7, 9, 4];
  function acorde(gr, t) { return (t + { I: 0, IV: 5, V: 7 }[gr]) % 12; }
  function calc() { var t = TON[SV(root, 't')], g = ''; O(root, 'b', V(root, 'b') + ' ppm');
    GRADOS.forEach(function (gr, i) { var x = 10 + (i % 4) * 100, y = 10 + Math.floor(i / 4) * 48, c = gr === 'I' ? CSS.ac : gr === 'IV' ? CSS.c2 : CSS.c4;
      g += '<rect x="' + x + '" y="' + y + '" width="94" height="42" rx="6" fill="' + c + '" fill-opacity=".2" stroke="' + c + '"/>' + T(x + 47, y + 19, gr, c, 14, 'middle', 1) + T(x + 47, y + 35, NOM[acorde(gr, t)] + '7', CSS.fg, 11); });
    $(root, '[data-svg]').innerHTML = svgw(410, 160, g);
    $(root, '[data-out]').innerHTML = 'Tres acordes: <b>I</b> (' + NOM[t] + '), <b>IV</b> (' + NOM[(t + 5) % 12] + ') y <b>V</b> (' + NOM[(t + 7) % 12] + '), normalmente con séptima.<br>Cada fila son 4 compases: la letra suele seguir el esquema AAB (dos versos iguales y una respuesta).<br>' + NOAUDIO; }
  wire(root, calc);
  $(root, '[data-play]').addEventListener('click', function () { var t = TON[SV(root, 't')], p = 60 / V(root, 'b');
    GRADOS.forEach(function (gr, i) { var r = 48 + acorde(gr, t); for (var k = 0; k < 4; k++) { var t0 = (i * 4 + k) * p; [0, 4, 7, 10].forEach(function (s) { tono(frec(r + s), t0, p * .9, 'triangle', .06); }); tono(frec(r - 12 + (k % 2 ? 7 : 0)), t0, p * .9, 'sine', .2); } }); });
};

/* 8 · tempo y estilos */
var ESTILOS = [['Balada', 60, 80], ['Hip hop', 85, 100], ['Reguetón', 88, 100], ['Pop', 100, 130], ['House', 118, 130], ['Techno', 125, 145], ['Rock rápido / punk', 150, 200]];
S.bpm = function (root) { var toques = [];
  root.innerHTML += '<div class="ctl">' + btn('🥁 Toca aquí siguiendo el pulso', 'data-tap') + btn('Reiniciar', 'data-r') + slider('b', 'o elige un tempo (ppm)', 50, 200, 1, 120) + btn('▶ Oír ese tempo', 'data-play') + '</div><div class="out" data-out></div>';
  function mostrar(b, origen) { var e = ESTILOS.filter(function (s) { return b >= s[1] && b <= s[2]; }).map(function (s) { return s[0]; });
    $(root, '[data-out]').innerHTML = origen + ': <b>' + E(b, 0) + ' pulsos por minuto</b> · cada pulso dura ' + E(60000 / b, 0) + ' ms<br>Estilos que suelen usar este tempo: <b>' + (e.length ? e.join(', ') : 'ninguno de la lista') + '</b>' +
      '<br><span class="muted">Rangos orientativos: cada canción es distinta. Los programas de música (DAW) y los DJ usan los BPM para enlazar temas.</span>'; }
  wire(root, function () { O(root, 'b', V(root, 'b') + ' ppm'); mostrar(V(root, 'b'), 'Tempo elegido'); });
  $(root, '[data-tap]').addEventListener('click', function () { var t = Date.now(); if (toques.length && t - toques[toques.length - 1] > 2500) toques = []; toques.push(t); tono(1000, 0, .05, 'square', .1);
    if (toques.length > 2) { var d = (toques[toques.length - 1] - toques[0]) / (toques.length - 1); mostrar(60000 / d, 'Tu pulso (' + toques.length + ' toques)'); } else $(root, '[data-out]').innerHTML = 'Sigue tocando…'; });
  $(root, '[data-r]').addEventListener('click', function () { toques = []; $(root, '[data-out]').innerHTML = 'Toca al menos tres veces.'; });
  $(root, '[data-play]').addEventListener('click', function () { var p = 60 / V(root, 'b'); for (var k = 0; k < 8; k++) { bombo(k * p); if (k % 2) ruido(k * p, .12, .25, 2000); } });
};

/* 9 · palos del flamenco */
S.palos = function (root) {
  explorador(root, 'Palo', [
    ['Soleá', { c: '12 tiempos con acentos en 3, 6, 8, 10 y 12', k: 'solemne, hondo', o: 'Triana y Utrera (Sevilla), siglo XIX', d: 'Considerada «madre» de muchos cantes; de ella derivan la alegría y la bulería.' }],
    ['Bulería', { c: '12 tiempos, rápido', k: 'festivo, de fin de fiesta', o: 'Jerez de la Frontera', d: 'Permite mucha improvisación en el baile y la guitarra.' }],
    ['Alegrías', { c: '12 tiempos, en modo mayor', k: 'alegre, luminoso', o: 'Cádiz', d: 'Pertenece a las cantiñas; tiene una parte de baile llamada «silencio».' }],
    ['Seguiriya', { c: '12 tiempos agrupados en 2+2+3+3+2', k: 'trágico, muy profundo', o: 'Jerez, Cádiz, Triana', d: 'Uno de los cantes más antiguos y difíciles.' }],
    ['Tangos', { c: 'binario (4 tiempos)', k: 'rítmico, festivo', o: 'Cádiz, Triana, Málaga, Granada', d: 'Base de la rumba flamenca.' }],
    ['Fandango', { c: 'ternario (3 tiempos) en los de Huelva; libres en otros', k: 'variado', o: 'Huelva, Málaga y Andalucía oriental', d: 'De los fandangos derivan malagueñas, granaínas y los cantes de las minas.' }],
    ['Cantes de las minas', { c: 'libre (sin compás fijo)', k: 'dramático, narra la vida minera', o: 'La Unión y Cartagena (Región de Murcia), Linares, La Carolina', d: 'Taranta, cartagenera, minera y levantica. El Festival Internacional del Cante de las Minas se celebra en La Unión desde 1961.' }]
  ], [['c', 'Compás'], ['k', 'Carácter'], ['o', 'Origen'], ['d', 'Dato']]);
};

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
S.leitmotiv = function (root) {
  quiz(root, [
    { q: 'En una película suena la radio que escucha el protagonista en el coche. Es música…', o: ['diegética', 'extradiegética', 'incidental de fondo', 'publicitaria'], a: 0, why: 'Forma parte del mundo de la historia: los personajes la oyen.' },
    { q: 'La orquesta que acompaña una persecución y los personajes no oyen es música…', o: ['extradiegética', 'diegética', 'en directo', 'de librería'], a: 0, why: 'Está fuera de la historia: solo la oye el público.' },
    { q: 'Un tema musical asociado a un personaje que vuelve cada vez que aparece:', o: ['leitmotiv', 'jingle', 'ostinato', 'coda'], a: 0, why: 'Término de la ópera de Wagner, muy usado en el cine.' },
    { q: 'Melodía corta y pegadiza creada para un anuncio:', o: ['jingle', 'leitmotiv', 'banda sonora', 'sinfonía'], a: 0, why: 'Ayuda a recordar la marca.' },
    { q: 'En un videojuego, la música se acelera cuando se acaba el tiempo. Es música…', o: ['adaptativa o interactiva', 'diegética', 'de cabecera', 'en bucle fijo'], a: 0, why: 'Cambia según lo que pasa en el juego.' },
    { q: 'La música que imita exactamente cada movimiento en los dibujos animados se llama…', o: ['mickey-mousing', 'leitmotiv', 'jingle', 'playback'], a: 0, why: 'Cada salto o caída tiene su sonido.' },
    { q: 'Los efectos de sonido (pasos, puertas) creados en un estudio se llaman…', o: ['efectos de sala (foley)', 'jingles', 'leitmotiv', 'samples de voz'], a: 0, why: 'Se graban sincronizados con la imagen.' }
  ], 'Pregunta');
};

/* 12 · secuenciador de ritmos */
var PISTAS = [['Bombo', function (t) { bombo(t); }], ['Caja', function (t) { ruido(t, .15, .35, 1500); tono(190, t, .1, 'triangle', .15); }], ['Charles', function (t) { ruido(t, .05, .2, 7000); }], ['Palmas', function (t) { ruido(t, .1, .3, 1200); ruido(t + .012, .1, .25, 1200); }]];
var BASES = [['Rock básico', ['1000000010000000', '0000100000001000', '1010101010101010', '0000000000000000']], ['Pop bailable', ['1000100010001000', '0000100000001000', '0010001000100010', '0000100000001000']],
  ['Hip hop', ['1000000100100000', '0000100000001000', '1010101010101010', '0000000000000000']], ['Vacío', ['0000000000000000', '0000000000000000', '0000000000000000', '0000000000000000']]];
S.secuenciador = function (root) { var pat = BASES[0][1].map(function (r) { return r.split('').map(Number); }), timer = null;
  root.innerHTML += '<div class="ctl">' + sel('p', 'Base', BASES.map(function (b) { return b[0]; })) + slider('b', 'tempo', 70, 160, 1, 100) + btn('▶ Reproducir / ■ parar', 'data-play') + '</div><div data-grid></div><div class="out" data-out></div>';
  function draw() { var h = '<table style="border-collapse:collapse;margin:6px 0">';
    PISTAS.forEach(function (p, i) { h += '<tr><td style="padding:2px 8px;font-weight:700">' + p[0] + '</td>'; for (var k = 0; k < 16; k++) h += '<td><button type="button" data-c="' + i + '-' + k + '" style="width:22px;height:22px;border-radius:4px;border:1px solid var(--line);background:' + (pat[i][k] ? CSS.ac : (k % 4 ? 'transparent' : 'rgba(127,127,127,.18)')) + '"></button></td>'; h += '</tr>'; });
    $(root, '[data-grid]').innerHTML = h + '</table>';
    $$(root, '[data-c]').forEach(function (b) { b.addEventListener('click', function () { var a = b.getAttribute('data-c').split('-'); pat[+a[0]][+a[1]] ^= 1; draw(); }); }); }
  function info() { O(root, 'b', V(root, 'b') + ' ppm'); $(root, '[data-out]').innerHTML = '16 pasos = 1 compás de 4/4 (cada paso es una semicorchea). Pulsa las casillas para crear tu ritmo.<br>' + NOAUDIO; }
  $(root, '[data-k="p"]').addEventListener('input', function () { pat = BASES[SV(root, 'p')][1].map(function (r) { return r.split('').map(Number); }); draw(); });
  $(root, '[data-k="b"]').addEventListener('input', info);
  $(root, '[data-play]').addEventListener('click', function () { if (timer) { clearInterval(timer); timer = null; return; } var paso = 0;
    function tick() { pat.forEach(function (r, i) { if (r[paso]) PISTAS[i][1](0); }); paso = (paso + 1) % 16; }
    tick(); timer = setInterval(tick, 60000 / V(root, 'b') / 4); });
  draw(); info();
};

})();
