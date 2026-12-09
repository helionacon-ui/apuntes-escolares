/* Reels de Francés (3.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('f3-t1-present', 1, 'Présent', 'Je parle, tu parles…', [
  { t: 'title', kick: 'TEMA 1', text: 'Le présent', sub: 'y la negación', d: 6, say: 'Tema uno. El presente y la negación.' },
  { t: 'table', head: 'parler', rows: [['je parle', 'nous parlons'], ['tu parles', 'vous parlez'], ['il parle', 'ils parlent', 'c4']], d: 10, try: 1, tryq: 'Vous ___ (habiter) à Murcie ?' },
  { t: 'formula', label: 'Negación', f: 'ne + verbo + pas', note: 'Je n’ai pas de chien.', d: 9 },
  E(['La edad con avoir', 'ne delante, pas detrás', 'Tras pas: de']) ],
  { after: 2, q: 'Vous ___ à Murcie ?', o: ['habitez', 'habitons', 'habites', 'habitent'], a: 0, why: 'vous → -ez.' }),
R('f3-t2-passe', 2, 'Passé composé', 'Avoir ou être ?', [
  { t: 'title', kick: 'TEMA 2', text: 'Le passé composé', sub: 'avoir o être + participio', d: 6, say: 'Tema dos. El passé composé.' },
  { t: 'table', head: 'Auxiliar', rows: [['avoir', 'j’ai mangé'], ['être', 'je suis allé(e)'], ['être', 'elle est née', 'c4']], d: 10, try: 1, tryq: 'Elle ___ (partir) hier.' },
  { t: 'text', head: 'Concordancia', body: 'Con être, el participio concuerda: elles sont arrivées.', d: 8 },
  E(['Casa de être', 'Participios irregulares', 'ne + auxiliar + pas']) ],
  { after: 2, q: 'Elle ___ hier.', o: ['est partie', 'a parti', 'est parti', 'a partie'], a: 0, why: 'être + concordancia.' }),
R('f3-t3-imparfait', 3, 'Imparfait', 'Decorado y acción', [
  { t: 'title', kick: 'TEMA 3', text: 'L’imparfait', sub: 'Contar en pasado', d: 6, say: 'Tema tres. El imparfait y el relato.' },
  { t: 'formula', label: 'Formación', f: 'nous (présent) → raíz + -ais', note: 'nous faisons → je faisais. être: j’étais.', d: 9 },
  { t: 'text', head: 'Juntos', body: 'Je dormais quand le téléphone a sonné.', d: 9, try: 1, tryq: 'Il ___ (faire) beau.' },
  E(['Imparfait: descripción y hábito', 'Passé composé: acción', 'soudain → passé composé']) ],
  { after: 2, q: 'Il ___ beau.', o: ['faisait', 'a fait', 'fait', 'fera'], a: 0, why: 'Descripción del tiempo.' }),
R('f3-t4-futur', 4, 'Futur', 'Demain et plus tard', [
  { t: 'title', kick: 'TEMA 4', text: 'Le futur', sub: 'Proche y simple', d: 6, say: 'Tema cuatro. El futuro.' },
  { t: 'table', head: 'Formas', rows: [['futur proche', 'je vais partir'], ['futur simple', 'je partirai'], ['venir de', 'je viens de partir', 'c4']], d: 10, try: 1, tryq: 'Demain, je ___ (être) à Lorca.' },
  { t: 'text', head: 'Raíces irregulares', body: 'ser-, aur-, ir-, fer-, viendr-, pourr-, verr-.', d: 8 },
  E(['Terminaciones de avoir', 'si + presente → futuro', 'quand + futuro']) ],
  { after: 2, q: 'Demain, je ___ à Lorca.', o: ['serai', 'suis été', 'étais', 'serais'], a: 0, why: 'être → ser-.' }),
R('f3-t5-articles', 5, 'Articles', 'Du pain, de l’eau', [
  { t: 'title', kick: 'TEMA 5', text: 'Les articles', sub: 'Partitivos y cantidades', d: 6, say: 'Tema cinco. Artículos, partitivos y cantidades.' },
  { t: 'table', head: 'Partitivo', rows: [['du', 'pain'], ['de la', 'confiture'], ['de l’', 'eau'], ['pas de', 'lait', 'c4']], d: 10, try: 1, tryq: 'Un kilo ___ tomates.' },
  { t: 'text', head: 'Contracciones', body: 'au, aux, du, des: à le y de le no existen.', d: 8 },
  E(['Gustos: le, la, les', 'Cantidad + de', 'Negación + de']) ],
  { after: 2, q: 'Un kilo ___ tomates.', o: ['de', 'des', 'du', 'les'], a: 0, why: 'Cantidad + de.' }),
R('f3-t6-adjectifs', 6, 'Adjectifs', 'Plus beau que…', [
  { t: 'title', kick: 'TEMA 6', text: 'Les adjectifs', sub: 'Describir y comparar', d: 6, say: 'Tema seis. Adjetivos, comparativo y superlativo.' },
  { t: 'table', head: 'Femenino', rows: [['petit', 'petite'], ['heureux', 'heureuse'], ['sportif', 'sportive'], ['beau', 'belle', 'c4']], d: 10, try: 1, tryq: 'Ce gâteau est ___ (bon +) que l’autre.' },
  { t: 'formula', label: 'Comparar', f: 'plus / moins / aussi + adj + que', note: 'bon → meilleur.', d: 9 },
  E(['Casi todos detrás', 'beau, petit, grand delante', 'bel, nouvel, vieil ante vocal']) ],
  { after: 2, q: 'Ce gâteau est ___ que l’autre.', o: ['meilleur', 'plus bon', 'mieux', 'bonne'], a: 0, why: 'bon → meilleur.' }),
R('f3-t7-pronoms', 7, 'Pronoms', 'Je le vois, j’y vais', [
  { t: 'title', kick: 'TEMA 7', text: 'Les pronoms', sub: 'le, lui, y, en', d: 6, say: 'Tema siete. Los pronombres complemento.' },
  { t: 'table', head: 'Pronombres', rows: [['COD', 'le, la, les'], ['COI', 'lui, leur'], ['lugar', 'y'], ['cantidad', 'en', 'c4']], d: 10, try: 1, tryq: 'Tu parles à Léa ? Oui, je ___ parle.' },
  { t: 'text', head: 'Posición', body: 'Delante del verbo: je ne la vois pas, je vais la voir.', d: 8 },
  E(['à + persona → lui/leur', 'à + lugar → y', 'de + cosa → en']) ],
  { after: 2, q: 'Tu parles à Léa ? Oui, je ___ parle.', o: ['lui', 'la', 'y', 'en'], a: 0, why: 'parler à → lui.' }),
R('f3-t8-questions', 8, 'Questions', 'Est-ce que… ?', [
  { t: 'title', kick: 'TEMA 8', text: 'Questions et relatifs', sub: 'Preguntar y unir', d: 6, say: 'Tema ocho. Preguntas y relativos.' },
  { t: 'table', head: 'Tres formas', rows: [['Tu viens ?', 'informal'], ['Est-ce que tu viens ?', 'neutra'], ['Viens-tu ?', 'formal', 'c4']], d: 10, try: 1, tryq: 'Le film ___ j’ai vu.' },
  { t: 'text', head: 'Relativos', body: 'qui + verbo · que + sujeto · où lugar · dont = de.', d: 8 },
  E(['A-t-il… ?', 'quel concuerda', 'Qu’est-ce que… ?']) ],
  { after: 2, q: 'Le film ___ j’ai vu.', o: ['que', 'qui', 'où', 'dont'], a: 0, why: 'Le sigue un sujeto.' }),
R('f3-t9-imperatif', 9, 'Impératif', 'Tournez à gauche !', [
  { t: 'title', kick: 'TEMA 9', text: 'L’impératif', sub: 'Órdenes, consejos, cortesía', d: 6, say: 'Tema nueve. Imperativo, consejo y cortesía.' },
  { t: 'table', head: 'Formas', rows: [['tu', 'Mange !'], ['nous', 'Mangeons !'], ['vous', 'Mangez !'], ['être', 'Sois sage !', 'c4']], d: 10, try: 1, tryq: 'En una tienda: Je ___ un croissant.' },
  { t: 'text', head: 'Cortesía', body: 'Je voudrais… Pourriez-vous… ? Tu devrais…', d: 8 },
  E(['-er sin s en tú', 'Ne… pas alrededor', 'vous con desconocidos']) ],
  { after: 2, q: 'Je ___ un croissant, s’il vous plaît.', o: ['voudrais', 'veux', 'voulez', 'vouloir'], a: 0, why: 'Condicional de cortesía.' }),
R('f3-t10-sons', 10, 'Sons', 'Soixante-dix ?!', [
  { t: 'title', kick: 'TEMA 10', text: 'Sons et nombres', sub: 'Pronunciación y números', d: 6, say: 'Tema diez. Sonidos, números y falsos amigos.' },
  { t: 'table', head: 'Números', rows: [['70', 'soixante-dix'], ['80', 'quatre-vingts'], ['90', 'quatre-vingt-dix', 'c4']], d: 10, try: 1, tryq: '¿Cómo se dice 75?' },
  { t: 'text', head: 'Falsos amigos', body: 'carte = tarjeta, rester = quedarse, constipé ≠ resfriado.', d: 8 },
  E(['Letras finales mudas', 'Liaison: les‿amis', 'é cerrada, è abierta']) ],
  { after: 2, q: '75 =', o: ['soixante-quinze', 'septante-cinq', 'soixante-cinq', 'quatre-vingt-quinze'], a: 0, why: '60 + 15 (septante-cinq en Bélgica y Suiza).' }),
R('f3-t11-francophonie', 11, 'Francophonie', 'Le français dans le monde', [
  { t: 'title', kick: 'TEMA 11', text: 'La francophonie', sub: 'Cinco continentes', d: 6, say: 'Tema once. La francofonía y la vida diaria.' },
  { t: 'table', head: 'Dónde', rows: [['Europa', 'Francia, Bélgica, Suiza'], ['América', 'Quebec, Haití'], ['África', 'Senegal, Congo…', 'c4']], d: 10, try: 1, tryq: '¿Dónde vive la mayoría de francófonos?' },
  { t: 'text', head: 'En Francia', body: 'Collège de 11 a 15 años, notas sobre 20, comida a las 12.', d: 8 },
  E(['Unos 320 millones', 'jouer au / jouer du', 'Mediar: explicar la idea']) ],
  { after: 2, q: 'La mayoría de francófonos vive en…', o: ['África', 'Europa', 'América', 'Asia'], a: 0, why: 'Según la OIF.' }),
R('f3-t12-ecrire', 12, 'Écrire', 'Salut ! … Bisous', [
  { t: 'title', kick: 'TEMA 12', text: 'Comprendre et écrire', sub: 'Mensajes, relatos, opinión', d: 6, say: 'Tema doce. Comprensión y expresión escrita.' },
  { t: 'table', head: 'Registro', rows: [['tu', 'Salut… Bisous'], ['vous', 'Madame, Monsieur… Cordialement', 'c4']], d: 10, try: 1, tryq: '¿Despedida formal?' },
  { t: 'text', head: 'Opinión', body: 'À mon avis… d’abord… ensuite… pour conclure…', d: 8 },
  E(['No mezcles tu y vous', 'Conectores', 'Revisa acentos y verbos']) ],
  { after: 2, q: 'Despedida formal:', o: ['Cordialement,', 'Bisous,', 'À plus !', 'Salut !'], a: 0, why: 'Registro formal.' })
];
})();
