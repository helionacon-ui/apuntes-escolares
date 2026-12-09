/* Simuladores propios de Tecnología e Ingeniería I. Se registran en window.AE_SIMS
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

/* 3 · ensayo de tracción */
var CUR = [['Acero de construcción', 210000, 275, 430, .15, .25], ['Aluminio aleado', 70000, 240, 290, .08, .12], ['Cobre recocido', 115000, 70, 220, .35, .45], ['Fundición gris (frágil)', 100000, 200, 210, .006, .007]];
function curva(c, e) { var ey = c[2] / c[1]; if (e <= ey) return c[1] * e; if (e <= c[4]) { var u = (e - ey) / (c[4] - ey); return c[2] + (c[3] - c[2]) * (1 - (1 - u) * (1 - u)); }
  var v = (e - c[4]) / (c[5] - c[4]); return c[3] - (c[3] * .2) * v * v; }
S.traccion = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('m', 'Material', CUR.map(function (m) { return m[0]; })) + slider('p', 'posición en el ensayo (%)', 0, 100, .5, 35) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var c = CUR[SV(root, 'm')], p = V(root, 'p') / 100, ey = c[2] / c[1];
    var e = p < .2 ? ey * p / .2 : ey + (c[5] - ey) * (p - .2) / .8; O(root, 'p', E(p * 100, 0) + ' %');
    var P = Plot(440, 260, [0, c[5] * 1.05], [0, c[3] * 1.15], 40).axes();
    P.fn(function (x) { return x <= c[5] ? curva(c, x) : NaN; }, CSS.ac, 3, false, 0, c[5]);
    P.dot(e, curva(c, e), CSS.c4, 6); P.text(c[5] * .02, c[3] * 1.08, 'σ (MPa)', CSS.mu, 'start'); P.text(c[5], c[3] * .08, 'ε', CSS.mu, 'end');
    $(root, '[data-svg]').innerHTML = P.svg('Curva tensión-deformación');
    var zona = e <= ey ? 'elástica: al descargar, la probeta recupera su longitud' : (e <= c[4] ? 'plástica: deformación permanente con endurecimiento' : (e < c[5] ? 'estricción: la sección se reduce en una zona' : 'rotura'));
    $(root, '[data-out]').innerHTML = 'ε = <b>' + E(e * 100, 3) + ' %</b> · σ = <b>' + E(curva(c, e), 0) + ' MPa</b><br>Zona: <b>' + zona + '</b><br>E = ' + E(c[1] / 1000, 0) + ' GPa · límite elástico ' + c[2] + ' MPa · σR = ' + c[3] + ' MPa · alargamiento a rotura ≈ ' + E(c[5] * 100, 1) + ' %' +
      '<br><span class="muted">Curvas simplificadas. Fíjate en que la fundición rompe casi sin deformación plástica: es frágil.</span>'; });
};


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

