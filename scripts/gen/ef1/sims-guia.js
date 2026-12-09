/* Simuladores propios de Educación Física (1.º Bachillerato). Se registran en window.AE_SIMS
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

function eur(v, d) { return E(v, d === undefined ? 2 : d) + ' €'; }
/* ordenar hechos: E [[hecho, fecha, nota]] en orden cronológico */
function ordena(root, E, intro, pasos) {
  var d = document.createElement('div'); root.appendChild(d); var k, fallos;
  d.innerHTML = '<p class="muted">' + (intro || 'Pulsa los hechos del más antiguo al más reciente.') + '</p><div data-b></div><div class="out" data-out></div>' + btn('Barajar de nuevo', 'data-r');
  function start() { k = 0; fallos = 0; var orden = E.map(function (x, i) { return i; }).sort(function () { return Math.random() - .5; });
    $(d, '[data-b]').innerHTML = orden.map(function (i) { return btn(esc(E[i][0]), 'data-i="' + i + '"'); }).join('');
    $(d, '[data-out]').innerHTML = pasos ? 'Empieza por el primer paso.' : 'Empieza por el más antiguo.';
    $$(d, '[data-i]').forEach(function (b) { b.addEventListener('click', function () { var i = +b.getAttribute('data-i');
      if (i === k) { b.disabled = true; b.innerHTML = (k + 1) + '. ' + esc(E[i][0]) + ' <span class="muted">(' + E[i][1] + ')</span>'; b.style.borderColor = CSS.c6; k++;
        $(d, '[data-out]').innerHTML = (k === E.length ? '✓ <b>¡Completo!</b> Errores: ' + fallos + '. ' : '✓ ') + (E[i][2] || ''); }
      else { fallos++; $(d, '[data-out]').innerHTML = '✗ «' + esc(E[i][0]) + (pasos ? '» es el paso ' : '» fue en ') + E[i][1] + ': todavía no toca.'; } }); }); }
  $(d, '[data-r]').addEventListener('click', start); start();
}


/* 1 · mi semana activa */
var DIAS = ['L', 'M', 'X', 'J', 'V', 'S', 'D'];
S.minutos = function (root) {
  var h = '<p class="muted">Minutos de actividad moderada o vigorosa y horas sentado (fuera de dormir) cada día.</p><div class="ctl">';
  DIAS.forEach(function (d, i) { h += inp('m' + i, d + ' min', [30, 60, 20, 60, 30, 90, 0][i]); });
  h += '</div><div class="ctl">' + slider('s', 'horas sentado al día (media)', 2, 14, .5, 8) + slider('f', 'días con fuerza o actividad vigorosa', 0, 7, 1, 2) + '</div><div data-svg></div><div class="out" data-out></div>';
  root.innerHTML += h;
  wire(root, function () { var m = DIAS.map(function (_, i) { return Math.max(0, num(root, 'm' + i)); }), tot = m.reduce(function (a, b) { return a + b; }, 0), med = tot / 7, s = V(root, 's'), f = V(root, 'f');
    O(root, 's', E(s, 1) + ' h'); O(root, 'f', f);
    var mx = Math.max(90, Math.max.apply(null, m)) * 1.1, b = '';
    m.forEach(function (v, i) { var x = 40 + i * 55, hh = 150 * v / mx; b += '<rect x="' + x + '" y="' + (170 - hh) + '" width="36" height="' + hh + '" fill="' + (v >= 60 ? CSS.c6 : CSS.c3) + '" opacity=".75"/>' + T(x + 18, 186, DIAS[i], CSS.fg, 12) + T(x + 18, 165 - hh, v, CSS.fg, 11); });
    var y60 = 170 - 150 * 60 / mx; b += '<line x1="30" x2="430" y1="' + y60 + '" y2="' + y60 + '" stroke="' + CSS.c4 + '" stroke-dasharray="5 4" stroke-width="2"/>' + T(432, y60 + 4, '60', CSS.c4, 11, 'start');
    $(root, '[data-svg]').innerHTML = svgw(460, 195, b);
    $(root, '[data-out]').innerHTML = 'Total semanal: <b>' + tot + ' min</b> · media diaria: <b>' + E(med, 0) + ' min</b> ' + ok(med >= 60) + ' (recomendado: media de 60)' +
      '<br>Días de fuerza o vigorosa: <b>' + f + '</b> ' + ok(f >= 3) + ' (recomendado: al menos 3)' +
      '<br>Tiempo sentado: <b>' + E(s, 1) + ' h/día</b> ' + (s > 8 ? '<span style="color:var(--c4)">· muy alto: añade pausas activas cada hora</span>' : '· intenta romperlo con pausas activas') +
      (med < 60 ? '<br><span class="muted">Te faltan unos ' + E(Math.max(0, 420 - tot), 0) + ' min a la semana: por ejemplo, ' + E(Math.ceil(Math.max(0, 420 - tot) / 7), 0) + ' min más al día.</span>' : ''); });
};

