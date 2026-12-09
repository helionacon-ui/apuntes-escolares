/* Simuladores propios de Tecnología y Digitalización (3.º ESO). Se registran en window.AE_SIMS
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

/* 1 · planificador con camino crítico */
var TAREAS = [['A', 'Investigar', 3, []], ['B', 'Diseñar', 4, [0]], ['C', 'Comprar', 2, [1]], ['D', 'Programar', 4, [1]], ['E', 'Montar', 3, [2]], ['F', 'Probar', 2, [3, 4]]];
S.gantt = function (root) {
  root.innerHTML += '<div class="ctl">' + TAREAS.map(function (t, i) { return slider('d' + i, t[0] + ' ' + t[1] + ' (días)', 1, 8, 1, t[2]); }).join('') + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () {
    var d = TAREAS.map(function (t, i) { var v = V(root, 'd' + i); O(root, 'd' + i, v); return v; });
    var es = [], ef = [];
    TAREAS.forEach(function (t, i) { es[i] = t[3].reduce(function (m, j) { return Math.max(m, ef[j]); }, 0); ef[i] = es[i] + d[i]; });
    var fin = Math.max.apply(null, ef), lf = [], ls = [];
    for (var i = TAREAS.length - 1; i >= 0; i--) { var suc = []; TAREAS.forEach(function (t, k) { if (t[3].indexOf(i) >= 0) suc.push(k); });
      lf[i] = suc.length ? Math.min.apply(null, suc.map(function (k) { return ls[k]; })) : fin; ls[i] = lf[i] - d[i]; }
    var k = Math.min(24, 330 / fin), x0 = 110, g = '';
    for (var x = 0; x <= fin; x++) g += '<line x1="' + (x0 + x * k) + '" y1="18" x2="' + (x0 + x * k) + '" y2="' + (22 + 26 * TAREAS.length) + '" stroke="' + CSS.ln + '"/>' + (x % 2 === 0 ? T(x0 + x * k, 14, x, CSS.mu, 10) : '');
    TAREAS.forEach(function (t, i) { var y = 24 + i * 26, h = ls[i] - es[i], c = h === 0 ? CSS.c4 : CSS.ac;
      g += T(8, y + 14, t[0] + ' ' + t[1], CSS.fg, 12, 'start') + '<rect x="' + (x0 + es[i] * k) + '" y="' + y + '" width="' + (d[i] * k) + '" height="18" rx="4" fill="' + c + '" fill-opacity=".75"/>';
      if (h > 0) g += '<rect x="' + (x0 + ef[i] * k) + '" y="' + (y + 4) + '" width="' + (h * k) + '" height="10" rx="3" fill="none" stroke="' + CSS.ac + '" stroke-dasharray="3 2"/>'; });
    $(root, '[data-svg]').innerHTML = svgw(x0 + fin * k + 20, 30 + 26 * TAREAS.length, g);
    var crit = TAREAS.filter(function (t, i) { return ls[i] === es[i]; }).map(function (t) { return t[0]; });
    $(root, '[data-out]').innerHTML = 'Duración total: <b>' + fin + ' días</b> · Camino crítico: <b style="color:' + CSS.c4 + '">' + crit.join('-') + '</b><br>' +
      TAREAS.map(function (t, i) { return t[0] + ': empieza el día ' + es[i] + ', holgura ' + (ls[i] - es[i]); }).join(' · ') +
      '<br><span class="muted">Suma de todas las tareas: ' + d.reduce(function (a, b) { return a + b; }, 0) + ' días; el proyecto dura menos porque C y D van en paralelo.</span>'; });
};

