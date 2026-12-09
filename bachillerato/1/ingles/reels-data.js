/* Reels de Inglés I. Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
window.REELS = [
R('i1-t1-present', 1, 'Present', 'Now, usually or since?', [
  { t: 'title', kick: 'TEMA 1', text: 'Present tenses', sub: 'Simple, continuous, perfect', d: 6, say: 'Tema uno. Los tiempos de presente.' },
  { t: 'table', head: 'Uses', rows: [['I work', 'habit'], ['I’m working', 'now'], ['I’ve worked', 'until now', 'c4']], d: 10 },
  { t: 'formula', label: 'Since / for', f: 'I’ve lived here since 2020 / for 5 years', note: 'Nunca «I live here since…».', d: 10, try: 1, tryq: '¿since o for? ___ three weeks' },
  { t: 'text', head: 'State verbs', body: 'know, want, like, believe: no suelen ir en continuous.', d: 9 },
  { t: 'end', items: ['-s en 3.ª persona', 'Yet al final', 'Since + punto'], d: 7 } ],
  { after: 2, q: '___ three weeks', o: ['for', 'since', 'ago', 'yet'], a: 0, why: 'Duración.' }),
R('i1-t2-narrative', 2, 'Narrative', 'Tell a story', [
  { t: 'title', kick: 'TEMA 2', text: 'Narrative tenses', sub: 'Past simple, continuous, perfect', d: 6, say: 'Tema dos. Contar historias en pasado.' },
  { t: 'formula', label: 'Interrupción', f: 'I was walking when it started to rain', note: 'Fondo + acción breve.', d: 10 },
  { t: 'formula', label: 'Antes', f: 'The train had left when we arrived', note: 'had + participio.', d: 10, try: 1, tryq: '¿Qué pasó primero?' },
  { t: 'text', head: 'Used to', body: 'Hábitos y estados pasados. Would solo para acciones repetidas.', d: 9 },
  { t: 'end', items: ['When + corta', 'While + larga', 'Eventually = finalmente'], d: 7 } ],
  { after: 2, q: '¿Qué pasó primero?', o: ['the train left', 'we arrived', 'a la vez', 'no se sabe'], a: 0, why: 'Past perfect = anterior.' }),
R('i1-t3-future', 3, 'Future', 'Will or going to?', [
  { t: 'title', kick: 'TEMA 3', text: 'Future forms', sub: 'Plans, predictions, decisions', d: 6, say: 'Tema tres. Hablar del futuro.' },
  { t: 'table', head: 'Choose', rows: [['decide now', 'will'], ['plan before', 'going to'], ['arranged', 'present continuous'], ['timetable', 'present simple', 'c4']], d: 11, try: 1, tryq: 'Look at the clouds! It ___ rain.' },
  { t: 'formula', label: 'Future perfect', f: 'By June I’ll have finished', note: 'By + momento futuro.', d: 9 },
  { t: 'text', head: 'When + present', body: 'I’ll call you when I arrive, no when I will arrive.', d: 9 },
  { t: 'end', items: ['Pruebas → going to', 'Promesa → will', 'Horario → present'], d: 7 } ],
  { after: 1, q: 'Look at the clouds! It ___ rain.', o: ['’s going to', 'will', 'rains', 'is raining'], a: 0, why: 'Prueba visible.' }),
R('i1-t4-vocabulary', 4, 'Vocabulary', 'Build words, avoid traps', [
  { t: 'title', kick: 'TEMA 4', text: 'Vocabulary', sub: 'Word formation and false friends', d: 6, say: 'Tema cuatro. Vocabulario.' },
  { t: 'table', head: 'Suffixes', rows: [['-tion, -ness', 'noun'], ['-ful, -less', 'adjective'], ['-ly', 'adverb', 'c4']], d: 10 },
  { t: 'table', head: 'False friends', rows: [['actually', 'en realidad'], ['sensible', 'sensato'], ['library', 'biblioteca', 'c4']], d: 10, try: 1, tryq: '¿Cómo se dice «librería»?' },
  { t: 'text', head: 'Make / do', body: 'make a mistake, make a decision; do homework, do your best.', d: 9 },
  { t: 'end', items: ['Mira la categoría del hueco', 'Aprende familias', 'Colocaciones'], d: 7 } ],
  { after: 2, q: '«Librería» es…', o: ['bookshop', 'library', 'bookcase', 'shelf'], a: 0, why: 'Library = biblioteca.' }),
R('i1-t5-compare', 5, 'Compare', 'Bigger, better, the best', [
  { t: 'title', kick: 'TEMA 5', text: 'Comparatives', sub: 'And quantifiers and articles', d: 6, say: 'Tema cinco. Comparar y cuantificar.' },
  { t: 'table', head: 'Forms', rows: [['old', 'older, the oldest'], ['easy', 'easier, the easiest'], ['expensive', 'more, the most', 'c4']], d: 10 },
  { t: 'formula', label: 'Irregular', f: 'good → better → the best', note: 'bad → worse → the worst', d: 9, try: 1, tryq: 'Comparativo de «far»' },
  { t: 'text', head: 'Few / a few', body: 'a few = algunos; few = pocos (negativo). Little/much con incontables.', d: 10 },
  { t: 'end', items: ['Than / the', 'Advice sin -s', 'People are…'], d: 7 } ],
  { after: 2, q: 'Comparativo de «far»:', o: ['further', 'farer', 'more far', 'farther than all'], a: 0, why: 'También farther.' }),
R('i1-t6-modals', 6, 'Modals', 'Must, should, might', [
  { t: 'title', kick: 'TEMA 6', text: 'Modal verbs', sub: 'Obligation, advice, deduction', d: 6, say: 'Tema seis. Los verbos modales.' },
  { t: 'table', head: 'Obligation', rows: [['must / have to', 'obligatorio'], ['mustn’t', 'prohibido'], ['don’t have to', 'no hace falta', 'c4']], d: 10, try: 1, tryq: '«Es domingo: no tengo que madrugar»' },
  { t: 'table', head: 'Deduction', rows: [['must', '100 %'], ['might', '50 %'], ['can’t', '0 %', 'c4']], d: 10 },
  { t: 'formula', label: 'Pasado', f: 'You should have told me', note: 'modal + have + participio', d: 9 },
  { t: 'end', items: ['Sin to tras modal', 'Sin -s', 'Must be = debe de'], d: 7 } ],
  { after: 1, q: 'No tengo que madrugar:', o: ['I don’t have to get up early', 'I mustn’t get up early', 'I can’t get up early', 'I shouldn’t get up early'], a: 0, why: 'No es necesario.' }),
R('i1-t7-conditionals', 7, 'Conditionals', 'If…', [
  { t: 'title', kick: 'TEMA 7', text: 'Conditionals', sub: 'Zero, first, second, third', d: 6, say: 'Tema siete. Los condicionales.' },
  { t: 'table', head: 'Types', rows: [['1st', 'If it rains, I’ll stay'], ['2nd', 'If I were rich, I’d travel'], ['3rd', 'If I’d known, I’d have helped', 'c4']], d: 11, try: 1, tryq: 'If I ___ you, I’d apologise.' },
  { t: 'text', head: 'Regla de oro', body: 'Ni will ni would en la parte con if.', d: 9 },
  { t: 'formula', label: 'Wish', f: 'I wish I had studied more', note: 'Lamento sobre el pasado.', d: 9 },
  { t: 'end', items: ['Unless = if not', 'If I were you', 'Coma si if va delante'], d: 7 } ],
  { after: 1, q: 'If I ___ you, I’d apologise.', o: ['were', 'am', 'would be', 'had'], a: 0, why: 'Consejo con second conditional.' }),
R('i1-t8-passive', 8, 'Passive', 'It was built…', [
  { t: 'title', kick: 'TEMA 8', text: 'The passive', sub: 'be + past participle', d: 6, say: 'Tema ocho. La voz pasiva.' },
  { t: 'formula', label: 'Pasiva', f: 'The theatre was built by the Romans', note: 'be en el tiempo de la activa + participio', d: 10 },
  { t: 'table', head: 'Tenses', rows: [['is made', 'present'], ['was made', 'past'], ['has been made', 'perfect'], ['will be made', 'future', 'c4']], d: 10, try: 1, tryq: 'They are building a bridge → A bridge…' },
  { t: 'formula', label: 'Causativa', f: 'I had my hair cut', note: 'Lo hace otra persona.', d: 9 },
  { t: 'end', items: ['By solo si importa', 'Participios irregulares', 'It is said that…'], d: 7 } ],
  { after: 2, q: 'They are building a bridge →', o: ['A bridge is being built', 'A bridge is built', 'A bridge was built', 'A bridge is building'], a: 0, why: 'Present continuous pasivo.' }),
R('i1-t9-relatives', 9, 'Relatives', 'Who, which, whose', [
  { t: 'title', kick: 'TEMA 9', text: 'Relative clauses', sub: 'Defining and non-defining', d: 6, say: 'Tema nueve. Las oraciones de relativo.' },
  { t: 'table', head: 'Pronouns', rows: [['who', 'people'], ['which', 'things'], ['whose', 'possession'], ['where', 'place', 'c4']], d: 10, try: 1, tryq: 'The girl ___ bike was stolen…' },
  { t: 'text', head: 'Commas', body: 'Con comas: información extra, nunca that.', d: 9 },
  { t: 'text', head: 'Omit', body: 'The film (that) we saw: se puede omitir si es objeto.', d: 9 },
  { t: 'end', items: ['No repitas el pronombre', 'Whose + noun', 'Preposición al final'], d: 7 } ],
  { after: 1, q: 'The girl ___ bike was stolen…', o: ['whose', 'who', 'which', 'that'], a: 0, why: 'Posesión.' }),
R('i1-t10-reported', 10, 'Reported', 'She said that…', [
  { t: 'title', kick: 'TEMA 10', text: 'Reported speech', sub: 'Statements, questions, orders', d: 6, say: 'Tema diez. El estilo indirecto.' },
  { t: 'table', head: 'Backshift', rows: [['am', 'was'], ['will', 'would'], ['have done', 'had done', 'c4']], d: 10 },
  { t: 'formula', label: 'Pregunta', f: 'He asked me where I lived', note: 'Sin do y sin inversión.', d: 10, try: 1, tryq: '«Are you OK?» → She asked…' },
  { t: 'formula', label: 'Orden', f: 'She told me not to shout', note: 'told + persona + (not) to', d: 9 },
  { t: 'end', items: ['Tell + persona', 'tomorrow → the next day', 'Suggest + -ing'], d: 7 } ],
  { after: 2, q: '«Are you OK?» → She asked…', o: ['if I was OK', 'was I OK', 'if am I OK', 'that I was OK'], a: 0, why: 'If + orden de afirmación.' }),
R('i1-t11-useofenglish', 11, 'Use of English', '-ing or to?', [
  { t: 'title', kick: 'TEMA 11', text: 'Use of English', sub: 'Gerunds, infinitives, linkers', d: 6, say: 'Tema once. Gerundios, infinitivos y conectores.' },
  { t: 'table', head: 'Verbs', rows: [['enjoy, avoid', '+ -ing'], ['want, decide', '+ to'], ['remember, stop', 'both', 'c4']], d: 10, try: 1, tryq: 'I’m looking forward to ___ you.' },
  { t: 'text', head: 'Contrast', body: 'Although + oración; despite + sustantivo o -ing.', d: 9 },
  { t: 'table', head: 'Phrasal verbs', rows: [['give up', 'dejar'], ['look after', 'cuidar'], ['find out', 'descubrir', 'c4']], d: 10 },
  { t: 'end', items: ['Preposición + -ing', 'No «despite of»', 'Varía conectores'], d: 7 } ],
  { after: 1, q: 'I’m looking forward to ___ you.', o: ['seeing', 'see', 'saw', 'have seen'], a: 0, why: 'To es preposición.' }),
R('i1-t12-writing', 12, 'Writing', 'Plan, write, check', [
  { t: 'title', kick: 'TEMA 12', text: 'Reading and writing', sub: 'Emails, stories, essays', d: 6, say: 'Tema doce. Leer y escribir.' },
  { t: 'steps', head: 'Reading', items: ['Skim', 'Read the questions', 'Scan', 'Justify'], d: 10 },
  { t: 'steps', head: 'Essay', items: ['Introduction + opinion', 'Argument 1', 'Argument 2', 'Conclusion'], d: 10, try: 1, tryq: '¿Cómo se cierra un correo formal sin nombre?' },
  { t: 'table', head: 'Register', rows: [['Hi Sam, / Love,', 'informal'], ['Dear Sir or Madam, / Yours faithfully,', 'formal', 'c4']], d: 10 },
  { t: 'end', items: ['Esquema primero', 'Cinco conectores', 'Revisa al final'], d: 7 } ],
  { after: 2, q: 'Correo formal sin nombre:', o: ['Yours faithfully,', 'Yours sincerely,', 'Love,', 'Cheers,'], a: 0, why: 'Con Dear Sir or Madam.' })
];
})();
