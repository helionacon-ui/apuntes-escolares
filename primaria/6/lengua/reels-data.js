/* Reels de Lengua Castellana y Literatura (6.º de Primaria). Un reel por tema, de un minuto más o menos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('l6p-t1-comunicacion', 1, 'Comunicación', '¿Quién dice qué?', [
  { t: 'title', kick: 'TEMA 1', text: 'La comunicación', sub: 'y las lenguas de España', d: 6, say: 'Tema uno. La comunicación y las lenguas.' },
  { t: 'table', head: 'Elementos', rows: [['Emisor', 'quien habla'], ['Receptor', 'quien escucha', 'c2'], ['Canal', 'por dónde viaja', 'c4']], d: 10 },
  { t: 'text', head: 'Registro', body: 'Con amigos, informal. Con el director, formal.', d: 9, try: 1, tryq: '¿Cómo pedirías la hora a un desconocido?' },
  E(['Seis elementos', 'Formal o informal', 'Todas las lenguas valen']) ],
  { after: 2, q: 'En una carta al alcalde, el registro es…', o: ['formal', 'informal', 'vulgar', 'da igual'], a: 0, why: 'Es un escrito oficial.' }),
R('l6p-t2-hablar', 2, 'Hablar', 'Habla, escucha, debate', [
  { t: 'title', kick: 'TEMA 2', text: 'Hablar y escuchar', sub: 'exposiciones y debates', d: 6, say: 'Tema dos. Hablar y escuchar.' },
  { t: 'table', head: 'Exposición', rows: [['Introducción', 'de qué hablo'], ['Desarrollo', 'las ideas', 'c2'], ['Conclusión', 'resumen', 'c4']], d: 10 },
  { t: 'text', head: 'Opinar', body: 'Idea, porque y un ejemplo.', d: 9, try: 1, tryq: '¿Qué palabra introduce una razón?' },
  E(['Guion con palabras clave', 'Escucha activa', 'Respeto en el debate']) ],
  { after: 2, q: 'En un debate se critican…', o: ['las ideas', 'las personas', 'los acentos', 'las ropas'], a: 0, why: 'Nunca a las personas.' }),
R('l6p-t3-leer', 3, 'Leer', 'Entender lo que lees', [
  { t: 'title', kick: 'TEMA 3', text: 'Leer y comprender', sub: 'antes, durante y después', d: 6, say: 'Tema tres. Leer y comprender.' },
  { t: 'table', head: 'Preguntas', rows: [['Literal', 'lo que dice'], ['Inferencia', 'lo que se deduce', 'c2'], ['Crítica', 'lo que opino', 'c4']], d: 10 },
  { t: 'text', head: 'Inferir', body: 'Paraguas mojado: está lloviendo.', d: 9, try: 1, tryq: '¿Qué es la idea principal?' },
  E(['Hipótesis', 'Idea principal', 'Resumen con tus palabras']) ],
  { after: 2, q: 'Un buen resumen…', o: ['usa tus palabras', 'copia el principio', 'lleva tu opinión', 'es más largo'], a: 0, why: 'Recoge lo esencial.' }),
R('l6p-t4-escribir', 4, 'Escribir', 'Borrador y revisión', [
  { t: 'title', kick: 'TEMA 4', text: 'Escribir textos', sub: 'paso a paso', d: 6, say: 'Tema cuatro. Escribir textos.' },
  { t: 'table', head: 'Pasos', rows: [['1', 'planificar'], ['2', 'borrador', 'c2'], ['3', 'revisar', 'c4'], ['4', 'pasar a limpio', 'c5']], d: 10 },
  { t: 'text', head: 'Narrar', body: 'Planteamiento, nudo y desenlace.', d: 9, try: 1, tryq: '¿Qué conector usarías para oponer dos ideas?' },
  E(['Tipos de texto', 'Párrafos', 'Conectores']) ],
  { after: 2, q: 'El nudo de una narración es…', o: ['el problema', 'el principio', 'el final', 'el título'], a: 0, why: 'La parte central.' }),
R('l6p-t5-medios', 5, 'Medios', 'Noticias y anuncios', [
  { t: 'title', kick: 'TEMA 5', text: 'Medios e internet', sub: 'informarse con cabeza', d: 6, say: 'Tema cinco. Los medios, la publicidad e internet.' },
  { t: 'table', head: 'Noticia', rows: [['Titular', 'llama la atención'], ['Entradilla', 'lo esencial', 'c2'], ['Cuerpo', 'los detalles', 'c4']], d: 10 },
  { t: 'text', head: 'Internet', body: 'No des datos personales. Duda de lo que no tiene fuente.', d: 9, try: 1, tryq: '¿Cómo sabes si un anuncio quiere venderte algo?' },
  E(['Seis preguntas', 'Opinión y publicidad', 'Fuentes fiables']) ],
  { after: 2, q: '«Creo que el parque es precioso» es…', o: ['una opinión', 'una información', 'publicidad', 'un titular'], a: 0, why: 'Dice lo que alguien piensa.' }),
R('l6p-t6-palabras', 6, 'Palabras', 'Cada palabra, un papel', [
  { t: 'title', kick: 'TEMA 6', text: 'Clases de palabras', sub: 'variables e invariables', d: 6, say: 'Tema seis. Las clases de palabras.' },
  { t: 'table', head: 'Mi perro corre', rows: [['Mi', 'determinante'], ['perro', 'sustantivo', 'c2'], ['corre', 'verbo', 'c4']], d: 10 },
  { t: 'text', head: 'Pronombre', body: 'Lucía vino. Ella trajo la pelota.', d: 9, try: 1, tryq: '¿Qué clase de palabra es «hacia»?' },
  E(['Sustantivo y adjetivo', 'Determinantes', 'Adverbios y preposiciones']) ],
  { after: 2, q: 'En «Llegó tarde», «tarde» es…', o: ['adverbio', 'sustantivo', 'verbo', 'conjunción'], a: 0, why: 'Dice cuándo.' }),
R('l6p-t7-verbo', 7, 'Verbo', 'Raíz y desinencia', [
  { t: 'title', kick: 'TEMA 7', text: 'El verbo', sub: 'persona, número, tiempo y modo', d: 6, say: 'Tema siete. El verbo.' },
  { t: 'table', head: 'Cantar', rows: [['Presente', 'canto'], ['Pasado', 'canté', 'c2'], ['Futuro', 'cantaré', 'c4']], d: 10 },
  { t: 'text', head: 'Cuidado', body: 'Se dice cantaste, no cantastes.', d: 9, try: 1, tryq: '¿Qué conjugación es «vivir»?' },
  E(['-ar, -er, -ir', 'Tres modos', 'Infinitivo, gerundio, participio']) ],
  { after: 2, q: '«Corriendo» es un…', o: ['gerundio', 'participio', 'infinitivo', 'imperativo'], a: 0, why: 'Acaba en -iendo.' }),
R('l6p-t8-oracion', 8, 'Oración', 'Sujeto y predicado', [
  { t: 'title', kick: 'TEMA 8', text: 'La oración', sub: 'sujeto y predicado', d: 6, say: 'Tema ocho. La oración.' },
  { t: 'table', head: 'Las gaviotas vuelan', rows: [['Sujeto', 'las gaviotas'], ['Predicado', 'vuelan', 'c4']], d: 10 },
  { t: 'text', head: 'Truco', body: 'Pregunta «¿quién?» al verbo.', d: 9, try: 1, tryq: '¿Cuál es el sujeto de «Me gustan las fresas»?' },
  E(['Con verbo es oración', 'Concordancia', 'Sujeto omitido']) ],
  { after: 2, q: 'El núcleo del predicado es…', o: ['el verbo', 'el sujeto', 'un adjetivo', 'la primera palabra'], a: 0, why: 'Siempre.' }),
R('l6p-t9-vocabulario', 9, 'Vocabulario', 'Familias y piezas', [
  { t: 'title', kick: 'TEMA 9', text: 'El vocabulario', sub: 'significados y formación', d: 6, say: 'Tema nueve. El vocabulario.' },
  { t: 'table', head: 'Relaciones', rows: [['Sinónimos', 'bonito, precioso'], ['Antónimos', 'frío, caliente', 'c2'], ['Familia', 'mar, marinero', 'c4']], d: 10 },
  { t: 'text', head: 'Prefijos', body: 'des-hacer, re-leer, im-posible.', d: 9, try: 1, tryq: '¿Qué significa «banco» en dos frases distintas?' },
  E(['Sinónimos y antónimos', 'Prefijos y sufijos', 'Diccionario']) ],
  { after: 2, q: 'Un sinónimo de «rápido» es…', o: ['veloz', 'lento', 'rapidez', 'raro'], a: 0, why: 'Significan lo mismo.' }),
R('l6p-t10-ortografia', 10, 'Ortografía', '¿Lleva tilde?', [
  { t: 'title', kick: 'TEMA 10', text: 'La ortografía', sub: 'tildes, letras y puntos', d: 6, say: 'Tema diez. La ortografía.' },
  { t: 'table', head: 'Tildes', rows: [['Agudas', 'vocal, n o s'], ['Llanas', 'las demás', 'c2'], ['Esdrújulas', 'siempre', 'c4']], d: 10 },
  { t: 'text', head: 'Ejemplo', body: 'can-CIÓN, ÁR-bol, PÁ-ja-ro.', d: 9, try: 1, tryq: '¿Lleva tilde «examen»?' },
  E(['Sílaba tónica', 'b/v, g/j, h', 'Punto y coma']) ],
  { after: 2, q: '¿Qué palabra está bien escrita?', o: ['lápiz', 'cancíon', 'exámen', 'relój'], a: 0, why: 'Llana acabada en -z.' }),
R('l6p-t11-relatos', 11, 'Relatos', 'Cuentos y teatro', [
  { t: 'title', kick: 'TEMA 11', text: 'Cuentos y teatro', sub: 'contar historias', d: 6, say: 'Tema once. Cuentos, leyendas y teatro.' },
  { t: 'table', head: 'Géneros', rows: [['Fábula', 'moraleja'], ['Leyenda', 'realidad y fantasía', 'c2'], ['Teatro', 'diálogo y acotaciones', 'c4']], d: 10 },
  { t: 'text', head: 'Narrador', body: '«Yo vi»: primera persona. «Ella vio»: tercera.', d: 9, try: 1, tryq: '¿Para qué sirven las acotaciones?' },
  E(['Planteamiento, nudo, desenlace', 'Personajes', 'Representar']) ],
  { after: 2, q: 'La moraleja aparece en…', o: ['la fábula', 'la noticia', 'la receta', 'el diccionario'], a: 0, why: 'Es la enseñanza final.' }),
R('l6p-t12-poesia', 12, 'Poesía', 'Versos y refranes', [
  { t: 'title', kick: 'TEMA 12', text: 'Poesía y tradición', sub: 'rima, versos y trovo', d: 6, say: 'Tema doce. La poesía y la tradición oral.' },
  { t: 'table', head: 'Rima', rows: [['Consonante', 'camión, canción'], ['Asonante', 'playa, casa', 'c2']], d: 10 },
  { t: 'text', head: 'Trovo', body: 'Versos improvisados en el Campo de Cartagena.', d: 9, try: 1, tryq: '¿Qué recurso es «la luna nos mira»?' },
  E(['Verso y estrofa', 'Comparación y personificación', 'Refranes y romances']) ],
  { after: 2, q: '«Tus ojos son como el mar» es una…', o: ['comparación', 'personificación', 'rima', 'estrofa'], a: 0, why: 'Usa «como».' })
];
})();
