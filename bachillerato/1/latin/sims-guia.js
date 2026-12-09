/* Simuladores propios de Latín I. Se registran en window.AE_SIMS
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

/* ordenar hechos: E [[hecho, fecha, nota]] en orden cronológico */
function ordena(root, E, intro) {
  var d = document.createElement('div'); root.appendChild(d); var k, fallos;
  d.innerHTML = '<p class="muted">' + (intro || 'Pulsa los hechos del más antiguo al más reciente.') + '</p><div data-b></div><div class="out" data-out></div>' + btn('Barajar de nuevo', 'data-r');
  function start() { k = 0; fallos = 0; var orden = E.map(function (x, i) { return i; }).sort(function () { return Math.random() - .5; });
    $(d, '[data-b]').innerHTML = orden.map(function (i) { return btn(esc(E[i][0]), 'data-i="' + i + '"'); }).join('');
    $(d, '[data-out]').innerHTML = 'Empieza por el más antiguo.';
    $$(d, '[data-i]').forEach(function (b) { b.addEventListener('click', function () { var i = +b.getAttribute('data-i');
      if (i === k) { b.disabled = true; b.innerHTML = (k + 1) + '. ' + esc(E[i][0]) + ' <span class="muted">(' + E[i][1] + ')</span>'; b.style.borderColor = CSS.c6; k++;
        $(d, '[data-out]').innerHTML = (k === E.length ? '✓ <b>¡Completo!</b> Errores: ' + fallos + '. ' : '✓ ') + (E[i][2] || ''); }
      else { fallos++; $(d, '[data-out]').innerHTML = '✗ «' + esc(E[i][0]) + '» fue en ' + E[i][1] + ': todavía no toca.'; } }); }); }
  $(d, '[data-r]').addEventListener('click', start); start();
}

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

/* acento */
var ACW = [['Rō-mā-nus', 1, 'larga (ā)'], ['do-mi-nus', 0, 'breve (mĭ)'], ['fe-nes-tra', 1, 'larga por posición (vocal + s + t)'], ['a-gri-co-la', 1, 'breve (cŏ)'], ['Car-thā-go', 1, 'larga (ā)'],
  ['in-su-la', 0, 'breve (sŭ)'], ['pu-el-la', 1, 'larga por posición (ll)'], ['se-nā-tus', 1, 'larga (ā)'], ['His-pa-ni-a', 0, 'breve (nĭ)'], ['po-pu-lus', 0, 'breve (pŭ)'],
  ['a-mī-cus', 1, 'larga (ī)'], ['le-ge-re', 0, 'breve (gĕ)'], ['mo-nē-re', 1, 'larga (ē)'], ['fī-li-a', 0, 'breve (lĭ)'], ['ma-gis-ter', 1, 'larga por posición (vocal + s + t)'], ['ro-sa', 0, 'dos sílabas']];
S.acento = function (root) {
  var d = document.createElement('div'); root.appendChild(d); var i = 0, ok = 0, n = 0;
  function draw() { var w = ACW[i % ACW.length], s = w[0].split('-'), L = s.length, ton = L === 2 ? 0 : (w[1] ? L - 2 : L - 3);
    d.innerHTML = '<p><b>Palabra ' + (i % ACW.length + 1) + '/' + ACW.length + ':</b> ¿qué sílaba es tónica?</p><div>' + s.map(function (x, k) { return btn(esc(x), 'data-k="' + k + '"'); }).join(' ') + '</div><div class="out" data-out></div>';
    $$(d, '[data-k]').forEach(function (b) { b.addEventListener('click', function () { var k = +b.getAttribute('data-k'), bien = k === ton; n++; if (bien) ok++;
      var pal = s.map(function (x, j) { return j === ton ? '<b style="color:' + CSS.c4 + '">' + esc(x.toUpperCase()) + '</b>' : esc(x); }).join('-');
      $(d, '[data-out]').innerHTML = (bien ? '✓ <b>Correcto.</b> ' : '✗ <b>No.</b> ') + pal + ' · ' + (L === 2 ? 'Las palabras de dos sílabas llevan el acento en la primera.' : 'La penúltima es ' + w[2] + (ton === L - 2 ? ', así que el acento va en ella.' : ', así que el acento retrocede a la antepenúltima.')) +
        '<br><span class="muted">Aciertos: ' + ok + ' de ' + n + '</span> ' + btn('Siguiente →', 'data-n');
      $(d, '[data-n]').addEventListener('click', function () { i++; draw(); }); }); }); }
  draw();
};

