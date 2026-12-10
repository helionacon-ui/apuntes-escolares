/* Reels de Educación Artística (1.º de Primaria). Un reel por tema, de un minuto más o menos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('a1p-t1-arte', 1, 'Arte', 'Mirar y escuchar', [
  { t: 'title', kick: 'TEMA 1', text: 'El arte', sub: 'mirar y escuchar', d: 6, say: 'Tema uno. Miramos y escuchamos el arte.' },
  { t: 'table', head: 'Tipos', rows: [['Pintura', 'colores'], ['Escultura', 'volumen', 'c2'], ['Música', 'sonidos', 'c4']], d: 10 },
  { t: 'text', head: 'Museo', body: 'Mirar sin tocar.', d: 9, try: 1, tryq: '¿Qué te hace sentir un cuadro?' },
  E(['Mirar', 'Sentir', 'Respetar']) ],
  { after: 2, q: 'En un museo…', o: ['miro sin tocar', 'corro', 'grito', 'toco todo'], a: 0, why: 'Normas.' }),
R('a1p-t2-lineas', 2, 'Líneas', 'Punto, línea, forma', [
  { t: 'title', kick: 'TEMA 2', text: 'Líneas', sub: 'y formas', d: 6, say: 'Tema dos. Punto, línea y forma.' },
  { t: 'table', head: 'Líneas', rows: [['Recta', 'horizonte'], ['Curva', 'ola', 'c2'], ['Zigzag', 'rayo', 'c4']], d: 10 },
  { t: 'text', head: 'Textura', body: 'Suave, rugosa, lisa.', d: 9, try: 1, tryq: '¿Con qué línea dibujas el mar?' },
  E(['Punto', 'Línea', 'Forma']) ],
  { after: 2, q: 'Un rayo se dibuja…', o: ['en zigzag', 'recto', 'en espiral', 'con puntos'], a: 0, why: 'Picos.' }),
R('a1p-t3-color', 3, 'Color', 'Mezclar', [
  { t: 'title', kick: 'TEMA 3', text: 'Los colores', sub: 'primarios y mezclas', d: 6, say: 'Tema tres. Los colores.' },
  { t: 'table', head: 'Mezclas', rows: [['Amarillo + azul', 'verde'], ['Amarillo + rojo', 'naranja', 'c2'], ['Rojo + azul', 'morado', 'c4']], d: 10 },
  { t: 'text', head: 'Cálidos y fríos', body: 'Fuego cálido, agua fría.', d: 9, try: 1, tryq: '¿Qué aclara un color?' },
  E(['Primarios', 'Mezclas', 'Cálidos y fríos']) ],
  { after: 2, q: '¿Cuál es primario?', o: ['rojo', 'verde', 'naranja', 'morado'], a: 0, why: 'Amarillo, rojo, azul.' }),
R('a1p-t4-tecnicas', 4, 'Técnicas', 'Pintar y modelar', [
  { t: 'title', kick: 'TEMA 4', text: 'Técnicas', sub: 'pintar, pegar, modelar', d: 6, say: 'Tema cuatro. Técnicas.' },
  { t: 'table', head: 'Técnicas', rows: [['Ceras', 'sin agua'], ['Collage', 'recortar y pegar', 'c2'], ['Modelado', 'plastilina', 'c4']], d: 10 },
  { t: 'text', head: 'Reciclar', body: 'Cajas y tapones para crear.', d: 9, try: 1, tryq: '¿Cómo estampas con una patata?' },
  E(['Pintar', 'Collage', 'Reciclar']) ],
  { after: 2, q: 'Pegar papeles para una imagen es…', o: ['collage', 'modelado', 'acuarela', 'dibujo'], a: 0, why: 'Recortar y pegar.' }),
R('a1p-t5-comic', 5, 'Cómic', 'Viñetas', [
  { t: 'title', kick: 'TEMA 5', text: 'El cómic', sub: 'viñetas y bocadillos', d: 6, say: 'Tema cinco. Imágenes y cómic.' },
  { t: 'table', head: 'Cómic', rows: [['Viñeta', 'cuadro'], ['Bocadillo', 'lo que dicen', 'c2'], ['Nube', 'lo que piensan', 'c4']], d: 10 },
  { t: 'text', head: 'Onomatopeya', body: '¡BOOM! ¡PLAF! ZZZ.', d: 9, try: 1, tryq: '¿Cómo suena un timbre en un cómic?' },
  E(['Viñetas', 'Bocadillos', 'Sonidos']) ],
  { after: 2, q: '«¡RING!» es…', o: ['una onomatopeya', 'una viñeta', 'un título', 'un dibujo'], a: 0, why: 'Imita un sonido.' }),
R('a1p-t6-animacion', 6, 'Animación', 'Dibujos que se mueven', [
  { t: 'title', kick: 'TEMA 6', text: 'Animación', sub: 'dibujos que se mueven', d: 6, say: 'Tema seis. Dibujos que se mueven.' },
  { t: 'table', head: 'Animar', rows: [['1 dibujo', 'quieto'], ['Muchos', 'un poco distintos', 'c2'], ['Rápido', '¡se mueve!', 'c4']], d: 10 },
  { t: 'text', head: 'Stop motion', body: 'Plastilina foto a foto.', d: 9, try: 1, tryq: '¿Cómo harías botar una pelota en un cuaderno?' },
  E(['Dibujos', 'Rapidez', 'Stop motion']) ],
  { after: 2, q: 'Los dibujos animados son…', o: ['muchos dibujos seguidos', 'un dibujo', 'fotos quietas', 'cuadros'], a: 0, why: 'Rápidos.' }),
R('a1p-t7-sonido', 7, 'Sonido', 'Fuerte y suave', [
  { t: 'title', kick: 'TEMA 7', text: 'Sonidos', sub: 'y silencio', d: 6, say: 'Tema siete. Sonidos y silencio.' },
  { t: 'table', head: 'Sonidos', rows: [['Fuerte', 'suave'], ['Largo', 'corto', 'c2'], ['Agudo', 'grave', 'c4']], d: 10 },
  { t: 'text', head: 'Silencio', body: 'También es música.', d: 9, try: 1, tryq: '¿Un pajarito es agudo o grave?' },
  E(['Fuerte', 'Largo', 'Agudo']) ],
  { after: 2, q: 'Un trueno es…', o: ['fuerte', 'suave', 'silencio', 'corto siempre'], a: 0, why: 'Se oye mucho.' }),
R('a1p-t8-pulso', 8, 'Pulso', 'Latido', [
  { t: 'title', kick: 'TEMA 8', text: 'Pulso', sub: 'y ritmo', d: 6, say: 'Tema ocho. Pulso y ritmo.' },
  { t: 'table', head: 'Pulso', rows: [['Lento', 'andar despacio'], ['Normal', 'andar', 'c2'], ['Rápido', 'correr', 'c4']], d: 10 },
  { t: 'text', head: 'Ritmo', body: 'Palmas, pies, muslos y pitos.', d: 9, try: 1, tryq: 'Da palmas siguiendo el pulso.' },
  E(['Pulso', 'Tempo', 'Ritmo']) ],
  { after: 2, q: 'El pulso va…', o: ['siempre igual', 'a saltos', 'sin orden', 'parado'], a: 0, why: 'Regular.' }),
R('a1p-t9-voz', 9, 'Voz', 'Cantar', [
  { t: 'title', kick: 'TEMA 9', text: 'La voz', sub: 'y las canciones', d: 6, say: 'Tema nueve. La voz y las canciones.' },
  { t: 'table', head: 'Cantar', rows: [['Respiro', 'por la nariz'], ['Espalda', 'recta', 'c2'], ['Canto', 'sin gritar', 'c4']], d: 10 },
  { t: 'text', head: 'Canciones', body: 'Nanas, villancicos, aguilandos.', d: 9, try: 1, tryq: '¿Cómo cuidas tu voz?' },
  E(['Respirar', 'Coro', 'Tradición']) ],
  { after: 2, q: 'Un grupo que canta es…', o: ['un coro', 'una orquesta', 'un equipo', 'un cuadro'], a: 0, why: 'Cantan juntos.' }),
R('a1p-t10-instrumentos', 10, 'Instrumentos', 'Familias', [
  { t: 'title', kick: 'TEMA 10', text: 'Instrumentos', sub: 'percusión, cuerda, viento', d: 6, say: 'Tema diez. Los instrumentos.' },
  { t: 'table', head: 'Familias', rows: [['Percusión', 'golpear'], ['Cuerda', 'cuerdas', 'c2'], ['Viento', 'soplar', 'c4']], d: 10 },
  { t: 'text', head: 'Fabrica', body: 'Un bote con arroz es una maraca.', d: 9, try: 1, tryq: '¿De qué familia es la guitarra?' },
  E(['Percusión', 'Cuerda', 'Viento']) ],
  { after: 2, q: 'La flauta es de…', o: ['viento', 'cuerda', 'percusión', 'agua'], a: 0, why: 'Se sopla.' }),
R('a1p-t11-fiestas', 11, 'Fiestas', 'Mi tierra', [
  { t: 'title', kick: 'TEMA 11', text: 'Fiestas', sub: 'música y danza', d: 6, say: 'Tema once. Fiestas, música y danza de mi tierra.' },
  { t: 'table', head: 'Fiestas', rows: [['Bando de la Huerta', 'Murcia'], ['Carthagineses y Romanos', 'Cartagena', 'c2'], ['Caballos del Vino', 'Caravaca', 'c4']], d: 10 },
  { t: 'text', head: 'Bailes', body: 'Parrandas, jotas y corros.', d: 9, try: 1, tryq: '¿Qué fiesta hay en tu pueblo?' },
  E(['Fiestas', 'Cuadrillas', 'Bailes']) ],
  { after: 2, q: 'La parranda es…', o: ['un baile', 'un instrumento', 'una comida', 'un cuadro'], a: 0, why: 'Tradicional.' }),
R('a1p-t12-teatro', 12, 'Teatro', 'Títeres', [
  { t: 'title', kick: 'TEMA 12', text: 'Teatro', sub: 'y títeres', d: 6, say: 'Tema doce. Teatro y títeres.' },
  { t: 'table', head: 'Teatro', rows: [['Personaje', 'quién soy'], ['Voz y gestos', 'cómo actúo', 'c2'], ['Vestuario', 'disfraz', 'c4']], d: 10 },
  { t: 'text', head: 'Títeres', body: 'De guante, de hilos, de calcetín.', d: 9, try: 1, tryq: '¿Qué hacemos antes de la función?' },
  E(['Personaje', 'Títeres', 'Función']) ],
  { after: 2, q: 'Una marioneta se mueve con…', o: ['hilos', 'pilas', 'agua', 'viento'], a: 0, why: 'Desde arriba.' })
];
})();
