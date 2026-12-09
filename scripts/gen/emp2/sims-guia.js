/* Simuladores propios de Empresa y Diseño de Modelos de Negocio. Se registran en window.AE_SIMS
   y usan los ayudantes de comun/sims.js (window.AE_SIMS_H). */
(function () {
'use strict';
var H = window.AE_SIMS_H, S = window.AE_SIMS; if (!H || !S) return;
var N = H.N, $ = H.$, $$ = H.$$, slider = H.slider, V = H.V, O = H.O, CSS = H.CSS;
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
var Plot = H.Plot;
function E(v, d) { d = d || 0; var s = Math.abs(v).toFixed(d).split('.'); s[0] = s[0].replace(/\B(?=(\d{3})+(?!\d))/g, ' '); return (v < 0 ? '−' : '') + s.join(','); }
function P(v, d) { return E(v * 100, d === undefined ? 2 : d) + ' %'; }
function num(root, k) { var x = parseFloat(String($(root, '[data-k="' + k + '"]').value).replace(',', '.')); return isFinite(x) ? x : 0; }
function inp(k, lab, v) { return '<label>' + lab + ' <input type="number" data-k="' + k + '" value="' + v + '" style="width:7em"></label>'; }

/* 1 · forma jurídica */
S.formas = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('n', 'Promotores', ['1 persona', '2 personas', '3 o más']) + slider('cap', 'Capital (€)', 0, 100000, 1000, 3000) + sel('r', 'Riesgo', ['Quiero limitarlo', 'Me da igual']) + sel('t', 'Todos trabajarán en la empresa y queréis igual voto', ['No', 'Sí']) + '</div><div class="out" data-out></div>';
  wire(root, function () { var n = SV(root, 'n'), c = V(root, 'cap'), lim = SV(root, 'r') === 0, coop = SV(root, 't') === 1; O(root, 'cap', E(c) + ' €');
    var f, why;
    if (!lim) { f = n === 0 ? 'Empresario individual (autónomo)' : 'Comunidad de bienes'; why = 'Trámites sencillos y sin capital mínimo, pero responsabilidad <b>ilimitada</b>: respondéis con vuestros bienes personales.'; }
    else if (coop && n === 2) { f = 'Cooperativa de trabajo'; why = 'Sois al menos tres, trabajaréis en ella y queréis decidir con un voto por persona. La responsabilidad se limita a lo aportado.'; }
    else if (c >= 60000 && n > 0) { f = 'Sociedad limitada o anónima'; why = 'Con 60 000 € o más podríais crear una <b>S. A.</b> (acciones fáciles de transmitir, pensada para crecer o buscar inversores). Para una pyme suele bastar una <b>S. L.</b>, con menos trámites.'; }
    else { f = 'Sociedad limitada' + (n === 0 ? ' unipersonal' : ''); why = 'Responsabilidad limitada al capital y capital mínimo de 1 €' + (c < 3000 ? '. Ojo: mientras el capital no llegue a 3 000 € hay reglas especiales (reserva obligatoria y responsabilidad de los socios en caso de liquidación).' : '.'); }
    $(root, '[data-out]').innerHTML = '<b style="font-size:1.1em">' + f + '</b><br>' + why + '<p class="muted">Orientación educativa; para crear una empresa real consulta a un punto de atención al emprendedor.</p>'; });
};

/* 2 · DAFO */
S.dafo = function (root) {
  var O4 = ['Fortaleza', 'Debilidad', 'Oportunidad', 'Amenaza'];
  quiz(root, [
    { q: 'Una heladería de Cartagena tiene una receta propia muy valorada en las reseñas.', o: O4, a: 0, why: 'Interna y positiva.' },
    { q: 'Cada vez llegan más cruceros al puerto de Cartagena.', o: O4, a: 2, why: 'Externa y positiva: más clientes potenciales.' },
    { q: 'La empresa depende de un solo proveedor de leche.', o: O4, a: 1, why: 'Interna y negativa: decisión de la empresa.' },
    { q: 'Abre una gran cadena de heladerías en la misma calle.', o: O4, a: 3, why: 'Externa y negativa: nueva competencia.' },
    { q: 'La plantilla está muy formada en atención al cliente.', o: O4, a: 0, why: 'Interna y positiva.' },
    { q: 'Sube el precio de la energía.', o: O4, a: 3, why: 'Externa y negativa: entorno económico.' },
    { q: 'La empresa no tiene web ni redes sociales.', o: O4, a: 1, why: 'Interna y negativa: puede corregirla.' },
    { q: 'Una nueva línea de ayudas regionales para digitalizar pymes.', o: O4, a: 2, why: 'Externa y positiva: entorno político.' }], 'Situación');
};

/* 3 · crecimiento */
S.crecer = function (root) {
  quiz(root, [
    { q: 'Una conservera abre una segunda nave en Molina de Segura con sus propios fondos.', o: ['Crecimiento interno', 'Crecimiento externo'], a: 0, why: 'Invierte en su propia capacidad.' },
    { q: 'Dos cooperativas se unen y crean una nueva con otro nombre; las dos desaparecen.', o: ['Fusión pura', 'Absorción', 'Adquisición', 'Joint venture'], a: 0, why: 'Nace una empresa nueva.' },
    { q: 'Una cadena de supermercados compra la empresa de transporte que le lleva la mercancía a las tiendas.', o: ['Integración vertical', 'Integración horizontal', 'Diversificación', 'Penetración'], a: 0, why: 'Controla otra fase de su cadena de valor (logística).' },
    { q: 'Una empresa de zapatos compra a otra empresa de zapatos competidora.', o: ['Integración vertical', 'Integración horizontal', 'Diversificación', 'Desarrollo de mercados'], a: 1, why: 'Mismo nivel de la cadena.' },
    { q: 'Una empresa de piensos empieza a vender seguros de hogar.', o: ['Diversificación no relacionada', 'Desarrollo de productos', 'Integración vertical', 'Penetración'], a: 0, why: 'Producto y mercado nuevos sin relación: conglomerado.' },
    { q: 'Dos empresas, una murciana y una japonesa, crean una sociedad conjunta para vender en Asia.', o: ['Fusión pura', 'Absorción', 'Joint venture', 'Franquicia'], a: 2, why: 'Empresa conjunta; las dos siguen existiendo.' },
    { q: 'Una heladería permite a otros abrir locales con su marca a cambio de un canon.', o: ['Franquicia', 'Fusión', 'Crecimiento interno', 'Adquisición'], a: 0, why: 'Cooperación: franquiciador y franquiciados.' },
    { q: 'Una empresa compra el 60 % de las acciones de otra, que sigue existiendo como filial.', o: ['Adquisición', 'Fusión pura', 'Absorción', 'Joint venture'], a: 0, why: 'Toma de control: nace un grupo de empresas.' }], 'Caso');
};

/* 4 · elevator pitch */
S.pitch = function (root) {
  var Pt = [['p', 'Problema', 'Cada septiembre las familias gastan mucho en libros que se usan un solo curso.'], ['s', 'Solución', 'Una app para intercambiar libros entre familias del mismo instituto.'],
    ['c', 'Cliente', 'Familias de ESO y Bachillerato de Cartagena.'], ['v', 'Ventaja', 'Es local y gratuita, y ya tenemos 120 familias en la prueba.'], ['a', 'Petición', 'Buscamos que el AMPA nos ayude a darla a conocer.']];
  root.innerHTML += Pt.map(function (x) { return '<label style="display:block;margin:4px 0"><b>' + x[1] + '</b><br><textarea data-k="' + x[0] + '" rows="2" style="width:100%">' + x[2] + '</textarea></label>'; }).join('') + '<div class="out" data-out></div>';
  wire(root, function () { var tot = 0, falta = [];
    Pt.forEach(function (x) { var t = $(root, '[data-k="' + x[0] + '"]').value.trim(); var n = t ? t.split(/\s+/).length : 0; tot += n; if (n < 3) falta.push(x[1].toLowerCase()); });
    var seg = Math.round(tot / 140 * 60);
    var h = '<b>' + tot + ' palabras</b> · unos <b>' + seg + ' s</b> hablando a un ritmo tranquilo (≈ 140 palabras por minuto).<br>';
    h += seg < 20 ? '⚠ Muy corto: quizá falta concretar.' : seg > 75 ? '⚠ Demasiado largo para un ascensor: recorta.' : '✓ Buena duración para un elevator pitch.';
    if (falta.length) h += '<br>⚠ Te falta desarrollar: ' + falta.join(', ') + '.';
    h += '<p class="muted">Truco: termina con una petición concreta y di un dato que demuestre que la idea funciona.</p>';
    $(root, '[data-out]').innerHTML = h; });
};

/* 5 · Canvas */
S.canvas = function (root) {
  var B = ['Segmentos', 'Propuesta de valor', 'Canales', 'Relaciones', 'Ingresos', 'Recursos clave', 'Actividades clave', 'Socios clave', 'Costes'];
  quiz(root, [
    { q: 'Familias con niños pequeños que visitan el centro de Cartagena.', o: B, a: 0, why: 'A quién servimos.' },
    { q: 'Helado artesano sin azúcar añadido, hecho con fruta de la huerta murciana.', o: B, a: 1, why: 'El beneficio que nos hace distintos.' },
    { q: 'Pedidos por la web y reparto a domicilio.', o: B, a: 2, why: 'Cómo llegamos al cliente.' },
    { q: 'Tarjeta de fidelidad: la décima tarrina, gratis.', o: B, a: 3, why: 'Cómo cuidamos la relación.' },
    { q: 'Venta por bola, tarrina y tartas por encargo.', o: B, a: 4, why: 'De dónde viene el dinero.' },
    { q: 'El obrador y la receta propia.', o: B, a: 5, why: 'Lo imprescindible que tenemos.' },
    { q: 'Elaborar el helado cada mañana.', o: B, a: 6, why: 'Lo que hacemos.' },
    { q: 'Una cooperativa de fruta que nos garantiza el suministro.', o: B, a: 7, why: 'Alianza con un proveedor.' },
    { q: 'Alquiler del local, sueldos y materias primas.', o: B, a: 8, why: 'Lo que cuesta el modelo.' }], 'Elemento');
};

/* 6 · tamaño de mercado */
S.mercado = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('pob', 'Población', 1000, 500000, 1000, 40000) + slider('pct', '% interesado', 1, 100, 1, 15) + slider('f', 'Compras al año', 1, 52, 1, 1) + slider('p', 'Precio (€)', 1, 100, .5, 12) + slider('v', 'Mis ventas (uds.)', 0, 20000, 100, 900) + '</div><div class="out" data-out></div>';
  wire(root, function () { var pob = V(root, 'pob'), pct = V(root, 'pct') / 100, f = V(root, 'f'), p = V(root, 'p'), v = V(root, 'v');
    O(root, 'pob', E(pob)); O(root, 'pct', pct * 100 + ' %'); O(root, 'f', f); O(root, 'p', E(p, 2) + ' €'); O(root, 'v', E(v));
    var cli = pob * pct, uds = cli * f, eur = uds * p, cuota = uds ? v / uds : 0;
    $(root, '[data-out]').innerHTML = 'Clientes potenciales = ' + E(pob) + ' × ' + E(pct * 100) + ' % = <b>' + E(cli) + '</b><br>Unidades al año = ' + E(cli) + ' × ' + f + ' = <b>' + E(uds) + '</b><br>Mercado potencial = ' + E(uds) + ' × ' + E(p, 2) + ' € = <b>' + E(eur) + ' €</b><br>Tu cuota = ' + E(v) + ' / ' + E(uds) + ' = <b>' + P(Math.min(cuota, 1), 1) + '</b>' + (cuota > 1 ? '<br>⚠ Vendes más de lo que estimas que compra el mercado: revisa los supuestos.' : '') + barra(Math.min(cuota, 1)); });
};
function barra(x) { return '<div style="height:18px;background:var(--line);border-radius:9px;overflow:hidden;margin:8px 0"><div style="height:100%;width:' + (x * 100).toFixed(1) + '%;background:' + CSS.ac + '"></div></div>'; }

