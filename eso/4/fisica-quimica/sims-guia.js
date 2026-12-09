/* Simuladores propios de Física y Química de 4.º de ESO. Se registran en window.AE_SIMS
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
var D = Math.PI / 180;
function fr(v) { var s = E(v, 3); if (s.indexOf(',') >= 0) s = s.replace(/0+$/, '').replace(/,$/, ''); return s; }
var g0 = 9.8;
function bar(lab, v, max, c, u) { var w = Math.max(0, Math.min(100, 100 * v / (max || 1))); return '<div style="display:flex;align-items:center;gap:8px;margin:3px 0"><span style="width:11em;font-size:.92em">' + lab + '</span><span style="flex:1;background:var(--line);border-radius:6px;height:14px;overflow:hidden"><span style="display:block;height:100%;width:' + w.toFixed(1) + '%;background:' + c + '"></span></span><span style="width:6.5em;text-align:right">' + u + '</span></div>'; }
function sub(f) { return f.replace(/(\d+)/g, '<sub>$1</sub>'); }

/* 1 · mol */
var SUST = [['H2O', 'agua', { H: 2, O: 1 }], ['CO2', 'dióxido de carbono', { C: 1, O: 2 }], ['NaCl', 'cloruro de sodio', { Na: 1, Cl: 1 }], ['C6H12O6', 'glucosa', { C: 6, H: 12, O: 6 }],
  ['CaCO3', 'carbonato de calcio', { Ca: 1, C: 1, O: 3 }], ['NH3', 'amoníaco', { N: 1, H: 3 }], ['CH4', 'metano', { C: 1, H: 4 }], ['H2SO4', 'ácido sulfúrico', { H: 2, S: 1, O: 4 }], ['C2H6O', 'etanol', { C: 2, H: 6, O: 1 }]];
var MA = { H: 1.008, C: 12.011, N: 14.007, O: 15.999, Na: 22.990, Cl: 35.45, Ca: 40.078, S: 32.06 };
S.mol = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('s', 'Sustancia', SUST.map(function (s) { return s[0].replace(/\d/g, function (d) { return '₀₁₂₃₄₅₆₇₈₉'[d]; }) + ' · ' + s[1]; })) + inp('m', 'masa (g)', 45) + '</div><div class="out" data-out></div>';
  wire(root, function () { var s = SUST[SV(root, 's')], m = num(root, 'm'), M = 0, k;
    for (k in s[2]) M += s[2][k] * MA[k];
    var n = m / M, N = n * 6.022e23, html = '<b>' + sub(s[0]) + '</b>: M = ' + E(M, 2) + ' g/mol<br>n = ' + E(m, 2) + ' / ' + E(M, 2) + ' = <b>' + fr(n) + ' mol</b><br>N = n · Nₐ = <b>' + N.toExponential(3).replace('.', ',').replace('e+', '·10^') + '</b> moléculas<br>';
    for (k in s[2]) { var p = 100 * s[2][k] * MA[k] / M; html += bar(k + ' (' + s[2][k] + ' por molécula)', p, 100, k === 'O' ? CSS.c4 : k === 'H' ? CSS.c2 : CSS.ac, E(p, 1) + ' %') ; }
    $(root, '[data-out]').innerHTML = html + '<span class="muted">Átomos totales: ' + (N * Object.keys(s[2]).reduce(function (a, k) { return a + s[2][k]; }, 0)).toExponential(2).replace('.', ',').replace('e+', '·10^') + '</span>'; });
};

/* 2 · gases */
S.gases = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('n', 'moles n', .2, 4, .1, 2) + slider('T', 'temperatura (K)', 100, 600, 10, 300) + slider('V', 'volumen (L)', 2, 30, .5, 10) + '</div><div data-svg></div><div class="out" data-out></div>';
  var seed = []; for (var i = 0; i < 60; i++) seed.push([Math.random(), Math.random(), Math.random() * 6.283]);
  wire(root, function () { var n = V(root, 'n'), Tk = V(root, 'T'), Vl = V(root, 'V'); O(root, 'n', fr(n)); O(root, 'T', Tk + ' K (' + (Tk - 273) + ' °C)'); O(root, 'V', fr(Vl));
    var p = n * 0.082 * Tk / Vl, bw = 40 + 160 * Vl / 30, s = '<rect x="10" y="20" width="' + bw + '" height="160" fill="none" stroke="' + CSS.fg + '" stroke-width="2"/>', np = Math.round(n * 15), L = 4 + 10 * Math.sqrt(Tk / 600);
    for (var i = 0; i < np; i++) { var x = 16 + seed[i][0] * (bw - 12), y = 26 + seed[i][1] * 148, a = seed[i][2];
      s += '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="3.5" fill="' + CSS.ac + '"/><line x1="' + x.toFixed(1) + '" y1="' + y.toFixed(1) + '" x2="' + (x + L * Math.cos(a)).toFixed(1) + '" y2="' + (y + L * Math.sin(a)).toFixed(1) + '" stroke="' + CSS.c4 + '" stroke-width="1.5"/>'; }
    var P = Plot(300, 200, [0, 31], [0, 20], 28); P.axes(); P.fn(function (v) { return n * 0.082 * Tk / v; }, CSS.c2, 2, false, 1, 31); P.dot(Vl, Math.min(p, 20), CSS.c4, 6); P.text(30, 18.5, 'p (atm)', CSS.mu, 'end'); P.text(29, 1, 'V (L)', CSS.mu, 'end');
    $(root, '[data-svg]').innerHTML = svgw(560, 200, s + '<g transform="translate(250,0)">' + P.s + '</g>');
    $(root, '[data-out]').innerHTML = 'p = nRT/V = ' + fr(n) + ' · 0,082 · ' + Tk + ' / ' + fr(Vl) + ' = <b>' + E(p, 2) + ' atm</b>' + (p > 20 ? ' (fuera de la gráfica)' : '') + '<br><span class="muted">Las flechas indican la rapidez media de las partículas, que crece con √T. La curva es la isoterma a ' + Tk + ' K.</span>'; });
};