/* 2 · escalas y formatos */
var ESC = [[1, 100], [1, 50], [1, 20], [1, 10], [1, 5], [1, 2], [1, 1], [2, 1], [5, 1], [10, 1]];
var FMT = [['A4', 210, 297], ['A3', 297, 420], ['A2', 420, 594]];
S.escala = function (root) {
  root.innerHTML += '<div class="ctl">' + inp('a', 'ancho real (mm)', 1600) + inp('b', 'alto real (mm)', 800) + sel('e', 'Escala', ESC.map(function (e) { return e[0] + ':' + e[1]; }), 3) + slider('m', 'margen (mm)', 0, 30, 5, 20) + '</div><div class="out" data-out></div>';
  wire(root, function () { var a = num(root, 'a'), b = num(root, 'b'), e = ESC[SV(root, 'e')], m = V(root, 'm'), f = e[0] / e[1];
    O(root, 'm', m + ' mm'); var da = a * f, db = b * f, big = Math.max(da, db), small = Math.min(da, db);
    var filas = FMT.map(function (F) { var W = F[1] - 2 * m, H = F[2] - 2 * m, cabe = big <= H && small <= W;
      return F[0] + ' (' + F[1] + ' × ' + F[2] + ') ' + ok(cabe) + (cabe ? ' cabe' : ' no cabe'); });
    var mejor = null; ESC.forEach(function (E2) { var g = E2[0] / E2[1]; if (Math.max(a, b) * g <= 297 - 2 * m && Math.min(a, b) * g <= 210 - 2 * m) mejor = E2; });
    $(root, '[data-out]').innerHTML = 'En el dibujo: <b>' + E(da, 1) + ' × ' + E(db, 1) + ' mm</b> (escala ' + e[0] + ':' + e[1] + (f < 1 ? ', reducción' : (f > 1 ? ', ampliación' : ', natural')) + ')<br>' + filas.join(' · ') +
      '<br>Escala normalizada más grande que cabe en un A4: <b>' + (mejor ? mejor[0] + ':' + mejor[1] : 'ninguna de la lista') + '</b><br><span class="muted">Recuerda: las cotas siempre indican la medida real (' + E(a, 0) + ' y ' + E(b, 0) + ').</span>'; });
};

/* 4 · impresión 3D */
S.impresion3d = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('x', 'largo (mm)', 10, 150, 1, 60) + slider('y', 'ancho (mm)', 10, 150, 1, 40) + slider('z', 'alto (mm)', 2, 120, 1, 20) +
    slider('r', 'relleno (%)', 0, 100, 5, 20) + slider('p', 'grosor de pared (mm)', .4, 3.2, .4, 1.2) + inp('c', 'precio bobina 1 kg (€)', 20) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var x = V(root, 'x'), y = V(root, 'y'), z = V(root, 'z'), r = V(root, 'r') / 100, p = V(root, 'p'), c = num(root, 'c');
    O(root, 'x', x + ' mm'); O(root, 'y', y + ' mm'); O(root, 'z', z + ' mm'); O(root, 'r', E(r * 100, 0) + ' %'); O(root, 'p', E(p, 1) + ' mm');
    var V0 = x * y * z, xi = Math.max(0, x - 2 * p), yi = Math.max(0, y - 2 * p), zi = Math.max(0, z - 2 * p), Vi = xi * yi * zi, Vimp = (V0 - Vi) + Vi * r;
    var masa = Vimp / 1000 * 1.24, coste = masa / 1000 * c, t = Vimp / 8 / 3600 * 1.3;
    var s = 140 / Math.max(x, y), g = '<rect x="20" y="10" width="' + x * s + '" height="' + y * s + '" fill="' + CSS.c2 + '" fill-opacity=".25" stroke="' + CSS.c2 + '" stroke-width="' + Math.max(1, p * s) + '"/>';
    for (var k = 1; k < 12 && r > 0; k++) { var step = Math.max(4, 40 * (1 - r) + 3); var xx = 20 + k * step; if (xx < 20 + x * s) g += '<line x1="' + xx + '" y1="10" x2="' + xx + '" y2="' + (10 + y * s) + '" stroke="' + CSS.c2 + '" stroke-opacity=".6"/>'; }
    $(root, '[data-svg]').innerHTML = svgw(200, 20 + y * s, g);
    $(root, '[data-out]').innerHTML = 'Volumen de la pieza: <b>' + E(V0 / 1000, 1) + ' cm³</b> · plástico depositado: <b>' + E(Vimp / 1000, 1) + ' cm³</b> (' + E(100 * Vimp / V0, 0) + ' %)<br>Masa de PLA (1,24 g/cm³): <b>' + E(masa, 1) + ' g</b> · coste del material: <b>' + E(coste, 2) + ' €</b><br>Tiempo aproximado: <b>' + (t < 1 ? E(t * 60, 0) + ' min' : E(t, 1) + ' h') + '</b>' +
      '<br><span class="muted">Estimación de bolsillo: supone un caudal de 8 mm³/s y un 30 % más por desplazamientos. El programa laminador da el valor real.</span>'; });
};

