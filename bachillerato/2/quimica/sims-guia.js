/* Simuladores propios de Química (2º Bachillerato). Se registran en window.AE_SIMS
   y usan los ayudantes de comun/sims.js (window.AE_SIMS_H). */
(function () {
'use strict';
var H = window.AE_SIMS_H, S = window.AE_SIMS; if (!H || !S) return;
var N = H.N, $ = H.$, $$ = H.$$, slider = H.slider, V = H.V, O = H.O, Plot = H.Plot, CSS = H.CSS;
var F = 96485, R = 8.314;
function sup(s) { return String(s).replace(/\d/g, function (c) { return '⁰¹²³⁴⁵⁶⁷⁸⁹'[c]; }).replace('-', '⁻').replace('+', '⁺'); }
function sub(s) { return String(s).replace(/\d/g, function (c) { return '₀₁₂₃₄₅₆₇₈₉'[c]; }); }
function sci(v, d) { if (v === 0 || !isFinite(v)) return N(v, d); var e = Math.floor(Math.log10(Math.abs(v))); if (e >= -2 && e <= 4) return N(v, d === undefined ? 3 : d); return N(v / Math.pow(10, e), 3) + '·10' + sup(e); }
function wire(root, calc) { $$(root, 'input,select').forEach(function (i) { i.addEventListener('input', calc); }); calc(); }
function svgw(w, h, s, lab) { return '<svg viewBox="0 0 ' + w + ' ' + h + '" role="img" aria-label="' + lab + '">' + s + '</svg>'; }
function tx(x, y, t, c, sz, a, b) { return '<text x="' + x + '" y="' + y + '" fill="' + (c || CSS.fg) + '" font-size="' + (sz || 14) + '" text-anchor="' + (a || 'middle') + '"' + (b ? ' font-weight="700"' : '') + '>' + t + '</text>'; }
function sel(k, lab, opts, v) { return '<label>' + lab + ' <select data-k="' + k + '">' + opts.map(function (o, i) { return '<option value="' + i + '"' + (i === (v || 0) ? ' selected' : '') + '>' + o + '</option>'; }).join('') + '</select></label>'; }
function SV(root, k) { return +$(root, '[data-k="' + k + '"]').value; }
var SYM = ['', 'H', 'He', 'Li', 'Be', 'B', 'C', 'N', 'O', 'F', 'Ne', 'Na', 'Mg', 'Al', 'Si', 'P', 'S', 'Cl', 'Ar', 'K', 'Ca', 'Sc', 'Ti', 'V', 'Cr', 'Mn', 'Fe', 'Co', 'Ni', 'Cu', 'Zn', 'Ga', 'Ge', 'As', 'Se', 'Br', 'Kr'];

/* 1 · configuración electrónica */
S.aufbau = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('z', 'Z (número atómico)', 1, 36, 1, 26) + slider('q', 'carga del catión', 0, 3, 1, 0) + '</div><div data-svg></div><div class="out" data-out></div>';
  var ORD = [['1s', 2], ['2s', 2], ['2p', 6], ['3s', 2], ['3p', 6], ['4s', 2], ['3d', 10], ['4p', 6]];
  wire(root, function () { var Z = V(root, 'z'), q = Math.min(V(root, 'q'), Z - 1); O(root, 'z', Z + ' (' + SYM[Z] + ')'); O(root, 'q', q);
    var occ = {}, e = Z; ORD.forEach(function (o) { var n = Math.min(o[1], e); occ[o[0]] = n; e -= n; });
    var exc = ''; if (Z === 24 || Z === 29) { occ['4s'] = 1; occ['3d'] += 1; exc = 'Excepción: un electrón pasa de 4s a 3d para tener la subcapa d semillena o llena, que es más estable.'; }
    var r = q; ['4p', '4s', '3d', '3p', '3s', '2p', '2s', '1s'].forEach(function (k) { var t = Math.min(occ[k], r); occ[k] -= t; r -= t; });
    var s = '', cfg = [], unp = 0;
    ORD.forEach(function (o, i) { var n = occ[o[0]], boxes = o[1] / 2, x0 = 20 + (i % 4) * 100 + (o[1] === 10 ? -10 : 0), y0 = 30 + Math.floor(i / 4) * 80;
      if (n) cfg.push(o[0] + sup(n));
      s += tx(x0, y0 - 6, o[0], CSS.mu, 13, 'start', true);
      for (var b = 0; b < boxes; b++) { var bx = x0 + b * 18, up = n > b ? 1 : 0, dn = n > boxes + b ? 1 : 0; if (up && !dn) unp++;
        s += '<rect x="' + bx + '" y="' + y0 + '" width="17" height="24" fill="none" stroke="' + CSS.fg + '"/>' + (up ? tx(bx + 5, y0 + 18, '↑', up && !dn ? CSS.c4 : CSS.ac, 14, 'middle', true) : '') + (dn ? tx(bx + 12, y0 + 18, '↓', CSS.ac, 14, 'middle', true) : ''); } });
    $(root, '[data-svg]').innerHTML = svgw(430, 190, s, 'Diagrama de orbitales');
    $(root, '[data-out]').innerHTML = '<b>' + SYM[Z] + (q ? sup(q) + '⁺' : '') + '</b> (' + (Z - q) + ' electrones): <b>' + cfg.join(' ') + '</b><br>Electrones desapareados: <b>' + unp + '</b> (en rojo) · ' + (unp ? 'paramagnético' : 'diamagnético') + (exc ? '<br>' + exc : '') + (q && Z > 20 ? '<br>En los cationes de transición se quitan antes los 4s que los 3d.' : ''); });
};

/* 2 · propiedades periódicas */
S.periodica = function (root) {
  var EI = [0, 13.60, 24.59, 5.39, 9.32, 8.30, 11.26, 14.53, 13.62, 17.42, 21.56, 5.14, 7.65, 5.99, 8.15, 10.49, 10.36, 12.97, 15.76, 4.34, 6.11, 6.56, 6.83, 6.75, 6.77, 7.43, 7.90, 7.88, 7.64, 7.73, 9.39, 6.00, 7.90, 9.79, 9.75, 11.81, 14.00];
  var EN = [0, 2.20, 0, .98, 1.57, 2.04, 2.55, 3.04, 3.44, 3.98, 0, .93, 1.31, 1.61, 1.90, 2.19, 2.58, 3.16, 0, .82, 1.00, 1.36, 1.54, 1.63, 1.66, 1.55, 1.83, 1.88, 1.91, 1.90, 1.65, 1.81, 2.01, 2.18, 2.55, 2.96, 3.00];
  var RA = [0, 31, 28, 128, 96, 84, 76, 71, 66, 57, 58, 166, 141, 121, 111, 107, 105, 102, 106, 203, 176, 170, 160, 153, 139, 139, 132, 126, 124, 132, 122, 122, 120, 119, 120, 120, 116];
  var P = [['Energía de ionización (eV)', EI, 26], ['Electronegatividad (Pauling)', EN, 4.2], ['Radio covalente (pm)', RA, 220]];
  root.innerHTML += '<div class="ctl">' + sel('p', 'Propiedad', P.map(function (p) { return p[0]; })) + slider('z', 'elemento Z', 1, 36, 1, 11) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var p = P[SV(root, 'p')], Z = V(root, 'z'), d = p[1]; O(root, 'z', Z + ' (' + SYM[Z] + ')');
    var s = '', w = 11, x0 = 18;
    for (var z = 1; z <= 36; z++) { var h = d[z] / p[2] * 170, c = z === Z ? CSS.c4 : ([2, 10, 18, 36].indexOf(z) >= 0 ? CSS.c6 : (z >= 21 && z <= 30 ? CSS.c3 : CSS.ac));
      s += '<rect x="' + (x0 + (z - 1) * w) + '" y="' + (190 - h) + '" width="' + (w - 2) + '" height="' + h + '" fill="' + c + '" fill-opacity="' + (z === Z ? 1 : .6) + '"/>';
      if ([2, 10, 18, 36].indexOf(z) >= 0) s += tx(x0 + (z - 1) * w + 4, 206, SYM[z], CSS.mu, 10); }
    s += '<line x1="15" y1="190" x2="420" y2="190" stroke="' + CSS.mu + '"/>' + tx(x0 + (Z - 1) * w + 4, 186 - d[Z] / p[2] * 170, SYM[Z], CSS.c4, 13, 'middle', true);
    $(root, '[data-svg]').innerHTML = svgw(430, 215, s, p[0] + ' de los elementos 1 a 36');
    var per = Z <= 2 ? 1 : Z <= 10 ? 2 : Z <= 18 ? 3 : 4;
    $(root, '[data-out]').innerHTML = '<b>' + SYM[Z] + '</b> (periodo ' + per + '): ' + p[0].split(' (')[0].toLowerCase() + ' = <b>' + (d[Z] ? N(d[Z], 2) : 'no se define (gas noble)') + '</b><br><span class="muted">Verde: gases nobles. Morado: metales de transición. Mira los saltos al empezar cada periodo.</span>'; });
};

