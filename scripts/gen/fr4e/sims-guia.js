/* Simuladores propios de Francés de 4.º de ESO. Se registran en window.AE_SIMS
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

function words(t) { return t.toLowerCase().replace(/[’']/g, "'").replace(/[^a-z0-9'\s-]/g, ' ').split(/\s+/).filter(Boolean); }


/* datos de conjugación compartidos: presente (6), raíz de imparfait, raíz de futuro, participio, auxiliar */
var PER = ['je', 'tu', 'il / elle', 'nous', 'vous', 'ils / elles'];
var VB = {
  parler: [['parle', 'parles', 'parle', 'parlons', 'parlez', 'parlent'], 'parl', 'parler', 'parlé', 'a', 1],
  finir: [['finis', 'finis', 'finit', 'finissons', 'finissez', 'finissent'], 'finiss', 'finir', 'fini', 'a', 1],
  manger: [['mange', 'manges', 'mange', 'mangeons', 'mangez', 'mangent'], 'mang', 'manger', 'mangé', 'a', 1],
  'être': [['suis', 'es', 'est', 'sommes', 'êtes', 'sont'], 'ét', 'ser', 'été', 'a', 0],
  avoir: [['ai', 'as', 'a', 'avons', 'avez', 'ont'], 'av', 'aur', 'eu', 'a', 0],
  aller: [['vais', 'vas', 'va', 'allons', 'allez', 'vont'], 'all', 'ir', 'allé', 'e', 0],
  faire: [['fais', 'fais', 'fait', 'faisons', 'faites', 'font'], 'fais', 'fer', 'fait', 'a', 0],
  prendre: [['prends', 'prends', 'prend', 'prenons', 'prenez', 'prennent'], 'pren', 'prendr', 'pris', 'a', 0],
  venir: [['viens', 'viens', 'vient', 'venons', 'venez', 'viennent'], 'ven', 'viendr', 'venu', 'e', 0],
  partir: [['pars', 'pars', 'part', 'partons', 'partez', 'partent'], 'part', 'partir', 'parti', 'e', 0],
  pouvoir: [['peux', 'peux', 'peut', 'pouvons', 'pouvez', 'peuvent'], 'pouv', 'pourr', 'pu', 'a', 0],
  vouloir: [['veux', 'veux', 'veut', 'voulons', 'voulez', 'veulent'], 'voul', 'voudr', 'voulu', 'a', 0],
  voir: [['vois', 'vois', 'voit', 'voyons', 'voyez', 'voient'], 'voy', 'verr', 'vu', 'a', 0]
};
var IMP = ['ais', 'ais', 'ait', 'ions', 'iez', 'aient'], FUT = ['ai', 'as', 'a', 'ons', 'ez', 'ont'];
var AV = ['ai', 'as', 'a', 'avons', 'avez', 'ont'], ET = ['suis', 'es', 'est', 'sommes', 'êtes', 'sont'], AL = ['vais', 'vas', 'va', 'allons', 'allez', 'vont'];
function elide(p, f) { return p === 'je' && /^[aeiouéèêh]/.test(f) ? 'j’' + f : p + ' ' + f; }
function imparfait(v, k) { var d = VB[v], r = d[1]; if (v === 'manger' && (k < 3 || k === 5)) r = 'mange'; return r + IMP[k]; }
function futur(v, k) { return VB[v][2] + FUT[k]; }
function pc(v, k) { var d = VB[v]; if (d[4] === 'e') return ET[k] + ' ' + d[3] + (k < 3 ? '(e)' : '(e)s'); return AV[k] + ' ' + d[3]; }

/* 1 · conjugador */
S.conjugue = function (root) {
  var TI = ['présent', 'passé composé', 'imparfait', 'futur proche', 'futur simple'];
  root.innerHTML += '<div class="ctl">' + sel('v', 'Verbe', Object.keys(VB)) + sel('t', 'Temps', TI) + '</div><div data-tab></div><div class="out" data-out></div>';
  wire(root, function () { var v = Object.keys(VB)[SV(root, 'v')], t = SV(root, 't'), d = VB[v];
    var f = function (k) { return [d[0][k], pc(v, k), imparfait(v, k), AL[k] + ' ' + v, futur(v, k)][t]; };
    $(root, '[data-tab]').innerHTML = '<table class="tabla" style="margin:8px 0"><tbody>' + PER.map(function (p, k) { var pp = p.split(' / ')[0]; return '<tr><td class="muted">' + p + '</td><td><b>' + esc(elide(pp, f(k))) + '</b></td></tr>'; }).join('') + '</tbody></table>';
    var nota = [d[5] ? 'Verbo regular: sigue el modelo de su grupo.' : 'Verbo irregular: apréndelo de memoria.',
      'Auxiliar <b>' + (d[4] === 'e' ? 'être' : 'avoir') + '</b> + participio <b>' + d[3] + '</b>.' + (d[4] === 'e' ? ' Con être, el participio concuerda con el sujeto.' : ''),
      'Raíz de nous en presente: <b>' + d[1] + '-</b>' + (v === 'être' ? ' (être es la única excepción: ét-).' : v === 'manger' ? ' (se escribe mange- delante de a: je mangeais).' : '.'),
      'aller en presente + infinitivo.',
      'Raíz de futuro: <b>' + d[2] + '-</b>' + (d[2] === v || d[2] + 'e' === v ? ' (el infinitivo' + (d[2] === v ? '' : ' sin la e') + ').' : ' (irregular).')][t];
    $(root, '[data-out]').innerHTML = nota; });
};

