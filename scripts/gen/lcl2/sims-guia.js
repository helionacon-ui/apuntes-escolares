/* Simuladores propios de Lengua Castellana y Literatura II. Se registran en window.AE_SIMS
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

/* 1 · registro */
S.registro = function (root) {
  var SIT = [
    ['Pedir más plazo para un trabajo', [
      ['Profe, q no me da tiempo, déjame hasta el lunes porfa', 'abreviaturas, tuteo, «porfa», sin saludo'],
      ['Oye, ¿me dejas entregarlo el lunes? Es que voy fatal de tiempo.', 'tuteo, «oye», «voy fatal»: coloquial'],
      ['Hola, ¿podría entregar el trabajo el lunes? He tenido varios exámenes esta semana.', 'cortesía con condicional, motivo claro'],
      ['Estimada profesora: le escribo para solicitarle una prórroga hasta el lunes para la entrega del trabajo, debido a la coincidencia de varios exámenes. Agradezco de antemano su comprensión.', 'saludo formal, usted, léxico preciso, cierre']]],
    ['Quejarse del autobús al instituto', [
      ['El bus llega tarde siempre, es un asco y paso de todo', 'expresiones despectivas, generalización, sin propuesta'],
      ['Tío, el autobús llega tardísimo todos los días, ¡qué rollo!', 'vocativo «tío», intensificadores, exclamación'],
      ['El autobús de la línea 44 suele llegar con veinte minutos de retraso y perdemos la primera clase.', 'dato concreto y consecuencia'],
      ['Por la presente, los alumnos usuarios de la línea 44 desean comunicar que el servicio acumula retrasos de unos veinte minutos, lo que les impide asistir a la primera sesión. Solicitamos que se revise el horario.', 'fórmula de escrito oficial, tercera persona, petición']]],
    ['Invitar a un acto de fin de curso', [
      ['Venid a la fiesta q va a estar to guapa', 'abreviatura, vulgarismo «to»'],
      ['¡Venid el viernes a la fiesta de fin de curso, que va a estar genial!', 'imperativo, exclamación, «genial»'],
      ['Os invitamos a la fiesta de fin de curso, el viernes a las 19:00 en el patio.', 'información completa, tono neutro'],
      ['La dirección del centro tiene el placer de invitarles al acto de clausura del curso, que se celebrará el viernes a las 19:00 en el patio del instituto.', 'fórmula protocolaria, usted, tercera persona']]]];
  var NIV = ['vulgar / descuidado', 'coloquial', 'estándar', 'formal'];
  root.innerHTML += '<div class="ctl">' + sel('s', 'Situación', SIT.map(function (x) { return x[0]; })) + slider('n', 'formalidad', 0, 3, 1, 3) + '</div><div class="out" data-out></div>';
  wire(root, function () { var s = SIT[SV(root, 's')], n = V(root, 'n'), m = s[1][n]; O(root, 'n', NIV[n]);
    var col = [CSS.c4, CSS.c3, CSS.c6, CSS.ac][n];
    $(root, '[data-out]').innerHTML = '<p style="border-left:5px solid ' + col + ';padding:6px 12px;font-size:1.05em">' + esc(m[0]) + '</p><b>Rasgos:</b> ' + esc(m[1]) + '<br>' + (n === 3 ? '✓ Adecuado para un escrito a una institución o a una persona a la que tratas de usted.' : n === 2 ? '✓ Adecuado en la mayoría de situaciones escritas cotidianas.' : n === 1 ? 'Adecuado solo con amigos o familia.' : '✗ Inadecuado casi siempre por escrito: cuida la ortografía y el léxico.'); });
};

