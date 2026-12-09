/* Simuladores propios de Tecnología e Ingeniería II. Se registran en window.AE_SIMS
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

/* 1 · tensión en una barra */
var MAT = [['Acero S275', 210, 275], ['Aluminio 6061-T6', 69, 240], ['Cobre recocido', 115, 70], ['Titanio Ti-6Al-4V', 114, 880]];
S.tension = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('m', 'Material', MAT.map(function (m) { return m[0]; })) + slider('d', 'diámetro d (mm)', 4, 40, 1, 10) + slider('F', 'carga F (kN)', 1, 200, 1, 15) +
    slider('L', 'longitud L (m)', .5, 5, .1, 2) + slider('n', 'coef. de seguridad n', 1, 4, .1, 2) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var m = MAT[SV(root, 'm')], d = V(root, 'd'), F = V(root, 'F'), L = V(root, 'L'), n = V(root, 'n');
    O(root, 'd', d + ' mm'); O(root, 'F', F + ' kN'); O(root, 'L', E(L, 1) + ' m'); O(root, 'n', E(n, 1));
    var A = Math.PI * d * d / 4, s = F * 1000 / A, adm = m[2] / n, eps = s / (m[1] * 1000), dL = eps * L * 1000, w = Math.max(4, d * 2);
    var col = s <= adm ? CSS.c6 : (s <= m[2] ? CSS.c3 : CSS.c4);
    var g = '<rect x="40" y="' + (60 - w / 2) + '" width="' + (300 + Math.min(60, dL * 10)) + '" height="' + w + '" rx="3" fill="' + col + '" fill-opacity=".35" stroke="' + col + '"/>' +
      '<line x1="40" y1="20" x2="40" y2="100" stroke="' + CSS.fg + '" stroke-width="4"/>' + T(380, 64, '→ F', CSS.c4, 14, 'start', 1);
    $(root, '[data-svg]').innerHTML = svgw(440, 110, g);
    $(root, '[data-out]').innerHTML = 'S = π·d²/4 = <b>' + E(A, 1) + ' mm²</b> · σ = F/S = <b>' + E(s, 1) + ' MPa</b><br>σ admisible = ' + m[2] + '/' + E(n, 1) + ' = ' + E(adm, 1) + ' MPa ' + ok(s <= adm) +
      (s > m[2] ? ' <b>¡supera el límite elástico: deformación permanente!</b>' : '') + '<br>ε = σ/E = ' + E(eps * 1000, 3) + '·10⁻³ · ΔL = ε·L = <b>' + E(dL, 2) + ' mm</b>' +
      '<br>Diámetro mínimo con seguridad n: <b>' + E(Math.sqrt(4 * F * 1000 / (Math.PI * adm)), 1) + ' mm</b><br><span class="muted">Valores de E y del límite elástico típicos, orientativos.</span>'; });
};

/* 2 · ensayo de tracción */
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