/* casos de la primera y segunda */
S.casos1 = function (root) {
  quiz(root, [
    { q: '<i><b>Puella</b> rosas amat.</i>', o: ['Nominativo: sujeto', 'Acusativo: CD', 'Dativo: CI', 'Ablativo'], a: 0, why: 'puella, N sg, concuerda con amat.' },
    { q: '<i>Puella <b>rosas</b> amat.</i>', o: ['Acusativo: CD', 'Nominativo: sujeto', 'Genitivo: CN', 'Dativo: CI'], a: 0, why: 'Ac pl en -as.' },
    { q: '<i>Filia <b>agricolae</b> laeta est.</i>', o: ['Genitivo: CN «del agricultor»', 'Dativo: CI', 'Nominativo plural', 'Vocativo'], a: 0, why: 'Complementa a filia.' },
    { q: '<i>Nauta <b>puellis</b> rosas dat.</i>', o: ['Dativo: CI «a las niñas»', 'Ablativo: CC', 'Nominativo', 'Acusativo'], a: 0, why: 'Con dare, el dativo es el destinatario.' },
    { q: '<i>Poeta <b>cum amicis</b> ambulat.</i>', o: ['Ablativo de compañía', 'Dativo: CI', 'Acusativo', 'Genitivo'], a: 0, why: 'cum + ablativo.' },
    { q: '<i><b>Marce</b>, veni!</i>', o: ['Vocativo: llamada', 'Nominativo', 'Acusativo', 'Ablativo'], a: 0, why: 'Vocativo de Marcus en -e.' },
    { q: '<i>Insula <b>magna</b> est.</i>', o: ['Nominativo: atributo', 'Ablativo', 'Acusativo', 'Vocativo'], a: 0, why: 'Con sum, el atributo va en nominativo.' },
    { q: '<i>Romani <b>templa</b> aedificant.</i>', o: ['Acusativo plural neutro: CD', 'Nominativo singular femenino', 'Ablativo singular', 'Genitivo'], a: 0, why: 'Neutro plural en -a; el sujeto es Romani.' },
    { q: '<i>Agricola <b>sagittis</b> lupum necat.</i>', o: ['Ablativo instrumental «con flechas»', 'Dativo: CI', 'Genitivo', 'Nominativo plural'], a: 0, why: 'sagitta, -ae; el instrumento va en ablativo.' }
  ], 'Oración');
};

/* preposiciones */
S.preposiciones = function (root) {
  quiz(root, [
    { q: '<i>in urbem</i>', o: ['«a la ciudad» (in + Ac)', '«en la ciudad»', '«desde la ciudad»', '«por la ciudad»'], a: 0, why: 'Movimiento hacia: adónde.' },
    { q: '<i>in urbe</i>', o: ['«en la ciudad» (in + Ab)', '«a la ciudad»', '«contra la ciudad»', '«sin ciudad»'], a: 0, why: 'Situación: dónde.' },
    { q: '<i>ex oppido</i>', o: ['«desde (dentro de) la fortaleza» (Ab)', '«hacia la fortaleza»', '«en la fortaleza»', '«por la fortaleza»'], a: 0, why: 'Procedencia: de dónde.' },
    { q: '<i>per agros</i>', o: ['«a través de los campos» (Ac)', '«en los campos»', '«desde los campos»', '«sin campos»'], a: 0, why: 'Por dónde.' },
    { q: '<i>post bellum</i>', o: ['«después de la guerra» (Ac)', '«antes de la guerra»', '«en la guerra»', '«por la guerra»'], a: 0, why: 'post rige acusativo.' },
    { q: '<i>sine periculo</i>', o: ['«sin peligro» (Ab)', '«con peligro»', '«por el peligro»', '«tras el peligro»'], a: 0, why: 'sine rige ablativo.' },
    { q: '<i>Carthaginem</i> (con verbo de movimiento)', o: ['«a Cartago» (Ac sin preposición)', '«en Cartago»', '«desde Cartago»', '«de Cartago»'], a: 0, why: 'Con nombres de ciudad, sin preposición.' },
    { q: '<i>Romae</i>', o: ['«en Roma» (locativo)', '«a Roma»', '«desde Roma»', '«por Roma»'], a: 0, why: 'Locativo de los nombres de la 1.ª.' },
    { q: '<i>propter iniuriam</i>', o: ['«a causa de la ofensa» (Ac)', '«sin ofensa»', '«con ofensa»', '«ante la ofensa»'], a: 0, why: 'propter = causa.' },
    { q: '<i>a portu</i>', o: ['«desde el puerto» (Ab)', '«al puerto»', '«en el puerto»', '«por el puerto»'], a: 0, why: 'a/ab + ablativo: procedencia.' }
  ], 'Complemento');
};