/* 3 · configuración electrónica */
var SIMB = 'H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn'.split(' ');
var ORD = ['1s', '2s', '2p', '3s', '3p', '4s', '3d', '4p', '5s', '4d', '5p', '6s', '4f', '5d', '6p'], CAP = { s: 2, p: 6, d: 10, f: 14 };
S.configuracion = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('z', 'número atómico Z', 1, 86, 1, 26) + '</div><div class="out" data-out></div><div data-svg></div>';
  wire(root, function () { var z = V(root, 'z'), r = z, cf = [], i;
    for (i = 0; i < ORD.length && r > 0; i++) { var c = Math.min(r, CAP[ORD[i][1]]); cf.push([ORD[i], c]); r -= c; }
    var nmax = 0, last = cf[cf.length - 1]; cf.forEach(function (o) { nmax = Math.max(nmax, +o[0][0]); });
    var bl = last[0][1], ns = 0, np = 0, nd = 0; cf.forEach(function (o) { if (+o[0][0] === nmax && o[0][1] === 's') ns = o[1]; if (+o[0][0] === nmax && o[0][1] === 'p') np = o[1]; if (o[0][1] === 'd' && +o[0][0] === nmax - 1) nd = o[1]; });
    var gr = bl === 's' ? (z === 2 ? 18 : ns) : bl === 'p' ? 12 + np : bl === 'd' ? ns + nd : 3;
    var txtc = cf.map(function (o) { return o[0] + '<sup>' + o[1] + '</sup>'; }).join(' ');
    var exc = { 24: 'Excepción real: [Ar] 4s¹ 3d⁵ (subnivel d semilleno).', 29: 'Excepción real: [Ar] 4s¹ 3d¹⁰ (subnivel d lleno).', 42: 'Excepción real: [Kr] 5s¹ 4d⁵.', 47: 'Excepción real: [Kr] 5s¹ 4d¹⁰.', 79: 'Excepción real: [Xe] 4f¹⁴ 6s¹ 5d¹⁰.' };
    var s = '', x = 6;
    var vis = cf.slice(-3);
    vis.forEach(function (o) { var nOrb = CAP[o[0][1]] / 2, e = o[1]; s += T(x + nOrb * 17, 16, o[0], CSS.fg, 13, 'middle', true);
      for (var k = 0; k < nOrb; k++) { var up = e > k ? 1 : 0, dn = e > nOrb + k ? 1 : 0; s += '<rect x="' + (x + k * 34) + '" y="24" width="32" height="34" fill="none" stroke="' + CSS.mu + '"/>' + (up ? T(x + k * 34 + 10, 48, '↑', CSS.ac, 18, 'middle', true) : '') + (dn ? T(x + k * 34 + 22, 48, '↓', CSS.c4, 18, 'middle', true) : ''); }
      x += nOrb * 34 + 24; });
    var desap = 0; cf.forEach(function (o) { var nO = CAP[o[0][1]] / 2; desap += o[1] <= nO ? o[1] : 2 * nO - o[1]; });
    $(root, '[data-out]').innerHTML = '<b style="font-size:1.15em">' + SIMB[z - 1] + '</b> (Z = ' + z + ')<br>' + txtc + '<br>Periodo <b>' + nmax + '</b> · grupo <b>' + gr + '</b> · bloque <b>' + bl + '</b> · electrones desapareados: <b>' + desap + '</b>' + (exc[z] ? '<br><span class="muted">' + exc[z] + '</span>' : '');
    $(root, '[data-svg]').innerHTML = svgw(Math.max(x, 200), 64, s); });
};

/* 4 · enlace */
var EN = [['H', 2.20, 0], ['Li', .98, 1], ['C', 2.55, 0], ['N', 3.04, 0], ['O', 3.44, 0], ['F', 3.98, 0], ['Na', .93, 1], ['Mg', 1.31, 1], ['Al', 1.61, 1], ['Si', 1.90, 0], ['P', 2.19, 0], ['S', 2.58, 0], ['Cl', 3.16, 0], ['K', .82, 1], ['Ca', 1.00, 1], ['Fe', 1.83, 1], ['Cu', 1.90, 1], ['Br', 2.96, 0], ['I', 2.66, 0], ['Cs', .79, 1]];
S.enlace = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('a', 'Elemento A', EN.map(function (e) { return e[0] + ' (' + E(e[1], 2) + ')'; }), 6) + sel('b', 'Elemento B', EN.map(function (e) { return e[0] + ' (' + E(e[1], 2) + ')'; }), 12) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var A = EN[SV(root, 'a')], B = EN[SV(root, 'b')], d = Math.abs(A[1] - B[1]), tipo, ex;
    if (A[2] && B[2]) { tipo = 'metálico'; ex = 'Dos metales: red de cationes en un mar de electrones (aleación).'; }
    else if (d > 1.7) { tipo = 'iónico'; ex = 'Gran diferencia: el menos electronegativo cede electrones y se forman iones.'; }
    else if (d >= 0.4) { tipo = 'covalente polar'; ex = 'Se comparten electrones, pero desplazados hacia el más electronegativo (δ−).'; }
    else { tipo = 'covalente apolar'; ex = 'Electronegatividades casi iguales: los electrones se comparten por igual.'; }
    var hi = A[1] >= B[1] ? 1 : 0, sh = tipo === 'metálico' ? 0 : Math.min(d / 2.5, 1) * 60 * (hi ? -1 : 1);
    var s = '<circle cx="150" cy="70" r="34" fill="' + CSS.ac + '" fill-opacity=".25" stroke="' + CSS.ac + '"/><circle cx="330" cy="70" r="34" fill="' + CSS.c2 + '" fill-opacity=".25" stroke="' + CSS.c2 + '"/>' + T(150, 76, A[0], CSS.fg, 18, 'middle', true) + T(330, 76, B[0], CSS.fg, 18, 'middle', true);
    s += '<ellipse cx="' + (240 + sh) + '" cy="70" rx="' + (tipo === 'iónico' ? 22 : 40) + '" ry="16" fill="' + CSS.c4 + '" fill-opacity=".5"/>' + T(240 + sh, 75, 'e⁻ e⁻', CSS.fg, 12, 'middle');
    if (tipo !== 'metálico' && d >= .4) { s += T(150, 128, hi ? 'δ−' : 'δ+', CSS.c4, 15, 'middle', true) + T(330, 128, hi ? 'δ+' : 'δ−', CSS.c4, 15, 'middle', true); }
    $(root, '[data-svg]').innerHTML = svgw(480, 140, s);
    $(root, '[data-out]').innerHTML = 'ΔEN = |' + E(A[1], 2) + ' − ' + E(B[1], 2) + '| = <b>' + E(d, 2) + '</b> → enlace <b>' + tipo + '</b><br>' + ex + '<br><span class="muted">Límites orientativos: &lt; 0,4 apolar · 0,4–1,7 polar · &gt; 1,7 iónico. Son una regla aproximada, no una frontera exacta.</span>'; });
};