/* 7 · precio */
S.precio = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('c', 'Coste unitario (€)', 1, 200, 1, 20) + slider('m', 'Margen (%)', 0, 90, 1, 40) + sel('iva', 'IVA', ['21 % (general)', '10 % (reducido)', '4 % (superreducido)']) + '</div><div class="out" data-out></div>';
  wire(root, function () { var c = V(root, 'c'), m = V(root, 'm') / 100, iva = [.21, .10, .04][SV(root, 'iva')]; O(root, 'c', c + ' €'); O(root, 'm', Math.round(m * 100) + ' %');
    var p1 = c * (1 + m), p2 = m < 1 ? c / (1 - m) : Infinity;
    $(root, '[data-out]').innerHTML = '<b>Margen sobre coste</b>: p = ' + E(c, 2) + ' × (1 + ' + E(m, 2) + ') = <b>' + E(p1, 2) + ' €</b> → con IVA ' + E(p1 * (1 + iva), 2) + ' €<br><b>Margen sobre precio</b>: p = ' + E(c, 2) + ' / (1 − ' + E(m, 2) + ') = <b>' + E(p2, 2) + ' €</b> → con IVA ' + E(p2 * (1 + iva), 2) + ' €<br>Ganancia por unidad: ' + E(p1 - c, 2) + ' € frente a ' + E(p2 - c, 2) + ' €.<p class="muted">El IVA no es ingreso de la empresa: lo cobra y lo entrega a Hacienda. El tipo depende del producto.</p>'; });
};