/* 2 · avoir ou être */
S.auxiliaire = function (root) {
  quiz(root, [
    { q: 'Hier, nous ___ au cinéma à Murcie. (aller)', o: ['sommes allés', 'avons allé', 'sommes allé', 'avons allés'], a: 0, why: 'aller lleva être; nous (masculino o mixto) → -s.' },
    { q: 'Ma cousine ___ à Cartagena en 2010. (naître)', o: ['est née', 'a né', 'est né', 'a née'], a: 0, why: 'naître lleva être; sujeto femenino → -e.' },
    { q: 'Tu ___ ton petit-déjeuner ? (prendre)', o: ['as pris', 'es pris', 'as prendu', 'es prise'], a: 0, why: 'prendre lleva avoir; participio irregular pris.' },
    { q: 'Les filles ___ tard ce matin. (se lever)', o: ['se sont levées', 'ont levé', 'se sont levé', 'se ont levées'], a: 0, why: 'Pronominal → être; femenino plural → -es.' },
    { q: 'J’___ un dauphin près de Cabo de Palos. (voir)', o: ['ai vu', 'suis vu', 'ai voir', 'ai vus'], a: 0, why: 'voir lleva avoir; participio vu, sin concordancia.' },
    { q: 'Il ___ de vélo. (tomber)', o: ['est tombé', 'a tombé', 'est tombée', 'a tombe'], a: 0, why: 'tomber está en la «casa de être».' },
    { q: 'Vous ___ vos devoirs ? (faire)', o: ['avez fait', 'êtes fait', 'avez faire', 'avez faites'], a: 0, why: 'faire lleva avoir; participio fait.' },
    { q: 'Elles ___ à la maison tout l’après-midi. (rester)', o: ['sont restées', 'ont resté', 'sont resté', 'ont restées'], a: 0, why: 'rester lleva être; femenino plural → -es.' }], 'Phrase');
};

/* 3 · relato: imparfait o passé composé */
S.recit = function (root) {
  var P = [
    ['C’', ['était', 'a été'], 0, 'Descripción del momento: imparfait.', ' un samedi de juillet.'],
    [' Il ', ['faisait', 'a fait'], 0, 'El tiempo atmosférico es fondo: imparfait.', ' très chaud et la mer '],
    ['', ['était', 'a été'], 0, 'Descripción: imparfait.', ' calme.'],
    [' Avec mes amis, nous ', ['nagions', 'avons nagé'], 0, 'Acción en curso que va a ser interrumpida: imparfait.', ' près de la plage de Cala Cortina'],
    [' quand soudain, Lucas ', ['criait', 'a crié'], 1, '«soudain»: acción puntual, passé composé.', ' : «Regardez !»'],
    [' Un groupe de dauphins ', ['passait', 'est passé'], 0, 'Acción en desarrollo en ese momento (los veían pasar): imparfait. También sería posible passé composé si se cuenta como hecho cerrado.', ' à cinquante mètres.'],
    [' Nous ', ['prenions', 'avons pris'], 1, 'Acción puntual que hace avanzar la historia: passé composé.', ' des photos'],
    [' et ensuite nous ', ['rentrions', 'sommes rentrés'], 1, '«ensuite» encadena acciones: passé composé (con être).', ' à la maison.'],
    [' Tout le monde ', ['était', 'a été'], 0, 'Estado de ánimo: imparfait.', ' très content.']];
  var i = 0, txt = '', ok = 0;
  root.innerHTML += '<div data-t style="line-height:1.9;margin:8px 0;font-size:1.05em"></div><div data-q></div><div class="out" data-out></div>';
  function draw() {
    if (i >= P.length) { $(root, '[data-t]').innerHTML = txt; $(root, '[data-q]').innerHTML = '<p><b>Fin de la historia.</b> Aciertos: ' + ok + ' de ' + P.length + '.</p>' + btn('Volver a empezar', 'data-r'); $(root, '[data-r]').addEventListener('click', function () { i = 0; txt = ''; ok = 0; $(root, '[data-out]').innerHTML = ''; draw(); }); return; }
    var p = P[i]; $(root, '[data-t]').innerHTML = txt + esc(p[0]) + '<b style="color:' + CSS.ac + '">___</b>';
    $(root, '[data-q]').innerHTML = p[1].map(function (o, j) { return btn(esc(o), 'data-j="' + j + '"'); }).join('');
    $$(root, '[data-j]').forEach(function (b) { b.addEventListener('click', function () { var j = +b.getAttribute('data-j'), bien = j === p[2]; if (bien) ok++;
      $(root, '[data-out]').innerHTML = (bien ? '✓ ' : '✗ Mejor: <b>' + esc(p[1][p[2]]) + '</b>. ') + p[3];
      txt += esc(p[0]) + '<b>' + esc(p[1][p[2]]) + '</b>' + esc(p[4]); i++; draw(); }); });
  }
  draw();
};