/* 5 · tren de engranajes */
S.transmision = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('z1', 'z₁ (motriz)', 8, 60, 1, 12) + slider('z2', 'z₂', 8, 80, 1, 30) + '<label><input type="checkbox" data-k="dos"> segunda pareja</label>' + slider('z3', 'z₃', 8, 60, 1, 12) + slider('z4', 'z₄', 8, 80, 1, 36) +
    slider('n', 'n motor (rpm)', 100, 3000, 10, 1500) + slider('P', 'potencia (W)', 10, 2000, 10, 250) + slider('eta', 'rendimiento por pareja (%)', 50, 100, 1, 96) + '</div><div class="out" data-out></div>';
  wire(root, function () { var z1 = V(root, 'z1'), z2 = V(root, 'z2'), z3 = V(root, 'z3'), z4 = V(root, 'z4'), n = V(root, 'n'), P = V(root, 'P'), eta = V(root, 'eta') / 100, dos = $(root, '[data-k="dos"]').checked;
    ['z1', 'z2', 'z3', 'z4'].forEach(function (k) { O(root, k, V(root, k)); }); O(root, 'n', n + ' rpm'); O(root, 'P', P + ' W'); O(root, 'eta', E(eta * 100, 0) + ' %');
    var i = z1 / z2 * (dos ? z3 / z4 : 1), et = dos ? eta * eta : eta, n2 = n * i, w1 = 2 * Math.PI * n / 60, w2 = 2 * Math.PI * n2 / 60, M1 = P / w1, M2 = P * et / w2;
    $(root, '[data-out]').innerHTML = 'i = ' + (dos ? '(' + z1 + '·' + z3 + ')/(' + z2 + '·' + z4 + ')' : z1 + '/' + z2) + ' = <b>' + E(i, 3) + '</b> → ' + (i < 1 ? 'reductor' : (i > 1 ? 'multiplicador' : 'transmisión 1:1')) +
      '<br>n salida = <b>' + E(n2, 1) + ' rpm</b> · sentido: ' + (dos ? 'el mismo que el motor' : 'contrario al motor') +
      '<br>Par motor = P/ω = ' + E(P, 0) + ' / ' + E(w1, 1) + ' = <b>' + E(M1, 2) + ' N·m</b> · par de salida = <b>' + E(M2, 2) + ' N·m</b><br>Rendimiento total ' + E(et * 100, 1) + ' % · potencia útil ' + E(P * et, 0) + ' W' +
      (dos ? '<br><span class="muted">z₂ y z₃ van en el mismo eje: giran a ' + E(n * z1 / z2, 1) + ' rpm.</span>' : ''); });
};

