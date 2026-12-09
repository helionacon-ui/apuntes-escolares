/* Simuladores propios de Biología. Se registran en window.AE_SIMS
   y usan los ayudantes de comun/sims.js (window.AE_SIMS_H). */
(function () {
'use strict';
var H = window.AE_SIMS_H, S = window.AE_SIMS; if (!H || !S) return;
var $ = H.$, $$ = H.$$, slider = H.slider, V = H.V, O = H.O, CSS = H.CSS, Plot = H.Plot;
function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
function sel(k, lab, opts, v) { return '<label>' + lab + ' <select data-k="' + k + '">' + opts.map(function (o, i) { return '<option value="' + i + '"' + (i === (v || 0) ? ' selected' : '') + '>' + esc(o) + '</option>'; }).join('') + '</select></label>'; }
function SV(root, k) { return +$(root, '[data-k="' + k + '"]').value; }
function wire(root, calc) { $$(root, 'input,select,textarea').forEach(function (i) { i.addEventListener('input', calc); }); calc(); }
var CHIP = 'display:inline-block;margin:3px 4px;padding:4px 9px;border-radius:8px;border:1.5px solid ';
function chip(t, c, extra) { return '<span style="' + CHIP + c + ';' + (extra || '') + '">' + t + '</span>'; }
function btn(t, attr) { return '<button type="button" class="btn" ' + attr + ' style="margin:4px 6px 4px 0">' + t + '</button>'; }
function note(P, x, y, t, a) { P.s += '<text x="' + P.X(x) + '" y="' + P.Y(y) + '" fill="' + CSS.mu + '" font-size="11" text-anchor="' + (a || 'end') + '">' + t + '</text>'; }
function f1(x) { return (Math.round(x * 10) / 10).toString().replace('.', ','); }

/* explorador genérico: items [[nombre, {campo: texto}]], campos [[clave, etiqueta]] */
function explorador(root, etiqueta, items, campos) {
  root.innerHTML += '<div class="ctl">' + sel('i', etiqueta, items.map(function (x) { return x[0]; })) + '</div><div class="out" data-out></div>';
  wire(root, function () { var it = items[SV(root, 'i')];
    $(root, '[data-out]').innerHTML = '<b style="font-size:1.1em">' + esc(it[0]) + '</b>' + campos.map(function (c) { return it[1][c[0]] ? '<br><b>' + c[1] + ':</b> ' + it[1][c[0]] : ''; }).join(''); });
}

/* 1 · ósmosis */
S.osmosis = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('c', 'NaCl del medio (%)', 0, 5, 0.1, 0.9) + '</div><div data-fig></div><div class="out" data-out></div>';
  wire(root, function () { var c = V(root, 'c'); O(root, 'c', f1(c));
    var t = c < 0.8 ? 'hipo' : (c > 1.0 ? 'hiper' : 'iso');
    var rA = t === 'hipo' ? Math.min(56, 40 + (0.9 - c) * 22) : (t === 'hiper' ? Math.max(26, 40 - (c - 0.9) * 4) : 40);
    var est = t === 'hipo' && c < 0.3;
    var s = '<svg viewBox="0 0 440 150" role="img" aria-label="Glóbulo rojo y célula vegetal en el medio elegido">';
    s += '<rect x="0" y="0" width="440" height="150" rx="10" fill="' + CSS.c6 + '" fill-opacity="' + (0.04 + c * 0.05) + '"/>';
    if (est) s += '<text x="110" y="80" text-anchor="middle" font-size="16" font-weight="700" fill="' + CSS.c4 + '">¡hemólisis!</text>' + [0, 1, 2, 3, 4, 5].map(function (k) { var a = k * 1.05; return '<path d="M' + (110 + 50 * Math.cos(a)) + ',' + (75 + 50 * Math.sin(a)) + ' l' + (8 * Math.cos(a)) + ',' + (8 * Math.sin(a)) + '" stroke="' + CSS.c4 + '" stroke-width="3"/>'; }).join('');
    else s += '<ellipse cx="110" cy="75" rx="' + rA + '" ry="' + (rA * (t === 'hiper' ? 0.8 : 0.62)) + '" fill="' + CSS.c4 + '" fill-opacity=".55" stroke="' + CSS.c4 + '" stroke-width="2"' + (t === 'hiper' ? ' stroke-dasharray="4 3"' : '') + '/>';
    s += '<text x="110" y="140" text-anchor="middle" font-size="12" font-weight="700" fill="' + CSS.fg + '">glóbulo rojo</text>';
    var m = t === 'hiper' ? Math.min(26, 6 + (c - 0.9) * 6) : 4;
    s += '<rect x="250" y="20" width="140" height="100" rx="6" fill="none" stroke="' + CSS.c6 + '" stroke-width="4"/>';
    s += '<rect x="' + (254 + m) + '" y="' + (24 + m) + '" width="' + (132 - 2 * m) + '" height="' + (92 - 2 * m) + '" rx="10" fill="' + CSS.c6 + '" fill-opacity=".35"/>';
    s += '<text x="320" y="140" text-anchor="middle" font-size="12" font-weight="700" fill="' + CSS.fg + '">célula vegetal</text></svg>';
    $(root, '[data-fig]').innerHTML = s;
    var msg = t === 'iso' ? '<b>Medio isotónico.</b> Entra y sale la misma cantidad de agua: las células no cambian. Por eso el suero fisiológico tiene un 0,9 % de NaCl.'
      : t === 'hipo' ? '<b>Medio hipotónico.</b> Hay menos soluto fuera: el agua <b>entra</b> por ósmosis. El glóbulo rojo se hincha' + (est ? ' y estalla (hemólisis)' : ' y puede llegar a estallar') + '; la célula vegetal queda <b>turgente</b>, porque la pared resiste.'
      : '<b>Medio hipertónico.</b> Hay más soluto fuera: el agua <b>sale</b>. El glóbulo rojo se arruga (<b>crenación</b>) y en la célula vegetal la membrana se separa de la pared (<b>plasmólisis</b>). Así se conservan los alimentos en salazón.';
    $(root, '[data-out]').innerHTML = msg; });
};

/* 2 · biomoléculas */
S.biomoleculas = function (root) {
  explorador(root, 'Biomolécula', [
    ['Glucosa', { tipo: 'Glúcido: monosacárido (aldohexosa)', enlace: 'Ninguno entre unidades; en anillo, forma α y β', donde: 'Sangre, savia, frutas', fun: 'Combustible principal de la respiración celular' }],
    ['Ribosa y desoxirribosa', { tipo: 'Glúcido: monosacáridos (aldopentosas)', enlace: 'Forman parte de nucleótidos', donde: 'ARN (ribosa), ADN (desoxirribosa), ATP', fun: 'Estructural en los ácidos nucleicos' }],
    ['Sacarosa', { tipo: 'Glúcido: disacárido (glucosa + fructosa)', enlace: 'O-glucosídico α1→β2; no reductora', donde: 'Caña, remolacha, savia elaborada', fun: 'Transporte de azúcares en la planta; azúcar de mesa' }],
    ['Lactosa', { tipo: 'Glúcido: disacárido (galactosa + glucosa)', enlace: 'O-glucosídico β1→4; reductora', donde: 'Leche', fun: 'Energética; la rompe la lactasa' }],
    ['Almidón', { tipo: 'Glúcido: polisacárido de glucosa (amilosa y amilopectina)', enlace: 'α1→4 y α1→6 en las ramificaciones', donde: 'Semillas, tubérculos (arroz, patata)', fun: 'Reserva energética vegetal' }],
    ['Glucógeno', { tipo: 'Glúcido: polisacárido de glucosa muy ramificado', enlace: 'α1→4 y α1→6 (más ramas que la amilopectina)', donde: 'Hígado y músculo', fun: 'Reserva energética animal' }],
    ['Celulosa', { tipo: 'Glúcido: polisacárido de glucosa', enlace: 'β1→4; cadenas rectas unidas por puentes de H', donde: 'Pared de las células vegetales', fun: 'Estructural; para nosotros es fibra' }],
    ['Triglicérido', { tipo: 'Lípido saponificable: grasa', enlace: 'Éster entre glicerina y 3 ácidos grasos', donde: 'Tejido adiposo, semillas oleaginosas, aceite de oliva', fun: 'Reserva energética, aislante térmico y protector' }],
    ['Fosfolípido', { tipo: 'Lípido saponificable anfipático', enlace: 'Éster; cabeza polar con fosfato', donde: 'Todas las membranas', fun: 'Estructural: forma la bicapa lipídica' }],
    ['Colesterol', { tipo: 'Lípido insaponificable: esteroide', enlace: 'Anillo de esterano', donde: 'Membranas animales, sangre (LDL, HDL)', fun: 'Regula la fluidez de la membrana; precursor de hormonas y de la vitamina D' }],
    ['Hemoglobina', { tipo: 'Proteína globular con estructura cuaternaria (4 cadenas)', enlace: 'Peptídico; grupo hemo con Fe²⁺', donde: 'Glóbulos rojos', fun: 'Transporte de O₂' }],
    ['Colágeno', { tipo: 'Proteína fibrosa', enlace: 'Peptídico; triple hélice', donde: 'Tendones, piel, hueso, cartílago', fun: 'Estructural: resistencia a la tracción' }],
    ['ATP', { tipo: 'Nucleótido (adenina + ribosa + 3 fosfatos)', enlace: 'Enlaces anhídrido entre fosfatos', donde: 'Todas las células', fun: 'Moneda energética: almacena y cede energía' }],
    ['ADN', { tipo: 'Ácido nucleico bicatenario', enlace: 'Fosfodiéster 5′→3′; puentes de H entre bases', donde: 'Núcleo, mitocondrias, cloroplastos; nucleoide bacteriano', fun: 'Guarda y transmite la información genética' }]],
    [['tipo', 'Tipo'], ['enlace', 'Enlace'], ['donde', 'Dónde está'], ['fun', 'Función']]);
};

/* 3 · enzimas */
S.enzima = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('s', '[S] (mM)', 0, 20, 0.5, 4) + slider('t', 'Temperatura (°C)', 0, 80, 1, 37) + slider('p', 'pH', 1, 13, 0.5, 7) + sel('i', 'Inhibidor', ['ninguno', 'competitivo', 'no competitivo']) + '</div><div data-fig></div><div class="out" data-out></div>';
  wire(root, function () { var s = V(root, 's'), T = V(root, 't'), pH = V(root, 'p'), inh = SV(root, 'i');
    O(root, 's', f1(s)); O(root, 't', T); O(root, 'p', f1(pH));
    var fT = T <= 37 ? Math.pow(2, (T - 37) / 10) : Math.max(0, 1 - Math.pow((T - 37) / 18, 2));
    var fP = Math.exp(-Math.pow((pH - 7) / 1.6, 2));
    var Vm = 100 * fT * fP, Km = 2;
    if (inh === 1) Km = 6; if (inh === 2) Vm *= 0.4;
    var v = function (x) { return Vm * x / (Km + x); };
    var P = Plot(440, 210, [0, 20], [0, 110], 30).axes();
    P.fn(function (x) { return 100 * x / (2 + x); }, CSS.mu, 1.5, true).fn(v, CSS.ac, 3).dot(s, v(s), CSS.c4);
    note(P, 19.5, 104, 'discontinua: sin inhibidor, 37 °C, pH 7');
    $(root, '[data-fig]').innerHTML = P.svg('Velocidad de la reacción frente a la concentración de sustrato');
    var lim = fT < 0.05 ? (T > 37 ? 'La enzima está <b>desnaturalizada</b> por el calor.' : 'A tan baja temperatura las moléculas apenas chocan: la enzima casi no trabaja (pero no se destruye).') : (fP < 0.1 ? 'El pH está muy lejos del óptimo: la enzima pierde su forma.' : '');
    $(root, '[data-out]').innerHTML = 'Velocidad: <b>' + f1(v(s)) + ' µmol/min</b> · Vmáx = ' + f1(Vm) + ' · Km = ' + Km + ' mM.<br>' + (inh === 1 ? 'Inhibidor <b>competitivo</b>: compite por el centro activo; con mucho sustrato se recupera la Vmáx, pero Km aumenta. ' : inh === 2 ? 'Inhibidor <b>no competitivo</b>: se une fuera del centro activo; la Vmáx baja aunque añadas sustrato. ' : '') + lim; });
};