/* 2 · supercompensación */
S.supercomp = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('d', 'días entre sesiones', 1, 6, 1, 2) + slider('c', 'carga de cada sesión', 1, 3, 1, 2) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var d = V(root, 'd'), c = V(root, 'c'); O(root, 'd', d); O(root, 'c', ['', 'suave', 'media', 'alta'][c]);
    /* modelo didáctico por reglas: cada sesión fatiga (bajada) y, con la recuperación adecuada, deja una ganancia */
    var rec = c, dias = 28, G = d < rec ? -0.3 * c : (d <= rec + 2 ? 0.5 : 0.06), B = 0, pts = [], s0 = 0;
    for (var t = 0; t <= dias * 4; t++) { var day = t / 4;
      if (day - s0 >= d && day < dias - 1) { s0 += d; B += G; }
      var dt = day - s0, up = 1 - Math.exp(-dt / (0.5 * rec)), fat = 0.8 * c * Math.exp(-dt / (0.35 * rec)), gain = Math.max(G, 0) * up + (G < 0 ? G * up : 0);
      if (G > 0 && d > rec + 2 && dt > rec) gain *= 0.25 + 0.75 * Math.exp(-(dt - rec) / 2);
      pts.push([day, B + gain - fat]); }
    var lo = Math.min(-2, Math.min.apply(null, pts.map(function (p) { return p[1]; }))), hi = Math.max(2, Math.max.apply(null, pts.map(function (p) { return p[1]; })));
    var P = Plot(460, 230, [0, dias], [lo * 1.1, hi * 1.1], 40).axes();
    P.fn(function (x) { var k = Math.min(pts.length - 1, Math.round(x * 4)); return pts[k][1]; }, CSS.ac, 3).seg(0, 0, dias, 0, CSS.mu, 1, true).text(dias, 0, 'días →', CSS.mu, 'end').text(0.4, hi * 1.05, 'nivel de forma', CSS.mu, 'start');
    $(root, '[data-svg]').innerHTML = P.svg('Nivel de forma (modelo didáctico)');
    $(root, '[data-out]').innerHTML = (d < rec ? '⚠ <b>Poca recuperación</b> para esa carga: la fatiga se acumula y el nivel baja (riesgo de sobreentrenamiento).' :
      d > rec + 2 ? 'Los estímulos llegan <b>demasiado tarde</b>: lo ganado se pierde entre sesiones y apenas progresas.' : '✓ <b>Buena combinación</b>: entrenas cerca del pico de supercompensación y el nivel sube poco a poco.') +
      '<br><span class="muted">Modelo simplificado para entender la idea, no para planificar con precisión. Cuanto más dura la sesión, más recuperación necesita.</span>'; });
};

