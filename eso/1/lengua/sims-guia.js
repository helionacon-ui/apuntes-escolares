/* Simuladores propios de Lengua Castellana y Literatura I. Se registran en window.AE_SIMS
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


/* 9 · nexos */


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
  var PRE = ['Recuerde el alma dormida', 'En tanto que de rosa y azucena', '¡Qué descansada vida', 'Mientras por competir con tu cabello', 'Con diez cañones por banda', 'Volverán las oscuras golondrinas', 'En un lugar de la Mancha'];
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


/* fichas + quiz para literatura: items [nombre, {campo: texto}] */
function fichas(root, etiqueta, items, campos) {
  var d = document.createElement('div'); root.appendChild(d);
  d.innerHTML = '<div class="ctl">' + sel('i', etiqueta, items.map(function (x) { return x[0]; })) + '</div><div class="out" data-out></div>';
  wire(d, function () { var it = items[SV(d, 'i')];
    $(d, '[data-out]').innerHTML = '<b style="font-size:1.1em">' + esc(it[0]) + '</b>' + campos.map(function (c) { return it[1][c[0]] ? '<br><b>' + c[1] + ':</b> ' + it[1][c[0]] : ''; }).join(''); });
}
function quizAbajo(root, items, t) { var q = document.createElement('div'); q.style.marginTop = '12px'; root.appendChild(q); quiz(q, items, t); }
var CAMPOS = [['ep', 'Época'], ['g', 'Género y forma'], ['t', 'Temas'], ['c', 'Para reconocerlo'], ['k', 'Clave de comentario']];

/* 9 · Renacimiento */


/* 10 · Quijote */


/* 11 · Barroco */


/* 12 · Ilustración y Romanticismo */


/* quiz genérico */
function quizL(root, items, titulo) {
  var i = 0, ok = 0, done = 0;
  items = items.map(function (it) { var ix = it.o.map(function (_, k) { return k; }); for (var k = ix.length - 1; k > 0; k--) { var j = Math.floor(Math.random() * (k + 1)), t = ix[k]; ix[k] = ix[j]; ix[j] = t; } return { q: it.q, o: ix.map(function (k) { return it.o[k]; }), a: ix.indexOf(it.a), why: it.why }; });
  var d = document.createElement('div'); root.appendChild(d);
  d.innerHTML = '<div data-q></div><div class="out" data-out></div>';
  function bt(t, a) { return '<button type="button" class="btn" ' + a + ' style="margin:4px 6px 4px 0">' + t + '</button>'; }
  function draw() { var it = items[i % items.length];
    $(d, '[data-q]').innerHTML = '<p><b>' + (titulo || 'Pregunta') + ' ' + (i % items.length + 1) + '/' + items.length + '.</b> ' + it.q + '</p><div>' + it.o.map(function (o, j) { return bt(esc(o), 'data-j="' + j + '"'); }).join('') + '</div>';
    $$(d, '[data-j]').forEach(function (b) { b.addEventListener('click', function () { var j = +b.getAttribute('data-j'), bien = j === it.a; done++; if (bien) ok++;
      $(d, '[data-out]').innerHTML = (bien ? '✓ <b>Correcto.</b> ' : '✗ <b>No.</b> Es <b>' + esc(it.o[it.a]) + '</b>. ') + it.why + '<br><span class="muted">Aciertos: ' + ok + ' de ' + done + '</span> ' + bt('Siguiente →', 'data-next');
      $(d, '[data-next]').addEventListener('click', function () { i++; draw(); $(d, '[data-out]').innerHTML = ''; }); }); }); }
  draw();
}

/* 4 · tipos de texto */
S.tipotexto = function (root) {
  var O5 = ['narración', 'descripción', 'diálogo', 'exposición', 'argumentación'];
  function q(t, a, why) { return { q: '«' + t + '»', o: O5, a: a, why: why }; }
  quizL(root, [
    q('Aquella mañana, Irene salió temprano. Cruzó la plaza, compró el pan y, de pronto, se encontró con su antiguo profesor.', 0, 'Acciones en pasado ordenadas en el tiempo.'),
    q('La cala es pequeña y tranquila: arena dorada, rocas oscuras a los lados y un agua tan clara que se ven los peces.', 1, 'Dice cómo es un lugar, con adjetivos.'),
    q('—¿Vienes al cine? —Hoy no puedo. —¿Y mañana? —Mañana sí.', 2, 'Intervenciones con raya.'),
    q('Las salinas son lugares donde se obtiene sal al evaporarse el agua del mar por la acción del sol y del viento.', 3, 'Explica con objetividad.'),
    q('Creo que el instituto debería tener más zonas verdes, porque mejoran la concentración y reducen el calor.', 4, 'Opinión y una razón que la apoya.'),
    q('Mi abuelo es alto y delgado, con las manos grandes y una sonrisa tranquila; nunca se enfada.', 1, 'Retrato: aspecto y carácter.'),
    q('El corazón tiene cuatro cavidades: dos aurículas y dos ventrículos.', 3, 'Informa de un tema.')
  ], 'Fragmento');
};

