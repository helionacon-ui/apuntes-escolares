/* Simuladores propios de Griego I. Se registran en window.AE_SIMS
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
function tablaH(cab, filas) { return '<table style="border-collapse:collapse;margin:6px 0;font-size:.95em"><tr><th></th>' + cab.map(function (c) { return '<th style="padding:3px 10px;color:var(--tc)">' + c + '</th>'; }).join('') + '</tr>' + filas.map(function (f) { return '<tr><td style="padding:3px 8px;color:var(--muted);font-weight:700">' + f[0] + '</td>' + f.slice(1).map(function (x) { return '<td style="padding:3px 10px;border-top:1px solid var(--line)">' + x + '</td>'; }).join('') + '</tr>'; }).join('') + '</table>'; }
function rota(items) { return items.map(function (it, i) { var k = i % it.o.length, o = it.o.slice(k).concat(it.o.slice(0, k));
  return { q: it.q, o: o, a: o.indexOf(it.o[it.a]), why: it.why }; }); }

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

/* 1 · alfabeto y transcripción */
S.alfabeto = function (root) {
  explorador(root, 'Palabra griega', [
    ['φιλοσοφία', { s: 'amor a la sabiduría', l: 'philosophia', c: 'filosofía', r: 'φ > ph > f; la -ία final se mantiene' }],
    ['θέατρον', { s: 'lugar para mirar', l: 'theatrum', c: 'teatro', r: 'θ > th > t; -ον > -um > -o' }],
    ['ψυχή', { s: 'alma, aliento', l: 'psyche', c: 'psique', r: 'ψ > ps; υ > y > i; χ > ch > qu' }],
    ['χορός', { s: 'danza, grupo que canta', l: 'chorus', c: 'coro', r: 'χ > ch > c; -ος > -us > -o' }],
    ['Αἰσχύλος', { s: 'nombre del trágico', l: 'Aeschylus', c: 'Esquilo', r: 'αι > ae > e; χ > ch > qu; υ > y > i' }],
    ['Φοῖβος', { s: 'el brillante (Apolo)', l: 'Phoebus', c: 'Febo', r: 'φ > f; οι > oe > e' }],
    ['ἱστορία', { s: 'investigación', l: 'historia', c: 'historia', r: 'espíritu áspero > h' }],
    ['ῥυθμός', { s: 'movimiento regular', l: 'rhythmus', c: 'ritmo', r: 'ῥ > rh > r; υ > y > i; θ > th > t' }],
    ['Μοῦσα', { s: 'diosa de las artes', l: 'Musa', c: 'musa', r: 'ου > u' }],
    ['ἄγγελος', { s: 'mensajero', l: 'angelus', c: 'ángel', r: 'γγ > ng' }],
    ['εἰκών', { s: 'imagen', l: 'icon (latín tardío)', c: 'icono', r: 'ει > i' }],
    ['κύκλος', { s: 'círculo', l: 'cyclus', c: 'ciclo', r: 'κ > c; υ > y > i' }],
    ['Ὅμηρος', { s: 'el poeta épico', l: 'Homerus', c: 'Homero', r: 'espíritu áspero > h; η > e; -ος > -us > -o' }],
    ['ὕδωρ', { s: 'agua', l: 'hydr- (en compuestos)', c: 'hidro- (hidráulico)', r: 'espíritu áspero > h; υ > y > i' }]],
    [['s', 'Significado'], ['l', 'En latín'], ['c', 'En castellano'], ['r', 'Reglas']]);
};

