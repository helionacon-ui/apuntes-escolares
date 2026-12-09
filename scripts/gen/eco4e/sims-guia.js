/* Simuladores propios de Economía y Emprendimiento (4.º ESO). Se registran en window.AE_SIMS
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

/* 1 · frontera de posibilidades de producción */
S.fpp = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('x', 'alimentos', 0, 10, .1, 5) + slider('y', 'bienes industriales', 0, 12, .1, 6) + slider('t', 'mejora tecnológica (%)', 0, 30, 1, 0) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var x = V(root, 'x'), y = V(root, 'y'), k = 1 + V(root, 't') / 100;
    O(root, 'x', E(x, 1)); O(root, 'y', E(y, 1)); O(root, 't', V(root, 't') + ' %');
    function f(a, s) { var X = 8 * s; return a >= X ? 0 : 10 * s * Math.sqrt(1 - Math.pow(a / X, 2)); }
    var P = Plot(440, 280, [0, 11], [0, 13.5], 36).axes();
    P.fn(function (a) { return f(a, 1); }, CSS.ac, 3, false, 0, 8);
    if (k > 1) P.fn(function (a) { return f(a, k); }, CSS.c6, 2.5, true, 0, 8 * k);
    var lim = f(x, k), est = Math.abs(y - lim) < .25 ? ['eficiente', CSS.c6] : (y < lim ? ['ineficiente (recursos sin usar)', CSS.c3] : ['inalcanzable', CSS.c4]);
    P.dot(x, y, est[1], 7);
    $(root, '[data-svg]').innerHTML = P.svg('Frontera de posibilidades de producción');
    var co = x + .1 < 8 * k ? (f(x, k) - f(Math.min(x + 1, 8 * k), k)) : NaN;
    $(root, '[data-out]').innerHTML = 'Con ' + E(x, 1) + ' de alimentos, el máximo de bienes industriales es <b>' + E(lim, 2) + '</b>.<br>El punto es <b style="color:' + est[1] + '">' + est[0] + '</b>.' +
      (isFinite(co) ? '<br>Coste de oportunidad de 1 alimento más (desde la frontera): <b>' + E(co, 2) + '</b> bienes industriales.' : '') +
      '<br><span class="muted">Mueve los alimentos a la derecha: el coste de oportunidad crece. La mejora tecnológica (línea verde) desplaza la frontera hacia fuera.</span>'; });
};

/* 2 · detecta el sesgo */
S.sesgos = function (root) {
  quiz(root, [
    { q: 'Sigues viendo una película aburrida porque has pagado la entrada.', o: ['Coste hundido', 'Anclaje', 'Efecto rebaño', 'Análisis marginal'], a: 0, why: 'El dinero ya está gastado: decide por lo que queda.' },
    { q: 'Una chaqueta «antes 150 €, ahora 79 €» te parece una ganga, aunque no pensabas gastar más de 40.', o: ['Anclaje', 'Aversión a la pérdida', 'Coste hundido', 'Incentivo'], a: 0, why: 'El 150 sirve de referencia artificial.' },
    { q: 'Prefieres no vender unas acciones que han bajado para «no perder», aunque crees que seguirán bajando.', o: ['Aversión a la pérdida', 'Efecto rebaño', 'Sesgo del presente', 'Anclaje'], a: 0, why: 'Reconocer una pérdida duele más que una ganancia igual.' },
    { q: 'Compras unas zapatillas porque las lleva toda tu clase.', o: ['Efecto rebaño', 'Coste hundido', 'Exceso de confianza', 'Anclaje'], a: 0, why: 'Imitar a la mayoría.' },
    { q: 'Dejas el ahorro para «cuando gane más» y te gastas la paga este fin de semana.', o: ['Sesgo del presente', 'Anclaje', 'Aversión a la pérdida', 'Ventaja comparativa'], a: 0, why: 'La recompensa inmediata pesa más que la futura.' },
    { q: 'El comedor pone la fruta a la altura de los ojos y los dulces abajo; se vende más fruta.', o: ['Un «empujón» (nudge)', 'Un impuesto', 'Una prohibición', 'Un monopolio'], a: 0, why: 'Cambia la presentación sin prohibir nada.' },
    { q: 'Estudias una hora más solo si crees que te subirá la nota lo suficiente para compensar el cansancio.', o: ['Análisis marginal', 'Coste hundido', 'Efecto rebaño', 'Anclaje'], a: 0, why: 'Comparas beneficio y coste de una unidad más.' },
    { q: 'Crees que tú nunca caerías en una estafa por internet, aunque le pasa a mucha gente.', o: ['Exceso de confianza', 'Aversión a la pérdida', 'Anclaje', 'Incentivo'], a: 0, why: 'Sobrestimamos nuestras capacidades.' }
  ], 'Situación');
};