/* 4 · complementaria */
S.complementaria = function (root) {
  root.innerHTML += '<div class="ctl"><label>Cadena 5′→3′ <input data-k="sq" value="ATGCCGTTAGCA" style="width:16em;font-family:monospace" maxlength="40"></label></div><div class="out" data-out></div>';
  var C = { A: 'T', T: 'A', G: 'C', C: 'G' }, R = { A: 'U', T: 'A', G: 'C', C: 'G' };
  wire(root, function () { var raw = $(root, '[data-k="sq"]').value.toUpperCase().replace(/[^ATGCU]/g, '');
    if (raw.indexOf('U') >= 0) { $(root, '[data-out]').innerHTML = '✗ Has escrito U: eso es ARN. Para el ADN usa A, T, G y C.'; return; }
    if (!raw) { $(root, '[data-out]').innerHTML = 'Escribe una secuencia con A, T, G y C.'; return; }
    var comp = raw.split('').map(function (b) { return C[b]; }).join('');
    var arn = raw.split('').map(function (b) { return R[b]; }).join('');
    var gc = raw.split('').filter(function (b) { return b === 'G' || b === 'C'; }).length / raw.length * 100;
    var n = { A: 0, T: 0, G: 0, C: 0 }; (raw + comp).split('').forEach(function (b) { n[b]++; });
    var tot = 2 * raw.length;
    $(root, '[data-out]').innerHTML = '<div style="font-family:monospace;font-size:1.05em;line-height:1.7">5′-' + raw + '-3′ <span class="muted">(tu cadena)</span><br>3′-' + comp + '-5′ <span class="muted">(complementaria)</span></div>' +
      'Complementaria escrita 5′→3′: <b style="font-family:monospace">5′-' + comp.split('').reverse().join('') + '-3′</b><br>' +
      'ARN que se obtendría usando tu cadena como molde: <b style="font-family:monospace">5′-' + arn.split('').reverse().join('') + '-3′</b><br>' +
      'G + C: <b>' + f1(gc) + ' %</b> ' + (gc > 55 ? '(cuesta más separar las cadenas)' : '') + '<br>' +
      'En el ADN doble: A ' + f1(n.A / tot * 100) + ' % = T ' + f1(n.T / tot * 100) + ' % · G ' + f1(n.G / tot * 100) + ' % = C ' + f1(n.C / tot * 100) + ' % → se cumple la regla de Chargaff.'; });
};

