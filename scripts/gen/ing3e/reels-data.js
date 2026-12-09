/* Reels de Inglés (3.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('i3-t1-present', 1, 'Present', 'Every day or right now?', [
  { t: 'title', kick: 'TEMA 1', text: 'Present tenses', sub: 'Simple and continuous', d: 6, say: 'Tema uno. Present simple y present continuous.' },
  { t: 'table', head: 'Uses', rows: [['I study', 'every day'], ['I’m studying', 'now'], ['I’m meeting Ana', 'plan', 'c4']], d: 10, try: 1, tryq: 'Listen! Someone ___ (sing).' },
  { t: 'text', head: 'Stative verbs', body: 'know, want, like, need: no suelen ir en -ing.', d: 8 },
  E(['-s con he/she/it', 'Adverbio delante del verbo', 'Detrás de be']) ],
  { after: 2, q: 'Listen! Someone ___.', o: ['sings', 'is singing', 'sing', 'sang'], a: 1, why: 'Ocurre ahora.' }),
R('i3-t2-past', 2, 'Past', 'Telling stories', [
  { t: 'title', kick: 'TEMA 2', text: 'Past tenses', sub: 'Simple, continuous, used to', d: 6, say: 'Tema dos. Los tiempos de pasado.' },
  { t: 'text', head: 'Interruption', body: 'I was walking home when it started to rain.', d: 9, try: 1, tryq: 'While she ___ (swim), it started to rain.' },
  { t: 'formula', label: 'used to', f: 'I used to play football', note: 'Hábito pasado que ya no ocurre.', d: 9 },
  E(['did + infinitivo', 'when corta, while larga', 'Aprende los irregulares']) ],
  { after: 2, q: 'While she ___, it started to rain.', o: ['swam', 'was swimming', 'swims', 'has swum'], a: 1, why: 'Acción larga.' }),
R('i3-t3-perfect', 3, 'Perfect', 'Ever been there?', [
  { t: 'title', kick: 'TEMA 3', text: 'Present perfect', sub: 'Or past simple?', d: 6, say: 'Tema tres. Present perfect y past simple.' },
  { t: 'table', head: 'Keys', rows: [['for', 'duración'], ['since', 'inicio'], ['ever / never', 'experiencias'], ['yesterday', 'past simple', 'c4']], d: 10, try: 1, tryq: 'I’ve lived here ___ 2019.' },
  { t: 'text', head: 'been / gone', body: 'He’s been to London (ha vuelto). He’s gone to London (está allí).', d: 9 },
  E(['have + participio', '¿Fecha? past simple', 'yet al final']) ],
  { after: 2, q: 'I’ve lived here ___ 2019.', o: ['for', 'since', 'ago', 'yet'], a: 1, why: 'Punto de inicio.' }),
R('i3-t4-future', 4, 'Future', 'Will or going to?', [
  { t: 'title', kick: 'TEMA 4', text: 'Future forms', sub: 'Plans and predictions', d: 6, say: 'Tema cuatro. Las formas de futuro.' },
  { t: 'table', head: 'Forms', rows: [['will', 'decisión ahora'], ['going to', 'plan / evidencia'], ['-ing', 'cita'], ['present', 'horario', 'c4']], d: 10, try: 1, tryq: 'Look at the clouds! It ___ rain.' },
  { t: 'text', head: 'When + present', body: 'I’ll call you when I arrive. Nunca «when I will arrive».', d: 8 },
  E(['Promesas: will', 'Planes: going to', 'Horarios: present']) ],
  { after: 2, q: 'Look at the clouds! It ___ rain.', o: ['will', 'is going to', 'rains', 'rained'], a: 1, why: 'Evidencia.' }),
R('i3-t5-compare', 5, 'Compare', 'Bigger, better, the best', [
  { t: 'title', kick: 'TEMA 5', text: 'Comparisons', sub: 'And quantifiers', d: 6, say: 'Tema cinco. Comparativos, superlativos y cuantificadores.' },
  { t: 'table', head: 'Forms', rows: [['cheap', 'cheaper, the cheapest'], ['modern', 'more, the most'], ['good', 'better, the best', 'c4']], d: 10 },
  { t: 'text', head: 'many / much', body: 'many tourists, much water, a lot of both.', d: 8, try: 1, tryq: 'How ___ money?' },
  E(['than tras el comparativo', 'as … as', 'too / enough']) ],
  { after: 3, q: 'How ___ money?', o: ['many', 'much', 'few', 'a few'], a: 1, why: 'Incontable.' }),
R('i3-t6-modals', 6, 'Modals', 'Must, should, might', [
  { t: 'title', kick: 'TEMA 6', text: 'Modal verbs', sub: 'Rules, advice, possibility', d: 6, say: 'Tema seis. Los verbos modales.' },
  { t: 'table', head: 'Meaning', rows: [['mustn’t', 'prohibido'], ['don’t have to', 'no hace falta'], ['should', 'consejo'], ['might', 'quizá', 'c4']], d: 10, try: 1, tryq: 'It’s free: you ___ pay.' },
  { t: 'text', head: 'Deduction', body: 'must be (seguro), might be (posible), can’t be (imposible).', d: 8 },
  E(['Sin -s, sin to', 'have to: norma externa', 'should: consejo']) ],
  { after: 2, q: 'It’s free: you ___ pay.', o: ['mustn’t', 'don’t have to', 'can’t', 'should'], a: 1, why: 'No es necesario.' }),
R('i3-t7-conditionals', 7, 'Conditionals', 'If I were you…', [
  { t: 'title', kick: 'TEMA 7', text: 'Conditionals', sub: 'Real and imaginary', d: 6, say: 'Tema siete. Las oraciones condicionales.' },
  { t: 'table', head: 'Types', rows: [['First', 'If it rains, I’ll…'], ['Second', 'If I won, I’d…'], ['Third', 'If I had known, I’d have…', 'c4']], d: 11, try: 1, tryq: 'If I ___ a million, I’d travel.' },
  { t: 'text', head: 'unless', body: 'Unless you hurry = If you don’t hurry.', d: 7 },
  E(['No will tras if', 'were para todos', 'Coma si if va delante']) ],
  { after: 2, q: 'If I ___ a million, I’d travel.', o: ['have', 'had', 'will have', 'would have'], a: 1, why: 'Second conditional.' }),
R('i3-t8-passive', 8, 'Passive', 'It was built in 1890', [
  { t: 'title', kick: 'TEMA 8', text: 'The passive', sub: 'Focus on the action', d: 6, say: 'Tema ocho. La voz pasiva.' },
  { t: 'formula', label: 'Form', f: 'be + past participle', note: 'English is spoken here.', d: 9, try: 1, tryq: 'The bridge ___ (build) in 1890.' },
  { t: 'text', head: 'by', body: 'Solo si el agente importa: written by Cervantes.', d: 8 },
  E(['Mismo tiempo que la activa', 'No olvides be', 'have something done']) ],
  { after: 2, q: 'The bridge ___ in 1890.', o: ['built', 'was built', 'has built', 'is building'], a: 1, why: 'Pasado pasivo.' }),
R('i3-t9-relatives', 9, 'Relatives', 'The town where I was born', [
  { t: 'title', kick: 'TEMA 9', text: 'Relative clauses', sub: 'who, which, whose, where', d: 6, say: 'Tema nueve. Las oraciones de relativo.' },
  { t: 'table', head: 'Pronouns', rows: [['who', 'personas'], ['which', 'cosas'], ['whose', 'posesión'], ['where', 'lugares', 'c4']], d: 10, try: 1, tryq: 'That’s the man ___ car was stolen.' },
  { t: 'text', head: 'Commas', body: 'Con comas: información extra y nunca that.', d: 8 },
  E(['that solo sin comas', 'Omite si es objeto', 'Define con who / which']) ],
  { after: 2, q: 'That’s the man ___ car was stolen.', o: ['who', 'whose', 'which', 'where'], a: 1, why: 'Posesión.' }),
R('i3-t10-reported', 10, 'Reported', 'She said that…', [
  { t: 'title', kick: 'TEMA 10', text: 'Reported speech', sub: 'One step back', d: 6, say: 'Tema diez. El estilo indirecto.' },
  { t: 'table', head: 'Changes', rows: [['am', 'was'], ['will', 'would'], ['can', 'could'], ['tomorrow', 'the next day', 'c4']], d: 10, try: 1, tryq: '«Where do you live?» → She asked me where I ___.' },
  { t: 'text', head: 'say / tell', body: 'She said that… / She told me that…', d: 7 },
  E(['Sin inversión en preguntas', 'ask if', 'tell someone to']) ],
  { after: 2, q: 'She asked me where I ___.', o: ['live', 'lived', 'do live', 'did live'], a: 1, why: 'Retrocede y sin inversión.' }),
R('i3-t11-vocabulary', 11, 'Vocabulary', 'Build your words', [
  { t: 'title', kick: 'TEMA 11', text: 'Vocabulary', sub: 'Affixes and phrasal verbs', d: 6, say: 'Tema once. Formación de palabras y phrasal verbs.' },
  { t: 'table', head: 'Affixes', rows: [['care', 'careful, careless'], ['happy', 'unhappy, happiness'], ['quick', 'quickly', 'c4']], d: 10 },
  { t: 'text', head: '-ing or to', body: 'enjoy swimming · decide to join · good at drawing.', d: 8, try: 1, tryq: 'I enjoy ___ (read).' },
  E(['Familias de palabras', 'Phrasal verbs en frases', 'Ojo a los falsos amigos']) ],
  { after: 2, q: 'I enjoy ___.', o: ['to read', 'reading', 'read', 'reads'], a: 1, why: 'enjoy + -ing.' }),
R('i3-t12-writing', 12, 'Writing', 'Plan, write, check', [
  { t: 'title', kick: 'TEMA 12', text: 'Reading and writing', sub: 'Emails, stories, essays', d: 6, say: 'Tema doce. Comprensión y expresión escrita.' },
  { t: 'table', head: 'Registers', rows: [['Informal', 'Hi Sam, … Love,'], ['Formal', 'Dear Sir or Madam, … Yours faithfully,', 'c4']], d: 10, try: 1, tryq: '¿Qué despedida es formal?' },
  { t: 'text', head: 'Opinion essay', body: 'Intro + opinion, reasons, other view, conclusion.', d: 9 },
  E(['Skim, then scan', '4 linkers o más', 'Cuenta palabras']) ],
  { after: 2, q: 'Formal closing:', o: ['Love,', 'Yours faithfully,', 'See ya!', 'Bye!'], a: 1, why: 'Registro formal.' })
];
})();
