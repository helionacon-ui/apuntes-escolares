/* Reels de Educación Artística (5.º de Primaria). Un reel por tema, de un minuto más o menos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('a5p-t1-mirar', 1, 'Mirar arte', 'Mira, describe, siente', [
  { t: 'title', kick: 'TEMA 1', text: 'Mirar el arte', sub: 'y el patrimonio de Murcia', d: 6, say: 'Tema uno. Mirar y disfrutar el arte.' },
  { t: 'table', head: 'Pasos', rows: [['1', 'mirar'], ['2', 'describir', 'c2'], ['3', 'sentir', 'c4'], ['4', 'opinar', 'c5']], d: 10 },
  { t: 'text', head: 'Salzillo', body: 'Escultor murciano del siglo XVIII.', d: 9, try: 1, tryq: '¿Qué arte es el Teatro Romano?' },
  E(['Las artes', 'Patrimonio', 'Mirar sin tocar']) ],
  { after: 2, q: 'En un museo…', o: ['miramos sin tocar', 'tocamos todo', 'corremos', 'gritamos'], a: 0, why: 'Así las obras duran.' }),
R('a5p-t2-lineas', 2, 'Lenguaje visual', 'Punto, línea y forma', [
  { t: 'title', kick: 'TEMA 2', text: 'Lenguaje visual', sub: 'punto, línea, forma, textura', d: 6, say: 'Tema dos. Punto, línea, forma y textura.' },
  { t: 'table', head: 'Líneas', rows: [['Horizontal', 'calma'], ['Diagonal', 'movimiento', 'c2'], ['Quebrada', 'nervio', 'c4']], d: 10 },
  { t: 'text', head: 'Tercios', body: 'Lo importante, en un cruce de líneas.', d: 9, try: 1, tryq: '¿La lija tiene textura visual o táctil?' },
  E(['Formas geométricas y orgánicas', 'Texturas', 'Composición']) ],
  { after: 2, q: 'Una línea quebrada transmite…', o: ['nervio', 'calma', 'silencio', 'frío'], a: 0, why: 'Como un rayo.' }),
R('a5p-t3-color', 3, 'Color', 'Mezclar colores', [
  { t: 'title', kick: 'TEMA 3', text: 'El color', sub: 'primarios y secundarios', d: 6, say: 'Tema tres. El color.' },
  { t: 'table', head: 'Mezclas', rows: [['Amarillo + rojo', 'naranja'], ['Amarillo + azul', 'verde', 'c2'], ['Rojo + azul', 'violeta', 'c4']], d: 10 },
  { t: 'text', head: 'Contraste', body: 'Azul y naranja: complementarios.', d: 9, try: 1, tryq: '¿El rojo es cálido o frío?' },
  E(['Primarios', 'Cálidos y fríos', 'Complementarios']) ],
  { after: 2, q: 'Amarillo + azul =', o: ['verde', 'naranja', 'violeta', 'gris'], a: 0, why: 'Secundario.' }),
R('a5p-t4-tecnicas', 4, 'Técnicas', 'Seco, húmedo y volumen', [
  { t: 'title', kick: 'TEMA 4', text: 'Técnicas', sub: 'y materiales', d: 6, say: 'Tema cuatro. Técnicas y materiales.' },
  { t: 'table', head: 'Técnicas', rows: [['Ceras', 'seca'], ['Acuarela', 'transparente', 'c2'], ['Témpera', 'cubre', 'c4'], ['Barro', 'modelado', 'c5']], d: 10 },
  { t: 'text', head: 'Truco', body: 'Cera blanca y acuarela encima: ¡magia!', d: 9, try: 1, tryq: '¿Qué técnica usarías para una máscara?' },
  E(['Secas y húmedas', 'Collage', 'Volumen y reciclaje']) ],
  { after: 2, q: '¿Qué técnica es transparente?', o: ['acuarela', 'témpera', 'cera', 'barro'], a: 0, why: 'Deja ver el papel.' }),
R('a5p-t5-imagen', 5, 'Imagen', 'Fotos y cómics', [
  { t: 'title', kick: 'TEMA 5', text: 'Fotografía y cómic', sub: 'planos y viñetas', d: 6, say: 'Tema cinco. Fotografía y cómic.' },
  { t: 'table', head: 'Planos', rows: [['General', 'el lugar'], ['Medio', 'cintura arriba', 'c2'], ['Primer plano', 'la cara', 'c4'], ['Detalle', 'un objeto', 'c5']], d: 10 },
  { t: 'text', head: 'Respeto', body: 'Pide permiso antes de publicar una foto.', d: 9, try: 1, tryq: '¿Qué es una onomatopeya?' },
  E(['Viñetas y bocadillos', 'Planos y ángulos', 'Autoría']) ],
  { after: 2, q: 'Para mostrar una emoción usas…', o: ['primer plano', 'plano general', 'picado', 'cartela'], a: 0, why: 'Se ve la cara.' }),
R('a5p-t6-animacion', 6, 'Animación', 'Imágenes que se mueven', [
  { t: 'title', kick: 'TEMA 6', text: 'Cine y animación', sub: 'fotograma a fotograma', d: 6, say: 'Tema seis. Cine y animación.' },
  { t: 'table', head: 'Fases', rows: [['Guion', 'la historia'], ['Storyboard', 'dibujos', 'c2'], ['Rodaje', 'grabar', 'c4'], ['Montaje', 'ordenar', 'c5']], d: 10 },
  { t: 'text', head: 'Cálculo', body: '12 fotos/s × 10 s = 120 fotos.', d: 9, try: 1, tryq: '¿Qué es el stop motion?' },
  E(['Fotogramas', 'Fases', 'Banda sonora']) ],
  { after: 2, q: 'El cine usa unos… fotogramas por segundo', o: ['24', '2', '100', '1'], a: 0, why: 'El ojo los une.' }),
R('a5p-t7-sonido', 7, 'Sonido', 'Cuatro cualidades', [
  { t: 'title', kick: 'TEMA 7', text: 'El sonido', sub: 'y sus cualidades', d: 6, say: 'Tema siete. El sonido y sus cualidades.' },
  { t: 'table', head: 'Cualidades', rows: [['Altura', 'agudo / grave'], ['Duración', 'largo / corto', 'c2'], ['Intensidad', 'forte / piano', 'c4'], ['Timbre', 'quién suena', 'c5']], d: 10 },
  { t: 'text', head: 'Oídos', body: 'Baja el volumen de los auriculares.', d: 9, try: 1, tryq: '¿Un silbato es agudo o grave?' },
  E(['Vibración', 'Cualidades', 'Salud auditiva']) ],
  { after: 2, q: '«Piano» significa…', o: ['suave', 'fuerte', 'agudo', 'rápido'], a: 0, why: 'Poca intensidad.' }),
R('a5p-t8-notas', 8, 'Partitura', 'Notas y figuras', [
  { t: 'title', kick: 'TEMA 8', text: 'Leer música', sub: 'notas y figuras', d: 6, say: 'Tema ocho. Notas y figuras musicales.' },
  { t: 'table', head: 'Figuras', rows: [['Redonda', '4'], ['Blanca', '2', 'c2'], ['Negra', '1', 'c4'], ['Corchea', '½', 'c5']], d: 10 },
  { t: 'text', head: 'Clave', body: 'Clave de sol: Sol en la segunda línea.', d: 9, try: 1, tryq: '¿Cuánto suman blanca + negra?' },
  E(['Pentagrama', 'Figuras', 'Silencios']) ],
  { after: 2, q: 'La negra dura…', o: ['1 tiempo', '2 tiempos', '4 tiempos', 'medio'], a: 0, why: 'Es la unidad.' }),
R('a5p-t9-ritmo', 9, 'Ritmo', 'Pulso y compás', [
  { t: 'title', kick: 'TEMA 9', text: 'Ritmo', sub: 'pulso, compás y tempo', d: 6, say: 'Tema nueve. Pulso, ritmo y compás.' },
  { t: 'table', head: 'Compases', rows: [['2/4', 'marcha'], ['3/4', 'vals, parranda', 'c2'], ['4/4', 'canciones', 'c4']], d: 10 },
  { t: 'text', head: 'Tempo', body: 'Lento, andante, allegro.', d: 9, try: 1, tryq: '¿Con qué marcas el pulso: pie o palmas?' },
  E(['Pulso', 'Ritmo', 'Compás']) ],
  { after: 2, q: 'El pulso fuerte es el…', o: ['primero', 'último', 'segundo', 'ninguno'], a: 0, why: 'Tras la barra.' }),
R('a5p-t10-instrumentos', 10, 'Instrumentos', 'Familias y voces', [
  { t: 'title', kick: 'TEMA 10', text: 'Voz e instrumentos', sub: 'familias y agrupaciones', d: 6, say: 'Tema diez. La voz y los instrumentos.' },
  { t: 'table', head: 'Familias', rows: [['Cuerda', 'violín, laúd'], ['Viento', 'flauta, trompeta', 'c2'], ['Percusión', 'tambor', 'c4']], d: 10 },
  { t: 'text', head: 'Voces', body: 'Soprano, contralto, tenor y bajo.', d: 9, try: 1, tryq: '¿La guitarra es de cuerda frotada o pulsada?' },
  E(['Familias', 'Voces', 'Bandas y coros']) ],
  { after: 2, q: 'La trompeta es de…', o: ['viento metal', 'cuerda', 'percusión', 'viento madera'], a: 0, why: 'Boquilla de metal.' }),
R('a5p-t11-folclore', 11, 'Folclore', 'Música de Murcia', [
  { t: 'title', kick: 'TEMA 11', text: 'Folclore', sub: 'música y danza de la Región', d: 6, say: 'Tema once. Música y danza de la Región de Murcia.' },
  { t: 'table', head: 'Tradiciones', rows: [['Cuadrillas', 'aguilandos'], ['Auroros', 'madrugada', 'c2'], ['La Unión', 'cante de las minas', 'c4'], ['Cartagena', 'trovo', 'c5']], d: 10 },
  { t: 'text', head: 'Baile', body: 'Parranda y jota: compás de tres.', d: 9, try: 1, tryq: '¿Qué instrumentos lleva una cuadrilla?' },
  E(['Tradición oral', 'Bailes', 'Fiestas']) ],
  { after: 2, q: 'El trovo es…', o: ['improvisar versos cantados', 'un baile', 'un tambor', 'un cuadro'], a: 0, why: 'Campo de Cartagena.' }),
R('a5p-t12-proyecto', 12, 'Proyecto', 'Creamos en grupo', [
  { t: 'title', kick: 'TEMA 12', text: 'Teatro y danza', sub: 'un proyecto en grupo', d: 6, say: 'Tema doce. Teatro, danza y proyecto artístico.' },
  { t: 'table', head: 'Fases', rows: [['Idea', 'lluvia de ideas'], ['Planificar', 'tareas', 'c2'], ['Crear', 'ensayar', 'c4'], ['Presentar', 'y valorar', 'c5']], d: 10 },
  { t: 'text', head: 'Escena', body: 'Habla alto, despacio y mira al público.', d: 9, try: 1, tryq: '¿Cómo muestras alegría sin hablar?' },
  E(['Expresión corporal', 'Teatro', 'Proyecto']) ],
  { after: 2, q: 'La última fase de un proyecto es…', o: ['valorar', 'buscar la idea', 'investigar', 'planificar'], a: 0, why: 'Para mejorar.' })
];
})();