/* 5 · transporte */
S.transporte = function (root) {
  var SUS = [['O₂', 'p'], ['CO₂', 'p'], ['Etanol, hormonas esteroideas', 'p'], ['Agua', 'a'], ['Glucosa', 'g'], ['Aminoácidos', 'g'], ['Na⁺', 'i'], ['K⁺', 'i'], ['Ca²⁺', 'i'], ['Bacteria entera', 'f'], ['Proteína para secretar', 'x']];
  root.innerHTML += '<div class="ctl">' + sel('s', 'Sustancia', SUS.map(function (x) { return x[0]; })) + sel('g', 'Gradiente', ['a favor (de más a menos concentración)', 'en contra (de menos a más)']) + '</div><div class="out" data-out></div>';
  wire(root, function () { var it = SUS[SV(root, 's')], g = SV(root, 'g'), k = it[1], r;
    if (k === 'f') r = 'Es demasiado grande para cualquier proteína: entra por <b>fagocitosis</b>, una endocitosis en la que la membrana la envuelve formando una vesícula (fagosoma). La hacen macrófagos y neutrófilos. Gasta energía.';
    else if (k === 'x') r = 'Sale en vesículas del aparato de Golgi que se fusionan con la membrana: <b>exocitosis</b>. Gasta energía.';
    else if (g === 1) r = (k === 'i' ? 'Contra gradiente necesita <b>transporte activo primario</b>: una bomba que gasta ATP (por ejemplo, la bomba de Na⁺/K⁺ o la de Ca²⁺).' : k === 'g' ? 'Contra gradiente entra por <b>transporte activo secundario</b>: un cotransportador aprovecha el gradiente de Na⁺ creado por la bomba (así se absorbe la glucosa en el intestino).' : 'Estas moléculas no se transportan activamente: se mueven siempre a favor de su gradiente.');
    else r = (k === 'p' ? 'Es pequeña o liposoluble: atraviesa la bicapa sola por <b>difusión simple</b>. Pasivo, sin gasto de energía.' : k === 'a' ? 'Pasa un poco por la bicapa, pero sobre todo por <b>acuaporinas</b> (canales de agua): es la <b>ósmosis</b>. Pasivo.' : k === 'i' ? 'Los iones tienen carga y no atraviesan la bicapa: usan <b>canales iónicos</b> (difusión facilitada). Pasivo; algunos canales se abren con voltaje o con ligandos.' : 'Es polar y grande: usa un <b>transportador (permeasa)</b> que cambia de forma. Difusión facilitada, pasiva. Se satura si hay mucho soluto.');
    $(root, '[data-out]').innerHTML = '<b>' + esc(it[0]) + '</b>: ' + r; });
};