/* 5 · estequiometría */
S.esteq = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('h', 'masa de H₂ (g)', 0, 20, .5, 10) + slider('o', 'masa de O₂ (g)', 0, 120, 2, 64) + '</div><div class="out" data-out></div>';
  wire(root, function () { var mh = V(root, 'h'), mo = V(root, 'o'); O(root, 'h', fr(mh)); O(root, 'o', fr(mo));
    var nh = mh / 2.016, no = mo / 31.998, lim, nw, sh = 0, so = 0;
    if (nh / 2 <= no) { lim = 'H₂'; nw = nh; so = no - nh / 2; } else { lim = 'O₂'; nw = 2 * no; sh = nh - 2 * no; }
    var mw = nw * 18.015, mx = Math.max(mh + mo, 1);
    $(root, '[data-out]').innerHTML = '2 H₂ + O₂ → 2 H₂O<br>H₂: ' + fr(nh) + ' mol (÷2 = ' + fr(nh / 2) + ') · O₂: ' + fr(no) + ' mol (÷1 = ' + fr(no) + ')<br>' + (mh * mo === 0 ? 'Falta un reactivo: no hay reacción.' : 'Reactivo limitante: <b>' + lim + '</b>') + '<br>' +
      bar('Agua formada', mw, mx, CSS.ac, E(mw, 2) + ' g') + bar('Sobra H₂', sh * 2.016, mx, CSS.c2, E(sh * 2.016, 2) + ' g') + bar('Sobra O₂', so * 31.998, mx, CSS.c4, E(so * 31.998, 2) + ' g') +
      '<span class="muted">Comprueba Lavoisier: ' + E(mh + mo, 2) + ' g = ' + E(mw + sh * 2.016 + so * 31.998, 2) + ' g.</span>'; });
};

/* 6 · orgánica */
var PRE = ['met', 'et', 'prop', 'but', 'pent', 'hex'];
S.organica = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('n', 'nº de carbonos', 1, 6, 1, 3) + sel('t', 'Tipo', ['alcano (solo simples)', 'alqueno (C=C en C1)', 'alquino (C≡C en C1)', 'alcohol (–OH en C1)', 'aldehído (–CHO)', 'cetona (C=O en C2)', 'ácido carboxílico']) + '</div><div class="out" data-out></div><div data-quiz style="margin-top:10px"></div>';
  wire(root, function () { var n = V(root, 'n'), t = SV(root, 't'), p = PRE[n - 1], nom, f, sd, H; O(root, 'n', n);
    var cad = function (a) { return a.join('–'); }, mid = []; for (var i = 0; i < n; i++) mid.push('CH₂');
    if ((t === 1 || t === 2) && n < 2) { $(root, '[data-out]').innerHTML = 'Hace falta al menos 2 carbonos para un enlace doble o triple.'; return; }
    if (t === 5 && n < 3) { $(root, '[data-out]').innerHTML = 'Una cetona necesita al menos 3 carbonos (el C=O no puede estar en un extremo).'; return; }
    if (t === 0) { H = 2 * n + 2; nom = p + 'ano'; sd = n === 1 ? 'CH₄' : cad(['CH₃'].concat(mid.slice(2), ['CH₃'])); f = 'C' + n + 'H' + H; }
    if (t === 1) { H = 2 * n; nom = n <= 3 ? p + 'eno' : p + '-1-eno'; sd = 'CH₂=' + (n === 2 ? 'CH₂' : cad(['CH'].concat(mid.slice(3), ['CH₃']))); f = 'C' + n + 'H' + H; }
    if (t === 2) { H = 2 * n - 2; nom = n <= 3 ? p + 'ino' : p + '-1-ino'; sd = 'CH≡' + (n === 2 ? 'CH' : cad(['C'].concat(mid.slice(3), ['CH₃']))); f = 'C' + n + 'H' + H; }
    if (t === 3) { H = 2 * n + 2; nom = n <= 2 ? p + 'anol' : p + 'an-1-ol'; sd = n === 1 ? 'CH₃OH' : cad(['CH₃'].concat(mid.slice(2), ['CH₂OH'])); f = 'C' + n + 'H' + H + 'O'; }
    if (t === 4) { H = 2 * n; nom = p + 'anal'; sd = n === 1 ? 'HCHO' : cad(['CH₃'].concat(mid.slice(2), ['CHO'])); f = 'C' + n + 'H' + H + 'O'; }
    if (t === 5) { H = 2 * n; nom = n <= 4 ? p + 'anona' : p + 'an-2-ona'; sd = cad(['CH₃', 'CO'].concat(mid.slice(3), ['CH₃'])); f = 'C' + n + 'H' + H + 'O'; }
    if (t === 6) { H = 2 * n; nom = 'ácido ' + p + 'anoico'; sd = n === 1 ? 'HCOOH' : cad(['CH₃'].concat(mid.slice(2), ['COOH'])); f = 'C' + n + 'H' + H + 'O₂'; }
    $(root, '[data-out]').innerHTML = 'Nombre IUPAC: <b style="font-size:1.1em">' + nom + '</b><br>Semidesarrollada: <b>' + sd + '</b><br>Molecular: <b>' + sub(f.replace(/H(\d+)/, 'H$1').replace('C1H', 'CH')) + '</b>' + (t === 5 && n === 3 ? '<br><span class="muted">Nombre común: acetona.</span>' : '') + (t === 6 && n === 2 ? '<br><span class="muted">Nombre común: ácido acético (vinagre).</span>' : ''); });
  quiz($(root, '[data-quiz]'), [
    { q: 'CH₃–CH₂–CH₂OH es…', o: ['propan-1-ol', 'propanal', 'propanona', 'ácido propanoico'], a: 0, why: 'Grupo –OH en el carbono 1.' },
    { q: 'CH₃–CO–CH₃ es…', o: ['propanal', 'propanona', 'propan-2-ol', 'metoxietano'], a: 1, why: 'C=O en un carbono interior: cetona.' },
    { q: 'CH≡CH es…', o: ['eteno', 'etano', 'etino', 'etanol'], a: 2, why: 'Triple enlace: -ino. Se llama también acetileno.' },
    { q: 'HCOOH es…', o: ['metanal', 'ácido metanoico', 'metanol', 'metano'], a: 1, why: 'Grupo carboxilo con un solo carbono (ácido fórmico).' },
    { q: 'CH₂=CH–CH₂–CH₃ es…', o: ['but-2-eno', 'butano', 'but-1-eno', 'butino'], a: 2, why: 'Doble enlace entre C1 y C2.' },
    { q: 'CH₃–CH₂–CHO es…', o: ['propanona', 'propanal', 'propan-1-ol', 'ácido propanoico'], a: 1, why: 'Grupo –CHO en el extremo: aldehído.' } ], 'Nombra');
};

