/* Simuladores de las guías (SVG + JS sin librerías). Se montan en <div class="sim" data-sim="id">.
   Fórmulas en Unicode para que se actualicen al instante sin MathJax. */
(function () {
'use strict';
function N(v, d) {
  if (!isFinite(v)) return v > 0 ? '∞' : (v < 0 ? '−∞' : '—');
  d = d === undefined ? 3 : d;
  var s = (+v.toFixed(d)).toString();
  if (s === '-0') s = '0';
  return s.replace('.', ',').replace('-', '−');
}
function el(html) { var t = document.createElement('div'); t.innerHTML = html; return t; }
function $(r, s) { return r.querySelector(s); }
function $$(r, s) { return [].slice.call(r.querySelectorAll(s)); }
function num(x) { var v = parseFloat(String(x.value).replace(',', '.').replace('−', '-')); return isFinite(v) ? v : 0; }
function slider(id, lab, min, max, step, val) { return '<label>' + lab + ' <input type="range" data-k="' + id + '" min="' + min + '" max="' + max + '" step="' + step + '" value="' + val + '"> <output data-o="' + id + '"></output></label>'; }
function box(id, val) { return '<input type="text" inputmode="decimal" data-k="' + id + '" value="' + String(val).replace('-', '−') + '" aria-label="' + id + '">'; }
function grid(pre, M, cols) { var s = '<span class="grid" style="grid-template-columns:repeat(' + cols + ',auto)">'; M.forEach(function (r, i) { r.forEach(function (v, j) { s += box(pre + i + j, v); }); }); return s + '</span>'; }
function readM(root, pre, r, c) { var M = []; for (var i = 0; i < r; i++) { M.push([]); for (var j = 0; j < c; j++) M[i].push(num($(root, '[data-k="' + pre + i + j + '"]'))); } return M; }
function V(root, k) { return num($(root, '[data-k="' + k + '"]')); }
function O(root, k, t) { var o = $(root, '[data-o="' + k + '"]'); if (o) o.textContent = t; }
function vecs(a) { return '(' + a.map(function (x) { return N(x, 2); }).join(', ') + ')'; }
var CSS = { fg: 'var(--fg)', mu: 'var(--muted)', ln: 'var(--line)', ac: 'var(--tc)', c2: 'var(--c2)', c3: 'var(--c3)', c4: 'var(--c4)', c5: 'var(--c5)', c6: 'var(--c6)' };

/* --- mini trazador: escala lineal y curvas --- */
function Plot(w, h, xr, yr, pad) {
  pad = pad || 30; var me = { w: w, h: h, s: '' };
  me.X = function (x) { return pad + (x - xr[0]) / (xr[1] - xr[0]) * (w - 2 * pad); };
  me.Y = function (y) { return h - pad - (y - yr[0]) / (yr[1] - yr[0]) * (h - 2 * pad); };
  me.axes = function () { var y0 = Math.min(Math.max(0, yr[0]), yr[1]), x0 = Math.min(Math.max(0, xr[0]), xr[1]);
    me.s += '<line x1="' + pad + '" y1="' + me.Y(y0) + '" x2="' + (w - pad) + '" y2="' + me.Y(y0) + '" stroke="' + CSS.mu + '" stroke-width="1.2"/>';
    me.s += '<line x1="' + me.X(x0) + '" y1="' + pad / 2 + '" x2="' + me.X(x0) + '" y2="' + (h - pad) + '" stroke="' + CSS.mu + '" stroke-width="1.2"/>'; return me; };
  me.fn = function (f, c, wd, dash, a, b) { a = a === undefined ? xr[0] : a; b = b === undefined ? xr[1] : b; var d = '', pen = false, n = 300;
    for (var i = 0; i <= n; i++) { var x = a + (b - a) * i / n, y = f(x); if (!isFinite(y) || y < yr[0] - (yr[1] - yr[0]) || y > yr[1] + (yr[1] - yr[0])) { pen = false; continue; }
      d += (pen ? 'L' : 'M') + me.X(x).toFixed(1) + ' ' + me.Y(y).toFixed(1); pen = true; }
    me.s += '<path d="' + d + '" fill="none" stroke="' + (c || CSS.ac) + '" stroke-width="' + (wd || 3) + '"' + (dash ? ' stroke-dasharray="6 5"' : '') + '/>'; return me; };
  me.rect = function (x, y, ww, hh, c, op) { var y1 = me.Y(Math.max(y, y + hh)), y2 = me.Y(Math.min(y, y + hh)); me.s += '<rect x="' + me.X(x) + '" y="' + y1 + '" width="' + (me.X(x + ww) - me.X(x)) + '" height="' + (y2 - y1) + '" fill="' + c + '" fill-opacity="' + (op || .3) + '" stroke="' + c + '"/>'; return me; };
  me.dot = function (x, y, c, r) { me.s += '<circle cx="' + me.X(x) + '" cy="' + me.Y(y) + '" r="' + (r || 6) + '" fill="' + (c || CSS.c4) + '"/>'; return me; };
  me.ring = function (x, y, c) { me.s += '<circle cx="' + me.X(x) + '" cy="' + me.Y(y) + '" r="6" fill="var(--surface)" stroke="' + (c || CSS.c4) + '" stroke-width="2.5"/>'; return me; };
  me.seg = function (x1, y1, x2, y2, c, wd, dash) { me.s += '<line x1="' + me.X(x1) + '" y1="' + me.Y(y1) + '" x2="' + me.X(x2) + '" y2="' + me.Y(y2) + '" stroke="' + (c || CSS.mu) + '" stroke-width="' + (wd || 2) + '"' + (dash ? ' stroke-dasharray="5 5"' : '') + '/>'; return me; };
  me.text = function (x, y, t, c, anchor) { me.s += '<text x="' + me.X(x) + '" y="' + me.Y(y) + '" fill="' + (c || CSS.fg) + '" font-size="15" font-weight="700" text-anchor="' + (anchor || 'middle') + '">' + t + '</text>'; return me; };
  me.svg = function (label) { return '<svg viewBox="0 0 ' + w + ' ' + h + '" role="img" aria-label="' + label + '">' + me.s + '</svg>'; };
  me.inv = function (px) { return xr[0] + (px - pad) / (w - 2 * pad) * (xr[1] - xr[0]); };
  return me;
}
function svgX(svg, ev, P) { var r = svg.getBoundingClientRect(); return P.inv((ev.clientX - r.left) / r.width * P.w); }

/* --- álgebra lineal pequeña --- */
function det3(M) { return M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0]) + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]); }
function rank(M) { var A = M.map(function (r) { return r.slice(); }), rk = 0, rows = A.length, cols = A[0].length;
  for (var c = 0; c < cols && rk < rows; c++) { var p = rk; for (var i = rk + 1; i < rows; i++) if (Math.abs(A[i][c]) > Math.abs(A[p][c])) p = i;
    if (Math.abs(A[p][c]) < 1e-9) continue; var t = A[p]; A[p] = A[rk]; A[rk] = t;
    for (i = rk + 1; i < rows; i++) { var f = A[i][c] / A[rk][c]; for (var j = c; j < cols; j++) A[i][j] -= f * A[rk][j]; } rk++; }
  return rk; }
