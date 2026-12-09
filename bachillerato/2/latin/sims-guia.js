/* Simuladores propios de Latín II. Se registran en window.AE_SIMS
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
function E(v, d) { d = d || 0; var s = Math.abs(v).toFixed(d).split('.'); s[0] = s[0].replace(/\B(?=(\d{3})+(?!\d))/g, ' '); return (v < 0 ? '−' : '') + s.join(','); }
function num(root, k) { var x = parseFloat(String($(root, '[data-k="' + k + '"]').value).replace(',', '.')); return isFinite(x) ? x : 0; }
function inp(k, lab, v) { return '<label>' + lab + ' <input type="number" data-k="' + k + '" value="' + v + '" style="width:7em"></label>'; }
function svgw(w, h, s) { return '<svg viewBox="0 0 ' + w + ' ' + h + '" style="max-width:' + w + 'px;width:100%;display:block;margin:6px auto" role="img">' + s + '</svg>'; }
function T(x, y, s, c, sz, an, b) { return '<text x="' + x + '" y="' + y + '" font-size="' + (sz || 12) + '" text-anchor="' + (an || 'middle') + '" fill="' + (c || CSS.fg) + '"' + (b ? ' font-weight="700"' : '') + '>' + s + '</text>'; }
function tablaH(cab, filas) { return '<table style="border-collapse:collapse;margin:6px 0;font-size:.95em"><tr><th></th>' + cab.map(function (c) { return '<th style="padding:3px 10px;color:var(--tc)">' + c + '</th>'; }).join('') + '</tr>' + filas.map(function (f) { return '<tr><td style="padding:3px 8px;color:var(--muted);font-weight:700">' + f[0] + '</td>' + f.slice(1).map(function (x) { return '<td style="padding:3px 10px;border-top:1px solid var(--line)">' + x + '</td>'; }).join('') + '</tr>'; }).join('') + '</table>'; }

/* 1 · enunciado */
S.enunciado = function (root) {
  explorador(root, 'Palabra', [
    ['rosa, rosae (f.)', { t: 'sustantivo, 1.ª declinación', r: 'ros-', c: 'genitivo en -ae', p: 'rosam (Ac sg), rosarum (G pl), rosis (D/Ab pl)' }],
    ['bellum, belli (n.)', { t: 'sustantivo, 2.ª declinación neutra', r: 'bell-', c: 'genitivo en -i; neutro: N = Ac, plural en -a', p: 'bella (N/Ac pl), bellorum (G pl)' }],
    ['miles, militis (m.)', { t: 'sustantivo, 3.ª declinación (tema en consonante)', r: 'milit-', c: 'genitivo en -is; el tema sale del genitivo', p: 'militem (Ac sg), militum (G pl), militibus (D/Ab pl)' }],
    ['urbs, urbis (f.)', { t: 'sustantivo, 3.ª declinación (tema en -i)', r: 'urb-', c: 'genitivo plural en -ium', p: 'urbem, urbium, urbibus' }],
    ['exercitus, exercitus (m.)', { t: 'sustantivo, 4.ª declinación', r: 'exercit-', c: 'genitivo en -us', p: 'exercitum (Ac sg), exercituum (G pl)' }],
    ['dies, diei (m.)', { t: 'sustantivo, 5.ª declinación', r: 'di-', c: 'genitivo en -ei', p: 'diem, dierum, diebus' }],
    ['bonus, bona, bonum', { t: 'adjetivo de la 2.ª-1.ª declinación', r: 'bon-', c: 'tres terminaciones', p: 'comparativo melior, superlativo optimus' }],
    ['fortis, forte', { t: 'adjetivo de la 3.ª declinación, dos terminaciones', r: 'fort-', c: 'ablativo en -i, genitivo plural en -ium', p: 'fortem, fortium; comparativo fortior' }],
    ['amo, amas, amare, amavi, amatum', { t: 'verbo de la 1.ª conjugación', r: 'presente ama-, perfecto amav-, supino amat-', c: 'infinitivo en -are', p: 'amabat, amavit, amatus est' }],
    ['moneo, mones, monere, monui, monitum', { t: 'verbo de la 2.ª conjugación', r: 'mone-, monu-, monit-', c: 'infinitivo en -ēre (e larga)', p: 'monebit, monuerat' }],
    ['rego, regis, regere, rexi, rectum', { t: 'verbo de la 3.ª conjugación', r: 'reg-, rex-, rect-', c: 'infinitivo en -ĕre (e breve); futuro reget', p: 'regebant, rexerunt, rectus' }],
    ['audio, audis, audire, audivi, auditum', { t: 'verbo de la 4.ª conjugación', r: 'audi-, audiv-, audit-', c: 'infinitivo en -ire', p: 'audiebat, audiet, audivit' }],
    ['capio, capis, capere, cepi, captum', { t: 'verbo de la 3.ª mixta', r: 'capi-/cap-, cep-, capt-', c: 'presente en -io pero infinitivo en -ĕre', p: 'capiebant, cepit, capta est' }],
    ['sequor, sequeris, sequi, secutus sum', { t: 'verbo deponente de la 3.ª', r: 'sequ-, secut-', c: 'enunciado en -or y perfecto con sum: forma pasiva, significado activo', p: 'sequitur «sigue», secuti sunt «siguieron»' }]],
    [['t', 'Tipo'], ['r', 'Tema'], ['c', 'Cómo se reconoce'], ['p', 'Formas para practicar']]);
};

