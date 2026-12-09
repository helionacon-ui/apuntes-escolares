/* Reels de Matemáticas (6.º de Primaria). Un reel por tema, de un minuto más o menos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('m6p-t1-numeros', 1, 'Números grandes', 'Leer millones', [
  { t: 'title', kick: 'TEMA 1', text: 'Los números grandes', sub: 'de tres en tres', d: 6, say: 'Tema uno. Los números grandes.' },
  { t: 'table', head: '3 048 517', rows: [['Millones', '3'], ['Millares', '048', 'c2'], ['Unidades', '517', 'c4']], d: 10 },
  { t: 'text', head: 'Redondear', body: '48 517 → 49 000: las centenas son 5, así que sube.', d: 9, try: 1, tryq: '¿Cómo redondeas 12 486 a los millares?' },
  E(['Grupos de tres', 'Valor de cada cifra', 'Redondear y romanos']) ],
  { after: 2, q: 'En 5 307 214, el 3 vale…', o: ['300 000', '3 000', '30 000', '3'], a: 0, why: 'Está en las centenas de millar.' }),
R('m6p-t2-operaciones', 2, 'Operaciones', 'Primero, lo de dentro', [
  { t: 'title', kick: 'TEMA 2', text: 'Operaciones', sub: 'el orden importa', d: 6, say: 'Tema dos. El orden de las operaciones.' },
  { t: 'table', head: 'Orden', rows: [['1.º', 'paréntesis'], ['2.º', 'potencias', 'c2'], ['3.º', 'por y entre', 'c4'], ['4.º', 'más y menos', 'c5']], d: 10 },
  { t: 'text', head: '2 + 3 × 4', body: 'Primero 3 × 4 = 12. Luego 2 + 12 = 14.', d: 9, try: 1, tryq: '¿Cuánto es 20 − 3 × 4?' },
  E(['Paréntesis primero', 'Cuadrados y cubos', 'Estima y comprueba']) ],
  { after: 2, q: '2 + 3 × 4 =', o: ['14', '20', '24', '9'], a: 0, why: 'La multiplicación va antes.' }),
R('m6p-t3-primos', 3, 'Primos', 'Números que no se dejan partir', [
  { t: 'title', kick: 'TEMA 3', text: 'Múltiplos y divisores', sub: 'y los números primos', d: 6, say: 'Tema tres. Múltiplos, divisores y primos.' },
  { t: 'table', head: 'Del 12', rows: [['Múltiplos', '12, 24, 36…'], ['Divisores', '1, 2, 3, 4, 6, 12', 'c2']], d: 10 },
  { t: 'text', head: 'Primos', body: '2, 3, 5, 7, 11, 13… solo se dividen entre 1 y ellos mismos.', d: 9, try: 1, tryq: '¿El 21 es primo?' },
  E(['Múltiplos y divisores', 'Criterios', 'Criba de Eratóstenes']) ],
  { after: 2, q: '¿Cuál es primo?', o: ['31', '21', '27', '51'], a: 0, why: 'Los demás son múltiplos de 3.' }),
R('m6p-t4-fracciones', 4, 'Fracciones', 'Partes iguales', [
  { t: 'title', kick: 'TEMA 4', text: 'Las fracciones', sub: 'trozos de la unidad', d: 6, say: 'Tema cuatro. Las fracciones.' },
  { t: 'table', head: '3/8 de pizza', rows: [['8', 'trozos iguales'], ['3', 'los que te comes', 'c2']], d: 10 },
  { t: 'text', head: 'Equivalentes', body: '1/2 = 2/4 = 4/8: la misma cantidad.', d: 9, try: 1, tryq: '¿Cuánto es 3/4 de 20?' },
  E(['Numerador y denominador', 'Equivalentes', 'Fracción de una cantidad']) ],
  { after: 2, q: '1/2 + 1/4 =', o: ['3/4', '2/6', '2/4', '1/8'], a: 0, why: '2/4 + 1/4.' }),
R('m6p-t5-decimales', 5, 'Decimales', 'Euros y céntimos', [
  { t: 'title', kick: 'TEMA 5', text: 'Los decimales', sub: 'después de la coma', d: 6, say: 'Tema cinco. Los números decimales.' },
  { t: 'table', head: '12,345', rows: [['3', 'décimas'], ['4', 'centésimas', 'c2'], ['5', 'milésimas', 'c4']], d: 10 },
  { t: 'text', head: 'Comparar', body: '0,7 = 0,70, que es mayor que 0,65.', d: 9, try: 1, tryq: '¿Qué es mayor, 2,4 o 2,35?' },
  E(['Coma debajo de coma', 'Mover la coma', 'Presupuestos']) ],
  { after: 2, q: '3,6 × 100 =', o: ['360', '36', '0,036', '3,600'], a: 0, why: 'La coma va dos lugares a la derecha.' }),
R('m6p-t6-porcentajes', 6, 'Porcentajes', 'Rebajas', [
  { t: 'title', kick: 'TEMA 6', text: 'Porcentajes', sub: 'de cada cien', d: 6, say: 'Tema seis. Porcentajes y proporcionalidad.' },
  { t: 'table', head: 'Atajos', rows: [['50 %', 'la mitad'], ['25 %', 'la cuarta parte', 'c2'], ['10 %', 'entre 10', 'c4']], d: 10 },
  { t: 'text', head: 'Rebaja', body: '50 € con un 20 % menos: 50 − 10 = 40 €.', d: 9, try: 1, tryq: '¿Cuánto es el 25 % de 40 €?' },
  E(['Por cada cien', 'Descuentos', 'Regla de tres y escalas']) ],
  { after: 2, q: 'El 10 % de 250 es…', o: ['25', '2,5', '10', '240'], a: 0, why: '250 : 10.' }),
R('m6p-t7-medida', 7, 'Medida', 'La escalera', [
  { t: 'title', kick: 'TEMA 7', text: 'Medir', sub: 'la escalera de unidades', d: 6, say: 'Tema siete. Longitud, masa, capacidad y superficie.' },
  { t: 'table', head: 'Escalera', rows: [['Bajar', 'por 10'], ['Subir', 'entre 10', 'c2'], ['Superficie', 'de 100 en 100', 'c4']], d: 10 },
  { t: 'text', head: 'La Manga', body: 'Unos 21 km = 21 000 m.', d: 9, try: 1, tryq: '¿Cuántos cm son 2,5 m?' },
  E(['Metro, gramo, litro', 'Escalones', 'Metro cuadrado y hectárea']) ],
  { after: 2, q: '3 000 g son…', o: ['3 kg', '30 kg', '300 kg', '0,3 kg'], a: 0, why: 'Subes tres escalones: entre 1 000.' }),
R('m6p-t8-tiempo', 8, 'Tiempo y ángulos', 'De 60 en 60', [
  { t: 'title', kick: 'TEMA 8', text: 'Tiempo y ángulos', sub: 'el sistema sexagesimal', d: 6, say: 'Tema ocho. El tiempo y los ángulos.' },
  { t: 'table', head: 'Ángulos', rows: [['Agudo', 'menos de 90°'], ['Recto', '90°', 'c2'], ['Obtuso', 'más de 90°', 'c4'], ['Llano', '180°', 'c5']], d: 10 },
  { t: 'text', head: 'Horario', body: 'Sale a las 9:45 y tarda 55 min: llega a las 10:40.', d: 9, try: 1, tryq: '¿Cuántos minutos son 3 h 25 min?' },
  E(['1 h = 60 min', 'Sumar horas', 'Clasificar ángulos']) ],
  { after: 2, q: 'Un ángulo de 120° es…', o: ['obtuso', 'agudo', 'recto', 'llano'], a: 0, why: 'Entre 90° y 180°.' }),
R('m6p-t9-poligonos', 9, 'Polígonos', 'Lados y ruedas', [
  { t: 'title', kick: 'TEMA 9', text: 'Polígonos', sub: 'y circunferencia', d: 6, say: 'Tema nueve. Polígonos y circunferencia.' },
  { t: 'table', head: 'Triángulos', rows: [['Equilátero', '3 lados iguales'], ['Isósceles', '2 iguales', 'c2'], ['Escaleno', 'todos distintos', 'c4']], d: 10 },
  { t: 'text', head: 'Rueda', body: 'Contorno ≈ 3,14 × diámetro.', d: 9, try: 1, tryq: '¿Cuánto mide el borde de una mesa de 1 m de diámetro?' },
  E(['Polígonos', 'Perímetro', 'Radio y diámetro']) ],
  { after: 2, q: 'Si el radio mide 4 cm, el diámetro mide…', o: ['8 cm', '2 cm', '4 cm', '12,56 cm'], a: 0, why: 'El doble.' }),
R('m6p-t10-areas', 10, 'Áreas', 'Cuadraditos', [
  { t: 'title', kick: 'TEMA 10', text: 'Áreas', sub: 'cuánto ocupa', d: 6, say: 'Tema diez. Áreas de figuras planas.' },
  { t: 'table', head: 'Fórmulas', rows: [['Rectángulo', 'base × altura'], ['Triángulo', 'b × h : 2', 'c2'], ['Círculo', '3,14 × r × r', 'c4']], d: 10 },
  { t: 'text', head: 'Truco', body: 'Un triángulo es la mitad de un rectángulo.', d: 9, try: 1, tryq: '¿Área de un triángulo de base 10 y altura 6?' },
  E(['Unidades cuadradas', 'Fórmulas', 'Figuras compuestas']) ],
  { after: 2, q: 'Un cuadrado de 9 m de lado tiene un área de…', o: ['81 m²', '36 m²', '18 m²', '81 m'], a: 0, why: '9 × 9.' }),
R('m6p-t11-cuerpos', 11, 'Cuerpos', 'Cajas y mapas', [
  { t: 'title', kick: 'TEMA 11', text: 'Cuerpos y coordenadas', sub: 'volumen y posición', d: 6, say: 'Tema once. Cuerpos geométricos, volumen y coordenadas.' },
  { t: 'table', head: 'Cubo', rows: [['Caras', '6'], ['Aristas', '12', 'c2'], ['Vértices', '8', 'c4']], d: 10 },
  { t: 'text', head: 'Volumen', body: 'Caja de 5 × 3 × 2 cm: caben 30 cubitos.', d: 9, try: 1, tryq: '¿Dónde está el punto (4, 2)?' },
  E(['Poliedros y redondos', 'Volumen', 'Coordenadas (x, y)']) ],
  { after: 2, q: 'El volumen de una caja de 4 × 3 × 2 cm es…', o: ['24 cm³', '9 cm³', '12 cm³', '24 cm²'], a: 0, why: '4 × 3 × 2.' }),
R('m6p-t12-datos', 12, 'Datos', 'Resumir y adivinar', [
  { t: 'title', kick: 'TEMA 12', text: 'Datos y azar', sub: 'estadística y probabilidad', d: 6, say: 'Tema doce. Estadística y probabilidad.' },
  { t: 'table', head: '2, 0, 3, 2, 3, 2', rows: [['Media', '2'], ['Moda', '2', 'c2'], ['Rango', '3', 'c4']], d: 10 },
  { t: 'text', head: 'Dado', body: 'Sacar un número par: 3 de 6, es decir, 1/2.', d: 9, try: 1, tryq: '¿Qué probabilidad hay de sacar un 6?' },
  E(['Tablas y gráficos', 'Media, moda, mediana', 'Probabilidad']) ],
  { after: 2, q: 'La media de 4, 6 y 8 es…', o: ['6', '18', '4', '8'], a: 0, why: '18 : 3.' })
];
})();