/* 7 · circuito mixto */
S.circuito = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('V', 'tensión V (V)', 1, 24, .5, 12) + slider('r1', 'R₁ en serie (Ω)', 1, 100, 1, 4) + slider('r2', 'R₂ (Ω)', 1, 100, 1, 6) + slider('r3', 'R₃ ∥ R₂ (Ω)', 1, 100, 1, 12) + '</div><div class="out" data-out></div>';
  wire(root, function () { var v = V(root, 'V'), r1 = V(root, 'r1'), r2 = V(root, 'r2'), r3 = V(root, 'r3');
    O(root, 'V', E(v, 1) + ' V'); O(root, 'r1', r1 + ' Ω'); O(root, 'r2', r2 + ' Ω'); O(root, 'r3', r3 + ' Ω');
    var rp = r2 * r3 / (r2 + r3), R = r1 + rp, I = v / R, v1 = I * r1, vp = I * rp, i2 = vp / r2, i3 = vp / r3;
    $(root, '[data-out]').innerHTML = 'R₂ ∥ R₃ = ' + r2 + '·' + r3 + '/(' + r2 + '+' + r3 + ') = <b>' + E(rp, 2) + ' Ω</b> · R total = <b>' + E(R, 2) + ' Ω</b><br>I = V/R = <b>' + E(I, 3) + ' A</b><br>' +
      tablaH(['V (V)', 'I (A)', 'P (W)'], [['R₁', E(v1, 2), E(I, 3), E(v1 * I, 2)], ['R₂', E(vp, 2), E(i2, 3), E(vp * i2, 2)], ['R₃', E(vp, 2), E(i3, 3), E(vp * i3, 2)], ['Total', E(v, 2), E(I, 3), E(v * I, 2)]]) +
      'Kirchhoff: V₁ + V₂ = ' + E(v1 + vp, 2) + ' V ' + ok(Math.abs(v1 + vp - v) < 1e-9) + ' · I₂ + I₃ = ' + E(i2 + i3, 3) + ' A ' + ok(Math.abs(i2 + i3 - I) < 1e-9); });
};

/* 6 · resistencia para un LED */
var LEDS = [['Rojo', 2.0, '#dc2626'], ['Amarillo', 2.1, '#ca8a04'], ['Verde', 2.2, '#16a34a'], ['Azul', 3.0, '#2563eb'], ['Blanco', 3.1, '#94a3b8']];
var SERIE = [100, 120, 150, 180, 220, 270, 330, 390, 470, 560, 680, 820, 1000, 1200, 1500];
S.led = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('c', 'LED', LEDS.map(function (l) { return l[0] + ' (' + E(l[1], 1) + ' V)'; })) + sel('v', 'Alimentación', ['3,3 V (placa)', '5 V (USB o placa)', '9 V (pila)', '12 V']) + slider('i', 'corriente deseada (mA)', 5, 25, 1, 15) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var l = LEDS[SV(root, 'c')], vs = [3.3, 5, 9, 12][SV(root, 'v')], i = V(root, 'i') / 1000; O(root, 'i', E(i * 1000, 0) + ' mA');
    var vr = vs - l[1];
    if (vr <= 0.2) { $(root, '[data-svg]').innerHTML = ''; $(root, '[data-out]').innerHTML = '<b style="color:' + CSS.c4 + '">Con ' + E(vs, 1) + ' V casi no queda tensión para la resistencia:</b> el LED ' + l[0].toLowerCase() + ' lucirá poco o nada. Usa una alimentación mayor.'; return; }
    var R = vr / i, Rn = SERIE.filter(function (r) { return r >= R; })[0] || 1500, ir = vr / Rn, P = vr * ir;
    var g = '<rect x="20" y="30" width="60" height="60" rx="6" fill="none" stroke="' + CSS.mu + '" stroke-width="2"/>' + T(50, 65, E(vs, 1) + ' V', CSS.fg, 13, 'middle', 1) +
      '<line x1="80" y1="45" x2="140" y2="45" stroke="' + CSS.fg + '" stroke-width="2"/><rect x="140" y="35" width="70" height="20" rx="3" fill="' + CSS.c3 + '" fill-opacity=".35" stroke="' + CSS.c3 + '"/>' + T(175, 30, Rn + ' Ω', CSS.fg, 12, 'middle', 1) +
      '<line x1="210" y1="45" x2="270" y2="45" stroke="' + CSS.fg + '" stroke-width="2"/><polygon points="270,32 270,58 296,45" fill="' + l[2] + '" fill-opacity="' + Math.min(1, .25 + ir * 40) + '" stroke="' + l[2] + '"/><line x1="296" y1="32" x2="296" y2="58" stroke="' + l[2] + '" stroke-width="2"/>' +
      '<line x1="296" y1="45" x2="330" y2="45" stroke="' + CSS.fg + '" stroke-width="2"/><line x1="330" y1="45" x2="330" y2="105" stroke="' + CSS.fg + '" stroke-width="2"/><line x1="330" y1="105" x2="50" y2="105" stroke="' + CSS.fg + '" stroke-width="2"/><line x1="50" y1="105" x2="50" y2="90" stroke="' + CSS.fg + '" stroke-width="2"/>' + T(283, 78, 'LED', CSS.mu, 11);
    $(root, '[data-svg]').innerHTML = svgw(350, 115, g);
    $(root, '[data-out]').innerHTML = 'Tensión en la resistencia: ' + E(vs, 1) + ' − ' + E(l[1], 1) + ' = <b>' + E(vr, 1) + ' V</b><br>R = V / I = ' + E(vr, 1) + ' / ' + E(i, 3) + ' = <b>' + E(R, 0) + ' Ω</b> → valor comercial superior: <b>' + Rn + ' Ω</b>' +
      '<br>Con ' + Rn + ' Ω circulan <b>' + E(ir * 1000, 1) + ' mA</b> y la resistencia disipa <b>' + E(P * 1000, 0) + ' mW</b> ' + (P > .25 ? chip('usa una de 0,5 W', CSS.c4) : chip('vale una de 1/4 W', CSS.c6)) +
      '<br><span class="muted">Sin resistencia, la corriente no tiene límite y el LED se quema. Se elige el valor comercial inmediatamente superior para no pasarse de corriente.</span>'; });
};