/* 6 · biela-manivela */
S.biela = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('th', 'ángulo de la manivela (°)', 0, 360, 2, 50) + slider('r', 'radio de manivela r (mm)', 10, 60, 1, 40) + slider('L', 'longitud de biela L (mm)', 70, 200, 1, 120) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var th = V(root, 'th'), r = V(root, 'r'), L = V(root, 'L'), a = th * Math.PI / 180;
    O(root, 'th', th + '°'); O(root, 'r', r + ' mm'); O(root, 'L', L + ' mm');
    function X(t) { return r * Math.cos(t) + Math.sqrt(L * L - Math.pow(r * Math.sin(t), 2)); }
    var x = X(a), ox = 80, oy = 80, ax = ox + r * Math.cos(a), ay = oy - r * Math.sin(a);
    var g = '<circle cx="' + ox + '" cy="' + oy + '" r="' + r + '" fill="none" stroke="' + CSS.mu + '" stroke-dasharray="4 3"/>' +
      '<line x1="' + ox + '" y1="' + oy + '" x2="' + ax + '" y2="' + ay + '" stroke="' + CSS.c4 + '" stroke-width="5" stroke-linecap="round"/>' +
      '<line x1="' + ax + '" y1="' + ay + '" x2="' + (ox + x) + '" y2="' + oy + '" stroke="' + CSS.ac + '" stroke-width="4" stroke-linecap="round"/>' +
      '<rect x="' + (ox + L - r - 22) + '" y="' + (oy - 17) + '" width="' + (2 * r + 44) + '" height="34" fill="none" stroke="' + CSS.mu + '"/>' +
      '<rect x="' + (ox + x - 18) + '" y="' + (oy - 13) + '" width="36" height="26" rx="3" fill="' + CSS.c6 + '" fill-opacity=".35" stroke="' + CSS.c6 + '"/>';
    $(root, '[data-svg]').innerHTML = svgw(1.6 * (ox + L + r + 50), 1.6 * 160, '<g transform="scale(1.6)">' + g + '</g>');
    var P = Plot(440, 200, [0, 360], [L - r - 5, L + r + 5], 34).axes();
    P.fn(function (t) { return X(t * Math.PI / 180); }, CSS.c6, 2.5).dot(th, x, CSS.c4, 6);
    $(root, '[data-svg]').innerHTML += P.svg('Posición del émbolo según el ángulo');
    $(root, '[data-out]').innerHTML = 'Posición del émbolo desde el eje: <b>' + E(x, 1) + ' mm</b><br>Carrera = 2r = <b>' + 2 * r + ' mm</b> (entre ' + (L - r) + ' y ' + (L + r) + ' mm)' +
      '<br><span class="muted">La curva no es una sinusoide perfecta: con biela corta el émbolo tarda distinto en la mitad de ida que en la de vuelta.</span>'; });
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

/* 8 · motor de continua */
S.motorcc = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('V', 'tensión V (V)', 6, 48, 1, 24) + slider('I', 'corriente I (A)', .5, 20, .5, 5) + slider('ri', 'resistencia del inducido Ri (Ω)', .05, 2, .05, .4) + slider('pm', 'pérdidas mecánicas y hierro (W)', 0, 40, 1, 8) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var v = V(root, 'V'), I = V(root, 'I'), ri = V(root, 'ri'), pm = V(root, 'pm');
    O(root, 'V', v + ' V'); O(root, 'I', E(I, 1) + ' A'); O(root, 'ri', E(ri, 2) + ' Ω'); O(root, 'pm', pm + ' W');
    var Ep = v - ri * I, Pa = v * I, Pcu = ri * I * I, Pem = Ep * I, Pu = Pem - pm, eta = Pu / Pa;
    if (Ep <= 0 || Pu <= 0) { $(root, '[data-svg]').innerHTML = ''; $(root, '[data-out]').innerHTML = 'Con esa corriente la caída en el inducido (' + E(ri * I, 1) + ' V) se come toda la tensión: <b>el motor está bloqueado o sobrecargado</b>. Corriente de arranque: ' + E(v / ri, 1) + ' A.'; return; }
    var k = 300 / Pa, g = '', rows = [['Absorbida', Pa, CSS.ac], ['Cobre', Pcu, CSS.c4], ['Electromagnética', Pem, CSS.c3], ['Mecánicas', pm, CSS.c5], ['Útil', Pu, CSS.c6]];
    rows.forEach(function (r, i) { g += '<rect x="10" y="' + (8 + i * 26) + '" width="' + Math.max(1, r[1] * k) + '" height="20" rx="3" fill="' + r[2] + '" fill-opacity=".75"/>' + T(r[1] * k + 16, 23 + i * 26, r[0] + ' ' + E(r[1], 1) + ' W', CSS.fg, 11.5, 'start'); });
    $(root, '[data-svg]').innerHTML = svgw(460, 140, g);
    $(root, '[data-out]').innerHTML = 'E′ = V − Ri·I = <b>' + E(Ep, 2) + ' V</b><br>P absorbida = <b>' + E(Pa, 1) + ' W</b> · P cobre = ' + E(Pcu, 1) + ' W · P útil = <b>' + E(Pu, 1) + ' W</b> · η = <b>' + E(eta * 100, 1) + ' %</b>' +
      '<br>Corriente de arranque (E′ = 0): <b>' + E(v / ri, 1) + ' A</b>, ' + E(v / ri / I, 1) + ' veces la de trabajo.<br><span class="muted">La velocidad es proporcional a E′: si la carga pide más corriente, E′ baja y el motor gira algo más despacio.</span>'; });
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