/* 6 · ciclo: cromosomas y ADN */
S.ciclo = function (root) {
  var MIT = [['G1', 4, 1, 2], ['S (replicando)', 4, '1→2', '2→4'], ['G2', 4, 2, 4], ['Profase', 4, 2, 4], ['Metafase', 4, 2, 4], ['Anafase (en toda la célula)', 8, 1, 4], ['Telofase: cada célula hija', 4, 1, 2]];
  var MEI = [['G1', 4, 1, 2], ['G2', 4, 2, 4], ['Profase I (bivalentes, sobrecruzamiento)', 4, 2, 4], ['Metafase I', 4, 2, 4], ['Anafase I (se separan homólogos)', 4, 2, 4], ['Tras la meiosis I: cada célula', 2, 2, 2], ['Metafase II', 2, 2, 2], ['Anafase II (en cada célula)', 4, 1, 2], ['Gameto', 2, 1, 1]];
  root.innerHTML += '<div class="ctl">' + sel('d', 'División', ['Mitosis', 'Meiosis']) + slider('f', 'Fase', 0, 8, 1, 0) + '</div><div data-fig></div><div class="out" data-out></div>';
  wire(root, function () { var L = SV(root, 'd') ? MEI : MIT, f = Math.min(V(root, 'f'), L.length - 1), it = L[f]; O(root, 'f', f + 1 + '/' + L.length);
    var n = it[1], cr = it[2], s = '<svg viewBox="0 0 440 90" role="img" aria-label="Cromosomas en esta fase">', cols = [CSS.ac, CSS.ac, CSS.c4, CSS.c4, CSS.ac, CSS.ac, CSS.c4, CSS.c4];
    for (var i = 0; i < n; i++) { var x = 30 + i * 50, c = cols[i % cols.length], two = cr === 2 || cr === '1→2';
      s += '<rect x="' + x + '" y="15" width="9" height="56" rx="4" fill="' + c + '"/>' + (two ? '<rect x="' + (x + 11) + '" y="15" width="9" height="56" rx="4" fill="' + c + '" fill-opacity=".7"/><circle cx="' + (x + 10) + '" cy="43" r="5" fill="' + CSS.fg + '"/>' : '<circle cx="' + (x + 4.5) + '" cy="43" r="4" fill="' + CSS.fg + '"/>'); }
    $(root, '[data-fig]').innerHTML = s + '</svg>';
    $(root, '[data-out]').innerHTML = '<b>' + it[0] + '</b><br>Cromosomas: <b>' + n + '</b> · cromátidas por cromosoma: <b>' + cr + '</b> · ADN: <b>' + it[3] + 'c</b><br><span class="muted">Célula con 2n = 4 (dos parejas de homólogos: azul y naranja). «c» es la cantidad de ADN de un juego haploide de cromosomas de una cromátida.</span>'; });
};