/* 4 · futuro */
S.futur = function (root) {
  root.innerHTML += '<div class="ctl">' + sel('v', 'Verbe', Object.keys(VB)) + sel('p', 'Personne', PER) + '</div><div data-f style="font-size:1.15em;margin:10px 0;line-height:1.8"></div><div class="out" data-out></div>';
  wire(root, function () { var v = Object.keys(VB)[SV(root, 'v')], k = SV(root, 'p'), pp = PER[k].split(' / ')[0], d = VB[v];
    var irr = !(d[2] === v || d[2] + 'e' === v);
    $(root, '[data-f]').innerHTML = chip('futur proche', CSS.ac) + ' <b>' + esc(pp + ' ' + AL[k] + ' ' + v) + '</b><br>' + chip('futur simple', CSS.c2) + ' <b>' + esc(elide(pp, futur(v, k))) + '</b>';
    $(root, '[data-out]').innerHTML = 'Raíz: <b>' + d[2] + '-</b> + terminación <b>-' + FUT[k] + '</b>. ' + (irr ? '✗ Raíz irregular: memorízala (' + v + ' → ' + d[2] + '-).' : d[2] === v ? '✓ Regular: infinitivo completo.' : '✓ Regular: los verbos en -re pierden la e.') +
      '<br><span class="muted">Ejemplo: Si j’ai le temps, ' + esc(elide(pp === 'je' ? 'je' : pp, futur(v, k))) + '…</span>'; });
};

/* 5 · artículos */
S.article = function (root) {
  quiz(root, [
    { q: 'Je voudrais ___ kilo de tomates, s’il vous plaît.', o: ['un', 'du', 'des', 'le'], a: 0, why: 'kilo es contable y masculino: un.' },
    { q: 'Tu veux ___ eau ?', o: ['de l’', 'du', 'des', 'la'], a: 0, why: 'Partitivo ante vocal: de l’.' },
    { q: 'Il n’y a plus ___ lait.', o: ['de', 'du', 'le', 'des'], a: 0, why: 'Tras negación: de.' },
    { q: 'J’adore ___ fromage.', o: ['le', 'du', 'de', 'un'], a: 0, why: 'Con adorer, aimer, détester: definido.' },
    { q: 'Achète aussi ___ citrons de Murcie.', o: ['des', 'de la', 'du', 'de'], a: 0, why: 'Contable en plural: des.' },
    { q: 'Mets ___ huile d’olive dans la poêle.', o: ['de l’', 'du', 'une', 'des'], a: 0, why: 'Cantidad no contable, ante vocal.' },
    { q: 'Je vais ___ marché de Verónicas.', o: ['au', 'à le', 'du', 'en'], a: 0, why: 'à + le = au.' },
    { q: 'Une bouteille ___ eau minérale.', o: ['d’', 'de l’', 'des', 'du'], a: 0, why: 'Tras una cantidad: de / d’.' },
    { q: 'On mange ___ soupe ce soir.', o: ['de la', 'du', 'des', 'de'], a: 0, why: 'soupe es femenino, no contable: de la.' }], 'Liste');
};