/* 3 · costes, ingresos y umbral */
S.costes = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('cf', 'costes fijos (€)', 500, 10000, 100, 3000) + slider('cv', 'coste variable unitario (€)', 0, 20, .1, .8) + slider('p', 'precio (€)', .5, 30, .1, 2.8) + slider('q', 'cantidad vendida', 0, 5000, 50, 2000) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var cf = V(root, 'cf'), cv = V(root, 'cv'), p = V(root, 'p'), q = V(root, 'q');
    O(root, 'cf', eur(cf, 0)); O(root, 'cv', eur(cv)); O(root, 'p', eur(p)); O(root, 'q', q);
    var u = p > cv ? cf / (p - cv) : Infinity, qm = Math.max(5000, isFinite(u) ? u * 1.3 : 0), ym = Math.max(p * qm, cf + cv * qm);
    var P = Plot(440, 270, [0, qm], [0, ym * 1.05], 44).axes();
    P.fn(function (x) { return p * x; }, CSS.c6, 3).fn(function (x) { return cf + cv * x; }, CSS.c4, 3).fn(function () { return cf; }, CSS.mu, 1.5, true);
    if (isFinite(u) && u <= qm) P.dot(u, p * u, CSS.ac, 6);
    P.seg(q, 0, q, ym, CSS.c3, 1.5, true);
    $(root, '[data-svg]').innerHTML = P.svg('Ingresos (verde) y costes (rojo)');
    var B = p * q - cf - cv * q;
    $(root, '[data-out]').innerHTML = 'Margen por unidad: p − CVu = <b>' + eur(p - cv) + '</b><br>Umbral de rentabilidad: <b>' + (isFinite(u) ? E(Math.ceil(u - 1e-6), 0) + ' unidades' : 'no existe: el precio no cubre el coste variable') + '</b>' +
      '<br>Con ' + q + ' unidades: IT = ' + eur(p * q, 0) + ' · CT = ' + eur(cf + cv * q, 0) + ' · beneficio = <b style="color:' + (B >= 0 ? CSS.c6 : CSS.c4) + '">' + eur(B, 0) + '</b>' +
      (q > 0 ? '<br>Coste medio por unidad: ' + eur((cf + cv * q) / q) : ''); });
};

/* 4 · oferta y demanda */
S.mercado = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('d', 'desplazamiento de la demanda', -40, 40, 2, 0) + slider('o', 'desplazamiento de la oferta', -40, 40, 2, 0) + sel('t', 'Intervención', ['ninguna', 'precio máximo', 'precio mínimo']) + slider('pi', 'precio fijado', 5, 55, 1, 25) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var d = V(root, 'd'), o = V(root, 'o'), t = SV(root, 't'), pi = V(root, 'pi');
    O(root, 'd', (d > 0 ? '+' : '') + d); O(root, 'o', (o > 0 ? '+' : '') + o); O(root, 'pi', pi);
    function Qd(p) { return Math.max(0, 100 + d - 2 * p); } function Qo(p) { return Math.max(0, -20 + o + 2 * p); }
    var pe = (120 + d - o) / 4, qe = Qd(pe);
    var P = Plot(440, 280, [0, 140], [0, 75], 36).axes();
    P.fn(function (q) { return (100 + d - q) / 2; }, CSS.ac, 3, false, 0, Math.max(0, 100 + d)).fn(function (q) { return (q + 20 - o) / 2; }, CSS.c4, 3, false, Math.max(0, o - 20), 140);
    P.dot(qe, pe, CSS.c6, 6);
    var txt = 'Equilibrio: p = <b>' + E(pe, 1) + '</b>, q = <b>' + E(qe, 1) + '</b>';
    if (t > 0) { P.seg(0, pi, 140, pi, CSS.c3, 2, true); var qd = Qd(pi), qo = Qo(pi), efectivo = (t === 1 && pi < pe) || (t === 2 && pi > pe);
      txt += '<br>Precio ' + (t === 1 ? 'máximo' : 'mínimo') + ' de ' + pi + ': Qd = ' + E(qd, 1) + ', Qo = ' + E(qo, 1) + ' → ' +
        (!efectivo ? 'no tiene efecto (no limita el precio de equilibrio).' : (qd > qo ? '<b style="color:' + CSS.c4 + '">exceso de demanda de ' + E(qd - qo, 1) + '</b> (escasez, colas).' : '<b style="color:' + CSS.c4 + '">exceso de oferta de ' + E(qo - qd, 1) + '</b> (excedentes).')) +
        (efectivo ? ' Se intercambian ' + E(Math.min(qd, qo), 1) + ' unidades.' : ''); }
    $(root, '[data-svg]').innerHTML = P.svg('Mercado: demanda (azul) y oferta (roja)');
    $(root, '[data-out]').innerHTML = txt + '<br><span class="muted">Qd = ' + (100 + d) + ' − 2p · Qo = ' + (o - 20) + ' + 2p. Precio en el eje vertical, cantidad en el horizontal.</span>'; });
};