/* 3 · TRPECV */
S.vsepr = function (root) {
  var M = [['BeCl₂', 2, 0, 'lineal', 'lineal', '180°', 'sp', 'apolar'], ['CO₂', 2, 0, 'lineal', 'lineal', '180°', 'sp', 'apolar'], ['HCN', 2, 0, 'lineal', 'lineal', '180°', 'sp', 'polar'],
    ['BF₃', 3, 0, 'trigonal plana', 'trigonal plana', '120°', 'sp²', 'apolar'], ['SO₂', 2, 1, 'trigonal plana', 'angular', '≈ 119°', 'sp²', 'polar'],
    ['CH₄', 4, 0, 'tetraédrica', 'tetraédrica', '109,5°', 'sp³', 'apolar'], ['CHCl₃', 4, 0, 'tetraédrica', 'tetraédrica', '≈ 109,5°', 'sp³', 'polar'], ['NH₃', 3, 1, 'tetraédrica', 'piramidal', '107°', 'sp³', 'polar'], ['H₂O', 2, 2, 'tetraédrica', 'angular', '104,5°', 'sp³', 'polar'],
    ['PCl₅', 5, 0, 'bipirámide trigonal', 'bipirámide trigonal', '90° y 120°', 'sp³d', 'apolar'], ['SF₆', 6, 0, 'octaédrica', 'octaédrica', '90°', 'sp³d²', 'apolar']];
  root.innerHTML += '<div class="ctl">' + sel('m', 'Molécula', M.map(function (m) { return m[0]; }), 7) + '</div><div data-svg></div><div class="out" data-out></div>';
  var ANG = { 2: [180, 0], 3: [90, 210, 330], 4: [90, 200, 340, 270], 5: [90, 270, 0, 135, 225], 6: [90, 270, 0, 180, 45, 225] };
  wire(root, function () { var m = M[SV(root, 'm')], tot = m[1] + m[2], a = ANG[tot === 4 ? 4 : tot] || ANG[2], s = '';
    if (tot === 2) a = [180, 0];
    a.forEach(function (g, i) { var r = g * Math.PI / 180, x = 210 + 85 * Math.cos(r), y = 115 - 85 * Math.sin(r), lone = i >= m[1];
      if (lone) s += '<ellipse cx="' + (210 + 50 * Math.cos(r)) + '" cy="' + (115 - 50 * Math.sin(r)) + '" rx="18" ry="11" transform="rotate(' + (-g) + ' ' + (210 + 50 * Math.cos(r)) + ' ' + (115 - 50 * Math.sin(r)) + ')" fill="' + CSS.c3 + '" fill-opacity=".45"/>' + tx(210 + 50 * Math.cos(r), 120 - 50 * Math.sin(r), '··', CSS.fg, 16, 'middle', true);
      else s += '<line x1="210" y1="115" x2="' + x + '" y2="' + y + '" stroke="' + CSS.fg + '" stroke-width="4"' + (tot >= 4 && i >= 2 ? ' stroke-dasharray="6 4"' : '') + '/><circle cx="' + x + '" cy="' + y + '" r="16" fill="' + CSS.ac + '" fill-opacity=".55"/>'; });
    s += '<circle cx="210" cy="115" r="20" fill="' + CSS.c4 + '" fill-opacity=".7"/>';
    $(root, '[data-svg]').innerHTML = svgw(420, 230, s, 'Esquema de la molécula ' + m[0]);
    $(root, '[data-out]').innerHTML = '<b>' + m[0] + '</b>: ' + m[1] + ' pares enlazantes (o grupos) y ' + m[2] + ' solitarios alrededor del átomo central<br>Geometría electrónica: ' + m[3] + ' · <b>geometría molecular: ' + m[4] + '</b> · ángulo ' + m[5] + '<br>Hibridación ' + m[6] + ' · molécula <b>' + m[7] + '</b>' + (m[2] ? '<br><span class="muted">Los pares solitarios (en morado) ocupan más sitio y cierran el ángulo.</span>' : ''); });
};