/* 5 · noticia */
S.noticia = function (root) {
  var Q = { que: ['inaugura una biblioteca', 'limpia una playa', 'gana un concurso de robótica'], quien: ['El ayuntamiento de Lorca', 'Un grupo de 60 estudiantes', 'Un equipo de 1.º de ESO de Cartagena'], cuando: ['este lunes', 'el pasado sábado', 'ayer'],
    donde: ['en el barrio de San Cristóbal', 'en la cala de El Gorguel', 'en Murcia'], como: ['con 5.000 libros nuevos', 'con bolsas y guantes donados', 'con un robot que separa residuos'], porque: ['para acercar la lectura a los jóvenes', 'dentro de una campaña escolar', 'tras meses de trabajo'] };
  var K = [['que', 'Qué'], ['quien', 'Quién'], ['cuando', 'Cuándo'], ['donde', 'Dónde'], ['como', 'Cómo'], ['porque', 'Por qué']];
  root.innerHTML += '<div class="ctl">' + K.map(function (k) { return sel(k[0], k[1], Q[k[0]]); }).join('') + '</div><div class="out" data-out></div>';
  wire(root, function () { var v = {}; K.forEach(function (k) { v[k[0]] = Q[k[0]][SV(root, k[0])]; });
    var tit = v.quien.replace(/^(El|Un) /, function (m) { return m; }) + ' ' + v.que;
    var ent = v.quien + ' ' + v.que.replace(/^inaugura/, 'inauguró').replace(/^limpia/, 'limpió').replace(/^gana/, 'ganó') + ' ' + v.cuando + ' ' + v.donde + ' ' + v.como + ' ' + v.porque + '.';
    $(root, '[data-out]').innerHTML = '<div style="border:1.5px solid var(--line);border-radius:10px;padding:10px"><div style="font-size:1.25em;font-weight:700">' + esc(tit) + '</div><p><i>' + esc(ent) + '</i></p></div><span class="muted">El titular va en presente y sin detalles; la entradilla, en pasado, responde a las seis preguntas. Noticia inventada para practicar.</span>'; });
};

/* 7 · tildes */
S.tilde = function (root) {
  var EJ = ['arbol', 'cancion', 'examen', 'pajaro', 'reloj', 'lapiz', 'murcia', 'telefono', 'raton', 'facil', 'cesped', 'cartagena', 'adios', 'compas', 'movil'];
  root.innerHTML += '<div class="ctl">' + sel('e', 'Ejemplo', EJ) + '<label>o escribe <input data-k="w" style="font:inherit;width:9em" value="arbol" autocomplete="off"></label></div><p class="muted">Pulsa la sílaba que suena más fuerte:</p><div data-s style="font-size:1.3em"></div><div class="out" data-out></div>';
  function tildar(s) { var m = s.match(/[aeo]/); if (m) return s.slice(0, m.index) + 'áéó'['aeo'.indexOf(m[0])] + s.slice(m.index + 1);
    var k = Math.max(s.lastIndexOf('i'), s.lastIndexOf('u')); return k < 0 ? s : s.slice(0, k) + (s[k] === 'i' ? 'í' : 'ú') + s.slice(k + 1); }
  function draw() { var w = $(root, '[data-k="w"]').value.toLowerCase().replace(/[áéíóú]/g, function (c) { return 'aeiou'['áéíóú'.indexOf(c)]; }).replace(/[^a-zñü]/g, ''), syl = silabas(w);
    $(root, '[data-out]').innerHTML = '';
    if (!syl.length) { $(root, '[data-s]').innerHTML = ''; return; }
    $(root, '[data-s]').innerHTML = syl.map(function (s, i) { return '<button type="button" class="btn" data-i="' + i + '" style="margin:3px">' + esc(s) + '</button>'; }).join('<span class="muted">-</span>');
    $$(root, '[data-i]').forEach(function (b) { b.addEventListener('click', function () { var i = +b.getAttribute('data-i'), pos = syl.length - 1 - i, fin = w.slice(-1), vns = /[aeiouns]$/.test(w), lleva, tipo, regla;
      if (syl.length === 1) { tipo = 'monosílaba'; lleva = false; regla = 'Los monosílabos no llevan tilde, salvo la diacrítica (tú, él, sí, más…).'; }
      else if (pos === 0) { tipo = 'aguda'; lleva = vns; regla = 'Las agudas llevan tilde si acaban en vocal, -n o -s. Esta acaba en «' + fin + '».'; }
      else if (pos === 1) { tipo = 'llana'; lleva = !vns; regla = 'Las llanas llevan tilde si NO acaban en vocal, -n o -s. Esta acaba en «' + fin + '».'; }
      else { tipo = pos === 2 ? 'esdrújula' : 'sobresdrújula'; lleva = true; regla = 'Las ' + tipo + 's llevan tilde siempre.'; }
      var out = syl.map(function (s, j) { return j === i && lleva ? tildar(s) : s; }).join('');
      $(root, '[data-out]').innerHTML = 'Es <b>' + tipo + '</b>. ' + regla + '<br>Se escribe: <b style="font-size:1.3em">' + esc(out) + '</b><br><span class="muted">Ojo: el simulador no detecta hiatos como dí-a o ba-úl, que llevan tilde siempre.</span>'; }); }); }
  $(root, '[data-k="e"]').addEventListener('input', function () { $(root, '[data-k="w"]').value = EJ[SV(root, 'e')]; draw(); });
  $(root, '[data-k="w"]').addEventListener('input', draw); draw();
};