/* 5 · elasticidad e ingreso */
S.elasticidad = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('a', 'cantidad máxima (precio 0)', 50, 200, 5, 100) + slider('b', 'pendiente b (unidades por €)', .5, 5, .1, 2) + slider('p', 'precio', 1, 99, .5, 20) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var a = V(root, 'a'), b = V(root, 'b'), pm = a / b, p = Math.min(V(root, 'p'), pm - .01); O(root, 'a', a); O(root, 'b', E(b, 1)); O(root, 'p', E(p, 1) + ' €');
    var q = a - b * p, e = -b * p / q, IT = p * q;
    var P = Plot(440, 250, [0, pm], [0, a * pm / 4 * 1.1], 46).axes();
    P.fn(function (x) { return x * (a - b * x); }, CSS.c6, 3).dot(p, IT, Math.abs(e) > 1 ? CSS.c3 : CSS.ac, 6).seg(pm / 2, 0, pm / 2, a * pm / 4, CSS.c4, 1.5, true);
    $(root, '[data-svg]').innerHTML = P.svg('Ingreso total según el precio');
    $(root, '[data-out]').innerHTML = 'Qd = ' + a + ' − ' + E(b, 1) + 'p → q = <b>' + E(q, 1) + '</b> · ingreso total = <b>' + eur(IT, 0) + '</b><br>Elasticidad en este punto: E = −b·p/q = <b>' + E(e, 2) + '</b> → ' +
      (Math.abs(e) > 1.02 ? '<b>elástica</b>: bajar el precio aumenta el ingreso' : (Math.abs(e) < .98 ? '<b>inelástica</b>: subir el precio aumenta el ingreso' : '<b>unitaria</b>: el ingreso es máximo')) +
      '<br><span class="muted">En una demanda lineal la elasticidad cambia a lo largo de la recta: es unitaria en el punto medio (p = ' + E(pm / 2, 1) + ').</span>'; });
};

/* 6 · externalidad */
S.externalidad = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('dn', 'daño externo por unidad (€)', 0, 40, 1, 20) + slider('t', 'impuesto por unidad (€)', 0, 40, 1, 0) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var dn = V(root, 'dn'), t = V(root, 't'); O(root, 'dn', eur(dn, 0)); O(root, 't', eur(t, 0));
    var qm = (60 - t) / 2, qs = (60 - dn) / 2, pm = 70 - qm;
    var P = Plot(440, 280, [0, 70], [0, 80], 36).axes();
    P.fn(function (q) { return 70 - q; }, CSS.ac, 3).fn(function (q) { return 10 + q; }, CSS.c4, 3, false, 0, 65).fn(function (q) { return 10 + dn + q; }, CSS.c5, 2.5, true, 0, 70 - dn);
    if (t > 0) P.fn(function (q) { return 10 + t + q; }, CSS.c3, 2, false, 0, 70 - t);
    P.dot(qm, pm, CSS.c4, 6).dot(qs, 70 - qs, CSS.c6, 6);
    $(root, '[data-svg]').innerHTML = P.svg('Externalidad negativa');
    var perdida = .5 * Math.abs(qm - qs) * Math.abs(dn - t);
    $(root, '[data-out]').innerHTML = 'Cantidad del mercado' + (t ? ' con impuesto' : '') + ': <b>' + E(qm, 1) + '</b> a ' + eur(pm, 1) + ' · óptimo social: <b>' + E(qs, 1) + '</b>' +
      '<br>' + (Math.abs(qm - qs) < .01 ? '<b style="color:' + CSS.c6 + '">El impuesto iguala el daño: el mercado produce la cantidad socialmente óptima.</b>' : (qm > qs ? 'Se produce <b>de más</b>: ' + E(qm - qs, 1) + ' unidades.' : 'Se produce <b>de menos</b>: el impuesto es mayor que el daño.')) +
      ' Pérdida de bienestar ≈ ' + eur(perdida, 0) + (t ? ' · recaudación: ' + eur(t * qm, 0) : '') + '<br><span class="muted">Demanda p = 70 − q; coste privado p = 10 + q; coste social = privado + daño.</span>'; });
};