/* 2 · declinador */
var DEC = {
  'rosa, -ae (f.) 1.ª': ['rosa', 'rosa', 'rosam', 'rosae', 'rosae', 'rosa', 'rosae', 'rosae', 'rosas', 'rosarum', 'rosis', 'rosis'],
  'dominus, -i (m.) 2.ª': ['dominus', 'domine', 'dominum', 'domini', 'domino', 'domino', 'domini', 'domini', 'dominos', 'dominorum', 'dominis', 'dominis'],
  'templum, -i (n.) 2.ª': ['templum', 'templum', 'templum', 'templi', 'templo', 'templo', 'templa', 'templa', 'templa', 'templorum', 'templis', 'templis'],
  'consul, -is (m.) 3.ª': ['consul', 'consul', 'consulem', 'consulis', 'consuli', 'consule', 'consules', 'consules', 'consules', 'consulum', 'consulibus', 'consulibus'],
  'corpus, -oris (n.) 3.ª': ['corpus', 'corpus', 'corpus', 'corporis', 'corpori', 'corpore', 'corpora', 'corpora', 'corpora', 'corporum', 'corporibus', 'corporibus'],
  'civis, -is (m.) 3.ª tema en -i': ['civis', 'civis', 'civem', 'civis', 'civi', 'cive', 'cives', 'cives', 'cives', 'civium', 'civibus', 'civibus'],
  'manus, -us (f.) 4.ª': ['manus', 'manus', 'manum', 'manus', 'manui', 'manu', 'manus', 'manus', 'manus', 'manuum', 'manibus', 'manibus'],
  'res, rei (f.) 5.ª': ['res', 'res', 'rem', 'rei', 'rei', 're', 'res', 'res', 'res', 'rerum', 'rebus', 'rebus'] };
var CASOS = ['Nominativo', 'Vocativo', 'Acusativo', 'Genitivo', 'Dativo', 'Ablativo'];
S.declina = function (root) {
  var K = Object.keys(DEC);
  root.innerHTML += '<div class="ctl">' + sel('n', 'Sustantivo', K) + sel('m', 'Modo', ['Ver todo', 'Ocultar el plural', 'Ocultar el singular']) + '</div><div class="out" data-out></div>';
  wire(root, function () { var f = DEC[K[SV(root, 'n')]], m = SV(root, 'm');
    var h = function (x) { return '<span style="color:var(--line);background:var(--line);border-radius:4px">' + x + '</span>'; };
    $(root, '[data-out]').innerHTML = tablaH(['Singular', 'Plural'], CASOS.map(function (c, i) { return [c, m === 2 ? h(f[i]) : '<b>' + f[i] + '</b>', m === 1 ? h(f[i + 6]) : '<b>' + f[i + 6] + '</b>']; })) +
      '<span class="muted">' + (K[SV(root, 'n')].indexOf('(n.)') > -1 ? 'Neutro: nominativo, vocativo y acusativo son iguales; el plural acaba en -a. ' : '') + (m ? 'Di en voz alta las formas ocultas y vuelve a «Ver todo» para comprobarlas.' : 'Elige «Ocultar» en el modo para practicar de memoria.') + '</span>'; });
};

/* 3 · pronombres */
function rota(items) { return items.map(function (it, i) { var k = i % it.o.length, o = it.o.slice(k).concat(it.o.slice(0, k));
  return { q: it.q, o: o, a: o.indexOf(it.o[it.a]), why: it.why }; }); }
