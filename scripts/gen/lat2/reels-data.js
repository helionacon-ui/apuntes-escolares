/* Reels de Latín II. Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
window.REELS = [
R('l-t1-traduccion', 1, 'Traducción', 'Cómo traducir un texto', [
  { t: 'title', kick: 'TEMA 1', text: 'Traducir latín', sub: 'Un método, no adivinar', d: 6, say: 'Tema uno. Un método para traducir latín sin perderse.' },
  { t: 'steps', head: 'Método', items: ['Lee todo el texto', 'Separa oraciones', 'Busca el verbo', 'Busca el sujeto', 'Complementos', 'Traduce y revisa'], d: 14 },
  { t: 'table', head: 'Diccionario', rows: [['rosa, -ae', '1.ª decl.'], ['miles, -itis', '3.ª decl.'], ['rego, -is, -ere', '3.ª conj.', 'c4']], d: 11, try: 1, tryq: '¿De qué declinación es miles, militis?' },
  { t: 'text', head: 'Consejo', body: 'El verbo suele ir al final. Primero el verbo, después el nominativo que concuerda con él.', d: 10 },
  { t: 'end', items: ['Analiza antes de traducir', 'Enunciado completo', 'Español natural'], d: 7 } ],
  { after: 2, q: 'El genitivo del enunciado sirve para…', o: ['saber la declinación y el tema', 'saber el género', 'traducir el verbo', 'nada'], a: 0, why: 'rosa, rosae → 1.ª; miles, militis → tema milit-.' }),
R('l-t2-nombre', 2, 'Declinaciones', 'Cinco declinaciones', [
  { t: 'title', kick: 'TEMA 2', text: 'El nombre', sub: 'Casos y declinaciones', d: 6, say: 'Tema dos. Las cinco declinaciones y los adjetivos.' },
  { t: 'table', head: 'Genitivo sg.', rows: [['1.ª', '-ae'], ['2.ª', '-i'], ['3.ª', '-is'], ['4.ª', '-us'], ['5.ª', '-ei', 'c4']], d: 12, try: 1, tryq: '¿De qué declinación es dies, diei?' },
  { t: 'text', head: 'Neutros', body: 'Nominativo, vocativo y acusativo iguales. Plural en -a: templa, corpora.', d: 10 },
  { t: 'table', head: 'Adjetivos', rows: [['bonus, -a, -um', '2.ª-1.ª'], ['fortis, -e', '3.ª'], ['melior / optimus', 'grados', 'c4']], d: 11 },
  { t: 'end', items: ['Ablativo plural -is / -ibus', 'Concordancia', 'Comparativo -ior'], d: 7 } ],
  { after: 2, q: 'corpora es…', o: ['N/Ac plural neutro', 'ablativo singular', 'genitivo plural', 'dativo'], a: 0, why: 'corpus, corporis (n.).' }),
R('l-t3-pronombres', 3, 'Pronombres', 'Is, hic, ille, qui', [
  { t: 'title', kick: 'TEMA 3', text: 'Pronombres', sub: 'Pequeños y frecuentes', d: 6, say: 'Tema tres. Los pronombres, palabras cortas que aparecen en todos los textos.' },
  { t: 'table', head: 'Demostrativos', rows: [['hic', 'este'], ['iste', 'ese'], ['ille', 'aquel'], ['is', 'él, ese', 'c4']], d: 12 },
  { t: 'text', head: 'Reflexivo', body: 'se y suus remiten al sujeto. eius remite a otro: «de él».', d: 10, try: 1, tryq: '¿Caesar suum filium vidit habla del hijo de César?' },
  { t: 'text', head: 'Relativo', body: 'qui, quae, quod: género y número del antecedente, caso de su función.', d: 11 },
  { t: 'end', items: ['Genitivo en -ius', 'Dativo en -i', 'Relativo de enlace'], d: 7 } ],
  { after: 3, q: 'El relativo toma su caso de…', o: ['su función en la oración de relativo', 'el antecedente', 'el verbo principal', 'el sujeto'], a: 0, why: 'Concuerda en género y número; el caso depende de su función.' }),
R('l-t4-verbo', 4, 'Verbo', 'Temas y tiempos', [
  { t: 'title', kick: 'TEMA 4', text: 'El verbo', sub: 'Presente, perfecto y supino', d: 6, say: 'Tema cuatro. El verbo latino y sus tres temas.' },
  { t: 'table', head: 'Marcas', rows: [['-ba-', 'imperfecto'], ['-bo / -am, -es', 'futuro'], ['-era-', 'pluscuamperfecto'], ['-isse-', 'plusc. subj.', 'c4']], d: 13, try: 1, tryq: '¿Qué tiempo es amabant?' },
  { t: 'text', head: 'Pasiva', body: 'Desinencias -r, -ris, -tur, -mur, -mini, -ntur. En los perfectos: participio + sum: capta est.', d: 11 },
  { t: 'text', head: 'Deponentes', body: 'Forma pasiva, significado activo: sequitur, «sigue».', d: 9 },
  { t: 'end', items: ['Tema de perfecto: -v-, -u-, -s-', 'sum y possum', 'Deponentes'], d: 7 } ],
  { after: 2, q: 'reget es…', o: ['futuro de rego', 'presente', 'perfecto', 'subjuntivo'], a: 0, why: '3.ª conjugación: futuro en -am, -es, -et.' }),
R('l-t5-formas', 5, 'Formas nominales', 'Participio e infinitivo', [
  { t: 'title', kick: 'TEMA 5', text: 'Formas nominales', sub: 'Lo que más cae en la PAU', d: 6, say: 'Tema cinco. Infinitivos, participios, gerundio y gerundivo.' },
  { t: 'table', head: 'Participios', rows: [['amans', 'presente: que ama'], ['amatus', 'perfecto: amado'], ['amaturus', 'futuro: que va a amar', 'c4']], d: 12 },
  { t: 'text', head: 'Ablativo absoluto', body: 'Urbe capta: tomada la ciudad. Sustantivo y participio en ablativo, sueltos de la oración.', d: 12, try: 1, tryq: '¿Cómo traduces Caesare duce?' },
  { t: 'text', head: 'Infinitivo', body: 'Dicit hostes venire: dice que los enemigos vienen. Acusativo sujeto más infinitivo.', d: 11 },
  { t: 'end', items: ['Participio concertado', 'ad + gerundivo: finalidad', 'delenda est: obligación'], d: 7 } ],
  { after: 2, q: 'Urbe capta se traduce…', o: ['tomada la ciudad', 'la ciudad toma', 'para tomar la ciudad', 'la ciudad fue tomada por'], a: 0, why: 'Ablativo absoluto con participio de perfecto.' }),
R('l-t6-casos', 6, 'Casos', 'Qué hace cada caso', [
  { t: 'title', kick: 'TEMA 6', text: 'Sintaxis de los casos', sub: 'Funciones', d: 6, say: 'Tema seis. Qué función tiene cada caso en la oración.' },
  { t: 'table', head: 'Casos', rows: [['Nominativo', 'sujeto, atributo'], ['Acusativo', 'CD, dirección'], ['Genitivo', 'complemento del nombre'], ['Dativo', 'CI, posesivo'], ['Ablativo', 'circunstancial', 'c4']], d: 14 },
  { t: 'table', head: 'Lugar', rows: [['in + Ac', 'adonde'], ['in + Ab', 'donde'], ['ex, a + Ab', 'de donde'], ['Romae', 'locativo', 'c4']], d: 12, try: 1, tryq: '¿Cómo se dice «en Roma»?' },
  { t: 'end', items: ['Agente: a/ab + Ab', 'Dativo + sum = tener', 'Ablativo de tiempo'], d: 7 } ],
  { after: 2, q: 'Caesari multae legiones erant significa…', o: ['César tenía muchas legiones', 'las legiones eran de César por', 'a César le daban legiones', 'César era legión'], a: 0, why: 'Dativo posesivo.' }),
R('l-t7-compuesta', 7, 'Compuesta', 'Relativo y completivas', [
  { t: 'title', kick: 'TEMA 7', text: 'Oración compuesta', sub: 'Coordinación y sustantivas', d: 6, say: 'Tema siete. Coordinadas, relativas y completivas.' },
  { t: 'table', head: 'Coordinación', rows: [['et, -que, atque', 'copulativas'], ['sed, autem', 'adversativas'], ['aut, vel', 'disyuntivas'], ['nam, enim', 'causales', 'c4']], d: 12 },
  { t: 'text', head: 'Completivas', body: 'Infinitivo tras verbos de lengua. ut o ne con subjuntivo tras verbos de pedir, mandar o temer.', d: 12, try: 1, tryq: '¿Imperavit ut venirent es completiva o final?' },
  { t: 'text', head: 'Interrogativa indirecta', body: 'Rogavit cur venissent: preguntó por qué habían venido. Siempre subjuntivo.', d: 10 },
  { t: 'end', items: ['-que va pegado detrás', 'Relativo de enlace', 'ne tras timeo = que'], d: 7 } ],
  { after: 2, q: 'Timeo ne veniat significa…', o: ['temo que venga', 'temo que no venga', 'para que no venga', 'aunque venga'], a: 0, why: 'Con verbos de temor, ne = que.' }),
R('l-t8-adverbiales', 8, 'Adverbiales', 'Cum, ut, si', [
  { t: 'title', kick: 'TEMA 8', text: 'Subordinadas adverbiales', sub: 'Cum, ut, quod, si', d: 6, say: 'Tema ocho. Las conjunciones con varios significados.' },
  { t: 'table', head: 'cum', rows: [['+ indicativo', 'cuando'], ['+ subjuntivo', 'como, cuando'], ['+ subj. y tamen', 'aunque', 'c4']], d: 12 },
  { t: 'table', head: 'ut', rows: [['+ indicativo', 'como, cuando'], ['+ subjuntivo', 'para que'], ['tam… ut', 'tan… que', 'c4']], d: 12, try: 1, tryq: '¿Edimus ut vivamus es final?' },
  { t: 'text', head: 'Condicionales', body: 'si y nisi. Indicativo: real. Subjuntivo presente: posible. Imperfecto o pluscuamperfecto: irreal.', d: 11 },
  { t: 'end', items: ['quod: porque', 'postquam: después de que', 'quamquam: aunque'], d: 7 } ],
  { after: 2, q: 'Tam fortis erat ut nemo eum vinceret: la subordinada es…', o: ['consecutiva', 'final', 'temporal', 'causal'], a: 0, why: 'tam… ut.' }),
R('l-t9-evolucion', 9, 'Evolución', 'Del latín al castellano', [
  { t: 'title', kick: 'TEMA 9', text: 'Evolución fonética', sub: 'De pŏpŭlum a pueblo', d: 6, say: 'Tema nueve. Cómo las palabras latinas se convirtieron en castellanas.' },
  { t: 'table', head: 'Vocales', rows: [['ĕ tónica', 'ie: petram, piedra'], ['ŏ tónica', 'ue: portam, puerta'], ['ĭ', 'e'], ['ŭ', 'o', 'c4']], d: 13 },
  { t: 'table', head: 'Consonantes', rows: [['-m final', 'se pierde'], ['p, t, c entre vocales', 'b, d, g'], ['f- inicial', 'h-'], ['-ct-', '-ch-', 'c4']], d: 13, try: 1, tryq: '¿Qué da factum?' },
  { t: 'steps', head: 'pŏpŭlum', items: ['pŏpŭlu', 'pŏpolo', 'pŏplo (síncopa)', 'pŏblo', 'pueblo'], d: 12 },
  { t: 'end', items: ['Orden de los cambios', 'cl-, pl- > ll-', 'Nombra cada regla'], d: 7 } ],
  { after: 3, q: 'clavem da…', o: ['llave', 'clave', 'cave', 'chave'], a: 0, why: 'cl- > ll- y pérdida de -m.' }),
R('l-t10-lexico', 10, 'Léxico', 'Palabras con historia', [
  { t: 'title', kick: 'TEMA 10', text: 'Léxico latino', sub: 'Patrimoniales y cultismos', d: 6, say: 'Tema diez. Las palabras latinas que usamos cada día.' },
  { t: 'table', head: 'Dobletes', rows: [['fabulam', 'habla / fábula'], ['clavem', 'llave / clave'], ['directum', 'derecho / directo', 'c4']], d: 12, try: 1, tryq: '¿Cuál es el cultismo en llave y clave?' },
  { t: 'text', head: 'Latinismos', body: 'a priori, grosso modo, in situ, curriculum vitae, ad hoc, sine die.', d: 10 },
  { t: 'text', head: 'Cartagena', body: 'Carthago Nova, fundada por Asdrúbal hacia el 227 antes de Cristo, tomada por Escipión en el 209.', d: 11 },
  { t: 'end', items: ['Patrimonial: evolución completa', 'Cultismo: casi latín', 'Semicultismo: a medias'], d: 7 } ],
  { after: 2, q: 'grosso modo significa…', o: ['aproximadamente', 'a lo grande', 'de forma grosera', 'por la fuerza'], a: 0, why: '«De manera aproximada».' }),
R('l-t11-literatura', 11, 'Literatura', 'Géneros y autores', [
  { t: 'title', kick: 'TEMA 11', text: 'Literatura latina', sub: 'Géneros y pervivencia', d: 6, say: 'Tema once. Los grandes autores de Roma y su huella.' },
  { t: 'table', head: 'Épica', rows: [['Virgilio', 'Eneida'], ['Ovidio', 'Metamorfosis', 'c4']], d: 10 },
  { t: 'table', head: 'Historia', rows: [['César', 'Galias'], ['Livio', 'Ab urbe condita'], ['Eutropio', 'Breviarium', 'c4']], d: 11, try: 1, tryq: '¿Qué autor de prosa sale en la PAU de Murcia?' },
  { t: 'table', head: 'Lírica y teatro', rows: [['Horacio', 'carpe diem'], ['Catulo', 'Lesbia'], ['Plauto', 'comedia'], ['Séneca', 'tragedia', 'c4']], d: 12 },
  { t: 'end', items: ['Tópicos literarios', 'Hispanos: Séneca, Marcial, Quintiliano', 'Pervivencia'], d: 7 } ],
  { after: 3, q: 'Beatus ille es un tópico de…', o: ['Horacio', 'Catulo', 'César', 'Plauto'], a: 0, why: 'Epodo II.' }),
R('l-t12-mitos', 12, 'Mitos', 'Mitos que siguen vivos', [
  { t: 'title', kick: 'TEMA 12', text: 'Mitología y legado', sub: 'Ovidio y Virgilio', d: 6, say: 'Tema doce. Los mitos clásicos y su legado.' },
  { t: 'table', head: 'Metamorfosis', rows: [['Aracne', 'araña'], ['Dafne', 'laurel'], ['Narciso', 'flor'], ['Ícaro', 'cae al mar', 'c4']], d: 12, try: 1, tryq: '¿En qué se convierte Dafne?' },
  { t: 'text', head: 'Pervivencia', body: 'Velázquez pinta Las hilanderas; Bernini esculpe Apolo y Dafne; Garcilaso le dedica un soneto.', d: 11 },
  { t: 'steps', head: 'Cómo responder', items: ['Personajes', 'Historia', 'Sentido', 'Fuente', 'Pervivencia'], d: 11 },
  { t: 'end', items: ['Mito de Eneas', 'Vía Láctea', 'Rómulo y Remo'], d: 7 } ],
  { after: 3, q: 'Quien desafía a Minerva tejiendo es…', o: ['Aracne', 'Dafne', 'Tisbe', 'Eco'], a: 0, why: 'Ovidio, Metamorfosis VI.' })
];
})();
