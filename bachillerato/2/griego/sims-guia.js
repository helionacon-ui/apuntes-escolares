/* Simuladores propios de Griego II. Se registran en window.AE_SIMS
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

/* 6 · análisis de formas verbales */
S.formas = function (root) {
  quiz(root, rota([
    { q: '<b>ἐλύθησαν</b>', o: ['Aoristo pasivo, 3.ª pl', 'Aoristo activo, 3.ª pl', 'Imperfecto, 3.ª pl', 'Futuro pasivo'], a: 0, why: 'Aumento + θη + σαν.' },
    { q: '<b>λύσονται</b>', o: ['Futuro medio, 3.ª pl', 'Presente medio-pasivo', 'Aoristo medio', 'Futuro activo'], a: 0, why: 'σ + desinencia media primaria.' },
    { q: '<b>ἐτίμων</b>', o: ['Imperfecto activo de τιμάω (1.ª sg o 3.ª pl)', 'Presente de τιμάω', 'Aoristo', 'Futuro'], a: 0, why: 'ἐτίμαον > ἐτίμων.' },
    { q: '<b>ποιοῦσι</b>', o: ['Presente activo de ποιέω, 3.ª pl', 'Imperfecto', 'Dativo plural de un participio', 'Futuro'], a: 0, why: 'ε + ου = ου. Ojo: también puede ser dativo plural del participio ποιοῦσι.' },
    { q: '<b>λέλυται</b>', o: ['Perfecto medio-pasivo, 3.ª sg', 'Presente medio-pasivo', 'Perfecto activo', 'Pluscuamperfecto'], a: 0, why: 'Reduplicación + -ται.' },
    { q: '<b>ἔλιπον</b>', o: ['Aoristo temático de λείπω (1.ª sg o 3.ª pl)', 'Imperfecto de λείπω', 'Presente', 'Perfecto'], a: 0, why: 'Tema λιπ- sin σ.' },
    { q: '<b>εἶεν</b>', o: ['Optativo de εἰμί, 3.ª pl', 'Indicativo de εἶμι', 'Imperfecto de εἰμί', 'Subjuntivo'], a: 0, why: 'εἴην, εἴης, εἴη… εἶεν.' },
    { q: '<b>ἐλυόμεθα</b>', o: ['Imperfecto medio-pasivo, 1.ª pl', 'Aoristo medio', 'Presente', 'Perfecto'], a: 0, why: 'Aumento + tema + -όμεθα.' },
    { q: '<b>λύῃς</b>', o: ['Presente de subjuntivo activo, 2.ª sg', 'Indicativo, 2.ª sg', 'Optativo', 'Medio'], a: 0, why: 'Vocal larga η con iota suscrita.' },
    { q: '<b>βούλεται</b>', o: ['Presente de un deponente: «quiere»', 'Pasiva: «es querido»', 'Futuro', 'Aoristo'], a: 0, why: 'βούλομαι es deponente.' }]), 'Forma');
};

