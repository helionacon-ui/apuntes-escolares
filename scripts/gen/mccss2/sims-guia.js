/* Simuladores propios de Matemáticas Aplicadas a las CC. SS. II. Se registran en window.AE_SIMS
   y usan los ayudantes de comun/sims.js (window.AE_SIMS_H). */
(function () {
'use strict';
var H = window.AE_SIMS_H, S = window.AE_SIMS; if (!H || !S) return;
var N = H.N, $ = H.$, $$ = H.$$, slider = H.slider, grid = H.grid, readM = H.readM, V = H.V, O = H.O, Plot = H.Plot, CSS = H.CSS, Phi = H.Phi;
function fr(v) { return N(v, 3); }

/* 2 · Gauss paso a paso en un sistema 3 × 3 */
S.gauss3 = function (root) {
  root.innerHTML += '<div class="ctl"><span>Matriz ampliada (A | b):</span> ' + grid('g', [[1, 2, 1, 8], [2, -1, 1, 3], [1, 1, -1, 0]], 4) + '</div><div class="ctl"><button type="button" class="btn" data-paso>Siguiente paso</button> <button type="button" class="btn" data-rei>Volver a empezar</button></div><div class="out" data-out></div>';
  var M, paso, log;
  function pinta() { var s = '<table class="tabla"><tbody>' + M.map(function (r) { return '<tr>' + r.map(function (v, j) { return '<td' + (j === 3 ? ' style="border-left:2px solid var(--muted)"' : '') + '>' + fr(v) + '</td>'; }).join('') + '</tr>'; }).join('') + '</tbody></table>';
    $(root, '[data-out]').innerHTML = s + '<p>' + log.join('<br>') + '</p>'; }
  function rei() { M = readM(root, 'g', 3, 4); paso = 0; log = ['Pulsa «Siguiente paso» para hacer ceros bajo la diagonal.']; pinta(); }
  function sig() {
    var ops = [[0, 1], [0, 2], [1, 2]];
    if (paso < 3) { var p = ops[paso][0], r = ops[paso][1];
      if (Math.abs(M[p][p]) < 1e-12) { var k = [0, 1, 2].filter(function (i) { return i > p && Math.abs(M[i][p]) > 1e-12; })[0];
        if (k === undefined) { log.push('Columna ' + (p + 1) + ' sin pivote: seguimos.'); paso++; pinta(); return; }
        var t = M[p]; M[p] = M[k]; M[k] = t; log.push('Intercambio F' + (p + 1) + ' ↔ F' + (k + 1)); }
      var f = M[r][p] / M[p][p]; for (var j = 0; j < 4; j++) M[r][j] -= f * M[p][j];
      log.push('F' + (r + 1) + ' → F' + (r + 1) + ' − (' + fr(f) + ')·F' + (p + 1)); paso++; pinta(); return; }
    if (paso === 3) { paso++;
      var a = M[2][2], b = M[2][3];
      if (Math.abs(a) < 1e-9) { log.push(Math.abs(b) < 1e-9 ? '<b>Fila de ceros: sistema compatible indeterminado</b> (infinitas soluciones).' : '<b>0 = ' + fr(b) + ': sistema incompatible</b> (sin solución).'); pinta(); return; }
      var z = b / a, y = (M[1][3] - M[1][2] * z) / M[1][1], x = (M[0][3] - M[0][1] * y - M[0][2] * z) / M[0][0];
      log.push('Despejando de abajo arriba: <b>x = ' + fr(x) + ', y = ' + fr(y) + ', z = ' + fr(z) + '</b> (compatible determinado).'); pinta(); } }
  $(root, '[data-paso]').addEventListener('click', sig); $(root, '[data-rei]').addEventListener('click', rei);
  $$(root, 'input').forEach(function (i) { i.addEventListener('change', rei); }); rei();
};

/* 3 · Programación lineal con región factible y recta de nivel */
S.plineal = function (root) {
  var R = [[1, 1, 10], [2, 1, 16], [1, 0, 7]];
  root.innerHTML += '<div class="ctl">' + slider('a', 'beneficio por x (€) =', 0, 5000, 250, 3000) + slider('b', 'beneficio por y (€) =', 0, 5000, 250, 2000) + slider('k', 'recta de nivel B =', 0, 40000, 500, 15000) + '</div><div data-svg></div><div class="out" data-out></div>';
  var Vt = [[0, 0], [7, 0], [7, 2], [6, 4], [0, 10]];
  function calc() { var a = V(root, 'a'), b = V(root, 'b'), k = V(root, 'k'); O(root, 'a', a); O(root, 'b', b); O(root, 'k', k);
    var P = Plot(420, 300, [-.5, 12], [-.5, 12], 28).axes();
    var pts = Vt.map(function (v) { return P.X(v[0]).toFixed(1) + ',' + P.Y(v[1]).toFixed(1); }).join(' ');
    P.s += '<polygon points="' + pts + '" fill="' + CSS.ac + '" fill-opacity=".18" stroke="' + CSS.ac + '"/>';
    P.fn(function (x) { return 10 - x; }, CSS.mu, 1.5, true).fn(function (x) { return 16 - 2 * x; }, CSS.mu, 1.5, true).seg(7, -.5, 7, 12, CSS.mu, 1.5, true);
    if (b > 0) P.fn(function (x) { return (k - a * x) / b; }, CSS.c4, 3);
    var best = -1, bi = []; Vt.forEach(function (v, i) { var z = a * v[0] + b * v[1]; if (z > best + 1e-9) { best = z; bi = [i]; } else if (Math.abs(z - best) < 1e-9) bi.push(i); });
    Vt.forEach(function (v, i) { P.dot(v[0], v[1], bi.indexOf(i) >= 0 ? CSS.c6 : CSS.fg, bi.indexOf(i) >= 0 ? 7 : 4); });
    $(root, '[data-svg]').innerHTML = P.svg('Región factible con la recta de nivel');
    $(root, '[data-out]').innerHTML = 'Restricciones: x + y ≤ 10 · 2x + y ≤ 16 · x ≤ 7 · x, y ≥ 0<br>' + Vt.map(function (v) { return '(' + v[0] + ', ' + v[1] + ') → ' + N(a * v[0] + b * v[1], 0) + ' €'; }).join(' · ') +
      '<br>Máximo: <b>' + N(best, 0) + ' €</b> en ' + bi.map(function (i) { return '(' + Vt[i][0] + ', ' + Vt[i][1] + ')'; }).join(' y ') + (bi.length > 1 ? ' — <b>infinitas soluciones</b> en el lado que los une.' : '.') +
      '<br>Mueve la recta de nivel (naranja): el último vértice de la región que toca al subir es el óptimo.'; }
  $$(root, 'input').forEach(function (i) { i.addEventListener('input', calc); }); calc();
};

/* 5 · Beneficio cuadrático: derivada como pendiente */
S.beneficio = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('p', 'coeficiente de x² =', -4, -.5, .5, -2) + slider('q', 'coeficiente de x =', 40, 200, 10, 120) + slider('x', 'unidades x =', 0, 60, 1, 20) + '</div><div data-svg></div><div class="out" data-out></div>';
  function calc() { var p = V(root, 'p'), q = V(root, 'q'), x = V(root, 'x'); O(root, 'p', N(p, 1)); O(root, 'q', q); O(root, 'x', x);
    var B = function (t) { return p * t * t + q * t - 1000; }, xv = -q / (2 * p), Bmax = B(xv), d = 2 * p * x + q;
    var P = Plot(420, 260, [0, 60], [-1200, Math.max(1500, Bmax * 1.15)], 34).axes();
    P.fn(B, CSS.ac, 3).fn(function (t) { return B(x) + d * (t - x); }, CSS.c4, 2, true).dot(x, B(x), CSS.c4);
    if (xv >= 0 && xv <= 60) P.dot(xv, Bmax, CSS.c6, 5);
    $(root, '[data-svg]').innerHTML = P.svg('Función beneficio con la recta tangente');
    $(root, '[data-out]').innerHTML = 'B(x) = ' + N(p, 1) + 'x² + ' + q + 'x − 1000 · B′(x) = ' + N(2 * p, 1) + 'x + ' + q +
      '<br>B(' + x + ') = <b>' + N(B(x), 1) + ' €</b> · B′(' + x + ') = <b>' + N(d, 1) + '</b> ' + (d > 0 ? '(aún conviene vender más)' : d < 0 ? '(vender más reduce el beneficio)' : '(¡estás en el máximo!)') +
      '<br>Máximo: B′ = 0 en x = ' + N(xv, 2) + ' → B = <b>' + N(Bmax, 1) + ' €</b>'; }
  $$(root, 'input').forEach(function (i) { i.addEventListener('input', calc); }); calc();
};

/* 9 · Medias muestrales: teorema central del límite */
S.muestras = function (root) {
  root.innerHTML += '<div class="ctl"><label>Población <select data-k="pob"><option value="0">uniforme entre 0 y 10</option><option value="1">dado (1 a 6)</option><option value="2">muy asimétrica (exponencial, media 5)</option></select></label>' + slider('n', 'tamaño de muestra n =', 1, 50, 1, 5) + '</div><div class="ctl"><button type="button" class="btn" data-m="1">+1 muestra</button> <button type="button" class="btn" data-m="100">+100 muestras</button> <button type="button" class="btn" data-m="0">Borrar</button></div><div data-svg></div><div class="out" data-out></div>';
  var P0 = [{ g: function () { return Math.random() * 10; }, mu: 5, sg: 10 / Math.sqrt(12), r: [0, 10] }, { g: function () { return 1 + Math.floor(Math.random() * 6); }, mu: 3.5, sg: Math.sqrt(35 / 12), r: [1, 6] }, { g: function () { return -5 * Math.log(1 - Math.random()); }, mu: 5, sg: 5, r: [0, 15] }];
  var medias = [];
  function pob() { return P0[+$(root, '[data-k="pob"]').value]; }
  function saca(k) { var o = pob(), n = V(root, 'n'); for (var i = 0; i < k; i++) { var s = 0; for (var j = 0; j < n; j++) s += o.g(); medias.push(s / n); } dibuja(); }
  function dibuja() { var o = pob(), n = V(root, 'n'); O(root, 'n', n); var nb = 30, a = o.r[0], b = o.r[1], h = (b - a) / nb, c = new Array(nb).fill(0);
    medias.forEach(function (m) { var i = Math.min(nb - 1, Math.max(0, Math.floor((m - a) / h))); c[i]++; });
    var se = o.sg / Math.sqrt(n), dens = function (x) { return Math.exp(-(x - o.mu) * (x - o.mu) / (2 * se * se)) / (se * Math.sqrt(2 * Math.PI)); };
    var tot = medias.length || 1, mx = Math.max(dens(o.mu), Math.max.apply(null, c) / tot / h);
    var P = Plot(440, 250, [a, b], [0, mx * 1.1], 26).axes();
    c.forEach(function (v, i) { if (v) P.rect(a + i * h, 0, h, v / tot / h, CSS.c2, .45); });
    if (medias.length) P.fn(dens, CSS.c4, 2.5);
    $(root, '[data-svg]').innerHTML = P.svg('Histograma de medias muestrales');
    var m = medias.reduce(function (s, x) { return s + x; }, 0) / tot, v = medias.reduce(function (s, x) { return s + (x - m) * (x - m); }, 0) / tot;
    $(root, '[data-out]').innerHTML = 'Muestras sacadas: <b>' + medias.length + '</b>' + (medias.length ? ' · media de las medias = <b>' + N(m, 3) + '</b> (μ = ' + N(o.mu, 2) + ') · desviación de las medias = <b>' + N(Math.sqrt(v), 3) + '</b> (σ/√n = ' + N(se, 3) + ')' : '') + '<br>La curva naranja es la normal N(μ, σ/√n) que predice el teorema central del límite.'; }
  $$(root, '[data-m]').forEach(function (bt) { bt.addEventListener('click', function () { var k = +bt.getAttribute('data-m'); if (k) saca(k); else { medias = []; dibuja(); } }); });
  $$(root, 'select,input').forEach(function (i) { i.addEventListener('input', function () { medias = []; dibuja(); }); }); dibuja();
};

/* 10 · Intervalo de confianza para la media */
S.intervalo = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('x', 'media muestral x̄ =', 50, 150, 1, 100) + slider('s', 'σ =', 1, 40, 1, 15) + slider('n', 'n =', 4, 400, 1, 36) + '<label>Confianza <select data-k="c"><option value="1.645">90 %</option><option value="1.96" selected>95 %</option><option value="2.33">98 %</option><option value="2.575">99 %</option></select></label>' + slider('e', 'error deseado E =', .5, 10, .5, 2) + '</div><div data-svg></div><div class="out" data-out></div>';
  function calc() { var x = V(root, 'x'), s = V(root, 's'), n = V(root, 'n'), z = +$(root, '[data-k="c"]').value, e = V(root, 'e'); O(root, 'x', x); O(root, 's', s); O(root, 'n', n); O(root, 'e', N(e, 1));
    var E = z * s / Math.sqrt(n), se = s / Math.sqrt(n);
    var P = Plot(440, 200, [x - 30, x + 30], [-.15 / se, 1.2 / (se * Math.sqrt(2 * Math.PI))], 26).axes();
    P.fn(function (t) { return Math.exp(-(t - x) * (t - x) / (2 * se * se)) / (se * Math.sqrt(2 * Math.PI)); }, CSS.ac, 2.5);
    P.seg(x - E, -.07 / se, x + E, -.07 / se, CSS.c4, 6).dot(x, -.07 / se, CSS.fg, 5);
    $(root, '[data-svg]').innerHTML = P.svg('Intervalo de confianza sobre la distribución de la media muestral');
    var nmin = Math.ceil(Math.pow(z * s / e, 2) - 1e-9), conf = { '1.645': '90', '1.96': '95', '2.33': '98', '2.575': '99' }[String(z)];
    $(root, '[data-out]').innerHTML = 'z = ' + N(z, 3) + ' · σ/√n = ' + N(se, 4) + ' · E = ' + N(z, 3) + ' · ' + N(se, 4) + ' = <b>' + N(E, 4) + '</b>' +
      '<br>Intervalo del ' + conf + ' %: <b>(' + N(x - E, 3) + '; ' + N(x + E, 3) + ')</b> · amplitud ' + N(2 * E, 3) +
      '<br>Para que el error sea menor que ' + N(e, 1) + ': n ≥ (' + N(z, 3) + '·' + s + '/' + N(e, 1) + ')² = ' + N(Math.pow(z * s / e, 2), 2) + ' → <b>n = ' + nmin + '</b>'; }
  $$(root, 'input,select').forEach(function (i) { i.addEventListener('input', calc); }); calc();
};
})();