/* 6 · concordancia del adjetivo */
S.accord = function (root) {
  var NO = [['garçon', 'm', 0, 0], ['fille', 'f', 0, 0], ['appartement', 'm', 0, 1], ['ville', 'f', 0, 0], ['amis', 'm', 1, 1], ['plages', 'f', 1, 0], ['hôtel', 'm', 0, 1], ['rues', 'f', 1, 0]];
  /* adj: [m, f, mp, fp, forma ante vocal, delante?] */
  var AD = { petit: ['petit', 'petite', 'petits', 'petites', '', 1], beau: ['beau', 'belle', 'beaux', 'belles', 'bel', 1], nouveau: ['nouveau', 'nouvelle', 'nouveaux', 'nouvelles', 'nouvel', 1],
    vieux: ['vieux', 'vieille', 'vieux', 'vieilles', 'vieil', 1], grand: ['grand', 'grande', 'grands', 'grandes', '', 1], sportif: ['sportif', 'sportive', 'sportifs', 'sportives', '', 0],
    heureux: ['heureux', 'heureuse', 'heureux', 'heureuses', '', 0], blanc: ['blanc', 'blanche', 'blancs', 'blanches', '', 0], tranquille: ['tranquille', 'tranquille', 'tranquilles', 'tranquilles', '', 0],
    italien: ['italien', 'italienne', 'italiens', 'italiennes', '', 0] };
  root.innerHTML += '<div class="ctl">' + sel('n', 'Nom', NO.map(function (n) { return n[0]; })) + sel('a', 'Adjectif', Object.keys(AD)) + '</div><div data-g style="font-size:1.3em;margin:10px 0"></div><div class="out" data-out></div>';
  wire(root, function () { var n = NO[SV(root, 'n')], an = Object.keys(AD)[SV(root, 'a')], a = AD[an], f = n[1] === 'f', pl = n[2];
    var forma = a[(f ? 1 : 0) + (pl ? 2 : 0)], nota = [];
    if (!f && !pl && a[4] && a[5] && n[3]) { forma = a[4]; nota.push('Ante nombre masculino que empieza por vocal o h muda, <b>' + an + '</b> se convierte en <b>' + a[4] + '</b>.'); }
    var art = pl ? (a[5] ? 'de' : 'des') : (f ? 'une' : 'un');
    var gn = a[5] ? art + ' ' + forma + ' ' + n[0] : art + ' ' + n[0] + ' ' + forma;
    if (pl && a[5]) nota.push('En la lengua escrita, <b>des</b> pasa a <b>de</b> cuando el adjetivo va delante del nombre plural (en el habla se oye también des).');
    nota.unshift((a[5] ? 'Va <b>delante</b> del nombre (adjetivo corto y frecuente: belleza, edad, tamaño).' : 'Va <b>detrás</b> del nombre, como la mayoría.') + ' Forma: <b>' + forma + '</b> (' + (f ? 'femenino' : 'masculino') + ' ' + (pl ? 'plural' : 'singular') + ').');
    var suj = pl ? (f ? 'Ces ' : 'Ces ') + n[0] + ' sont' : (f ? 'Cette ' : (n[3] ? 'Cet ' : 'Ce ')) + n[0] + ' est';
    var comp = a[(f ? 1 : 0) + (pl ? 2 : 0)];
    $(root, '[data-g]').innerHTML = chip(esc(gn), CSS.ac);
    $(root, '[data-out]').innerHTML = nota.join('<br>') + '<br><span class="muted">Comparativo: ' + esc(suj + ' plus ' + comp + ' que les autres.') + '</span>'; });
};

/* 7 · pronombres */
S.pronoms = function (root) {
  /* [frase, complemento, tipo, pronombre, resultado, explicación] */
  var F = [['Je regarde le match.', 'le match', 'COD masculino singular', 'le', 'Je le regarde.', 'Sin preposición → COD.'],
    ['Nous visitons la cathédrale.', 'la cathédrale', 'COD femenino singular', 'la', 'Nous la visitons.', 'Sin preposición → COD.'],
    ['Tu achètes les billets ?', 'les billets', 'COD plural', 'les', 'Tu les achètes ?', 'Sin preposición → COD.'],
    ['Elle écrit à sa grand-mère.', 'à sa grand-mère', 'COI singular (à + persona)', 'lui', 'Elle lui écrit.', 'à + persona → COI.'],
    ['Je téléphone à mes cousins.', 'à mes cousins', 'COI plural (à + personas)', 'leur', 'Je leur téléphone.', 'leur, sin s.'],
    ['On va à Cartagena samedi.', 'à Cartagena', 'lugar', 'y', 'On y va samedi.', 'à + lugar → y.'],
    ['Il mange des olives.', 'des olives', 'partitivo / cantidad', 'en', 'Il en mange.', 'des + cosa → en.'],
    ['J’ai deux chats.', 'deux chats', 'cantidad con número', 'en', 'J’en ai deux.', 'Se sustituye con en y se repite el número.'],
    ['Je ne connais pas ce garçon.', 'ce garçon', 'COD masculino singular', 'le', 'Je ne le connais pas.', 'El pronombre va dentro de la negación.'],
    ['Je vais inviter Marie.', 'Marie', 'COD femenino singular', 'la', 'Je vais l’inviter.', 'Delante del infinitivo; la → l’ ante vocal.']];
  var paso = 0;
  root.innerHTML += '<div class="ctl">' + sel('f', 'Phrase', F.map(function (x) { return x[0]; })) + '</div><div data-s style="font-size:1.15em;margin:10px 0;line-height:1.9"></div>' + btn('Paso siguiente →', 'data-go') + '<div class="out" data-out></div>';
  function show() { var f = F[SV(root, 'f')], h = esc(f[0]).replace(esc(f[1]), '<b style="color:' + CSS.c4 + ';text-decoration:underline">' + esc(f[1]) + '</b>'), o = [];
    o.push('1. Complemento: <b>' + esc(f[1]) + '</b>');
    if (paso > 0) o.push('2. Tipo: <b>' + f[2] + '</b>. ' + f[5]);
    if (paso > 1) o.push('3. Pronombre: ' + chip('<b>' + f[3] + '</b>', CSS.ac));
    if (paso > 2) o.push('4. Resultado: <b style="color:' + CSS.c6 + '">' + esc(f[4]) + '</b>');
    $(root, '[data-s]').innerHTML = h; $(root, '[data-out]').innerHTML = o.join('<br>'); }
  $(root, '[data-k="f"]').addEventListener('input', function () { paso = 0; show(); });
  $(root, '[data-go]').addEventListener('click', function () { paso = (paso + 1) % 4; show(); });
  show();
};

