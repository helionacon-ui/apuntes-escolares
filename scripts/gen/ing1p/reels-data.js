/* Reels de Inglés (1.º de Primaria). Un reel por tema, de un minuto más o menos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('i1p-t1-hello', 1, 'Hello', 'Greetings', [
  { t: 'title', kick: 'TEMA 1', text: 'Hello!', sub: 'What’s your name?', d: 6, say: 'Unit one. Hello! What is your name?' },
  { t: 'table', head: 'Greetings', rows: [['Hello!', 'hola'], ['Goodbye!', 'adiós', 'c2'], ['Good morning!', 'buenos días', 'c4']], d: 10 },
  { t: 'text', head: 'I’m…', body: 'What’s your name? — I’m Ana.', d: 9, try: 1, tryq: 'How old are you?' },
  E(['Hello', 'Name', 'Age']) ],
  { after: 2, q: 'How are you? —', o: ['I’m fine, thank you.', 'I’m Ana.', 'I’m seven.', 'Goodbye.'], a: 0, why: 'Fine = bien.' }),
R('i1p-t2-numbers', 2, 'Numbers', '1 to 20', [
  { t: 'title', kick: 'TEMA 2', text: 'Numbers', sub: 'one to twenty', d: 6, say: 'Unit two. Numbers. One, two, three, four, five.' },
  { t: 'table', head: 'Numbers', rows: [['1 2 3', 'one two three'], ['10', 'ten', 'c2'], ['20', 'twenty', 'c4']], d: 10 },
  { t: 'text', head: '-teen', body: 'thirteen, fourteen, fifteen…', d: 9, try: 1, tryq: 'How do you say eight?' },
  E(['Count', '-teen', 'How many?']) ],
  { after: 2, q: '«Twelve» es…', o: ['12', '20', '2', '11'], a: 0, why: 'Twelve = 12.' }),
R('i1p-t3-colours', 3, 'Colours', 'Rainbow', [
  { t: 'title', kick: 'TEMA 3', text: 'Colours', sub: 'red, blue, yellow', d: 6, say: 'Unit three. Colours. Red, blue, yellow, green.' },
  { t: 'table', head: 'Colours', rows: [['red', 'rojo'], ['blue', 'azul', 'c2'], ['green', 'verde', 'c4']], d: 10 },
  { t: 'text', head: 'Order', body: 'a red ball = una pelota roja', d: 9, try: 1, tryq: 'What colour is the sea?' },
  E(['Colours', 'What colour?', 'a red ball']) ],
  { after: 2, q: '«Yellow» es…', o: ['amarillo', 'azul', 'rojo', 'verde'], a: 0, why: 'Como el sol.' }),
R('i1p-t4-classroom', 4, 'Classroom', 'School things', [
  { t: 'title', kick: 'TEMA 4', text: 'My classroom', sub: 'school things', d: 6, say: 'Unit four. My classroom.' },
  { t: 'table', head: 'Things', rows: [['pencil', 'lápiz'], ['rubber', 'goma', 'c2'], ['book', 'libro', 'c4']], d: 10 },
  { t: 'text', head: 'Listen!', body: 'Sit down! Stand up! Look!', d: 9, try: 1, tryq: 'What’s this? A pencil?' },
  E(['Things', 'It’s a…', 'Orders']) ],
  { after: 2, q: '«Ruler» es…', o: ['regla', 'goma', 'lápiz', 'libro'], a: 0, why: 'Para medir.' }),
R('i1p-t5-family', 5, 'Family', 'This is my…', [
  { t: 'title', kick: 'TEMA 5', text: 'My family', sub: 'mum, dad…', d: 6, say: 'Unit five. My family.' },
  { t: 'table', head: 'Family', rows: [['mum', 'mamá'], ['dad', 'papá', 'c2'], ['grandma', 'abuela', 'c4']], d: 10 },
  { t: 'text', head: 'This is my…', body: 'This is my brother.', d: 9, try: 1, tryq: 'How do you say hermana?' },
  E(['Family', 'This is my…', 'Love']) ],
  { after: 2, q: '«Grandpa» es…', o: ['abuelo', 'abuela', 'papá', 'hermano'], a: 0, why: 'Grand + pa.' }),
R('i1p-t6-body', 6, 'Body', 'Touch your nose', [
  { t: 'title', kick: 'TEMA 6', text: 'My body', sub: 'head and face', d: 6, say: 'Unit six. My body. Touch your nose!' },
  { t: 'table', head: 'Face', rows: [['eyes', 'ojos'], ['ears', 'orejas', 'c2'], ['mouth', 'boca', 'c4']], d: 10 },
  { t: 'text', head: 'Body', body: 'head, arms, legs, hands, feet', d: 9, try: 1, tryq: 'Touch your head!' },
  E(['Body', 'Face', 'I’ve got']) ],
  { after: 2, q: '«Leg» es…', o: ['pierna', 'brazo', 'mano', 'cabeza'], a: 0, why: 'Para andar.' }),
R('i1p-t7-animals', 7, 'Animals', 'Pets and farm', [
  { t: 'title', kick: 'TEMA 7', text: 'Animals', sub: 'pets, farm, sea', d: 6, say: 'Unit seven. Animals.' },
  { t: 'table', head: 'Animals', rows: [['dog', 'perro'], ['cow', 'vaca', 'c2'], ['dolphin', 'delfín', 'c4']], d: 10 },
  { t: 'text', head: 'Big or small', body: 'It’s a big horse.', d: 9, try: 1, tryq: 'What animal says moo?' },
  E(['Pets', 'Farm', 'Sea']) ],
  { after: 2, q: '«Cat» es…', o: ['gato', 'perro', 'pez', 'pájaro'], a: 0, why: 'Miau.' }),
R('i1p-t8-food', 8, 'Food', 'I like', [
  { t: 'title', kick: 'TEMA 8', text: 'Food', sub: 'I like it!', d: 6, say: 'Unit eight. Food I like.' },
  { t: 'table', head: 'Food', rows: [['apple', 'manzana'], ['banana', 'plátano', 'c2'], ['milk', 'leche', 'c4']], d: 10 },
  { t: 'text', head: 'Likes', body: 'I like apples. I don’t like milk.', d: 9, try: 1, tryq: 'Do you like pizza?' },
  E(['Fruit', 'I like', 'Healthy']) ],
  { after: 2, q: '«I don’t like» es…', o: ['no me gusta', 'me gusta', 'tengo', 'quiero'], a: 0, why: 'Negativa.' }),
R('i1p-t9-toys', 9, 'Toys', 'Let’s play', [
  { t: 'title', kick: 'TEMA 9', text: 'Toys', sub: 'let’s play!', d: 6, say: 'Unit nine. Toys.' },
  { t: 'table', head: 'Toys', rows: [['ball', 'pelota'], ['kite', 'cometa', 'c2'], ['teddy bear', 'osito', 'c4']], d: 10 },
  { t: 'text', head: 'I’ve got', body: 'I’ve got a red ball.', d: 9, try: 1, tryq: 'What’s your favourite toy?' },
  E(['Toys', 'I’ve got', 'Let’s play']) ],
  { after: 2, q: '«Doll» es…', o: ['muñeca', 'pelota', 'coche', 'tren'], a: 0, why: 'Juguete.' }),
R('i1p-t10-weather', 10, 'Weather', 'Sunny or rainy', [
  { t: 'title', kick: 'TEMA 10', text: 'Weather', sub: 'and clothes', d: 6, say: 'Unit ten. Clothes and weather.' },
  { t: 'table', head: 'Weather', rows: [['sunny', 'sol'], ['rainy', 'lluvia', 'c2'], ['cold', 'frío', 'c4']], d: 10 },
  { t: 'text', head: 'Clothes', body: 'I’m wearing a coat.', d: 9, try: 1, tryq: 'What’s the weather like today?' },
  E(['Weather', 'Clothes', 'I’m wearing']) ],
  { after: 2, q: 'It’s hot. I wear…', o: ['shorts', 'a coat', 'a scarf', 'gloves'], a: 0, why: 'Ropa fresca.' }),
R('i1p-t11-house', 11, 'House', 'Rooms', [
  { t: 'title', kick: 'TEMA 11', text: 'My house', sub: 'rooms', d: 6, say: 'Unit eleven. My house.' },
  { t: 'table', head: 'Rooms', rows: [['bedroom', 'dormitorio'], ['kitchen', 'cocina', 'c2'], ['bathroom', 'baño', 'c4']], d: 10 },
  { t: 'text', head: 'Where’s…?', body: 'Where’s mum? — In the kitchen.', d: 9, try: 1, tryq: 'Where do you sleep?' },
  E(['Rooms', 'Furniture', 'Where?']) ],
  { after: 2, q: '«Kitchen» es…', o: ['cocina', 'baño', 'salón', 'jardín'], a: 0, why: 'Se cocina.' }),
R('i1p-t12-days', 12, 'Days', 'Week and seasons', [
  { t: 'title', kick: 'TEMA 12', text: 'Days', sub: 'and seasons', d: 6, say: 'Unit twelve. Days, seasons and festivals.' },
  { t: 'table', head: 'Seasons', rows: [['spring', 'primavera'], ['summer', 'verano', 'c2'], ['winter', 'invierno', 'c4']], d: 10 },
  { t: 'text', head: 'Weekend', body: 'Saturday and Sunday.', d: 9, try: 1, tryq: 'What day is after Monday?' },
  E(['Days', 'Seasons', 'Festivals']) ],
  { after: 2, q: '«Sunday» es…', o: ['domingo', 'lunes', 'sábado', 'viernes'], a: 0, why: 'Weekend.' })
];
})();
