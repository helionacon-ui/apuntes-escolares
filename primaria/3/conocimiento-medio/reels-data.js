/* Reels de Conocimiento del Medio (3.º de Primaria). Un reel por tema, de un minuto más o menos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('c3p-t1-ciencia', 1, 'Ciencia', 'Pregunta y comprueba', [
  { t: 'title', kick: 'TEMA 1', text: 'Investigar', sub: 'como los científicos', d: 6, say: 'Tema uno. Investigar como los científicos.' },
  { t: 'table', head: 'Pasos', rows: [['1', 'pregunta'], ['2', 'predicción', 'c2'], ['3', 'experimento', 'c4'], ['4', 'conclusión', 'c5']], d: 10 },
  { t: 'text', head: 'Justo', body: 'Cambia solo una cosa cada vez.', d: 9, try: 1, tryq: '¿Con qué medirías la temperatura?' },
  E(['Predecir', 'Experimentar', 'Anotar']) ],
  { after: 2, q: 'En un experimento justo cambias…', o: ['una sola cosa', 'todo', 'nada', 'el cuaderno'], a: 0, why: 'Así sabes qué ha causado el resultado.' }),
R('c3p-t2-animales', 2, 'Animales', 'Con o sin columna', [
  { t: 'title', kick: 'TEMA 2', text: 'Los animales', sub: 'vertebrados e invertebrados', d: 6, say: 'Tema dos. Los animales.' },
  { t: 'table', head: 'Vertebrados', rows: [['Mamíferos', 'pelo'], ['Aves', 'plumas', 'c2'], ['Peces', 'escamas y aletas', 'c4'], ['Reptiles y anfibios', 'escamas / piel húmeda', 'c5']], d: 10 },
  { t: 'text', head: 'Invertebrados', body: 'Insecto, 6 patas. Araña, 8 patas.', d: 9, try: 1, tryq: '¿El delfín es un pez?' },
  E(['Cinco grupos de vertebrados', 'Muchos invertebrados', 'Ovíparos y vivíparos']) ],
  { after: 2, q: 'Los insectos tienen…', o: ['6 patas', '8 patas', '4 patas', '10 patas'], a: 0, why: 'Tres pares de patas.' }),
R('c3p-t3-plantas', 3, 'Plantas', 'Fábricas de oxígeno', [
  { t: 'title', kick: 'TEMA 3', text: 'Las plantas', sub: 'partes y fotosíntesis', d: 6, say: 'Tema tres. Las plantas.' },
  { t: 'table', head: 'Partes', rows: [['Raíz', 'absorbe agua'], ['Tallo', 'sostiene', 'c2'], ['Hojas', 'fabrican alimento', 'c4'], ['Flor y fruto', 'semillas', 'c5']], d: 10 },
  { t: 'text', head: 'Fotosíntesis', body: 'Luz, agua y aire: alimento y oxígeno.', d: 9, try: 1, tryq: '¿El romero es árbol o arbusto?' },
  E(['Cada parte, una función', 'Fotosíntesis', 'Árbol, arbusto, hierba']) ],
  { after: 2, q: 'Las plantas expulsan…', o: ['oxígeno', 'humo', 'sal', 'arena'], a: 0, why: 'Lo produce la fotosíntesis.' }),
R('c3p-t4-ecosistemas', 4, 'Ecosistemas', '¿Quién se come a quién?', [
  { t: 'title', kick: 'TEMA 4', text: 'Ecosistemas', sub: 'de la Región de Murcia', d: 6, say: 'Tema cuatro. Los ecosistemas.' },
  { t: 'table', head: 'Cadena', rows: [['hierba', 'productor'], ['conejo', 'herbívoro', 'c2'], ['zorro', 'carnívoro', 'c4'], ['águila', 'superdepredador', 'c5']], d: 10 },
  { t: 'text', head: 'Cuidar', body: 'Sin basura, por los caminos y sin molestar.', d: 9, try: 1, tryq: 'Si desaparecen los zorros, ¿qué pasa con los conejos?' },
  E(['Productores', 'Consumidores', 'Descomponedores']) ],
  { after: 2, q: 'Los productores son…', o: ['las plantas', 'los zorros', 'las águilas', 'las piedras'], a: 0, why: 'Fabrican su alimento.' }),
R('c3p-t5-cuerpo', 5, 'Cuerpo', 'Sentir y moverse', [
  { t: 'title', kick: 'TEMA 5', text: 'El cuerpo', sub: 'sentidos y movimiento', d: 6, say: 'Tema cinco. Los sentidos y el movimiento.' },
  { t: 'table', head: 'Sentidos', rows: [['Vista', 'ojos'], ['Oído', 'orejas', 'c2'], ['Olfato', 'nariz', 'c4'], ['Gusto y tacto', 'lengua y piel', 'c5']], d: 10 },
  { t: 'text', head: 'Moverse', body: 'Huesos sostienen, músculos mueven.', d: 9, try: 1, tryq: '¿Qué protege el cráneo?' },
  E(['Cinco sentidos', 'El cerebro manda', 'Huesos, músculos y articulaciones']) ],
  { after: 2, q: 'El órgano del tacto es…', o: ['la piel', 'la lengua', 'la nariz', 'el ojo'], a: 0, why: 'Cubre todo el cuerpo.' }),
R('c3p-t6-salud', 6, 'Salud', 'Medio plato verde', [
  { t: 'title', kick: 'TEMA 6', text: 'Vivir sano', sub: 'alimentación y hábitos', d: 6, say: 'Tema seis. Alimentación y hábitos saludables.' },
  { t: 'table', head: 'Plato', rows: [['½', 'verduras y fruta'], ['¼', 'cereales', 'c2'], ['¼', 'proteínas', 'c4'], ['Bebida', 'agua', 'c5']], d: 10 },
  { t: 'text', head: 'Hábitos', body: 'Dormir, moverse y lavarse las manos.', d: 9, try: 1, tryq: '¿Qué grasa usa la dieta mediterránea?' },
  E(['Comer variado', 'Dieta mediterránea', 'Descanso y ejercicio']) ],
  { after: 2, q: 'La mejor bebida es…', o: ['el agua', 'un refresco', 'un batido', 'un zumo envasado'], a: 0, why: 'Sin azúcar.' }),
R('c3p-t7-materia', 7, 'Materia', 'Sólido, líquido y gas', [
  { t: 'title', kick: 'TEMA 7', text: 'Materia', sub: 'y energía', d: 6, say: 'Tema siete. La materia y la energía.' },
  { t: 'table', head: 'Agua', rows: [['Sólido', 'hielo'], ['Líquido', 'agua', 'c2'], ['Gas', 'vapor', 'c4']], d: 10 },
  { t: 'text', head: 'Energía', body: 'Sol y viento: renovables.', d: 9, try: 1, tryq: '¿De qué material harías una ventana?' },
  E(['Propiedades de los materiales', 'Estados del agua', 'Ahorrar energía']) ],
  { after: 2, q: '¿Cuál es renovable?', o: ['la solar', 'el carbón', 'el petróleo', 'el gas'], a: 0, why: 'El Sol no se agota.' }),
R('c3p-t8-maquinas', 8, 'Máquinas', 'Menos esfuerzo', [
  { t: 'title', kick: 'TEMA 8', text: 'Fuerzas', sub: 'y máquinas', d: 6, say: 'Tema ocho. Fuerzas y máquinas.' },
  { t: 'table', head: 'Máquinas simples', rows: [['Palanca', 'balancín'], ['Polea', 'pozo', 'c2'], ['Rueda', 'carretilla', 'c4'], ['Plano inclinado', 'rampa', 'c5']], d: 10 },
  { t: 'text', head: 'Fuerzas', body: 'Mueven, frenan o deforman.', d: 9, try: 1, tryq: '¿Un imán atrae una cuchara de plástico?' },
  E(['Gravedad', 'Imanes', 'Máquinas compuestas']) ],
  { after: 2, q: 'Un tobogán es…', o: ['un plano inclinado', 'una polea', 'una palanca', 'un imán'], a: 0, why: 'Es una rampa.' }),
R('c3p-t9-programar', 9, 'Tecnología', 'Programa el robot', [
  { t: 'title', kick: 'TEMA 9', text: 'Tecnología', sub: 'y programación', d: 6, say: 'Tema nueve. Tecnología y programación.' },
  { t: 'table', head: 'Algoritmo', rows: [['1', 'avanza 2'], ['2', 'gira a la derecha', 'c2'], ['3', 'avanza 1', 'c4']], d: 10 },
  { t: 'text', head: 'Seguro', body: 'Internet con un adulto y sin datos personales.', d: 9, try: 1, tryq: '¿Qué es depurar?' },
  E(['Pasos en orden', 'Repetir', 'Uso seguro']) ],
  { after: 2, q: 'Un algoritmo es…', o: ['pasos ordenados', 'un robot', 'un virus', 'una pantalla'], a: 0, why: 'Como una receta.' }),
R('c3p-t10-tierra', 10, 'La Tierra', 'Día, noche y lluvia', [
  { t: 'title', kick: 'TEMA 10', text: 'La Tierra', sub: 'el universo y el tiempo', d: 6, say: 'Tema diez. El universo, la Tierra y el tiempo atmosférico.' },
  { t: 'table', head: 'Movimientos', rows: [['Rotación', 'día y noche'], ['Traslación', 'año y estaciones', 'c2']], d: 10 },
  { t: 'text', head: 'Ciclo del agua', body: 'Evaporación, condensación, precipitación.', d: 9, try: 1, tryq: '¿Qué mide el pluviómetro?' },
  E(['Ocho planetas', 'Capas de la Tierra', 'Tiempo y clima']) ],
  { after: 2, q: 'El día y la noche se deben a…', o: ['la rotación', 'la traslación', 'la Luna', 'las nubes'], a: 0, why: 'La Tierra gira sobre sí misma.' }),
R('c3p-t11-region', 11, 'Mi región', 'Paisajes y ayuntamiento', [
  { t: 'title', kick: 'TEMA 11', text: 'Mi región', sub: 'paisajes y organización', d: 6, say: 'Tema once. Mi localidad y mi región.' },
  { t: 'table', head: 'Paisajes', rows: [['Montaña', 'Sierra Espuña'], ['Río', 'el Segura', 'c2'], ['Costa', 'Mar Menor', 'c4']], d: 10 },
  { t: 'text', head: 'Ayuntamiento', body: 'Alcalde o alcaldesa y concejales.', d: 9, try: 1, tryq: '¿Cuántos municipios tiene la Región?' },
  E(['Natural o humanizado', 'Municipio y Región', 'Seguridad vial']) ],
  { after: 2, q: 'El río principal de la Región es…', o: ['el Segura', 'el Ebro', 'el Tajo', 'el Duero'], a: 0, why: 'Riega la Vega.' }),
R('c3p-t12-historia', 12, 'Historia', 'De las cuevas a Roma', [
  { t: 'title', kick: 'TEMA 12', text: 'Prehistoria', sub: 'y Edad Antigua', d: 6, say: 'Tema doce. La Prehistoria y la Edad Antigua.' },
  { t: 'table', head: 'Etapas', rows: [['Paleolítico', 'cazar'], ['Neolítico', 'cultivar', 'c2'], ['Metales', 'bronce y hierro', 'c4'], ['Edad Antigua', 'escritura', 'c5']], d: 10 },
  { t: 'text', head: 'Cartagena', body: 'Qart Hadasht y después Carthago Nova.', d: 9, try: 1, tryq: '¿Cuántos años tiene un siglo?' },
  E(['Nómadas y sedentarios', 'Íberos y romanos', 'Nuestro patrimonio']) ],
  { after: 2, q: 'La Prehistoria termina con…', o: ['la escritura', 'el fuego', 'la agricultura', 'los coches'], a: 0, why: 'Empieza la Edad Antigua.' })
];
})();