/* 3 · zonas de FC */
S.zonas = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('e', 'edad', 12, 70, 1, 17) + slider('r', 'FC de reposo', 40, 100, 1, 65) + sel('f', 'Fórmula FC máx', ['220 − edad', '208 − 0,7 · edad']) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var e = V(root, 'e'), r = V(root, 'r'), fm = SV(root, 'f') ? Math.round(208 - 0.7 * e) : 220 - e, R = fm - r; O(root, 'e', e); O(root, 'r', r);
    var Z = [[50, 60, 'suave', CSS.c6], [60, 70, 'aeróbica', CSS.c3], [70, 80, 'intensa', CSS.ac], [80, 90, 'umbral', CSS.c5], [90, 100, 'máxima', CSS.c4]], b = '';
    var X = function (v) { return 20 + 420 * (v - r - R / 2) / (fm - r - R / 2); };
    Z.forEach(function (z) { var a = r + z[0] / 100 * R, c = r + z[1] / 100 * R; b += '<rect x="' + X(a) + '" y="30" width="' + (X(c) - X(a)) + '" height="44" fill="' + z[3] + '" opacity=".55"/>' + T((X(a) + X(c)) / 2, 22, z[2], CSS.fg, 10.5) + T(X(a), 92, Math.round(a), CSS.fg, 11); });
    b += T(440, 92, fm, CSS.fg, 11, 'end');
    $(root, '[data-svg]').innerHTML = svgw(460, 100, b);
    $(root, '[data-out]').innerHTML = 'FC máx estimada: <b>' + fm + '</b> · reserva: <b>' + R + '</b><br>' + tablaH(['% reserva', 'pulsaciones/min'], Z.map(function (z) { return [z[2], z[0] + '-' + z[1] + ' %', Math.round(r + z[0] / 100 * R) + ' – ' + Math.round(r + z[1] / 100 * R)]; }).map(function (q) { return [q[0], q[1], '<b>' + q[2] + '</b>']; })) +
      '<span class="muted">Estimaciones de población: tu FC máxima real puede variar. Si notas mareo o dolor en el pecho, para.</span>'; });
};

/* 4 · circuito */
var EST = [['Sentadillas', 'piernas', 'rodillas alineadas con los pies, espalda neutra'], ['Zancadas', 'piernas', 'rodilla de atrás hacia el suelo, tronco recto'], ['Flexiones', 'empuje', 'cuerpo en bloque; rodillas apoyadas si hace falta'],
  ['Fondos en banco', 'empuje', 'banco estable, codos hacia atrás'], ['Remo con goma', 'tracción', 'escápulas juntas, sin tirar con el cuello'], ['Plancha', 'core', 'no hundas la cadera; respira'],
  ['Plancha lateral', 'core', 'cuerpo alineado de cabeza a pies'], ['Puente de glúteo', 'piernas', 'aprieta glúteos arriba, sin arquear la lumbar'], ['Skipping', 'cardio', 'brazos acompañan, apoyo en metatarso'], ['Saltos a la comba', 'cardio', 'saltos bajos y suaves']];