/* 7 · participio e infinitivo */
S.participio = function (root) {
  var Z = ['Participio atributivo', 'Participio concertado', 'Genitivo absoluto', 'Participio predicativo', 'Infinitivo con sujeto en acusativo', 'Infinitivo articulado'];
  quiz(root, [
    { q: '<i><b>οἱ φεύγοντες</b> ἐσώθησαν.</i>', o: Z, a: 0, why: '«Los que huían se salvaron».' },
    { q: '<i>ὁ Κῦρος <b>ἀκούσας ταῦτα</b> ἀπῆλθεν.</i>', o: Z, a: 1, why: 'Concuerda con ὁ Κῦρος: «tras oír esto».' },
    { q: '<i><b>τοῦ ἡλίου δύνοντος</b>, ἀπῆλθον.</i>', o: Z, a: 2, why: '«Al ponerse el sol».' },
    { q: '<i>ἔτυχε <b>παρών</b>.</i>', o: Z, a: 3, why: 'Con τυγχάνω: «casualmente estaba presente».' },
    { q: '<i>λέγουσι <b>τὸν Ὅμηρον τυφλὸν εἶναι</b>.</i>', o: Z, a: 4, why: '«Dicen que Homero era ciego».' },
    { q: '<i><b>τὸ φιλοσοφεῖν</b> καλόν ἐστιν.</i>', o: Z, a: 5, why: '«Filosofar es hermoso».' },
    { q: '<i><b>Κύρου βασιλεύοντος</b> οἱ Πέρσαι ἐπλούτουν.</i>', o: Z, a: 2, why: '«Mientras reinaba Ciro».' },
    { q: '<i>ὁρῶ σε <b>τρέχοντα</b>.</i>', o: Z, a: 3, why: 'Verbo de percepción: «te veo correr».' },
    { q: '<i>οἱ στρατιῶται <b>τὴν πόλιν λαβόντες</b> ἀπῆλθον.</i>', o: Z, a: 1, why: '«Después de tomar la ciudad».' },
    { q: '<i>διὰ <b>τὸ φοβεῖσθαι</b> ἔφυγον.</i>', o: Z, a: 5, why: '«Por tener miedo».' }], 'Frase');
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

/* 9 · nexos */
S.nexos = function (root) {
  var Z = ['Coordinada', 'Completiva', 'Final', 'Causal', 'Temporal', 'Consecutiva', 'Condicional'];
  quiz(root, [
    { q: '<i>ἔφυγον· <b>ἐφοβοῦντο γάρ</b>.</i>', o: Z, a: 0, why: 'γάρ: explicativa, «pues».' },
    { q: '<i>λέγει <b>ὅτι ὁ Κῦρος τέθνηκεν</b>.</i>', o: Z, a: 1, why: 'CD de λέγει.' },
    { q: '<i>ἦλθεν <b>ἵνα ἴδῃ</b>.</i>', o: Z, a: 2, why: 'ἵνα + subjuntivo.' },
    { q: '<i>ἔχαιρον <b>ὅτι ἐνίκησαν</b>.</i>', o: Z, a: 3, why: 'ὅτι + indicativo tras verbo de sentimiento: «porque».' },
    { q: '<i><b>ἐπεὶ ἦλθεν</b>, ἔλεξε ταῦτα.</i>', o: Z, a: 4, why: '«Cuando llegó».' },
    { q: '<i>οὕτως ἔτρεχεν <b>ὥστε μηδένα αὐτὸν καταλαβεῖν</b>.</i>', o: Z, a: 5, why: 'οὕτως… ὥστε + infinitivo.' },
    { q: '<i><b>ἐὰν ἔλθῃς</b>, χαιρήσω.</i>', o: Z, a: 6, why: 'ἐάν + subjuntivo: eventual.' },
    { q: '<i>φοβοῦμαι <b>μὴ ἔλθῃ</b>.</i>', o: Z, a: 1, why: 'Temor: «temo que venga».' },
    { q: '<i>οἱ μὲν ἔφυγον, <b>οἱ δὲ ἔμειναν</b>.</i>', o: Z, a: 0, why: 'μέν… δέ: «unos… otros».' }], 'Frase');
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

/* 11 · épica, lírica y fábula */
S.autores = function (root) {
  explorador(root, 'Autor u obra', [
    ['Ilíada (Homero)', { g: 'épica, hexámetro, 24 cantos', t: 'la cólera de Aquiles en el último año de la guerra de Troya; muerte de Patroclo y de Héctor', p: 'Virgilio, la Eneida; cine (Troya); poesía de todas las épocas' }],
    ['Odisea (Homero)', { g: 'épica, hexámetro, 24 cantos', t: 'el regreso de Odiseo a Ítaca: Polifemo, Circe, las sirenas, Penélope', p: 'Joyce, Ulises; Kavafis, Ítaca; la palabra «odisea»' }],
    ['Hesíodo', { g: 'épica didáctica', t: 'Teogonía (origen de los dioses); Trabajos y días (justicia, trabajo, Pandora)', p: 'mitografía; poesía didáctica de Virgilio (Geórgicas)' }],
    ['Safo de Lesbos', { g: 'lírica monódica', t: 'el amor, la belleza, la nostalgia', p: 'Catulo; la poesía amorosa europea; «estrofa sáfica»' }],
    ['Alceo', { g: 'lírica monódica', t: 'política, guerra y banquetes', p: 'Horacio (estrofa alcaica)' }],
    ['Anacreonte', { g: 'lírica monódica', t: 'el amor, el vino y la vejez', p: 'anacreónticas del siglo XVIII (Meléndez Valdés)' }],
    ['Píndaro', { g: 'lírica coral', t: 'epinicios a los vencedores de los juegos', p: 'odas pindáricas del Renacimiento' }],
    ['Arquíloco', { g: 'yambo y elegía', t: 'sátira, experiencia personal (el escudo abandonado)', p: 'poesía satírica' }],
    ['Esopo', { g: 'fábula en prosa', t: 'animales con rasgos humanos y moraleja (ὁ μῦθος δηλοῖ ὅτι…)', p: 'Fedro, La Fontaine, Samaniego, Iriarte' }]],
    [['g', 'Género'], ['t', 'Tema'], ['p', 'Pervivencia']]);
};

/* 12 · teatro y prosa */
S.generos = function (root) {
  explorador(root, 'Autor', [
    ['Esquilo (h. 525-456 a. C.)', { g: 'tragedia', o: 'Orestíada, Los persas, Prometeo encadenado', r: 'justicia divina, culpa heredada; introduce el segundo actor' }],
    ['Sófocles (h. 496-406 a. C.)', { g: 'tragedia', o: 'Edipo rey, Antígona, Electra', r: 'el héroe solo ante el destino; introduce el tercer actor' }],
    ['Eurípides (h. 480-406 a. C.)', { g: 'tragedia', o: 'Medea, Las troyanas, Las bacantes', r: 'pasiones humanas, personajes femeninos complejos' }],
    ['Aristófanes (h. 450-385 a. C.)', { g: 'comedia antigua', o: 'Las nubes, Lisístrata, Las ranas, Las aves', r: 'sátira política y literaria' }],
    ['Menandro (h. 342-290 a. C.)', { g: 'comedia nueva', o: 'El díscolo', r: 'enredos familiares; modelo de Plauto y Terencio' }],
    ['Heródoto (h. 484-425 a. C.)', { g: 'historiografía', o: 'Historia', r: 'guerras médicas; «padre de la historia»; viajes y costumbres' }],
    ['Tucídides (h. 460-400 a. C.)', { g: 'historiografía', o: 'Historia de la guerra del Peloponeso', r: 'rigor, causas, discursos (epitafio de Pericles)' }],
    ['Jenofonte (h. 430-354 a. C.)', { g: 'historiografía y otros', o: 'Anábasis, Helénicas, Memorables', r: 'prosa ática sencilla y clara' }],
    ['Lisias', { g: 'oratoria judicial', o: 'Contra Eratóstenes', r: 'estilo sencillo, logógrafo' }],
    ['Demóstenes', { g: 'oratoria política', o: 'Filípicas', r: 'contra Filipo de Macedonia; «filípica» = discurso duro' }],
    ['Platón (h. 427-347 a. C.)', { g: 'filosofía (diálogo)', o: 'República, Banquete, Apología', r: 'teoría de las Ideas; Sócrates como protagonista' }],
    ['Aristóteles (384-322 a. C.)', { g: 'filosofía (tratado)', o: 'Ética a Nicómaco, Política, Poética', r: 'lógica, ciencia, teoría de la tragedia' }]],
    [['g', 'Género'], ['o', 'Obras'], ['r', 'Rasgos']]);
};

})();