/* 2 · declinador */
var ART = { m: ['ὁ', 'ὦ', 'τόν', 'τοῦ', 'τῷ', 'οἱ', 'ὦ', 'τούς', 'τῶν', 'τοῖς'], f: ['ἡ', 'ὦ', 'τήν', 'τῆς', 'τῇ', 'αἱ', 'ὦ', 'τάς', 'τῶν', 'ταῖς'], n: ['τό', 'ὦ', 'τό', 'τοῦ', 'τῷ', 'τά', 'ὦ', 'τά', 'τῶν', 'τοῖς'] };
var DEC = {
  'ὁ λόγος, -ου (2.ª)': ['m', 'λόγος', 'λόγε', 'λόγον', 'λόγου', 'λόγῳ', 'λόγοι', 'λόγοι', 'λόγους', 'λόγων', 'λόγοις'],
  'τὸ δῶρον, -ου (2.ª n.)': ['n', 'δῶρον', 'δῶρον', 'δῶρον', 'δώρου', 'δώρῳ', 'δῶρα', 'δῶρα', 'δῶρα', 'δώρων', 'δώροις'],
  'ἡ χώρα, -ας (1.ª)': ['f', 'χώρα', 'χώρα', 'χώραν', 'χώρας', 'χώρᾳ', 'χῶραι', 'χῶραι', 'χώρας', 'χωρῶν', 'χώραις'],
  'ἡ γνώμη, -ης (1.ª)': ['f', 'γνώμη', 'γνώμη', 'γνώμην', 'γνώμης', 'γνώμῃ', 'γνῶμαι', 'γνῶμαι', 'γνώμας', 'γνωμῶν', 'γνώμαις'],
  'ἡ θάλαττα, -ης (1.ª)': ['f', 'θάλαττα', 'θάλαττα', 'θάλατταν', 'θαλάττης', 'θαλάττῃ', 'θάλατται', 'θάλατται', 'θαλάττας', 'θαλαττῶν', 'θαλάτταις'],
  'ὁ πολίτης, -ου (1.ª m.)': ['m', 'πολίτης', 'πολῖτα', 'πολίτην', 'πολίτου', 'πολίτῃ', 'πολῖται', 'πολῖται', 'πολίτας', 'πολιτῶν', 'πολίταις'],
  'ὁ φύλαξ, -ακος (3.ª)': ['m', 'φύλαξ', 'φύλαξ', 'φύλακα', 'φύλακος', 'φύλακι', 'φύλακες', 'φύλακες', 'φύλακας', 'φυλάκων', 'φύλαξι(ν)'],
  'ὁ ῥήτωρ, -ορος (3.ª)': ['m', 'ῥήτωρ', 'ῥῆτορ', 'ῥήτορα', 'ῥήτορος', 'ῥήτορι', 'ῥήτορες', 'ῥήτορες', 'ῥήτορας', 'ῥητόρων', 'ῥήτορσι(ν)'],
  'τὸ σῶμα, -ατος (3.ª n.)': ['n', 'σῶμα', 'σῶμα', 'σῶμα', 'σώματος', 'σώματι', 'σώματα', 'σώματα', 'σώματα', 'σωμάτων', 'σώμασι(ν)'],
  'ἡ πόλις, -εως (3.ª, tema en -ι)': ['f', 'πόλις', 'πόλι', 'πόλιν', 'πόλεως', 'πόλει', 'πόλεις', 'πόλεις', 'πόλεις', 'πόλεων', 'πόλεσι(ν)'],
  'ὁ βασιλεύς, -έως (3.ª, tema en -ευ)': ['m', 'βασιλεύς', 'βασιλεῦ', 'βασιλέα', 'βασιλέως', 'βασιλεῖ', 'βασιλῆς', 'βασιλῆς', 'βασιλέας', 'βασιλέων', 'βασιλεῦσι(ν)'],
  'τὸ γένος, -ους (3.ª, tema en -σ)': ['n', 'γένος', 'γένος', 'γένος', 'γένους', 'γένει', 'γένη', 'γένη', 'γένη', 'γενῶν', 'γένεσι(ν)'] };
var CASOS = ['Nominativo', 'Vocativo', 'Acusativo', 'Genitivo', 'Dativo'];
S.declina = function (root) {
  var K = Object.keys(DEC);
  root.innerHTML += '<div class="ctl">' + sel('n', 'Sustantivo', K) + sel('m', 'Modo', ['Ver todo', 'Ocultar el plural', 'Ocultar el singular']) + '</div><div class="out" data-out></div>';
  wire(root, function () { var f = DEC[K[SV(root, 'n')]], m = SV(root, 'm'), a = ART[f[0]];
    var h = function (x) { return '<span style="color:var(--line);background:var(--line);border-radius:4px">' + x + '</span>'; };
    var cel = function (i) { return '<span class="muted">' + a[i] + '</span> <b>' + f[i + 1] + '</b>'; };
    $(root, '[data-out]').innerHTML = tablaH(['Singular', 'Plural'], CASOS.map(function (c, i) { return [c, m === 2 ? h(cel(i)) : cel(i), m === 1 ? h(cel(i + 5)) : cel(i + 5)]; })) +
      '<span class="muted">' + (f[0] === 'n' ? 'Neutro: nominativo, vocativo y acusativo son iguales; el plural acaba en -α. ' : '') + (m ? 'Di en voz alta las formas ocultas y vuelve a «Ver todo» para comprobarlas.' : 'Elige «Ocultar» para practicar de memoria. El vocativo se introduce con ὦ.') + '</span>'; });
};