/* 8 · coste laboral */
S.coste = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('b', 'Salario bruto anual (€)', 12000, 60000, 500, 24000) + slider('e', 'Cotización empresa (%)', 25, 35, .1, 31) + slider('t', 'Cotización trabajador (%)', 4, 8, .05, 6.5) + slider('i', 'Retención IRPF (%)', 0, 30, .5, 12) + '</div><div class="out" data-out></div>';
  wire(root, function () { var b = V(root, 'b'), e = V(root, 'e') / 100, t = V(root, 't') / 100, i = V(root, 'i') / 100;
    O(root, 'b', E(b) + ' €'); O(root, 'e', E(e * 100, 1) + ' %'); O(root, 't', E(t * 100, 2) + ' %'); O(root, 'i', E(i * 100, 1) + ' %');
    var ce = b * e, coste = b + ce, ded = b * (t + i), neto = b - ded;
    var w = function (x) { return (x / coste * 100).toFixed(1) + '%'; };
    $(root, '[data-out]').innerHTML = '<div style="display:flex;height:30px;border-radius:8px;overflow:hidden;margin:8px 0;color:#fff;font-size:12px"><div style="width:' + w(neto) + ';background:' + CSS.c6 + ';display:flex;align-items:center;justify-content:center">neto</div><div style="width:' + w(ded) + ';background:' + CSS.c5 + ';display:flex;align-items:center;justify-content:center">ret.</div><div style="width:' + w(ce) + ';background:' + CSS.c4 + ';display:flex;align-items:center;justify-content:center">SS empresa</div></div>' +
      'Coste laboral = ' + E(b) + ' + ' + E(ce) + ' = <b>' + E(coste) + ' €/año</b><br>Salario neto = ' + E(b) + ' − ' + E(ded) + ' = <b>' + E(neto) + ' €/año</b><br>De cada 100 € que paga la empresa, el trabajador recibe <b>' + E(neto / coste * 100, 1) + ' €</b>.<p class="muted">Porcentajes aproximados: los reales dependen del contrato, la actividad y la situación personal.</p>'; });
};

