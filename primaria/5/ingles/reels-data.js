/* Reels de Inglés (5.º de Primaria). Un reel por tema, de un minuto más o menos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('i5p-t1-hello', 1, 'Hello', 'Me and my family', [
  { t: 'title', kick: 'UNIT 1', text: 'Hello!', sub: 'be and have got', d: 6, say: 'Tema uno. Preséntate en inglés.' },
  { t: 'table', head: 'Be', rows: [['I', 'am'], ['you, we, they', 'are', 'c2'], ['he, she, it', 'is', 'c4']], d: 10 },
  { t: 'text', head: 'Ojo', body: 'Tengo 11 años: I’m eleven.', d: 9, try: 1, tryq: '¿Cómo dices «ella tiene un perro»?' },
  E(['Presentarse', 'Be y have got', 'His y her']) ],
  { after: 2, q: 'She ___ got a brother.', o: ['has', 'have', 'is', 'are'], a: 0, why: 'she → has got.' }),
R('i5p-t2-time', 2, 'Time', 'Numbers and time', [
  { t: 'title', kick: 'UNIT 2', text: 'What time is it?', sub: 'numbers, dates, time', d: 6, say: 'Tema dos. Números, fechas y horas.' },
  { t: 'table', head: 'Time', rows: [['3:15', 'quarter past three'], ['3:30', 'half past three', 'c2'], ['3:45', 'quarter to four', 'c4']], d: 10 },
  { t: 'text', head: 'Dates', body: 'the 4th of May · on Monday · in June', d: 9, try: 1, tryq: '¿Cómo se escribe 40 en inglés?' },
  E(['-teen y -ty', 'Ordinales', 'Past y to']) ],
  { after: 2, q: 'It’s half past two =', o: ['2:30', '1:30', '2:15', '2:45'], a: 0, why: 'half past = y media.' }),
R('i5p-t3-routine', 3, 'Routine', 'My day', [
  { t: 'title', kick: 'UNIT 3', text: 'My day', sub: 'present simple', d: 6, say: 'Tema tres. Tu rutina en presente simple.' },
  { t: 'table', head: 'Third person', rows: [['play', 'plays'], ['watch', 'watches', 'c2'], ['go', 'goes', 'c4']], d: 10 },
  { t: 'text', head: 'Negative', body: 'She doesn’t like Maths.', d: 9, try: 1, tryq: '¿Cómo preguntas si alguien juega al fútbol?' },
  E(['He, she, it: -s', 'don’t / doesn’t', 'Do / Does?']) ],
  { after: 2, q: 'She ___ to school by bike.', o: ['goes', 'go', 'gos', 'going'], a: 0, why: 'go → goes.' }),
R('i5p-t4-food', 4, 'Food', 'Yummy!', [
  { t: 'title', kick: 'UNIT 4', text: 'Food', sub: 'some, any and likes', d: 6, say: 'Tema cuatro. La comida y los gustos.' },
  { t: 'table', head: 'Some / any', rows: [['There’s some', 'milk'], ['There isn’t any', 'bread', 'c4'], ['Are there any', 'eggs?', 'c2']], d: 10 },
  { t: 'text', head: 'Polite', body: 'Can I have some water, please?', d: 9, try: 1, tryq: '¿Se dice «a bread»?' },
  E(['Contables', 'Incontables', 'Please y thank you']) ],
  { after: 2, q: 'Is there ___ cheese?', o: ['any', 'some', 'a', 'an'], a: 0, why: 'Pregunta → any.' }),
R('i5p-t5-town', 5, 'Town', 'Where is it?', [
  { t: 'title', kick: 'UNIT 5', text: 'My town', sub: 'there is, there are', d: 6, say: 'Tema cinco. Tu casa y tu ciudad.' },
  { t: 'table', head: 'Prepositions', rows: [['in', 'dentro'], ['on', 'encima', 'c2'], ['under', 'debajo', 'c4'], ['next to', 'al lado', 'c5']], d: 10 },
  { t: 'text', head: 'Directions', body: 'Go straight on and turn left.', d: 9, try: 1, tryq: '¿There is o there are three parks?' },
  E(['There is / are', 'Preposiciones', 'Indicaciones']) ],
  { after: 2, q: 'There ___ three parks in my town.', o: ['are', 'is', 'has', 'be'], a: 0, why: 'Plural.' }),
R('i5p-t6-animals', 6, 'Animals', 'Can it fly?', [
  { t: 'title', kick: 'UNIT 6', text: 'Animals', sub: 'can and can’t', d: 6, say: 'Tema seis. Los animales.' },
  { t: 'table', head: 'Can', rows: [['A dolphin', 'can swim'], ['A penguin', 'can’t fly', 'c4'], ['A parrot', 'can talk', 'c2']], d: 10 },
  { t: 'text', head: 'Ojo', body: 'She can swim, no she can swims.', d: 9, try: 1, tryq: '¿Cómo se dice «alas»?' },
  E(['Animales', 'Can / can’t', 'Adjetivo delante']) ],
  { after: 2, q: 'She can ___ very well.', o: ['sing', 'sings', 'to sing', 'singing'], a: 0, why: 'Sin to y sin -s.' }),
R('i5p-t7-weather', 7, 'Weather', 'What are you wearing?', [
  { t: 'title', kick: 'UNIT 7', text: 'Clothes and weather', sub: 'present continuous', d: 6, say: 'Tema siete. La ropa y el tiempo.' },
  { t: 'table', head: 'Weather', rows: [['sunny', 'T-shirt'], ['rainy', 'raincoat', 'c2'], ['cold', 'coat and scarf', 'c4']], d: 10 },
  { t: 'text', head: 'Now', body: 'I’m wearing jeans. It’s raining.', d: 9, try: 1, tryq: '¿Cómo se escribe swim con -ing?' },
  E(['El tiempo', 'La ropa', 'be + -ing']) ],
  { after: 2, q: 'Look! The children ___ in the park.', o: ['are playing', 'play', 'is playing', 'playing'], a: 0, why: 'Ahora: are + -ing.' }),
R('i5p-t8-sports', 8, 'Sports', 'How often?', [
  { t: 'title', kick: 'UNIT 8', text: 'Free time', sub: 'play, go, do', d: 6, say: 'Tema ocho. Deportes y tiempo libre.' },
  { t: 'table', head: 'Verbs', rows: [['play', 'football'], ['go', 'swimming', 'c2'], ['do', 'karate', 'c4']], d: 10 },
  { t: 'text', head: 'Frequency', body: 'I often go sailing. She is never late.', d: 9, try: 1, tryq: '¿Dónde va «always» con el verbo be?' },
  E(['Play, go, do', 'Adverbios', 'Like + -ing']) ],
  { after: 2, q: 'I ___ basketball at school.', o: ['play', 'go', 'do', 'make'], a: 0, why: 'Deporte con pelota.' }),
R('i5p-t9-weekend', 9, 'Weekend', 'Last weekend', [
  { t: 'title', kick: 'UNIT 9', text: 'Last weekend', sub: 'was, were, -ed', d: 6, say: 'Tema nueve. El fin de semana pasado.' },
  { t: 'table', head: 'Past', rows: [['I, he, she', 'was'], ['you, we, they', 'were', 'c2'], ['play', 'played', 'c4']], d: 10 },
  { t: 'text', head: 'Did', body: 'I didn’t watch TV. Did you play?', d: 9, try: 1, tryq: '¿Cómo es el pasado de «study»?' },
  E(['Was / were', '-ed', 'Didn’t + base']) ],
  { after: 2, q: 'We ___ at the beach yesterday.', o: ['were', 'was', 'are', 'did'], a: 0, why: 'we → were.' }),
R('i5p-t10-stories', 10, 'Stories', 'Once upon a time', [
  { t: 'title', kick: 'UNIT 10', text: 'Stories', sub: 'irregular verbs', d: 6, say: 'Tema diez. Cuentos y verbos irregulares.' },
  { t: 'table', head: 'Irregular', rows: [['go', 'went'], ['see', 'saw', 'c2'], ['have', 'had', 'c4']], d: 10 },
  { t: 'text', head: 'Story', body: 'One day… Suddenly… In the end…', d: 9, try: 1, tryq: '¿Cuál es el pasado de «eat»?' },
  E(['Irregulares', 'Leer con imágenes', 'Escribir un cuento']) ],
  { after: 2, q: 'The past of «go» is…', o: ['went', 'goed', 'gone', 'goes'], a: 0, why: 'Irregular.' }),
R('i5p-t11-compare', 11, 'Compare', 'Bigger or smaller?', [
  { t: 'title', kick: 'UNIT 11', text: 'Comparing', sub: '-er, -est, more, most', d: 6, say: 'Tema once. Comparar.' },
  { t: 'table', head: 'Big', rows: [['bigger', 'than'], ['the biggest', 'of all', 'c2'], ['good', 'better, best', 'c4']], d: 10 },
  { t: 'text', head: 'Murcia', body: 'Revolcadores is the highest mountain.', d: 9, try: 1, tryq: '¿more big o bigger?' },
  E(['Comparativo', 'Superlativo', 'Irregulares']) ],
  { after: 2, q: 'A car is ___ than a bike.', o: ['faster', 'more fast', 'fastest', 'fast'], a: 0, why: 'fast → faster.' }),
R('i5p-t12-plans', 12, 'Plans', 'Summer plans', [
  { t: 'title', kick: 'UNIT 12', text: 'Plans and festivals', sub: 'be going to', d: 6, say: 'Tema doce. Planes y fiestas.' },
  { t: 'table', head: 'Going to', rows: [['I’m going to', 'swim'], ['She’s going to', 'travel', 'c2'], ['Are you going to', 'come?', 'c4']], d: 10 },
  { t: 'text', head: 'Festivals', body: 'Halloween, Bonfire Night, Christmas.', d: 9, try: 1, tryq: '¿Qué vas a hacer este verano?' },
  E(['Going to', 'Fiestas', 'Escribir un mensaje']) ],
  { after: 2, q: 'We ___ going to visit the zoo.', o: ['are', 'is', 'am', 'go'], a: 0, why: 'we → are.' })
];
})();