/* 7 · respiración y fermentación */
S.respiracion = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('o', 'Organismo', ['Célula muscular humana', 'Levadura', 'Bacteria del yogur (Lactobacillus)']) + sel('x', 'Oxígeno', ['hay oxígeno', 'no hay oxígeno']) + '</div><div class="out" data-out></div>';
  wire(root, function () { var o = SV(root, 'o'), x = SV(root, 'x'), h = '';
    var paso = function (t, d, p, c) { return chip('<b>' + t + '</b> <span class="muted">' + d + '</span><br>' + p, c, 'display:block;margin:6px 0'); };
    h += paso('Glucólisis', 'citosol', 'glucosa → 2 piruvato · <b>+2 ATP</b> · +2 NADH', CSS.ac);
    var aer = x === 0 && o !== 2;
    if (aer) {
      h += paso('Descarboxilación oxidativa', 'matriz mitocondrial', '2 piruvato → 2 acetil-CoA · +2 NADH · +2 CO₂', CSS.c3);
      h += paso('Ciclo de Krebs (2 vueltas)', 'matriz', '+6 NADH · +2 FADH₂ · <b>+2 GTP (ATP)</b> · +4 CO₂', CSS.c4);
      h += paso('Cadena respiratoria + ATP sintasa', 'crestas', '10 NADH × 2,5 + 2 FADH₂ × 1,5 = <b>+28 ATP</b> · O₂ → H₂O', CSS.c5);
      h += '<p><b>Total ≈ 32 ATP por glucosa</b> (30 si el NADH citosólico entra por la lanzadera del glicerol-fosfato). Productos: CO₂ y H₂O.</p>';
    } else {
      var lact = o !== 1;
      h += paso(lact ? 'Fermentación láctica' : 'Fermentación alcohólica', 'citosol', lact ? 'piruvato + NADH → ácido láctico + NAD⁺' : 'piruvato → acetaldehído + CO₂ → etanol (gasta NADH, regenera NAD⁺)', CSS.mu);
      h += '<p><b>Total: 2 ATP por glucosa.</b> ' + (o === 2 ? 'Lactobacillus fermenta aunque haya oxígeno: no tiene cadena respiratoria funcional. Así se hace el yogur.' : lact ? 'Es lo que pasa en el músculo en un esfuerzo intenso. El lactato vuelve al hígado, que lo transforma de nuevo en glucosa.' : 'Así trabajan las levaduras del vino y del pan: el CO₂ es el que hace subir la masa.') + '</p>';
    }
    $(root, '[data-out]').innerHTML = h; });
};