/* 7 · PIB nominal y real */
S.pib = function (root) {
  root.innerHTML += '<div class="ctl">' + inp('n1', 'PIB nominal año 1', 1000) + inp('d1', 'deflactor año 1', 100) + inp('n2', 'PIB nominal año 2', 1080) + inp('d2', 'deflactor año 2', 104) + inp('h1', 'población año 1 (millones)', 48) + inp('h2', 'población año 2 (millones)', 48.5) + '</div><div class="out" data-out></div>';
  wire(root, function () { var n1 = num(root, 'n1'), d1 = num(root, 'd1'), n2 = num(root, 'n2'), d2 = num(root, 'd2'), h1 = num(root, 'h1'), h2 = num(root, 'h2');
    var r1 = n1 / d1 * 100, r2 = n2 / d2 * 100, gn = (n2 / n1 - 1) * 100, gr = (r2 / r1 - 1) * 100, gp = (d2 / d1 - 1) * 100, pc1 = r1 / h1, pc2 = r2 / h2;
    $(root, '[data-out]').innerHTML = tablaH(['Año 1', 'Año 2', 'Variación'], [['PIB nominal', E(n1, 1), E(n2, 1), E(gn, 2) + ' %'], ['PIB real', E(r1, 1), E(r2, 1), '<b>' + E(gr, 2) + ' %</b>'], ['Precios (deflactor)', E(d1, 1), E(d2, 1), E(gp, 2) + ' %'], ['PIB real per cápita', E(pc1, 2), E(pc2, 2), E((pc2 / pc1 - 1) * 100, 2) + ' %']]) +
      'El crecimiento nominal (' + E(gn, 2) + ' %) mezcla dos cosas: más producción (' + E(gr, 2) + ' %) y precios más altos (' + E(gp, 2) + ' %).<br><span class="muted">Aproximación: crecimiento real ≈ nominal − inflación = ' + E(gn - gp, 2) + ' %.</span>'; });
};

/* 8 · EPA */
S.epa = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('oc', 'ocupados (miles)', 0, 100, 1, 52) + slider('pa', 'parados (miles)', 0, 40, .5, 8) + slider('in', 'inactivos (miles)', 0, 80, 1, 40) + slider('ds', 'parados que se desaniman y dejan de buscar (miles)', 0, 10, .5, 0) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var oc = V(root, 'oc'), pa0 = V(root, 'pa'), in0 = V(root, 'in'), ds = Math.min(V(root, 'ds'), pa0);
    O(root, 'oc', oc); O(root, 'pa', E(pa0, 1)); O(root, 'in', in0); O(root, 'ds', E(ds, 1));
    var pa = pa0 - ds, inn = in0 + ds, act = oc + pa, pob = act + inn;
    var g = '', x = 10, W = 420, parts = [['ocupados', oc, CSS.c2], ['parados', pa, CSS.c4], ['inactivos', inn, CSS.c3]];
    parts.forEach(function (p) { var w = pob ? p[1] / pob * W : 0; g += '<rect x="' + x + '" y="10" width="' + w + '" height="34" fill="' + p[2] + '" fill-opacity=".7"/>' + (w > 50 ? T(x + w / 2, 32, p[0], CSS.fg, 12) : ''); x += w; });
    $(root, '[data-svg]').innerHTML = svgw(440, 54, g);
    $(root, '[data-out]').innerHTML = 'Población de 16 o más: ' + E(pob, 1) + ' mil · activos: ' + E(act, 1) + ' mil' +
      '<br>Tasa de actividad: <b>' + E(act / pob * 100, 1) + ' %</b> · tasa de paro: <b>' + E(act ? pa / act * 100 : 0, 1) + ' %</b> · tasa de empleo: <b>' + E(oc / pob * 100, 1) + ' %</b>' +
      (ds > 0 ? '<br><span style="color:' + CSS.c4 + '">Con ' + E(ds, 1) + ' mil desanimados la tasa de paro baja del ' + E(pa0 / (oc + pa0) * 100, 1) + ' % al ' + E(pa / act * 100, 1) + ' %, pero la tasa de empleo no cambia.</span>' : ''); });
};

