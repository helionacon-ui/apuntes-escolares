/* Reels de Lengua Castellana y Literatura (4.º de Primaria). Un reel por tema, de un minuto más o menos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('l4p-t1-comunicacion', 1, 'Comunicación', '¿Quién dice qué?', [
  { t: 'title', kick: 'TEMA 1', text: 'La comunicación', sub: 'y las lenguas', d: 6, say: 'Tema uno. La comunicación y las lenguas.' },
  { t: 'table', head: 'Elementos', rows: [['Emisor', 'quien envía'], ['Mensaje', 'lo que se cuenta', 'c2'], ['Receptor', 'quien recibe', 'c4']], d: 10 },
  { t: 'text', head: 'Formal', body: 'Con amigos: ¡hola! Con desconocidos: buenos días.', d: 9, try: 1, tryq: '¿Cómo pedirías ayuda a una persona que no conoces?' },
  E(['Emisor y receptor', 'Verbal y no verbal', 'Todas las lenguas valen']) ],
  { after: 2, q: 'Un guiño es comunicación…', o: ['no verbal', 'escrita', 'formal', 'oral'], a: 0, why: 'No usa palabras.' }),
R('l4p-t2-hablar', 2, 'Hablar', 'Habla y escucha', [
  { t: 'title', kick: 'TEMA 2', text: 'Hablar y escuchar', sub: 'cada uno en su turno', d: 6, say: 'Tema dos. Hablar y escuchar.' },
  { t: 'table', head: 'Exposición', rows: [['Inicio', 'saludo y tema'], ['Desarrollo', 'las ideas', 'c2'], ['Final', 'resumen y gracias', 'c4']], d: 10 },
  { t: 'text', head: 'Contar', body: 'Primero, después y al final.', d: 9, try: 1, tryq: '¿Qué haces si quieres hablar en clase?' },
  E(['Escucha mirando', 'Espera tu turno', 'Habla claro']) ],
  { after: 2, q: 'Para hablar en clase…', o: ['levanto la mano', 'grito', 'interrumpo', 'me doy la vuelta'], a: 0, why: 'Así todos se oyen.' }),
R('l4p-t3-leer', 3, 'Leer', 'Entender lo que lees', [
  { t: 'title', kick: 'TEMA 3', text: 'Leer y comprender', sub: 'antes, durante y después', d: 6, say: 'Tema tres. Leer y comprender.' },
  { t: 'table', head: 'Preguntas', rows: [['Literal', 'está escrita'], ['Inferencia', 'se deduce', 'c2'], ['Opinión', 'lo que pienso', 'c4']], d: 10 },
  { t: 'text', head: 'Pistas', body: 'Botas de agua y paraguas: va a llover.', d: 9, try: 1, tryq: '¿Qué es la idea principal?' },
  E(['Mira el título', 'Lee despacio', 'Cuéntalo en tres frases']) ],
  { after: 2, q: 'En una coma hacemos…', o: ['una pausa corta', 'una pausa larga', 'una pregunta', 'nada'], a: 0, why: 'En el punto, la pausa es más larga.' }),
R('l4p-t4-escribir', 4, 'Escribir', 'Narrar y describir', [
  { t: 'title', kick: 'TEMA 4', text: 'Escribir textos', sub: 'paso a paso', d: 6, say: 'Tema cuatro. Narrar, describir e instruir.' },
  { t: 'table', head: 'Pasos', rows: [['1', 'pensar'], ['2', 'borrador', 'c2'], ['3', 'revisar', 'c4'], ['4', 'pasar a limpio', 'c5']], d: 10 },
  { t: 'text', head: 'Describir', body: 'Mi perro es pequeño, marrón y juguetón.', d: 9, try: 1, tryq: '¿Qué tipo de texto es una receta?' },
  E(['Narrar: qué pasó', 'Describir: cómo es', 'Instruir: cómo se hace']) ],
  { after: 2, q: 'Una receta es un texto…', o: ['instructivo', 'narrativo', 'poético', 'teatral'], a: 0, why: 'Da pasos ordenados.' }),
R('l4p-t5-carta', 5, 'Carta y noticia', 'Escribe una carta', [
  { t: 'title', kick: 'TEMA 5', text: 'Cartas y noticias', sub: 'y el correo electrónico', d: 6, say: 'Tema cinco. Cartas, correos y noticias.' },
  { t: 'table', head: 'Carta', rows: [['Fecha', 'arriba'], ['Saludo', 'Querida abuela:', 'c2'], ['Cuerpo', 'lo que cuento', 'c4'], ['Despedida y firma', 'al final', 'c5']], d: 10 },
  { t: 'text', head: 'Noticia', body: 'Qué, quién, dónde, cuándo y por qué.', d: 9, try: 1, tryq: '¿Qué es el titular?' },
  E(['Partes de la carta', 'Asunto del correo', 'Internet con un adulto']) ],
  { after: 2, q: 'En internet nunca das…', o: ['tu dirección', 'las gracias', 'una opinión educada', 'un saludo'], a: 0, why: 'Es un dato personal.' }),
R('l4p-t6-sustantivo', 6, 'Palabras', 'Nombres y adjetivos', [
  { t: 'title', kick: 'TEMA 6', text: 'Clases de palabras', sub: 'sustantivo, adjetivo y más', d: 6, say: 'Tema seis. Sustantivo, adjetivo, determinante y pronombre.' },
  { t: 'table', head: 'Mi perro pequeño', rows: [['Mi', 'determinante'], ['perro', 'sustantivo', 'c2'], ['pequeño', 'adjetivo', 'c4']], d: 10 },
  { t: 'text', head: 'Pronombre', body: 'Ana vino. Ella trajo la pelota.', d: 9, try: 1, tryq: '¿Es «Lorca» un nombre común o propio?' },
  E(['Común y propio', 'Género y número', 'Pronombres personales']) ],
  { after: 2, q: 'En «la casa blanca», «blanca» es…', o: ['un adjetivo', 'un sustantivo', 'un verbo', 'un pronombre'], a: 0, why: 'Dice cómo es la casa.' }),
R('l4p-t7-verbo', 7, 'Verbo', 'Ayer, hoy y mañana', [
  { t: 'title', kick: 'TEMA 7', text: 'El verbo', sub: 'acciones en el tiempo', d: 6, say: 'Tema siete. El verbo.' },
  { t: 'table', head: 'Tiempos', rows: [['Pasado', 'ayer salté'], ['Presente', 'hoy salto', 'c2'], ['Futuro', 'mañana saltaré', 'c4']], d: 10 },
  { t: 'text', head: 'Conjugaciones', body: '-ar, -er, -ir: cantar, comer, vivir.', d: 9, try: 1, tryq: '¿De qué conjugación es «beber»?' },
  E(['Infinitivo', 'Persona y número', 'Pasado, presente, futuro']) ],
  { after: 2, q: '«Comeremos» está en…', o: ['futuro', 'pasado', 'presente', 'infinitivo'], a: 0, why: 'Es algo que pasará.' }),
R('l4p-t8-oracion', 8, 'Oración', 'Sujeto y predicado', [
  { t: 'title', kick: 'TEMA 8', text: 'La oración', sub: 'sujeto y predicado', d: 6, say: 'Tema ocho. La oración.' },
  { t: 'table', head: 'Las gaviotas vuelan', rows: [['Sujeto', 'las gaviotas'], ['Predicado', 'vuelan sobre el puerto', 'c2']], d: 10 },
  { t: 'text', head: 'Concordancia', body: 'Los niños juegan. El niño juega.', d: 9, try: 1, tryq: '¿Qué pregunta haces al verbo para hallar el sujeto?' },
  E(['¿Quién? → sujeto', 'Concordancia', 'Cuatro clases de oraciones']) ],
  { after: 2, q: '«Cierra la puerta» es una oración…', o: ['imperativa', 'interrogativa', 'exclamativa', 'enunciativa'], a: 0, why: 'Da una orden.' }),
R('l4p-t9-vocabulario', 9, 'Vocabulario', 'Familias de palabras', [
  { t: 'title', kick: 'TEMA 9', text: 'Vocabulario', sub: 'y diccionario', d: 6, say: 'Tema nueve. Vocabulario y diccionario.' },
  { t: 'table', head: 'Relaciones', rows: [['Sinónimos', 'contento, alegre'], ['Antónimos', 'alto, bajo', 'c2'], ['Familia', 'mar, marinero', 'c4']], d: 10 },
  { t: 'text', head: 'Diccionario', body: 'Busca «corrí» como «correr».', d: 9, try: 1, tryq: '¿Qué prefijo convierte «hacer» en su contrario?' },
  E(['Prefijos y sufijos', 'Palabras compuestas', 'Orden alfabético']) ],
  { after: 2, q: '«Salvavidas» es una palabra…', o: ['compuesta', 'con prefijo', 'esdrújula', 'propia'], a: 0, why: 'Une salva y vidas.' }),
R('l4p-t10-ortografia', 10, 'Ortografía', '¿Lleva tilde?', [
  { t: 'title', kick: 'TEMA 10', text: 'Ortografía', sub: 'tildes y letras', d: 6, say: 'Tema diez. Ortografía.' },
  { t: 'table', head: 'Tilde', rows: [['Agudas', 'en n, s o vocal'], ['Llanas', 'si no acaban así', 'c2'], ['Esdrújulas', 'siempre', 'c4']], d: 10 },
  { t: 'text', head: 'm antes de p y b', body: 'campo, tambor, también.', d: 9, try: 1, tryq: '¿Lleva tilde «arbol»?' },
  E(['Sílaba tónica', 'Reglas de la tilde', 'Mayúscula tras el punto']) ],
  { after: 2, q: '«Teléfono» es…', o: ['esdrújula', 'aguda', 'llana', 'monosílaba'], a: 0, why: 'te-LÉ-fo-no.' }),
R('l4p-t11-relatos', 11, 'Relatos', 'Érase una vez', [
  { t: 'title', kick: 'TEMA 11', text: 'Cuentos y fábulas', sub: 'y leyendas', d: 6, say: 'Tema once. Cuentos, fábulas y leyendas.' },
  { t: 'table', head: 'Partes', rows: [['Planteamiento', 'quién y dónde'], ['Nudo', 'el problema', 'c2'], ['Desenlace', 'cómo termina', 'c4']], d: 10 },
  { t: 'text', head: 'Fábula', body: 'Animales que hablan y una moraleja.', d: 9, try: 1, tryq: '¿Dónde va lo que dice un personaje de cómic?' },
  E(['Narrador y personajes', 'Moraleja', 'Leyendas de nuestra tierra']) ],
  { after: 2, q: 'El problema del cuento aparece en…', o: ['el nudo', 'el planteamiento', 'el desenlace', 'el título'], a: 0, why: 'Es la parte central.' }),
R('l4p-t12-poesia', 12, 'Poesía', 'Versos y rimas', [
  { t: 'title', kick: 'TEMA 12', text: 'Poesía y teatro', sub: 'y tradición oral', d: 6, say: 'Tema doce. Poesía, teatro y tradición oral.' },
  { t: 'table', head: 'Poema', rows: [['Verso', 'cada línea'], ['Estrofa', 'grupo de versos', 'c2'], ['Rima', 'mismo final', 'c4']], d: 10 },
  { t: 'text', head: 'Teatro', body: 'Las acotaciones van entre paréntesis.', d: 9, try: 1, tryq: '¿Riman «luna» y «cuna»?' },
  E(['Comparación con «como»', 'Diálogo y acotaciones', 'Refranes y adivinanzas']) ],
  { after: 2, q: '«En abril, aguas mil» es…', o: ['un refrán', 'una adivinanza', 'una acotación', 'un trabalenguas'], a: 0, why: 'Es un dicho popular.' })
];
})();