/* 3 · regla de la palanca */
S.palanca = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('c', 'composición C₀ (% Ni)', 0, 100, 1, 60) + slider('t', 'temperatura (°C)', 1050, 1480, 5, 1250) + '</div><div data-svg></div><div class="out" data-out></div>';
  var TL = function (x) { return 1085 + 3.7 * x + .03 * x * (100 - x); }, TS = function (x) { return 1085 + 3.7 * x - .03 * x * (100 - x); };
  wire(root, function () { var c = V(root, 'c'), t = V(root, 't'); O(root, 'c', c + ' %'); O(root, 't', t + ' °C');
    var P = Plot(440, 270, [0, 100], [1050, 1480], 42).axes();
    P.fn(TL, CSS.c4, 3); P.fn(TS, CSS.ac, 3); var out;
    if (t >= TL(c)) out = 'Fase: <b>todo líquido</b> (por encima del líquidus).';
    else if (t <= TS(c)) out = 'Fase: <b>todo sólido α</b> (por debajo del sólidus).';
    else { var xl = (6.7 - Math.sqrt(6.7 * 6.7 - .12 * (t - 1085))) / .06, xs = (-.7 + Math.sqrt(.49 + .12 * (t - 1085))) / .06, fl = (xs - c) / (xs - xl);
      P.seg(xl, t, xs, t, CSS.c6, 3); P.dot(xl, t, CSS.c4, 5); P.dot(xs, t, CSS.ac, 5);
      out = 'Zona <b>L + α</b>. Líquido con C_L = <b>' + E(xl, 1) + ' % Ni</b>; sólido con C_α = <b>' + E(xs, 1) + ' % Ni</b>.<br>%L = (C_α − C₀)/(C_α − C_L) = <b>' + E(fl * 100, 1) + ' %</b> · %α = <b>' + E(100 - fl * 100, 1) + ' %</b>'; }
    P.dot(c, t, CSS.fg, 6); P.text(4, 1460, 'T (°C)', CSS.mu, 'start'); P.text(96, 1065, '% Ni', CSS.mu, 'end'); P.text(18, 1400, 'líquido', CSS.c4, 'start'); P.text(80, 1150, 'sólido α', CSS.ac, 'middle');
    $(root, '[data-svg]').innerHTML = P.svg('Diagrama Cu-Ni simplificado');
    $(root, '[data-out]').innerHTML = out + '<br><span class="muted">Diagrama simplificado de solubilidad total (curvas aproximadas del sistema Cu-Ni).</span>'; });
};

/* 4 · viga biapoyada */
S.viga = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('L', 'luz L (m)', 2, 10, .5, 6) + slider('P', 'carga puntual P (kN)', 0, 50, 1, 12) + slider('a', 'posición de P (m desde A)', 0, 10, .1, 2) + slider('q', 'carga repartida q (kN/m)', 0, 20, .5, 0) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var L = V(root, 'L'), P = V(root, 'P'), a = Math.min(V(root, 'a'), L), q = V(root, 'q');
    O(root, 'L', E(L, 1) + ' m'); O(root, 'P', P + ' kN'); O(root, 'a', E(a, 1) + ' m'); O(root, 'q', E(q, 1) + ' kN/m');
    var RB = P * a / L + q * L / 2, RA = P + q * L - RB;
    var Vx = function (x) { return RA - q * x - (x > a ? P : 0); }, Mx = function (x) { return RA * x - q * x * x / 2 - (x > a ? P * (x - a) : 0); };
    var mx = 0, xm = 0; for (var i = 0; i <= 400; i++) { var x = L * i / 400, m = Mx(x); if (m > mx) { mx = m; xm = x; } }
    if (Mx(a) >= mx) { mx = Mx(a); xm = a; }
    var vmax = Math.max(Math.abs(RA), Math.abs(RB), 1);
    var G1 = Plot(440, 170, [0, L], [-vmax * 1.2, vmax * 1.2], 34).axes(); G1.fn(Vx, CSS.c2, 3); G1.text(L * .08, vmax * 1.05, 'V', CSS.c2, 'start');
    var G2 = Plot(440, 170, [0, L], [-mx * .1 - 1, mx * 1.25 + 1], 34).axes(); G2.fn(Mx, CSS.c4, 3); G2.dot(xm, mx, CSS.c4, 5); G2.text(L * .08, mx * 1.1 + .5, 'M', CSS.c4, 'start');
    $(root, '[data-svg]').innerHTML = G1.svg('Diagrama de cortantes') + G2.svg('Diagrama de flectores');
    $(root, '[data-out]').innerHTML = 'R_A = <b>' + E(RA, 2) + ' kN</b> · R_B = <b>' + E(RB, 2) + ' kN</b> (suma = ' + E(P + q * L, 2) + ' kN)<br>M máximo = <b>' + E(mx, 2) + ' kN·m</b> en x = <b>' + E(xm, 2) + ' m</b><br><span class="muted">ΣM_A = 0 → R_B·L = P·a + q·L·L/2.</span>'; });
};

