/* Reels de Matemáticas (3.º de Primaria). Un reel por tema, de un minuto más o menos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('m3p-t1-numeros', 1, 'Números', 'Hasta 999 999', [
  { t: 'title', kick: 'TEMA 1', text: 'Los números', sub: 'hasta seis cifras', d: 6, say: 'Tema uno. Los números hasta novecientos noventa y nueve mil novecientos noventa y nueve.' },
  { t: 'table', head: '254 318', rows: [['2', 'centenas de millar'], ['5', 'decenas de millar', 'c2'], ['4', 'unidades de millar', 'c4'], ['318', 'centenas, decenas, unidades', 'c5']], d: 10 },
  { t: 'text', head: 'Redondear', body: '73 680 → 74 000', d: 9, try: 1, tryq: '¿Cuánto vale el 6 en 365 120?' },
  E(['Valor posicional', 'Comparar', 'Ordinales']) ],
  { after: 2, q: '¿Cuál es mayor?', o: ['102 300', '98 765', '99 999', '10 230'], a: 0, why: 'Tiene más cifras.' }),
R('m3p-t2-sumar', 2, 'Sumar y restar', 'Con llevadas', [
  { t: 'title', kick: 'TEMA 2', text: 'Sumar y restar', sub: 'en columna', d: 6, say: 'Tema dos. Sumar y restar.' },
  { t: 'table', head: 'Suma', rows: [['4 386', 'sumando'], ['+ 2 758', 'sumando', 'c2'], ['7 144', 'total', 'c4']], d: 10 },
  { t: 'text', head: 'Prueba', body: 'Diferencia + sustraendo = minuendo.', d: 9, try: 1, tryq: '¿Cuánto es 199 + 245 de cabeza?' },
  E(['Columnas', 'Llevadas', 'Estimar']) ],
  { after: 2, q: '9 000 − 3 250 =', o: ['5 750', '6 750', '5 850', '6 250'], a: 0, why: 'Prueba: 5 750 + 3 250.' }),
R('m3p-t3-multiplicar', 3, 'Multiplicar', 'Filas y tablas', [
  { t: 'title', kick: 'TEMA 3', text: 'Multiplicar', sub: 'sumar muchas veces', d: 6, say: 'Tema tres. La multiplicación.' },
  { t: 'table', head: 'Atajos', rows: [['× 10', 'un cero'], ['× 100', 'dos ceros', 'c2'], ['Doble', '× 2', 'c4'], ['Triple', '× 3', 'c5']], d: 10 },
  { t: 'text', head: 'Orden', body: '4 × 6 = 6 × 4 = 24', d: 9, try: 1, tryq: '¿Cuánto es 8 × 12?' },
  E(['Tablas', 'En columna', 'Por 10 y 100']) ],
  { after: 2, q: '7 × 8 =', o: ['56', '54', '48', '63'], a: 0, why: 'Tabla del 7.' }),
R('m3p-t4-dividir', 4, 'Dividir', 'Repartir por igual', [
  { t: 'title', kick: 'TEMA 4', text: 'Dividir', sub: 'repartir a partes iguales', d: 6, say: 'Tema cuatro. La división.' },
  { t: 'table', head: '29 : 4', rows: [['Cociente', '7'], ['Resto', '1', 'c4'], ['Prueba', '4 × 7 + 1 = 29', 'c2']], d: 10 },
  { t: 'text', head: 'Exacta', body: 'Si el resto es 0.', d: 9, try: 1, tryq: '¿Cuál es la mitad de 64?' },
  E(['Partes', 'Resto', 'Prueba']) ],
  { after: 2, q: 'En 23 : 4 el resto es…', o: ['3', '5', '1', '4'], a: 0, why: '4 × 5 = 20.' }),
R('m3p-t5-fracciones', 5, 'Fracciones', 'Partes de un todo', [
  { t: 'title', kick: 'TEMA 5', text: 'Fracciones', sub: 'partes iguales', d: 6, say: 'Tema cinco. Las fracciones.' },
  { t: 'table', head: '3/4', rows: [['3', 'numerador: cojo'], ['4', 'denominador: total', 'c2']], d: 10 },
  { t: 'text', head: 'De un número', body: '3/4 de 20: 20 : 4 × 3 = 15', d: 9, try: 1, tryq: '¿Qué es mayor, 1/2 o 1/4?' },
  E(['Leer', 'Comparar', 'Fracción de una cantidad']) ],
  { after: 2, q: '1/3 de 24 =', o: ['8', '6', '12', '3'], a: 0, why: '24 : 3.' }),
R('m3p-t6-dinero', 6, 'Dinero', 'Euros y céntimos', [
  { t: 'title', kick: 'TEMA 6', text: 'Decimales', sub: 'y dinero', d: 6, say: 'Tema seis. Decimales y dinero.' },
  { t: 'table', head: '3,45 €', rows: [['3', 'euros'], ['4', 'décimas', 'c2'], ['5', 'centésimas', 'c4']], d: 10 },
  { t: 'text', head: 'Cuidado', body: '2,05 € son 2 € y 5 céntimos.', d: 9, try: 1, tryq: '¿Cuánto te devuelven de 10 € si pagas 4,15 €?' },
  E(['Décimas', 'Céntimos', 'Cambio']) ],
  { after: 2, q: '1 € =', o: ['100 céntimos', '10 céntimos', '1 000 céntimos', '50 céntimos'], a: 0, why: 'Cien.' }),
R('m3p-t7-medida', 7, 'Medida', 'Metro, kilo y litro', [
  { t: 'title', kick: 'TEMA 7', text: 'Medir', sub: 'longitud, masa, capacidad', d: 6, say: 'Tema siete. Longitud, masa y capacidad.' },
  { t: 'table', head: 'Equivalencias', rows: [['1 m', '100 cm'], ['1 kg', '1 000 g', 'c2'], ['1 L', '1 000 ml', 'c4']], d: 10 },
  { t: 'text', head: 'Regla', body: 'Mayor a menor: multiplica.', d: 9, try: 1, tryq: '¿Cuántos vasos de 250 ml hay en 1 L?' },
  E(['Instrumentos', 'Unidades', 'Estimar']) ],
  { after: 2, q: '3 kg =', o: ['3 000 g', '300 g', '30 g', '3 g'], a: 0, why: '× 1 000.' }),
R('m3p-t8-hora', 8, 'La hora', 'Reloj y calendario', [
  { t: 'title', kick: 'TEMA 8', text: 'La hora', sub: 'y el calendario', d: 6, say: 'Tema ocho. La hora y el calendario.' },
  { t: 'table', head: 'Tiempo', rows: [['1 h', '60 min'], ['1 día', '24 h', 'c2'], ['1 año', '365 días', 'c4']], d: 10 },
  { t: 'text', head: '24 horas', body: '17:30 → las cinco y media de la tarde', d: 9, try: 1, tryq: '¿Qué hora es 19:15?' },
  E(['Agujas', 'Digital', 'Duraciones']) ],
  { after: 2, q: 'Las seis menos cuarto son las…', o: ['5:45', '6:15', '6:45', '5:15'], a: 0, why: 'Faltan 15 min.' }),
R('m3p-t9-angulos', 9, 'Ángulos', 'Rectas y ángulos', [
  { t: 'title', kick: 'TEMA 9', text: 'Rectas y ángulos', sub: 'en el plano', d: 6, say: 'Tema nueve. Rectas y ángulos.' },
  { t: 'table', head: 'Ángulos', rows: [['Recto', '90°'], ['Agudo', 'menos', 'c2'], ['Obtuso', 'más', 'c4'], ['Llano', '180°', 'c5']], d: 10 },
  { t: 'text', head: 'Rectas', body: 'Paralelas, secantes, perpendiculares.', d: 9, try: 1, tryq: '¿Qué ángulo hay a las 3:00?' },
  E(['Segmentos', 'Posiciones', 'Tipos de ángulo']) ],
  { after: 2, q: 'Las vías del tren son…', o: ['paralelas', 'secantes', 'perpendiculares', 'curvas'], a: 0, why: 'Nunca se cortan.' }),
R('m3p-t10-poligonos', 10, 'Polígonos', 'Lados y círculos', [
  { t: 'title', kick: 'TEMA 10', text: 'Polígonos', sub: 'y circunferencia', d: 6, say: 'Tema diez. Polígonos, circunferencia y círculo.' },
  { t: 'table', head: 'Lados', rows: [['3', 'triángulo'], ['4', 'cuadrilátero', 'c2'], ['5', 'pentágono', 'c4'], ['6', 'hexágono', 'c5']], d: 10 },
  { t: 'text', head: 'Círculo', body: 'Diámetro = 2 × radio.', d: 9, try: 1, tryq: '¿Cómo es un triángulo con dos lados iguales?' },
  E(['Polígonos', 'Triángulos', 'Circunferencia']) ],
  { after: 2, q: 'Una señal de STOP es un…', o: ['octógono', 'hexágono', 'pentágono', 'círculo'], a: 0, why: '8 lados.' }),
R('m3p-t11-perimetro', 11, 'Perímetro', 'Borde y relleno', [
  { t: 'title', kick: 'TEMA 11', text: 'Perímetro y área', sub: 'y cuerpos geométricos', d: 6, say: 'Tema once. Perímetro, área y cuerpos geométricos.' },
  { t: 'table', head: '5 × 3', rows: [['Perímetro', '16 cm'], ['Área', '15 cm²', 'c2']], d: 10 },
  { t: 'text', head: 'Cuerpos', body: 'Cubo, prisma, pirámide, cilindro, cono, esfera.', d: 9, try: 1, tryq: '¿Cuántas caras tiene un dado?' },
  E(['Perímetro', 'Área', 'Cuerpos']) ],
  { after: 2, q: 'Una lata es un…', o: ['cilindro', 'cubo', 'cono', 'prisma'], a: 0, why: 'Dos círculos y una curva.' }),
R('m3p-t12-datos', 12, 'Datos', 'Gráficos y azar', [
  { t: 'title', kick: 'TEMA 12', text: 'Datos y azar', sub: 'gráficos y moda', d: 6, say: 'Tema doce. Datos, gráficos y azar.' },
  { t: 'table', head: 'Sucesos', rows: [['Seguro', 'siempre'], ['Posible', 'a veces', 'c2'], ['Imposible', 'nunca', 'c4']], d: 10 },
  { t: 'text', head: 'Moda', body: 'El dato que más se repite.', d: 9, try: 1, tryq: '¿Sacar un 7 con un dado es posible?' },
  E(['Encuestas', 'Barras', 'Azar']) ],
  { after: 2, q: 'La moda es…', o: ['el dato más repetido', 'el mayor', 'el primero', 'la suma'], a: 0, why: 'La barra más alta.' })
];
})();
