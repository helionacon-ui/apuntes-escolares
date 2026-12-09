/* Reels de Música (2.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('mu2-t1-sonido', 1, 'Sonido', 'Cuida tus oídos', [
  { t: 'title', kick: 'TEMA 1', text: 'El sonido', sub: 'Y la salud auditiva', d: 6, say: 'Tema uno. El sonido y la salud auditiva.' },
  { t: 'table', head: 'Cualidades', rows: [['Altura', 'Hz'], ['Intensidad', 'dB'], ['Duración', 's'], ['Timbre', 'armónicos', 'c4']], d: 10 },
  { t: 'text', head: 'Riesgo', body: 'Más de 85 dB durante mucho tiempo daña el oído. Cada 3 dB más, la mitad de tiempo.', d: 10, try: 1, tryq: '¿Cuánto suman dos motos de 90 dB?' },
  E(['Auriculares al 60 %', 'Tapones en conciertos', 'El oído no se regenera']) ],
  { after: 2, q: 'Dos motos de 90 dB suman…', o: ['180 dB', '93 dB', '90 dB', '100 dB'], a: 1, why: '+3 dB.' }),
R('mu2-t2-pentagrama', 2, 'Pentagrama', 'Leer notas', [
  { t: 'title', kick: 'TEMA 2', text: 'Pentagrama', sub: 'Notas y claves', d: 6, say: 'Tema dos. Pentagrama, notas y claves.' },
  { t: 'table', head: 'Clave de sol', rows: [['Líneas', 'Mi Sol Si Re Fa'], ['Espacios', 'Fa La Do Mi'], ['Do central', 'línea adicional', 'c4']], d: 10, try: 1, tryq: '¿Qué nota está en la 2.ª línea?' },
  { t: 'text', head: 'Alteraciones', body: 'Sostenido sube medio tono, bemol baja, becuadro anula.', d: 8 },
  E(['Se cuenta de abajo arriba', 'Arriba = agudo', 'Mi-Fa y Si-Do: semitono']) ],
  { after: 2, q: 'En clave de sol, la 2.ª línea es…', o: ['Sol', 'Mi', 'Si', 'La'], a: 0, why: 'Ahí nace la clave.' }),
R('mu2-t3-ritmo', 3, 'Ritmo', 'El latido de la música', [
  { t: 'title', kick: 'TEMA 3', text: 'Ritmo y compás', sub: 'Pulso, figuras y tempo', d: 6, say: 'Tema tres. Ritmo, compás y tempo.' },
  { t: 'table', head: 'Figuras', rows: [['Redonda', '4'], ['Blanca', '2'], ['Negra', '1'], ['Corchea', '½', 'c4']], d: 10 },
  { t: 'text', head: 'Compás', body: '2/4 marcha, 3/4 vals y parranda, 4/4 pop y rock, 6/8 compuesto.', d: 10, try: 1, tryq: '¿Cuánto dura una negra a 120 ppm?' },
  E(['Pulso ≠ ritmo', 'Puntillo: + la mitad', '6/8 se cuenta en dos']) ],
  { after: 2, q: 'A 120 ppm, una negra dura…', o: ['1 s', '0,5 s', '2 s', '0,25 s'], a: 1, why: '60 / 120.' }),
R('mu2-t4-armonia', 4, 'Armonía', 'Escalas y acordes', [
  { t: 'title', kick: 'TEMA 4', text: 'Escalas y acordes', sub: 'Melodía y armonía', d: 6, say: 'Tema cuatro. Escalas y acordes.' },
  { t: 'formula', label: 'Escala mayor', f: 'T T s T T T s', note: 'Do Re Mi Fa Sol La Si Do', d: 10 },
  { t: 'text', head: 'Tríada', body: 'Tónica, tercera y quinta. Do-Mi-Sol es Do mayor; La-Do-Mi, La menor.', d: 10, try: 1, tryq: '¿Qué acorde es Re-Fa-La?' },
  E(['Mi-Fa y Si-Do: semitono', 'Mayor luminoso, menor íntimo', 'I, IV y V']) ],
  { after: 2, q: 'Re-Fa-La es…', o: ['Re mayor', 'Re menor', 'Fa mayor', 'La menor'], a: 1, why: 'Tercera de 3 semitonos.' }),
R('mu2-t5-timbre', 5, 'Timbre', 'La voz de cada instrumento', [
  { t: 'title', kick: 'TEMA 5', text: 'Timbre', sub: 'Instrumentos y agrupaciones', d: 6, say: 'Tema cinco. Timbre, instrumentos y agrupaciones.' },
  { t: 'text', head: 'Armónicos', body: 'La fundamental marca la nota; los armónicos, el timbre.', d: 9 },
  { t: 'table', head: 'Familias', rows: [['Cuerda', 'violín, laúd'], ['Madera', 'flauta, saxo'], ['Metal', 'trompeta'], ['Percusión', 'timbales', 'c4']], d: 10, try: 1, tryq: '¿El saxofón es madera o metal?' },
  E(['Altura ≠ timbre', 'Saxo: madera', 'Cuadrillas: cuerda y percusión']) ],
  { after: 2, q: 'El saxofón es de…', o: ['metal', 'viento madera', 'cuerda', 'percusión'], a: 1, why: 'Lengüeta de caña.' }),
R('mu2-t6-forma', 6, 'Forma', 'Repetir y contrastar', [
  { t: 'title', kick: 'TEMA 6', text: 'Forma y textura', sub: 'Cómo se organiza la música', d: 6, say: 'Tema seis. Forma y textura.' },
  { t: 'table', head: 'Formas', rows: [['AB', 'binaria'], ['ABA', 'ternaria'], ['ABACA', 'rondó'], ['E e E e', 'estrofa-estribillo', 'c4']], d: 11 },
  { t: 'text', head: 'Textura', body: 'Monodía, melodía acompañada, homofonía y contrapunto.', d: 9, try: 1, tryq: '¿Qué textura tiene un cantautor con guitarra?' },
  E(['Letra nueva, sección nueva', 'A′ = A variada', 'Escucha quién lleva la melodía']) ],
  { after: 2, q: 'Voz y guitarra con acordes:', o: ['monodía', 'melodía acompañada', 'canon', 'homofonía'], a: 1, why: 'Melodía + acordes.' }),
R('mu2-t7-medieval', 7, 'Edad Media', 'De una voz a muchas', [
  { t: 'title', kick: 'TEMA 7', text: 'Edad Media', sub: 'Edad Media y Renacimiento', d: 6, say: 'Tema siete. Música en la Edad Media y el Renacimiento.' },
  { t: 'table', head: 'Texturas', rows: [['Gregoriano', 'monodia'], ['Organum', 'voz paralela'], ['Renacimiento', 'polifonía', 'c4']], d: 10, try: 1, tryq: '¿Quién reunió las Cantigas de Santa María?' },
  { t: 'text', head: 'Alfonso X', body: 'Las Cantigas: más de 400 canciones en galaicoportugués.', d: 8 },
  E(['Gregoriano: latín, a capela', 'Polifonía: varias voces', 'Victoria: polifonista español']) ],
  { after: 2, q: 'Las Cantigas se deben a…', o: ['Alfonso X', 'Bach', 'Mozart', 'Chopin'], a: 0, why: 'Siglo XIII.' }),
R('mu2-t8-barroco', 8, 'Barroco', 'Contrastes y adornos', [
  { t: 'title', kick: 'TEMA 8', text: 'Barroco', sub: '1600-1750', d: 6, say: 'Tema ocho. El Barroco.' },
  { t: 'table', head: 'Formas', rows: [['Ópera', 'Monteverdi'], ['Concierto', 'Vivaldi'], ['Fuga', 'Bach'], ['Oratorio', 'Händel', 'c4']], d: 10, try: 1, tryq: '¿Qué es el bajo continuo?' },
  { t: 'text', head: 'Bajo continuo', body: 'Una línea grave con acordes que acompaña toda la obra.', d: 8 },
  E(['Nace la ópera', 'Clave y órgano', 'Contraste fuerte/piano']) ],
  { after: 2, q: 'Las cuatro estaciones son de…', o: ['Vivaldi', 'Mozart', 'Chopin', 'Victoria'], a: 0, why: 'Barroco italiano.' }),
R('mu2-t9-clasicismo', 9, 'Clasicismo', 'Claridad y equilibrio', [
  { t: 'title', kick: 'TEMA 9', text: 'Clasicismo', sub: '1750-1820', d: 6, say: 'Tema nueve. El Clasicismo y la orquesta.' },
  { t: 'table', head: 'Orquesta', rows: [['Cuerda', 'violín, viola, chelo'], ['Madera', 'flauta, oboe'], ['Metal', 'trompa, trompeta'], ['Percusión', 'timbales', 'c4']], d: 10, try: 1, tryq: '¿Cuántos movimientos tiene una sinfonía?' },
  { t: 'text', head: 'Compositores', body: 'Haydn, Mozart y Beethoven.', d: 8 },
  E(['Melodías claras', 'Forma sonata', 'Aplaude al final']) ],
  { after: 2, q: 'Una sinfonía clásica tiene…', o: ['4 movimientos', '1 movimiento', '10 movimientos', '2 movimientos'], a: 0, why: 'Rápido, lento, minueto, rápido.' }),
R('mu2-t10-romanticismo', 10, 'Romanticismo', 'Sentimiento', [
  { t: 'title', kick: 'TEMA 10', text: 'Romanticismo', sub: 'Siglo XIX y XX', d: 6, say: 'Tema diez. Romanticismo, nacionalismos y siglo veinte.' },
  { t: 'table', head: 'Géneros', rows: [['Lied', 'Schubert'], ['Piano', 'Chopin'], ['Ópera', 'Verdi, Wagner'], ['Nacionalismo', 'Albéniz', 'c4']], d: 10, try: 1, tryq: '¿Qué es un lied?' },
  { t: 'text', head: 'Siglo XX', body: 'Impresionismo, vanguardias y música de cine.', d: 8 },
  E(['Emoción y libertad', 'Folclore propio', 'Todo se experimenta']) ],
  { after: 2, q: 'Un lied es…', o: ['una canción para voz y piano', 'una sinfonía', 'una danza', 'una ópera'], a: 0, why: 'Schubert compuso cientos.' }),
R('mu2-t11-folclore', 11, 'Folclore', 'Música de nuestra tierra', [
  { t: 'title', kick: 'TEMA 11', text: 'Folclore murciano', sub: 'Auroros, cuadrillas, parrandas', d: 6, say: 'Tema once. Música tradicional de la Región de Murcia.' },
  { t: 'table', head: 'Tradiciones', rows: [['Auroros', 'salves con campana'], ['Cuadrillas', 'cuerda y percusión'], ['Parranda', 'baile ternario', 'c4']], d: 11 },
  { t: 'text', head: 'Barranda', body: 'La Fiesta de las Cuadrillas reúne cada año a grupos de toda la Región.', d: 9, try: 1, tryq: '¿Qué cantan los auroros?' },
  E(['Transmisión oral', 'Laúd y bandurria', 'Patrimonio vivo']) ],
  { after: 2, q: 'Los auroros cantan…', o: ['rap', 'salves y despertadores', 'ópera', 'jazz'], a: 1, why: 'Al amanecer.' }),
R('mu2-t12-tecnologia', 12, 'Tecnología', 'Del micrófono al MP3', [
  { t: 'title', kick: 'TEMA 12', text: 'Música y tecnología', sub: 'Grabar y producir', d: 6, say: 'Tema doce. Audio digital y producción.' },
  { t: 'formula', label: 'Calidad CD', f: '44 100 Hz · 16 bits · 2 canales', note: 'unos 10,6 MB por minuto', d: 10 },
  { t: 'table', head: 'Formatos', rows: [['WAV', 'sin comprimir'], ['FLAC', 'sin pérdida'], ['MP3', 'con pérdida'], ['MIDI', 'notas, no sonido', 'c4']], d: 10, try: 1, tryq: '¿Un MIDI contiene sonido grabado?' },
  E(['Pistas separadas', 'Ecualizador y reverberación', 'MP3 → WAV no recupera calidad']) ],
  { after: 2, q: 'Un archivo MIDI contiene…', o: ['sonido grabado', 'instrucciones de notas', 'vídeo', 'letras'], a: 1, why: 'Es como una partitura digital.' })
];
})();
