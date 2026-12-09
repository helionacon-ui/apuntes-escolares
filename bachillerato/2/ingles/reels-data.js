/* Reels de Lengua Extranjera II: Inglés. Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
window.REELS = [
R('i-t1-reading', 1, 'Reading', 'True or false? Prove it', [
  { t: 'title', kick: 'TEMA 1', text: 'Reading comprehension', sub: 'Verdadero o falso, con prueba', d: 6, say: 'Tema uno. Cómo leer el texto de la PAU sin perder puntos.' },
  { t: 'steps', head: 'El método', items: ['Skim: lectura rápida', 'Lee las preguntas', 'Scan: busca sinónimos', 'Justifica con una cita corta'], d: 13, try: 3, tryq: '¿Qué copias para justificar?' },
  { t: 'table', head: 'Palabras trampa', rows: [['few', 'casi ninguno'], ['a few', 'algunos'], ['rarely', 'casi nunca'], ['no longer', 'ya no', 'c4']], d: 11 },
  { t: 'text', head: 'Solo cuenta el texto', body: 'Una opción puede ser verdad en la vida real y falsa según el texto. Responde siempre «according to the text».', d: 10 },
  { t: 'end', items: ['Sinónimos, no palabras iguales', 'Cita corta y exacta', 'Cuidado con only, still, never'], d: 7 } ],
  { after: 2, q: '«Few people came» significa…', o: ['casi nadie vino', 'vinieron algunos', 'vino mucha gente', 'no vino nadie'], a: 0, why: 'Few sin artículo es negativo.' }),
R('i-t2-paraphrase', 2, 'Paraphrase', 'In your own words', [
  { t: 'title', kick: 'TEMA 2', text: 'Paraphrasing', sub: 'La misma idea, otras palabras', d: 6, say: 'Tema dos. Decir lo mismo que el texto sin copiarlo.' },
  { t: 'table', head: 'Técnicas', rows: [['Sinónimo', 'increase → rise'], ['Categoría', 'decided → decision'], ['Pasiva', 'people use it → it is used'], ['Negar lo contrario', 'expensive → not cheap', 'c4']], d: 13 },
  { t: 'formula', label: 'La regla de las tres palabras', f: '3 palabras seguidas iguales = copia', note: 'Los nombres propios y términos técnicos sí se pueden mantener.', d: 10 },
  { t: 'steps', head: 'Cierra y escribe', items: ['Localiza la idea', 'Explícatela en español', 'Tapa el texto', 'Escríbela en inglés: 10–15 palabras'], d: 12, try: 2, tryq: '¿Qué haces antes de escribir?' },
  { t: 'end', items: ['Combina dos técnicas', 'Encaja con el comienzo dado', 'Sencillo y exacto'], d: 7 } ],
  { after: 2, q: '¿Cuántas palabras seguidas copiadas ya cuentan como copia?', o: ['tres', 'una', 'diez', 'ninguna'], a: 0, why: 'Es la referencia habitual.' }),
R('i-t3-vocabulary', 3, 'Vocabulary', 'Build the word', [
  { t: 'title', kick: 'TEMA 3', text: 'Vocabulary', sub: 'Definiciones y formación de palabras', d: 6, say: 'Tema tres. Encontrar la palabra exacta y fabricar palabras nuevas.' },
  { t: 'table', head: 'El sufijo dice la categoría', rows: [['-tion, -ment, -ness', 'sustantivo'], ['-ful, -less, -ous', 'adjetivo'], ['-ise, -en', 'verbo'], ['-ly', 'adverbio', 'c4']], d: 13 },
  { t: 'text', head: 'Una familia', body: 'employ, employer, employee, employment, unemployed. Aprende las palabras en familia y entenderás las nuevas.', d: 10 },
  { t: 'steps', head: 'Pregunta de definiciones', items: ['Mira la categoría', 'Ve al párrafo indicado', 'Sustituye en la frase', 'Copia la forma exacta'], d: 12, try: 1, tryq: '¿Qué miras primero?' },
  { t: 'end', items: ['to… = verbo', 'a person who… = sustantivo', 'Ojo con los falsos amigos'], d: 7 } ],
  { after: 1, q: '«careless» es…', o: ['adjetivo', 'sustantivo', 'verbo', 'adverbio'], a: 0, why: '-less forma adjetivos.' }),
R('i-t4-tenses', 4, 'Tenses', 'When did it happen?', [
  { t: 'title', kick: 'TEMA 4', text: 'Verb tenses', sub: 'Momento y aspecto', d: 6, say: 'Tema cuatro. Elegir el tiempo verbal mirando las expresiones de tiempo.' },
  { t: 'table', head: 'Pistas de tiempo', rows: [['ago, yesterday, in 2015', 'past simple'], ['since, for, yet, already', 'present perfect'], ['by the time (pasado)', 'past perfect'], ['by June (futuro)', 'future perfect', 'c4']], d: 13 },
  { t: 'text', head: 'Present perfect', body: 'Une pasado y presente: I have lived in Murcia since 2019. Sigo viviendo aquí.', d: 10 },
  { t: 'steps', head: 'El futuro', items: ['will: predicción, decisión', 'going to: plan o evidencia', 'present continuous: cita fijada', 'future perfect: antes de un momento'], d: 13, try: 1, tryq: '¿Qué usas para un plan ya decidido?' },
  { t: 'end', items: ['Subraya los marcadores', 'Verbos de estado sin -ing', 'since + inicio, for + duración'], d: 7 } ],
  { after: 1, q: '«I ___ here since 2020.»', o: ['have lived', 'lived', 'live', 'am living'], a: 0, why: 'since + situación que sigue.' }),
R('i-t5-conditionals', 5, 'Conditionals', 'If…', [
  { t: 'title', kick: 'TEMA 5', text: 'Conditionals', sub: 'Lo real y lo imaginario', d: 6, say: 'Tema cinco. Las condicionales y los deseos.' },
  { t: 'table', head: 'Los tipos', rows: [['First', 'If + present, will'], ['Second', 'If + past, would'], ['Third', 'If + past perfect, would have'], ['Mixed', 'If + past perfect, would', 'c4']], d: 14 },
  { t: 'formula', label: 'La regla de oro', f: 'Nunca will ni would después de if', note: 'If I would have… es un error clásico.', d: 9 },
  { t: 'steps', head: 'Transformar', items: ['I didn’t study, so I failed.', 'Afirmativo ↔ negativo', 'If I had studied,', 'I wouldn’t have failed.'], d: 12, try: 2, tryq: '¿Cómo cambian las partes?' },
  { t: 'end', items: ['Un tiempo atrás = menos real', 'Unless = if not', 'I wish + past / past perfect'], d: 7 } ],
  { after: 1, q: '«If I ___ rich, I would travel.»', o: ['were', 'am', 'would be', 'will be'], a: 0, why: 'Segundo condicional.' }),
R('i-t6-passive', 6, 'Passive', 'It was built…', [
  { t: 'title', kick: 'TEMA 6', text: 'The passive', sub: 'Lo importante es la acción', d: 6, say: 'Tema seis. La voz pasiva y la causativa.' },
  { t: 'formula', label: 'Pasiva', f: 'be (en el tiempo) + participio', note: 'They have found it → It has been found.', d: 10 },
  { t: 'table', head: 'Ejemplos', rows: [['is built', 'presente'], ['was built', 'pasado'], ['has been built', 'present perfect'], ['will be built', 'futuro', 'c4']], d: 12 },
  { t: 'text', head: 'Causativa', body: 'I had my hair cut: me lo cortaron. Have + objeto + participio cuando lo hace otra persona.', d: 10 },
  { t: 'end', items: ['Mismo tiempo en be', 'Sin by people ni by them', 'He is said to be…'], d: 7 } ],
  { after: 1, q: '«They will open it» →', o: ['It will be opened', 'It will opened', 'It is opened', 'It will open'], a: 0, why: 'will + be + participio.' }),
R('i-t7-reported', 7, 'Reported speech', 'She said that…', [
  { t: 'title', kick: 'TEMA 7', text: 'Reported speech', sub: 'Contar lo que otro dijo', d: 6, say: 'Tema siete. El estilo indirecto.' },
  { t: 'table', head: 'Un paso atrás', rows: [['am / is', 'was'], ['will', 'would'], ['has done', 'had done'], ['can', 'could', 'c4']], d: 12 },
  { t: 'steps', head: 'Preguntas', items: ['«Where do you live?»', 'Sin do, orden afirmativo', 'Pronombre y tiempo', 'He asked me where I lived.'], d: 12, try: 1, tryq: '¿Qué pasa con do?' },
  { t: 'text', head: 'Verbos introductores', body: 'suggest + -ing · advise someone to · deny + -ing · promise to. Nunca suggest to.', d: 11 },
  { t: 'end', items: ['say / tell somebody', 'tomorrow → the next day', 'Órdenes: told us not to…'], d: 7 } ],
  { after: 2, q: '«Where are you?» he asked. →', o: ['He asked where I was.', 'He asked where was I.', 'He asked where I am?', 'He said where I was.'], a: 0, why: 'Orden afirmativo y retroceso.' }),
R('i-t8-relatives', 8, 'Relatives', 'The city where…', [
  { t: 'title', kick: 'TEMA 8', text: 'Relative clauses', sub: 'Unir frases con elegancia', d: 6, say: 'Tema ocho. Oraciones de relativo.' },
  { t: 'table', head: 'Elige bien', rows: [['who', 'personas'], ['which', 'cosas'], ['whose', 'posesión'], ['where / when', 'lugar / tiempo', 'c4']], d: 12 },
  { t: 'text', head: 'Con o sin comas', body: 'Sin comas: la información es imprescindible. Con comas: es extra, y entonces nunca that.', d: 11 },
  { t: 'steps', head: 'Unir dos frases', items: ['Cartagena has a theatre.', 'It was found in 1988.', 'Sustituye it por which', 'Cartagena has a theatre which was found in 1988.'], d: 13, try: 2, tryq: '¿Qué palabra sustituyes?' },
  { t: 'end', items: ['Relativo objeto: se puede omitir', 'whose = cuyo', 'No repitas el pronombre'], d: 7 } ],
  { after: 1, q: '«The girl ___ bike was stolen…»', o: ['whose', 'who', 'which', 'where'], a: 0, why: 'Posesión.' }),
R('i-t9-modals', 9, 'Modals', 'Must, might, can’t', [
  { t: 'title', kick: 'TEMA 9', text: 'Modal verbs', sub: 'Obligación, consejo, certeza', d: 6, say: 'Tema nueve. Los verbos modales.' },
  { t: 'table', head: 'Obligación', rows: [['must / have to', 'obligación'], ['mustn’t', 'prohibido'], ['don’t have to', 'no hace falta'], ['should', 'consejo', 'c4']], d: 13 },
  { t: 'formula', label: 'Deducción', f: 'must > may / might > can’t', note: 'Seguro que no: can’t, nunca mustn’t.', d: 10 },
  { t: 'text', head: 'En pasado', body: 'modal + have + participio. It must have rained. You should have told me.', d: 10 },
  { t: 'end', items: ['Sin to ni -s', 'mustn’t ≠ don’t have to', 'can’t have = imposible que'], d: 7 } ],
  { after: 1, q: 'Gratis, no es necesario pagar: you ___ pay.', o: ['don’t have to', 'mustn’t', 'can’t', 'shouldn’t'], a: 0, why: 'No es necesario.' }),
R('i-t10-useofenglish', 10, 'Use of English', 'Fill the gap', [
  { t: 'title', kick: 'TEMA 10', text: 'Use of English', sub: 'El texto con huecos', d: 6, say: 'Tema diez. Conectores, gerundios y el texto con huecos.' },
  { t: 'table', head: 'Contraste', rows: [['although', '+ oración'], ['despite', '+ sustantivo o -ing'], ['however', 'entre frases, con coma'], ['whereas', 'compara contrarios', 'c4']], d: 13 },
  { t: 'formula', label: 'Siempre', f: 'preposición + -ing', note: 'interested in learning · look forward to seeing.', d: 9 },
  { t: 'steps', head: 'Cada hueco', items: ['Lee la frase entera', 'Mira antes y después', 'Descarta lo imposible', 'Elige por significado'], d: 12, try: 2, tryq: '¿Qué miras alrededor del hueco?' },
  { t: 'end', items: ['enjoy + -ing', 'decide + to', 'raise awareness'], d: 7 } ],
  { after: 1, q: '«___ the rain, we went out.»', o: ['Despite', 'Although', 'However', 'Because'], a: 0, why: '+ sustantivo.' }),
R('i-t11-essay', 11, 'Essay', 'Write an essay', [
  { t: 'title', kick: 'TEMA 11', text: 'The essay', sub: '150–175 palabras, 4 de 10 puntos', d: 6, say: 'Tema once. La redacción de opinión.' },
  { t: 'steps', head: 'Cuatro párrafos', items: ['Introducción', 'Argumento 1 + ejemplo', 'Argumento 2 o contrario', 'Conclusión con opinión'], d: 12, try: 3, tryq: '¿Dónde va tu opinión en un for and against?' },
  { t: 'table', head: 'Conectores', rows: [['moreover', 'adición'], ['however', 'contraste'], ['as a result', 'consecuencia'], ['in conclusion', 'cierre', 'c4']], d: 12 },
  { t: 'text', head: 'Registro formal', body: 'Sin contracciones, sin exclamaciones, sin kids ni gonna. It could be argued that…', d: 10 },
  { t: 'end', items: ['Esquema de 5 minutos', 'Un ejemplo por párrafo', 'Cuenta las palabras'], d: 7 } ],
  { after: 1, q: 'En un for and against, tu opinión va…', o: ['en la conclusión', 'en cada párrafo', 'en el título', 'no se da'], a: 0, why: 'Primero las dos caras.' }),
R('i-t12-formal', 12, 'Formal email', 'Dear Sir or Madam', [
  { t: 'title', kick: 'TEMA 12', text: 'Formal emails', sub: 'Solicitud, queja, información', d: 6, say: 'Tema doce. El correo formal.' },
  { t: 'table', head: 'Saludo y despedida', rows: [['Dear Sir or Madam,', 'Yours faithfully,'], ['Dear Ms Collins,', 'Yours sincerely,'], ['Hi Ana!', 'informal: no', 'c4']], d: 12 },
  { t: 'steps', head: 'Estructura', items: ['I am writing to…', 'Detalles', 'I would be grateful if…', 'I look forward to hearing from you.'], d: 13, try: 3, tryq: '¿Cómo cierras?' },
  { t: 'text', head: 'Preguntas indirectas', body: 'How much does it cost? → Could you tell me how much it costs?', d: 10 },
  { t: 'end', items: ['Cubre todos los puntos', 'Sin contracciones', 'look forward to + -ing'], d: 7 } ],
  { after: 1, q: '«Dear Sir or Madam» cierra con…', o: ['Yours faithfully', 'Yours sincerely', 'Love', 'Cheers'], a: 0, why: 'No sabes el nombre.' })
];
})();
