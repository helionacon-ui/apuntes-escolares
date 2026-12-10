/* Reels de Lengua Castellana y Literatura (2.º de Primaria). Un reel por tema, de un minuto más o menos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('l2p-t1-hablar', 1, 'Comunicación', 'Hablar y escuchar', [
  { t: 'title', kick: 'TEMA 1', text: 'Hablamos', sub: 'y escuchamos', d: 6, say: 'Tema uno. Hablamos y escuchamos.' },
  { t: 'table', head: 'Palabras amables', rows: [['Hola', 'al llegar'], ['Por favor', 'al pedir', 'c2'], ['Gracias', 'al recibir', 'c4']], d: 10 },
  { t: 'text', head: 'Turno', body: 'Escucho y espero mi turno.', d: 9, try: 1, tryq: '¿Qué dices al irte?' },
  E(['Emisor', 'Receptor', 'Respeto']) ],
  { after: 2, q: 'Para hablar en clase…', o: ['levanto la mano', 'grito', 'interrumpo', 'me voy'], a: 0, why: 'Pido el turno.' }),
R('l2p-t2-letras', 2, 'Letras', 'El abecedario', [
  { t: 'title', kick: 'TEMA 2', text: 'Las letras', sub: 'y el abecedario', d: 6, say: 'Tema dos. Las letras y el abecedario.' },
  { t: 'table', head: 'Vocales', rows: [['a e i o u', 'suenan solas'], ['Consonantes', 'b, c, d, f…', 'c2'], ['27', 'letras', 'c4']], d: 10 },
  { t: 'text', head: 'Parejas', body: 'ch, ll, rr, qu, gu.', d: 9, try: 1, tryq: '¿Qué letra va después de la ene?' },
  E(['Abecedario', 'Vocales', 'Consonantes']) ],
  { after: 2, q: '¿Cuál es una vocal?', o: ['o', 'm', 't', 's'], a: 0, why: 'a, e, i, o, u.' }),
R('l2p-t3-silabas', 3, 'Sílabas', 'Palmadas', [
  { t: 'title', kick: 'TEMA 3', text: 'Sílabas', sub: 'y palabras', d: 6, say: 'Tema tres. Las sílabas.' },
  { t: 'table', head: 'Palmadas', rows: [['sol', '1'], ['ca-sa', '2', 'c2'], ['to-ma-te', '3', 'c4']], d: 10 },
  { t: 'text', head: 'Vocal', body: 'Cada sílaba tiene una vocal.', d: 9, try: 1, tryq: '¿Cuántas sílabas tiene pelota?' },
  E(['Contar', 'Juntar', 'Trabadas']) ],
  { after: 2, q: '¿Cuántas sílabas tiene «luna»?', o: ['2', '1', '3', '4'], a: 0, why: 'lu-na.' }),
R('l2p-t4-leer', 4, 'Leer', 'Leer bien', [
  { t: 'title', kick: 'TEMA 4', text: 'Leer', sub: 'y comprender', d: 6, say: 'Tema cuatro. Leer y comprender.' },
  { t: 'table', head: 'Preguntas', rows: [['¿Quién?', 'personajes'], ['¿Dónde?', 'lugar', 'c2'], ['¿Qué pasa?', 'historia', 'c4']], d: 10 },
  { t: 'text', head: 'Leer en voz alta', body: 'Despacio y parando en los puntos.', d: 9, try: 1, tryq: '¿Qué miras antes de leer?' },
  E(['Antes', 'Durante', 'Después']) ],
  { after: 2, q: 'En un punto…', o: ['paro un poco', 'grito', 'sigo sin parar', 'cierro el libro'], a: 0, why: 'Pausa.' }),
R('l2p-t5-escribir', 5, 'Escribir', 'Frases y notas', [
  { t: 'title', kick: 'TEMA 5', text: 'Escribimos', sub: 'frases y textos', d: 6, say: 'Tema cinco. Escribimos.' },
  { t: 'table', head: 'Textos', rows: [['Nota', 'mensaje corto'], ['Lista', 'una debajo de otra', 'c2'], ['Invitación', 'qué, cuándo, dónde', 'c4']], d: 10 },
  { t: 'text', head: 'Frase', body: 'Mayúscula al empezar, punto al acabar.', d: 9, try: 1, tryq: '¿Qué lleva una invitación?' },
  E(['Pienso', 'Escribo', 'Repaso']) ],
  { after: 2, q: 'Una frase empieza con…', o: ['mayúscula', 'punto', 'número', 'coma'], a: 0, why: 'Siempre.' }),
R('l2p-t6-nombres', 6, 'Nombres', 'Comunes y propios', [
  { t: 'title', kick: 'TEMA 6', text: 'Los nombres', sub: 'comunes y propios', d: 6, say: 'Tema seis. Los nombres.' },
  { t: 'table', head: 'Nombres', rows: [['Común', 'perro, ciudad'], ['Propio', 'Toby, Murcia', 'c2'], ['Plural', '-s o -es', 'c4']], d: 10 },
  { t: 'text', head: 'Mayúscula', body: 'Los nombres propios llevan mayúscula.', d: 9, try: 1, tryq: '¿Plural de flor?' },
  E(['Común', 'Propio', 'Género y número']) ],
  { after: 2, q: '¿Cuál es nombre propio?', o: ['Lorca', 'pueblo', 'río', 'niño'], a: 0, why: 'Una ciudad concreta.' }),
R('l2p-t7-palabras', 7, 'Palabras', 'Cómo es y qué hace', [
  { t: 'title', kick: 'TEMA 7', text: 'Palabras', sub: 'cómo es y qué hace', d: 6, say: 'Tema siete. Cómo son las cosas y qué hacemos.' },
  { t: 'table', head: 'Palabras', rows: [['Nombre', 'balón'], ['Cómo es', 'azul', 'c2'], ['Acción', 'rueda', 'c4']], d: 10 },
  { t: 'text', head: 'Tiempo', body: 'Ayer jugué, hoy juego, mañana jugaré.', d: 9, try: 1, tryq: '¿Es «saltar» una acción?' },
  E(['Adjetivo', 'Verbo', 'Tiempo']) ],
  { after: 2, q: '¿Qué palabra dice cómo es?', o: ['suave', 'gato', 'correr', 'casa'], a: 0, why: 'Describe.' }),
R('l2p-t8-frase', 8, 'Frase', 'Ordenar palabras', [
  { t: 'title', kick: 'TEMA 8', text: 'La frase', sub: 'en orden', d: 6, say: 'Tema ocho. La frase.' },
  { t: 'table', head: 'Signos', rows: [['.', 'contar'], ['¿ ?', 'preguntar', 'c2'], ['¡ !', 'exclamar', 'c4']], d: 10 },
  { t: 'text', head: 'Orden', body: '¿Quién? y ¿qué hace?', d: 9, try: 1, tryq: '¿Cómo se escribe «vienes» como pregunta?' },
  E(['Orden', 'Concordancia', 'Signos']) ],
  { after: 2, q: 'Para preguntar usamos…', o: ['¿ ?', '¡ !', '. .', ', ,'], a: 0, why: 'Al principio y al final.' }),
R('l2p-t9-palabras', 9, 'Vocabulario', 'Igual y contrario', [
  { t: 'title', kick: 'TEMA 9', text: 'Palabras', sub: 'nuevas', d: 6, say: 'Tema nueve. Palabras nuevas.' },
  { t: 'table', head: 'Juegos', rows: [['Sinónimo', 'igual'], ['Antónimo', 'contrario', 'c2'], ['Diminutivo', '-ito, -ico', 'c4']], d: 10 },
  { t: 'text', head: 'Familia', body: 'pan, panadero, panadería.', d: 9, try: 1, tryq: '¿Lo contrario de alto?' },
  E(['Sinónimos', 'Antónimos', 'Diccionario']) ],
  { after: 2, q: 'Antónimo de «frío»:', o: ['caliente', 'helado', 'agua', 'nieve'], a: 0, why: 'Contrario.' }),
R('l2p-t10-ortografia', 10, 'Ortografía', 'Sin faltas', [
  { t: 'title', kick: 'TEMA 10', text: 'Ortografía', sub: 'sin faltas', d: 6, say: 'Tema diez. Escribimos sin faltas.' },
  { t: 'table', head: 'Letras con truco', rows: [['ca co cu', 'casa'], ['que qui', 'queso', 'c2'], ['mp mb', 'campo', 'c4']], d: 10 },
  { t: 'text', head: 'rr', body: 'Entre vocales: perro.', d: 9, try: 1, tryq: '¿Cómo se escribe sombrero?' },
  E(['Mayúscula', 'qu y gu', 'r y rr']) ],
  { after: 2, q: '¿Cuál está bien escrita?', o: ['queso', 'keso', 'cueso', 'qeso'], a: 0, why: 'qu con e.' }),
R('l2p-t11-cuento', 11, 'Cuentos', 'Había una vez', [
  { t: 'title', kick: 'TEMA 11', text: 'Los cuentos', sub: 'principio, problema, final', d: 6, say: 'Tema once. Los cuentos.' },
  { t: 'table', head: 'Partes', rows: [['Principio', 'quién y dónde'], ['Problema', 'qué pasa', 'c2'], ['Final', 'se arregla', 'c4']], d: 10 },
  { t: 'text', head: 'Inventa', body: 'Personaje, lugar y problema.', d: 9, try: 1, tryq: '¿Cómo empiezan muchos cuentos?' },
  E(['Personajes', 'Lugar', 'Partes']) ],
  { after: 2, q: 'En el final…', o: ['se arregla el problema', 'aparecen los personajes', 'empieza todo', 'no pasa nada'], a: 0, why: 'Termina la historia.' }),
R('l2p-t12-poesia', 12, 'Poesía', 'Rimas y adivinanzas', [
  { t: 'title', kick: 'TEMA 12', text: 'Poesía', sub: 'y adivinanzas', d: 6, say: 'Tema doce. Poesías, adivinanzas y trabalenguas.' },
  { t: 'table', head: 'Juegos', rows: [['Rima', 'sol, caracol'], ['Adivinanza', 'pistas', 'c2'], ['Trabalenguas', 'decir rápido', 'c4']], d: 10 },
  { t: 'text', head: 'Versos', body: 'Líneas cortas que suenan bonito.', d: 9, try: 1, tryq: '¿Qué rima con ratón?' },
  E(['Rima', 'Adivinanzas', 'Canciones']) ],
  { after: 2, q: '¿Qué rima con «luna»?', o: ['cuna', 'sol', 'noche', 'estrella'], a: 0, why: 'Acaban igual.' })
];
})();