/* 8 · fotosíntesis: factores limitantes */
S.fotosintesis = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('l', 'Luz (% del máximo)', 0, 100, 1, 40) + slider('c', 'CO₂ (ppm)', 100, 1200, 10, 420) + slider('t', 'Temperatura (°C)', 0, 50, 1, 25) + '</div><div data-fig></div><div class="out" data-out></div>';
  wire(root, function () { var L = V(root, 'l'), C = V(root, 'c'), T = V(root, 't'); O(root, 'l', L); O(root, 'c', C); O(root, 't', T);
    var fT = Math.max(0, Math.exp(-Math.pow((T - 27) / 11, 2)));
    var techo = function (c) { return 100 * c / (c + 500) * 1.8 * fT; };
    var vel = function (l, c) { return Math.min(l * 1.2, techo(c)); };
    var P = Plot(440, 210, [0, 100], [0, 110], 30).axes();
    P.fn(function (l) { return vel(l, C); }, CSS.ac, 3).fn(function (l) { return vel(l, Math.min(1200, C * 2)); }, CSS.mu, 1.5, true).dot(L, vel(L, C), CSS.c4);
    note(P, 99, 4, 'discontinua: doble de CO₂');
    $(root, '[data-fig]').innerHTML = P.svg('Velocidad de la fotosíntesis frente a la intensidad de la luz');
    var v = vel(L, C), lim = L * 1.2 < techo(C) ? 'la <b>luz</b>' : (fT < 0.6 ? 'la <b>temperatura</b>' : 'el <b>CO₂</b>');
    $(root, '[data-out]').innerHTML = 'Velocidad: <b>' + f1(v) + '</b> (unidades relativas). Factor limitante ahora: ' + lim + '.' + (T > 40 ? ' Con tanto calor las enzimas, como la RuBisCO, empiezan a desnaturalizarse y la planta cierra los estomas.' : '') + (C < 200 ? ' Con tan poco CO₂ aumenta la fotorrespiración.' : ''); });
};

/* 9 · traductor */
var CODE = (function () { var b = 'UCAG', aa = 'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG', m = {}, k = 0;
  for (var i = 0; i < 4; i++) for (var j = 0; j < 4; j++) for (var l = 0; l < 4; l++) m[b[i] + b[j] + b[l]] = aa[k++]; return m; })();
var NOM = { F: 'Phe', L: 'Leu', S: 'Ser', Y: 'Tyr', C: 'Cys', W: 'Trp', P: 'Pro', H: 'His', Q: 'Gln', R: 'Arg', I: 'Ile', M: 'Met', T: 'Thr', N: 'Asn', K: 'Lys', V: 'Val', A: 'Ala', D: 'Asp', E: 'Glu', G: 'Gly' };
S.traductor = function (root) {
  root.innerHTML += '<div class="ctl"><label>Cadena molde 3′→5′ <input data-k="sq" value="TACAAACCGTTGATT" style="width:16em;font-family:monospace" maxlength="60"></label></div><div class="out" data-out></div>';
  var R = { A: 'U', T: 'A', G: 'C', C: 'G' };
  wire(root, function () { var raw = $(root, '[data-k="sq"]').value.toUpperCase().replace(/[^ATGC]/g, '');
    var m = raw.split('').map(function (b) { return R[b]; }).join(''), i = m.indexOf('AUG'), out = 'ARNm: <b style="font-family:monospace">5′-' + m + '-3′</b><br>';
    if (i < 0) { $(root, '[data-out]').innerHTML = out + '✗ No hay ningún AUG: el ribosoma no encuentra dónde empezar. Recuerda que en el molde debe aparecer TAC.'; return; }
    var cod = [], pep = [], stop = false;
    for (var k = i; k + 3 <= m.length; k += 3) { var c = m.substr(k, 3), a = CODE[c]; cod.push(c); if (a === '*') { stop = true; break; } pep.push(NOM[a]); }
    out += 'Codones desde el AUG: <span style="font-family:monospace">' + cod.join(' · ') + '</span><br>Péptido: <b>' + pep.join('–') + '</b>' + (stop ? ' <span class="muted">(se detiene en ' + cod[cod.length - 1] + ', codón de parada)</span>' : ' <span class="muted">(sin codón de parada: la secuencia sigue)</span>');
    $(root, '[data-out]').innerHTML = out + '<br><span class="muted">Prueba a cambiar la tercera letra de un triplete (mutación quizá silenciosa) o a borrar una letra (desplazamiento del marco de lectura).</span>'; });
};