S.pronombres = function (root) {
  quiz(root, rota([
    { q: '<i>Caesar <b>eius</b> filium vidit.</i> ¿Qué es <i>eius</i>?', o: ['Genitivo de is: «de él» (otro)', 'Reflexivo: «su propio»', 'Relativo', 'Dativo de ille'], a: 0, why: 'eius remite a alguien distinto del sujeto.' },
    { q: '<i>Milites, <b>quos</b> misit, fortes erant.</i> ¿Por qué <i>quos</i> va en acusativo?', o: ['Es CD de misit', 'Concuerda con milites en caso', 'Es sujeto', 'Es un complemento de lugar'], a: 0, why: 'El relativo toma el caso de su función en su oración.' },
    { q: '<i><b>Hic</b> liber meus est.</i>', o: ['«Este»: demostrativo de cercanía', '«Aquel»', '«Él mismo»', '«Quien»'], a: 0, why: 'hic, haec, hoc = este.' },
    { q: '<i>Marcus <b>se</b> defendit.</i>', o: ['Reflexivo: «se defiende (a sí mismo)»', 'Personal de 3.ª no reflexivo', 'Relativo', 'Posesivo'], a: 0, why: 'se remite al sujeto.' },
    { q: '<i>Nescio <b>quis</b> venerit.</i>', o: ['Interrogativo en interrogativa indirecta', 'Relativo', 'Indefinido «alguien»', 'Demostrativo'], a: 0, why: '«No sé quién ha venido».' },
    { q: '<i><b>Illius</b> urbis muri alti erant.</i>', o: ['Genitivo singular de ille: «de aquella»', 'Nominativo plural', 'Dativo singular', 'Ablativo'], a: 0, why: 'Genitivo en -ius.' },
    { q: '<i>Hostes venerunt. <b>Quibus</b> visis, nostri fugerunt.</i>', o: ['Relativo de enlace: «vistos estos»', 'Interrogativo', 'Dativo de interés', 'Indefinido'], a: 0, why: 'Relativo tras punto en ablativo absoluto.' },
    { q: '<i>Idem dixit <b>ipse</b> consul.</i>', o: ['«El cónsul en persona, él mismo»', '«El mismo cónsul de antes» (idem)', '«Aquel cónsul»', '«Este cónsul»'], a: 0, why: 'ipse es enfático.' }]), 'Pronombre');
};

/* 4 · conjugador */
var VB = {
  'amo (1.ª)': { pr: 'ama', pf: 'amav', t: 1, inf: 'amare' }, 'moneo (2.ª)': { pr: 'mone', pf: 'monu', t: 2, inf: 'monere' },
  'rego (3.ª)': { pr: 'reg', pf: 'rex', t: 3, inf: 'regere' }, 'audio (4.ª)': { pr: 'audi', pf: 'audiv', t: 4, inf: 'audire' }, 'capio (mixta)': { pr: 'capi', pf: 'cep', t: 5, inf: 'capere' } };