/* 4 · combustibles y ley de Hess */
S.hess = function (root) {
  var C = [['Metano CH₄', 1, 4, 0, -74.8, 16.04], ['Etano C₂H₆', 2, 6, 0, -84.7, 30.07], ['Propano C₃H₈', 3, 8, 0, -103.8, 44.10], ['Butano C₄H₁₀', 4, 10, 0, -125.6, 58.12], ['Etanol C₂H₅OH (l)', 2, 6, 1, -277.7, 46.07], ['Hidrógeno H₂', 0, 2, 0, 0, 2.016]];
  root.innerHTML += '<div class="ctl">' + sel('c', 'Combustible', C.map(function (c) { return c[0]; }), 3) + slider('m', 'masa (kg)', .1, 15, .1, 12.5) + '</div><div data-svg></div><div class="out" data-out></div>';
  function dh(c) { return c[1] * -393.5 + c[2] / 2 * -285.8 - c[4]; }
  wire(root, function () { var k = SV(root, 'c'), c = C[k], m = V(root, 'm'); O(root, 'm', N(m, 1));
    var o2 = c[1] + c[2] / 4 - c[3] / 2, h = dh(c), n = m * 1000 / c[5], s = '';
    C.forEach(function (x, i) { var q = -dh(x) / x[5], w = q / 150 * 230; s += tx(10, 28 + i * 30, x[0].split(' ')[0], i === k ? CSS.c4 : CSS.fg, 13, 'start', i === k) + '<rect x="100" y="' + (16 + i * 30) + '" width="' + w + '" height="18" fill="' + (i === k ? CSS.c4 : CSS.ac) + '" fill-opacity=".7"/>' + tx(106 + w, 30 + i * 30, N(q, 1) + ' kJ/g', CSS.mu, 12, 'start'); });
    $(root, '[data-svg]').innerHTML = svgw(430, 200, s, 'Energía por gramo de varios combustibles');
    $(root, '[data-out]').innerHTML = (c[1] ? sub(c[0].split(' ')[1]) : 'H₂') + ' + ' + N(o2, 2) + ' O₂ → ' + (c[1] ? c[1] + ' CO₂ + ' : '') + c[2] / 2 + ' H₂O(l)<br>ΔH°c = ' + (c[1] ? c[1] + '(−393,5) + ' : '') + c[2] / 2 + '(−285,8) − (' + N(c[4], 1) + ') = <b>' + N(h, 1) + ' kJ/mol</b><br>' + N(m, 1) + ' kg = ' + N(n, 1) + ' mol → se desprenden <b>' + sci(-h * n) + ' kJ</b>'; });
};