/* 9 · umbral de rentabilidad */
S.umbral = function (root) {
  root.innerHTML += '<div class="ctl">' + slider('cf', 'Costes fijos (€)', 1000, 50000, 500, 18000) + slider('p', 'Precio (€)', .5, 10, .1, 3) + slider('cv', 'Coste variable (€)', 0, 9, .1, 1.2) + slider('q', 'Cantidad vendida', 0, 30000, 500, 14000) + '</div><div data-svg></div><div class="out" data-out></div>';
  wire(root, function () { var cf = V(root, 'cf'), p = V(root, 'p'), cv = V(root, 'cv'), q = V(root, 'q');
    O(root, 'cf', E(cf) + ' €'); O(root, 'p', E(p, 2) + ' €'); O(root, 'cv', E(cv, 2) + ' €'); O(root, 'q', E(q));
    var mc = p - cv, qs = mc > 0 ? cf / mc : Infinity, B = mc * q - cf, qm = 30000, ym = Math.max(p * qm, cf + cv * qm);
    var G = Plot(420, 240, [0, qm], [0, ym], 34).axes();
    G.fn(function (x) { return p * x; }, CSS.ac).fn(function (x) { return cf + cv * x; }, CSS.c4).fn(function () { return cf; }, CSS.c3, 2, true);
    if (isFinite(qs) && qs <= qm) G.dot(qs, p * qs, CSS.c5);
    if (q <= qm) G.seg(q, 0, q, ym, CSS.mu, 1.5, true);
    $(root, '[data-svg]').innerHTML = G.svg('Ingresos y costes totales');
    $(root, '[data-out]').innerHTML = '<span style="color:' + CSS.ac + '">■</span> ingresos · <span style="color:' + CSS.c4 + '">■</span> costes totales · <span style="color:' + CSS.c3 + '">■</span> costes fijos<br>Margen de contribución = ' + E(p, 2) + ' − ' + E(cv, 2) + ' = <b>' + E(mc, 2) + ' €</b><br>' +
      (mc > 0 ? 'Punto muerto Q* = ' + E(cf) + ' / ' + E(mc, 2) + ' = <b>' + E(Math.ceil(qs - 1e-9)) + ' unidades</b> (' + E(qs * p) + ' € de ventas)' : '⚠ El precio no cubre el coste variable: nunca habrá beneficio.') +
      '<br>Con ' + E(q) + ' unidades: beneficio = ' + E(mc, 2) + ' × ' + E(q) + ' − ' + E(cf) + ' = <b style="color:' + (B >= 0 ? CSS.c6 : CSS.c5) + '">' + E(B) + ' €</b>'; });
};

