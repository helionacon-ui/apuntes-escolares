/* Reels de Inglés (4.º de Primaria). Un reel por tema, de un minuto más o menos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('i4p-t1-hello', 1, 'Hello', 'Me and my family', [
  { t: 'title', kick: 'UNIT 1', text: 'Hello!', sub: 'be and have got', d: 6, say: 'Tema uno. Preséntate en inglés.' },
  { t: 'table', head: 'Be', rows: [['I', 'am'], ['you, we, they', 'are', 'c2'], ['he, she, it', 'is', 'c4']], d: 10 },
  { t: 'text', head: 'Ojo', body: 'Tengo 9 años: I’m nine.', d: 9, try: 1, tryq: '¿Cómo dices «ella tiene un perro»?' },
  E(['Presentarse', 'Be y have got', 'His y her']) ],
  { after: 2, q: 'She ___ got a brother.', o: ['has', 'have', 'is', 'are'], a: 0, why: 'she → has got.' }),
R('i4p-t2-numbers', 2, 'Numbers', 'Count to 100', [
  { t: 'title', kick: 'UNIT 2', text: 'Numbers', sub: 'and colours', d: 6, say: 'Tema dos. Números y colores.' },
  { t: 'table', head: '-teen / -ty', rows: [['13', 'thirteen'], ['30', 'thirty', 'c2'], ['45', 'forty-five', 'c4']], d: 10 },
  { t: 'text', head: 'Colours', body: 'El color va delante: a red car.', d: 9, try: 1, tryq: '¿Cómo se escribe 40?' },
  E(['-teen y -ty', 'Color delante', 'How many?']) ],
  { after: 2, q: '40 is…', o: ['forty', 'fourteen', 'fourty', 'four'], a: 0, why: 'Sin u: forty.' }),
R('i4p-t3-classroom', 3, 'Classroom', 'Where is it?', [
  { t: 'title', kick: 'UNIT 3', text: 'My classroom', sub: 'in, on, under', d: 6, say: 'Tema tres. Mi clase.' },
  { t: 'table', head: 'Where?', rows: [['in', 'dentro'], ['on', 'encima', 'c2'], ['under', 'debajo', 'c4'], ['next to', 'al lado', 'c5']], d: 10 },
  { t: 'text', head: 'Classroom', body: 'Open your books. Sit down, please.', d: 9, try: 1, tryq: '¿Cómo pides una goma con educación?' },
  E(['School things', 'Prepositions', 'Please!']) ],
  { after: 2, q: 'The book is ___ the desk. (encima)', o: ['on', 'in', 'under', 'behind'], a: 0, why: 'Encima: on.' }),
R('i4p-t4-body', 4, 'Body', 'Head and shoulders', [
  { t: 'title', kick: 'UNIT 4', text: 'My body', sub: 'and my face', d: 6, say: 'Tema cuatro. El cuerpo y la cara.' },
  { t: 'table', head: 'Body', rows: [['head', 'cabeza'], ['eyes', 'ojos', 'c2'], ['hands', 'manos', 'c4'], ['feet', 'pies', 'c5']], d: 10 },
  { t: 'text', head: 'Describe', body: 'She’s got long hair and brown eyes.', d: 9, try: 1, tryq: '¿Cuál es el plural de foot?' },
  E(['Parts of the body', 'Have got', 'Foot, feet']) ],
  { after: 2, q: 'A spider ___ got eight legs.', o: ['has', 'have', 'is', 'are'], a: 0, why: 'It → has got.' }),
R('i4p-t5-routine', 5, 'My day', 'Get up!', [
  { t: 'title', kick: 'UNIT 5', text: 'My day', sub: 'routines and time', d: 6, say: 'Tema cinco. Mi día.' },
  { t: 'table', head: 'Routine', rows: [['7:00', 'I get up'], ['7:30', 'I have breakfast', 'c2'], ['9:00', 'I go to school', 'c4']], d: 10 },
  { t: 'text', head: 'He / she + s', body: 'He gets up. She watches TV.', d: 9, try: 1, tryq: '¿Cómo se dice 8:30?' },
  E(['Present simple', 'He, she: -s', 'Days of the week']) ],
  { after: 2, q: 'She ___ up at 8.', o: ['gets', 'get', 'getting', 'is get'], a: 0, why: 'She → -s.' }),
R('i4p-t6-food', 6, 'Food', 'Yummy!', [
  { t: 'title', kick: 'UNIT 6', text: 'Food I like', sub: 'like and don’t like', d: 6, say: 'Tema seis. La comida que me gusta.' },
  { t: 'table', head: 'Likes', rows: [['I love', 'oranges'], ['I like', 'rice', 'c2'], ['I don’t like', 'peppers', 'c4']], d: 10 },
  { t: 'text', head: 'Please', body: 'Can I have some water, please?', d: 9, try: 1, tryq: '¿Se dice a apple o an apple?' },
  E(['Food words', 'Do you like…?', 'a / an']) ],
  { after: 2, q: 'My friend ___ like milk.', o: ['doesn’t', 'don’t', 'isn’t', 'not'], a: 0, why: 'He/she → doesn’t.' }),
R('i4p-t7-house', 7, 'House', 'Home sweet home', [
  { t: 'title', kick: 'UNIT 7', text: 'My house', sub: 'there is, there are', d: 6, say: 'Tema siete. Mi casa.' },
  { t: 'table', head: 'Rooms', rows: [['bedroom', 'dormitorio'], ['kitchen', 'cocina', 'c2'], ['bathroom', 'baño', 'c4'], ['living room', 'salón', 'c5']], d: 10 },
  { t: 'text', head: 'There is / are', body: 'There’s a bed. There are two chairs.', d: 9, try: 1, tryq: '¿Cómo preguntas si hay jardín?' },
  E(['Rooms', 'Furniture', 'Is there…?']) ],
  { after: 2, q: 'There ___ two beds.', o: ['are', 'is', 'am', 'be'], a: 0, why: 'Plural: there are.' }),
R('i4p-t8-animals', 8, 'Animals', 'Can a dolphin walk?', [
  { t: 'title', kick: 'UNIT 8', text: 'Animals', sub: 'can and can’t', d: 6, say: 'Tema ocho. Los animales.' },
  { t: 'table', head: 'Can', rows: [['A bird', 'can fly'], ['A fish', 'can swim', 'c2'], ['A snake', 'can’t walk', 'c4']], d: 10 },
  { t: 'text', head: 'Mar Menor', body: 'The seahorse lives in the Mar Menor.', d: 9, try: 1, tryq: '¿Can you swim?' },
  E(['Farm, wild, sea', 'Can + verbo', 'Yes, it can']) ],
  { after: 2, q: 'She can ___.', o: ['run', 'runs', 'to run', 'running'], a: 0, why: 'Tras can, verbo sin -s ni to.' }),
R('i4p-t9-weather', 9, 'Weather', 'It’s sunny!', [
  { t: 'title', kick: 'UNIT 9', text: 'Clothes', sub: 'and weather', d: 6, say: 'Tema nueve. La ropa y el tiempo.' },
  { t: 'table', head: 'Weather', rows: [['It’s sunny', 'hace sol'], ['It’s rainy', 'llueve', 'c2'], ['It’s cold', 'hace frío', 'c4']], d: 10 },
  { t: 'text', head: 'Now', body: 'I’m wearing a jumper.', d: 9, try: 1, tryq: '¿Qué ropa llevas hoy?' },
  E(['Weather', 'Clothes', 'am / is / are + -ing']) ],
  { after: 2, q: 'She ___ wearing a dress.', o: ['is', 'are', 'am', 'has'], a: 0, why: 'She → is.' }),
R('i4p-t10-sports', 10, 'Sports', 'Play, go, do', [
  { t: 'title', kick: 'UNIT 10', text: 'Sports', sub: 'and free time', d: 6, say: 'Tema diez. Deportes y tiempo libre.' },
  { t: 'table', head: 'Sports', rows: [['play', 'football'], ['go', 'swimming', 'c2'], ['do', 'karate', 'c4']], d: 10 },
  { t: 'text', head: 'How often?', body: 'I always play football on Saturday.', d: 9, try: 1, tryq: '¿Dónde va «never» en la frase?' },
  E(['Play, go, do', 'Always… never', 'I love dancing']) ],
  { after: 2, q: 'I ___ swimming on Sunday.', o: ['go', 'play', 'do', 'make'], a: 0, why: 'Deportes en -ing: go.' }),
R('i4p-t11-town', 11, 'Town', 'Excuse me!', [
  { t: 'title', kick: 'UNIT 11', text: 'My town', sub: 'places and directions', d: 6, say: 'Tema once. Mi ciudad.' },
  { t: 'table', head: 'Places', rows: [['bakery', 'panadería'], ['library', 'biblioteca', 'c2'], ['park', 'parque', 'c4']], d: 10 },
  { t: 'text', head: 'Directions', body: 'Go straight on and turn left.', d: 9, try: 1, tryq: '¿Library es librería o biblioteca?' },
  E(['Places', 'next to, opposite', 'Turn left / right']) ],
  { after: 2, q: '«Gira a la derecha» is…', o: ['Turn right', 'Turn left', 'Go straight on', 'Stop'], a: 0, why: 'Right = derecha.' }),
R('i4p-t12-festivals', 12, 'Festivals', 'Happy birthday!', [
  { t: 'title', kick: 'UNIT 12', text: 'Months', sub: 'seasons and festivals', d: 6, say: 'Tema doce. Meses, estaciones y fiestas.' },
  { t: 'table', head: 'Seasons', rows: [['spring', 'primavera'], ['summer', 'verano', 'c2'], ['autumn', 'otoño', 'c4'], ['winter', 'invierno', 'c5']], d: 10 },
  { t: 'text', head: 'Festivals', body: 'Halloween, Christmas, Easter.', d: 9, try: 1, tryq: '¿En qué mes es tu cumpleaños?' },
  E(['Twelve months', 'in + month', 'Our festivals too']) ],
  { after: 2, q: 'My birthday is ___ June.', o: ['in', 'on', 'at', 'of'], a: 0, why: 'Meses: in.' })
];
})();