/* 9 · reglas de una casa domótica */
var SENS = [['luz exterior', ['de día', 'de noche']], ['presencia en el salón', ['nadie', 'alguien']], ['temperatura', ['< 19 °C', '19-26 °C', '> 26 °C']], ['ventana', ['cerrada', 'abierta']]];
S.domotica = function (root) {
  root.innerHTML += '<div class="ctl">' + SENS.map(function (s, i) { return sel('s' + i, s[0], s[1]); }).join('') + '</div><div class="out" data-out></div>';
  wire(root, function () { var luz = SV(root, 's0'), pres = SV(root, 's1'), t = SV(root, 's2'), ven = SV(root, 's3'), r = [];
    var lamp = luz === 1 && pres === 1, persiana = luz === 1 ? 'bajada' : (t === 2 ? 'a media altura (para que no entre calor)' : 'subida'),
      calef = t === 0 && ven === 0 && pres === 1, aire = t === 2 && ven === 0 && pres === 1;
    r.push(['SI es de noche Y hay alguien → enciende la lámpara', lamp]);
    r.push(['SI temperatura < 19 °C Y ventana cerrada Y hay alguien → calefacción', calef]);
    r.push(['SI temperatura > 26 °C Y ventana cerrada Y hay alguien → aire acondicionado', aire]);
    r.push(['SI ventana abierta → apaga la climatización y avisa al móvil', ven === 1]);
    $(root, '[data-out]').innerHTML = r.map(function (x) { return (x[1] ? chip('se cumple', CSS.c6) : chip('no', CSS.mu)) + ' ' + x[0]; }).join('<br>') +
      '<br><br><b>Estado de la casa:</b> lámpara ' + (lamp ? '💡 encendida' : 'apagada') + ' · persiana ' + persiana + ' · calefacción ' + (calef ? '🔥 encendida' : 'apagada') + ' · aire ' + (aire ? '❄️ encendido' : 'apagado') +
      '<br><span class="muted">Cada regla es un condicional SI… ENTONCES con condiciones unidas por Y. Los sensores dan las entradas; los actuadores (relés, motores) ejecutan las salidas.</span>'; });
};