/* 8 · preguntas */
S.questions = function (root) {
  var F = [['Tu parles espagnol.', 'Tu parles espagnol ?', 'Est-ce que tu parles espagnol ?', 'Parles-tu espagnol ?', ''],
    ['Il a un frère.', 'Il a un frère ?', 'Est-ce qu’il a un frère ?', 'A-t-il un frère ?', 'Se añade -t- entre dos vocales.'],
    ['Vous habitez à Lorca.', 'Vous habitez à Lorca ?', 'Est-ce que vous habitez à Lorca ?', 'Habitez-vous à Lorca ?', ''],
    ['Elle aime le cinéma.', 'Elle aime le cinéma ?', 'Est-ce qu’elle aime le cinéma ?', 'Aime-t-elle le cinéma ?', 'Se añade -t- entre dos vocales.'],
    ['Ton frère joue au foot.', 'Ton frère joue au foot ?', 'Est-ce que ton frère joue au foot ?', 'Ton frère joue-t-il au foot ?', 'Con un sujeto nombre, se repite con un pronombre: Ton frère joue-t-il…'],
    ['Tu vas où ? (lugar)', 'Tu vas où ?', 'Où est-ce que tu vas ?', 'Où vas-tu ?', 'El interrogativo va al principio salvo en la entonación informal.'],
    ['Tu fais quoi ? (cosa)', 'Tu fais quoi ?', 'Qu’est-ce que tu fais ?', 'Que fais-tu ?', 'quoi solo al final y en registro coloquial.']];
  var R = ['Entonación (informal)', 'Est-ce que (neutro)', 'Inversión (formal)'];
  root.innerHTML += '<div class="ctl">' + sel('f', 'Frase', F.map(function (x) { return x[0]; })) + sel('r', 'Tipo', R) + '</div><div data-q style="font-size:1.3em;margin:10px 0"></div><div class="out" data-out></div>';
  wire(root, function () { var f = F[SV(root, 'f')], r = SV(root, 'r');
    $(root, '[data-q]').innerHTML = chip(esc(f[r + 1]), [CSS.ac, CSS.c2, CSS.c3][r]);
    $(root, '[data-out]').innerHTML = ['Se sube la voz al final. Muy frecuente al hablar.', 'Est-ce que delante de la frase, sin cambiar el orden. Vale para todo.', 'Verbo y pronombre sujeto se invierten con guion.'][r] + (r === 2 && f[4] ? ' ' + f[4] : r !== 2 && f[4] && /interrogativo|quoi/.test(f[4]) ? ' ' + f[4] : ''); });
};