/* 2 · resumen */
S.resumen = function (root) {
  var ORIG = 'Durante décadas, el Mar Menor fue la postal perfecta del verano murciano: aguas tranquilas, poco profundas y templadas, donde generaciones enteras aprendieron a nadar. Hoy esa imagen convive con otra muy distinta, la de miles de peces muertos en la orilla de Lo Pagán. La laguna no ha enfermado de repente; lleva años recibiendo nitratos de la agricultura intensiva del Campo de Cartagena, aguas residuales y la presión de un urbanismo que la rodeó de cemento. Se suele decir que el problema es demasiado complejo para resolverlo. Sin embargo, la ciencia lleva tiempo señalando qué hay que hacer: reducir los vertidos en origen, recuperar los humedales que actuaban como filtro y vigilar de forma continua la calidad del agua. Lo que ha faltado no es conocimiento, sino voluntad y coordinación entre administraciones. En 2022 el Mar Menor se convirtió en el primer ecosistema europeo con personalidad jurídica propia. La ley es un paso simbólico importante, pero los símbolos no oxigenan el agua. Si queremos que nuestros hijos aprendan a nadar en la laguna, habrá que pasar de las palabras a los hechos.';
  function pal(t) { return t.toLowerCase().replace(/[^a-záéíóúüñ0-9\s]/g, ' ').split(/\s+/).filter(Boolean); }
  var P0 = pal(ORIG), grams = {}; for (var i = 0; i + 5 < P0.length; i++) grams[P0.slice(i, i + 6).join(' ')] = 1;
  root.innerHTML += '<p class="muted">Texto: «El Mar Menor» (' + P0.length + ' palabras), en el apartado «A fondo».</p><textarea data-k="t" rows="6" style="width:100%;font:inherit;padding:8px" placeholder="Escribe aquí tu resumen…"></textarea><div class="out" data-out></div>';
  wire(root, function () { var t = $(root, '[data-k="t"]').value, p = pal(t), n = p.length, r = n / P0.length, avisos = [];
    if (!n) { $(root, '[data-out]').innerHTML = 'Empieza a escribir. Objetivo: entre ' + Math.round(P0.length / 4) + ' y ' + Math.round(P0.length / 3) + ' palabras.'; return; }
    if (/\bel autor (dice|cuenta|habla|explica)|\bel texto (dice|habla)/i.test(t)) avisos.push('Evita «el autor dice» o «el texto habla de»: resume directamente las ideas.');
    if (/\b(yo|creo|pienso|opino|me parece)\b/i.test(t)) avisos.push('Hay marcas de opinión personal: el resumen debe ser objetivo.');
    var cop = 0; for (var i = 0; i + 5 < p.length; i++) if (grams[p.slice(i, i + 6).join(' ')]) cop++;
    if (cop) avisos.push('Hay ' + cop + ' secuencia(s) de seis palabras copiadas del original: reformula con tus palabras.');
    if (!/(sin embargo|pero|aunque|por ello|por eso|por tanto|en conclusión|así|además|no obstante)/i.test(t) && n > 25) avisos.push('Añade conectores para enlazar las ideas.');
    var ok = r >= .2 && r <= .38, barra = '<div style="height:14px;background:var(--line);border-radius:7px;overflow:hidden;margin:6px 0"><div style="height:14px;width:' + Math.min(100, r * 100 / .5) + '%;background:' + (ok ? CSS.c6 : CSS.c4) + '"></div></div>';
    $(root, '[data-out]').innerHTML = '<b>' + n + ' palabras</b> (' + N(100 * r, 0) + ' % del original) ' + barra + (ok ? '✓ Extensión adecuada.' : r < .2 ? 'Te has quedado corto: ¿falta alguna idea principal?' : 'Demasiado largo: quédate con lo esencial.') + (avisos.length ? '<ul><li>' + avisos.join('</li><li>') + '</li></ul>' : '<br>✓ Sin errores típicos detectados.'); });
};

/* 3 · argumentos */
S.argumentos = function (root) {
  var T = ['autoridad', 'datos', 'ejemplo', 'causa-efecto', 'analogía', 'refutación', 'falacia ad hominem', 'falso dilema'];
  var it = [
    ['«Como explicó la catedrática de Ecología, sin humedales no hay filtro natural».', 0, 'Se apoya en el prestigio de una experta.'],
    ['«Tres de cada cuatro jóvenes duermen menos de ocho horas entre semana».', 1, 'Aporta una cifra.'],
    ['«Basta mirar lo que ocurrió en la rambla de Benipila tras la última DANA».', 2, 'Usa un caso concreto como prueba.'],
    ['«Si seguimos asfaltando el campo, el agua de lluvia no tendrá dónde filtrarse».', 3, 'Relaciona una causa con su consecuencia.'],
    ['«Un instituto sin biblioteca es como un hospital sin farmacia».', 4, 'Compara dos realidades para trasladar la conclusión.'],
    ['«Hay quien dice que leer en papel ya no sirve; sin embargo, la memoria funciona mejor con el texto impreso».', 5, 'Presenta la postura contraria para rebatirla.'],
    ['«¿Cómo vamos a hacerle caso si ni siquiera terminó la carrera?».', 6, 'Ataca a la persona, no a su idea.'],
    ['«O prohibimos los coches en el centro o la ciudad será irrespirable».', 7, 'Plantea solo dos opciones cuando hay más.']];
  quiz(root, it.map(function (x) { return { q: x[0], o: T, a: x[1], why: x[2] }; }), 'Fragmento');
};

