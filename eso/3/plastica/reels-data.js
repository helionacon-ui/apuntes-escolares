/* Reels de Educación Plástica, Visual y Audiovisual (3.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('pl3-t1-lenguaje', 1, 'Lenguaje visual', 'Dónde va cada cosa', [
  { t: 'title', kick: 'TEMA 1', text: 'Lenguaje visual', sub: 'Elementos y composición', d: 6, say: 'Tema uno. Lenguaje visual y composición.' },
  { t: 'table', head: 'Líneas', rows: [['Horizontal', 'calma'], ['Vertical', 'estabilidad'], ['Diagonal', 'movimiento', 'c4']], d: 10 },
  { t: 'text', head: 'Tercios', body: 'Divide el encuadre en 3 × 3. El motivo, en un cruce; el horizonte, en un tercio.', d: 10, try: 1, tryq: '¿Qué transmite una composición centrada?' },
  E(['Peso visual', 'Deja aire', 'Diagonal = acción']) ],
  { after: 2, q: 'Una composición centrada transmite…', o: ['movimiento', 'estabilidad', 'caos', 'velocidad'], a: 1, why: 'Es estática.' }),
R('pl3-t2-color', 2, 'Color', 'Luz y pigmento', [
  { t: 'title', kick: 'TEMA 2', text: 'El color', sub: 'Teoría y significado', d: 6, say: 'Tema dos. El color.' },
  { t: 'table', head: 'Síntesis', rows: [['Aditiva', 'RGB → blanco'], ['Sustractiva', 'CMY → negro', 'c4']], d: 10 },
  { t: 'text', head: 'Complementarios', body: 'Opuestos en el círculo: rojo y verde, azul y naranja, amarillo y violeta.', d: 10, try: 1, tryq: '¿Cuál es el complementario del azul?' },
  E(['Pantalla RGB', 'Imprenta CMYK', 'Cálidos avanzan']) ],
  { after: 2, q: 'El complementario del azul es…', o: ['verde', 'naranja', 'violeta', 'rojo'], a: 1, why: 'Opuesto en el círculo.' }),
R('pl3-t3-tecnicas', 3, 'Técnicas', 'Secas y húmedas', [
  { t: 'title', kick: 'TEMA 3', text: 'Técnicas', sub: 'Secas y húmedas', d: 6, say: 'Tema tres. Técnicas gráfico-plásticas.' },
  { t: 'table', head: 'Húmedas', rows: [['Acuarela', 'transparente'], ['Témpera', 'opaca'], ['Acrílico', 'seca rápido'], ['Óleo', 'seca lento', 'c4']], d: 11 },
  { t: 'text', head: 'Grafito', body: 'H es duro y claro; B, blando y oscuro.', d: 8, try: 1, tryq: '¿Qué lápiz usas para sombras oscuras?' },
  E(['Acuarela: de claro a oscuro', 'Papel grueso', 'Limpia los pinceles']) ],
  { after: 2, q: 'Para sombras muy oscuras:', o: ['2H', '6B', 'HB', '4H'], a: 1, why: 'B = blando.' }),
R('pl3-t4-estampacion', 4, 'Estampación', 'Una matriz, muchas copias', [
  { t: 'title', kick: 'TEMA 4', text: 'Estampación', sub: 'Grabado y collage', d: 6, say: 'Tema cuatro. Estampación y técnicas mixtas.' },
  { t: 'table', head: 'Tipos', rows: [['Relieve', 'linóleo, madera'], ['Hueco', 'metal'], ['Permeable', 'serigrafía', 'c4']], d: 10 },
  { t: 'text', head: 'Espejo', body: 'La estampa sale invertida: los textos se tallan al revés.', d: 9, try: 1, tryq: '¿Qué significa 3/20?' },
  E(['Gubia hacia fuera', 'Numera a lápiz', 'Monotipo: una copia']) ],
  { after: 2, q: '3/20 significa…', o: ['3 tintas', 'copia 3 de 20', '20 colores', '3 euros'], a: 1, why: 'Tirada numerada.' }),
R('pl3-t5-volumen', 5, 'Volumen', 'Luz que modela', [
  { t: 'title', kick: 'TEMA 5', text: 'Volumen', sub: 'Escultura, luz y sombra', d: 6, say: 'Tema cinco. Volumen, luz y sombra.' },
  { t: 'table', head: 'Claroscuro', rows: [['Luz', 'zona iluminada'], ['Sombra propia', 'en el objeto'], ['Sombra arrojada', 'sobre el suelo', 'c4']], d: 10 },
  { t: 'text', head: 'Escultura', body: 'Modelar añade, tallar quita, construir une. Salzillo, imaginero murciano.', d: 9, try: 1, tryq: 'Si la luz viene de la izquierda, ¿hacia dónde va la sombra?' },
  E(['Luz lateral = volumen', 'Sombra opuesta al foco', 'Bulto redondo']) ],
  { after: 2, q: 'Luz desde la izquierda → sombra arrojada…', o: ['a la izquierda', 'a la derecha', 'arriba', 'no hay'], a: 1, why: 'Opuesta al foco.' }),
R('pl3-t6-figura', 6, 'Figura', 'La cabeza como regla', [
  { t: 'title', kick: 'TEMA 6', text: 'Figura humana', sub: 'Canon y proporción', d: 6, say: 'Tema seis. La figura humana.' },
  { t: 'formula', label: 'Canon adulto', f: '≈ 8 cabezas', note: 'La mitad, en la cadera', d: 9 },
  { t: 'text', head: 'Rostro', body: 'Los ojos van a la mitad de la cabeza; entre ellos cabe otro ojo.', d: 9, try: 1, tryq: '¿Cuánto mide la cabeza de alguien de 176 cm con canon 8?' },
  E(['Encaja primero', 'Línea de acción', 'Ojos a la mitad']) ],
  { after: 2, q: '176 cm, canon 8 → cabeza de…', o: ['8 cm', '22 cm', '17,6 cm', '30 cm'], a: 1, why: '176 / 8.' }),
R('pl3-t7-perspectiva', 7, 'Perspectiva', 'Las vías se juntan', [
  { t: 'title', kick: 'TEMA 7', text: 'Perspectiva', sub: 'Representar el espacio', d: 6, say: 'Tema siete. La perspectiva.' },
  { t: 'table', head: 'Cónica', rows: [['Frontal', '1 punto de fuga'], ['Oblicua', '2 puntos de fuga'], ['Horizonte', 'altura de los ojos', 'c4']], d: 10 },
  { t: 'text', head: 'Aérea', body: 'Lo lejano se ve más claro, azulado y sin detalle.', d: 8, try: 1, tryq: '¿Cuántos puntos de fuga tiene una casa vista de esquina?' },
  E(['Verticales, verticales', 'Un solo horizonte', 'Isométrica sin PF']) ],
  { after: 2, q: 'Casa vista de esquina:', o: ['1 punto de fuga', '2 puntos de fuga', 'ninguno', '4'], a: 1, why: 'Cónica oblicua.' }),
R('pl3-t8-fotografia', 8, 'Fotografía', 'Pinta con luz', [
  { t: 'title', kick: 'TEMA 8', text: 'Fotografía', sub: 'Encuadre y exposición', d: 6, say: 'Tema ocho. Fotografía.' },
  { t: 'table', head: 'Exposición', rows: [['Diafragma', 'f pequeño, fondo borroso'], ['Velocidad', 'alta congela'], ['ISO', 'alto, más ruido', 'c4']], d: 11 },
  { t: 'text', head: 'Ética', body: 'Pide permiso antes de fotografiar o publicar a una persona.', d: 8, try: 1, tryq: '¿Qué velocidad usas para una carrera?' },
  E(['Hora dorada', 'Acércate, no hagas zoom', 'Derecho a la imagen']) ],
  { after: 2, q: 'Para congelar una carrera:', o: ['1/15 s', '1/1000 s', '1 s', '1/30 s'], a: 1, why: 'Velocidad alta.' }),
R('pl3-t9-digital', 9, 'Imagen digital', 'Píxeles y vectores', [
  { t: 'title', kick: 'TEMA 9', text: 'Imagen digital', sub: 'Y diseño gráfico', d: 6, say: 'Tema nueve. Imagen digital y diseño gráfico.' },
  { t: 'table', head: 'Formatos', rows: [['JPG', 'fotos, con pérdida'], ['PNG', 'transparente'], ['SVG', 'vectorial', 'c4']], d: 10 },
  { t: 'formula', label: 'Imprimir', f: 'píxeles / 300 = pulgadas', note: '1 pulgada = 2,54 cm', d: 9, try: 1, tryq: '¿En qué formato guardas un logotipo?' },
  E(['Logotipo vectorial', 'Jerarquía en carteles', 'Pocas tipografías']) ],
  { after: 2, q: 'Un logotipo se guarda mejor en…', o: ['JPG', 'SVG', 'GIF', 'MP4'], a: 1, why: 'Vectorial: escala sin perder.' }),
R('pl3-t10-audiovisual', 10, 'Audiovisual', 'Pensar en planos', [
  { t: 'title', kick: 'TEMA 10', text: 'Lenguaje audiovisual', sub: 'Planos, ángulos y montaje', d: 6, say: 'Tema diez. Lenguaje audiovisual.' },
  { t: 'table', head: 'Planos', rows: [['General', 'cuerpo entero'], ['Medio', 'hasta la cintura'], ['Primer plano', 'rostro'], ['Detalle', 'objeto', 'c4']], d: 11 },
  { t: 'text', head: 'Ángulos', body: 'Picado empequeñece, contrapicado engrandece.', d: 8, try: 1, tryq: '¿Cómo grabarías a un villano?' },
  E(['Storyboard antes', 'Cuida el raccord', 'Graba en horizontal']) ],
  { after: 2, q: 'Para que un villano impresione:', o: ['picado', 'contrapicado', 'cenital', 'plano detalle'], a: 1, why: 'Desde abajo engrandece.' }),
R('pl3-t11-animacion', 11, 'Animación', 'Dar vida a lo quieto', [
  { t: 'title', kick: 'TEMA 11', text: 'Animación', sub: 'Fotogramas y stop motion', d: 6, say: 'Tema once. Animación.' },
  { t: 'formula', label: 'Fotogramas', f: 'segundos × fps', note: '20 s a 12 fps = 240', d: 9 },
  { t: 'text', head: 'Principios', body: 'Estirar y encoger, anticipación, arcos, exageración.', d: 9, try: 1, tryq: '¿Qué haces antes de un salto?' },
  E(['Cámara fija', 'Pasos pequeños', 'Luz constante']) ],
  { after: 2, q: 'Antes de saltar, el personaje…', o: ['desaparece', 'se agacha (anticipación)', 'cambia de color', 'nada'], a: 1, why: 'Anticipación.' }),
R('pl3-t12-proyecto', 12, 'Proyecto', 'Tu obra', [
  { t: 'title', kick: 'TEMA 12', text: 'Arte contemporáneo', sub: 'Y proyecto artístico', d: 6, say: 'Tema doce. Arte contemporáneo y proyecto artístico.' },
  { t: 'table', head: 'Lenguajes', rows: [['Instalación', 'espacio'], ['Performance', 'acción'], ['Arte urbano', 'mural autorizado', 'c4']], d: 10 },
  { t: 'text', head: 'Proyecto', body: 'Idea, investigar, planificar, producir y exponer, citando referentes.', d: 9, try: 1, tryq: '¿Qué datos lleva una cartela?' },
  E(['Inspirarse no es copiar', 'Museos de la Región', 'Cartela completa']) ],
  { after: 2, q: 'Una cartela lleva…', o: ['solo el precio', 'autor, título, técnica, medidas y año', 'solo la firma', 'nada'], a: 1, why: 'Datos básicos de la obra.' })
];
})();