/* 5 · energía libre */
S.gibbs = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('h', 'ΔH (kJ)', -200, 200, 1, 178) + slider('s', 'ΔS (J/K)', -300, 300, 1, 161) + slider('t', 'T (K)', 0, 2000, 10, 298) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var dH = V(root, 'h'), dS = V(root, 's') / 1000, T = V(root, 't'), G = dH - T * dS; O(root, 'h', dH); O(root, 's', V(root, 's')); O(root, 't', T);
    var P = Plot(430, 220, [0, 2000], [-400, 400], 30).axes(); P.rect(0, -400, 2000, 400, CSS.c6, .08);
    P.fn(function (x) { return dH - x * dS; }, CSS.ac, 3).dot(T, Math.max(-400, Math.min(400, G)), G < 0 ? CSS.c6 : CSS.c4).text(1950, -360, 'espontánea', CSS.c6, 'end');
    var Te = dS !== 0 ? dH / dS : NaN; if (Te > 0 && Te < 2000) P.seg(Te, -400, Te, 400, CSS.c3, 1.5, true);
    $(root, '[data-svg]').innerHTML = P.svg('ΔG frente a la temperatura');
    var tipo = dH < 0 && dS > 0 ? 'siempre espontánea' : dH > 0 && dS < 0 ? 'nunca espontánea' : dH < 0 ? 'espontánea por debajo de T = ΔH/ΔS' : 'espontánea por encima de T = ΔH/ΔS';
    $(root, '[data-out]').innerHTML = 'ΔG = ΔH − TΔS = ' + N(dH, 0) + ' − ' + T + '·(' + N(dS, 3) + ') = <b>' + N(G, 1) + ' kJ</b> → ' + (G < 0 ? '<b>espontánea</b>' : 'no espontánea') + '<br>' + tipo + (Te > 0 && isFinite(Te) ? ' · T = <b>' + N(Te, 0) + ' K</b>' : ''); });
};

/* 6 · cinética */
S.cinetica = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('o', 'Orden', ['0', '1', '2'], 1) + slider('k', 'k', .01, .5, .01, .1) + slider('a', '[A]₀ (mol/L)', .1, 2, .1, 1) + '</div><div data-svg></div><div class="out" data-out></div>';
  var U = ['mol·L⁻¹·s⁻¹', 's⁻¹', 'L·mol⁻¹·s⁻¹'];
  wire(root, function () { var n = SV(root, 'o'), k = V(root, 'k'), a = V(root, 'a'); O(root, 'k', N(k, 2)); O(root, 'a', N(a, 1));
    var f = [function (t) { return Math.max(0, a - k * t); }, function (t) { return a * Math.exp(-k * t); }, function (t) { return a / (1 + a * k * t); }][n];
    var th = [a / (2 * k), Math.LN2 / k, 1 / (k * a)][n], tm = Math.min(200, Math.max(10, 4 * th));
    var P = Plot(430, 220, [0, tm], [0, 2.1], 30).axes(); P.fn(f, CSS.ac, 3).seg(th, 0, th, a / 2, CSS.c3, 1.5, true).dot(th, a / 2, CSS.c4);
    $(root, '[data-svg]').innerHTML = P.svg('Concentración de A frente al tiempo');
    $(root, '[data-out]').innerHTML = 'v = k[A]' + (n === 1 ? '' : sup(n)) + ' · k en <b>' + U[n] + '</b><br>Velocidad inicial: <b>' + sci(k * Math.pow(a, n)) + ' mol·L⁻¹·s⁻¹</b><br>Semivida: <b>' + N(th, 2) + ' s</b>' + (n === 1 ? ' (no depende de [A]₀)' : ' (depende de [A]₀)'); });
};