/* 3 · tercera declinación */
S.tercera = function (root) {
  quiz(root, rota([
    { q: '¿Cuál es el tema de <b>φύλαξ, φύλακος</b>?', o: ['φυλακ-', 'φυλαξ-', 'φυλα-', 'φυλακο-'], a: 0, why: 'Se quita -ος al genitivo.' },
    { q: '<b>τοῖς ῥήτορσιν</b> es…', o: ['Dativo plural', 'Genitivo plural', 'Acusativo plural', 'Dativo singular'], a: 0, why: 'Desinencia -σι(ν).' },
    { q: '<b>τῆς πόλεως</b> es…', o: ['Genitivo singular', 'Genitivo plural', 'Nominativo plural', 'Dativo singular'], a: 0, why: 'Tema en -ι, genitivo -εως.' },
    { q: '<b>τὰ γένη</b> es…', o: ['N/Ac plural neutro de γένος', 'Nominativo singular femenino', 'Genitivo singular', 'Dativo plural'], a: 0, why: 'De *γένεσ-α > γένεα > γένη.' },
    { q: '<b>τοῦ γένους</b> es…', o: ['Genitivo singular', 'Acusativo plural', 'Nominativo', 'Dativo'], a: 0, why: 'De *γένεσ-ος > γένεος > γένους.' },
    { q: '<b>τὸν βασιλέα</b> es…', o: ['Acusativo singular', 'Acusativo plural', 'Nominativo', 'Genitivo'], a: 0, why: 'Tema en -ευ.' },
    { q: '<b>σώμασι</b> procede de…', o: ['σώματ-σι, con caída de la τ', 'σωμα-σι sin cambios', 'σωματ-ι', 'σωμ-ασι'], a: 0, why: 'La dental cae ante σ.' },
    { q: '<b>ἀληθής, -ές</b> es un adjetivo…', o: ['De la 3.ª, tema en -σ', 'De la 1.ª-2.ª', 'De tres terminaciones', 'Indeclinable'], a: 0, why: 'Como γένος.' },
    { q: 'Comparativo de <b>ἀγαθός</b>:', o: ['ἀμείνων', 'ἄριστος', 'ἀγαθώτερος', 'μείζων'], a: 0, why: 'También βελτίων, κρείττων.' },
    { q: '<b>ἀνδρός</b> es genitivo de…', o: ['ἀνήρ', 'ἄνθρωπος', 'ἀνδρεῖος', 'ἀνθός'], a: 0, why: 'ἀνήρ, ἀνδρός, ὁ: «hombre, varón».' }]), 'Forma');
};

/* 4 · pronombres */
S.pronombres = function (root) {
  quiz(root, rota([
    { q: '<i><b>αὐτὸς</b> ὁ στρατηγὸς ἦλθεν.</i>', o: ['«En persona, mismo» (predicativo)', '«El mismo» (atributivo)', '«Él» (personal)', 'Reflexivo'], a: 0, why: 'Fuera del grupo artículo + nombre.' },
    { q: '<i>ὁ <b>αὐτὸς</b> ἀνὴρ ἦλθεν.</i>', o: ['«El mismo»', '«En persona»', '«Él»', '«Este»'], a: 0, why: 'Entre artículo y nombre.' },
    { q: '<i>εἶδον <b>αὐτόν</b>.</i>', o: ['«Lo» (pronombre de 3.ª persona)', '«El mismo»', '«En persona»', 'Reflexivo'], a: 0, why: 'Caso oblicuo sin artículo: personal.' },
    { q: '<i><b>τίς</b> ἦλθεν;</i>', o: ['Interrogativo «¿quién?»', 'Indefinido «alguien»', 'Relativo', 'Demostrativo'], a: 0, why: 'Acento agudo y signo «;».' },
    { q: '<i>ἦλθέ <b>τις</b>.</i>', o: ['Indefinido «alguien»', 'Interrogativo', 'Relativo', 'Personal'], a: 0, why: 'Enclítico.' },
    { q: '<i>ὁ ἀνὴρ <b>ὃν</b> εἶδες.</i>', o: ['Relativo, acusativo (CD)', 'Artículo', 'Interrogativo', 'Demostrativo'], a: 0, why: 'Toma el caso de su función.' },
    { q: '<i><b>οὗτος</b> ὁ ἀνὴρ σοφός ἐστιν.</i>', o: ['Demostrativo «este»', '«Aquel»', 'Relativo', '«Mismo»'], a: 0, why: 'οὗτος, αὕτη, τοῦτο.' },
    { q: '<i>γνῶθι <b>σεαυτόν</b>.</i>', o: ['Reflexivo de 2.ª persona', 'Personal', 'Recíproco', 'Demostrativo'], a: 0, why: '«Conócete a ti mismo».' },
    { q: '<i>φιλοῦσιν <b>ἀλλήλους</b>.</i>', o: ['Recíproco «unos a otros»', 'Reflexivo', 'Indefinido', 'Relativo'], a: 0, why: '«Se aman unos a otros».' }]), 'Pronombre');
};