/* 7 · MRUA */
S.mrua = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('v', 'v₀ (m/s)', -10, 30, 1, 0) + slider('a', 'a (m/s²)', -5, 5, .5, 2) + slider('t', 't (s)', 0, 10, .1, 10) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var v0 = V(root, 'v'), a = V(root, 'a'), t = V(root, 't'); O(root, 'v', v0); O(root, 'a', fr(a)); O(root, 't', fr(t));
    var x = function (s) { return v0 * s + a * s * s / 2; }, v = function (s) { return v0 + a * s; }, xs = [], k;
    for (k = 0; k <= 100; k++) xs.push(x(k / 10)); var xmin = Math.min.apply(null, xs.concat([0])), xmax = Math.max.apply(null, xs.concat([10]));
    var P1 = Plot(260, 190, [0, 10], [xmin, xmax], 26).axes().fn(x, CSS.ac, 2.5, false, 0, 10).dot(t, x(t), CSS.c4, 5).text(10, xmax, 'x (m)', CSS.mu, 'end');
    var vs = [v(0), v(10), 0], vmin = Math.min.apply(null, vs) - 1, vmax = Math.max.apply(null, vs) + 1;
    var P2 = Plot(260, 190, [0, 10], [vmin, vmax], 26).axes().fn(v, CSS.c2, 2.5, false, 0, 10).dot(t, v(t), CSS.c4, 5).text(10, vmax, 'v (m/s)', CSS.mu, 'end');
    var cx = 20 + 500 * (x(t) - xmin) / (xmax - xmin || 1);
    var road = '<line x1="20" y1="232" x2="520" y2="232" stroke="' + CSS.mu + '" stroke-width="2"/><rect x="' + (cx - 14).toFixed(1) + '" y="216" width="28" height="12" rx="4" fill="' + CSS.ac + '"/><circle cx="' + (cx - 7).toFixed(1) + '" cy="230" r="4" fill="' + CSS.fg + '"/><circle cx="' + (cx + 7).toFixed(1) + '" cy="230" r="4" fill="' + CSS.fg + '"/>';
    $(root, '[data-svg]').innerHTML = svgw(540, 240, P1.s + '<g transform="translate(275,0)">' + P2.s + '</g>' + road);
    var tp = a !== 0 ? -v0 / a : NaN;
    $(root, '[data-out]').innerHTML = 'x(' + fr(t) + ') = ' + fr(v0) + '·' + fr(t) + ' + ½·' + fr(a) + '·' + fr(t) + '² = <b>' + E(x(t), 2) + ' m</b> · v = <b>' + E(v(t), 2) + ' m/s</b> (' + E(v(t) * 3.6, 1) + ' km/h)' +
      (tp > 0 && tp <= 10 ? '<br><span class="muted">En t = ' + E(tp, 2) + ' s la velocidad es cero: el móvil se para y da la vuelta (cambia la pendiente de x-t).</span>' : ''); });
};