/* perfecto y pronombres */
S.perfecto = function (root) {
  quiz(root, [
    { q: '<i>rexerunt</i>', o: ['3.ª pl perfecto: «gobernaron»', '3.ª pl presente', '3.ª pl futuro', '3.ª pl imperfecto'], a: 0, why: 'Tema rex- + -erunt.' },
    { q: '<i>amaveras</i>', o: ['2.ª sg pluscuamperfecto: «habías amado»', '2.ª sg imperfecto', '2.ª sg perfecto', '2.ª sg futuro perfecto'], a: 0, why: 'amav- + -eras.' },
    { q: '<i>audivisti</i>', o: ['2.ª sg perfecto: «oíste»', '2.ª pl presente', '2.ª sg futuro', '3.ª sg perfecto'], a: 0, why: '-isti es exclusivo del perfecto.' },
    { q: '<i>fuerint</i>', o: ['3.ª pl futuro perfecto de sum: «habrán sido»', '3.ª pl perfecto', '3.ª pl presente', '3.ª pl imperfecto'], a: 0, why: 'fu- + -erint.' },
    { q: '<i>regit</i> frente a <i>rexit</i>', o: ['regit presente, rexit perfecto', 'Los dos son perfecto', 'regit perfecto, rexit presente', 'Los dos son presente'], a: 0, why: 'El tema cambia: reg- / rex-.' },
    { q: '<i>Liber <b>quem</b> legis</i>', o: ['Relativo masculino sg, Ac: CD de legis', 'Nominativo: sujeto', 'Concuerda en caso con liber', 'Dativo'], a: 0, why: 'Género y número del antecedente; caso por su función.' },
    { q: '<i><b>Hic</b> puer</i>', o: ['«este niño»', '«aquel niño»', '«ese niño»', '«el mismo niño»'], a: 0, why: 'hic = este.' },
    { q: '<i>Marcus <b>eius</b> librum legit.</i>', o: ['«el libro de él (de otro)»', '«su propio libro»', '«este libro»', '«el libro que»'], a: 0, why: 'eius no es reflexivo.' },
    { q: '<i>Da <b>mihi</b> librum!</i>', o: ['Dativo de ego: «dame»', 'Acusativo de ego', 'Nominativo', 'Posesivo'], a: 0, why: 'mihi = a mí.' }
  ], 'Forma');
};

/* traducción guiada */
var TR = [
  ['Agricola filiae rosas dat.', ['dat: 3.ª sg presente de do, «da»', 'Sujeto: agricola (N sg, masculino de la 1.ª)', 'filiae: D sg (CI) · rosas: Ac pl (CD)', '«El agricultor da rosas a su hija»']],
  ['Romani in Hispaniam venerunt et multa oppida ceperunt.', ['venerunt (perfecto de venio) y ceperunt (perfecto de capio), unidos por et', 'Sujeto común: Romani (N pl)', 'in Hispaniam: in + Ac (adónde) · multa oppida: Ac pl neutro (CD)', '«Los romanos llegaron a Hispania y tomaron muchas ciudades»']],
  ['Magister pueris fabulas Phaedri narrabat.', ['narrabat: 3.ª sg imperfecto de narro', 'Sujeto: magister (N sg, 2.ª en -er)', 'pueris: D pl (CI) · fabulas: Ac pl (CD) · Phaedri: G sg (CN)', '«El maestro contaba a los niños las fábulas de Fedro»']],
  ['Consul cum militibus ex urbe discessit.', ['discessit: 3.ª sg perfecto de discedo, «se marchó»', 'Sujeto: consul (N sg, 3.ª)', 'cum militibus: Ab (compañía) · ex urbe: Ab (de dónde)', '«El cónsul se marchó de la ciudad con los soldados»']],
  ['Carthago Nova magna et pulchra urbs erat; multi mercatores in portu habitabant.', ['erat (imperfecto de sum) y habitabant (imperfecto de habito)', '1.ª: sujeto Carthago Nova; atributo magna et pulchra urbs · 2.ª: sujeto multi mercatores', 'in portu: in + Ab (4.ª), dónde', '«Cartagena era una ciudad grande y hermosa; muchos comerciantes vivían en el puerto»']],
  ['Hannibal, quem Romani timebant, Alpes transiit.', ['Verbo principal: transiit (perfecto de transeo) · relativo: timebant', 'Sujeto principal: Hannibal · en la relativa: Romani', 'quem: Ac masc sg, CD de timebant (antecedente Hannibal) · Alpes: Ac pl (CD de transiit)', '«Aníbal, al que temían los romanos, atravesó los Alpes»']]];