S.circuito = function (root) {
  root.innerHTML += '<div class="ctl">' + EST.map(function (e, i) { return '<label><input type="checkbox" data-e="' + i + '"' + (i < 6 ? ' checked' : '') + '> ' + e[0] + '</label>'; }).join(' ') + '</div><div class="ctl">' +
    slider('w', 'trabajo (s)', 15, 60, 5, 30) + slider('p', 'pausa (s)', 10, 60, 5, 20) + slider('v', 'vueltas', 1, 4, 1, 3) + slider('r', 'descanso entre vueltas (s)', 30, 180, 15, 90) + '</div><div class="out" data-out></div>';
  function calc() { var on = $$(root, '[data-e]').filter(function (c) { return c.checked; }).map(function (c) { return EST[+c.getAttribute('data-e')]; }),
      w = V(root, 'w'), p = V(root, 'p'), v = V(root, 'v'), r = V(root, 'r'); O(root, 'w', w); O(root, 'p', p); O(root, 'v', v); O(root, 'r', r);
    var n = on.length, dur = v * n * (w + p) + (v - 1) * r, g = {}; on.forEach(function (e) { g[e[1]] = (g[e[1]] || 0) + 1; });
    var falta = ['piernas', 'empuje', 'tracción', 'core'].filter(function (k) { return !g[k]; });
    $(root, '[data-out]').innerHTML = n ? 'Estaciones: <b>' + n + '</b> · duración: <b>' + Math.floor(dur / 60) + ' min ' + (dur % 60) + ' s</b> · densidad ' + w + ':' + p +
      '<br>Grupos: ' + Object.keys(g).map(function (k) { return chip(k + ' ×' + g[k], CSS.c3); }).join('') + (falta.length ? '<br>⚠ Falta trabajo de: <b>' + falta.join(', ') + '</b>' : '<br>✓ Circuito equilibrado') +
      '<br><b>Técnica:</b><ul style="margin:4px 0">' + on.map(function (e) { return '<li>' + e[0] + ': ' + e[2] + '</li>'; }).join('') + '</ul><span class="muted">Calienta antes y termina con vuelta a la calma.</span>' : 'Elige al menos una estación.'; }
  $$(root, 'input').forEach(function (i) { i.addEventListener('input', calc); i.addEventListener('change', calc); }); calc();
};

/* 5 · calentamiento */
S.calentamiento = function (root) {
  ordena(root, [['Trote suave', '1', 'Activación cardiovascular.'], ['Movilidad articular', '2', 'Tobillos, rodillas, caderas, hombros…'], ['Estiramientos dinámicos y skipping', '3', 'Movimientos amplios y controlados.'],
    ['Gestos específicos del deporte', '4', 'Pases, botes, tiros a ritmo creciente.'], ['Aceleraciones cortas', '5', 'Cerca de la intensidad de la actividad.'], ['Actividad principal', '6', 'El partido o la sesión.'],
    ['Trote o caminar suave', '7', 'La frecuencia cardiaca baja poco a poco.'], ['Estiramientos estáticos suaves', '8', '20-30 s sin rebotes.'], ['Respiración y reflexión', '9', 'Hidratación y comentario de la sesión.']],
    'Pulsa las fases en el orden correcto: calentamiento, actividad principal y vuelta a la calma.', true);
};

/* 6 · FITT */
S.fitt = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('f', 'F · días de aeróbico por semana', 0, 7, 1, 3) + slider('t', 'T · minutos por sesión', 10, 120, 5, 40) + slider('i', 'I · esfuerzo percibido (0-10)', 1, 10, 1, 6) +
    slider('fz', 'días de fuerza', 0, 7, 1, 2) + slider('o', 'minutos activos diarios fuera del deporte', 0, 90, 5, 20) + '</div><div class="out" data-out></div>';
  wire(root, function () { var f = V(root, 'f'), t = V(root, 't'), i = V(root, 'i'), fz = V(root, 'fz'), o = V(root, 'o');
    O(root, 'f', f); O(root, 't', t); O(root, 'i', i); O(root, 'fz', fz); O(root, 'o', o);
    var mv = (i >= 4 ? f * t : 0) + o * 7, carga = f * t * i, med = mv / 7;
    $(root, '[data-out]').innerHTML = 'Carga semanal (RPE × min): <b>' + carga + '</b> unidades<br>Minutos moderados-vigorosos: <b>' + mv + '</b> · media diaria <b>' + E(med, 0) + '</b> ' + ok(med >= 60) +
      '<br>Fuerza: <b>' + fz + ' días</b> ' + ok(fz >= 3) + (i < 4 ? '<br>⚠ Con RPE menor de 4 la actividad es ligera: no cuenta como moderada.' : '') + (i >= 9 && f >= 5 ? '<br>⚠ Mucha intensidad muchos días: incluye sesiones suaves y descanso.' : '') +
      (f + fz > 0 && 7 - Math.max(f, fz) < 1 ? '<br>⚠ Deja al menos un día de descanso o actividad suave.' : '') +
      '<br><span class="muted">Para progresar, sube la carga semanal de forma gradual (como referencia, no más de un 10 % de golpe).</span>'; });
};