/* 5 · conjugador */
var CJ = {
  'λύω (regular)': {
    'Presente ind. activo': ['λύω', 'λύεις', 'λύει', 'λύομεν', 'λύετε', 'λύουσι(ν)'], 'Imperfecto activo': ['ἔλυον', 'ἔλυες', 'ἔλυε(ν)', 'ἐλύομεν', 'ἐλύετε', 'ἔλυον'],
    'Futuro activo': ['λύσω', 'λύσεις', 'λύσει', 'λύσομεν', 'λύσετε', 'λύσουσι(ν)'], 'Aoristo activo': ['ἔλυσα', 'ἔλυσας', 'ἔλυσε(ν)', 'ἐλύσαμεν', 'ἐλύσατε', 'ἔλυσαν'],
    'Perfecto activo': ['λέλυκα', 'λέλυκας', 'λέλυκε(ν)', 'λελύκαμεν', 'λελύκατε', 'λελύκασι(ν)'], 'Presente subjuntivo activo': ['λύω', 'λύῃς', 'λύῃ', 'λύωμεν', 'λύητε', 'λύωσι(ν)'],
    'Presente optativo activo': ['λύοιμι', 'λύοις', 'λύοι', 'λύοιμεν', 'λύοιτε', 'λύοιεν'], 'Presente medio-pasivo': ['λύομαι', 'λύῃ (λύει)', 'λύεται', 'λυόμεθα', 'λύεσθε', 'λύονται'],
    'Imperfecto medio-pasivo': ['ἐλυόμην', 'ἐλύου', 'ἐλύετο', 'ἐλυόμεθα', 'ἐλύεσθε', 'ἐλύοντο'], 'Aoristo medio': ['ἐλυσάμην', 'ἐλύσω', 'ἐλύσατο', 'ἐλυσάμεθα', 'ἐλύσασθε', 'ἐλύσαντο'],
    'Aoristo pasivo': ['ἐλύθην', 'ἐλύθης', 'ἐλύθη', 'ἐλύθημεν', 'ἐλύθητε', 'ἐλύθησαν'], 'Futuro pasivo': ['λυθήσομαι', 'λυθήσῃ', 'λυθήσεται', 'λυθησόμεθα', 'λυθήσεσθε', 'λυθήσονται'],
    'Perfecto medio-pasivo': ['λέλυμαι', 'λέλυσαι', 'λέλυται', 'λελύμεθα', 'λέλυσθε', 'λέλυνται'] },
  'λείπω (aoristo temático)': {
    'Presente ind. activo': ['λείπω', 'λείπεις', 'λείπει', 'λείπομεν', 'λείπετε', 'λείπουσι(ν)'], 'Imperfecto activo': ['ἔλειπον', 'ἔλειπες', 'ἔλειπε(ν)', 'ἐλείπομεν', 'ἐλείπετε', 'ἔλειπον'],
    'Futuro activo': ['λείψω', 'λείψεις', 'λείψει', 'λείψομεν', 'λείψετε', 'λείψουσι(ν)'], 'Aoristo activo': ['ἔλιπον', 'ἔλιπες', 'ἔλιπε(ν)', 'ἐλίπομεν', 'ἐλίπετε', 'ἔλιπον'] },
  'τιμάω (contracto en -αω)': {
    'Presente ind. activo': ['τιμῶ', 'τιμᾷς', 'τιμᾷ', 'τιμῶμεν', 'τιμᾶτε', 'τιμῶσι(ν)'], 'Imperfecto activo': ['ἐτίμων', 'ἐτίμας', 'ἐτίμα', 'ἐτιμῶμεν', 'ἐτιμᾶτε', 'ἐτίμων'],
    'Futuro activo': ['τιμήσω', 'τιμήσεις', 'τιμήσει', 'τιμήσομεν', 'τιμήσετε', 'τιμήσουσι(ν)'], 'Aoristo activo': ['ἐτίμησα', 'ἐτίμησας', 'ἐτίμησε(ν)', 'ἐτιμήσαμεν', 'ἐτιμήσατε', 'ἐτίμησαν'],
    'Aoristo pasivo': ['ἐτιμήθην', 'ἐτιμήθης', 'ἐτιμήθη', 'ἐτιμήθημεν', 'ἐτιμήθητε', 'ἐτιμήθησαν'] },
  'ποιέω (contracto en -εω)': {
    'Presente ind. activo': ['ποιῶ', 'ποιεῖς', 'ποιεῖ', 'ποιοῦμεν', 'ποιεῖτε', 'ποιοῦσι(ν)'], 'Imperfecto activo': ['ἐποίουν', 'ἐποίεις', 'ἐποίει', 'ἐποιοῦμεν', 'ἐποιεῖτε', 'ἐποίουν'],
    'Aoristo activo': ['ἐποίησα', 'ἐποίησας', 'ἐποίησε(ν)', 'ἐποιήσαμεν', 'ἐποιήσατε', 'ἐποίησαν'] },
  'εἰμί (ser)': {
    'Presente ind.': ['εἰμί', 'εἶ', 'ἐστί(ν)', 'ἐσμέν', 'ἐστέ', 'εἰσί(ν)'], 'Imperfecto': ['ἦ (ἦν)', 'ἦσθα', 'ἦν', 'ἦμεν', 'ἦτε', 'ἦσαν'],
    'Futuro': ['ἔσομαι', 'ἔσῃ', 'ἔσται', 'ἐσόμεθα', 'ἔσεσθε', 'ἔσονται'], 'Presente subjuntivo': ['ὦ', 'ᾖς', 'ᾖ', 'ὦμεν', 'ἦτε', 'ὦσι(ν)'],
    'Presente optativo': ['εἴην', 'εἴης', 'εἴη', 'εἶμεν', 'εἶτε', 'εἶεν'] } };