S.traduce = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('s', 'Oración', TR.map(function (t, i) { return (i + 1) + '. ' + t[0].slice(0, 38) + (t[0].length > 38 ? '…' : ''); })) + '</div><div data-o></div>';
  var pasos = ['1. Verbo(s)', '2. Sujeto', '3. Complementos', '4. Traducción'];
  wire(root, function () { var t = TR[SV(root, 's')], k = 0;
    function draw() { $(root, '[data-o]').innerHTML = '<p style="font-size:1.15em"><i>' + esc(t[0]) + '</i></p>' + t[1].slice(0, k).map(function (x, j) { return '<p><b>' + pasos[j] + ':</b> ' + esc(x) + '</p>'; }).join('') +
      (k < 4 ? btn('Desvelar ' + pasos[k].slice(3).toLowerCase() + ' →', 'data-n') : btn('Empezar de nuevo', 'data-n'));
      $(root, '[data-n]').addEventListener('click', function () { k = k < 4 ? k + 1 : 0; draw(); }); }
    draw(); });
};

/* cronología */
S.cronologia = function (root) {
  ordena(root, [['Fundación legendaria de Roma', '753 a. C.', 'Rómulo, según la tradición.'], ['Comienzo de la República', '509 a. C.', 'Expulsión de Tarquinio el Soberbio.'], ['Ley de las Doce Tablas', 'h. 450 a. C.', 'Primeras leyes escritas.'],
    ['Comienzo de las guerras púnicas', '264 a. C.', 'Contra Cartago, por Sicilia.'], ['Los romanos desembarcan en Ampurias', '218 a. C.', 'Segunda guerra púnica.'], ['Escipión toma Carthago Nova', '209 a. C.', 'Golpe a la base de Aníbal en Hispania.'],
    ['Destrucción de Cartago', '146 a. C.', 'Fin de la tercera guerra púnica.'], ['Asesinato de Julio César', '44 a. C.', 'Idus de marzo.'], ['Octavio recibe el título de Augusto', '27 a. C.', 'Comienza el Imperio.'],
    ['Edicto de Caracalla', '212', 'Ciudadanía para casi todos los libres.'], ['Edicto de Milán', '313', 'Libertad de culto para los cristianos.'], ['División del Imperio', '395', 'Muerte de Teodosio.'], ['Fin del Imperio de Occidente', '476', 'Rómulo Augústulo es depuesto.']]);
};

/* Carthago Nova */
S.carthago = function (root) {
  explorador(root, 'Lugar', [
    ['Teatro romano', { q: 'Edificio para representaciones teatrales con cávea (gradas), orchestra y scaena (escena con columnas).', c: 'Cávea, orchestra, frente escénico y museo; redescubierto en 1988 bajo el barrio antiguo.', e: 'Época de Augusto (finales del s. I a. C.).', l: 'cavea «grada», scaena «escena», orchestra' }],
    ['Barrio del Foro Romano (Molinete)', { q: 'Zona pública junto al foro: termas, un edificio con atrio y calles porticadas.', c: 'Restos de termas, edificios y calles; parque arqueológico.', e: 'Siglos I a. C.-II d. C., con reformas.', l: 'forum, thermae «termas», porticus' }],
    ['Augusteum', { q: 'Sede del culto al emperador, a cargo de una asociación.', c: 'Restos del edificio con pavimentos.', e: 'Siglo I d. C.', l: 'Augustus, collegium' }],
    ['Casa de la Fortuna', { q: 'Domus: vivienda de una familia acomodada.', c: 'Habitaciones con pinturas murales y mosaicos; un tramo de calle.', e: 'Siglo I a. C.-I d. C.', l: 'domus, atrium, cubiculum «dormitorio», triclinium «comedor»' }],
    ['Minas de plata de la sierra', { q: 'Explotaciones de plata y plomo que hicieron rica a la ciudad.', c: 'Pozos y escoriales antiguos entre Cartagena y La Unión.', e: 'Época púnica y romana (y mucho después).', l: 'argentum «plata», plumbum «plomo», metallum «mina»' }],
    ['Begastri (Cehegín)', { q: 'Ciudad en un cerro, romana y luego visigoda.', c: 'Muralla, restos urbanos e inscripciones.', e: 'De época ibérica a visigoda.', l: 'oppidum, municipium' }],
    ['Los Villaricos (Mula)', { q: 'Villa romana: explotación agrícola con vivienda del dueño.', c: 'Zona residencial, termas y almazara para el aceite.', e: 'Siglos I-V d. C.', l: 'villa, oleum «aceite», torcular «prensa»' }]],
    [['q', 'Qué era'], ['c', 'Qué se conserva'], ['e', 'Época'], ['l', 'Palabras latinas']]);
};

})();