function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
function norm(a) { return Math.sqrt(dot(a, a)); }
function sub(a, b) { return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]; }

/* --- probabilidad --- */
function comb(n, k) { if (k < 0 || k > n) return 0; var r = 1; for (var i = 1; i <= k; i++) r = r * (n - k + i) / i; return r; }
function erf(x) { var s = x < 0 ? -1 : 1; x = Math.abs(x); var t = 1 / (1 + .3275911 * x); var y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - .284496736) * t + .254829592) * t * Math.exp(-x * x); return s * y; }
function Phi(z) { return .5 * (1 + erf(z / Math.SQRT2)); }

/* --- dibujo isométrico para vectores 3D --- */
function iso(v, s, ox, oy) { return [ox + (v[1] - .55 * v[0]) * s, oy - v[2] * s + .42 * v[0] * s]; }
function arrowIso(a, b, c, s, ox, oy, lab) { var p = iso(a, s, ox, oy), q = iso(b, s, ox, oy);
  return '<line x1="' + p[0] + '" y1="' + p[1] + '" x2="' + q[0] + '" y2="' + q[1] + '" stroke="' + c + '" stroke-width="3.5" marker-end="url(#simA)" style="color:' + c + '"/>' + (lab ? '<text x="' + (q[0] + 8) + '" y="' + (q[1] - 6) + '" fill="' + c + '" font-weight="700" font-size="16">' + lab + '</text>' : ''); }
var DEFS = '<defs><marker id="simA" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="currentColor"/></marker></defs>';
function isoAxes(s, ox, oy, L) { var o = [0, 0, 0], r = ''; [[[L, 0, 0], 'x'], [[0, L, 0], 'y'], [[0, 0, L], 'z']].forEach(function (a) { var p = iso(o, s, ox, oy), q = iso(a[0], s, ox, oy); r += '<line x1="' + p[0] + '" y1="' + p[1] + '" x2="' + q[0] + '" y2="' + q[1] + '" stroke="' + CSS.mu + '" stroke-width="1.2" stroke-dasharray="4 4"/><text x="' + q[0] + '" y="' + q[1] + '" fill="' + CSS.mu + '" font-size="14">' + a[1] + '</text>'; }); return r; }