/* 4 · cohesión */
S.cohesion = function (root) {
  var SEG = [['Durante décadas, '], ['el Mar Menor', 'Núcleo temático: el referente principal del texto.', 'ac'], [' fue '], ['la postal perfecta', 'Metáfora; inicia el campo asociativo del verano (postal, nadar).', 'c3'], [' del verano murciano. Hoy '], ['esa imagen', 'Anáfora: «esa» remite a «la postal perfecta».', 'c4'], [' convive con otra muy distinta. '], ['La laguna', 'Sinonimia contextual: sustituye a «el Mar Menor» y evita la repetición.', 'c6'], [' lleva años recibiendo '], ['nitratos', 'Campo semántico de la contaminación (nitratos, vertidos, aguas residuales).', 'c5'], [' y aguas residuales. '], ['Sin embargo', 'Conector de oposición: introduce la refutación.', 'c3'], [', la ciencia sabe qué hay que hacer: reducir los '], ['vertidos', 'Campo semántico de la contaminación; recurrencia léxica del tema.', 'c5'], ['. Si '], ['queremos', 'Deixis personal: primera persona del plural inclusiva (autor + lectores).', 'c4'], [' que '], ['nuestros', 'Deixis personal inclusiva: implica al lector.', 'c4'], [' hijos aprendan a nadar en '], ['la laguna', 'Repetición léxica que cierra el texto volviendo al tema.', 'c6'], [', habrá que pasar de las palabras a los hechos.']];
  var C = { ac: CSS.ac, c3: CSS.c3, c4: CSS.c4, c5: CSS.c5, c6: CSS.c6 };
  root.innerHTML += '<p style="line-height:2;font-size:1.05em" data-t>' + SEG.map(function (s, i) { return s[1] ? '<span data-i="' + i + '" style="cursor:pointer;border-bottom:3px solid ' + C[s[2]] + ';padding:1px 2px">' + esc(s[0]) + '</span>' : esc(s[0]); }).join('') + '</p><div class="out" data-out>Pulsa una palabra subrayada.</div>';
  $$(root, '[data-i]').forEach(function (e) { e.addEventListener('click', function () { var s = SEG[+e.getAttribute('data-i')]; $$(root, '[data-i]').forEach(function (x) { x.style.background = ''; }); e.style.background = 'var(--line)'; $(root, '[data-out]').innerHTML = '<b>«' + esc(s[0]) + '»</b>: ' + s[1]; }); });
};

/* 5 · palabras */
S.palabras = function (root) {
  var W = [
    ['inmortalidad', [['in', 'p'], ['mort', 'l'], ['al', 's'], ['idad', 's']], 'Derivada (prefijo y sufijos sobre «mort-»).', 'muerte, mortal, morir, mortífero'],
    ['sacacorchos', [['saca', 'l'], ['corch', 'l'], ['o', 'f'], ['s', 'f']], 'Compuesta: verbo + sustantivo.', 'sacar, corcho'],
    ['entristecer', [['en', 'p'], ['trist', 'l'], ['ec', 's'], ['er', 'f']], 'Parasintética: no existen «entriste» ni «tristecer».', 'triste, tristeza, tristón'],
    ['panaderas', [['pan', 'l'], ['ad', 'i'], ['er', 's'], ['a', 'f'], ['s', 'f']], 'Derivada con interfijo -ad-.', 'pan, panecillo, empanada'],
    ['sietemesino', [['siete', 'l'], ['mes', 'l'], ['in', 's'], ['o', 'f']], 'Parasintética por composición y derivación: no existen «sietemés» ni «mesino».', 'mes, mensual, semestre'],
    ['aterrizaje', [['a', 'p'], ['terr', 'l'], ['iz', 's'], ['aje', 's']], 'Derivada de «aterrizar», que es parasintética.', 'tierra, terreno, enterrar'],
    ['bocadillería', [['boc', 'l'], ['ad', 's'], ['ill', 's'], ['er', 's'], ['ía', 's']], 'Derivada: sufijos encadenados (boca → bocado → bocadillo → bocadillería).', 'boca, bocado, bocazas'],
    ['agridulce', [['agr', 'l'], ['i', 'i'], ['dulce', 'l']], 'Compuesta con vocal de enlace -i-.', 'agrio, dulce'],
    ['ovni', [['ovni', 'l']], 'Acrónimo lexicalizado (objeto volador no identificado).', 'ovnis'],
    ['casica', [['cas', 'l'], ['ic', 's'], ['a', 'f']], 'Derivada con sufijo apreciativo diminutivo -ic-, típico de Murcia.', 'casa, casero, caserío']];
  var TC = { l: [CSS.ac, 'lexema'], p: [CSS.c4, 'prefijo'], s: [CSS.c6, 'sufijo'], f: [CSS.c3, 'morfema flexivo'], i: [CSS.mu, 'interfijo / vocal de enlace'] };
  root.innerHTML += '<div class="ctl">' + sel('w', 'Palabra', W.map(function (w) { return w[0]; })) + '</div><div data-svg style="font-size:1.3em;margin:10px 0"></div><div class="out" data-out></div>';
  wire(root, function () { var w = W[SV(root, 'w')];
    $(root, '[data-svg]').innerHTML = w[1].map(function (p) { return chip('<b style="color:' + TC[p[1]][0] + '">' + p[0] + '</b>', TC[p[1]][0]); }).join('<span class="muted">+</span>');
    $(root, '[data-out]').innerHTML = w[1].map(function (p) { return '<b>' + p[0] + '</b>: ' + TC[p[1]][1]; }).join(' · ') + '<br><b>Formación:</b> ' + w[2] + '<br><b>Familia léxica:</b> ' + w[3]; });
};