var PER = ['1.ª sg', '2.ª sg', '3.ª sg', '1.ª pl', '2.ª pl', '3.ª pl'];
var TI = ['Presente ind.', 'Imperfecto ind.', 'Futuro ind.', 'Perfecto ind.', 'Pluscuamperfecto ind.', 'Futuro perfecto', 'Presente subj.', 'Imperfecto subj.', 'Pluscuamperfecto subj.'];
function conj(v, ti, pas) {
  var A = ['m', 's', 't', 'mus', 'tis', 'nt'], P = ['r', 'ris', 'tur', 'mur', 'mini', 'ntur'], D = pas ? P : A, t = v.t, pr = v.pr, out = [];
  for (var i = 0; i < 6; i++) { var f;
    if (ti === 0) { if (t === 1) f = pas ? ['amor', 'amaris', 'amatur', 'amamur', 'amamini', 'amantur'][i] : ['amo', 'amas', 'amat', 'amamus', 'amatis', 'amant'][i];
      else if (t === 2) f = pas ? ['moneor', 'moneris', 'monetur', 'monemur', 'monemini', 'monentur'][i] : ['moneo', 'mones', 'monet', 'monemus', 'monetis', 'monent'][i];
      else if (t === 3) f = pas ? ['regor', 'regeris', 'regitur', 'regimur', 'regimini', 'reguntur'][i] : ['rego', 'regis', 'regit', 'regimus', 'regitis', 'regunt'][i];
      else if (t === 4) f = pas ? ['audior', 'audiris', 'auditur', 'audimur', 'audimini', 'audiuntur'][i] : ['audio', 'audis', 'audit', 'audimus', 'auditis', 'audiunt'][i];
      else f = pas ? ['capior', 'caperis', 'capitur', 'capimur', 'capimini', 'capiuntur'][i] : ['capio', 'capis', 'capit', 'capimus', 'capitis', 'capiunt'][i]; }
    else if (ti === 1) { var b = (t === 1 ? 'ama' : t === 2 ? 'mone' : t === 3 ? 'rege' : t === 4 ? 'audie' : 'capie') + 'ba'; f = b + (pas ? P : A)[i]; if (!pas && i === 0) f = b + 'm'; if (pas && i === 0) f = b + 'r'; }
    else if (ti === 2) { if (t <= 2) { var bb = t === 1 ? 'ama' : 'mone'; f = pas ? [bb + 'bor', bb + 'beris', bb + 'bitur', bb + 'bimur', bb + 'bimini', bb + 'buntur'][i] : [bb + 'bo', bb + 'bis', bb + 'bit', bb + 'bimus', bb + 'bitis', bb + 'bunt'][i]; }
      else { var r = t === 3 ? 'reg' : t === 4 ? 'audi' : 'capi'; f = pas ? [r + 'ar', r + 'eris', r + 'etur', r + 'emur', r + 'emini', r + 'entur'][i] : [r + 'am', r + 'es', r + 'et', r + 'emus', r + 'etis', r + 'ent'][i]; } }
    else if (ti === 6) { var s = t === 1 ? 'ame' : t === 2 ? 'monea' : t === 3 ? 'rega' : t === 4 ? 'audia' : 'capia'; f = s + (pas ? P : A)[i]; if (pas && i === 0) f = s.slice(0, -1) + (t === 1 ? 'er' : 'ar'); }
    else if (ti === 7) { f = v.inf + (pas ? P : A)[i]; if (pas && i === 0) f = v.inf + 'r'; }
    else { var pp = { 1: 'amat', 2: 'monit', 3: 'rect', 4: 'audit', 5: 'capt' }[t], aux = { 3: ['sum', 'es', 'est', 'sumus', 'estis', 'sunt'], 4: ['eram', 'eras', 'erat', 'eramus', 'eratis', 'erant'], 5: ['ero', 'eris', 'erit', 'erimus', 'eritis', 'erunt'], 8: ['essem', 'esses', 'esset', 'essemus', 'essetis', 'essent'] }[ti];
      if (pas) f = pp + (i < 3 ? 'us, -a, -um ' : 'i, -ae, -a ') + aux[i];
      else f = v.pf + { 3: ['i', 'isti', 'it', 'imus', 'istis', 'erunt'], 4: ['eram', 'eras', 'erat', 'eramus', 'eratis', 'erant'], 5: ['ero', 'eris', 'erit', 'erimus', 'eritis', 'erint'], 8: ['issem', 'isses', 'isset', 'issemus', 'issetis', 'issent'] }[ti][i]; }
    out.push(f); }
  return out;
}
S.conjuga = function (root) {
  var K = Object.keys(VB);
  root.innerHTML += '<div class="ctl">' + sel('v', 'Verbo', K) + sel('t', 'Tiempo', TI) + sel('p', 'Voz', ['Activa', 'Pasiva']) + '</div><div class="out" data-out></div>';
  wire(root, function () { var v = VB[K[SV(root, 'v')]], ti = SV(root, 't'), pas = SV(root, 'p') === 1, f = conj(v, ti, pas);
    var nota = ['Tema de presente + desinencias.', 'Marcador -ba- (en la 3.ª y 4.ª, -eba-).', v.t <= 2 ? 'Futuro con -b- (1.ª y 2.ª).' : 'Futuro con -a- (1.ª persona) y -e- (las demás) en 3.ª, 4.ª y mixta.', 'Tema de perfecto + -i, -isti, -it, -imus, -istis, -erunt.', 'Tema de perfecto + -eram.', 'Tema de perfecto + -ero.', v.t === 1 ? 'Subjuntivo presente con -e- en la 1.ª conjugación.' : 'Subjuntivo presente con -a-.', 'Infinitivo de presente + desinencias.', 'Tema de perfecto + -issem.'][ti];
    if (pas && ti >= 3 && ti !== 6 && ti !== 7) nota = 'Pasiva perfectiva: participio de perfecto concertado con el sujeto + forma de sum.';
    $(root, '[data-out]').innerHTML = tablaH([TI[ti] + (pas ? ' pasivo' : ' activo')], PER.map(function (p, i) { return [p, '<b>' + f[i] + '</b>']; })) + '<span class="muted">' + nota + '</span>'; });
};