/* 8 · tiro parabólico */
S.tiro = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('v', 'v₀ (m/s)', 5, 30, 1, 20) + slider('a', 'ángulo (°)', 0, 90, 1, 45) + slider('h', 'altura inicial (m)', 0, 30, 1, 0) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var v0 = V(root, 'v'), al = V(root, 'a') * D, h = V(root, 'h'); O(root, 'v', v0); O(root, 'a', V(root, 'a') + '°'); O(root, 'h', h);
    var vx = v0 * Math.cos(al), vy = v0 * Math.sin(al), tv = (vy + Math.sqrt(vy * vy + 2 * g0 * h)) / g0, R = vx * tv, hm = h + vy * vy / (2 * g0);
    var xm = Math.max(R * 1.1, 10), ym = Math.max(hm * 1.25, xm * 0.35), P = Plot(540, 260, [0, xm], [0, ym], 30).axes();
    P.fn(function (x) { if (vx < 1e-6) return NaN; var s = x / vx; return h + vy * s - g0 * s * s / 2; }, CSS.ac, 3, false, 0, Math.max(R, .01));
    if (vx < 1e-6) P.seg(0, h, 0, hm, CSS.ac, 3);
    P.dot(R, 0, CSS.c4, 6).dot(vy * vx / g0, hm, CSS.c2, 5).text(xm, ym * .04, 'x (m)', CSS.mu, 'end');
    $(root, '[data-svg]').innerHTML = P.svg('Trayectoria del tiro');
    $(root, '[data-out]').innerHTML = 'vₓ = ' + E(vx, 2) + ' m/s · v₀ᵧ = ' + E(vy, 2) + ' m/s<br>Tiempo de vuelo: <b>' + E(tv, 2) + ' s</b> · Alcance: <b>' + E(R, 1) + ' m</b> · Altura máxima: <b>' + E(hm, 1) + ' m</b>' +
      (h === 0 ? '<br><span class="muted">Desde el suelo, el ángulo ' + (90 - V(root, 'a')) + '° da el mismo alcance.</span>' : '<br><span class="muted">Desde altura, el ángulo de máximo alcance es algo menor de 45°.</span>'); });
};

/* 9 · plano inclinado */
S.plano = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('a', 'ángulo (°)', 0, 60, 1, 30) + slider('m', 'masa (kg)', 1, 20, 1, 5) + slider('u', 'coeficiente μ', 0, 1, .05, .2) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var al = V(root, 'a') * D, m = V(root, 'm'), u = V(root, 'u'); O(root, 'a', V(root, 'a') + '°'); O(root, 'm', m); O(root, 'u', fr(u));
    var P = m * g0, Px = P * Math.sin(al), N = P * Math.cos(al), Fr = Math.min(u * N, Px), acc = Px > u * N ? g0 * (Math.sin(al) - u * Math.cos(al)) : 0;
    var x0 = 30, y0 = 210, L = 340, x1 = x0 + L * Math.cos(al), y1 = y0 - L * Math.sin(al), cx = x0 + 200 * Math.cos(al), cy = y0 - 200 * Math.sin(al);
    var ux = Math.cos(al), uy = -Math.sin(al), nx = -Math.sin(al), ny = -Math.cos(al), bx = cx + nx * 18, by = cy + ny * 18, sc = 90 / P;
    var s = '<polygon points="' + x0 + ',' + y0 + ' ' + x1.toFixed(1) + ',' + y0 + ' ' + x1.toFixed(1) + ',' + y1.toFixed(1) + '" fill="' + CSS.mu + '" fill-opacity=".15" stroke="' + CSS.mu + '"/>';
    s += '<rect x="-22" y="-36" width="44" height="36" fill="' + CSS.ac + '" fill-opacity=".35" stroke="' + CSS.ac + '" transform="translate(' + cx.toFixed(1) + ',' + cy.toFixed(1) + ') rotate(' + (-V(root, 'a')) + ')"/>';
    function arr(dx, dy, c, lab) { var ex = bx + dx, ey = by + dy; return '<line x1="' + bx.toFixed(1) + '" y1="' + by.toFixed(1) + '" x2="' + ex.toFixed(1) + '" y2="' + ey.toFixed(1) + '" stroke="' + c + '" stroke-width="3"/><circle cx="' + ex.toFixed(1) + '" cy="' + ey.toFixed(1) + '" r="3.5" fill="' + c + '"/>' + T(ex + 6, ey + 4, lab, c, 12, 'start', true); }
    s += arr(0, P * sc, CSS.c4, 'P') + arr(nx * N * sc, ny * N * sc, CSS.c2, 'N') + (Fr > 0 ? arr(ux * Fr * sc, uy * Fr * sc, CSS.c6, 'Fr') : '');
    $(root, '[data-svg]').innerHTML = svgw(520, 240, s);
    $(root, '[data-out]').innerHTML = 'P = ' + E(P, 1) + ' N · Pₓ = mg·sen α = ' + E(Px, 1) + ' N · N = mg·cos α = ' + E(N, 1) + ' N · μN = ' + E(u * N, 1) + ' N<br>' +
      (acc > 0 ? 'Pₓ &gt; μN: el bloque <b>desliza</b> con a = g(sen α − μ cos α) = <b>' + E(acc, 2) + ' m/s²</b> (no depende de la masa).' : 'Pₓ ≤ μN: el bloque <b>se queda quieto</b>; el rozamiento estático vale ' + E(Px, 1) + ' N.') +
      '<br><span class="muted">Ángulo límite: tg α = μ → α = ' + E(Math.atan(u) / D, 1) + '°. Las flechas están a escala.</span>'; });
};