/* 10 · bits, bytes y velocidad */
var ARCH = [['Mensaje de texto', 0.0002], ['Foto del móvil', 4], ['Canción (MP3)', 5], ['Vídeo de 1 minuto (HD)', 120], ['Película (HD)', 4000], ['Juego grande', 60000]];
S.binario = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('n', 'número decimal', 0, 255, 1, 77) + sel('a', 'Archivo', ARCH.map(function (a) { return a[0]; }), 3) + slider('v', 'velocidad de la conexión (Mb/s)', 1, 1000, 1, 100) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var n = V(root, 'n'), a = ARCH[SV(root, 'a')], v = V(root, 'v'); O(root, 'n', n); O(root, 'v', v + ' Mb/s');
    var bits = ('00000000' + n.toString(2)).slice(-8), g = '';
    for (var k = 0; k < 8; k++) { var on = bits[k] === '1', x = 10 + k * 52;
      g += '<rect x="' + x + '" y="8" width="44" height="40" rx="6" fill="' + (on ? CSS.ac : 'none') + '" fill-opacity=".8" stroke="' + CSS.ac + '"/>' + T(x + 22, 35, bits[k], on ? '#fff' : CSS.fg, 18, 'middle', 1) + T(x + 22, 66, Math.pow(2, 7 - k), CSS.mu, 11); }
    $(root, '[data-svg]').innerHTML = svgw(430, 74, g);
    var suma = []; for (k = 0; k < 8; k++) if (bits[k] === '1') suma.push(Math.pow(2, 7 - k));
    var s = a[1] * 8 / v, ts = s < 1 ? E(s * 1000, 0) + ' ms' : (s < 120 ? E(s, 1) + ' s' : (s < 7200 ? E(s / 60, 1) + ' min' : E(s / 3600, 1) + ' h'));
    $(root, '[data-out]').innerHTML = n + ' en binario (1 byte) = <b>' + bits + '</b> = ' + (suma.length ? suma.join(' + ') : '0') +
      '<br>' + a[0] + ': unos <b>' + E(a[1], a[1] < 1 ? 4 : 0) + ' MB</b> = ' + E(a[1] * 8, a[1] < 1 ? 4 : 0) + ' Mb → a ' + v + ' Mb/s tarda <b>' + ts + '</b>' +
      '<br><span class="muted">1 byte = 8 bits. Las velocidades de conexión se dan en megabits por segundo (Mb/s) y los archivos en megabytes (MB): divide entre 8. Tamaños orientativos.</span>'; });
};

/* 9 · traza de un programa */
var PROG = [
  ['Suma de 1 a n', ['s = 0', 'for i in range(1, n + 1):', '    s = s + i', 'print(s)'], function (n) { var s = 0, f = []; for (var i = 1; i <= n; i++) { s += i; f.push(['i = ' + i, 's = ' + s]); } return [f, s]; }],
  ['Factorial', ['f = 1', 'for i in range(2, n + 1):', '    f = f * i', 'print(f)'], function (n) { var p = 1, f = []; for (var i = 2; i <= n; i++) { p *= i; f.push(['i = ' + i, 'f = ' + p]); } return [f, p]; }],
  ['Pasar a binario', ['b = ""', 'while n > 0:', '    b = str(n % 2) + b', '    n = n // 2', 'print(b)'], function (n) { var b = '', f = []; if (n === 0) return [[], '(vacío)']; while (n > 0) { b = (n % 2) + b; n = Math.floor(n / 2); f.push(['resto ' + b[0], 'b = "' + b + '"', 'n = ' + n]); } return [f, b]; }],
  ['Collatz', ['pasos = 0', 'while n != 1:', '    if n % 2 == 0: n = n // 2', '    else: n = 3 * n + 1', '    pasos = pasos + 1', 'print(pasos)'], function (n) { var p = 0, f = []; if (n < 1) return [[], '—']; while (n !== 1 && p < 200) { n = n % 2 === 0 ? n / 2 : 3 * n + 1; p++; f.push(['paso ' + p, 'n = ' + n]); } return [f, p]; }]
];
S.traza = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('p', 'Programa', PROG.map(function (p) { return p[0]; })) + slider('n', 'n', 1, 30, 1, 6) + '</div><div class="out" data-out></div>';
  wire(root, function () { var p = PROG[SV(root, 'p')], n = V(root, 'n'); O(root, 'n', n); var r = p[2](n);
    var code = '<pre style="background:rgba(127,127,127,.1);padding:8px 10px;border-radius:6px;margin:4px 0">n = ' + n + '\n' + p[1].map(esc).join('\n') + '</pre>';
    var filas = r[0].slice(0, 40).map(function (f, i) { return '<tr><td style="padding:2px 8px;color:var(--muted)">' + (i + 1) + '</td>' + f.map(function (c) { return '<td style="padding:2px 10px;border-top:1px solid var(--line)">' + c + '</td>'; }).join('') + '</tr>'; }).join('');
    $(root, '[data-out]').innerHTML = code + '<b>Traza</b> (' + r[0].length + ' vueltas' + (r[0].length > 40 ? ', se muestran 40' : '') + '):<table style="border-collapse:collapse;font-size:.92em;margin:4px 0">' + filas + '</table>Salida: <b>' + r[1] + '</b>'; });
};