/* 9 · imperativo */
S.imperatif = function (root) {
  var VI = { regarder: ['regarde', 'regardons', 'regardez', 1], écouter: ['écoute', 'écoutons', 'écoutez', 1], manger: ['mange', 'mangeons', 'mangez', 1], finir: ['finis', 'finissons', 'finissez', 1],
    prendre: ['prends', 'prenons', 'prenez', 1], faire: ['fais', 'faisons', 'faites', 1], aller: ['va', 'allons', 'allez', 0], venir: ['viens', 'venons', 'venez', 0], 'être': ['sois', 'soyons', 'soyez', 0], avoir: ['aie', 'ayons', 'ayez', 0] };
  root.innerHTML += '<div class="ctl">' + sel('v', 'Verbe', Object.keys(VI)) + sel('p', 'Personne', ['tu', 'nous', 'vous']) + sel('s', 'Forme', ['affirmative', 'négative']) + sel('o', 'Pronom', ['aucun', 'le (COD)', 'y (lugar)']) + '</div><div data-i style="font-size:1.4em;margin:10px 0"></div><div class="out" data-out></div>';
  wire(root, function () { var v = Object.keys(VI)[SV(root, 'v')], d = VI[v], p = SV(root, 'p'), neg = SV(root, 's') === 1, o = SV(root, 'o'), f = d[p], nota = [], r;
    if (o === 1 && !d[3]) { nota.push('✗ «' + v + '» no lleva complemento directo: se muestra sin pronombre.'); o = 0; }
    if (o === 2 && v !== 'aller') { nota.push('✗ y se usa con verbos de lugar como aller: se muestra sin pronombre.'); o = 0; }
    var vo = /^[aeiouéh]/.test(f);
    if (!o) r = neg ? (vo ? 'N’' : 'Ne ') + f + ' pas !' : f.charAt(0).toUpperCase() + f.slice(1) + ' !';
    else if (o === 1) r = neg ? 'Ne ' + (vo ? 'l’' : 'le ') + f + ' pas !' : f.charAt(0).toUpperCase() + f.slice(1) + '-le !';
    else { var fy = (p === 0 && !neg) ? 'vas' : f; r = neg ? 'N’y ' + f + ' pas !' : fy.charAt(0).toUpperCase() + fy.slice(1) + '-y !'; if (p === 0 && !neg) nota.push('Delante de y vuelve la s: <b>vas-y</b>.'); }
    if (p === 0 && /e$/.test(f) && d[3] && v !== 'être') nota.push('Verbo en -er: en tú pierde la s (tu ' + f + 's → ' + f + ').');
    if (v === 'aller' && p === 0 && o !== 2) nota.push('aller también pierde la s: va.');
    if (v === 'être' || v === 'avoir') nota.push('Imperativo irregular: hay que memorizarlo.');
    nota.push(neg ? 'Negativo: ne… pas alrededor; el pronombre va delante del verbo.' : 'Afirmativo: sin sujeto; el pronombre va detrás, con guion.');
    $(root, '[data-i]').innerHTML = chip('<b>' + esc(r) + '</b>', neg ? CSS.c4 : CSS.c6);
    $(root, '[data-out]').innerHTML = nota.join('<br>'); });
};

/* 10 · números */
var U = ['zéro', 'un', 'deux', 'trois', 'quatre', 'cinq', 'six', 'sept', 'huit', 'neuf', 'dix', 'onze', 'douze', 'treize', 'quatorze', 'quinze', 'seize', 'dix-sept', 'dix-huit', 'dix-neuf'];
var DZ = { 2: 'vingt', 3: 'trente', 4: 'quarante', 5: 'cinquante', 6: 'soixante' };
function f99(n) { if (n < 20) return U[n]; if (n < 70) { var t = DZ[Math.floor(n / 10)], r = n % 10; return r === 0 ? t : r === 1 ? t + ' et un' : t + '-' + U[r]; }
  if (n < 80) return n === 71 ? 'soixante et onze' : 'soixante-' + U[n - 60]; return n === 80 ? 'quatre-vingts' : 'quatre-vingt-' + U[n - 80]; }