/* 7 · equilibrio A ⇌ 2B */
S.equilibrio = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('k', 'log Kc', -4, 2, .1, -2.3) + slider('n', 'moles iniciales de A', .1, 2, .1, .1) + slider('v', 'volumen (L)', .25, 4, .25, 1) + '</div><div data-svg></div><div class="out" data-out></div>';
  function sol(K, c) { return (-K + Math.sqrt(K * K + 16 * K * c)) / 8; }
  wire(root, function () { var K = Math.pow(10, V(root, 'k')), n = V(root, 'n'), Vl = V(root, 'v'), c = n / Vl, x = sol(K, c); O(root, 'k', N(V(root, 'k'), 1) + ' (Kc = ' + sci(K) + ')'); O(root, 'n', N(n, 1)); O(root, 'v', N(Vl, 2));
    var a = x / c, a2 = sol(K, n / (Vl / 2)) / (n / (Vl / 2)), mx = Math.max(c, 2 * x), s = '';
    [['A', c - x, CSS.c4], ['B', 2 * x, CSS.ac]].forEach(function (b, i) { var h = b[1] / mx * 150; s += '<rect x="' + (100 + i * 140) + '" y="' + (170 - h) + '" width="80" height="' + h + '" fill="' + b[2] + '" fill-opacity=".7"/>' + tx(140 + i * 140, 190, '[' + b[0] + '] = ' + sci(b[1]), b[2], 13, 'middle', true); });
    $(root, '[data-svg]').innerHTML = svgw(430, 200, s, 'Concentraciones en el equilibrio');
    $(root, '[data-out]').innerHTML = 'Kc = [B]²/[A] = 4x²/(c − x), c = ' + sci(c) + ' M → x = ' + sci(x) + ' M<br>Grado de disociación <b>α = ' + N(100 * a, 1) + ' %</b><br>Si el volumen se reduce a la mitad, α baja a ' + N(100 * a2, 1) + ' %: aumenta la presión y se favorece el lado con menos moles de gas.'; });
};

/* 8 · precipitación */
S.solubilidad = function (root) {
  var L = [['AgCl', 1.8e-10, 1, 1, 'Ag⁺', 'Cl⁻'], ['BaSO₄', 1.1e-10, 1, 1, 'Ba²⁺', 'SO₄²⁻'], ['CaF₂', 3.9e-11, 1, 2, 'Ca²⁺', 'F⁻'], ['PbI₂', 7.1e-9, 1, 2, 'Pb²⁺', 'I⁻'], ['Ag₂CrO₄', 1.1e-12, 2, 1, 'Ag⁺', 'CrO₄²⁻']];
  root.innerHTML += '<div class="ctl">' + sel('s', 'Sal', L.map(function (l) { return l[0]; }), 3) + slider('c1', 'log [catión] antes de mezclar', -6, -1, .1, -2.4) + slider('c2', 'log [anión] antes de mezclar', -6, -1, .1, -2.1) + '</div><p class="muted">Se mezclan volúmenes iguales: cada concentración se reduce a la mitad.</p><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var l = L[SV(root, 's')], A = Math.pow(10, V(root, 'c1')) / 2, B = Math.pow(10, V(root, 'c2')) / 2; O(root, 'c1', N(V(root, 'c1'), 1)); O(root, 'c2', N(V(root, 'c2'), 1));
    var Q = Math.pow(A, l[2]) * Math.pow(B, l[3]), s0 = Math.pow(l[1] / (Math.pow(l[2], l[2]) * Math.pow(l[3], l[3])), 1 / (l[2] + l[3])), pr = Q > l[1];
    var sc = '<rect x="140" y="20" width="140" height="150" rx="14" fill="' + CSS.ac + '" fill-opacity=".12" stroke="' + CSS.mu + '"/>';
    if (pr) for (var i = 0; i < 40; i++) sc += '<circle cx="' + (150 + (i * 37) % 120) + '" cy="' + (150 + (i * 13) % 16) + '" r="4" fill="' + (l[0] === 'PbI₂' ? '#eab308' : l[0] === 'Ag₂CrO₄' ? '#b91c1c' : CSS.fg) + '"/>';
    sc += tx(210, 195, pr ? 'precipita' : 'no precipita', pr ? CSS.c4 : CSS.c6, 15, 'middle', true);
    $(root, '[data-svg]').innerHTML = svgw(420, 205, sc, 'Vaso de precipitados');
    $(root, '[data-out]').innerHTML = 'Ks(' + l[0] + ') = ' + sci(l[1]) + ' · solubilidad en agua pura s = <b>' + sci(s0) + ' M</b><br>Tras mezclar: [' + l[4] + '] = ' + sci(A) + ', [' + l[5] + '] = ' + sci(B) + '<br>Q = ' + (l[2] > 1 ? '[' + l[4] + ']' + sup(l[2]) : '[' + l[4] + ']') + (l[3] > 1 ? '[' + l[5] + ']' + sup(l[3]) : '[' + l[5] + ']') + ' = <b>' + sci(Q) + '</b> ' + (pr ? '&gt;' : '&lt;') + ' Ks'; });
};