/* 6 · morfología */
S.morfo = function (root) {
  var O_ = [
    [['Los', 'determinante artículo', 'masc. pl.'], ['peces', 'sustantivo común, concreto, contable', 'masc. pl.'], ['muertos', 'adjetivo (participio adjetivado)', 'masc. pl.'], ['aparecieron', 'verbo', '3.ª pl., pret. perfecto simple, indicativo, perfectivo, activa'], ['ayer', 'adverbio', 'de tiempo'], ['en', 'preposición', 'invariable'], ['la', 'determinante artículo', 'fem. sg.'], ['orilla', 'sustantivo común', 'fem. sg.']],
    [['Nadie', 'pronombre indefinido', 'invariable'], ['se', 'pronombre personal átono', '3.ª persona, variante de «le» (dativo)'], ['lo', 'pronombre personal átono', '3.ª persona, masc./neutro sg., acusativo'], ['había', 'verbo auxiliar', '3.ª sg., pret. pluscuamperfecto, indicativo'], ['contado', 'verbo (participio)', 'forma parte del tiempo compuesto']],
    [['Creo', 'verbo', '1.ª sg., presente, indicativo'], ['que', 'conjunción subordinante completiva', 'invariable'], ['el', 'determinante artículo', 'masc. sg.'], ['libro', 'sustantivo común', 'masc. sg.'], ['que', 'pronombre relativo', 'antecedente «libro»'], ['me', 'pronombre personal átono', '1.ª sg., dativo'], ['prestaste', 'verbo', '2.ª sg., pret. perfecto simple, indicativo'], ['es', 'verbo copulativo', '3.ª sg., presente, indicativo'], ['mejor', 'adjetivo', 'comparativo de superioridad de «bueno»']],
    [['Lo', 'artículo neutro', 'sustantiva al adjetivo'], ['importante', 'adjetivo sustantivado', 'invariable en género, sg.'], ['es', 'verbo copulativo', '3.ª sg., presente, indicativo'], ['participar', 'verbo (infinitivo)', 'forma no personal']]];
  var CATS = ['sustantivo', 'adjetivo', 'determinante', 'pronombre', 'verbo', 'adverbio', 'preposición', 'conjunción', 'artículo'];
  root.innerHTML += '<div class="ctl">' + sel('o', 'Oración', O_.map(function (o) { return o.map(function (w) { return w[0]; }).join(' '); })) + '<label><input type="checkbox" data-k="r"> modo reto</label></div><div data-w style="font-size:1.2em;margin:10px 0"></div><div class="out" data-out>Pulsa una palabra.</div>';
  function draw() { var o = O_[SV(root, 'o')], reto = $(root, '[data-k="r"]').checked;
    $(root, '[data-w]').innerHTML = o.map(function (w, i) { return '<button type="button" class="btn" data-i="' + i + '" style="margin:3px">' + esc(w[0]) + '</button>'; }).join('');
    $(root, '[data-out]').innerHTML = reto ? 'Modo reto: pulsa una palabra y elige su categoría.' : 'Pulsa una palabra.';
    $$(root, '[data-i]').forEach(function (b) { b.addEventListener('click', function () { var w = o[+b.getAttribute('data-i')];
      if (!reto) { $(root, '[data-out]').innerHTML = '<b>' + esc(w[0]) + '</b>: ' + w[1] + ' · <span class="muted">' + w[2] + '</span>'; return; }
      $(root, '[data-out]').innerHTML = '<b>' + esc(w[0]) + '</b>: ¿qué es? ' + CATS.map(function (c, j) { return btn(c, 'data-c="' + j + '"'); }).join('');
      $$(root, '[data-c]').forEach(function (cb) { cb.addEventListener('click', function () { var c = CATS[+cb.getAttribute('data-c')], bien = w[1].indexOf(c) >= 0 || (c === 'artículo' && /artículo/.test(w[1]));
        $(root, '[data-out]').innerHTML = (bien ? '✓ ' : '✗ ') + '<b>' + esc(w[0]) + '</b>: ' + w[1] + ' · <span class="muted">' + w[2] + '</span>'; }); }); }); }); }
  $(root, '[data-k="o"]').addEventListener('input', draw); $(root, '[data-k="r"]').addEventListener('input', draw); draw();
};

