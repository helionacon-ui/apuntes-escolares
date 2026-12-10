/* Reels de Matemáticas (2.º de Primaria). Un reel por tema, de un minuto más o menos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('m2p-t1-numeros', 1, 'Números', 'Hasta 999', [
  { t: 'title', kick: 'TEMA 1', text: 'Los números', sub: 'hasta el 999', d: 6, say: 'Tema uno. Los números hasta el novecientos noventa y nueve.' },
  { t: 'table', head: '243', rows: [['2', 'centenas'],
['4', 'decenas', 'c2'],
['3', 'unidades', 'c4']], d: 10 },
  { t: 'text', head: 'Contar', body: '10 unidades = 1 decena. 10 decenas = 1 centena.', d: 9, try: 1, tryq: '¿Cuánto vale el 5 en 158?' },
  E(['Centenas', 'Decenas', 'Unidades']) ],
  { after: 2, q: '«Trescientos seis» es…', o: ['306', '36', '360', '3006'], a: 0, why: '3 centenas y 6 unidades.' }),
R('m2p-t2-comparar', 2, 'Comparar', 'Mayor y menor', [
  { t: 'title', kick: 'TEMA 2', text: 'Comparar', sub: 'mayor, menor, igual', d: 6, say: 'Tema dos. Comparar y ordenar números.' },
  { t: 'table', head: 'Signos', rows: [['>', 'mayor que'],
['<', 'menor que', 'c2'],
['=', 'igual', 'c4']], d: 10 },
  { t: 'text', head: 'Pares', body: 'Acaban en 0, 2, 4, 6 u 8.', d: 9, try: 1, tryq: '¿Es par el 35?' },
  E(['Comparar', 'Ordenar', 'Series']) ],
  { after: 2, q: '¿Qué signo va? 52 __ 25', o: ['>', '<', '=', '+'], a: 0, why: '52 es mayor.' }),
R('m2p-t3-sumar', 3, 'Suma', 'Juntar', [
  { t: 'title', kick: 'TEMA 3', text: 'La suma', sub: 'juntar y añadir', d: 6, say: 'Tema tres. La suma.' },
  { t: 'table', head: 'Amigos del 10', rows: [['1 + 9', '10'],
['3 + 7', '10', 'c2'],
['5 + 5', '10', 'c4']], d: 10 },
  { t: 'text', head: 'Llevar', body: 'Si pasa de 9, me llevo una.', d: 9, try: 1, tryq: '¿Cuánto es 30 + 50?' },
  E(['Juntar', 'Columnas', 'Llevadas']) ],
  { after: 2, q: '6 + 4 =', o: ['10', '11', '9', '2'], a: 0, why: 'Amigos del 10.' }),
R('m2p-t4-restar', 4, 'Resta', 'Quitar', [
  { t: 'title', kick: 'TEMA 4', text: 'La resta', sub: 'quitar', d: 6, say: 'Tema cuatro. La resta.' },
  { t: 'table', head: 'Partes', rows: [['9', 'minuendo'],
['− 4', 'sustraendo', 'c2'],
['5', 'diferencia', 'c4']], d: 10 },
  { t: 'text', head: 'Prueba', body: 'Diferencia + sustraendo = minuendo.', d: 9, try: 1, tryq: '¿Cuánto es 80 − 30?' },
  E(['Quitar', 'Columnas', 'Prueba']) ],
  { after: 2, q: '15 − 5 =', o: ['10', '20', '5', '15'], a: 0, why: 'Quitamos 5.' }),
R('m2p-t5-multiplicar', 5, 'Multiplicar', 'Sumar lo mismo', [
  { t: 'title', kick: 'TEMA 5', text: 'Multiplicar', sub: 'sumar lo mismo', d: 6, say: 'Tema cinco. Empezamos a multiplicar.' },
  { t: 'table', head: '3 × 2', rows: [['2 + 2 + 2', '6'],
['× 10', 'pon un 0', 'c2'],
['× 5', 'acaba en 0 o 5', 'c4']], d: 10 },
  { t: 'text', head: 'Tablas', body: 'Del 2, 3, 4, 5 y 10.', d: 9, try: 1, tryq: '¿Cuánto es 4 × 2?' },
  E(['Suma repetida', 'Signo ×', 'Tablas']) ],
  { after: 2, q: '5 × 2 =', o: ['10', '7', '52', '3'], a: 0, why: 'Dos veces cinco.' }),
R('m2p-t6-repartir', 6, 'Repartir', 'Doble y mitad', [
  { t: 'title', kick: 'TEMA 6', text: 'Repartir', sub: 'doble y mitad', d: 6, say: 'Tema seis. Doble, mitad y repartir.' },
  { t: 'table', head: 'Palabras', rows: [['Doble', '× 2'],
['Mitad', 'entre 2', 'c2'],
['Resto', 'lo que sobra', 'c4']], d: 10 },
  { t: 'text', head: 'Repartir', body: 'Damos a todos lo mismo.', d: 9, try: 1, tryq: '¿Cuál es la mitad de 8?' },
  E(['Doble', 'Mitad', 'Repartir']) ],
  { after: 2, q: 'El doble de 6 es…', o: ['12', '3', '8', '66'], a: 0, why: '6 + 6.' }),
R('m2p-t7-dinero', 7, 'Dinero', 'Euros y céntimos', [
  { t: 'title', kick: 'TEMA 7', text: 'El dinero', sub: 'euros y céntimos', d: 6, say: 'Tema siete. El dinero.' },
  { t: 'table', head: 'El euro', rows: [['1 €', '100 céntimos'],
['Monedas', 'céntimos y euros', 'c2'],
['Billetes', '5, 10, 20, 50 €', 'c4']], d: 10 },
  { t: 'text', head: 'Cambio', body: 'Lo que pago menos lo que cuesta.', d: 9, try: 1, tryq: 'Cuesta 3 €, pago con 5 €. ¿Cambio?' },
  E(['Monedas', 'Billetes', 'Cambio']) ],
  { after: 2, q: 'Pago 10 € por algo de 6 €. Cambio:', o: ['4 €', '16 €', '6 €', '3 €'], a: 0, why: '10 − 6.' }),
R('m2p-t8-medida', 8, 'Medida', 'Medimos', [
  { t: 'title', kick: 'TEMA 8', text: 'Medimos', sub: 'largo, peso, capacidad', d: 6, say: 'Tema ocho. Medimos.' },
  { t: 'table', head: 'Unidades', rows: [['Largo', 'metro y centímetro'],
['Peso', 'kilo', 'c2'],
['Capacidad', 'litro', 'c4']], d: 10 },
  { t: 'text', head: 'Metro', body: '1 metro = 100 centímetros.', d: 9, try: 1, tryq: '¿Con qué mides la leche?' },
  E(['Comparar', 'Unidades', 'Instrumentos']) ],
  { after: 2, q: 'Para pesar fruta uso…', o: ['la báscula', 'la regla', 'el reloj', 'la jarra'], a: 0, why: 'Peso en kilos.' }),
R('m2p-t9-reloj', 9, 'Tiempo', 'El reloj', [
  { t: 'title', kick: 'TEMA 9', text: 'El reloj', sub: 'y el calendario', d: 6, say: 'Tema nueve. El reloj y el calendario.' },
  { t: 'table', head: 'Aguja larga', rows: [['En el 12', 'en punto'],
['En el 3', 'y cuarto', 'c2'],
['En el 6', 'y media', 'c4'],
['En el 9', 'menos cuarto', 'c5']], d: 10 },
  { t: 'text', head: 'Semana', body: '7 días. El año: 12 meses.', d: 9, try: 1, tryq: '¿Qué día va después del jueves?' },
  E(['Horas', 'Días', 'Meses']) ],
  { after: 2, q: 'Aguja larga en el 6:', o: ['y media', 'en punto', 'y cuarto', 'menos cuarto'], a: 0, why: 'Media vuelta.' }),
R('m2p-t10-posicion', 10, 'Posición', '¿Dónde está?', [
  { t: 'title', kick: 'TEMA 10', text: '¿Dónde está?', sub: 'posición y líneas', d: 6, say: 'Tema diez. Posición y líneas.' },
  { t: 'table', head: 'Contrarios', rows: [['Encima', 'debajo'],
['Delante', 'detrás', 'c2'],
['Dentro', 'fuera', 'c4']], d: 10 },
  { t: 'text', head: 'Líneas', body: 'Rectas, curvas y quebradas.', d: 9, try: 1, tryq: '¿Un círculo es línea abierta o cerrada?' },
  E(['Posición', 'Derecha e izquierda', 'Líneas']) ],
  { after: 2, q: 'Lo contrario de encima es…', o: ['debajo', 'delante', 'fuera', 'lejos'], a: 0, why: 'Son contrarios.' }),
R('m2p-t11-figuras', 11, 'Figuras', 'Formas', [
  { t: 'title', kick: 'TEMA 11', text: 'Figuras', sub: 'planas y cuerpos', d: 6, say: 'Tema once. Figuras planas y cuerpos.' },
  { t: 'table', head: 'Planas', rows: [['Triángulo', '3 lados'],
['Cuadrado', '4 lados iguales', 'c2'],
['Círculo', 'sin lados', 'c4']], d: 10 },
  { t: 'text', head: 'Cuerpos', body: 'Cubo, esfera, cilindro, cono, prisma.', d: 9, try: 1, tryq: '¿Qué cuerpo es una lata?' },
  E(['Lados', 'Vértices', 'Cuerpos']) ],
  { after: 2, q: 'Un balón es…', o: ['una esfera', 'un cubo', 'un cono', 'un prisma'], a: 0, why: 'Redondo por todas partes.' }),
R('m2p-t12-datos', 12, 'Datos', 'Votamos', [
  { t: 'title', kick: 'TEMA 12', text: 'Datos', sub: 'gráficos y azar', d: 6, say: 'Tema doce. Datos y gráficos.' },
  { t: 'table', head: 'Sucesos', rows: [['Seguro', 'siempre'],
['Posible', 'a veces', 'c2'],
['Imposible', 'nunca', 'c4']], d: 10 },
  { t: 'text', head: 'Gráficos', body: 'La barra más alta tiene más votos.', d: 9, try: 1, tryq: '¿Sacar un 8 con un dado es posible?' },
  E(['Contar', 'Pictograma', 'Barras']) ],
  { after: 2, q: 'En un pictograma, cada dibujo es…', o: ['un voto', 'un color', 'nada', 'un número'], a: 0, why: 'Se cuentan.' })
];
})();