/* 5 · formas nominales */
S.ablabs = function (root) {
  var Z = ['Ablativo absoluto', 'Participio concertado', 'Oración de infinitivo', 'Gerundio o gerundivo', 'Perifrástica pasiva'];
  quiz(root, [
    { q: '<i><b>Urbe capta</b>, Romani discesserunt.</i>', o: Z, a: 0, why: '«Tomada la ciudad…»: sustantivo + participio en ablativo, sin función en la principal.' },
    { q: '<i>Milites <b>hostes fugientes</b> secuti sunt.</i>', o: Z, a: 1, why: 'fugientes concuerda con hostes (CD): «a los enemigos que huían».' },
    { q: '<i>Caesar dixit <b>hostes appropinquare</b>.</i>', o: Z, a: 2, why: 'Verbo de lengua + acusativo sujeto + infinitivo: «que los enemigos se acercaban».' },
    { q: '<i>Venerunt <b>ad pacem petendam</b>.</i>', o: Z, a: 3, why: 'ad + gerundivo: finalidad, «para pedir la paz».' },
    { q: '<i>Carthago <b>delenda est</b>.</i>', o: Z, a: 4, why: '«Cartago debe ser destruida».' },
    { q: '<i><b>Augusto imperante</b>, pax erat.</i>', o: Z, a: 0, why: 'Con participio de presente: «mientras gobernaba Augusto».' },
    { q: '<i>Scimus <b>Hannibalem Alpes transisse</b>.</i>', o: Z, a: 2, why: 'Infinitivo de perfecto: «que Aníbal atravesó los Alpes».' },
    { q: '<i>Ars <b>scribendi</b> difficilis est.</i>', o: Z, a: 3, why: 'Gerundio en genitivo: «el arte de escribir».' },
    { q: '<i>Caesar <b>legatos missos</b> audivit.</i>', o: Z, a: 1, why: 'missos concuerda con legatos: «a los embajadores enviados».' }], 'Frase');
};

/* 6 · casos */
S.casos = function (root) {
  var Z = ['Complemento directo', 'Complemento del nombre', 'Complemento indirecto', 'Dativo posesivo', 'Ablativo instrumental', 'Ablativo de tiempo', 'Complemento agente', 'Locativo'];
  quiz(root, [
    { q: '<i>Galli <b>oppidum</b> defenderunt.</i>', o: Z, a: 0, why: 'Acusativo sin preposición con verbo transitivo.' },
    { q: '<i>Amor <b>patriae</b> magnus erat.</i>', o: Z, a: 1, why: 'Genitivo: «el amor a la patria».' },
    { q: '<i>Consul <b>militibus</b> praemia dedit.</i>', o: Z, a: 2, why: 'Dativo: «a los soldados».' },
    { q: '<i><b>Caesari</b> multae legiones erant.</i>', o: Z, a: 3, why: 'Dativo + sum: «César tenía».' },
    { q: '<i>Hostem <b>gladio</b> vulneravit.</i>', o: Z, a: 4, why: 'Ablativo sin preposición: «con la espada».' },
    { q: '<i><b>Prima luce</b> castra movit.</i>', o: Z, a: 5, why: '«Al amanecer»: ablativo de tiempo.' },
    { q: '<i>Urbs <b>a Romanis</b> capta est.</i>', o: Z, a: 6, why: 'a/ab + ablativo de persona con verbo pasivo.' },
    { q: '<i>Scipio <b>Romae</b> mansit.</i>', o: Z, a: 7, why: '«En Roma»: locativo de nombre de ciudad.' },
    { q: '<i>Liber <b>Marci</b> in mensa est.</i>', o: Z, a: 1, why: 'Genitivo posesivo: «de Marco».' }], 'Frase');
};

/* 7 · subordinadas */
S.subord = function (root) {
  var Z = ['Coordinada', 'De relativo', 'Completiva de infinitivo', 'Completiva con ut / ne', 'Interrogativa indirecta'];
  quiz(root, [
    { q: '<i>Galli fortiter pugnaverunt, <b>sed victi sunt</b>.</i>', o: Z, a: 0, why: 'sed: adversativa.' },
    { q: '<i>Oppidum, <b>quod Galli tenebant</b>, magnum erat.</i>', o: Z, a: 1, why: 'Relativo quod con antecedente oppidum (neutro).' },
    { q: '<i>Nuntius dixit <b>hostes adesse</b>.</i>', o: Z, a: 2, why: 'Acusativo + infinitivo tras verbo de lengua.' },
    { q: '<i>Caesar imperavit <b>ut milites flumen transirent</b>.</i>', o: Z, a: 3, why: 'Verbo de mandato + ut + subjuntivo.' },
    { q: '<i>Rogavit <b>cur venissent</b>.</i>', o: Z, a: 4, why: 'Interrogativo cur + subjuntivo.' },
    { q: '<i>Timebant <b>ne hostes venirent</b>.</i>', o: Z, a: 3, why: 'Verbo de temor + ne: «temían que vinieran».' },
    { q: '<i>Legatos miserunt <b>qui auxilium peterent</b>.</i>', o: Z, a: 1, why: 'Relativa con subjuntivo de valor final.' },
    { q: '<i>Senatus populusque Romanus <b>et bellum gessit et pacem fecit</b>.</i>', o: Z, a: 0, why: 'et… et: copulativa correlativa.' }], 'Oración');
};