var NOTA = { 'Imperfecto': 'Aumento + tema de presente + desinencias secundarias.', 'Futuro': 'Tema + σ + desinencias primarias (sin aumento).', 'Aoristo activo': 'Aumento + tema + σα (o tema de aoristo temático sin σ).',
  'Perfecto': 'Reduplicación + tema (+ κ en activa).', 'Aoristo pasivo': 'Aumento + tema + θη + desinencias secundarias activas.', 'Aoristo medio': 'Aumento + tema + σα + desinencias medias.',
  'subjuntivo': 'Vocal temática larga (ω / η).', 'optativo': 'Sufijo -οι- / -ιη-.', 'medio-pasivo': 'Desinencias -μαι, -σαι, -ται… / -μην, -σο, -το…', 'Presente': 'Tema de presente + desinencias primarias.' };
var PER = ['1.ª sg', '2.ª sg', '3.ª sg', '1.ª pl', '2.ª pl', '3.ª pl'];
S.conjuga = function (root) {
  var K = Object.keys(CJ);
  root.innerHTML += '<div class="ctl">' + sel('v', 'Verbo', K) + '<span data-ts></span></div><div class="out" data-out></div>';
  function tiempos() { var T = Object.keys(CJ[K[SV(root, 'v')]]); $(root, '[data-ts]').innerHTML = sel('t', 'Tiempo', T);
    $(root, '[data-k="t"]').addEventListener('input', draw); }
  function draw() { var V = CJ[K[SV(root, 'v')]], T = Object.keys(V), t = T[SV(root, 't')], f = V[t], n = '';
    Object.keys(NOTA).forEach(function (k) { if (!n && t.indexOf(k) > -1) n = NOTA[k]; });
    $(root, '[data-out]').innerHTML = tablaH([t], PER.map(function (p, i) { return [p, '<b>' + f[i] + '</b>']; })) + '<span class="muted">' + n + '</span>'; }
  $(root, '[data-k="v"]').addEventListener('input', function () { tiempos(); draw(); });
  tiempos(); draw();
};

/* 8 · casos y preposiciones */
S.casos = function (root) {
  var Z = ['Complemento directo', 'Complemento del nombre', 'Complemento indirecto', 'Dativo posesivo', 'Instrumento', 'Tiempo', 'Agente', 'Dirección'];
  quiz(root, [
    { q: '<i>οἱ Ἕλληνες <b>τὴν πόλιν</b> ἔλαβον.</i>', o: Z, a: 0, why: 'Acusativo sin preposición.' },
    { q: '<i>ἡ οἰκία <b>τοῦ πατρός</b>.</i>', o: Z, a: 1, why: 'Genitivo: «del padre».' },
    { q: '<i>δίδωμι <b>τῷ παιδί</b> τὸ βιβλίον.</i>', o: Z, a: 2, why: 'Dativo: «al niño».' },
    { q: '<i>ἔστι <b>μοι</b> ἵππος.</i>', o: Z, a: 3, why: '«Tengo un caballo».' },
    { q: '<i>βάλλουσι <b>λίθοις</b>.</i>', o: Z, a: 4, why: '«Con piedras».' },
    { q: '<i><b>τῇ ὑστεραίᾳ</b> ἀπῆλθον.</i>', o: Z, a: 5, why: '«Al día siguiente».' },
    { q: '<i>ἡ πόλις ἐλήφθη <b>ὑπὸ τῶν πολεμίων</b>.</i>', o: Z, a: 6, why: 'ὑπό + genitivo con pasiva.' },
    { q: '<i>ἦλθον <b>εἰς τὰς Ἀθήνας</b>.</i>', o: Z, a: 7, why: 'εἰς + acusativo.' },
    { q: '<i>ἔμεινε <b>τρεῖς ἡμέρας</b>.</i>', o: Z, a: 5, why: 'Acusativo de extensión: «durante tres días».' }], 'Frase');
};