/* 9 · pH */
S.ph = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('t', 'Sustancia', ['Ácido fuerte', 'Ácido débil', 'Base fuerte', 'Base débil'], 1) + slider('c', 'log c', -4, 0, .1, -1) + slider('p', 'pKa o pKb (débiles)', 2, 10, .05, 3.75) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var t = SV(root, 't'), c = Math.pow(10, V(root, 'c')), pk = V(root, 'p'), K = Math.pow(10, -pk); O(root, 'c', N(V(root, 'c'), 1) + ' (c = ' + sci(c) + ' M)'); O(root, 'p', N(pk, 2));
    var x = t % 2 === 0 ? c : (-K + Math.sqrt(K * K + 4 * K * c)) / 2, base = t >= 2, pH = base ? 14 + Math.log10(x) : -Math.log10(x), al = x / c;
    var s = ''; for (var k = 0; k < 14; k++) { var hue = k < 3 ? 0 : k < 6 ? 30 : k < 8 ? 120 : k < 11 ? 220 : 270; s += '<rect x="' + (15 + k * 28.5) + '" y="30" width="28" height="30" fill="hsl(' + hue + ',70%,55%)"/>' + tx(29 + k * 28.5, 78, k, CSS.mu, 11); }
    var px = 15 + pH / 14 * 399; s += '<path d="M' + px + ' 26 l-8 -14 h16 z" fill="' + CSS.fg + '"/>' + tx(px, 10, 'pH ' + N(pH, 2), CSS.fg, 13, 'middle', true);
    s += '<rect x="15" y="100" width="' + 399 * (1 - al) + '" height="22" fill="' + CSS.mu + '" fill-opacity=".4"/><rect x="' + (15 + 399 * (1 - al)) + '" y="100" width="' + 399 * al + '" height="22" fill="' + CSS.c4 + '" fill-opacity=".7"/>' + tx(20, 140, 'sin disociar', CSS.mu, 12, 'start') + tx(414, 140, 'disociado ' + N(100 * al, 1) + ' %', CSS.c4, 12, 'end', true);
    $(root, '[data-svg]').innerHTML = svgw(430, 150, s, 'Escala de pH y fracción disociada');
    $(root, '[data-out]').innerHTML = (t % 2 ? (base ? 'Kb' : 'Ka') + ' = ' + sci(K) + ' → x²/(c − x) = K → ' : 'Disociación total → ') + '[' + (base ? 'OH⁻' : 'H₃O⁺') + '] = <b>' + sci(x) + ' M</b><br><b>pH = ' + N(pH, 2) + '</b>' + (base ? ' (pOH = ' + N(14 - pH, 2) + ')' : '') + (t % 2 ? ' · α = ' + N(100 * al, 2) + ' %' + (c / K > 400 ? ' (la aproximación √(Kc) vale)' : ' (no aproximes)') : ''); });
};

/* 10 · valoración con permanganato */
S.valoredox = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('f', '[Fe²⁺] de la muestra (M)', .02, .2, .005, .075) + slider('m', '[MnO₄⁻] en la bureta (M)', .01, .05, .005, .02) + slider('v', 'volumen añadido (mL)', 0, 40, .5, 10) + '</div><p class="muted">Muestra: 20 mL de Fe²⁺ en medio ácido.</p><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var cf = V(root, 'f'), cm = V(root, 'm'), v = V(root, 'v'); O(root, 'f', N(cf, 3)); O(root, 'm', N(cm, 3)); O(root, 'v', N(v, 1));
    var ve = cf * 20 / (5 * cm), exc = v > ve, op = exc ? Math.min(.85, .25 + (v - ve) * .15) : 0;
    var s = '<rect x="200" y="10" width="14" height="110" fill="' + CSS.ln + '" stroke="' + CSS.mu + '"/><rect x="200" y="' + (10 + 110 * Math.min(1, v / 40)) + '" width="14" height="' + (110 * (1 - Math.min(1, v / 40))) + '" fill="#a21caf" fill-opacity=".7"/>';
    s += '<path d="M160 140 h94 l30 70 h-154 z" fill="' + (exc ? '#d946ef' : '#fef9c3') + '" fill-opacity="' + (exc ? op : .7) + '" stroke="' + CSS.fg + '" stroke-width="2"/>';
    s += tx(207, 232, exc ? 'rosa: exceso de MnO₄⁻' : 'incoloro/amarillento', exc ? '#a21caf' : CSS.mu, 13, 'middle', true);
    $(root, '[data-svg]').innerHTML = svgw(420, 240, s, 'Bureta con permanganato y matraz con la muestra');
    $(root, '[data-out]').innerHTML = 'MnO₄⁻ + 5Fe²⁺ + 8H⁺ → Mn²⁺ + 5Fe³⁺ + 4H₂O<br>Equivalencia: n(MnO₄⁻) = n(Fe²⁺)/5 → V = <b>' + N(ve, 2) + ' mL</b><br>' + (exc ? 'Ya has pasado la equivalencia: el primer exceso colorea la disolución.' : 'Quedan ' + N(ve - v, 2) + ' mL hasta el viraje.'); });
};