/* 10 · Punnett */
S.punnett = function (root) {
  var TIPOS = ['Autosómica recesiva (p. ej., fenilcetonuria)', 'Autosómica dominante (p. ej., acondroplasia)', 'Ligada al X recesiva (p. ej., hemofilia, daltonismo)'];
  var GA = ['AA', 'Aa', 'aa'], GX = [['XᴬXᴬ', ['Xᴬ', 'Xᴬ']], ['XᴬXᵃ', ['Xᴬ', 'Xᵃ']], ['XᵃXᵃ', ['Xᵃ', 'Xᵃ']]], GY = [['XᴬY', ['Xᴬ', 'Y']], ['XᵃY', ['Xᵃ', 'Y']]];
  root.innerHTML += '<div class="ctl">' + sel('t', 'Herencia', TIPOS) + '<span data-g></span></div><div data-fig></div><div class="out" data-out></div>';
  function genSel() { var t = SV(root, 't');
    $(root, '[data-g]').innerHTML = t < 2 ? sel('m', 'Madre', GA, 1) + sel('p', 'Padre', GA, 1) : sel('m', 'Madre', GX.map(function (x) { return x[0]; }), 1) + sel('p', 'Padre', GY.map(function (x) { return x[0]; }), 0);
    $$(root, '[data-g] select').forEach(function (s) { s.addEventListener('input', calc); }); }
  function calc() { var t = SV(root, 't'), gm, gp;
    if (t < 2) { gm = GA[SV(root, 'm')].split(''); gp = GA[SV(root, 'p')].split(''); } else { gm = GX[SV(root, 'm')][1]; gp = GY[SV(root, 'p')][1]; }
    var cel = [], s = '<svg viewBox="0 0 300 200" role="img" aria-label="Cuadro de Punnett">';
    gm.forEach(function (a, j) { s += '<text x="' + (130 + j * 70) + '" y="30" text-anchor="middle" font-size="15" font-weight="700" fill="' + CSS.c5 + '">' + a + '</text>'; });
    gp.forEach(function (b, i) { s += '<text x="60" y="' + (75 + i * 70) + '" text-anchor="middle" font-size="15" font-weight="700" fill="' + CSS.ac + '">' + b + '</text>';
      gm.forEach(function (a, j) { var g, enf;
        if (t < 2) { g = [a, b].sort().join(''); enf = t === 0 ? g === 'aa' : g !== 'aa'; }
        else { g = b === 'Y' ? a + 'Y' : [a, b].sort().join(''); enf = b === 'Y' ? a === 'Xᵃ' : g === 'XᵃXᵃ'; }
        cel.push([g, enf, b === 'Y']);
        s += '<rect x="' + (95 + j * 70) + '" y="' + (40 + i * 70) + '" width="70" height="70" fill="' + (enf ? CSS.c4 : CSS.c6) + '" fill-opacity=".16" stroke="' + CSS.mu + '"/><text x="' + (130 + j * 70) + '" y="' + (81 + i * 70) + '" text-anchor="middle" font-size="16" font-weight="700" fill="' + (enf ? CSS.c4 : CSS.c6) + '">' + g + '</text>'; }); });
    $(root, '[data-fig]').innerHTML = s + '</svg>';
    var cnt = {}; cel.forEach(function (c) { cnt[c[0]] = (cnt[c[0]] || 0) + 1; });
    var gen = Object.keys(cnt).map(function (k) { return k + ': ' + cnt[k] + '/4'; }).join(' · '), ne = cel.filter(function (c) { return c[1]; }).length;
    var extra = '';
    if (t === 2) { var v = cel.filter(function (c) { return c[2]; }), m = cel.filter(function (c) { return !c[2]; });
      extra = '<br>Hijos varones afectados: <b>' + v.filter(function (c) { return c[1]; }).length + '/' + v.length + '</b> · hijas afectadas: <b>' + m.filter(function (c) { return c[1]; }).length + '/' + m.length + '</b> · hijas portadoras: <b>' + m.filter(function (c) { return c[0] === 'XᴬXᵃ'; }).length + '/' + m.length + '</b>'; }
    $(root, '[data-out]').innerHTML = 'Genotipos: <b>' + gen + '</b><br>Probabilidad de hijo/a afectado/a: <b>' + ne + '/4</b> (' + ne * 25 + ' %)' + extra; }
  $(root, '[data-k="t"]').addEventListener('input', function () { genSel(); calc(); });
  genSel(); calc();
};