/* 8 · cum, ut, ne, si */
S.cumut = function (root) {
  var Z = ['Temporal', 'Causal', 'Final', 'Consecutiva', 'Concesiva', 'Condicional', 'Comparativa'];
  quiz(root, [
    { q: '<i><b>Cum Caesar in Galliam venisset</b>, bellum paravit.</i>', o: Z, a: 0, why: 'Cum histórico: «como César hubiera llegado».' },
    { q: '<i>Edimus <b>ut vivamus</b>.</i>', o: Z, a: 2, why: 'ut + subjuntivo sin intensivo: «para vivir».' },
    { q: '<i>Tam fortis erat <b>ut nemo eum vinceret</b>.</i>', o: Z, a: 3, why: 'tam… ut: «tan fuerte que…».' },
    { q: '<i><b>Quamquam fessi erant</b>, tamen pugnaverunt.</i>', o: Z, a: 4, why: 'quamquam + indicativo y tamen.' },
    { q: '<i><b>Si venies</b>, gaudebo.</i>', o: Z, a: 5, why: 'Condicional real.' },
    { q: '<i>Fugerunt <b>quod hostes timebant</b>.</i>', o: Z, a: 1, why: 'quod + indicativo: «porque».' },
    { q: '<i>Portas clauserunt <b>ne hostes intrarent</b>.</i>', o: Z, a: 2, why: 'ne + subjuntivo: «para que no».' },
    { q: '<i><b>Ut Caesar dixerat</b>, ita fecerunt.</i>', o: Z, a: 6, why: 'ut + indicativo con ita: «como».' },
    { q: '<i><b>Postquam urbem ceperunt</b>, domum redierunt.</i>', o: Z, a: 0, why: 'postquam + perfecto de indicativo.' },
    { q: '<i><b>Cum ditissimus esset</b>, tamen parce vivebat.</i>', o: Z, a: 4, why: 'cum + subjuntivo con tamen: «aunque era riquísimo».' }], 'Frase');
};

/* 9 · evolución fonética */
var EV = [
  ['pŏpŭlum → pueblo', [['pŏpŭlu', 'pérdida de -m final'], ['pŏpolo', 'ŭ > o y -u > -o'], ['pŏplo', 'síncopa de la vocal átona interior'], ['pŏblo', 'sonorización p > b ante l'], ['pueblo', 'diptongación de ŏ tónica > ue']]],
  ['fīlium → hijo', [['fīliu', 'pérdida de -m'], ['fīlio', '-u > -o'], ['fijo', 'grupo -li- + vocal > j'], ['hijo', 'f- inicial > h-']]],
  ['nŏctem → noche', [['nŏcte', 'pérdida de -m'], ['noche', '-ct- > -ch-; la yod impide la diptongación de ŏ']]],
  ['magĭstrum → maestro', [['magĭstru', 'pérdida de -m'], ['magĭstro', '-u > -o'], ['magestro', 'ĭ > e'], ['maestro', 'pérdida de -g- intervocálica']]],
  ['fūrtum → hurto', [['fūrtu', 'pérdida de -m'], ['fūrto', '-u > -o'], ['hurto', 'f- > h-; ū > u']]],
  ['pĕtram → piedra', [['pĕtra', 'pérdida de -m'], ['pĕdra', 'sonorización t > d ante r'], ['piedra', 'diptongación de ĕ tónica > ie']]],
  ['ŏcŭlum → ojo', [['ŏcŭlu', 'pérdida de -m'], ['ŏcŭlo', '-u > -o'], ['ŏclo', 'síncopa'], ['ojo', 'grupo -c\'l- > j; la yod impide la diptongación']]],
  ['clāvem → llave', [['clāve', 'pérdida de -m'], ['llave', 'cl- inicial > ll-']]],
  ['plēnum → lleno', [['plēnu', 'pérdida de -m'], ['plēno', '-u > -o'], ['lleno', 'pl- > ll-; ē > e']]],
  ['factum → hecho', [['factu', 'pérdida de -m'], ['facto', '-u > -o'], ['fecho', '-ct- > -ch- (la yod cierra a > e)'], ['hecho', 'f- > h-']]],
  ['annum → año', [['annu', 'pérdida de -m'], ['anno', '-u > -o'], ['año', '-nn- > ñ']]],
  ['scholam → escuela', [['schola', 'pérdida de -m'], ['escola', 'e protética ante s + consonante'], ['escuela', 'diptongación de ŏ tónica > ue']]],
  ['aurum → oro', [['auru', 'pérdida de -m'], ['auro', '-u > -o'], ['oro', 'diptongo au > o']]],
  ['lŭpum → lobo', [['lŭpu', 'pérdida de -m'], ['lŭpo', '-u > -o'], ['lobo', 'ŭ > o; sonorización p > b']]]];