/* 7 · funciones sintácticas */
S.funciones = function (root) {
  var O_ = [
    { w: ['Los', 'vecinos', 'entregaron', 'ayer', 'sus', 'quejas', 'al', 'alcalde'], st: [['Núcleo verbal', 2, 2, 'c4', 'El verbo es «entregaron».'], ['Sujeto (SN)', 0, 1, 'c5', 'Concuerda con el verbo: «el vecino entregó» / «los vecinos entregaron».'], ['CCT', 3, 3, 'c3', 'Indica cuándo; se puede suprimir.'], ['CD', 4, 5, 'ac', '«Las entregaron».'], ['CI', 6, 7, 'c6', '«Les entregaron sus quejas».']] },
    { w: ['Mis', 'abuelos', 'parecían', 'cansados'], st: [['Verbo copulativo', 2, 2, 'c4', '«Parecer» es copulativo aquí.'], ['Sujeto', 0, 1, 'c5', 'Concuerda: «mi abuelo parecía».'], ['Atributo', 3, 3, 'ac', '«Lo parecían».']] },
    { w: ['Se', 'alquilan', 'apartamentos', 'en', 'La', 'Manga'], st: [['Núcleo verbal', 1, 1, 'c4', '«Alquilan».'], ['Marca de pasiva refleja', 0, 0, 'mu', '«Se» sin función; el verbo concuerda con el sujeto.'], ['Sujeto', 2, 2, 'c5', '«Se alquila un apartamento» / «se alquilan apartamentos».'], ['CCL', 3, 5, 'c3', 'Indica dónde.']] },
    { w: ['Mi', 'hermana', 'confía', 'en', 'tu', 'criterio'], st: [['Núcleo verbal', 2, 2, 'c4', '«Confía».'], ['Sujeto', 0, 1, 'c5', 'Concuerda en 3.ª singular.'], ['C. de régimen', 3, 5, 'c6', 'La preposición «en» la exige el verbo: «confía en él».']] },
    { w: ['La', 'ley', 'fue', 'aprobada', 'por', 'el', 'Congreso'], st: [['Núcleo verbal (pasiva)', 2, 3, 'c4', 'Ser + participio: pasiva perifrástica.'], ['Sujeto paciente', 0, 1, 'c5', 'Concuerda: «las leyes fueron aprobadas».'], ['Complemento agente', 4, 6, 'ac', '«Por» + quien realiza la acción.']] }];
  var C = { ac: CSS.ac, c3: CSS.c3, c4: CSS.c4, c5: CSS.c5, c6: CSS.c6, mu: CSS.mu };
  root.innerHTML += '<div class="ctl">' + sel('o', 'Oración', O_.map(function (o) { return o.w.join(' '); })) + btn('Siguiente paso →', 'data-n') + btn('Reiniciar', 'data-r') + '</div><div data-svg></div><div class="out" data-out></div>';
  var paso = 0;
  function draw() { var o = O_[SV(root, 'o')], xs = [], x = 10;
    o.w.forEach(function (w) { var wd = 10 * w.length + 12; xs.push([x, x + wd]); x += wd + 8; });
    var W = Math.max(420, x + 10), s = o.w.map(function (w, i) { return '<text x="' + (xs[i][0] + xs[i][1]) / 2 + '" y="28" text-anchor="middle" font-size="16" font-weight="700" fill="' + CSS.fg + '">' + esc(w) + '</text>'; }).join('');
    o.st.slice(0, paso).forEach(function (st, k) { var y = 46 + k * 32, a = xs[st[1]][0], b = xs[st[2]][1], c = C[st[3]];
      s += '<rect x="' + a + '" y="' + y + '" width="' + (b - a) + '" height="24" rx="5" fill="' + c + '" fill-opacity=".18" stroke="' + c + '"/><text x="' + (a + b) / 2 + '" y="' + (y + 17) + '" text-anchor="middle" font-size="13" font-weight="700" fill="' + c + '">' + st[0] + '</text>'; });
    $(root, '[data-svg]').innerHTML = '<svg viewBox="0 0 ' + W + ' ' + (60 + o.st.length * 32) + '" role="img" aria-label="Análisis sintáctico paso a paso">' + s + '</svg>';
    $(root, '[data-out]').innerHTML = paso ? '<b>' + o.st[paso - 1][0] + '</b>: ' + o.st[paso - 1][4] + (paso === o.st.length ? '<br>✓ Análisis completo.' : '') : 'Pulsa «Siguiente paso». Empieza siempre por el verbo.'; }
  $(root, '[data-n]').addEventListener('click', function () { var o = O_[SV(root, 'o')]; if (paso < o.st.length) paso++; draw(); });
  $(root, '[data-r]').addEventListener('click', function () { paso = 0; draw(); });
  $(root, '[data-k="o"]').addEventListener('input', function () { paso = 0; draw(); }); draw();
};

/* 8 · sustantivas */
S.sustantivas = function (root) {
  var F = ['Sujeto', 'CD', 'Atributo', 'C. de régimen', 'C. del nombre', 'C. del adjetivo'];
  var it = [
    ['Me preocupa [que no llueva].', 0, '«Eso me preocupa»: concuerda con el verbo.'],
    ['El alcalde aseguró [que habría ayudas].', 1, '«Lo aseguró».'],
    ['Lo malo es [que nadie avisó].', 2, 'Con «ser»: «lo es».'],
    ['Se olvidó [de que había examen].', 3, '«Se olvidó de eso»: preposición exigida por el verbo.'],
    ['Tengo la sensación [de que nos miran].', 4, 'Complementa al sustantivo «sensación».'],
    ['Estoy seguro [de que aprobarás].', 5, 'Complementa al adjetivo «seguro».'],
    ['No sé [si vendrá].', 1, '«No lo sé»: interrogativa indirecta total.'],
    ['Me encanta [pasear por el puerto de Cartagena].', 0, 'Infinitivo en función de sujeto: «eso me encanta».'],
    ['Insistieron [en que firmáramos].', 3, '«Insistieron en eso».'],
    ['Pregúntale [quién ha llamado].', 1, '«Pregúntaselo»: interrogativa indirecta parcial; «quién» es sujeto de «ha llamado».']];
  quiz(root, it.map(function (x) { return { q: x[0] + ' — ¿Qué función hace la subordinada entre corchetes?', o: F, a: x[1], why: x[2] }; }), 'Oración');
};