/* 11 · PCR */
S.pcr = function (root) {
  var PASOS = [['Desnaturalización', 95, 'el calor rompe los puentes de hidrógeno y separa las dos cadenas'], ['Hibridación', 55, 'los cebadores se unen a sus secuencias complementarias'], ['Extensión', 72, 'la Taq polimerasa alarga desde los cebadores en sentido 5′→3′']];
  root.innerHTML += '<div class="ctl">' + slider('n', 'Ciclos', 0, 35, 1, 10) + slider('i', 'Moléculas iniciales', 1, 100, 1, 1) + '</div><div class="out" data-out></div><div data-q></div><div class="out" data-r></div>';
  wire(root, function () { var n = V(root, 'n'), i = V(root, 'i'); O(root, 'n', n); O(root, 'i', i);
    var c = i * Math.pow(2, n), txtc = c >= 1e6 ? f1(c / 1e6) + ' millones' : c.toLocaleString('es-ES');
    $(root, '[data-out]').innerHTML = 'Tras <b>' + n + '</b> ciclos: ' + i + ' × 2<sup>' + n + '</sup> = <b>' + txtc + '</b> moléculas (eficacia ideal del 100 %).<br><span class="muted">Cada ciclo dura unos pocos minutos: 30 ciclos caben en una o dos horas.</span>'; });
  var k = 0;
  function preg() { var p = PASOS[k % 3], ops = [95, 55, 72, 37];
    $(root, '[data-q]').innerHTML = '<p><b>Paso ' + (k % 3 + 1) + ' · ' + p[0] + '.</b> ¿A qué temperatura pones el termociclador?</p>' + ops.map(function (t) { return btn(t + ' °C', 'data-t="' + t + '"'); }).join('');
    $$(root, '[data-t]').forEach(function (b) { b.addEventListener('click', function () { var t = +b.getAttribute('data-t');
      $(root, '[data-r]').innerHTML = t === p[1] ? '✓ <b>Bien:</b> ' + p[2] + '.' : '✗ No. ' + (t === 37 ? 'A 37 °C trabajan las enzimas humanas, pero la PCR usa ciclos de temperaturas más altas.' : 'Esa temperatura corresponde a otro paso.') + ' En la ' + p[0].toLowerCase() + ' se usan unos ' + p[1] + ' °C: ' + p[2] + '.';
      if (t === p[1]) { k++; setTimeout(preg, 900); } }); }); }
  preg();
};

/* 12 · respuesta inmunitaria */
S.inmune = function (root) {
  var CAS = [['Primera infección por un virus', 'prim'], ['Segunda infección por el mismo virus', 'sec'], ['Vacuna y dosis de recuerdo', 'vac'], ['Suero (anticuerpos ya hechos)', 'suero']];
  root.innerHTML += '<div class="ctl">' + sel('c', 'Situación', CAS.map(function (x) { return x[0]; })) + '</div><div data-fig></div><div class="out" data-out></div>';
  function onda(t, t0, lag, pico) { var u = t - t0 - lag; return u < 0 ? 0 : pico * (1 - Math.exp(-u / 3)) * Math.exp(-Math.max(0, u - 6) / 14); }
  wire(root, function () { var c = CAS[SV(root, 'c')][1], f, txt;
    if (c === 'prim') { f = function (t) { return onda(t, 0, 6, 22); }; txt = 'Respuesta <b>primaria</b>: los macrófagos y las células dendríticas presentan el antígeno; los linfocitos T CD4 activan a los B, que tardan días en multiplicarse y formar células plasmáticas. Aparecen primero IgM y luego IgG. Se forman <b>células de memoria</b>. Mientras tanto la persona se pone enferma.'; }
    else if (c === 'sec') { f = function (t) { return onda(t, 0, 2, 95); }; txt = 'Respuesta <b>secundaria</b>: las células de memoria reconocen el antígeno enseguida. Los anticuerpos (sobre todo IgG) suben antes, mucho más y durante más tiempo. A menudo ni se notan síntomas.'; }
    else if (c === 'vac') { f = function (t) { return onda(t, 0, 6, 22) + onda(t, 30, 2, 90); }; txt = 'La vacuna provoca una respuesta primaria sin enfermedad y deja memoria; la dosis de recuerdo (día 30) provoca una respuesta secundaria. Es <b>inmunidad artificial activa</b>.'; }
    else { f = function (t) { return t < 0.5 ? 0 : 70 * Math.exp(-(t - 0.5) / 9); }; txt = 'El suero aporta anticuerpos ya hechos: la protección es <b>inmediata</b>, pero desaparece en pocas semanas y <b>no deja memoria</b>. Es <b>inmunidad artificial pasiva</b> (antivenenos, antitoxina tetánica).'; }
    var P = Plot(440, 210, [0, 60], [0, 105], 30).axes(); P.fn(f, CSS.ac, 3); note(P, 1, 100, 'anticuerpos', 'start'); note(P, 59, 4, 'días');
    $(root, '[data-fig]').innerHTML = P.svg('Concentración de anticuerpos a lo largo del tiempo');
    $(root, '[data-out]').innerHTML = txt; });
};
})();
