/* Reels de Inglés (1.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('i1e-t1-be', 1, 'Be', 'Be and have got', [
  { t: 'title', kick: 'TEMA 1', text: 'Be and have got', sub: 'Who are you?', d: 6, say: 'Tema uno. Los verbos be y have got.' },
  { t: 'table', head: 'I am…', rows: [['I am', 'I’m'], ['he / she / it is', 'he’s'], ['we / you / they are', 'we’re'], ['I have got', 'I’ve got', 'c4']], d: 10, try: 1, tryq: 'She ___ 12 years old.' },
  { t: 'text', head: 'Have got', body: 'Posesión, familia y aspecto: I’ve got two brothers. Has she got…?', d: 8 },
  E(['Edad con be', 'He has got', 'Is she…? Has she got…?']) ],
  { after: 2, q: 'She ___ 12 years old.', o: ['is', 'has', 'have', 'are'], a: 0, why: 'La edad se dice con be.' }),
R('i1e-t2-routines', 2, 'Routines', 'Every day', [
  { t: 'title', kick: 'TEMA 2', text: 'Every day', sub: 'Present simple', d: 6, say: 'Tema dos. El present simple para rutinas.' },
  { t: 'table', head: 'I play…', rows: [['I play', 'you play'], ['he plays', 'she watches'], ['he studies', 'he has', 'c4']], d: 10, try: 1, tryq: 'My brother ___ (watch) TV every night.' },
  { t: 'text', head: 'Negative and questions', body: 'don’t / doesn’t + verbo base. Do you…? Does she…?', d: 8 },
  E(['-s en he, she, it', 'doesn’t + base', 'Adverbio antes del verbo']) ],
  { after: 2, q: 'My brother ___ TV every night.', o: ['watches', 'watch', 'watchs', 'is watch'], a: 0, why: 'Tercera persona: -es tras ch.' }),
R('i1e-t3-continuous', 3, 'Now', 'Right now!', [
  { t: 'title', kick: 'TEMA 3', text: 'Right now!', sub: 'Present continuous', d: 6, say: 'Tema tres. El present continuous para lo que pasa ahora.' },
  { t: 'table', head: 'I am…', rows: [['I am', 'playing'], ['she is', 'writing'], ['they are', 'swimming', 'c4']], d: 10, try: 1, tryq: 'Look! It ___ (snow).' },
  { t: 'text', head: 'Stative verbs', body: 'like, love, know, want, need: sin -ing.', d: 8 },
  E(['am / is / are + -ing', 'now, look!, listen!', 'Rutina → simple']) ],
  { after: 2, q: 'Look! It ___.', o: ['is snowing', 'snows', 'snow', 'snowing'], a: 0, why: 'Look! indica ahora.' }),
R('i1e-t4-quantity', 4, 'Quantity', 'Some or any?', [
  { t: 'title', kick: 'TEMA 4', text: 'Some or any?', sub: 'There is, there are', d: 6, say: 'Tema cuatro. There is, there are y las cantidades.' },
  { t: 'table', head: 'There is…', rows: [['There is', 'a / some + incontable'], ['There are', 'some + plural'], ['Is there any…?', 'Are there any…?', 'c4']], d: 10, try: 1, tryq: 'How ___ water do you drink?' },
  { t: 'text', head: 'Many or much?', body: 'many + contable; much + incontable; a lot of para los dos.', d: 8 },
  E(['some en afirmativa', 'any en negativa y pregunta', 'much / many']) ],
  { after: 2, q: 'How ___ water do you drink?', o: ['much', 'many', 'any', 'a few'], a: 0, why: 'Water es incontable.' }),
R('i1e-t5-past', 5, 'Past', 'Yesterday', [
  { t: 'title', kick: 'TEMA 5', text: 'Yesterday', sub: 'Was, were and -ed', d: 6, say: 'Tema cinco. El pasado de be y los verbos regulares.' },
  { t: 'table', head: 'I / he was…', rows: [['I / he was', 'we / they were'], ['play', 'played'], ['study', 'studied'], ['stop', 'stopped', 'c4']], d: 10, try: 1, tryq: 'We ___ at the beach yesterday.' },
  { t: 'text', head: 'Negative', body: 'didn’t + verbo base: I didn’t watch TV. Did you…?', d: 8 },
  E(['was / were', '-ed: tres sonidos', 'didn’t + base']) ],
  { after: 2, q: 'We ___ at the beach yesterday.', o: ['were', 'was', 'are', 'did'], a: 0, why: 'We → were.' }),
R('i1e-t6-irregular', 6, 'Irregular', 'Telling stories', [
  { t: 'title', kick: 'TEMA 6', text: 'Telling stories', sub: 'Irregular verbs', d: 6, say: 'Tema seis. Los verbos irregulares y cómo contar una historia.' },
  { t: 'table', head: 'go…', rows: [['go', 'went'], ['see', 'saw'], ['buy', 'bought'], ['eat', 'ate', 'c4']], d: 10, try: 1, tryq: 'Last summer I ___ (go) to Mazarrón.' },
  { t: 'text', head: 'Connectors', body: 'First, then, after that, finally: ordenan la historia.', d: 8 },
  E(['Memoriza en grupos', 'did + base, nunca *did went', 'first, then, finally']) ],
  { after: 2, q: 'Last summer I ___ to Mazarrón.', o: ['went', 'goed', 'go', 'did go'], a: 0, why: 'Go es irregular: went.' }),
R('i1e-t7-compare', 7, 'Compare', 'Bigger and the best', [
  { t: 'title', kick: 'TEMA 7', text: 'Bigger and the best', sub: 'Comparatives', d: 6, say: 'Tema siete. Comparativos y superlativos.' },
  { t: 'table', head: 'old…', rows: [['old', 'older, the oldest'], ['big', 'bigger, the biggest'], ['beautiful', 'more beautiful'], ['good', 'better, the best', 'c4']], d: 10, try: 1, tryq: 'The Mar Menor is ___ (big) lagoon in Spain.' },
  { t: 'text', head: 'As … as', body: 'Igualdad: as tall as. Inferioridad: not as tall as.', d: 8 },
  E(['Corto: -er / -est', 'Largo: more / most', 'Comparativo + than']) ],
  { after: 2, q: 'The Mar Menor is ___ lagoon in Spain.', o: ['the biggest', 'the bigger', 'biggest', 'the most big'], a: 0, why: 'Superlativo: the + -est.' }),
R('i1e-t8-modals', 8, 'Modals', 'Rules and advice', [
  { t: 'title', kick: 'TEMA 8', text: 'Rules and advice', sub: 'Can, must, should', d: 6, say: 'Tema ocho. Los verbos modales can, must y should.' },
  { t: 'table', head: 'can…', rows: [['can', 'habilidad, permiso'], ['must', 'obligación'], ['mustn’t', 'prohibición'], ['should', 'consejo', 'c4']], d: 10, try: 1, tryq: 'You ___ use your phone in the exam.' },
  { t: 'text', head: 'Don’t have to', body: 'No es necesario. ¡No es lo mismo que mustn’t!', d: 8 },
  E(['Modal + base', 'Sin -s ni to', 'mustn’t ≠ don’t have to']) ],
  { after: 2, q: 'You ___ use your phone in the exam.', o: ['mustn’t', 'don’t have to', 'should', 'can'], a: 0, why: 'Está prohibido.' }),
R('i1e-t9-future', 9, 'Future', 'Going to or will?', [
  { t: 'title', kick: 'TEMA 9', text: 'Going to or will?', sub: 'The future', d: 6, say: 'Tema nueve. El futuro con going to y will.' },
  { t: 'table', head: 'going to…', rows: [['going to', 'plan'], ['going to', 'predicción con pruebas'], ['will', 'decisión ahora'], ['will', 'promesa', 'c4']], d: 10, try: 1, tryq: 'It’s dark. I ___ turn on the light.' },
  { t: 'text', head: 'Present continuous', body: 'Citas organizadas: I’m meeting Ana at five.', d: 8 },
  E(['Plan: going to', 'Decisión ahora: will', 'won’t = will not']) ],
  { after: 2, q: 'It’s dark. I ___ turn on the light.', o: ['’ll', '’m going to', 'turn', 'am'], a: 0, why: 'Decisión en el momento.' }),
R('i1e-t10-prepositions', 10, 'Prepositions', 'At, on, in', [
  { t: 'title', kick: 'TEMA 10', text: 'At, on, in', sub: 'Pronouns and prepositions', d: 6, say: 'Tema diez. Pronombres, posesivos y preposiciones.' },
  { t: 'table', head: 'at…', rows: [['at', '7 o’clock, night'], ['on', 'Monday, 5th May'], ['in', 'July, 2025, summer', 'c4']], d: 10, try: 1, tryq: 'My birthday is ___ March.' },
  { t: 'text', head: 'Object pronouns', body: 'me, you, him, her, it, us, them: detrás del verbo.', d: 8 },
  E(['at hora', 'on día', 'in mes y año']) ],
  { after: 2, q: 'My birthday is ___ March.', o: ['in', 'on', 'at', 'to'], a: 0, why: 'Meses: in.' }),
R('i1e-t11-vocabulary', 11, 'Words', 'Numbers and dates', [
  { t: 'title', kick: 'TEMA 11', text: 'Numbers and dates', sub: 'Vocabulary', d: 6, say: 'Tema once. Números, fechas y vocabulario básico.' },
  { t: 'table', head: '1st…', rows: [['1st', 'first'], ['2nd', 'second'], ['3rd', 'third'], ['12th', 'twelfth', 'c4']], d: 10, try: 1, tryq: '9:30 is…' },
  { t: 'text', head: 'False friends', body: 'library = biblioteca; bookshop = librería.', d: 8 },
  E(['Ordinales en fechas', 'past / to en la hora', 'Ojo con los falsos amigos']) ],
  { after: 2, q: '9:30 is…', o: ['half past nine', 'half to ten', 'nine and half', 'half past ten'], a: 0, why: 'Half past = y media.' }),
R('i1e-t12-writing', 12, 'Writing', 'Plan, write, check', [
  { t: 'title', kick: 'TEMA 12', text: 'Plan, write, check', sub: 'Writing', d: 6, say: 'Tema doce. Leer y escribir: descripciones y correos.' },
  { t: 'table', head: 'Hi Sam,…', rows: [['Hi Sam,', 'saludo'], ['Thanks for…', 'apertura'], ['news, plans', 'cuerpo'], ['Love, Marta', 'despedida', 'c4']], d: 10, try: 1, tryq: 'I was tired, ___ I went to bed.' },
  { t: 'text', head: 'Check', body: 'Revisa la -s, los pasados y las mayúsculas.', d: 8 },
  E(['Un párrafo, una idea', 'and, but, because, so', 'Revisa al final']) ],
  { after: 2, q: 'I was tired, ___ I went to bed.', o: ['so', 'but', 'because', 'or'], a: 0, why: 'Consecuencia.' })
];
})();