/* 9 · nexos */
S.nexos = function (root) {
  var NX = [
    ['que (= el cual)', 'Subordinada de relativo', 'Tiene antecedente y función dentro de la subordinada.', 'El libro que leí era tuyo.'],
    ['que (completiva)', 'Subordinada sustantiva', 'Se sustituye toda la subordinada por «eso». El «que» no tiene función.', 'Dijo que vendría.'],
    ['donde / cuando / como (con antecedente)', 'Relativa con adverbio relativo', '= en el que, en el momento en que, de la manera en que.', 'La casa donde nací.'],
    ['porque, ya que, puesto que', 'Causal', 'Responde a «¿por qué?».', 'No salimos porque llovía.'],
    ['para que, a fin de que', 'Final', 'Responde a «¿para qué?». Subjuntivo.', 'Te lo digo para que lo sepas.'],
    ['si, siempre que, con tal de que', 'Condicional', 'Prótasis (condición) + apódosis.', 'Si estudias, aprobarás.'],
    ['aunque, a pesar de que, por más que', 'Concesiva', 'Objeción que no impide la acción: «a pesar de eso».', 'Aunque llueva, iremos.'],
    ['así que, luego, de modo que', 'Consecutiva (ilativa)', 'Introduce la consecuencia.', 'Ha llovido, así que no hay riego.'],
    ['tan / tanto… que', 'Consecutiva intensiva', 'Intensidad en la principal + consecuencia.', 'Hacía tanto calor que cerraron.'],
    ['más / menos… que, tan… como', 'Comparativa', 'Compara dos elementos.', 'Lee más que yo.'],
    ['cuando, mientras, en cuanto (sin antecedente)', 'Temporal', 'Responde a «¿cuándo?».', 'Avísame cuando llegues.'],
    ['pero, sino, mas', 'Coordinada adversativa', 'Mismo nivel sintáctico; oposición.', 'Es caro, pero merece la pena.']];
  root.innerHTML += '<div class="ctl">' + sel('n', 'Nexo', NX.map(function (n) { return n[0]; }), 6) + '</div><div class="out" data-out></div>';
  wire(root, function () { var n = NX[SV(root, 'n')]; $(root, '[data-out]').innerHTML = '<b>' + n[1] + '</b><br><b>Prueba:</b> ' + n[2] + '<br><b>Ejemplo:</b> <i>' + esc(n[3]) + '</i>'; });
};

/* 10 · métrica */
function silabas(w) {
  w = w.toLowerCase().replace(/[^a-záéíóúüñ]/g, '');
  if (!w) return [];
  var V = 'aeiouáéíóúü', FUE = 'aeoáéóíú', s = w;
  // map letters to tokens (digraphs)
  var t = [], i = 0;
  while (i < s.length) { var d = s.substr(i, 2); if (d === 'ch' || d === 'll' || d === 'rr' || ((d === 'qu' || d === 'gu') && /[eiéí]/.test(s[i + 2] || ''))) { t.push(d); i += 2; } else { t.push(s[i]); i++; } }
  // y as vowel at end of word or between consonants
  var isV = function (k) { var c = t[k]; if (c === 'y') return k === t.length - 1 || (k > 0 && V.indexOf(t[k - 1]) < 0 && !(k + 1 < t.length && V.indexOf(t[k + 1]) >= 0)); return c.length === 1 && V.indexOf(c) >= 0; };
  var strong = function (c) { return FUE.indexOf(c) >= 0; };
  // group nuclei
  var units = [], k = 0;
  while (k < t.length) {
    if (isV(k)) { var nuc = [t[k]]; k++;
      while (k < t.length && isV(k)) { var p = nuc[nuc.length - 1], c = t[k];
        if (strong(p) && strong(c)) break;
        nuc.push(c); k++; }
      units.push({ v: true, s: nuc.join('') });
    } else { units.push({ v: false, s: t[k] }); k++; }
  }
  var INS = ['pl', 'bl', 'cl', 'gl', 'fl', 'kl', 'pr', 'br', 'cr', 'gr', 'fr', 'dr', 'tr', 'kr'];
  var syl = [], cur = '', idx = [];
  for (var u = 0; u < units.length; u++) if (units[u].v) idx.push(u);
  if (!idx.length) return [w];
  for (var n = 0; n < idx.length; n++) {
    var vi = idx[n];
    if (n === 0) { cur = units.slice(0, vi + 1).map(function (x) { return x.s; }).join(''); }
    else { var cons = units.slice(idx[n - 1] + 1, vi).map(function (x) { return x.s; }), L = cons.length, cut;
      if (L <= 1) cut = 0; else if (L === 2) cut = INS.indexOf(cons.join('')) >= 0 ? 0 : 1; else if (L === 3) cut = INS.indexOf(cons[1] + cons[2]) >= 0 ? 1 : 2; else cut = 2;
      cur += cons.slice(0, cut).join(''); syl.push(cur); cur = cons.slice(cut).join('') + units[vi].s; }
  }
  cur += units.slice(idx[idx.length - 1] + 1).map(function (x) { return x.s; }).join('');
  syl.push(cur);
  return syl;
}
function tonica(w, syl) {
  for (var i = 0; i < syl.length; i++) if (/[áéíóú]/.test(syl[i])) return i;
  if (syl.length === 1) return 0;
  return /[aeiouns]$/.test(w.toLowerCase().replace(/[^a-záéíóúüñ]/g, '')) ? syl.length - 2 : syl.length - 1;
}
function medir(verso) {
  var ws = verso.split(/\s+/).map(function (x) { return x.replace(/[^A-Za-zÁÉÍÓÚÜÑáéíóúüñ]/g, ''); }).filter(Boolean);
  var out = [], total = 0, sin = 0;
  ws.forEach(function (w, i) { var s = silabas(w); total += s.length; out.push(s);
    if (i > 0) { var prev = ws[i - 1].toLowerCase(), cur = w.toLowerCase();
      if (/[aeiouáéíóúy]$/.test(prev) && /^h?[aeiouáéíóú]/.test(cur) && !/^h?(ie|ue)/.test(cur)) { sin++; out[i].sinalefa = true; } } });
  var last = ws[ws.length - 1], ls = out[out.length - 1], ton = tonica(last, ls), pos = ls.length - 1 - ton, ajuste = pos === 0 ? 1 : pos === 2 ? -1 : 0;
  return { palabras: out, gram: total, sin: sin, ajuste: ajuste, metro: total - sin + ajuste, tipo: pos === 0 ? 'aguda' : pos === 1 ? 'llana' : 'esdrújula' };
}