var SIMS = {
/* 1 · producto de matrices */
matmul: function (root) {
  root.innerHTML += '<div class="ctl"><label>Tamaño <select data-k="sz"><option value="2">(2×2)·(2×2)</option><option value="3">(2×3)·(3×2)</option></select></label></div><div class="mats" data-m></div><div class="out" data-out></div>';
  var sel = $(root, '[data-k="sz"]'), act = [0, 0];
  function build() { var t = sel.value === '3', A = t ? [[1, 2, 0], [3, -1, 2]] : [[2, 1], [1, 3]], B = t ? [[1, 0], [2, 1], [0, 3]] : [[1, 0], [2, 1]];
    $(root, '[data-m]').innerHTML = '<span><b>A</b> ' + grid('a', A, A[0].length) + '</span><span>·</span><span><b>B</b> ' + grid('b', B, 2) + '</span><span>=</span><span><b>AB</b> <span class="grid" data-c style="grid-template-columns:repeat(2,auto)"></span></span>';
    $$(root, '[data-m] input').forEach(function (i) { i.addEventListener('input', calc); }); calc(); }
  function calc() { var n = sel.value === '3' ? 3 : 2, A = readM(root, 'a', 2, n), B = readM(root, 'b', n, 2), C = [[0, 0], [0, 0]];
    for (var i = 0; i < 2; i++) for (var j = 0; j < 2; j++) for (var k = 0; k < n; k++) C[i][j] += A[i][k] * B[k][j];
    var g = $(root, '[data-c]'); g.innerHTML = '';
    C.forEach(function (r, i) { r.forEach(function (v, j) { var b = document.createElement('button'); b.type = 'button'; b.textContent = N(v, 2); if (i === act[0] && j === act[1]) b.className = 'cell-on'; b.addEventListener('click', function () { act = [i, j]; calc(); }); g.appendChild(b); }); });
    $$(root, '[data-m] input').forEach(function (x) { x.classList.remove('cell-on', 'cell-on2'); });
    for (var k = 0; k < n; k++) { $(root, '[data-k="a' + act[0] + k + '"]').classList.add('cell-on'); $(root, '[data-k="b' + k + act[1] + '"]').classList.add('cell-on2'); }
    var terms = [], s = 0; for (k = 0; k < n; k++) { terms.push(N(A[act[0]][k], 2) + '·' + N(B[k][act[1]], 2)); s += A[act[0]][k] * B[k][act[1]]; }
    $(root, '[data-out]').innerHTML = 'Casilla (' + (act[0] + 1) + ', ' + (act[1] + 1) + ') = fila ' + (act[0] + 1) + ' de A × columna ' + (act[1] + 1) + ' de B = ' + terms.join(' + ') + ' = <b>' + N(s, 2) + '</b><br><span class="muted">Toca otra casilla del resultado para ver su cuenta.</span>'; }
  sel.addEventListener('change', function () { act = [0, 0]; build(); }); build();
},
/* 2 · determinante e inversa */
det: function (root) {
  var M0 = [[1, 0, 1], [0, 1, 1], [1, 1, 0]];
  root.innerHTML += '<div class="mats"><b>A =</b> ' + grid('m', M0, 3) + '</div><div class="out" data-out></div>';
  function calc() { var M = readM(root, 'm', 3, 3), d = det3(M), a = M;
    var p = [a[0][0] * a[1][1] * a[2][2], a[0][1] * a[1][2] * a[2][0], a[0][2] * a[1][0] * a[2][1]], q = [a[0][2] * a[1][1] * a[2][0], a[0][0] * a[1][2] * a[2][1], a[0][1] * a[1][0] * a[2][2]];
    var h = 'Sarrus: (' + p.map(function (x) { return N(x, 2); }).join(' + ') + ') − (' + q.map(function (x) { return N(x, 2); }).join(' + ') + ')<br>|A| = <b>' + N(d, 3) + '</b>';
    if (Math.abs(d) < 1e-9) h += '<br>Como |A| = 0, <b>A no tiene inversa</b> y su rango es menor que 3 (rango ' + rank(M) + ').';
    else { var adjT = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
      for (var i = 0; i < 3; i++) for (var j = 0; j < 3; j++) { var m = []; for (var r = 0; r < 3; r++) if (r !== i) { var row = []; for (var c = 0; c < 3; c++) if (c !== j) row.push(M[r][c]); m.push(row); } adjT[j][i] = ((i + j) % 2 ? -1 : 1) * (m[0][0] * m[1][1] - m[0][1] * m[1][0]); }
      h += '<br>A⁻¹ = (1 / ' + N(d, 3) + ') · (Adj A)ᵗ, con (Adj A)ᵗ = [ ' + adjT.map(function (r) { return r.map(function (x) { return N(x, 2); }).join('  '); }).join(' ; ') + ' ]';
      var ok = true; for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) { var s = 0; for (var k = 0; k < 3; k++) s += M[i][k] * adjT[k][j] / d; if (Math.abs(s - (i === j ? 1 : 0)) > 1e-9) ok = false; }
      h += '<br>Comprobación A · A⁻¹ = I: <b>' + (ok ? '✓ correcta' : '✗') + '</b>'; }
    $(root, '[data-out]').innerHTML = h; }
  $$(root, 'input').forEach(function (i) { i.addEventListener('input', calc); }); calc();
},
/* 3 · Rouché con parámetro */
rouche: function (root) {
  root.innerHTML += '<p>Sistema: x + y + k·z = 1 · x + k·y + z = 1 · k·x + y + z = 1</p><div class="ctl">' + slider('k', 'k =', -4, 4, .5, 0) + '<button type="button" data-v="1">k = 1</button><button type="button" data-v="-2">k = −2</button></div><div class="out" data-out></div>';
  var s = $(root, '[data-k="k"]');
  function calc() { var k = +s.value; O(root, 'k', N(k, 2)); var A = [[1, 1, k], [1, k, 1], [k, 1, 1]], As = A.map(function (r) { return r.concat([1]); }), d = det3(A), rA = rank(A), rB = rank(As), t, sol = '';
    if (rA === rB && rA === 3) { t = 'Sistema compatible determinado (una solución)'; sol = 'x = y = z = 1/(k + 2) = <b>' + N(1 / (k + 2), 4) + '</b>'; }
    else if (rA === rB) { t = 'Sistema compatible indeterminado (infinitas soluciones)'; sol = 'Las tres ecuaciones son x + y + z = 1: dos parámetros, por ejemplo (1 − λ − μ, λ, μ).'; }
    else t = 'Sistema incompatible (sin solución)';
    $(root, '[data-out]').innerHTML = '|A| = −(k − 1)²(k + 2) = ' + N(d, 3) + '<br>rg A = ' + rA + ' · rg A* = ' + rB + ' · incógnitas = 3<br><b>' + t + '</b>' + (sol ? '<br>' + sol : ''); }
  s.addEventListener('input', calc); $$(root, 'button[data-v]').forEach(function (b) { b.addEventListener('click', function () { s.value = b.getAttribute('data-v'); calc(); }); }); calc();
},
/* 4 · vectores */
vec3: function (root) {
  root.innerHTML += '<div class="mats"><span><b>u</b> = (' + box('u0', 2) + box('u1', 1) + box('u2', 0) + ')</span><span><b>v</b> = (' + box('v0', 0) + box('v1', 1) + box('v2', 2) + ')</span></div><div data-svg></div><div class="out" data-out></div>';
  function calc() { var u = [V(root, 'u0'), V(root, 'u1'), V(root, 'u2')], v = [V(root, 'v0'), V(root, 'v1'), V(root, 'v2')], w = cross(u, v), d = dot(u, v), nu = norm(u), nv = norm(v);
    var ang = nu && nv ? Math.acos(Math.max(-1, Math.min(1, d / (nu * nv)))) * 180 / Math.PI : NaN, L = Math.max(nu, nv, norm(w), 1), s = 120 / L;
    $(root, '[data-svg]').innerHTML = '<svg viewBox="0 0 400 300" role="img" aria-label="Vectores u, v y su producto vectorial">' + DEFS + isoAxes(s, 200, 175, L) + arrowIso([0, 0, 0], u, CSS.c4, s, 200, 175, 'u') + arrowIso([0, 0, 0], v, CSS.c3, s, 200, 175, 'v') + arrowIso([0, 0, 0], w, CSS.c6, s, 200, 175, 'u×v') + '</svg>';
    $(root, '[data-out]').innerHTML = 'u · v = <b>' + N(d, 3) + '</b>' + (Math.abs(d) < 1e-9 ? ' → perpendiculares' : '') + ' · ángulo = <b>' + N(ang, 2) + '°</b><br>u × v = <b>' + vecs(w) + '</b> · área del paralelogramo |u × v| = <b>' + N(norm(w), 3) + '</b> · triángulo = ' + N(norm(w) / 2, 3) + '<br>Comprobación: (u × v)·u = ' + N(dot(w, u), 3) + ' y (u × v)·v = ' + N(dot(w, v), 3) + ' ✓'; }
  $$(root, 'input').forEach(function (i) { i.addEventListener('input', calc); }); calc();
},
/* 5 · posición de dos rectas */
rectas: function (root) {
  var D = { P: [1, 5, 0], u: [0, 1, 1], Q: [7, -5, 7], v: [3, 1, 0] };
  function tri(n) { return '(' + box(n + '0', D[n][0]) + box(n + '1', D[n][1]) + box(n + '2', D[n][2]) + ')'; }
  root.innerHTML += '<div class="mats"><span>r: P = ' + tri('P') + ' u = ' + tri('u') + '</span><span>s: Q = ' + tri('Q') + ' v = ' + tri('v') + '</span></div><div class="out" data-out></div>';
  function g(n) { return [V(root, n + '0'), V(root, n + '1'), V(root, n + '2')]; }
  function calc() { var P = g('P'), u = g('u'), Q = g('Q'), v = g('v'), PQ = sub(Q, P), r1 = rank([u, v]), r2 = rank([u, v, PQ]), dd = det3([u, v, PQ]), t;
    if (r1 === 1 && r2 === 1) t = 'Coincidentes'; else if (r1 === 1) t = 'Paralelas'; else if (r2 === 2) t = 'Se cortan en un punto'; else t = 'Se cruzan';
    var h = 'PQ = ' + vecs(PQ) + '<br>rg(u, v) = ' + r1 + ' · rg(u, v, PQ) = ' + r2 + ' · det(u, v, PQ) = ' + N(dd, 3) + '<br><b>' + t + '</b>';
    if (t === 'Se cruzan') { var w = cross(u, v); h += '<br>Distancia = |det| / |u × v| = ' + N(Math.abs(dd), 3) + ' / ' + N(norm(w), 3) + ' = <b>' + N(Math.abs(dd) / norm(w), 4) + '</b>'; }
    $(root, '[data-out]').innerHTML = h; }
  $$(root, 'input').forEach(function (i) { i.addEventListener('input', calc); }); calc();
},
/* 6 · punto y plano */
distancia: function (root) {
  root.innerHTML += '<div class="mats"><span>P = (' + box('p0', 2) + box('p1', 1) + box('p2', 1) + ')</span><span>π: ' + box('a', 1) + 'x + ' + box('b', -1) + 'y + ' + box('c', 1) + 'z + ' + box('d', 0) + ' = 0</span></div><div data-svg></div><div class="out" data-out></div>';
  function calc() { var P = [V(root, 'p0'), V(root, 'p1'), V(root, 'p2')], n = [V(root, 'a'), V(root, 'b'), V(root, 'c')], D = V(root, 'd'), nn = dot(n, n);
    if (nn < 1e-12) { $(root, '[data-out]').textContent = 'El vector normal no puede ser (0, 0, 0).'; return; }
    var val = dot(n, P) + D, t = -val / nn, M = [P[0] + t * n[0], P[1] + t * n[1], P[2] + t * n[2]], P2 = [2 * M[0] - P[0], 2 * M[1] - P[1], 2 * M[2] - P[2]], dist = Math.abs(val) / Math.sqrt(nn);
    var sd = Math.max(-1, Math.min(1, val / Math.sqrt(nn) / Math.max(dist, 1))), y1 = 150 - 100 * (val >= 0 ? 1 : -1) * Math.min(1, .3 + dist / 6);
    $(root, '[data-svg]').innerHTML = '<svg viewBox="0 0 400 300" role="img" aria-label="Corte lateral: punto, plano, proyección y simétrico">' + DEFS +
      '<polygon points="40,165 360,165 320,135 80,135" fill="' + CSS.c2 + '" fill-opacity=".18" stroke="' + CSS.c2 + '"/><text x="350" y="185" fill="' + CSS.c2 + '" font-weight="700">π</text>' +
      '<line x1="200" y1="' + y1 + '" x2="200" y2="' + (300 - y1) + '" stroke="' + CSS.mu + '" stroke-dasharray="5 5" stroke-width="2"/>' +
      '<circle cx="200" cy="' + y1 + '" r="7" fill="' + CSS.c4 + '"/><text x="212" y="' + (y1 + 5) + '" fill="' + CSS.c4 + '" font-weight="700">P ' + vecs(P) + '</text>' +
      '<circle cx="200" cy="150" r="7" fill="' + CSS.c6 + '"/><text x="212" y="128" fill="' + CSS.c6 + '" font-weight="700">M ' + vecs(M) + '</text>' +
      '<circle cx="200" cy="' + (300 - y1) + '" r="7" fill="none" stroke="' + CSS.c3 + '" stroke-width="3"/><text x="212" y="' + (305 - y1) + '" fill="' + CSS.c3 + '" font-weight="700">P′ ' + vecs(P2) + '</text>' +
      '<text x="70" y="' + ((y1 + 150) / 2) + '" fill="' + CSS.fg + '" font-weight="700">d = ' + N(dist, 3) + '</text></svg>';
    $(root, '[data-out]').innerHTML = 'd(P, π) = |' + N(val, 3) + '| / √' + N(nn, 3) + ' = <b>' + N(dist, 4) + '</b><br>Recta perpendicular: P + λ·' + vecs(n) + ' → λ = ' + N(t, 4) + '<br>Proyección M = <b>' + vecs(M) + '</b> · simétrico P′ = 2M − P = <b>' + vecs(P2) + '</b>' + (Math.abs(val) < 1e-9 ? '<br>P está en el plano: M = P = P′.' : ''); void sd; }
  $$(root, 'input').forEach(function (i) { i.addEventListener('input', calc); }); calc();
},
/* 7 · límites y Bolzano */
limite: function (root) {
  var F = [{ t: '(1 − cos x) / x²  (x → 0)', f: function (x) { return (1 - Math.cos(x)) / (x * x); }, a: 0, L: .5, yr: [0, .7] },
           { t: 'sen x / x  (x → 0)', f: function (x) { return Math.sin(x) / x; }, a: 0, L: 1, yr: [.5, 1.1] },
           { t: '(eˣ − 1) / x  (x → 0)', f: function (x) { return (Math.exp(x) - 1) / x; }, a: 0, L: 1, yr: [0, 2.5] },
           { t: '(x² − 4) / (x − 2)  (x → 2)', f: function (x) { return (x * x - 4) / (x - 2); }, a: 2, L: 4, yr: [2, 6] }];
  root.innerHTML += '<div class="ctl"><label>Función <select data-k="f">' + F.map(function (o, i) { return '<option value="' + i + '">' + o.t + '</option>'; }).join('') + '</select></label>' + slider('h', 'distancia al punto h =', -4, 0, .05, -.3) + '</div><div data-svg></div><div class="out" data-out></div>' +
    '<p class="ft" style="margin-top:1em">Bolzano: x³ + x − 1 = 0 en [0, 1]</p><div class="ctl"><button type="button" class="pri" data-b>Partir el intervalo</button><button type="button" data-r>Empezar de nuevo</button></div><div class="out" data-bo></div>';
  var sel = $(root, '[data-k="f"]'), sh = $(root, '[data-k="h"]');
  function calc() { var o = F[+sel.value], h = Math.pow(10, +sh.value), a = o.a; O(root, 'h', N(h, 4));
    var P = Plot(420, 240, [a - 2, a + 2], o.yr, 28).axes().fn(o.f, CSS.ac); P.ring(a, o.L); P.dot(a - h, o.f(a - h), CSS.c4).dot(a + h, o.f(a + h), CSS.c3);
    $(root, '[data-svg]').innerHTML = P.svg('Gráfica de la función cerca del punto');
    $(root, '[data-out]').innerHTML = 'f(' + N(a - h, 4) + ') = <b>' + N(o.f(a - h), 6) + '</b> · f(' + N(a + h, 4) + ') = <b>' + N(o.f(a + h), 6) + '</b><br>Los dos lados se acercan a <b>' + N(o.L, 4) + '</b>: ese es el límite, aunque en x = ' + N(a, 0) + ' la función no esté definida (círculo hueco).'; }
  var I = [0, 1], step = 0, g = function (x) { return x * x * x + x - 1; };
  function bol() { $(root, '[data-bo]').innerHTML = 'Paso ' + step + ': [' + N(I[0], 6) + ', ' + N(I[1], 6) + '] · f(a) = ' + N(g(I[0]), 4) + ' · f(b) = ' + N(g(I[1]), 4) + '<br>La raíz está ahí dentro; el intervalo mide ' + N(I[1] - I[0], 6) + '.'; }
  $(root, '[data-b]').addEventListener('click', function () { var m = (I[0] + I[1]) / 2; if (g(I[0]) * g(m) <= 0) I[1] = m; else I[0] = m; step++; bol(); });
  $(root, '[data-r]').addEventListener('click', function () { I = [0, 1]; step = 0; bol(); });
  sel.addEventListener('change', calc); sh.addEventListener('input', calc); calc(); bol();
},
/* 8 · tangente y huerto */
tangente: function (root) {
  root.innerHTML += '<p>f(x) = x³ − 3x</p><div class="ctl">' + slider('x', 'x₀ =', -2.4, 2.4, .05, 1.5) + '</div><div data-svg></div><div class="out" data-out></div>' +
    '<p class="ft" style="margin-top:1em">Huerto junto a una tapia con 60 m de valla</p><div class="ctl">' + slider('a', 'lado x =', 0, 30, .5, 10) + '</div><div data-svg2></div><div class="out" data-o2></div>';
  var f = function (x) { return x * x * x - 3 * x; }, fp = function (x) { return 3 * x * x - 3; };
  var P0 = Plot(420, 260, [-2.5, 2.5], [-4, 4], 26);
  function calc() { var x0 = V(root, 'x'), m = fp(x0), y0 = f(x0); O(root, 'x', N(x0, 2));
    var P = Plot(420, 260, [-2.5, 2.5], [-4, 4], 26).axes().fn(f, CSS.ac).fn(function (x) { return y0 + m * (x - x0); }, CSS.c4, 2.2, true).dot(x0, y0, CSS.c4).dot(-1, 2, CSS.c6, 4).dot(1, -2, CSS.c6, 4);
    $(root, '[data-svg]').innerHTML = P.svg('Curva y recta tangente');
    var est = Math.abs(m) < .08 ? 'f′ ≈ 0: tangente horizontal, posible extremo' : (m > 0 ? 'f′ > 0: la función <b>crece</b>' : 'f′ < 0: la función <b>decrece</b>');
    $(root, '[data-out]').innerHTML = 'f(' + N(x0, 2) + ') = ' + N(y0, 3) + ' · f′(' + N(x0, 2) + ') = 3x² − 3 = <b>' + N(m, 3) + '</b><br>Tangente: y = ' + N(m, 3) + '(x − ' + N(x0, 2) + ') + ' + N(y0, 3) + '<br>' + est + '. Extremos en x = −1 (máximo) y x = 1 (mínimo).';
    var x = V(root, 'a'), A = x * (60 - 2 * x); O(root, 'a', N(x, 1) + ' m');
    var Q = Plot(420, 200, [0, 30], [0, 500], 26).axes().fn(function (t) { return t * (60 - 2 * t); }, CSS.ac).dot(x, A, CSS.c4).seg(15, 0, 15, 450, CSS.c6, 1.5, true);
    $(root, '[data-svg2]').innerHTML = Q.svg('Área del huerto según el lado');
    $(root, '[data-o2]').innerHTML = 'Lados: x = ' + N(x, 1) + ' m (dos) e y = 60 − 2x = ' + N(60 - 2 * x, 1) + ' m · Área = <b>' + N(A, 1) + ' m²</b><br>A′(x) = 60 − 4x = ' + N(60 - 4 * x, 1) + (Math.abs(x - 15) < .01 ? ' → <b>máximo: 15 × 30 = 450 m²</b>' : ''); }
  $$(root, 'input').forEach(function (i) { i.addEventListener('input', calc); }); calc(); void P0;
},
/* 9 · primitivas */
primitiva: function (root) {
  var F = [{ t: '∫ x·eˣ dx = eˣ(x − 1) + C', f: function (x) { return x * Math.exp(x); }, F: function (x) { return Math.exp(x) * (x - 1); }, xr: [-3, 1.5], yr: [-3, 4] },
           { t: '∫ 2x dx = x² + C', f: function (x) { return 2 * x; }, F: function (x) { return x * x; }, xr: [-2, 2], yr: [-3, 6] },
           { t: '∫ cos x dx = sen x + C', f: Math.cos, F: Math.sin, xr: [-3.2, 3.2], yr: [-3, 3] },
           { t: '∫ 1/x dx = ln|x| + C', f: function (x) { return 1 / x; }, F: function (x) { return Math.log(Math.abs(x)); }, xr: [.1, 4], yr: [-3, 3] }];
  root.innerHTML += '<div class="ctl"><label>Integral <select data-k="f">' + F.map(function (o, i) { return '<option value="' + i + '">' + o.t + '</option>'; }).join('') + '</select></label>' + slider('c', 'C =', -2, 2, .1, 0) + slider('x', 'punto x₀ =', 0, 1, .01, .6) + '</div><div data-svg></div><div class="out" data-out></div>';
  function calc() { var o = F[+$(root, '[data-k="f"]').value], C = V(root, 'c'), u = V(root, 'x'), x0 = o.xr[0] + (o.xr[1] - o.xr[0]) * (.05 + .9 * u); O(root, 'c', N(C, 1)); O(root, 'x', N(x0, 2));
    var P = Plot(420, 260, o.xr, o.yr, 26).axes();
    [-2, -1, 1, 2].forEach(function (k) { P.fn(function (x) { return o.F(x) + k; }, CSS.ln, 1.5); });
    var y0 = o.F(x0) + C, m = o.f(x0), dx = (o.xr[1] - o.xr[0]) * .12;
    P.fn(function (x) { return o.F(x) + C; }, CSS.ac, 3).seg(x0 - dx, y0 - m * dx, x0 + dx, y0 + m * dx, CSS.c4, 3).dot(x0, y0, CSS.c4);
    $(root, '[data-svg]').innerHTML = P.svg('Familia de primitivas y pendiente en un punto');
    $(root, '[data-out]').innerHTML = 'Pendiente de F en x₀ = ' + N(x0, 2) + ': <b>' + N(m, 4) + '</b> = f(x₀) para cualquier C.<br>Mover C sube o baja la curva, pero no cambia su pendiente: por eso todas las F + C son primitivas de la misma f.'; }
  $$(root, 'input,select').forEach(function (i) { i.addEventListener('input', calc); }); calc();
},
/* 10 · sumas de Riemann */
riemann: function (root) {
  var F = [{ t: 'f(x) = 2x − x² en [0, 2]', f: function (x) { return 2 * x - x * x; }, a: 0, b: 2, I: 4 / 3, yr: [-.1, 1.2] },
           { t: 'f(x) = x² en [0, 1]', f: function (x) { return x * x; }, a: 0, b: 1, I: 1 / 3, yr: [-.05, 1.1] },
           { t: 'f(x) = sen x en [0, π]', f: Math.sin, a: 0, b: Math.PI, I: 2, yr: [-.1, 1.15] }];
  root.innerHTML += '<div class="ctl"><label>Función <select data-k="f">' + F.map(function (o, i) { return '<option value="' + i + '">' + o.t + '</option>'; }).join('') + '</select></label>' + slider('n', 'rectángulos n =', 1, 60, 1, 6) + '<label>Altura <select data-k="m"><option value="0">izquierda</option><option value="1" selected>punto medio</option><option value="2">derecha</option></select></label></div><div data-svg></div><div class="out" data-out></div>';
  function calc() { var o = F[+$(root, '[data-k="f"]').value], n = V(root, 'n'), md = +$(root, '[data-k="m"]').value, h = (o.b - o.a) / n, S = 0; O(root, 'n', n);
    var P = Plot(420, 250, [o.a - .1 * (o.b - o.a), o.b + .1 * (o.b - o.a)], o.yr, 26).axes();
    for (var i = 0; i < n; i++) { var x = o.a + i * h, y = o.f(x + h * md / 2); S += y * h; P.rect(x, 0, h, y, 'var(--c4)', .3); }
    P.fn(o.f, CSS.ac, 3, false, o.a, o.b);
    $(root, '[data-svg]').innerHTML = P.svg('Rectángulos bajo la curva');
    $(root, '[data-out]').innerHTML = 'Suma de los ' + n + ' rectángulos: <b>' + N(S, 5) + '</b><br>Área exacta con Barrow: <b>' + N(o.I, 5) + '</b> · error = ' + N(Math.abs(S - o.I), 5); }
  $$(root, 'input,select').forEach(function (i) { i.addEventListener('input', calc); }); calc();
},
/* 11 · Bayes */
bayes: function (root) {
  root.innerHTML += '<div class="ctl">' + slider('pa', 'P(A)', 0, 1, .05, .5) + slider('pb', 'P(B)', 0, 1, .05, .3) + '</div><div class="ctl">' + slider('na', 'P(N|A)', 0, 1, .05, .1) + slider('nb', 'P(N|B)', 0, 1, .05, .2) + slider('nc', 'P(N|C)', 0, 1, .05, .4) + '</div><div data-svg></div><div class="out" data-out></div>';
  function calc() { var pa = V(root, 'pa'), pb = Math.min(V(root, 'pb'), 1 - pa), pc = Math.max(0, 1 - pa - pb), q = [V(root, 'na'), V(root, 'nb'), V(root, 'nc')], p = [pa, pb, pc], j = p.map(function (x, i) { return x * q[i]; }), T = j[0] + j[1] + j[2];
    $(root, '[data-k="pb"]').value = pb; O(root, 'pa', N(pa, 2)); O(root, 'pb', N(pb, 2)); O(root, 'na', N(q[0], 2)); O(root, 'nb', N(q[1], 2)); O(root, 'nc', N(q[2], 2));
    var s = '<svg viewBox="0 0 420 270" role="img" aria-label="Árbol y cuadrado de áreas">', x0 = 0, L = ['A', 'B', 'C'], C = [CSS.c2, CSS.c3, CSS.c5];
    for (var i = 0; i < 3; i++) { var w = p[i] * 250, hN = q[i] * 200;
      s += '<rect x="' + (10 + x0) + '" y="20" width="' + w + '" height="200" fill="' + C[i] + '" fill-opacity=".15" stroke="' + C[i] + '"/>';
      s += '<rect x="' + (10 + x0) + '" y="' + (220 - hN) + '" width="' + w + '" height="' + hN + '" fill="' + CSS.c4 + '" fill-opacity=".55"/>';
      if (w > 18) s += '<text x="' + (10 + x0 + w / 2) + '" y="246" text-anchor="middle" font-weight="700" fill="' + C[i] + '">' + L[i] + '</text>';
      x0 += w; }
    s += '<text x="275" y="60" fill="' + CSS.fg + '" font-size="15">Anchura: P(zona)</text><text x="275" y="85" fill="' + CSS.fg + '" font-size="15">Altura naranja: P(N|zona)</text><text x="275" y="125" fill="' + CSS.c4 + '" font-weight="700" font-size="16">Área naranja = P(N)</text><text x="275" y="150" fill="' + CSS.fg + '" font-size="15">= ' + N(T, 4) + '</text></svg>';
    $(root, '[data-svg]').innerHTML = s;
    $(root, '[data-out]').innerHTML = 'P(C) = 1 − P(A) − P(B) = ' + N(pc, 2) + '<br>P(N) = ' + j.map(function (x) { return N(x, 4); }).join(' + ') + ' = <b>' + N(T, 4) + '</b><br>' + (T > 0 ? 'Bayes: P(A|N) = <b>' + N(j[0] / T, 4) + '</b> · P(B|N) = <b>' + N(j[1] / T, 4) + '</b> · P(C|N) = <b>' + N(j[2] / T, 4) + '</b>' : 'P(N) = 0: no se puede aplicar Bayes.'); }
  $$(root, 'input').forEach(function (i) { i.addEventListener('input', calc); }); calc();
},
/* 12 · binomial y normal */
binormal: function (root) {
  root.innerHTML += '<div class="ctl">' + slider('n', 'n =', 2, 100, 1, 30) + slider('p', 'p =', .05, .95, .05, .3) + slider('k', 'k =', 0, 100, 1, 10) + '</div><div data-svg></div><div class="out" data-out></div>';
  function calc() { var n = V(root, 'n'), p = V(root, 'p'), sk = $(root, '[data-k="k"]'); sk.max = n; var k = Math.min(V(root, 'k'), n); O(root, 'n', n); O(root, 'p', N(p, 2)); O(root, 'k', k);
    var mu = n * p, sg = Math.sqrt(n * p * (1 - p)), pr = [], mx = 0, cum = 0;
    for (var i = 0; i <= n; i++) { pr.push(comb(n, i) * Math.pow(p, i) * Math.pow(1 - p, n - i)); mx = Math.max(mx, pr[i]); if (i <= k) cum += pr[i]; }
    var P = Plot(440, 250, [-.8, n + .8], [0, mx * 1.15], 26).axes();
    for (i = 0; i <= n; i++) P.rect(i - .4, 0, .8, pr[i], i <= k ? 'var(--c4)' : 'var(--c2)', i <= k ? .5 : .25);
    P.fn(function (x) { return Math.exp(-(x - mu) * (x - mu) / (2 * sg * sg)) / (sg * Math.sqrt(2 * Math.PI)); }, CSS.ac, 3);
    $(root, '[data-svg]').innerHTML = P.svg('Barras de la binomial y campana normal');
    var z = (k + .5 - mu) / sg, ap = Phi(z), okA = mu >= 5 && n * (1 - p) >= 5;
    $(root, '[data-out]').innerHTML = 'X ~ B(' + n + '; ' + N(p, 2) + ') · μ = np = <b>' + N(mu, 3) + '</b> · σ = √(np(1 − p)) = <b>' + N(sg, 4) + '</b><br>Exacta: P(X ≤ ' + k + ') = <b>' + N(cum, 4) + '</b><br>Normal con corrección: P(Z ≤ (' + k + ' + 0,5 − ' + N(mu, 2) + ')/' + N(sg, 3) + ') = P(Z ≤ ' + N(z, 2) + ') = <b>' + N(ap, 4) + '</b><br>' + (okA ? '✓ np ≥ 5 y n(1 − p) ≥ 5: la aproximación es buena.' : '⚠ np o n(1 − p) es menor que 5: la aproximación no es fiable.'); }
  $$(root, 'input').forEach(function (i) { i.addEventListener('input', calc); }); calc();
}
};

function monta() {
  $$(document, '.sim[data-sim]').forEach(function (root) {
    var id = root.getAttribute('data-sim'), fn = SIMS[id]; if (!fn || root.__ok) return; root.__ok = true;
    var m = $(root, '.muted'); if (m) m.remove();
    try { fn(root); } catch (e) { root.insertAdjacentHTML('beforeend', '<p class="muted">No se pudo cargar el simulador.</p>'); if (window.console) console.error(e); }
  });
}
/* las guías pueden añadir simuladores propios en sims-guia.js: window.AE_SIMS.id = function (root) {…} */
window.AE_SIMS = SIMS;
window.AE_SIMS_H = { N: N, el: el, $: $, $$: $$, num: num, slider: slider, box: box, grid: grid, readM: readM, V: V, O: O, Plot: Plot, CSS: CSS, comb: comb, Phi: Phi, rank: rank, det3: det3 };
window.AE_simsMonta = monta;
if (document.readyState === 'complete') monta(); else document.addEventListener('DOMContentLoaded', monta);
})();