function f999(n) { var h = Math.floor(n / 100), r = n % 100; if (!h) return f99(r); var hs = h === 1 ? 'cent' : U[h] + ' cent' + (r ? '' : 's'); return r ? hs + ' ' + f99(r) : hs; }
function fnum(n) { var m = Math.floor(n / 1000), r = n % 1000; if (!m) return f999(r); var ms = m === 1 ? 'mille' : f999(m).replace(/cents$/, 'cent') + ' mille'; return r ? ms + ' ' + f999(r) : ms; }
S.nombres = function (root) {
  root.innerHTML += '<div class="ctl"><label>Número <input type="number" data-k="n" min="0" max="9999" value="97" style="width:90px"></label>' + slider('s', 'o desliza', 0, 100, 1, 97) + '</div><div data-w style="font-size:1.5em;margin:10px 0"></div>' + btn('🔊 Écouter', 'data-say') + '<div class="out" data-out></div>';
  var inp = $(root, '[data-k="n"]'), sl = $(root, '[data-k="s"]');
  function calc(src) { var n = Math.max(0, Math.min(9999, Math.round(+(src === 's' ? sl.value : inp.value) || 0))); if (src === 's') inp.value = n; else if (n <= 100) sl.value = n;
    var w = fnum(n), r = n % 100, nota = '';
    if (r >= 70 && r < 80) nota = '70-79: <b>soixante</b> + 10…19 (60 + ' + (r - 60) + ').';
    else if (r >= 80) nota = '80-99: <b>quatre-vingt</b> (4 × 20) + ' + (r - 80) + '.' + (r === 80 ? ' Sola, quatre-vingts lleva s.' : '');
    else if (r > 20 && r % 10 === 1) nota = 'Con 21, 31, 41, 51 y 61 se dice <b>et un</b>.';
    else nota = 'Del 17 al 69 los números se forman como en español: decena + unidad con guion.';
    if (n >= 200 && n % 100 === 0 && n < 1000) nota += ' cents lleva s solo si no le sigue otro número.';
    if (n >= 1000) nota += ' mille es invariable: deux mille.';
    $(root, '[data-w]').innerHTML = '<b>' + n + '</b> → ' + chip(esc(w), CSS.ac);
    $(root, '[data-out]').innerHTML = nota + '<br><span class="muted">En Bélgica y Suiza se dice septante (70) y nonante (90); en partes de Suiza, también huitante (80).</span>'; }
  inp.addEventListener('input', function () { calc('n'); }); sl.addEventListener('input', function () { calc('s'); });
  $(root, '[data-say]').addEventListener('click', function () { if (!window.speechSynthesis) { $(root, '[data-out]').innerHTML += '<br>Tu navegador no tiene voz sintética.'; return; }
    var u = new SpeechSynthesisUtterance(inp.value); u.lang = 'fr-FR'; u.rate = .85; speechSynthesis.cancel(); speechSynthesis.speak(u); });
  calc('n');
};

/* 11 · francofonía */
S.francophonie = function (root) {
  var P = [['France', 'Europa', 'París', 'la baguette, le 14 juillet', 'Unos 68 millones de habitantes. El francés es su única lengua oficial.'],
    ['Belgique', 'Europa', 'Bruselas', 'septante (70), nonante (90)', 'Tres lenguas oficiales: neerlandés, francés y alemán. Allí «le dîner» es la comida del mediodía y «le souper», la cena.'],
    ['Suisse', 'Europa', 'Berna (ciudad federal)', 'septante, nonante; huitante en algunos cantones', 'Cuatro lenguas nacionales: alemán, francés, italiano y romanche. Ginebra y Lausana son francófonas.'],
    ['Luxembourg', 'Europa', 'Luxemburgo', 'Moien ! (hola, en luxemburgués)', 'Tres lenguas oficiales: luxemburgués, francés y alemán.'],
    ['Québec (Canada)', 'América', 'Quebec (capital de la provincia); Ottawa es la capital de Canadá', 'un courriel, magasiner (ir de compras)', 'El francés es la única lengua oficial de la provincia desde la Carta de la lengua francesa (1977).'],
    ['Haïti', 'América', 'Puerto Príncipe', 'le créole haïtien', 'Lenguas oficiales: francés y criollo haitiano. Se independizó en 1804.'],
    ['Sénégal', 'África', 'Dakar', 'la teranga (hospitalidad, en wolof)', 'El francés convive con el wolof y otras lenguas nacionales.'],
    ['Côte d’Ivoire', 'África', 'Yamusukro (oficial); Abiyán es la ciudad más poblada', 'le nouchi (argot juvenil de Abiyán)', 'Uno de los mayores productores de cacao del mundo.'],
    ['RD Congo', 'África', 'Kinsasa', 'le lingala (lengua muy usada en la música)', 'Kinsasa es una de las ciudades francófonas más pobladas del mundo.'],
    ['Madagascar', 'África (océano Índico)', 'Antananarivo', 'le malgache', 'Lenguas oficiales: malgache y francés. Casi todos sus lémures viven solo allí.'],
    ['La Réunion', 'África (océano Índico), territorio francés', 'Saint-Denis', 'le créole réunionnais', 'Es un departamento de Francia: allí se paga en euros.'],
    ['Maroc', 'África (Magreb)', 'Rabat', 'le darija (árabe marroquí)', 'Las lenguas oficiales son el árabe y el amazige; el francés se usa mucho en la enseñanza y la empresa.']];
  root.innerHTML += '<div class="ctl">' + sel('p', 'Lugar', P.map(function (x) { return x[0]; })) + '</div><div data-c style="margin:10px 0"></div><div class="out" data-out></div>';
  wire(root, function () { var p = P[SV(root, 'p')];
    $(root, '[data-c]').innerHTML = chip('<b>' + esc(p[0]) + '</b>', CSS.ac) + chip(esc(p[1]), CSS.c2) + chip('Capital: ' + esc(p[2]), CSS.c3);
    $(root, '[data-out]').innerHTML = '<b>Palabra o expresión local:</b> <i>' + esc(p[3]) + '</i><br>' + esc(p[4]); });
};