/* 5 · Carnot */
S.carnot = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('t1', 'foco caliente T₁ (°C)', 100, 1000, 5, 500) + slider('t2', 'foco frío T₂ (°C)', -20, 90, 1, 27) + slider('q', 'calor absorbido Q₁ (J)', 100, 10000, 100, 5000) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var t1 = V(root, 't1'), t2 = V(root, 't2'), q = V(root, 'q'); O(root, 't1', t1 + ' °C'); O(root, 't2', t2 + ' °C'); O(root, 'q', q + ' J');
    var T1 = t1 + 273.15, T2 = t2 + 273.15, eta = 1 - T2 / T1, W = eta * q, Q2 = q - W;
    var g = '<rect x="20" y="20" width="400" height="26" fill="' + CSS.c4 + '" fill-opacity=".3"/>' + T(220, 38, 'Q₁ = ' + E(q, 0) + ' J', CSS.fg, 13, 'middle', 1) +
      '<rect x="20" y="60" width="' + 400 * eta + '" height="26" fill="' + CSS.c6 + '" fill-opacity=".45"/>' + '<rect x="' + (20 + 400 * eta) + '" y="60" width="' + 400 * (1 - eta) + '" height="26" fill="' + CSS.c2 + '" fill-opacity=".35"/>' +
      T(24, 106, 'W = ' + E(W, 0) + ' J', CSS.c6, 13, 'start', 1) + T(416, 106, 'Q₂ = ' + E(Q2, 0) + ' J', CSS.c2, 13, 'end', 1);
    $(root, '[data-svg]').innerHTML = svgw(440, 116, g);
    $(root, '[data-out]').innerHTML = 'T₁ = ' + E(T1, 2) + ' K · T₂ = ' + E(T2, 2) + ' K<br>η Carnot = 1 − T₂/T₁ = <b>' + E(eta * 100, 1) + ' %</b><br>W = η·Q₁ = <b>' + E(W, 0) + ' J</b> · Q₂ = Q₁ − W = <b>' + E(Q2, 0) + ' J</b><br><span class="muted">Es el máximo teórico: una máquina real entre esos focos rinde menos.</span>'; });
};

/* 6 · motor */
S.motor = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('D', 'calibre D (mm)', 50, 120, 1, 80) + slider('L', 'carrera L (mm)', 50, 120, 1, 90) + slider('z', 'cilindros z', 1, 8, 1, 4) + slider('rc', 'relación de compresión', 6, 22, .5, 10) +
    slider('M', 'par M (N·m)', 50, 500, 5, 150) + slider('n', 'régimen n (rpm)', 1000, 7000, 100, 4000) + '</div><div class="out" data-out></div>';
  wire(root, function () { var D = V(root, 'D'), L = V(root, 'L'), z = V(root, 'z'), rc = V(root, 'rc'), M = V(root, 'M'), n = V(root, 'n');
    O(root, 'D', D + ' mm'); O(root, 'L', L + ' mm'); O(root, 'z', z); O(root, 'rc', E(rc, 1)); O(root, 'M', M + ' N·m'); O(root, 'n', n + ' rpm');
    var Vu = Math.PI * D * D / 4 * L / 1000, Vc = Vu / (rc - 1), w = 2 * Math.PI * n / 60, P = M * w, eta = 1 - Math.pow(rc, -.4);
    $(root, '[data-out]').innerHTML = 'Vu = π·D²/4·L = <b>' + E(Vu, 1) + ' cm³</b> · VT = z·Vu = <b>' + E(Vu * z, 0) + ' cm³</b><br>Cámara de combustión Vc = Vu/(rc − 1) = <b>' + E(Vc, 1) + ' cm³</b>' +
      '<br>ω = 2π·n/60 = ' + E(w, 1) + ' rad/s · P = M·ω = <b>' + E(P / 1000, 1) + ' kW</b> = <b>' + E(P / 736, 1) + ' CV</b><br>Rendimiento del ciclo Otto ideal: 1 − 1/rc^0,4 = <b>' + E(eta * 100, 1) + ' %</b>' +
      '<br>Explosiones por minuto (4T): z·n/2 = <b>' + E(z * n / 2, 0) + '</b>' + (rc > 13 ? '<br><span class="muted">Con rc tan alta, el motor sería diésel.</span>' : ''); });
};