/* 10 · VAN, TIR, payback */
S.van = function (root) {
  root.innerHTML += '<div class="ctl">' + inp('d', 'Desembolso D', 50000) + inp('q1', 'Q₁', 20000) + inp('q2', 'Q₂', 25000) + inp('q3', 'Q₃', 15000) + slider('k', 'k (%)', 0, 20, .5, 5) + '</div><div class="out" data-out></div>';
  wire(root, function () { var d = num(root, 'd'), Q = [num(root, 'q1'), num(root, 'q2'), num(root, 'q3')], k = V(root, 'k') / 100; O(root, 'k', E(k * 100, 1) + ' %');
    var van = function (r) { return -d + Q.reduce(function (s, q, t) { return s + q / Math.pow(1 + r, t + 1); }, 0); };
    var v = van(k), det = Q.map(function (q, t) { return '(' + E(q) + '/' + E(1 + k, 3) + (t ? '<sup>' + (t + 1) + '</sup>' : '') + ' = ' + E(q / Math.pow(1 + k, t + 1), 2) + ')'; });
    var tir = null; if (van(0) > 0 && van(5) < 0) { var a = 0, b = 5; for (var i = 0; i < 80; i++) { var m = (a + b) / 2; if (van(m) > 0) a = m; else b = m; } tir = a; } else if (van(0) <= 0 && Q.some(function (q) { return q > 0; })) tir = -1;
    var acc = 0, pb = null; for (var t = 0; t < 3; t++) { if (acc + Q[t] >= d && Q[t] > 0) { pb = t + (d - acc) / Q[t]; break; } acc += Q[t]; }
    var pbs = pb === null ? 'no se recupera en 3 años' : Math.floor(pb) + ' años y ' + E((pb - Math.floor(pb)) * 12, 1) + ' meses';
    $(root, '[data-out]').innerHTML = 'VAN = −' + E(d) + ' + ' + det.join(' + ') + ' = <b style="color:' + (v >= 0 ? CSS.c6 : CSS.c5) + '">' + E(v, 2) + ' €</b><br>' +
      'TIR = <b>' + (tir === null ? '—' : tir < 0 ? 'negativa o 0' : P(tir, 2)) + '</b>' + (tir !== null && tir >= 0 ? (tir > k ? ' > k: se acepta' : ' ≤ k: se rechaza') : '') + '<br>Plazo de recuperación: <b>' + pbs + '</b><br>' +
      (v >= 0 ? '✓ La inversión crea valor con este coste del dinero.' : '✗ Con este coste del dinero, la inversión destruye valor.') + '<p class="muted">Sube k y observa: el VAN baja y se hace cero justo cuando k = TIR.</p>'; });
};

/* 11 · masas patrimoniales */
S.masas = function (root) {
  var M = ['Activo no corriente', 'Existencias', 'Realizable', 'Disponible', 'Patrimonio neto', 'Pasivo no corriente', 'Pasivo corriente'];
  quiz(root, [
    { q: 'Furgoneta de reparto.', o: M, a: 0, why: 'Inmovilizado material (elementos de transporte).' },
    { q: 'Mercaderías en el almacén.', o: M, a: 1, why: 'Existencias.' },
    { q: 'Clientes que pagarán dentro de 60 días.', o: M, a: 2, why: 'Derecho de cobro a corto.' },
    { q: 'Dinero en la cuenta del banco.', o: M, a: 3, why: 'Disponible.' },
    { q: 'Capital social aportado por los socios.', o: M, a: 4, why: 'Financiación propia.' },
    { q: 'Préstamo bancario a devolver en 5 años.', o: M, a: 5, why: 'Deuda a más de un año.' },
    { q: 'Proveedores de mercaderías.', o: M, a: 6, why: 'Deuda comercial a corto.' },
    { q: 'Aplicaciones informáticas.', o: M, a: 0, why: 'Inmovilizado intangible.' },
    { q: 'Reservas.', o: M, a: 4, why: 'Beneficios no repartidos.' },
    { q: 'Hacienda Pública acreedora.', o: M, a: 6, why: 'Impuestos pendientes de pagar a corto.' },
    { q: 'Caja (efectivo).', o: M, a: 3, why: 'Disponible.' },
    { q: 'Deudores (no clientes) a corto plazo.', o: M, a: 2, why: 'Realizable.' }], 'Elemento');
};