S.evolucion = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('w', 'Palabra', EV.map(function (e) { return e[0]; })) + '</div><div class="out" data-out></div><div data-b></div>';
  var paso = 0;
  function draw() { var e = EV[SV(root, 'w')], et = e[0].split(' → ')[0];
    $(root, '[data-out]').innerHTML = '<b style="font-size:1.15em">' + et + '</b>' + e[1].slice(0, paso).map(function (p) { return '<br>→ <b>' + p[0] + '</b> <span class="muted">(' + p[1] + ')</span>'; }).join('') + (paso >= e[1].length ? '<br>✓ <b>Resultado: ' + e[0].split(' → ')[1] + '</b>' : '');
    $(root, '[data-b]').innerHTML = (paso < e[1].length ? btn('Siguiente paso →', 'data-s') : '') + btn('Ver todo', 'data-a') + btn('Reiniciar', 'data-r');
    var s = $(root, '[data-s]'); if (s) s.addEventListener('click', function () { paso++; draw(); });
    $(root, '[data-a]').addEventListener('click', function () { paso = 99; draw(); });
    $(root, '[data-r]').addEventListener('click', function () { paso = 0; draw(); }); }
  $(root, '[data-k="w"]').addEventListener('input', function () { paso = 0; draw(); });
  draw();
};

/* 10 · dobletes */
S.dobletes = function (root) {
  var D = [['fabulam', 'habla', 'fábula'], ['clavem', 'llave', 'clave'], ['plenum', 'lleno', 'pleno'], ['directum', 'derecho', 'directo'], ['operam', 'obra', 'ópera'],
           ['laborare', 'labrar', 'laborar'], ['delicatum', 'delgado', 'delicado'], ['rapidum', 'raudo', 'rápido'], ['frigidum', 'frío', 'frígido'], ['legalem', 'leal', 'legal'], ['solitarium', 'soltero', 'solitario']];
  quiz(root, D.map(function (d, i) { var ord = i % 2 === 0 ? [d[1], d[2]] : [d[2], d[1]];
    return { q: 'Del latín <i>' + d[0] + '</i> salen <b>' + d[1] + '</b> y <b>' + d[2] + '</b>. ¿Cuál es la palabra <b>patrimonial</b>?', o: ord, a: ord.indexOf(d[1]), why: '<b>' + d[1] + '</b> ha sufrido la evolución fonética completa; <b>' + d[2] + '</b> es el cultismo, casi igual al latín.' }; }), 'Doblete');
};

/* 11 · autores */
S.autores = function (root) {
  explorador(root, 'Autor', [
    ['Virgilio (70-19 a. C.)', { g: 'épica, poesía bucólica y didáctica', o: 'Eneida, Bucólicas, Geórgicas', p: 'Eneas y la pietas; Dido; el locus amoenus de las églogas de Garcilaso' }],
    ['Ovidio (43 a. C. - 17 d. C.)', { g: 'épica mitológica, elegía amorosa', o: 'Metamorfosis, Amores, Arte de amar, Tristes', p: 'Aracne, Dafne, Píramo y Tisbe en Garcilaso, Shakespeare y Velázquez' }],
    ['Julio César (100-44 a. C.)', { g: 'historiografía (comentarios)', o: 'La guerra de las Galias, La guerra civil', p: 'estilo claro; modelo de prosa en la enseñanza del latín' }],
    ['Tito Livio (h. 59 a. C. - 17 d. C.)', { g: 'historiografía', o: 'Ab urbe condita', p: 'leyendas de Rómulo, Lucrecia o Coriolano' }],
    ['Eutropio (siglo IV)', { g: 'historiografía (resumen)', o: 'Breviarium ab urbe condita', p: 'texto escolar durante siglos' }],
    ['Cicerón (106-43 a. C.)', { g: 'oratoria, filosofía, cartas', o: 'Catilinarias, De officiis, Cartas', p: 'modelo de prosa latina para los humanistas' }],
    ['Horacio (65-8 a. C.)', { g: 'lírica, sátira', o: 'Odas, Epodos, Epístola a los Pisones', p: 'carpe diem, beatus ille, aurea mediocritas' }],
    ['Catulo (h. 84-54 a. C.)', { g: 'lírica', o: 'Poemas a Lesbia', p: 'Odi et amo; poesía amorosa europea' }],
    ['Plauto (h. 254-184 a. C.)', { g: 'comedia', o: 'Anfitrión, La olla, El soldado fanfarrón', p: 'El avaro de Molière' }],
    ['Séneca (h. 4 a. C. - 65 d. C.)', { g: 'tragedia y filosofía estoica', o: 'Medea, Fedra, Cartas a Lucilio', p: 'nacido en Corduba; estoicismo en Quevedo' }],
    ['Marcial (h. 40-104)', { g: 'epigrama', o: 'Epigramas', p: 'nacido en Bílbilis; Quevedo lo imitó' }],
    ['Fedro (siglo I)', { g: 'fábula', o: 'Fábulas', p: 'Samaniego e Iriarte' }]],
    [['g', 'Género'], ['o', 'Obras'], ['p', 'Pervivencia']]);
};