/* 7 · mitos */
S.mitos = function (root) {
  var Z = ['Mito', 'Realidad'];
  quiz(root, [
    { q: 'Sudar mucho con ropa de plástico ayuda a adelgazar.', o: Z, a: 0, why: 'Se pierde agua, no grasa, y aumenta el riesgo de golpe de calor.' },
    { q: 'Para actividades de menos de una hora, el agua suele bastar.', o: Z, a: 1, why: 'Las isotónicas son para esfuerzos largos e intensos.' },
    { q: 'Las bebidas energéticas son buenas para rendir en clase y en el deporte.', o: Z, a: 0, why: 'Tienen mucha cafeína y azúcar: no se recomiendan en adolescentes.' },
    { q: 'Dormir poco empeora el rendimiento y aumenta el riesgo de lesión.', o: Z, a: 1, why: 'El sueño es parte de la recuperación.' },
    { q: 'Para ganar músculo a tu edad hacen falta suplementos de proteína.', o: Z, a: 0, why: 'Con una dieta variada y suficiente basta.' },
    { q: 'Saltarse el desayuno antes de entrenar mejora el rendimiento.', o: Z, a: 0, why: 'Falta energía; mejor algo ligero.' },
    { q: 'La dieta mediterránea es un modelo saludable.', o: Z, a: 1, why: 'Verduras, legumbres, aceite de oliva, fruta, pescado.' },
    { q: 'Un alimento «light» adelgaza por sí solo.', o: Z, a: 0, why: 'Solo tiene menos de algún componente.' },
    { q: 'Hay que beber también después del ejercicio para reponer líquidos.', o: Z, a: 1, why: 'Antes, durante y después.' }], 'Afirmación');
};

/* 8 · RCP */
S.rcp = function (root) {
  ordena(root, [['Comprobar que la zona es segura', '1', 'Proteger.'], ['Hablarle y tocarle los hombros', '2', '¿Responde?'], ['Abrir la vía aérea y mirar si respira con normalidad (10 s)', '3', 'Las boqueadas no son respiración normal.'],
    ['Llamar al 112 y pedir un DEA', '4', 'Altavoz del móvil.'], ['30 compresiones en el centro del pecho', '5', '5-6 cm, 100-120/min.'], ['2 insuflaciones (o seguir solo con compresiones)', '6', 'Si sabes hacerlas.'],
    ['Encender el DEA y seguir sus instrucciones', '7', 'Sin dejar de comprimir mientras se prepara.']], 'Ordena los pasos del soporte vital básico.', true);
  var d = document.createElement('div'); d.style.marginTop = '14px'; root.appendChild(d);
  d.innerHTML = '<div class="ctl">' + slider('b', 'ritmo (por minuto)', 60, 140, 5, 110) + btn('▶ Iniciar / parar', 'data-go') + '</div><div data-p style="text-align:center"></div><div class="out" data-o2></div>';
  var timer = null, n = 0;
  function show(on) { $(d, '[data-p]').innerHTML = svgw(200, 120, '<circle cx="100" cy="60" r="' + (on ? 48 : 30) + '" fill="' + CSS.c4 + '" opacity="' + (on ? .85 : .35) + '"/>' + T(100, 66, n, '#fff', 20, 'middle', true)); }
  function info() { var b = V(d, 'b'); O(d, 'b', b); $(d, '[data-o2]').innerHTML = (b >= 100 && b <= 120 ? '✓ Ritmo correcto (100-120).' : '⚠ Fuera del rango recomendado de 100-120 por minuto.') + ' 30 compresiones a este ritmo duran ' + E(30 / b * 60, 1) + ' s.'; }
  $(d, '[data-k="b"]').addEventListener('input', function () { info(); if (timer) { clearInterval(timer); timer = null; $(d, '[data-go]').click(); } });
  $(d, '[data-go]').addEventListener('click', function () { if (timer) { clearInterval(timer); timer = null; return; } n = 0;
    timer = setInterval(function () { n = n % 30 + 1; show(true); setTimeout(function () { show(false); }, 120); }, 60000 / V(d, 'b')); });
  show(false); info();
};