/* 10 · fuerza de una contraseña */
var SETS = [['minúsculas (26)', 26], ['mayúsculas (26)', 26], ['cifras (10)', 10], ['símbolos (32)', 32]];
S.clave = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('L', 'longitud', 4, 24, 1, 10) + SETS.map(function (s, i) { return '<label><input type="checkbox" data-k="s' + i + '"' + (i < 2 ? ' checked' : '') + '> ' + s[0] + '</label>'; }).join('') +
    '<label><input type="checkbox" data-k="fr"> frase de palabras al azar (lista de 7776)</label></div><div class="out" data-out></div>';
  wire(root, function () { var L = V(root, 'L'), fr = $(root, '[data-k="fr"]').checked, N = 0;
    SETS.forEach(function (s, i) { if ($(root, '[data-k="s' + i + '"]').checked) N += s[1]; });
    var bits = fr ? L * Math.log2(7776) : (N ? L * Math.log2(N) : 0);
    O(root, 'L', L + (fr ? ' palabras' : ' caracteres'));
    var seg = Math.pow(2, bits) / 2 / 1e10, t;
    if (seg < 1) t = 'menos de un segundo'; else if (seg < 3600) t = E(seg / 60, 1) + ' minutos'; else if (seg < 86400 * 365) t = E(seg / 86400, 1) + ' días'; else { var a = seg / (86400 * 365); t = a > 1e12 ? 'más de un billón de años' : E(a, 0) + ' años'; }
    var nivel = bits < 40 ? ['débil', CSS.c4] : (bits < 60 ? ['aceptable', CSS.c3] : (bits < 80 ? ['fuerte', CSS.c2] : ['muy fuerte', CSS.c6]));
    $(root, '[data-out]').innerHTML = (fr ? L + ' palabras · log₂ 7776 ≈ 12,9 bits cada una' : (N ? N + ' símbolos posibles · log₂ ' + N + ' ≈ ' + E(Math.log2(N), 2) + ' bits por carácter' : 'Marca algún tipo de carácter')) +
      '<br>Entropía: <b>' + E(bits, 1) + ' bits</b> → ' + chip(nivel[0], nivel[1]) + '<br>Fuerza bruta a 10 000 millones de intentos por segundo (de media, la mitad de las combinaciones): <b>' + t + '</b>' +
      '<br><span class="muted">Supone que la contraseña es aleatoria. Una palabra del diccionario o una fecha cae mucho antes. No escribas aquí ni en ningún sitio tus contraseñas reales.</span>'; });
};