/* 7 · COP */
S.cop = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('ti', 'foco frío (°C)', -30, 25, 1, -18) + slider('te', 'foco caliente (°C)', 0, 60, 1, 30) + slider('w', 'potencia eléctrica (W)', 50, 3000, 10, 100) + slider('f', 'COP real / COP ideal (%)', 20, 70, 1, 50) + '</div><div class="out" data-out></div>';
  wire(root, function () { var ti = V(root, 'ti'), te = V(root, 'te'), w = V(root, 'w'), f = V(root, 'f') / 100; O(root, 'ti', ti + ' °C'); O(root, 'te', te + ' °C'); O(root, 'w', w + ' W'); O(root, 'f', E(f * 100, 0) + ' %');
    if (te <= ti) { $(root, '[data-out]').innerHTML = 'El foco caliente debe estar a más temperatura que el frío.'; return; }
    var T2 = ti + 273.15, T1 = te + 273.15, cf = T2 / (T1 - T2), cb = T1 / (T1 - T2), cr = cf * f, Q2 = cr * w, Q1 = Q2 + w;
    $(root, '[data-out]').innerHTML = 'COP ideal frigorífico = T₂/(T₁ − T₂) = <b>' + E(cf, 2) + '</b> · bomba de calor = T₁/(T₁ − T₂) = <b>' + E(cb, 2) + '</b>' +
      '<br>COP real frigorífico ≈ <b>' + E(cr, 2) + '</b> → extrae Q₂ = <b>' + E(Q2, 0) + ' W</b> y cede Q₁ = Q₂ + W = <b>' + E(Q1, 0) + ' W</b>' +
      '<br>Como bomba de calor entregaría ' + E(Q1, 0) + ' W (COP = ' + E(Q1 / w, 2) + ').<br><span class="muted">Acerca las temperaturas y verás cómo sube el COP.</span>'; });
};

/* 8 · cilindro neumático */
S.cilindro = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('D', 'émbolo D (mm)', 10, 100, 1, 50) + slider('d', 'vástago d (mm)', 4, 40, 1, 20) + slider('p', 'presión relativa (bar)', 1, 10, .5, 6) +
    slider('L', 'carrera (mm)', 50, 500, 10, 200) + slider('n', 'ciclos por minuto', 1, 60, 1, 10) + slider('e', 'rendimiento (%)', 50, 100, 1, 100) + '</div><div class="out" data-out></div>';
  wire(root, function () { var D = V(root, 'D'), d = Math.min(V(root, 'd'), D - 2), p = V(root, 'p'), L = V(root, 'L'), n = V(root, 'n'), e = V(root, 'e') / 100;
    O(root, 'D', D + ' mm'); O(root, 'd', d + ' mm'); O(root, 'p', E(p, 1) + ' bar'); O(root, 'L', L + ' mm'); O(root, 'n', n); O(root, 'e', E(e * 100, 0) + ' %');
    var Aa = Math.PI * D * D / 4, Ar = Math.PI * (D * D - d * d) / 4, pm = p / 10, Vc = (Aa + Ar) * L / 1e6, Vl = Vc * (p + 1.013) / 1.013;
    $(root, '[data-out]').innerHTML = 'A avance = <b>' + E(Aa, 1) + ' mm²</b> · A retroceso = <b>' + E(Ar, 1) + ' mm²</b><br>F avance = p·A·η = <b>' + E(pm * Aa * e, 0) + ' N</b> · F retroceso = <b>' + E(pm * Ar * e, 0) + ' N</b>' +
      '<br>Aire por ciclo a ' + E(p, 1) + ' bar: ' + E(Vc, 3) + ' L → aire libre: <b>' + E(Vl, 2) + ' L</b><br>Consumo: <b>' + E(Vl * n, 1) + ' L/min</b><br><span class="muted">p en MPa (= N/mm²) por área en mm² da newtons.</span>'; });
};