/* 9 · táctica */
S.tactica = function (root) {
  quiz(root, [
    { q: 'Tu compañero con balón está presionado y tú estás tapado detrás de un rival.', o: ['Desmarcarte a un espacio libre para ofrecer pase', 'Quedarte quieto', 'Pedir el balón a gritos sin moverte', 'Ir también hacia el balón'], a: 0, why: 'Desmarque y apoyo.' },
    { q: 'Tu equipo pierde el balón en campo contrario.', o: ['Presionar al poseedor o replegarse rápido', 'Protestar al árbitro', 'Esperar en ataque', 'Pararse a descansar'], a: 0, why: 'Transición defensiva.' },
    { q: 'En bádminton, el rival está junto a la red.', o: ['Enviar el volante al fondo de su campo', 'Dejarlo corto junto a la red', 'Golpear a su cuerpo con fuerza', 'Fallar a propósito'], a: 0, why: 'Envía el móvil lejos del rival.' },
    { q: 'Atacáis y todo tu equipo está en el centro del campo.', o: ['Abrirte a la banda para dar amplitud', 'Meterte también en el centro', 'Volver a defender', 'Sentarte'], a: 0, why: 'Amplitud.' },
    { q: 'Defensa en zona y un rival entra por tu lado con ventaja.', o: ['Ayudar a tu compañero y cerrar la línea de pase', 'Dejarle pasar', 'Hacer una falta violenta', 'Mirar'], a: 0, why: 'Ayudas defensivas.' },
    { q: 'Voleibol: el balón viene alto y fácil al segundo toque.', o: ['El colocador lo pone para que ataque un compañero', 'Pasarlo directamente de cualquier manera', 'Dejarlo caer', 'Golpearlo fuera'], a: 0, why: 'Recepción, colocación, ataque.' },
    { q: 'Te quedan 2 rivales delante y un compañero libre a tu lado.', o: ['Pasar al compañero libre', 'Intentar regatear a los dos', 'Parar el juego', 'Tirar desde lejísimos'], a: 0, why: 'Aprovechar la superioridad.' }], 'Situación');
};

/* 10 · metrónomo de ochos */
S.ritmo = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('b', 'tempo (bpm)', 60, 160, 2, 120) + btn('▶ Iniciar / parar', 'data-go') + '</div><div data-v></div><div class="out" data-out></div>';
  var timer = null, k = -1;
  function draw() { var c = ''; for (var i = 0; i < 8; i++) { var x = 30 + i * 52, on = i === k, fuerte = i === 0 || i === 4;
      c += '<circle cx="' + x + '" cy="45" r="' + (on ? 22 : fuerte ? 16 : 12) + '" fill="' + (fuerte ? CSS.ac : CSS.c3) + '" opacity="' + (on ? .95 : .35) + '"/>' + T(x, 50, i + 1, on ? '#fff' : CSS.fg, 14, 'middle', true); }
    $(root, '[data-v]').innerHTML = svgw(440, 90, c); }
  function info() { var b = V(root, 'b'); O(root, 'b', b); $(root, '[data-out]').innerHTML = 'Un pulso cada ' + E(60 / b, 2) + ' s · una frase de 8 tiempos dura <b>' + E(480 / b, 1) + ' s</b> · 4 ochos ≈ ' + E(1920 / b, 0) + ' s.'; }
  $(root, '[data-k="b"]').addEventListener('input', function () { info(); if (timer) { clearInterval(timer); timer = null; $(root, '[data-go]').click(); } });
  $(root, '[data-go]').addEventListener('click', function () { if (timer) { clearInterval(timer); timer = null; k = -1; draw(); return; }
    timer = setInterval(function () { k = (k + 1) % 8; draw(); }, 60000 / V(root, 'b')); });
  draw(); info();
};