/* 12 · mitos */
S.mitos = function (root) {
  explorador(root, 'Mito', [
    ['Aracne', { p: 'Aracne y Minerva', h: 'Aracne desafía a Minerva en un concurso de tejido; la diosa rompe su tapiz y la convierte en araña.', s: 'castigo de la soberbia (hybris); origen de la araña', f: 'Ovidio, Metamorfosis VI', a: 'Velázquez, Las hilanderas' }],
    ['Apolo y Dafne', { p: 'Apolo, Dafne, Cupido, Peneo', h: 'Cupido hiere a Apolo con una flecha de oro y a Dafne con una de plomo; ella huye y se convierte en laurel.', s: 'el amor no correspondido; origen del laurel, símbolo de Apolo', f: 'Ovidio, Metamorfosis I', a: 'Bernini, Apolo y Dafne; Garcilaso, soneto XIII' }],
    ['Faetón', { p: 'Faetón, el Sol, Júpiter', h: 'Faetón conduce el carro de su padre el Sol, pierde el control y Júpiter lo fulmina para salvar la Tierra.', s: 'la imprudencia juvenil', f: 'Ovidio, Metamorfosis II', a: 'Rubens, La caída de Faetón' }],
    ['Dédalo e Ícaro', { p: 'Dédalo, Ícaro, Minos', h: 'Huyen de Creta con alas de cera; Ícaro vuela demasiado alto, el Sol derrite la cera y cae al mar.', s: 'la desmesura; la prudencia del término medio', f: 'Ovidio, Metamorfosis VIII', a: 'Brueghel, Paisaje con la caída de Ícaro' }],
    ['Orfeo y Eurídice', { p: 'Orfeo, Eurídice, Plutón', h: 'Orfeo baja al inframundo y logra rescatar a Eurídice si no la mira hasta salir; mira atrás y la pierde.', s: 'el poder de la música y el amor frente a la muerte', f: 'Virgilio, Geórgicas IV; Ovidio, Metamorfosis X', a: 'Monteverdi, L’Orfeo; Rubens' }],
    ['Píramo y Tisbe', { p: 'Píramo y Tisbe', h: 'Jóvenes de Babilonia que se aman a escondidas; por un malentendido con una leona ambos se dan muerte junto a una morera.', s: 'amor trágico; origen del color de las moras', f: 'Ovidio, Metamorfosis IV', a: 'Shakespeare, Romeo y Julieta y Sueño de una noche de verano' }],
    ['Narciso y Eco', { p: 'Narciso, Eco', h: 'Eco solo puede repetir palabras ajenas y se consume por Narciso, que se enamora de su propio reflejo y se convierte en flor.', s: 'el castigo del egoísmo; origen del eco y del narciso', f: 'Ovidio, Metamorfosis III', a: 'Caravaggio, Narciso; Dalí, Metamorfosis de Narciso' }],
    ['La Vía Láctea', { p: 'Júpiter, Juno, Hércules', h: 'Júpiter acerca al niño Hércules al pecho de Juno dormida; ella lo aparta y la leche derramada forma la Vía Láctea.', s: 'origen de la galaxia y de su nombre (lac, gala)', f: 'tradición mitográfica griega y latina', a: 'Rubens, El nacimiento de la Vía Láctea (Prado)' }],
    ['Eneas huye de Troya', { p: 'Eneas, Anquises, Ascanio, Creúsa', h: 'En la caída de Troya, Eneas carga con su padre y los Penates y lleva a su hijo; viaja hasta el Lacio.', s: 'la pietas romana; origen divino de Roma y de Augusto', f: 'Virgilio, Eneida II', a: 'Bernini, Eneas, Anquises y Ascanio' }],
    ['Rómulo y Remo', { p: 'Rómulo, Remo, Marte, Rea Silvia, la loba', h: 'Gemelos abandonados en el Tíber, amamantados por una loba; Rómulo funda Roma (753 a. C.) y mata a Remo.', s: 'mito fundacional de Roma', f: 'Tito Livio, Ab urbe condita I', a: 'Loba capitolina (Museos Capitolinos)' }]],
    [['p', 'Personajes'], ['h', 'Historia'], ['s', 'Sentido'], ['f', 'Fuente'], ['a', 'Pervivencia']]);
};

})();