/* 9 · RLC serie */
S.rlc = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('R', 'R (Ω)', 1, 200, 1, 40) + slider('L', 'L (mH)', 0, 1000, 10, 200) + slider('C', 'C (μF)', 1, 500, 1, 100) + slider('f', 'f (Hz)', 10, 200, 1, 50) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var R = V(root, 'R'), L = V(root, 'L') / 1000, C = V(root, 'C') * 1e-6, f = V(root, 'f'), Vt = 230;
    O(root, 'R', R + ' Ω'); O(root, 'L', V(root, 'L') + ' mH'); O(root, 'C', V(root, 'C') + ' μF'); O(root, 'f', f + ' Hz');
    var w = 2 * Math.PI * f, XL = w * L, XC = 1 / (w * C), X = XL - XC, Z = Math.sqrt(R * R + X * X), I = Vt / Z, ph = Math.atan2(X, R), f0 = L > 0 ? 1 / (2 * Math.PI * Math.sqrt(L * C)) : NaN;
    var s = Math.min(340 / R, 200 / Math.max(Math.abs(X), 1)), x2 = 40 + R * s, y0 = X >= 0 ? 230 : 30, y2 = y0 - X * s;
    var g = '<line x1="40" y1="' + y0 + '" x2="' + x2 + '" y2="' + y0 + '" stroke="' + CSS.ac + '" stroke-width="3"/><line x1="' + x2 + '" y1="' + y0 + '" x2="' + x2 + '" y2="' + y2 + '" stroke="' + CSS.c2 + '" stroke-width="3"/>' +
      '<line x1="40" y1="' + y0 + '" x2="' + x2 + '" y2="' + y2 + '" stroke="' + CSS.c4 + '" stroke-width="3"/>' + T(x2 + 8, (y0 + y2) / 2, 'X', CSS.c2, 13, 'start', 1) + T((40 + x2) / 2, y0 + 18, 'R', CSS.ac, 13, 'middle', 1) + T((40 + x2) / 2 - 10, (y0 + y2) / 2 - 6, 'Z', CSS.c4, 13, 'end', 1);
    $(root, '[data-svg]').innerHTML = svgw(440, 260, g);
    $(root, '[data-out]').innerHTML = 'X_L = ' + E(XL, 2) + ' Ω · X_C = ' + E(XC, 2) + ' Ω · X = ' + E(X, 2) + ' Ω<br>Z = <b>' + E(Z, 2) + ' Ω</b> · I = 230/Z = <b>' + E(I, 3) + ' A</b>' +
      '<br>φ = <b>' + E(ph * 180 / Math.PI, 1) + '°</b> (' + (Math.abs(X) < .01 ? 'resistivo' : (X > 0 ? 'inductivo' : 'capacitivo')) + ') · cos φ = <b>' + E(Math.cos(ph), 3) + '</b>' +
      '<br>P = <b>' + E(I * I * R, 0) + ' W</b> · Q = <b>' + E(I * I * X, 0) + ' var</b> · S = <b>' + E(Vt * I, 0) + ' VA</b>' + (isFinite(f0) ? '<br>Resonancia: f₀ = 1/(2π√(LC)) = <b>' + E(f0, 1) + ' Hz</b>' : ''); });
};