S.metrica = function (root) {
  var PRE = ['No cesará este rayo que me habita', 'el corazón de exasperadas fieras', 'Andaluces de Jaén,', 'decidme en el alma: ¿quién,', 'Vientos del pueblo me llevan,', 'Tanto dolor se agrupa en mi costado', 'Tengo estos huesos hechos a las penas'];
  var NOM = { 2: 'bisílabo', 3: 'trisílabo', 4: 'tetrasílabo', 5: 'pentasílabo', 6: 'hexasílabo', 7: 'heptasílabo', 8: 'octosílabo', 9: 'eneasílabo', 10: 'decasílabo', 11: 'endecasílabo', 12: 'dodecasílabo', 13: 'tridecasílabo', 14: 'alejandrino' };
  root.innerHTML += '<div class="ctl">' + sel('p', 'Verso', PRE) + '</div><input data-k="v" style="width:100%;font:inherit;padding:8px;margin:6px 0" value="' + esc(PRE[0]) + '"><div data-svg style="margin:8px 0;font-size:1.1em"></div><div class="out" data-out></div>';
  $(root, '[data-k="p"]').addEventListener('input', function () { $(root, '[data-k="v"]').value = PRE[SV(root, 'p')]; calc(); });
  function calc() { var v = $(root, '[data-k="v"]').value; if (!v.trim()) return; var m = medir(v), html = '', n = 0;
    m.palabras.forEach(function (p, i) { p.forEach(function (s, j) { var junto = p.sinalefa && j === 0;
      if (junto) html = html.replace(/<\/span>$/, '<b style="color:' + CSS.c6 + '">‿</b>' + esc(s) + '</span>'); else { n++; html += '<span style="' + CHIP + CSS.ac + '">' + esc(s) + '</span>'; } }); html += ' '; });
    $(root, '[data-svg]').innerHTML = html;
    $(root, '[data-out]').innerHTML = 'Sílabas gramaticales: ' + m.gram + ' · sinalefas: ' + m.sin + ' · última palabra ' + m.tipo + (m.ajuste ? ' (' + (m.ajuste > 0 ? '+1' : '−1') + ')' : ' (no cambia)') + '<br><b>Sílabas métricas: ' + m.metro + '</b> → ' + (NOM[m.metro] || 'verso de ' + m.metro + ' sílabas') + ' de arte ' + (m.metro <= 8 ? 'menor' : 'mayor') + '<br><span class="muted">El medidor aplica siempre la sinalefa; los poetas a veces la evitan (hiato), así que compruébalo con el resto del poema.</span>'; }
  $(root, '[data-k="v"]').addEventListener('input', calc); calc();
};