/* 9 · inflación y poder adquisitivo */
S.ipc = function (root) {
  root.innerHTML += '<div class="ctl">' + inp('c', 'dinero (€)', 1000) + slider('pi', 'inflación anual (%)', -2, 12, .1, 3) + slider('r', 'interés de tus ahorros (%)', 0, 8, .1, 1) + slider('n', 'años', 1, 40, 1, 10) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var c = num(root, 'c'), pi = V(root, 'pi') / 100, r = V(root, 'r') / 100, n = V(root, 'n');
    O(root, 'pi', E(pi * 100, 1) + ' %'); O(root, 'r', E(r * 100, 1) + ' %'); O(root, 'n', n);
    var colchon = c / Math.pow(1 + pi, n), dep = c * Math.pow(1 + r, n), depReal = dep / Math.pow(1 + pi, n), real = (1 + r) / (1 + pi) - 1;
    var P = Plot(440, 240, [0, n], [0, Math.max(c, dep, colchon) * 1.15], 48).axes();
    P.fn(function (t) { return c / Math.pow(1 + pi, t); }, CSS.c4, 3).fn(function (t) { return c * Math.pow(1 + r, t) / Math.pow(1 + pi, t); }, CSS.c6, 3).fn(function () { return c; }, CSS.mu, 1, true);
    $(root, '[data-svg]').innerHTML = P.svg('Poder adquisitivo en euros de hoy');
    $(root, '[data-out]').innerHTML = 'Guardado en casa: dentro de ' + n + ' años compra lo que hoy <b style="color:' + CSS.c4 + '">' + eur(colchon) + '</b>' +
      '<br>En un depósito al ' + E(r * 100, 1) + ' %: tendrás ' + eur(dep) + ', que equivalen a <b style="color:' + CSS.c6 + '">' + eur(depReal) + '</b> de hoy' +
      '<br>Interés real: (1 + r)/(1 + π) − 1 = <b>' + E(real * 100, 2) + ' %</b> ' + (real < 0 ? '→ pierdes poder adquisitivo' : '→ ganas poder adquisitivo') + '<br><span class="muted">Los precios se multiplican por ' + E(Math.pow(1 + pi, n), 3) + ' en ese tiempo.</span>'; });
};

/* 10 · impuesto progresivo */
S.impuesto = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('R', 'renta anual (€)', 0, 120000, 500, 30000) + slider('t2', 'tipo tramo 10 000-20 000 (%)', 0, 50, 1, 20) + slider('t3', 'tipo tramo 20 000-40 000 (%)', 0, 60, 1, 30) + slider('t4', 'tipo desde 40 000 (%)', 0, 70, 1, 40) + slider('tp', 'impuesto proporcional para comparar (%)', 0, 40, 1, 20) + '</div><div class="out" data-out></div>';
  wire(root, function () { var R = V(root, 'R'), tr = [[0, 10000, 0], [10000, 20000, V(root, 't2')], [20000, 40000, V(root, 't3')], [40000, Infinity, V(root, 't4')]], tp = V(root, 'tp');
    O(root, 'R', eur(R, 0)); ['t2', 't3', 't4', 'tp'].forEach(function (k) { O(root, k, V(root, k) + ' %'); });
    var tot = 0, filas = [], marg = 0;
    tr.forEach(function (t) { var base = Math.max(0, Math.min(R, t[1]) - t[0]); if (base > 0) marg = t[2]; var c = base * t[2] / 100; tot += c; filas.push([E(t[0], 0) + ' – ' + (isFinite(t[1]) ? E(t[1], 0) : '…'), eur(base, 0), t[2] + ' %', eur(c, 0)]); });
    $(root, '[data-out]').innerHTML = tablaH(['Base en el tramo', 'Tipo', 'Cuota'], filas) + 'Impuesto total: <b>' + eur(tot, 0) + '</b> · tipo medio: <b>' + E(R ? tot / R * 100 : 0, 2) + ' %</b> · tipo marginal: <b>' + marg + ' %</b>' +
      '<br>Con un impuesto proporcional del ' + tp + ' %: ' + eur(R * tp / 100, 0) + '<br><span class="muted">Tramos inventados para entender el mecanismo; no son los del IRPF real, que además tiene mínimos personales y parte estatal y autonómica.</span>'; });
};

