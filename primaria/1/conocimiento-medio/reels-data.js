/* Reels de Conocimiento del Medio (1.º de Primaria). Un reel por tema, de un minuto más o menos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('c1p-t1-ciencia', 1, 'Ciencia', 'Pequeños científicos', [
  { t: 'title', kick: 'TEMA 1', text: 'Científicos', sub: 'observo y pruebo', d: 6, say: 'Tema uno. Pequeños científicos.' },
  { t: 'table', head: 'Pasos', rows: [['Observo', 'miro bien'], ['Pregunto', '¿por qué?', 'c2'], ['Pruebo', 'experimento', 'c4']], d: 10 },
  { t: 'text', head: 'Predecir', body: 'Pienso qué pasará antes de probar.', d: 9, try: 1, tryq: '¿Flota un corcho?' },
  E(['Observar', 'Probar', 'Contar']) ],
  { after: 2, q: 'Para ver cosas pequeñas uso…', o: ['una lupa', 'una regla', 'un cubo', 'un reloj'], a: 0, why: 'Lo hace grande.' }),
R('c1p-t2-vivos', 2, 'Seres vivos', 'Vivo o no', [
  { t: 'title', kick: 'TEMA 2', text: 'Seres vivos', sub: 'nacen y crecen', d: 6, say: 'Tema dos. Los seres vivos.' },
  { t: 'table', head: 'Seres vivos', rows: [['Nacen', 'y crecen'], ['Se alimentan', 'comen y beben', 'c2'], ['Mueren', 'su vida acaba', 'c4']], d: 10 },
  { t: 'text', head: 'No vivos', body: 'Piedra, coche, mesa.', d: 9, try: 1, tryq: '¿Una seta está viva?' },
  E(['Nacer', 'Crecer', 'Cuidar']) ],
  { after: 2, q: '¿Cuál es un ser vivo?', o: ['un árbol', 'una piedra', 'un coche', 'una silla'], a: 0, why: 'Nace y crece.' }),
R('c1p-t3-animales', 3, 'Animales', 'Cómo son', [
  { t: 'title', kick: 'TEMA 3', text: 'Animales', sub: 'domésticos y salvajes', d: 6, say: 'Tema tres. Los animales.' },
  { t: 'table', head: 'Se mueven', rows: [['Vuelan', 'pájaros'], ['Nadan', 'peces', 'c2'], ['Reptan', 'serpientes', 'c4']], d: 10 },
  { t: 'text', head: 'Comen', body: 'Herbívoros, carnívoros, omnívoros.', d: 9, try: 1, tryq: '¿Cómo nace una gallina?' },
  E(['Domésticos', 'Salvajes', 'Comida']) ],
  { after: 2, q: 'El perro es…', o: ['doméstico', 'salvaje', 'una planta', 'un pez'], a: 0, why: 'Vive con nosotros.' }),
R('c1p-t4-plantas', 4, 'Plantas', 'Raíz, tallo, hojas', [
  { t: 'title', kick: 'TEMA 4', text: 'Plantas', sub: 'qué necesitan', d: 6, say: 'Tema cuatro. Las plantas.' },
  { t: 'table', head: 'Partes', rows: [['Raíz', 'bebe agua'], ['Tallo', 'sostiene', 'c2'], ['Hojas', 'fabrican alimento', 'c4']], d: 10 },
  { t: 'text', head: 'Necesitan', body: 'Agua, luz, tierra y aire.', d: 9, try: 1, tryq: '¿Dónde están las semillas?' },
  E(['Partes', 'Necesidades', 'Tipos']) ],
  { after: 2, q: 'Sin luz, la planta…', o: ['se pone mustia', 'crece más', 'da fruta', 'no cambia'], a: 0, why: 'Necesita luz.' }),
R('c1p-t5-cuerpo', 5, 'Cuerpo', 'Los sentidos', [
  { t: 'title', kick: 'TEMA 5', text: 'Mi cuerpo', sub: 'y los sentidos', d: 6, say: 'Tema cinco. Mi cuerpo y los sentidos.' },
  { t: 'table', head: 'Sentidos', rows: [['Vista', 'ojos'], ['Oído', 'orejas', 'c2'], ['Tacto', 'piel', 'c4']], d: 10 },
  { t: 'text', head: 'Cuerpo', body: 'Cabeza, tronco y extremidades.', d: 9, try: 1, tryq: '¿Con qué hueles?' },
  E(['Cuerpo', 'Sentidos', 'Cuidar']) ],
  { after: 2, q: 'El gusto está en…', o: ['la lengua', 'la nariz', 'la piel', 'los ojos'], a: 0, why: 'Sabores.' }),
R('c1p-t6-salud', 6, 'Salud', 'Crecer sano', [
  { t: 'title', kick: 'TEMA 6', text: 'Comer bien', sub: 'y crecer sano', d: 6, say: 'Tema seis. Comer bien y crecer sano.' },
  { t: 'table', head: 'Comer', rows: [['Mucho', 'fruta y verdura'], ['Bastante', 'legumbres, pescado', 'c2'], ['Poco', 'chucherías', 'c4']], d: 10 },
  { t: 'text', head: 'Hábitos', body: 'Manos, dientes, dormir y jugar.', d: 9, try: 1, tryq: '¿Cuál es la mejor bebida?' },
  E(['Comida', 'Higiene', 'Descanso']) ],
  { after: 2, q: 'Antes de comer…', o: ['me lavo las manos', 'juego con tierra', 'nada', 'toco al perro'], a: 0, why: 'Higiene.' }),
R('c1p-t7-materiales', 7, 'Materiales', 'Madera, metal…', [
  { t: 'title', kick: 'TEMA 7', text: 'Materiales', sub: 'y el agua', d: 6, say: 'Tema siete. Los materiales y el agua.' },
  { t: 'table', head: 'Agua', rows: [['Sólida', 'hielo'], ['Líquida', 'grifo', 'c2'], ['Gas', 'vapor', 'c4']], d: 10 },
  { t: 'text', head: 'Reciclar', body: 'Amarillo, azul y verde.', d: 9, try: 1, tryq: '¿De qué es una ventana?' },
  E(['Materiales', 'Agua', 'Reciclar']) ],
  { after: 2, q: 'El vidrio va al…', o: ['verde', 'azul', 'amarillo', 'gris'], a: 0, why: 'Contenedor de vidrio.' }),
R('c1p-t8-maquinas', 8, 'Máquinas', 'En casa', [
  { t: 'title', kick: 'TEMA 8', text: 'Máquinas', sub: 'y seguridad', d: 6, say: 'Tema ocho. Objetos y máquinas.' },
  { t: 'table', head: 'Máquinas', rows: [['Lavadora', 'lava'], ['Nevera', 'enfría', 'c2'], ['Horno', 'calienta', 'c4']], d: 10 },
  { t: 'text', head: 'Imanes', body: 'Atraen el hierro.', d: 9, try: 1, tryq: '¿Atrae un imán un clip?' },
  E(['Máquinas', 'Seguridad', 'Imanes']) ],
  { after: 2, q: 'Con los enchufes…', o: ['no se juega', 'se mete el dedo', 'se tocan mojados', 'se juega'], a: 0, why: 'Peligro.' }),
R('c1p-t9-robot', 9, 'Robots', 'Programar', [
  { t: 'title', kick: 'TEMA 9', text: 'Robots', sub: 'órdenes en orden', d: 6, say: 'Tema nueve. Programamos un robot.' },
  { t: 'table', head: 'Órdenes', rows: [['Avanza', 'un paso'], ['Gira izquierda', 'cuarto de vuelta', 'c2'], ['Gira derecha', 'cuarto de vuelta', 'c4']], d: 10 },
  { t: 'text', head: 'Depurar', body: 'Busco el error y lo arreglo.', d: 9, try: 1, tryq: '¿Girar mueve al robot de casilla?' },
  E(['Secuencia', 'Girar', 'Depurar']) ],
  { after: 2, q: 'Un programa es…', o: ['una lista de órdenes', 'un dibujo', 'un juguete', 'una canción'], a: 0, why: 'En orden.' }),
R('c1p-t10-cielo', 10, 'Cielo', 'Día y noche', [
  { t: 'title', kick: 'TEMA 10', text: 'El cielo', sub: 'y el tiempo', d: 6, say: 'Tema diez. El cielo y el tiempo.' },
  { t: 'table', head: 'Cielo', rows: [['Día', 'Sol'], ['Noche', 'Luna y estrellas', 'c2'], ['Tierra', 'redonda', 'c4']], d: 10 },
  { t: 'text', head: 'Tiempo', body: 'Soleado, nublado, lluvioso, ventoso.', d: 9, try: 1, tryq: '¿Qué te pones si llueve?' },
  E(['Día', 'Noche', 'Tiempo']) ],
  { after: 2, q: 'De noche vemos…', o: ['la Luna', 'el Sol', 'el arcoíris', 'nada'], a: 0, why: 'Y las estrellas.' }),
R('c1p-t11-localidad', 11, 'Localidad', 'Mi entorno', [
  { t: 'title', kick: 'TEMA 11', text: 'Mi localidad', sub: 'casa, cole y calle', d: 6, say: 'Tema once. Mi casa, mi cole y mi localidad.' },
  { t: 'table', head: 'Entorno', rows: [['Casa', 'familia'], ['Colegio', 'aprender', 'c2'], ['Localidad', 'pueblo o ciudad', 'c4']], d: 10 },
  { t: 'text', head: 'Semáforo', body: 'Rojo paro, verde cruzo mirando.', d: 9, try: 1, tryq: '¿Por dónde se cruza la calle?' },
  E(['Localidad', 'Oficios', 'Calle']) ],
  { after: 2, q: 'El muñeco verde significa…', o: ['cruzo con cuidado', 'corro', 'paro', 'nada'], a: 0, why: 'Mirando a los lados.' }),
R('c1p-t12-tiempo', 12, 'Tiempo', 'Antes y ahora', [
  { t: 'title', kick: 'TEMA 12', text: 'El tiempo', sub: 'antes y ahora', d: 6, say: 'Tema doce. El paso del tiempo.' },
  { t: 'table', head: 'Etapas', rows: [['Bebé', 'leche'], ['Niño', 'cole', 'c2'], ['Adulto', 'trabajo', 'c4'], ['Mayor', 'historias', 'c5']], d: 10 },
  { t: 'text', head: 'Antes y ahora', body: 'Antes, cartas; ahora, mensajes.', d: 9, try: 1, tryq: '¿Qué hiciste ayer?' },
  E(['Ayer', 'Hoy', 'Mañana']) ],
  { after: 2, q: 'Lo que pasó ayer es…', o: ['pasado', 'futuro', 'presente', 'nunca'], a: 0, why: 'Ya pasó.' })
];
})();