/* 9 · narrador */
S.narrador = function (root) {
  var O4 = ['interno protagonista', 'interno testigo', 'externo omnisciente', 'externo observador'];
  function q(t, a, why) { return { q: '«' + t + '»', o: O4, a: a, why: why }; }
  quizL(root, [
    q('Aquel verano aprendí a bucear y descubrí que el miedo se me pasaba bajo el agua.', 0, 'Primera persona que cuenta su propia historia.'),
    q('Yo estaba en la puerta cuando vi a Martín salir corriendo con la mochila abierta.', 1, 'Primera persona, pero cuenta lo que le pasa a otro.'),
    q('Clara sonreía, aunque por dentro pensaba que nunca volvería a confiar en su hermano.', 2, 'Conoce los pensamientos del personaje.'),
    q('El hombre entró, dejó el sombrero en la mesa y se sentó sin decir nada.', 3, 'Solo cuenta lo que se ve, como una cámara.'),
    q('Todos en el pueblo temían al invierno; el alcalde, además, temía perder las elecciones.', 2, 'Sabe lo que sienten varios personajes.'),
    q('Mi amiga Sara me contó lo del examen mientras volvíamos a casa.', 1, 'Primera persona que narra lo que vive o le cuentan de otra.')
  ], 'Fragmento');
};

/* 11 · teatro */
S.escena = function (root) {
  var O4 = ['diálogo', 'acotación', 'aparte', 'monólogo'];
  function q(t, a, why) { return { q: t, o: O4, a: a, why: why }; }
  quizL(root, [
    q('(Un salón con una ventana al fondo. Es de noche.)', 1, 'Entre paréntesis: describe el decorado.'),
    q('ELENA.— ¿Has visto mis llaves? — JORGE.— Están en la mesa.', 0, 'Dos personajes hablan entre sí.'),
    q('JORGE.— (Al público.) Si supiera que las escondí yo…', 2, 'Habla al público sin que el otro le oiga.'),
    q('ELENA.— (Sola en escena.) Otra vez tarde. Siempre igual. ¿Qué hago ahora? Quizá debería salir sin él…', 3, 'Un personaje habla solo en voz alta.'),
    q('(Se apagan las luces. Suena un teléfono.)', 1, 'Indica luz y sonido.')
  ], 'Línea');
};

/* 12 · refranes */
S.refranes = function (root) {
  quizL(root, [
    { q: 'Más vale tarde…', o: ['que nunca', 'que pronto', 'que mañana', 'que siempre'], a: 0, why: 'Es mejor hacer algo con retraso que no hacerlo.' },
    { q: 'Al que madruga…', o: ['Dios le ayuda', 'le da sueño', 'le sale caro', 'nadie le espera'], a: 0, why: 'El esfuerzo temprano tiene recompensa.' },
    { q: 'En boca cerrada…', o: ['no entran moscas', 'no hay palabras', 'no cabe pan', 'nadie habla'], a: 0, why: 'A veces conviene callar.' },
    { q: 'Quien mucho abarca…', o: ['poco aprieta', 'mucho gana', 'nada pierde', 'bien duerme'], a: 0, why: 'Si haces demasiadas cosas a la vez, no haces bien ninguna.' },
    { q: 'No por mucho madrugar…', o: ['amanece más temprano', 'se gana más', 'se duerme menos', 'llega la suerte'], a: 0, why: 'Las cosas tienen su tiempo; las prisas no lo cambian.' },
    { q: 'Dime con quién andas…', o: ['y te diré quién eres', 'y te diré dónde vas', 'y te acompaño', 'y no me lo digas'], a: 0, why: 'Las compañías dicen mucho de una persona.' },
    { q: 'A buen entendedor…', o: ['pocas palabras bastan', 'mucho que contar', 'buen maestro', 'nada le sobra'], a: 0, why: 'Quien entiende rápido no necesita explicaciones largas.' }
  ], 'Refrán');
};
})();