/* 10 · muelle */
var PLAN = [['Tierra', 9.8], ['Luna', 1.62], ['Marte', 3.71], ['Júpiter', 24.8]];
S.muelle = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('k', 'constante k (N/m)', 50, 500, 10, 200) + slider('m', 'masa colgada (kg)', 0, 5, .1, 2) + sel('p', 'Planeta', PLAN.map(function (p) { return p[0] + ' (g = ' + E(p[1], 2) + ')'; })) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var k = V(root, 'k'), m = V(root, 'm'), pl = PLAN[SV(root, 'p')], F = m * pl[1], dx = F / k; O(root, 'k', k); O(root, 'm', fr(m));
    var L0 = 60, Lp = L0 + Math.min(dx, 1.2) * 120, s = '<line x1="20" y1="14" x2="140" y2="14" stroke="' + CSS.fg + '" stroke-width="4"/>', d = 'M80 14', nz = 12;
    for (var i = 1; i <= nz; i++) d += ' L' + (i % 2 ? 68 : 92) + ' ' + (14 + Lp * i / (nz + 1)).toFixed(1);
    d += ' L80 ' + (14 + Lp).toFixed(1); s += '<path d="' + d + '" fill="none" stroke="' + CSS.ac + '" stroke-width="2.5"/>';
    var bs = 14 + 10 * Math.sqrt(m + .2); s += '<rect x="' + (80 - bs / 2) + '" y="' + (14 + Lp) + '" width="' + bs + '" height="' + bs + '" fill="' + CSS.c4 + '" fill-opacity=".5" stroke="' + CSS.c4 + '"/>';
    s += '<line x1="120" y1="' + (14 + L0) + '" x2="150" y2="' + (14 + L0) + '" stroke="' + CSS.mu + '" stroke-dasharray="4 3"/>' + T(154, 18 + L0, 'sin carga', CSS.mu, 11, 'start');
    var Fm = 5 * 24.8, P = Plot(300, 230, [0, Math.max(1.3 * dx, .3)], [0, Math.max(1.3 * F, 10)], 30).axes().fn(function (x) { return k * x; }, CSS.ac, 2.5).dot(dx, F, CSS.c4, 6).text(Math.max(1.3 * dx, .3), Math.max(1.3 * F, 10) * .94, 'F (N)', CSS.mu, 'end');
    $(root, '[data-svg]').innerHTML = svgw(540, 240, s + '<g transform="translate(230,0)">' + P.s + '</g>');
    $(root, '[data-out]').innerHTML = 'Peso en ' + pl[0] + ': P = ' + fr(m) + ' · ' + E(pl[1], 2) + ' = <b>' + E(F, 2) + ' N</b><br>Alargamiento: Δx = P/k = <b>' + E(dx * 100, 1) + ' cm</b>' + (dx > 1.2 ? ' <span class="muted">(el dibujo se corta: en la realidad se superaría el límite elástico)</span>' : '') + '<br><span class="muted">La masa es la misma en todos los planetas; el peso no. La pendiente de la recta F-Δx es k.</span>'; });
};

/* 11 · montaña rusa */
function pista(x) { return x < 5 ? 20 - 18 * (1 - Math.cos(x * Math.PI / 5)) / 2 : 2 + 8 * (1 - Math.cos((x - 5) * Math.PI / 5)) / 2; }
S.montana = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('x', 'posición', 0, 10, .1, 5) + slider('m', 'masa (kg)', 100, 1000, 50, 500) + slider('r', 'rozamiento (N)', 0, 600, 20, 0) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var x = V(root, 'x'), m = V(root, 'm'), fr_ = V(root, 'r'); O(root, 'x', fr(x)); O(root, 'm', m); O(root, 'r', fr_);
    var esc = 4, L = 0, px = 0, py = pista(0), n = Math.round(x * 50), stop = null, E0 = m * g0 * 20;
    for (var i = 1; i <= n; i++) { var xx = i / 50, yy = pista(xx); L += Math.hypot((xx - px) * esc, yy - py); px = xx; py = yy;
      if (stop === null && E0 - fr_ * L - m * g0 * yy < 0) stop = xx - .02; }
    var h = pista(x), Ed = fr_ * L, Ep = m * g0 * h, Ec = E0 - Ep - Ed;
    var P = Plot(540, 220, [0, 10], [0, 22], 26).axes().fn(pista, CSS.fg, 3);
    if (stop !== null) { P.dot(stop, pista(stop), CSS.c6, 8); } else P.dot(x, h, CSS.ac, 8);
    $(root, '[data-svg]').innerHTML = P.svg('Montaña rusa');
    var out = stop !== null ? '<b>La vagoneta no llega aquí</b>: se queda sin energía cinética antes (punto rojo), y vuelve hacia atrás.' :
      'Altura ' + E(h, 1) + ' m · velocidad <b>' + E(Math.sqrt(2 * Math.max(Ec, 0) / m), 2) + ' m/s</b> (' + E(3.6 * Math.sqrt(2 * Math.max(Ec, 0) / m), 0) + ' km/h)';
    $(root, '[data-out]').innerHTML = out + '<br>' + bar('Potencial', Ep, E0, CSS.c3, E(Ep / 1000, 1) + ' kJ') + bar('Cinética', Math.max(Ec, 0), E0, CSS.ac, E(Math.max(Ec, 0) / 1000, 1) + ' kJ') + bar('Disipada (calor)', Math.min(Ed, E0), E0, CSS.c6, E(Ed / 1000, 1) + ' kJ') +
      '<span class="muted">Energía inicial: m·g·20 = ' + E(E0 / 1000, 1) + ' kJ. Recorrido sobre la pista: ' + E(L, 1) + ' m. Sin rozamiento, la velocidad no depende de la masa.</span>'; });
};