/* 11 · pilas */
S.pila = function (root) {
  var E = [['Mg²⁺/Mg', -2.37, 2, 'Mg'], ['Al³⁺/Al', -1.66, 3, 'Al'], ['Zn²⁺/Zn', -.76, 2, 'Zn'], ['Fe²⁺/Fe', -.44, 2, 'Fe'], ['Pb²⁺/Pb', -.13, 2, 'Pb'], ['H⁺/H₂', 0, 1, 'Pt, H₂'], ['Cu²⁺/Cu', .34, 2, 'Cu'], ['Ag⁺/Ag', .80, 1, 'Ag']];
  root.innerHTML += '<div class="ctl">' + sel('a', 'Electrodo 1', E.map(function (e) { return e[0] + ' (' + N(e[1], 2) + ' V)'; }), 2) + sel('b', 'Electrodo 2', E.map(function (e) { return e[0] + ' (' + N(e[1], 2) + ' V)'; }), 6) + '</div><div data-svg></div><div class="out" data-out></div>';
  function gcd(a, b) { return b ? gcd(b, a % b) : a; }
  wire(root, function () { var a = E[SV(root, 'a')], b = E[SV(root, 'b')];
    if (a === b) { $(root, '[data-svg]').innerHTML = ''; $(root, '[data-out]').innerHTML = 'Elige dos electrodos distintos.'; return; }
    var an = a[1] < b[1] ? a : b, ca = a[1] < b[1] ? b : a, e0 = ca[1] - an[1], n = an[2] * ca[2] / gcd(an[2], ca[2]), G = -n * F * e0 / 1000;
    var ion = function (e) { return e[0].split('/')[0]; };
    var s = '<rect x="30" y="80" width="140" height="100" fill="' + CSS.c4 + '" fill-opacity=".12" stroke="' + CSS.fg + '"/><rect x="250" y="80" width="140" height="100" fill="' + CSS.ac + '" fill-opacity=".12" stroke="' + CSS.fg + '"/>';
    s += '<rect x="90" y="50" width="20" height="110" fill="' + CSS.mu + '"/><rect x="310" y="50" width="20" height="110" fill="' + CSS.c3 + '"/><path d="M150 100 v-40 h120 v40" fill="none" stroke="' + CSS.c6 + '" stroke-width="9" opacity=".5"/>';
    s += tx(100, 200, 'ánodo (−): ' + an[3], CSS.c4, 13, 'middle', true) + tx(320, 200, 'cátodo (+): ' + ca[3], CSS.ac, 13, 'middle', true) + '<line x1="100" y1="50" x2="100" y2="20"  stroke="' + CSS.fg + '" stroke-width="2"/><line x1="100" y1="20" x2="320" y2="20" stroke="' + CSS.fg + '" stroke-width="2"/><line x1="320" y1="20" x2="320" y2="50" stroke="' + CSS.fg + '" stroke-width="2"/>' + tx(210, 14, 'e⁻ →  ' + N(e0, 2) + ' V', CSS.fg, 13, 'middle', true);
    $(root, '[data-svg]').innerHTML = svgw(420, 215, s, 'Pila galvánica');
    $(root, '[data-out]').innerHTML = 'Notación: <b>' + an[3] + ' | ' + ion(an) + ' ‖ ' + ion(ca) + ' | ' + ca[3] + '</b><br>E° = E°cátodo − E°ánodo = ' + N(ca[1], 2) + ' − (' + N(an[1], 2) + ') = <b>' + N(e0, 2) + ' V</b><br>Electrones intercambiados: n = ' + n + ' · ΔG° = −nFE° = <b>' + N(G, 1) + ' kJ</b>'; });
};