/* 12 · revisor de redacciones */
S.redaction = function (root) {
  var CON = ['d’abord', 'ensuite', 'puis', 'enfin', 'après', 'mais', 'pourtant', 'par contre', 'parce que', 'car', 'donc', 'alors', 'aussi', 'en plus', 'à mon avis', 'je pense que', 'par exemple', 'quand', 'finalement', 'pour conclure', 'c’est pourquoi', 'comme'];
  var ERR = [[/\bje (ai|aime|habite|étais|avais|adore|écoute|allais|irai|aurai)\b/, 'je + vocal → j’ (j’ai, j’aime…)'], [/\b(suis|es|est|sommes|êtes|sont) (\d+|treize|quatorze|quinze|seize|dix-sept) ans\b/, 'La edad va con avoir: j’ai 15 ans'],
    [/\bà le\b/, 'à le → au'], [/\bà les\b/, 'à les → aux'], [/\bde le\b/, 'de le → du'], [/\bde les\b/, 'de les → des'], [/\bbeaucoup des\b/, 'beaucoup des → beaucoup de'], [/\bsi il\b/, 'si il → s’il'],
    [/\btres\b/, 'tres → très'], [/\bca va\b/, 'ca va → ça va'], [/\bfrancais\b/, 'francais → français'], [/\bcollege\b/, 'college → collège'], [/\bdeja\b/, 'deja → déjà'], [/\bplus bon\b/, 'plus bon → meilleur']];
  root.innerHTML += '<textarea data-k="t" rows="9" style="width:100%;font:inherit;padding:8px" placeholder="Écris ton texte ici (60-100 mots)…"></textarea><div class="out" data-out></div>';
  wire(root, function () { var t = $(root, '[data-k="t"]').value, l = ' ' + t.toLowerCase().replace(/'/g, '’').replace(/\s+/g, ' ') + ' ', li = [];
    var n = (t.match(/[A-Za-zÀ-ÿ’']+/g) || []).length;
    if (!n) { $(root, '[data-out]').innerHTML = 'Escribe tu mensaje, correo o relato. Objetivo: 60-100 palabras, saludo y despedida coherentes, y al menos 4 conectores.'; return; }
    var ok = n >= 60 && n <= 100;
    li.push((ok ? '✓ ' : '✗ ') + '<b>' + n + ' palabras</b>' + (n < 60 ? ': te faltan ' + (60 - n) + '.' : n > 100 ? ': te sobran ' + (n - 100) + '.' : '.'));
    var con = CON.filter(function (c) { return l.indexOf(' ' + c + ' ') >= 0 || l.indexOf(' ' + c + ',') >= 0; });
    li.push((con.length >= 4 ? '✓ ' : '✗ ') + con.length + ' conectores' + (con.length ? ': <i>' + con.join(', ') + '</i>' : '') + (con.length < 4 ? '. Añade más (d’abord, ensuite, mais, parce que, donc…).' : '.'));
    var tu = (l.match(/ (tu|te|toi|ton|ta|tes|t’)[ ,.!?]/g) || []).length + (l.match(/ t’/g) || []).length, vo = (l.match(/ (vous|votre|vos)[ ,.!?]/g) || []).length;
    if (tu && vo) li.push('✗ Mezclas <b>tu</b> (' + tu + ') y <b>vous</b> (' + vo + '): elige un registro. (Ojo: vous también es el plural de tu.)'); else if (tu || vo) li.push('✓ Registro coherente: ' + (tu ? 'tu (informal)' : 'vous (formal o plural)') + '.');
    var inf = /\b(salut|coucou|cher|chère)\b/.test(l), form = /\bmadame|monsieur\b/.test(l), bye = /\b(bisous|à bientôt|à plus|amitiés|grosses bises|écris-moi)\b/.test(l), byef = /\b(cordialement|salutations)\b/.test(l);
    if (inf || form) li.push('✓ Saludo ' + (inf ? 'informal' : 'formal') + '.'); else li.push('· Si es un correo, empieza con un saludo (Salut… / Madame, Monsieur,).');
    if (bye || byef) li.push('✓ Despedida ' + (bye ? 'informal' : 'formal') + '.'); else li.push('· Si es un correo, termina con una despedida (Bisous / Cordialement).');
    if ((inf && byef) || (form && bye)) li.push('✗ El saludo y la despedida no son del mismo registro.');
    ERR.forEach(function (e) { if (e[0].test(l)) li.push('✗ ' + e[1] + '.'); });
    $(root, '[data-out]').innerHTML = '<ul><li>' + li.join('</li><li>') + '</li></ul><span class="muted">Revisión automática orientativa: no sustituye la corrección de tu profesor o profesora.</span>'; });
};
})();
