/* Reels de Conocimiento del Medio (5.º de Primaria). Un reel por tema, de un minuto más o menos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('c5p-t1-ciencia', 1, 'Ciencia', 'Pregunta y comprueba', [
  { t: 'title', kick: 'TEMA 1', text: 'Investigar', sub: 'el método científico', d: 6, say: 'Tema uno. Investigar como los científicos.' },
  { t: 'table', head: 'Pasos', rows: [['1', 'pregunta'], ['2', 'hipótesis', 'c2'], ['3', 'experimento', 'c4'], ['4', 'conclusión', 'c5']], d: 10 },
  { t: 'text', head: 'Variable', body: 'Cambia solo una cosa cada vez.', d: 9, try: 1, tryq: '¿Qué es un grupo de control?' },
  E(['Hipótesis', 'Una variable', 'Anotar datos']) ],
  { after: 2, q: 'En un buen experimento se cambia…', o: ['una sola variable', 'todo a la vez', 'nada', 'solo el resultado'], a: 0, why: 'Así sabes qué causa el resultado.' }),
R('c5p-t2-vida', 2, 'Seres vivos', 'Células y reinos', [
  { t: 'title', kick: 'TEMA 2', text: 'La célula', sub: 'y los cinco reinos', d: 6, say: 'Tema dos. La célula y los seres vivos.' },
  { t: 'table', head: 'Reinos', rows: [['Animales', 'plantas'], ['Hongos', 'protoctistas', 'c2'], ['Bacterias', 'una célula', 'c4']], d: 10 },
  { t: 'text', head: 'Vegetal', body: 'Pared celular y cloroplastos.', d: 9, try: 1, tryq: '¿Las setas son plantas?' },
  E(['Nutrición, relación, reproducción', 'Célula animal y vegetal', 'Cinco reinos']) ],
  { after: 2, q: 'Las setas pertenecen al reino…', o: ['de los hongos', 'de las plantas', 'animal', 'de las bacterias'], a: 0, why: 'No hacen fotosíntesis.' }),
R('c5p-t3-nutricion', 3, 'Nutrición', 'Cuatro aparatos', [
  { t: 'title', kick: 'TEMA 3', text: 'La nutrición', sub: 'un equipo de aparatos', d: 6, say: 'Tema tres. El cuerpo humano: la nutrición.' },
  { t: 'table', head: 'Aparatos', rows: [['Digestivo', 'nutrientes'], ['Respiratorio', 'oxígeno', 'c2'], ['Circulatorio', 'reparte', 'c4'], ['Excretor', 'desechos', 'c5']], d: 10 },
  { t: 'text', head: 'Corazón', body: 'Bombea la sangre por arterias y venas.', d: 9, try: 1, tryq: '¿Dónde pasan los nutrientes a la sangre?' },
  E(['Digestión', 'Respiración y circulación', 'Excreción']) ],
  { after: 2, q: '¿Qué aparato forma la orina?', o: ['el excretor', 'el digestivo', 'el respiratorio', 'el circulatorio'], a: 0, why: 'Riñones y vejiga.' }),
R('c5p-t4-salud', 4, 'Salud', 'Sentir, moverse y crecer', [
  { t: 'title', kick: 'TEMA 4', text: 'Relación y salud', sub: 'sentidos, huesos y hábitos', d: 6, say: 'Tema cuatro. Relación, reproducción y salud.' },
  { t: 'table', head: 'Plato', rows: [['Mitad', 'verduras y fruta'], ['Un cuarto', 'cereales', 'c2'], ['Un cuarto', 'proteínas', 'c4']], d: 10 },
  { t: 'text', head: 'Reflejo', body: 'Retiras la mano del fuego antes de pensarlo.', d: 9, try: 1, tryq: '¿Qué protege el cráneo?' },
  E(['Sentidos y cerebro', 'Huesos y músculos', 'Hábitos saludables']) ],
  { after: 2, q: 'En el plato saludable, la mitad es…', o: ['verduras y fruta', 'dulces', 'carne', 'pan blanco'], a: 0, why: 'Es lo que más necesitas.' }),
R('c5p-t5-ecosistemas', 5, 'Ecosistemas', 'Quién come a quién', [
  { t: 'title', kick: 'TEMA 5', text: 'Ecosistemas', sub: 'biodiversidad de la Región', d: 6, say: 'Tema cinco. Ecosistemas y biodiversidad.' },
  { t: 'table', head: 'Cadena', rows: [['Posidonia', 'productor'], ['Caballito', 'consumidor 1.º', 'c2'], ['Dorada', 'consumidor 2.º', 'c4']], d: 10 },
  { t: 'text', head: 'Proteger', body: 'Fartet, caballito de mar y tortuga mora.', d: 9, try: 1, tryq: 'Si desaparecen los zorros, ¿qué pasa con los conejos?' },
  E(['Biotopo y biocenosis', 'Cadenas alimentarias', 'Espacios protegidos']) ],
  { after: 2, q: 'Los productores son…', o: ['plantas y algas', 'carnívoros', 'hongos', 'rocas'], a: 0, why: 'Fabrican su alimento.' }),
R('c5p-t6-materia', 6, 'Materia', 'Mezclar y separar', [
  { t: 'title', kick: 'TEMA 6', text: 'La materia', sub: 'estados, mezclas y cambios', d: 6, say: 'Tema seis. La materia y sus cambios.' },
  { t: 'table', head: 'Separar', rows: [['Filtrar', 'arena y agua'], ['Imantar', 'hierro', 'c2'], ['Evaporar', 'sal y agua', 'c4']], d: 10 },
  { t: 'text', head: 'Químico', body: 'Quemar papel crea sustancias nuevas.', d: 9, try: 1, tryq: '¿Cómo separas aceite y agua?' },
  E(['Sólido, líquido, gas', 'Mezclas', 'Cambio físico o químico']) ],
  { after: 2, q: 'El paso de líquido a gas se llama…', o: ['evaporación', 'fusión', 'condensación', 'solidificación'], a: 0, why: 'Como el agua al hervir.' }),
R('c5p-t7-energia', 7, 'Energía', 'Sol, viento y sonido', [
  { t: 'title', kick: 'TEMA 7', text: 'La energía', sub: 'luz y sonido', d: 6, say: 'Tema siete. La energía, la luz y el sonido.' },
  { t: 'table', head: 'Fuentes', rows: [['Solar', 'renovable'], ['Eólica', 'renovable', 'c2'], ['Petróleo', 'no renovable', 'c4']], d: 10 },
  { t: 'text', head: 'Sonido', body: 'Necesita un medio: no viaja en el vacío.', d: 9, try: 1, tryq: '¿Qué es un cuerpo opaco?' },
  E(['Transformaciones', 'Renovables', 'Luz y sonido']) ],
  { after: 2, q: '¿Cuál es renovable?', o: ['la eólica', 'el petróleo', 'el carbón', 'el gas natural'], a: 0, why: 'El viento no se agota.' }),
R('c5p-t8-circuitos', 8, 'Circuitos', 'Serie o paralelo', [
  { t: 'title', kick: 'TEMA 8', text: 'Electricidad', sub: 'circuitos e imanes', d: 6, say: 'Tema ocho. Electricidad, magnetismo y máquinas.' },
  { t: 'table', head: 'Circuito', rows: [['Pila', 'generador'], ['Cable', 'conductor', 'c2'], ['Bombilla', 'receptor', 'c4']], d: 10 },
  { t: 'text', head: 'En casa', body: 'Las lámparas van en paralelo.', d: 9, try: 1, tryq: '¿La goma es conductora?' },
  E(['Serie y paralelo', 'Conductores y aislantes', 'Imanes y máquinas']) ],
  { after: 2, q: 'Dos polos norte…', o: ['se repelen', 'se atraen', 'no hacen nada', 'se funden'], a: 0, why: 'Iguales se repelen.' }),
R('c5p-t9-programar', 9, 'Programar', 'Algoritmos', [
  { t: 'title', kick: 'TEMA 9', text: 'Tecnología', sub: 'programar y navegar seguros', d: 6, say: 'Tema nueve. Tecnología, programación y vida digital.' },
  { t: 'table', head: 'Conceptos', rows: [['Secuencia', 'en orden'], ['Bucle', 'repetir', 'c2'], ['Condicional', 'si… entonces', 'c4']], d: 10 },
  { t: 'text', head: 'Seguridad', body: 'Contraseñas largas y privadas.', d: 9, try: 1, tryq: '¿Qué es depurar?' },
  E(['Proyecto de diseño', 'Algoritmos', 'Vida digital sana']) ],
  { after: 2, q: 'Un bucle sirve para…', o: ['repetir instrucciones', 'apagar', 'decidir', 'dibujar'], a: 0, why: 'Ahorra escribir lo mismo.' }),
R('c5p-t10-planeta', 10, 'Planeta', 'Cuidar la Tierra', [
  { t: 'title', kick: 'TEMA 10', text: 'La Tierra', sub: 'clima y sostenibilidad', d: 6, say: 'Tema diez. La Tierra, el clima y la sostenibilidad.' },
  { t: 'table', head: 'Movimientos', rows: [['Rotación', '24 horas'], ['Traslación', '365 días', 'c2']], d: 10 },
  { t: 'text', head: 'ODS', body: '17 objetivos para 2030.', d: 9, try: 1, tryq: '¿Tiempo o clima: «hoy llueve»?' },
  E(['Día y estaciones', 'Cambio climático', 'Reducir, reutilizar, reciclar']) ],
  { after: 2, q: 'La traslación dura…', o: ['un año', 'un día', 'un mes', 'una semana'], a: 0, why: 'Unos 365 días.' }),
R('c5p-t11-historia', 11, 'Historia', 'De 711 a 1978', [
  { t: 'title', kick: 'TEMA 11', text: 'Historia de España', sub: 'de la Edad Media a hoy', d: 6, say: 'Tema once. La historia de España.' },
  { t: 'table', head: 'Fechas', rows: [['1266', 'Murcia castellana'], ['1492', 'Granada y América', 'c2'], ['1812', 'Constitución de Cádiz', 'c4'], ['1978', 'Constitución actual', 'c5']], d: 10 },
  { t: 'text', head: 'Siglos', body: '1492 → siglo XV.', d: 9, try: 1, tryq: '¿En qué siglo está 1812?' },
  E(['Edad Media', 'Edad Moderna', 'Edad Contemporánea']) ],
  { after: 2, q: '¿Qué pasó en 1492?', o: ['Colón llegó a América', 'la Constitución', 'la Guerra Civil', 'los Borbones'], a: 0, why: 'Y se conquistó Granada.' }),
R('c5p-t12-sociedad', 12, 'Sociedad', 'Normas y trabajo', [
  { t: 'title', kick: 'TEMA 12', text: 'Vivir en sociedad', sub: 'instituciones y economía', d: 6, say: 'Tema doce. Instituciones y economía.' },
  { t: 'table', head: 'Poderes', rows: [['Legislativo', 'leyes'], ['Ejecutivo', 'gobierna', 'c2'], ['Judicial', 'juzga', 'c4']], d: 10 },
  { t: 'text', head: 'Región', body: 'Asamblea Regional en Cartagena; 45 municipios.', d: 9, try: 1, tryq: '¿A qué sector pertenece el turismo?' },
  E(['Constitución', 'Del municipio a Europa', 'Sectores económicos']) ],
  { after: 2, q: 'Los jueces forman el poder…', o: ['judicial', 'legislativo', 'ejecutivo', 'municipal'], a: 0, why: 'Juzgan.' })
];
})();