/* 10 · Karnaugh */
function qm(n, ones) {
  if (!ones.length) return '0'; if (ones.length === 1 << n) return '1';
  var bits = function (m) { var s = ''; for (var i = n - 1; i >= 0; i--) s += (m >> i) & 1; return s; };
  var cur = ones.map(function (m) { return { t: bits(m), m: [m] }; }), primes = [];
  while (cur.length) { var next = [], used = {}, seen = {};
    for (var i = 0; i < cur.length; i++) for (var j = i + 1; j < cur.length; j++) { var a = cur[i].t, b = cur[j].t, dif = 0, pos = -1;
      for (var k = 0; k < n; k++) if (a[k] !== b[k]) { dif++; pos = k; }
      if (dif === 1 && a[pos] !== '-' && b[pos] !== '-') { var t = a.slice(0, pos) + '-' + a.slice(pos + 1); used[i] = used[j] = 1; if (!seen[t]) { seen[t] = 1; next.push({ t: t, m: cur[i].m.concat(cur[j].m) }); } } }
    cur.forEach(function (c, i) { if (!used[i] && !primes.some(function (p) { return p.t === c.t; })) primes.push(c); });
    cur = next; }
  var best = null, P = primes.length;
  for (var size = 1; size <= P && !best; size++) { (function rec(start, pick) { if (best) return; if (pick.length === size) {
      var cov = {}; pick.forEach(function (p) { primes[p].m.forEach(function (m) { cov[m] = 1; }); });
      if (ones.every(function (m) { return cov[m]; })) best = pick.slice(); return; }
    for (var s = start; s < P; s++) { pick.push(s); rec(s + 1, pick); pick.pop(); } })(0, []); }
  var VN = 'abcd';
  return best.map(function (p) { var t = primes[p].t, s = ''; for (var k = 0; k < n; k++) if (t[k] !== '-') s += VN[k] + (t[k] === '0' ? '̄' : ''); return s || '1'; }).join(' + ');
}
S.karnaugh = function (root) {
  var n = 3, out = [1, 0, 1, 0, 1, 1, 1, 0];
  root.innerHTML += '<div class="ctl">' + sel('n', 'Variables', ['3 (a, b, c)', '4 (a, b, c, d)']) + '</div><div data-t></div><div class="out" data-out></div>';
  function draw() { var VN = 'abcd'.slice(0, n), h = '<table style="border-collapse:collapse;font-size:.95em"><tr>' + VN.split('').map(function (v) { return '<th style="padding:2px 8px">' + v + '</th>'; }).join('') + '<th style="padding:2px 8px">m</th><th style="padding:2px 8px">F</th></tr>';
    for (var m = 0; m < (1 << n); m++) { h += '<tr>'; for (var k = n - 1; k >= 0; k--) h += '<td style="padding:1px 8px;text-align:center">' + ((m >> k) & 1) + '</td>';
      h += '<td style="padding:1px 8px;color:var(--muted)">' + m + '</td><td><button type="button" class="btn" data-m="' + m + '" style="min-width:2.4em;margin:1px">' + out[m] + '</button></td></tr>'; }
    $(root, '[data-t]').innerHTML = h + '</table>';
    $$(root, '[data-m]').forEach(function (b) { b.addEventListener('click', function () { var m = +b.getAttribute('data-m'); out[m] = 1 - out[m]; draw(); }); });
    var ones = []; out.forEach(function (v, m) { if (v) ones.push(m); });
    var canon = ones.map(function (m) { var s = ''; for (var k = 0; k < n; k++) s += VN[k] + (((m >> (n - 1 - k)) & 1) ? '' : '̄'); return s; }).join(' + ');
    $(root, '[data-out]').innerHTML = 'F = Σm(' + ones.join(', ') + ')<br>Forma canónica: ' + (canon || '0') + '<br>Simplificada: <b style="font-size:1.15em">F = ' + qm(n, ones) + '</b><br><span class="muted">Pulsa los valores de F para cambiarlos.</span>'; }
  $(root, '[data-k="n"]').addEventListener('input', function () { n = SV(root, 'n') ? 4 : 3; out = []; for (var m = 0; m < (1 << n); m++) out.push(0); draw(); });
  draw();
};