/* 11 · ventaja comparativa */
S.ventaja = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('ax', 'A: horas por t de lechugas', .5, 6, .5, 1) + slider('ay', 'A: horas por máquina', .5, 6, .5, 4) + slider('bx', 'B: horas por t de lechugas', .5, 6, .5, 2) + slider('by', 'B: horas por máquina', .5, 6, .5, 3) + '</div><div class="out" data-out></div>';
  wire(root, function () { var ax = V(root, 'ax'), ay = V(root, 'ay'), bx = V(root, 'bx'), by = V(root, 'by');
    ['ax', 'ay', 'bx', 'by'].forEach(function (k) { O(root, k, E(V(root, k), 1) + ' h'); });
    var coA = ay / ax, coB = by / bx, H = 120;
    var sinA = [H / 2 / ax, H / 2 / ay], sinB = [H / 2 / bx, H / 2 / by], esp, txt;
    if (Math.abs(coA - coB) < 1e-9) txt = 'Los costes de oportunidad son iguales: <b>no hay ganancia por especializarse</b>.';
    else { var aLech = coA > coB; esp = aLech ? [H / ax, 0, 0, H / by] : [0, H / ay, H / bx, 0];
      txt = 'A debe especializarse en <b>' + (aLech ? 'lechugas' : 'máquinas') + '</b> y B en <b>' + (aLech ? 'máquinas' : 'lechugas') + '</b>.' +
        '<br>Cada país con ' + H + ' h. Sin comercio (mitad y mitad): ' + E(sinA[0] + sinB[0], 1) + ' t y ' + E(sinA[1] + sinB[1], 1) + ' máquinas en total.' +
        '<br>Especializados: <b>' + E(esp[0] + esp[2], 1) + ' t</b> y <b>' + E(esp[1] + esp[3], 1) + ' máquinas</b>.' +
        '<br>Un intercambio beneficioso: entre ' + E(Math.min(coA, coB), 2) + ' y ' + E(Math.max(coA, coB), 2) + ' t de lechugas por máquina.'; }
    $(root, '[data-out]').innerHTML = 'Coste de oportunidad de 1 máquina: en A, <b>' + E(coA, 2) + ' t</b> de lechugas; en B, <b>' + E(coB, 2) + ' t</b>.<br>' + txt +
      '<br><span class="muted">Ventaja absoluta en lechugas: ' + (ax < bx ? 'A' : (bx < ax ? 'B' : 'ninguno')) + ' · en máquinas: ' + (ay < by ? 'A' : (by < ay ? 'B' : 'ninguno')) + '. La comparativa existe siempre que los costes de oportunidad difieran.</span>'; });
};

/* 12 · ahorro y préstamos */
S.interes = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('m', 'Cálculo', ['Ahorro mensual', 'Préstamo']) + inp('c', 'aportación mensual o importe del préstamo (€)', 50) + slider('r', 'interés anual (%)', 0, 25, .1, 5) + slider('n', 'años', 1, 40, 1, 10) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var m = SV(root, 'm'), c = num(root, 'c'), r = V(root, 'r') / 100, n = V(root, 'n'), i = r / 12, N = n * 12;
    O(root, 'r', E(r * 100, 1) + ' %'); O(root, 'n', n);
    if (m === 0) { var fv = i ? c * (Math.pow(1 + i, N) - 1) / i : c * N, ap = c * N;
      var P = Plot(440, 230, [0, n], [0, fv * 1.1 || 1], 50).axes();
      P.fn(function (t) { var k = t * 12; return i ? c * (Math.pow(1 + i, k) - 1) / i : c * k; }, CSS.c6, 3).fn(function (t) { return c * 12 * t; }, CSS.mu, 2, true);
      $(root, '[data-svg]').innerHTML = P.svg('Ahorro acumulado (verde) y aportado (gris)');
      $(root, '[data-out]').innerHTML = 'Aportas ' + eur(ap, 0) + ' y reúnes <b>' + eur(fv, 0) + '</b> · intereses: <b>' + eur(fv - ap, 0) + '</b>' + (r > 0 ? '<br>Regla del 72: con este interés el capital se duplica en unos ' + E(72 / (r * 100), 1) + ' años.' : ''); }
    else { var q = i ? c * i / (1 - Math.pow(1 + i, -N)) : c / N, tot = q * N;
      $(root, '[data-svg]').innerHTML = svgw(440, 40, '<rect x="10" y="8" width="' + (420 * c / tot) + '" height="24" fill="' + CSS.ac + '" fill-opacity=".6"/><rect x="' + (10 + 420 * c / tot) + '" y="8" width="' + (420 * (tot - c) / tot) + '" height="24" fill="' + CSS.c4 + '" fill-opacity=".6"/>' + T(14, 25, 'capital', CSS.fg, 12, 'start') + T(426, 25, 'intereses', CSS.fg, 12, 'end'));
      $(root, '[data-out]').innerHTML = 'Cuota mensual: <b>' + eur(q) + '</b> durante ' + N + ' meses<br>Total pagado: <b>' + eur(tot) + '</b> · intereses: <b style="color:' + CSS.c4 + '">' + eur(tot - c) + '</b> (' + E((tot / c - 1) * 100, 1) + ' % de lo prestado)' +
        '<br><span class="muted">Sistema francés, sin comisiones. Prueba un 20 % (típico de algunas tarjetas revolving) para ver el efecto.</span>'; } });
};