/* 11 · Bernarda Alba */
S.bernarda = function (root) {
  var D = [
    ['Bernarda', 'Personaje', 'Autoridad tiránica, obsesión por la honra y el «qué dirán». Su bastón es el símbolo de su poder.', 'Abre y cierra la obra imponiendo silencio.', '¿Por qué podemos decir que Bernarda es víctima y verdugo a la vez?'],
    ['Adela', 'Personaje', 'La hija menor (20 años): rebeldía, deseo de vivir y de amar. Se enfrenta a su madre y rompe su bastón.', 'Vestido verde (acto I); encuentro con Pepe (acto III); suicidio.', 'Explica el gesto de Adela al romper el bastón de su madre.'],
    ['Martirio', 'Personaje', 'Envidiosa y frustrada; también ama a Pepe. Esconde su retrato y delata a Adela.', 'Robo del retrato (acto II); mentira final sobre la muerte de Pepe.', '¿Qué papel tiene Martirio en el desenlace?'],
    ['La Poncia', 'Personaje', 'Criada de Bernarda: conoce todo lo que pasa en el pueblo y advierte del peligro, pero también está sometida.', 'Conversaciones con Adela y con Bernarda (actos II y III).', '¿Por qué la Poncia no consigue evitar la tragedia?'],
    ['María Josefa', 'Personaje', 'La madre de Bernarda, encerrada y «loca»: expresa abiertamente el deseo de casarse y tener hijos que las demás reprimen.', 'Escapa y canta (acto III).', '¿Qué verdades dice María Josefa?'],
    ['Pepe el Romano', 'Personaje ausente', 'Nunca sale a escena. Representa el deseo y el mundo exterior al que las hijas no pueden acceder.', 'Se le oye y se le ve a través de la ventana o del corral.', '¿Por qué crees que Lorca no lo saca a escena?'],
    ['Colores', 'Símbolo', 'Negro: luto y muerte. Blanco: muros encalados, apariencia de pureza. Verde: el vestido de Adela, vida y rebeldía.', 'Acotación inicial; vestido verde; abanico de flores.', 'Comenta el contraste entre el blanco de la casa y el negro del luto.'],
    ['Agua y sed', 'Símbolo', 'El calor y la sed expresan el deseo que no se satisface; el agua del pozo es la vida contaminada.', 'Referencias continuas al calor y al agua.', 'Relaciona la sed con la represión del deseo.'],
    ['Caballo garañón', 'Símbolo', 'La fuerza sexual masculina, que golpea los muros de la cuadra como el deseo golpea la casa.', 'Acto III, golpes en la pared.', '¿Qué anticipa el caballo encerrado?'],
    ['Silencio', 'Símbolo', 'Primera y última palabra de Bernarda: la imposición de su ley y la ocultación de la verdad.', 'Inicio y final de la obra.', 'Explica la estructura circular que marca la palabra «silencio».']];
  root.innerHTML += '<div class="ctl">' + sel('d', 'Elige', D.map(function (d) { return d[0] + ' (' + d[1].toLowerCase() + ')'; })) + '</div><div class="out" data-out></div>';
  wire(root, function () { var d = D[SV(root, 'd')]; $(root, '[data-out]').innerHTML = '<b>' + d[0] + '</b> · <span class="muted">' + d[1] + '</span><br>' + d[2] + '<br><b>Dónde:</b> ' + d[3] + '<br><b>Practica:</b> <i>' + d[4] + '</i>'; });
};

/* 12 · narrativa */
S.narrativa = function (root) {
  var A = [
    ['Narrador', 'Andrea, protagonista, en 1.ª persona y desde la madurez: recuerda su año en Barcelona.', 'Un testigo del pueblo, en 1.ª persona, que 27 años después reconstruye el crimen con testimonios, como un periodista.', '¿Qué diferencia hay entre una narradora protagonista y un narrador testigo?'],
    ['Tiempo', 'Un curso académico en la posguerra (hacia 1939-1940), contado en orden con algún recuerdo.', 'La mañana del crimen, narrada en desorden, con anticipaciones y vueltas atrás.', '¿Qué efecto tiene conocer el final desde la primera página?'],
    ['Espacio', 'La casa de la calle de Aribau (opresiva, sucia) frente a la casa de Ena y la ciudad (libertad).', 'Un pueblo del Caribe colombiano junto al río, con la plaza y la casa de Santiago Nasar.', 'Explica la oposición entre espacios cerrados y abiertos en Nada.'],
    ['Personajes', 'Andrea, Román, Juan, Gloria, la abuela, la tía Angustias, Ena.', 'Santiago Nasar, Ángela Vicario, Bayardo San Román, Pedro y Pablo Vicario, el narrador.', 'Elige un personaje secundario de cada novela y explica su función.'],
    ['Temas', 'Soledad, hambre, violencia familiar, decadencia burguesa, amistad y libertad.', 'Honor, fatalidad, culpa colectiva, crítica a la hipocresía social.', '¿Qué tema tienen en común las dos novelas?'],
    ['Final', 'Andrea se marcha a Madrid con la familia de Ena: salida esperanzada.', 'Se narra por fin el asesinato con todo detalle: final trágico ya anunciado.', 'Compara el final abierto de Nada con el cerrado de Crónica.']];
  root.innerHTML += '<div class="ctl">' + sel('a', 'Aspecto', A.map(function (a) { return a[0]; })) + '</div><div class="out" data-out></div>';
  wire(root, function () { var a = A[SV(root, 'a')]; $(root, '[data-out]').innerHTML = '<b>' + a[0] + '</b><br><span style="color:' + CSS.c6 + '"><b>Nada:</b></span> ' + a[1] + '<br><span style="color:' + CSS.ac + '"><b>Crónica:</b></span> ' + a[2] + '<br><b>Practica:</b> <i>' + a[3] + '</i>'; });
};
})();