/* 11 · lazo cerrado */
S.lazo = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('K', 'ganancia K', .5, 20, .5, 5) + slider('tau', 'constante de tiempo τ (s)', .2, 5, .1, 2) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var K = V(root, 'K'), tau = V(root, 'tau'); O(root, 'K', E(K, 1)); O(root, 'tau', E(tau, 1) + ' s');
    var kc = K / (1 + K), tc = tau / (1 + K), P = Plot(440, 260, [0, 10], [0, Math.max(1.2, K * 1.05)], 40).axes();
    P.fn(function (t) { return 1; }, CSS.mu, 1.5, true);
    P.fn(function (t) { return K * (1 - Math.exp(-t / tau)); }, CSS.c3, 2.5, true);
    P.fn(function (t) { return kc * (1 - Math.exp(-t / tc)); }, CSS.c4, 3);
    $(root, '[data-svg]').innerHTML = P.svg('Respuesta a un escalón unitario');
    $(root, '[data-out]').innerHTML = 'Planta G(s) = K/(τs + 1); realimentación H = 1.<br>Lazo cerrado: M(s) = K/(τs + 1 + K) → valor final <b>' + E(kc, 3) + '</b> · error <b>' + E(1 - kc, 3) + '</b> (' + E((1 - kc) * 100, 1) + ' %)' +
      '<br>Constante de tiempo en lazo cerrado: τ/(1 + K) = <b>' + E(tc, 2) + ' s</b> (en lazo abierto: ' + E(tau, 1) + ' s)<br><span style="color:var(--c4)">━ lazo cerrado</span> · <span style="color:var(--c3)">╌ lazo abierto</span> · <span class="muted">╌ consigna</span>'; });
};

/* 12 · invernadero */
S.invernadero = function (root) {
  var ven = false, rie = false;
  root.innerHTML += '<div class="ctl">' + slider('t', 'temperatura (°C)', 0, 45, 1, 22) + slider('h', 'humedad del suelo (%)', 0, 100, 1, 50) + slider('l', 'luz (%)', 0, 100, 1, 60) + '</div><div class="out" data-out></div>';
  wire(root, function () { var t = V(root, 't'), h = V(root, 'h'), l = V(root, 'l'); O(root, 't', t + ' °C'); O(root, 'h', h + ' %'); O(root, 'l', l + ' %');
    if (t > 28) ven = true; if (t < 24) ven = false; if (h < 30) rie = true; if (h > 45) rie = false; var luz = l < 20, cal = t < 8;
    var L = function (on, s) { return '<div style="font-family:monospace;padding:1px 6px;border-radius:4px;' + (on ? 'background:var(--line)' : '') + '">' + s + '</div>'; };
    $(root, '[data-out]').innerHTML = L(t > 28, 'si T &gt; 28 °C → abrir ventanas y ventilar') + L(t < 24, 'si T &lt; 24 °C → cerrar ventanas') + L(h < 30, 'si humedad &lt; 30 % → abrir riego') + L(h > 45, 'si humedad &gt; 45 % → cerrar riego') +
      L(luz, 'si luz &lt; 20 % → encender iluminación') + L(cal, 'si T &lt; 8 °C → calefacción antiheladas') + '<br>' +
      chip('Ventanas: ' + (ven ? 'abiertas' : 'cerradas'), ven ? CSS.c6 : CSS.mu) + chip('Riego: ' + (rie ? 'ON' : 'OFF'), rie ? CSS.c2 : CSS.mu) + chip('Luz: ' + (luz ? 'ON' : 'OFF'), luz ? CSS.c3 : CSS.mu) + chip('Calefacción: ' + (cal ? 'ON' : 'OFF'), cal ? CSS.c4 : CSS.mu) +
      '<br><span class="muted">Entre 24 y 28 °C, y entre 30 y 45 % de humedad, los actuadores mantienen su estado anterior: eso es la histéresis.</span>'; });
};

})();