/* 12 · grupos funcionales */
S.organica = function (root) {
  var PF = ['', 'met', 'et', 'prop', 'but', 'pent', 'hex'];
  var G = ['alcano', 'alqueno', 'alcohol', 'aldehído', 'cetona', 'ácido carboxílico', 'amina'];
  root.innerHTML += '<div class="ctl">' + slider('n', 'número de carbonos', 1, 6, 1, 3) + sel('g', 'Grupo funcional', G, 2) + '</div><div data-svg></div><div class="out" data-out></div>';
  function chain(n) { return n <= 2 ? '' : (n === 3 ? 'CH₂–' : '(CH₂)' + sub(n - 2) + '–'); }
  wire(root, function () { var n = V(root, 'n'), g = SV(root, 'g'), p = PF[n]; O(root, 'n', n);
    var ok = !((g === 1 && n < 2) || (g === 4 && n < 3)), name = '', f = '', C = n, Hh = 0, Oo = 0, Nn = 0;
    if (!ok) { $(root, '[data-svg]').innerHTML = ''; $(root, '[data-out]').innerHTML = g === 1 ? 'Un alqueno necesita al menos 2 carbonos.' : 'Una cetona necesita al menos 3 carbonos.'; return; }
    if (g === 0) { name = p + 'ano'; Hh = 2 * n + 2; f = n === 1 ? 'CH₄' : 'CH₃–' + chain(n) + 'CH₃'; }
    if (g === 1) { name = n <= 3 ? p + 'eno' : p + '-1-eno'; Hh = 2 * n; f = 'CH₂=CH' + (n === 2 ? '₂' : n === 3 ? '–CH₃' : '–' + chain(n - 1) + 'CH₃'); }
    if (g === 2) { name = n <= 2 ? p + 'anol' : p + 'an-1-ol'; Hh = 2 * n + 2; Oo = 1; f = n === 1 ? 'CH₃–OH' : 'CH₃–' + chain(n) + 'CH₂OH'; }
    if (g === 3) { name = p + 'anal'; Hh = 2 * n; Oo = 1; f = n === 1 ? 'HCHO' : 'CH₃–' + chain(n) + 'CHO'; }
    if (g === 4) { name = n <= 4 ? p + 'anona' : p + 'an-2-ona'; Hh = 2 * n; Oo = 1; f = 'CH₃–CO–' + (n === 3 ? 'CH₃' : chain(n - 1) + 'CH₃'); }
    if (g === 5) { name = 'ácido ' + p + 'anoico'; Hh = 2 * n; Oo = 2; f = n === 1 ? 'HCOOH' : 'CH₃–' + chain(n) + 'COOH'; }
    if (g === 6) { name = p + 'ilamina'; Hh = 2 * n + 3; Nn = 1; f = n === 1 ? 'CH₃–NH₂' : 'CH₃–' + chain(n) + 'CH₂–NH₂'; }
    f = f.replace('CH₃––', 'CH₃–');
    var M = C * 12.01 + Hh * 1.008 + Oo * 16.00 + Nn * 14.01, s = '';
    for (var i = 0; i < n; i++) { var x = 40 + i * 60, y = 90 + (i % 2 ? -25 : 0); if (i) s += '<line x1="' + (x - 60) + '" y1="' + (90 + ((i - 1) % 2 ? -25 : 0)) + '" x2="' + x + '" y2="' + y + '" stroke="' + CSS.fg + '" stroke-width="3"/>'; if (g === 1 && i === 1) s += '<line x1="' + (x - 56) + '" y1="' + (y + 32) + '" x2="' + (x - 4) + '" y2="' + (y + 7) + '" stroke="' + CSS.fg + '" stroke-width="3"/>'; s += '<circle cx="' + x + '" cy="' + y + '" r="9" fill="' + CSS.mu + '"/>'; }
    var gx = g === 4 ? 100 : 40 + (n - 1) * 60, gy = g === 4 ? 65 : 90 + ((n - 1) % 2 ? -25 : 0);
    if (g >= 2) { var lab = ['', '', 'OH', 'O', 'O', 'COOH', 'NH₂'][g]; s += '<line x1="' + gx + '" y1="' + gy + '" x2="' + gx + '" y2="' + (gy + 55) + '" stroke="' + CSS.c4 + '" stroke-width="3"' + (g === 3 || g === 4 ? '' : '') + '/>' + tx(gx, gy + 75, lab, CSS.c4, 15, 'middle', true); }
    $(root, '[data-svg]').innerHTML = svgw(420, 180, s, 'Esqueleto de la molécula');
    $(root, '[data-out]').innerHTML = 'Nombre: <b>' + name + '</b><br>Semidesarrollada: <b>' + f + '</b><br>Molecular: C' + (C > 1 ? sub(C) : '') + 'H' + sub(Hh) + (Oo ? 'O' + (Oo > 1 ? sub(Oo) : '') : '') + (Nn ? 'N' : '') + ' · M = <b>' + N(M, 2) + ' g/mol</b>'; });
};
})();