/* 11 · escala */
S.escala = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('e', 'Escala', ['1:10 000', '1:25 000', '1:50 000']) + inp('c', 'distancia medida en el mapa (cm)', 8) + inp('s', 'desnivel de subida (m)', 300) + slider('v', 'velocidad en llano (km/h)', 3, 6, .5, 4) + '</div><div class="out" data-out></div>';
  wire(root, function () { var e = [10000, 25000, 50000][SV(root, 'e')], c = Math.max(0, num(root, 'c')), s = Math.max(0, num(root, 's')), v = V(root, 'v'); O(root, 'v', E(v, 1));
    var km = c * e / 100000, tl = km / v, ts = s / 400, tt = tl + ts, h = Math.floor(tt), m = Math.round((tt - h) * 60);
    $(root, '[data-out]').innerHTML = '1 cm del mapa = <b>' + E(e / 100, 0) + ' m</b><br>Distancia real: <b>' + E(km, 2) + ' km</b><br>Tiempo en llano: ' + E(tl, 2) + ' h · por la subida: ' + E(ts, 2) + ' h<br><b>Tiempo estimado: ' + h + ' h ' + m + ' min</b> sin paradas' +
      '<br><span class="muted">Estimación orientativa (unos 400 m de subida por hora). Con calor, grupo numeroso o terreno difícil, cuenta más tiempo.</span>'; });
};

/* 12 · juego limpio */
S.juegolimpio = function (root) {
  quiz(root, [
    { q: 'Un rival se lesiona mientras tu equipo ataca.', o: ['Echar el balón fuera para que lo atiendan', 'Aprovechar para marcar', 'Seguir como si nada', 'Reírte'], a: 0, why: 'Deportividad por encima del resultado.' },
    { q: 'Tu equipo pierde y un compañero culpa a gritos al portero.', o: ['Calmarle y recordar que se gana y se pierde en equipo', 'Unirte a las críticas', 'Irte del campo', 'Ignorarlo todo'], a: 0, why: 'Gestión emocional y cohesión.' },
    { q: 'En clase, siempre se pasan el balón entre los mismos.', o: ['Proponer una regla: todos deben tocar el balón antes de tirar', 'Dejarlo así', 'Jugar solo con los buenos', 'No participar'], a: 0, why: 'Inclusión.' },
    { q: 'Desde la grada alguien insulta al árbitro.', o: ['No seguirle y, si es posible, pedirle respeto', 'Insultar también', 'Grabarlo para reírse', 'Aplaudirle'], a: 0, why: 'El insulto no es parte del deporte.' },
    { q: 'Te sientes muy nervioso antes de una prueba.', o: ['Respirar despacio y centrarte en tu primer objetivo', 'Pensar en todo lo que puede salir mal', 'No presentarte', 'Tomar una bebida energética'], a: 0, why: 'Autorregulación.' },
    { q: 'Se forma un equipo mixto y alguien dice que las chicas no saben jugar.', o: ['Rebatir el estereotipo y repartir juego por igual', 'Darle la razón', 'Separar por sexos', 'No decir nada nunca'], a: 0, why: 'Igualdad.' },
    { q: 'Ganas el partido.', o: ['Celebrarlo y saludar al rival', 'Burlarte del rival', 'Irte sin saludar', 'Presumir en redes humillando al otro equipo'], a: 0, why: 'Saber ganar.' }], 'Situación');
};

})();