/* 11 · termostato con histéresis */
S.termostato = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('c', 'consigna (°C)', 16, 26, .5, 21) + slider('h', 'histéresis ± (°C)', .1, 3, .1, 1) + slider('te', 'temperatura exterior (°C)', -2, 18, 1, 8) + slider('q', 'potencia del calefactor', 1, 5, 1, 3) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var c = V(root, 'c'), h = V(root, 'h'), te = V(root, 'te'), q = V(root, 'q');
    O(root, 'c', E(c, 1) + ' °C'); O(root, 'h', '± ' + E(h, 1) + ' °C'); O(root, 'te', te + ' °C'); O(root, 'q', q + ' kW');
    var T0 = te + 2, on = false, pts = [], cnt = 0, tOn = 0, dt = .25;
    for (var t = 0; t <= 180; t += dt) { if (T0 < c - h && !on) { on = true; cnt++; } if (T0 > c + h && on) { on = false; cnt++; } if (on) tOn += dt;
      T0 += dt * (.03 * (te - T0) + (on ? .2 * q : 0)); pts.push([t, T0, on]); }
    var P = Plot(440, 240, [0, 180], [Math.min(te, c - h) - 2, Math.max(c + h + 3, te + 2)], 34).axes();
    P.seg(0, c + h, 180, c + h, CSS.c4, 1, true).seg(0, c - h, 180, c - h, CSS.ac, 1, true);
    var d = ''; pts.forEach(function (p, i) { d += (i ? 'L' : 'M') + P.X(p[0]).toFixed(1) + ',' + P.Y(p[1]).toFixed(1); });
    P.s += '<path d="' + d + '" fill="none" stroke="' + CSS.c6 + '" stroke-width="2.5"/>';
    P.text(178, c + h + .5, 'apaga', CSS.c4, 'end').text(178, c - h - 1.3, 'enciende', CSS.ac, 'end');
    $(root, '[data-svg]').innerHTML = P.svg('Temperatura de la habitación durante 3 horas');
    var alcanza = pts.some(function (p) { return p[1] >= c - h; });
    $(root, '[data-out]').innerHTML = 'Conmutaciones en 3 h: <b>' + cnt + '</b> · calefactor encendido el <b>' + E(100 * tOn / 180, 0) + ' %</b> del tiempo · energía ≈ <b>' + E(q * tOn / 60, 1) + ' kWh</b>' +
      (alcanza ? '' : '<br><b style="color:' + CSS.c4 + '">El calefactor no tiene potencia suficiente para llegar a la consigna con ese frío.</b>') +
      '<br><span class="muted">Modelo sencillo (minutos en el eje horizontal). Menos histéresis: temperatura más estable pero más conmutaciones, que desgastan el relé.</span>'; });
};

/* 12 · consumo de una vivienda */
var APAR = [['Frigorífico (media)', 40, 24], ['Iluminación LED (6 × 8 W)', 48, 5], ['Televisor', 90, 3], ['Ordenador portátil', 50, 4], ['Lavadora', 900, .5], ['Horno', 2200, .3], ['Aire acondicionado', 1200, 3], ['Termo eléctrico', 1500, 2], ['Router y modo de espera', 25, 24]];
S.factura = function (root) {
  root.innerHTML += '<div class="ctl">' + APAR.map(function (a, i) { return slider('h' + i, a[0] + ' ' + a[1] + ' W, h/día', 0, 24, .1, a[2]); }).join('') + inp('pr', 'precio del kWh (€, orientativo)', 0.15) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var pr = num(root, 'pr'), tot = 0, pot = 0, kwh = [];
    APAR.forEach(function (a, i) { var h = V(root, 'h' + i); O(root, 'h' + i, E(h, 1) + ' h'); var e = a[1] * h * 30 / 1000; kwh.push(e); tot += e; if (h > 0) pot += a[1]; });
    var mx = Math.max.apply(null, kwh) || 1, g = '';
    APAR.forEach(function (a, i) { g += T(8, 18 + i * 22, a[0].split(' (')[0], CSS.fg, 11.5, 'start') + '<rect x="170" y="' + (6 + i * 22) + '" width="' + (kwh[i] / mx * 220) + '" height="16" rx="3" fill="' + CSS.c2 + '" fill-opacity=".7"/>' + T(176 + kwh[i] / mx * 220, 18 + i * 22, E(kwh[i], 1) + ' kWh', CSS.mu, 11, 'start'); });
    $(root, '[data-svg]').innerHTML = svgw(470, 12 + APAR.length * 22, g);
    var i0 = kwh.indexOf(mx);
    $(root, '[data-out]').innerHTML = 'Energía al mes (30 días): <b>' + E(tot, 1) + ' kWh</b> · término de energía ≈ <b>' + E(tot * pr, 2) + ' €</b><br>Lo que más pesa: <b>' + APAR[i0][0] + '</b> (' + E(100 * mx / tot, 0) + ' %)<br>Potencia si todo lo que se usa coincidiera: <b>' + E(pot / 1000, 2) + ' kW</b> ' +
      (pot > 4600 ? '→ con 4,6 kW contratados saltaría el limitador' : '→ cabe en 4,6 kW contratados') + '<br><span class="muted">Sin término de potencia, impuestos ni IVA. Precio orientativo: cámbialo por el de una factura real.</span>'; });
};

})();