/* 12 · ratios */
S.ratios = function (root) {
  root.innerHTML += '<div class="ctl">' + inp('anc', 'ANC', 155000) + inp('ex', 'Existencias', 25000) + inp('re', 'Realizable', 18000) + inp('di', 'Disponible', 12000) + inp('pn', 'PN', 140000) + inp('pnc', 'PNC', 40000) + inp('pc', 'PC', 30000) + inp('baii', 'BAII', 21000) + inp('bn', 'BN', 13650) + '</div><div class="out" data-out></div>';
  wire(root, function () { var g = function (k) { return num(root, k); };
    var ac = g('ex') + g('re') + g('di'), A = g('anc') + ac, pas = g('pnc') + g('pc'), pn = g('pn'), cuad = Math.abs(A - pn - pas) < 0.5;
    var fm = ac - g('pc'), liq = ac / g('pc'), tes = (g('re') + g('di')) / g('pc'), dis = g('di') / g('pc'), gar = A / pas, end = pas / (pn + pas), re = g('baii') / A, rf = g('bn') / pn;
    var row = function (n, v, ok, txt) { return '<tr><td>' + n + '</td><td><b>' + v + '</b></td><td>' + (ok ? '✓ ' : '⚠ ') + txt + '</td></tr>'; };
    var h = (cuad ? '' : '<p>⚠ El balance no cuadra: activo ' + E(A) + ' € frente a PN + pasivo ' + E(pn + pas) + ' €.</p>') + '<table class="tabla"><tr><th>Indicador</th><th>Valor</th><th>Lectura</th></tr>' +
      row('Fondo de maniobra', E(fm) + ' €', fm > 0, fm > 0 ? 'puede atender las deudas a corto' : 'desequilibrio a corto') +
      row('Liquidez', E(liq, 2), liq >= 1.5 && liq <= 2.5, liq < 1.5 ? 'baja' : liq > 2.5 ? 'alta: recursos ociosos' : 'adecuada') +
      row('Tesorería', E(tes, 2), tes >= .8 && tes <= 1.3, tes < .8 ? 'baja' : tes > 1.3 ? 'alta' : 'adecuada') +
      row('Disponibilidad', E(dis, 2), dis >= .1 && dis <= .3, dis < .1 ? 'poco efectivo' : dis > .3 ? 'efectivo ocioso' : 'adecuada') +
      row('Garantía', E(gar, 2), gar >= 1.5, pn < 0 ? 'quiebra técnica' : gar < 1.5 ? 'baja' : 'buena solvencia') +
      row('Endeudamiento', E(end, 2), end >= .35 && end <= .65, end < .35 ? 'muy bajo: puede endeudarse más' : end > .65 ? 'excesivo' : 'equilibrado') +
      row('R. económica', P(re), re > 0.05, re > 0.05 ? 'los activos rinden' : 'rendimiento bajo') +
      row('R. financiera', P(rf), rf > 0.05, rf > 0.05 ? 'buena para los socios' : 'baja para los socios') + '</table>';
    var med = [];
    if (fm <= 0 || liq < 1.5) med.push('ampliar capital o pasar deuda a largo plazo; reducir existencias; cobrar antes');
    if (end > .65) med.push('reducir deudas: ampliar capital o no repartir dividendos');
    if (dis > .3) med.push('invertir parte del efectivo ocioso');
    if (re <= .05) med.push('mejorar margen (precios, costes) o rotación (vender más con los mismos activos)');
    h += '<p><b>Medidas:</b> ' + (med.length ? med.join('; ') + '.' : 'la situación es buena; mantener la política actual.') + '</p><p class="muted">Los valores orientativos dependen del sector.</p>';
    $(root, '[data-out]').innerHTML = h; });
};

})();