/* 10 · raíces */
S.raices = function (root) {
  explorador(root, 'Raíz', [
    ['θεός (dios)', { d: 'teología, ateo, politeísmo, entusiasmo, teocracia', e: 'a-teo: ἀ- privativa + θεός, «sin dios»' }],
    ['ζῷον (animal)', { d: 'zoología, zoológico, zodiaco, protozoo', e: 'proto-zoo: πρῶτος «primero» + ζῷον' }],
    ['γράφω (escribir)', { d: 'caligrafía, ortografía, biografía, gráfico, telégrafo', e: 'orto-grafía: ὀρθός «recto» + γράφω' }],
    ['λόγος (palabra, estudio)', { d: 'lógica, diálogo, prólogo, biología, logopeda', e: 'pró-logo: πρό «antes» + λόγος' }],
    ['ἀρχή (mando, principio)', { d: 'monarquía, oligarquía, anarquía, arqueología, arcaico', e: 'an-arquía: ἀν- «sin» + ἀρχή' }],
    ['κράτος (poder)', { d: 'democracia, aristocracia, autocracia, burócrata', e: 'aristo-cracia: ἄριστος «el mejor» + κράτος' }],
    ['δῆμος (pueblo)', { d: 'democracia, demografía, epidemia, pandemia, demagogo', e: 'pan-demia: πᾶς «todo» + δῆμος' }],
    ['βίος (vida)', { d: 'biología, biografía, anfibio, antibiótico, microbio', e: 'anfi-bio: ἀμφί «a ambos lados» + βίος' }],
    ['φωνή (voz, sonido)', { d: 'teléfono, sinfonía, afonía, fonética, micrófono', e: 'sin-fonía: σύν «con» + φωνή' }],
    ['ψυχή (alma, mente)', { d: 'psicología, psiquiatra, psicópata, psicosis', e: 'psiqu-iatra: ψυχή + ἰατρός «médico»' }],
    ['χρόνος (tiempo)', { d: 'cronómetro, crónica, anacronismo, sincronizar', e: 'ana-cron-ismo: ἀνά «hacia atrás» + χρόνος' }],
    ['ὕδωρ (agua)', { d: 'hidratar, hidráulico, hidrógeno, deshidratación', e: 'hidró-geno: ὕδωρ + γεν- «engendrar»' }],
    ['φίλος (amigo)', { d: 'filosofía, filantropía, bibliófilo, hemofilia', e: 'fil-antropía: φίλος + ἄνθρωπος «ser humano»' }],
    ['πόλις (ciudad)', { d: 'política, metrópoli, policía, acrópolis', e: 'metró-poli: μήτηρ «madre» + πόλις' }],
    ['καλός (bello)', { d: 'caligrafía, calidoscopio', e: 'cali-grafía: καλός + γράφω, «escritura bella»' }],
    ['ὀλίγος (poco)', { d: 'oligarquía, oligoelemento, oligofrenia', e: 'olig-arquía: ὀλίγος + ἀρχή, «gobierno de pocos»' }]],
    [['d', 'Derivados'], ['e', 'Análisis de un ejemplo']]);
};

/* letras */
var LET = [['α', 'alfa', 'a'], ['β', 'beta', 'b'], ['γ', 'gamma', 'g'], ['δ', 'delta', 'd'], ['ε', 'épsilon', 'e breve'], ['ζ', 'dseta', 'ds'], ['η', 'eta', 'e larga'], ['θ', 'theta', 'th'],
  ['ι', 'iota', 'i'], ['κ', 'kappa', 'k'], ['λ', 'lambda', 'l'], ['μ', 'my', 'm'], ['ν', 'ny', 'n'], ['ξ', 'xi', 'ks'], ['ο', 'ómicron', 'o breve'], ['π', 'pi', 'p'],
  ['ρ', 'rho', 'r'], ['σ', 'sigma', 's'], ['τ', 'tau', 't'], ['υ', 'ípsilon', 'y (ü)'], ['φ', 'fi', 'ph (f)'], ['χ', 'ji', 'ch (j)'], ['ψ', 'psi', 'ps'], ['ω', 'omega', 'o larga']];
var PAL = [['λόγος', 'logos'], ['ψυχή', 'psyché'], ['θεός', 'theós'], ['ἡμέρα', 'heméra'], ['φίλος', 'phílos'], ['χρόνος', 'chrónos'], ['ἄνθρωπος', 'ánthropos'], ['ξένος', 'xénos'],
  ['ὕδωρ', 'hýdor'], ['ζῷον', 'zóon'], ['ἀγορά', 'agorá'], ['δῆμος', 'démos'], ['ῥήτωρ', 'rhétor'], ['Ὅμηρος', 'Hómeros'], ['κόσμος', 'kósmos'], ['Μοῦσα', 'Moûsa']];