function bar(lab, v, max, c, u) { var w = Math.max(0, Math.min(100, 100 * v / (max || 1))); return '<div style="display:flex;align-items:center;gap:8px;margin:3px 0"><span style="width:11em;font-size:.92em">' + lab + '</span><span style="flex:1;background:var(--line);border-radius:6px;height:14px;overflow:hidden"><span style="display:block;height:100%;width:' + w.toFixed(1) + '%;background:' + c + '"></span></span><span style="width:6.5em;text-align:right">' + u + '</span></div>'; }

/* · ideas con SCAMPER */
S.scamper = function (root) {
  var P = ['una mochila escolar', 'una bicicleta', 'una tienda de barrio', 'un paseo en kayak por el Mar Menor', 'una botella de agua'];
  var K = [['Sustituir', 'cambia un material o una pieza', ['tela de botellas recicladas', 'cuadro de bambú', 'pago con el móvil y recogida en tienda', 'kayak eléctrico silencioso', 'botella de vidrio retornable']],
    ['Combinar', 'une dos cosas en una', ['mochila con batería para cargar el móvil', 'bici con remolque para la compra', 'tienda y punto de recogida de paquetes', 'kayak más limpieza de plásticos', 'botella con filtro']],
    ['Adaptar', 'copia una idea de otro sector', ['mochila con ruedas como una maleta', 'bici de alquiler por horas como un patinete', 'suscripción semanal de fruta como una plataforma de series', 'ruta guiada con audio como en un museo', 'botella con contador de agua bebida']],
    ['Modificar', 'cambia tamaño, forma o color', ['mochila plegable', 'bici para niños que crece con ellos', 'tienda con horario ampliado', 'kayak doble para familias', 'botella plegable de silicona']],
    ['Otro uso', 'dale un uso distinto', ['mochila que se convierte en cojín', 'bici estática que produce electricidad', 'tienda que organiza catas de productos locales', 'kayak para recoger datos de calidad del agua', 'botella como maceta']],
    ['Eliminar', 'quita algo innecesario', ['mochila sin cremalleras (cierre magnético)', 'bici sin cadena (transmisión por correa)', 'tienda sin bolsas de plástico', 'kayak sin reserva previa', 'botella sin etiqueta de plástico']],
    ['Reordenar', 'cambia el orden o el proceso', ['el cliente diseña la mochila antes de fabricarla', 'primero alquilas, luego compras', 'pides online y pagas al recoger', 'primero aprendes en la orilla y luego navegas', 'llenas en fuentes públicas en vez de comprar']]];
  root.innerHTML += '<div class="ctl">' + sel('p', 'Producto o servicio', P) + sel('k', 'Técnica', K.map(function (k) { return k[0]; })) + '</div><div class="out" data-out></div>';
  wire(root, function () { var p = SV(root, 'p'), k = K[SV(root, 'k')];
    $(root, '[data-out]').innerHTML = '<b>' + k[0] + '</b> (' + k[1] + ') aplicado a ' + esc(P[p]) + ':<br><span style="font-size:1.1em">💡 ' + k[2][p] + '</span><br><span class="muted">SCAMPER es una lista de preguntas para generar ideas. Después hay que comprobar si alguien las necesita y pagaría por ellas.</span>'; });
};
/* · formas jurídicas */
S.forma = function (root) {
  explorador(root, 'Forma jurídica', [
    ['Empresario individual (autónomo)', { s: '1 persona', c: 'no hay mínimo', r: 'ilimitada: responde con su patrimonio personal', p: 'sencillo y barato de empezar', e: 'una peluquería de barrio' }],
    ['Sociedad limitada (SL)', { s: '1 o más socios', c: 'desde 1 € (con reservas obligatorias hasta llegar a 3 000 €)', r: 'limitada al capital aportado', p: 'protege el patrimonio personal; es la más común', e: 'una tienda online de productos de la huerta' }],
    ['Sociedad anónima (SA)', { s: '1 o más accionistas', c: '60 000 €', r: 'limitada al capital aportado', p: 'grandes empresas; acciones transmisibles', e: 'una gran cadena de supermercados' }],
    ['Cooperativa', { s: 'normalmente al menos 3 socios', c: 'el que fijen los estatutos', r: 'limitada al capital aportado', p: 'cada socio, un voto; muy común en la agricultura murciana', e: 'una cooperativa de frutas y hortalizas' }],
    ['Sociedad laboral (SLL)', { s: 'al menos 2 socios', c: 'como una SL', r: 'limitada', p: 'la mayoría del capital es de los trabajadores', e: 'un taller que compran sus empleados' }]
  ], [['s', 'Socios'], ['c', 'Capital mínimo'], ['r', 'Responsabilidad'], ['p', 'Ventaja o rasgo'], ['e', 'Ejemplo']]);
};
/* · presupuesto personal */
S.presupuesto = function (root) {
  root.innerHTML += '<div class="ctl">' + inp('i', 'ingresos al mes (€)', 60) + slider('n', 'necesidades (%)', 0, 100, 5, 40) + slider('c', 'caprichos (%)', 0, 100, 5, 40) + '</div><div class="out" data-out></div>';
  wire(root, function () { var I = num(root, 'i'), n = V(root, 'n'), c = V(root, 'c'), a = 100 - n - c; O(root, 'n', n + ' %'); O(root, 'c', c + ' %');
    var h = bar('necesidades', n, 100, CSS.c2, eur(I * n / 100)) + bar('caprichos', c, 100, CSS.c5, eur(I * c / 100)) + bar('ahorro', Math.max(a, 0), 100, CSS.c6, eur(I * Math.max(a, 0) / 100));
    var msg = a < 0 ? '<b style="color:var(--c4)">Gastas más de lo que ingresas</b>: tendrías que endeudarte. Recorta caprichos.' : (a >= 20 ? '✓ Ahorras al menos el 20 %: buen hábito. En un año reunirías <b>' + eur(I * a / 100 * 12) + '</b>.' : 'Ahorras menos del 20 %. Prueba la regla 50/30/20 (necesidades, caprichos, ahorro).');
    $(root, '[data-out]').innerHTML = h + msg; });
};
/* · lienzo de modelo de negocio */
S.lienzo = function (root) {
  explorador(root, 'Bloque del lienzo (ejemplo: alquiler de kayaks en el Mar Menor)', [
    ['Segmentos de clientes', { q: '¿Para quién creamos valor?', e: 'familias de turistas, grupos de estudiantes, vecinos que quieren hacer deporte' }],
    ['Propuesta de valor', { q: '¿Qué problema resolvemos?', e: 'descubrir el Mar Menor de forma segura y sostenible, con guía e información ambiental' }],
    ['Canales', { q: '¿Cómo llegamos al cliente?', e: 'web de reservas, hoteles de La Manga, oficinas de turismo, colegios' }],
    ['Relación con clientes', { q: '¿Cómo los cuidamos?', e: 'atención personal en la playa, fotos de la ruta, descuentos al repetir' }],
    ['Fuentes de ingresos', { q: '¿Por qué pagan?', e: 'alquiler por horas, rutas guiadas, paquetes para colegios' }],
    ['Recursos clave', { q: '¿Qué necesitamos?', e: 'kayaks, chalecos, local junto a la playa, monitores titulados' }],
    ['Actividades clave', { q: '¿Qué hacemos?', e: 'guiar rutas, mantener el material, formar en seguridad, promocionar' }],
    ['Socios clave', { q: '¿Con quién colaboramos?', e: 'hoteles, ayuntamiento, asociaciones ambientales, aseguradora' }],
    ['Estructura de costes', { q: '¿Qué nos cuesta?', e: 'material (inversión), alquiler del local, sueldos, seguro, publicidad' }]
  ], [['q', 'Pregunta'], ['e', 'Ejemplo']]);
};

})();