/* 12 · calorímetro */
S.calor = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('m1', 'agua caliente (g)', 50, 500, 10, 200) + slider('t1', 'T caliente (°C)', 30, 100, 1, 80) + slider('m2', 'agua fría (g)', 50, 500, 10, 300) + slider('t2', 'T fría (°C)', 0, 40, 1, 20) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var m1 = V(root, 'm1'), t1 = V(root, 't1'), m2 = V(root, 'm2'), t2 = V(root, 't2'); ['m1', 't1', 'm2', 't2'].forEach(function (k) { O(root, k, V(root, k)); });
    var te = (m1 * t1 + m2 * t2) / (m1 + m2), Q = m1 / 1000 * 4180 * (t1 - te);
    function vaso(x, m, t, c) { var hh = 30 + 90 * m / 500; return '<rect x="' + x + '" y="20" width="70" height="130" fill="none" stroke="' + CSS.fg + '" stroke-width="2"/><rect x="' + (x + 2) + '" y="' + (148 - hh) + '" width="66" height="' + hh + '" fill="' + c + '" fill-opacity=".45"/>' + T(x + 35, 170, E(t, 1) + ' °C', c, 13, 'middle', true); }
    var s = vaso(20, m1, t1, CSS.c6) + T(115, 90, '+', CSS.fg, 26, 'middle', true) + vaso(140, m2, t2, CSS.ac) + T(250, 90, '→', CSS.fg, 26, 'middle', true) + vaso(290, Math.min(m1 + m2, 500), te, CSS.c4);
    $(root, '[data-svg]').innerHTML = svgw(400, 180, s);
    $(root, '[data-out]').innerHTML = m1 + '·(Tₑ − ' + t1 + ') + ' + m2 + '·(Tₑ − ' + t2 + ') = 0 → <b>Tₑ = ' + E(te, 1) + ' °C</b><br>' + bar('Calor cedido', Q, 200000, CSS.c6, E(Q / 1000, 2) + ' kJ') + bar('Calor absorbido', Q, 200000, CSS.ac, E(Q / 1000, 2) + ' kJ') +
      '<span class="muted">El calor específico del agua se simplifica porque las dos masas son de agua. Se supone que el recipiente no absorbe calor.</span>'; });
};