S.letras = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('m', 'Nivel', ['1 · Nombre de la letra', '2 · Sonido de la letra', '3 · Transcribe la palabra']) + '</div>';
  var d = document.createElement('div'); root.appendChild(d); var ok = 0, n = 0;
  function pick(arr, k, sol) { var o = [sol]; while (o.length < 4) { var x = arr[Math.floor(Math.random() * arr.length)][k]; if (o.indexOf(x) < 0) o.push(x); }
    return o.sort(function () { return Math.random() - .5; }); }
  function draw() { var m = SV(root, 'm'), it, q, sol, o;
    if (m < 2) { it = LET[Math.floor(Math.random() * LET.length)]; q = '<span style="font-size:2.2em">' + it[0] + ' ' + it[0].toUpperCase() + '</span>'; sol = it[m + 1]; o = pick(LET, m + 1, sol); }
    else { it = PAL[Math.floor(Math.random() * PAL.length)]; q = '<span style="font-size:1.8em">' + it[0] + '</span>'; sol = it[1]; o = pick(PAL, 1, sol); }
    d.innerHTML = '<p>' + q + '</p><div>' + o.map(function (x, j) { return btn(esc(x), 'data-o="' + j + '"'); }).join('') + '</div><div class="out" data-out></div>';
    $$(d, '[data-o]').forEach(function (b) { b.addEventListener('click', function () { var bien = o[+b.getAttribute('data-o')] === sol; n++; if (bien) ok++;
      $(d, '[data-out]').innerHTML = (bien ? '✓ <b>Correcto.</b> ' : '✗ <b>No.</b> Es <b>' + esc(sol) + '</b>. ') + '<span class="muted">Aciertos: ' + ok + ' de ' + n + '</span> ' + btn('Otra →', 'data-n');
      $(d, '[data-n]').addEventListener('click', draw); }); }); }
  $(root, '[data-k="m"]').addEventListener('input', draw); draw();
};

/* concordancia y posición */
S.concordancia = function (root) {
  var Z = ['Atributivo: «el … (adjetivo)»', 'Predicativo: «… es …»', 'Sustantivado por el artículo'];
  quiz(root, [
    { q: '<i>ὁ <b>σοφὸς</b> ἀνήρ</i>', o: Z, a: 0, why: 'Entre artículo y nombre: «el hombre sabio».' },
    { q: '<i><b>σοφὸς</b> ὁ ἀνήρ</i>', o: Z, a: 1, why: 'Fuera del bloque: «el hombre es sabio».' },
    { q: '<i>ὁ ἀνὴρ ὁ <b>σοφός</b></i>', o: Z, a: 0, why: 'Artículo repetido: sigue dentro del bloque.' },
    { q: '<i>ἡ θάλαττα <b>καλή</b></i>', o: Z, a: 1, why: 'Sin artículo delante: «el mar es bello».' },
    { q: '<i><b>οἱ ἀγαθοί</b> τιμῶνται</i>', o: Z, a: 2, why: 'Artículo + adjetivo sin nombre: «los buenos».' },
    { q: '<i><b>τὰ καλά</b></i>', o: Z, a: 2, why: 'Neutro plural: «lo bello, las cosas bellas».' },
    { q: '<i>ἡ <b>μακρὰ</b> ὁδός</i>', o: Z, a: 0, why: '«El largo camino»: ὁδός es femenino.' },
    { q: '<i><b>δίκαιος</b> ὁ κριτής</i>', o: Z, a: 1, why: '«El juez es justo».' },
    { q: '<i><b>οἱ ἐν τῇ πόλει</b></i>', o: Z, a: 2, why: 'Artículo + grupo preposicional: «los de la ciudad».' }], 'Grupo');
};

/* aumento y tiempos */
S.aumento = function (root) {
  var Z = ['Presente', 'Imperfecto', 'Futuro', 'Aoristo'];
  quiz(root, [
    { q: '<b>ἔλυον</b>', o: Z, a: 1, why: 'Aumento ἐ- + tema de presente + -ον.' },
    { q: '<b>λύσομεν</b>', o: Z, a: 2, why: 'σ sin aumento.' },
    { q: '<b>ἐλύσαμεν</b>', o: Z, a: 3, why: 'Aumento + σα.' },
    { q: '<b>γράφουσι</b>', o: Z, a: 0, why: 'Sin aumento ni σ: presente.' },
    { q: '<b>ἔγραψαν</b>', o: Z, a: 3, why: 'φ + σ = ψ, con aumento.' },
    { q: '<b>πέμψει</b>', o: Z, a: 2, why: 'π + σ = ψ, sin aumento.' },
    { q: '<b>ἦγον</b>', o: Z, a: 1, why: 'Aumento temporal α > η.' },
    { q: '<b>ἀπέβαλλον</b>', o: Z, a: 1, why: 'Aumento detrás de la preposición ἀπο-.' },
    { q: '<b>ἔπεισε</b>', o: Z, a: 3, why: 'πειθ- + σα: la dental cae.' },
    { q: '<b>ἄξουσι</b>', o: Z, a: 2, why: 'γ + σ = ξ, sin aumento.' },
    { q: '<b>ἐπαίδευε</b>', o: Z, a: 1, why: 'Aumento + tema de presente + -ε.' },
    { q: '<b>ἤλπισαν</b>', o: Z, a: 3, why: 'Aumento temporal ε > η + σα.' }], 'Forma');
};

/* cronología de Grecia */
S.cronologia = function (root) {
  ordena(root, [['Palacios micénicos', 'h. 1600-1200 a. C.', 'Escritura lineal B.'], ['Primeros Juegos Olímpicos (tradición)', '776 a. C.', 'Época arcaica.'],
    ['Fundación de Emporion', 'h. 575 a. C.', 'Colonia focea en la península.'], ['Reformas de Clístenes', '508/507 a. C.', 'Nace la democracia ateniense.'],
    ['Batalla de Maratón', '490 a. C.', 'Primera guerra médica.'], ['Batalla de Salamina', '480 a. C.', 'Segunda guerra médica.'],
    ['Comienza la guerra del Peloponeso', '431 a. C.', 'Atenas contra Esparta.'], ['Muerte de Sócrates', '399 a. C.', 'Condenado por un tribunal ateniense.'],
    ['Muerte de Alejandro Magno', '323 a. C.', 'Empieza la época helenística.'], ['Roma domina Grecia', '146 a. C.', 'Destrucción de Corinto.']]);
};

/* Olimpo */
S.olimpo = function (root) {
  explorador(root, 'Personaje', [
    ['Zeus', { q: 'Rey de los dioses, señor del cielo y del rayo; romano: Júpiter.', m: 'Venció a su padre Crono y a los Titanes y se repartió el mundo con sus hermanos Poseidón y Hades.', s: 'rayo, águila, roble', p: 'El planeta Júpiter; Zeus y Júpiter vienen de la misma raíz indoeuropea, que significa «cielo luminoso».' }],
    ['Atenea', { q: 'Diosa de la sabiduría, la guerra ordenada y los oficios; romana: Minerva.', m: 'Nació armada de la cabeza de Zeus; compitió con Poseidón por Atenas y ganó al regalar el olivo.', s: 'lechuza, olivo, égida', p: 'Atenas, el Partenón («templo de la doncella»); la lechuza como símbolo del saber.' }],
    ['Apolo', { q: 'Dios de la luz, la música, la profecía y la medicina; romano: Apolo.', m: 'Mató a la serpiente Pitón y fundó su oráculo en Delfos; amó a Dafne, que se convirtió en laurel.', s: 'lira, arco, laurel', p: 'Programa Apolo de la NASA; «laureado».' }],
    ['Hermes', { q: 'Mensajero de los dioses, protector de viajeros, comerciantes y ladrones; romano: Mercurio.', m: 'Recién nacido robó el ganado de Apolo y le regaló la lira que había inventado para hacer las paces.', s: 'sandalias y casco alados, caduceo', p: 'Hermenéutica (arte de interpretar); el planeta Mercurio.' }],
    ['Dioniso', { q: 'Dios de la vid, la fiesta y el teatro; romano: Baco.', m: 'Hijo de Zeus y de una mortal, Sémele; viajó hasta Oriente y volvió con su cortejo de ménades y sátiros.', s: 'hiedra, tirso, pantera', p: 'El teatro nació en sus fiestas, las Dionisias.' }],
    ['Prometeo', { q: 'Titán amigo de los humanos.', m: 'Robó el fuego de los dioses para dárselo a los hombres; Zeus lo encadenó y un águila le devoraba el hígado.', s: 'fuego', p: '«Prometeico»: atrevido, creador; Frankenstein o el moderno Prometeo.' }],
    ['Pandora', { q: 'Primera mujer, según Hesíodo, creada por orden de Zeus.', m: 'Abrió la jarra que contenía todos los males, que se extendieron por el mundo; solo quedó dentro la esperanza.', s: 'jarra (la «caja»)', p: '«Abrir la caja de Pandora»: provocar males sin control.' }],
    ['Heracles', { q: 'Héroe hijo de Zeus y de Alcmena; romano: Hércules.', m: 'Realizó doce trabajos: el león de Nemea, la hidra de Lerna, las manzanas de las Hespérides…', s: 'piel de león, maza', p: '«Trabajo hercúleo»; las Columnas de Hércules en el estrecho de Gibraltar.' }],
    ['Aquiles', { q: 'El mejor guerrero griego en Troya, protagonista de la Ilíada.', m: 'Su cólera tras perder a Briseida y la muerte de su amigo Patroclo lo llevan a matar a Héctor.', s: 'escudo forjado por Hefesto', p: '«Talón de Aquiles»; tendón de Aquiles.' }],
    ['Ulises (Odiseo)', { q: 'Rey de Ítaca, astuto, protagonista de la Odisea.', m: 'Ideó el caballo de Troya y tardó diez años en volver a casa: cíclope, sirenas, Circe…', s: 'arco, nave', p: '«Una odisea»: un viaje o empeño lleno de dificultades.' }],
    ['Narciso', { q: 'Joven muy bello que despreciaba a todos.', m: 'Se enamoró de su propio reflejo en una fuente y se consumió; en su lugar nació una flor.', s: 'flor, fuente', p: '«Narcisista»; el narciso.' }],
    ['Eco', { q: 'Ninfa del monte.', m: 'Hera la castigó a repetir solo las últimas palabras que oía; enamorada de Narciso, se desvaneció hasta quedar solo su voz.', s: 'voz', p: 'El eco; ecolocalización.' }]],
    [['q', 'Quién es'], ['m', 'Mito'], ['s', 'Símbolos'], ['p', 'Pervivencia']]);
};

})();