/* · velocidad de reacción */
S.reaccion = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('t', 'temperatura (°C)', 0, 80, 5, 20) + slider('c', 'concentración del ácido (mol/L)', 0.1, 2, 0.1, 1) + sel('s', 'Mármol', ['en un trozo', 'en trocitos', 'en polvo']) + sel('k', 'Catalizador', ['no', 'sí']) + '</div><div data-out></div>';
  wire(root, function () { var t = V(root, 't'), c = V(root, 'c'), s = SV(root, 's'), k = SV(root, 'k'); O(root, 't', t); O(root, 'c', fr(c));
    var v = c * Math.pow(2, (t - 20) / 10) * [1, 3, 9][s] * (k ? 4 : 1), tm = 120 / v;
    $(root, '[data-out]').innerHTML = '<div class="out">' + bar('velocidad relativa', Math.min(v, 60), 60, CSS.c4, E(v, 1) + ' ×') + bar('tiempo hasta acabar', Math.min(tm, 300), 300, CSS.c2, (tm < 60 ? E(tm, 0) + ' s' : E(tm / 60, 1) + ' min')) +
      'Reacción: CaCO₃ + 2 HCl → CaCl₂ + CO₂ + H₂O (el mármol burbujea).<br>' +
      'Cada 10 °C más, la velocidad se duplica aproximadamente: hay más choques y más energéticos. Más concentración = más choques. Trocear aumenta la superficie de contacto. El catalizador baja la energía de activación y no se gasta.</div>'; });
};
/* · escala de pH */
S.ph = function (root) {
  var L = [['Ácido del estómago', 1.5, 'muy ácido; ayuda a digerir'], ['Zumo de limón', 2.4, 'ácido cítrico'], ['Vinagre', 2.9, 'ácido acético'], ['Refresco de cola', 2.5, 'ácido fosfórico'], ['Café', 5, 'ligeramente ácido'],
    ['Lluvia normal', 5.6, 'CO₂ disuelto la acidifica un poco'], ['Leche', 6.6, 'casi neutra'], ['Agua pura', 7, 'neutra a 25 °C'], ['Sangre', 7.4, 'ligeramente básica; el cuerpo la regula'], ['Agua de mar', 8.1, 'ligeramente básica'],
    ['Bicarbonato en agua', 8.3, 'base débil: antiácido'], ['Jabón', 10, 'básico'], ['Amoniaco doméstico', 11.5, 'base: ¡no mezclar con lejía!'], ['Lejía', 12.5, 'muy básica y corrosiva']];
  root.innerHTML += '<div class="ctl">' + sel('i', 'Sustancia', L.map(function (x) { return x[0]; })) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var it = L[SV(root, 'i')], p = it[1], s = '';
    var cols = ['#d7301f', '#e34a33', '#f16913', '#fd8d3c', '#fdae6b', '#e6c229', '#b8d63b', '#4daf4a', '#41ab5d', '#2b8cbe', '#3f6fb5', '#5e4fa2', '#6a3d9a', '#54278f'];
    for (var i = 0; i < 14; i++) s += '<rect x="' + (20 + i * 35) + '" y="30" width="35" height="34" fill="' + cols[i] + '" opacity=".85"/>' + T(37 + i * 35, 82, i, CSS.fg, 11);
    var x = 20 + p * 35; s += '<path d="M' + x + ' 26 l-7 -12 h14 z" fill="' + CSS.fg + '"/>' + T(x, 10, it[0], CSS.fg, 11.5, 'middle', true);
    s += T(20, 102, 'ácido', '#d7301f', 12, 'start', true) + T(265, 102, 'neutro', '#4daf4a', 12, 'middle', true) + T(510, 102, 'básico', '#54278f', 12, 'end', true);
    $(root, '[data-svg]').innerHTML = svgw(530, 110, s);
    $(root, '[data-out]').innerHTML = '<b>' + it[0] + '</b>: pH ≈ ' + E(p, 1) + ' · ' + (p < 7 ? 'ácido' : (p > 7 ? 'básico' : 'neutro')) + ' (' + it[2] + ').<br>Cada unidad de pH supone 10 veces más o menos iones H⁺: pH 3 es diez veces más ácido que pH 4.'; });
};
/* · movimiento circular uniforme */
S.mcu = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('r', 'radio (m)', 0.1, 20, 0.1, 2) + slider('n', 'vueltas por minuto (rpm)', 1, 120, 1, 30) + '</div><div data-svg></div><div class="out" data-out></div>';
  var t0 = 0, raf = null;
  function calc() { var r = V(root, 'r'), n = V(root, 'n'); O(root, 'r', fr(r)); O(root, 'n', n);
    var w = 2 * Math.PI * n / 60, T_ = 60 / n, v = w * r, ac = v * v / r;
    $(root, '[data-out]').innerHTML = 'Periodo T = 60/' + n + ' = <b>' + E(T_, 2) + ' s</b> · frecuencia f = <b>' + E(n / 60, 2) + ' Hz</b><br>Velocidad angular ω = 2π·f = <b>' + E(w, 2) + ' rad/s</b><br>Velocidad lineal v = ω·r = <b>' + E(v, 2) + ' m/s</b> (' + E(v * 3.6, 1) + ' km/h)<br>Aceleración centrípeta a = v²/r = <b>' + E(ac, 2) + ' m/s²</b>' + (ac > 9.8 ? ' (más que g)' : '');
    return { w: w };
  }
  function draw(ts) { if (!root.isConnected) return; var st = calc(), a = st.w * ts / 1000 * 0.25, cx = 120, cy = 100, R = 70, x = cx + R * Math.cos(a), y = cy - R * Math.sin(a);
    var s = '<circle cx="' + cx + '" cy="' + cy + '" r="' + R + '" fill="none" stroke="' + CSS.mu + '" stroke-dasharray="4 4"/><line x1="' + cx + '" y1="' + cy + '" x2="' + x + '" y2="' + y + '" stroke="' + CSS.mu + '"/>';
    s += '<line x1="' + x + '" y1="' + y + '" x2="' + (x - 40 * Math.sin(a)) + '" y2="' + (y - 40 * Math.cos(a)) + '" stroke="' + CSS.c2 + '" stroke-width="3"/>' + '<line x1="' + x + '" y1="' + y + '" x2="' + (x + (cx - x) * .45) + '" y2="' + (y + (cy - y) * .45) + '" stroke="' + CSS.c4 + '" stroke-width="3"/>';
    s += '<circle cx="' + x + '" cy="' + y + '" r="8" fill="' + CSS.ac + '"/>' + T(250, 70, 'v (tangente)', CSS.c2, 12, 'start', true) + T(250, 92, 'a centrípeta (al centro)', CSS.c4, 12, 'start', true) + T(250, 130, 'animación ralentizada', CSS.mu, 11, 'start');
    $(root, '[data-svg]').innerHTML = svgw(440, 200, s); raf = requestAnimationFrame(draw); }
  $$(root, 'input').forEach(function (i) { i.addEventListener('input', calc); });
  if (typeof requestAnimationFrame === 'function') raf = requestAnimationFrame(draw); else calc();
};
/* · flotación (Arquímedes) */
S.flota = function (root) {
  var F = [['Agua dulce', 1000], ['Agua de mar (Mediterráneo)', 1027], ['Mar Menor (más salado)', 1033], ['Aceite', 920]];
  var O_ = [['Corcho', 240], ['Madera de pino', 520], ['Hielo', 917], ['Persona con aire en los pulmones', 985], ['Huevo fresco', 1030], ['Plástico PVC', 1380], ['Aluminio', 2700], ['Hierro', 7870]];
  root.innerHTML += '<div class="ctl">' + sel('f', 'Líquido', F.map(function (x) { return x[0] + ' (' + x[1] + ' kg/m³)'; })) + sel('o', 'Objeto', O_.map(function (x) { return x[0] + ' (' + x[1] + ' kg/m³)'; })) + slider('v', 'volumen del objeto (L)', 1, 50, 1, 10) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var f = F[SV(root, 'f')], o = O_[SV(root, 'o')], Vl = V(root, 'v'); O(root, 'v', Vl);
    var Vm = Vl / 1000, P = o[1] * Vm * 9.8, Emax = f[1] * Vm * 9.8, fl = o[1] < f[1], frac = fl ? o[1] / f[1] : 1;
    var s = '<rect x="30" y="70" width="300" height="110" fill="' + CSS.c2 + '" fill-opacity=".18" stroke="' + CSS.c2 + '"/>', h = 50, top = fl ? 70 - h * (1 - frac) : 180 - h;
    s += '<rect x="155" y="' + top + '" width="50" height="' + h + '" fill="' + CSS.c4 + '" fill-opacity=".55" stroke="' + CSS.c4 + '"/>';
    s += '<line x1="180" y1="' + (top + h / 2) + '" x2="180" y2="' + (top + h / 2 + 30 * Math.min(P / Emax, 3)) + '" stroke="' + CSS.c4 + '" stroke-width="3"/>' + T(215, top + h / 2 + 30, 'peso', CSS.c4, 11, 'start', true);
    s += '<line x1="170" y1="' + (top + h / 2) + '" x2="170" y2="' + (top + h / 2 - 30 * (fl ? P / Emax : 1)) + '" stroke="' + CSS.c6 + '" stroke-width="3"/>' + T(130, top + h / 2 - 20, 'empuje', CSS.c6, 11, 'end', true);
    $(root, '[data-svg]').innerHTML = svgw(360, 190, s);
    $(root, '[data-out]').innerHTML = 'Peso = d<sub>obj</sub>·V·g = <b>' + E(P, 1) + ' N</b> · empuje máximo (todo sumergido) = d<sub>líq</sub>·V·g = <b>' + E(Emax, 1) + ' N</b><br>' +
      (fl ? '<b>Flota</b>: se hunde hasta que el empuje iguala al peso, con un <b>' + E(100 * frac, 0) + ' %</b> de su volumen sumergido.' : '<b>Se hunde</b>: su densidad es mayor que la del líquido; dentro del líquido «pesa» ' + E(P - Emax, 1) + ' N (peso aparente).') +
      '<br><span class="muted">Por eso en el Mar Menor, más salado y denso, se flota con más facilidad.</span>'; });
};

})();
