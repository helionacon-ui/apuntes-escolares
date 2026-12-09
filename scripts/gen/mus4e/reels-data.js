/* Reels de Música (4.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('mu4-t1-ritmo', 1, 'Ritmo', 'El latido de la música', [
  { t: 'title', kick: 'TEMA 1', text: 'Ritmo y compás', sub: 'Pulso, figuras y tempo', d: 6, say: 'Tema uno. Ritmo, compás y tempo.' },
  { t: 'table', head: 'Figuras', rows: [['Redonda', '4'], ['Blanca', '2'], ['Negra', '1'], ['Corchea', '½', 'c4']], d: 10 },
  { t: 'text', head: 'Compás', body: '2/4 marcha, 3/4 vals y parranda, 4/4 pop y rock, 6/8 compuesto.', d: 10, try: 1, tryq: '¿Cuánto dura una negra a 120 ppm?' },
  E(['Pulso ≠ ritmo', 'Puntillo: + la mitad', '6/8 se cuenta en dos']) ],
  { after: 2, q: 'A 120 ppm, una negra dura…', o: ['1 s', '0,5 s', '2 s', '0,25 s'], a: 1, why: '60 / 120.' }),
R('mu4-t2-armonia', 2, 'Armonía', 'Escalas y acordes', [
  { t: 'title', kick: 'TEMA 2', text: 'Escalas y acordes', sub: 'Melodía y armonía', d: 6, say: 'Tema dos. Escalas y acordes.' },
  { t: 'formula', label: 'Escala mayor', f: 'T T s T T T s', note: 'Do Re Mi Fa Sol La Si Do', d: 10 },
  { t: 'text', head: 'Tríada', body: 'Tónica, tercera y quinta. Do-Mi-Sol es Do mayor; La-Do-Mi, La menor.', d: 10, try: 1, tryq: '¿Qué acorde es Re-Fa-La?' },
  E(['Mi-Fa y Si-Do: semitono', 'Mayor luminoso, menor íntimo', 'I, IV y V']) ],
  { after: 2, q: 'Re-Fa-La es…', o: ['Re mayor', 'Re menor', 'Fa mayor', 'La menor'], a: 1, why: 'Tercera de 3 semitonos.' }),
R('mu4-t3-forma', 3, 'Forma', 'Repetir y contrastar', [
  { t: 'title', kick: 'TEMA 3', text: 'Forma y textura', sub: 'Cómo se organiza la música', d: 6, say: 'Tema tres. Forma y textura.' },
  { t: 'table', head: 'Formas', rows: [['AB', 'binaria'], ['ABA', 'ternaria'], ['ABACA', 'rondó'], ['E e E e', 'estrofa-estribillo', 'c4']], d: 11 },
  { t: 'text', head: 'Textura', body: 'Monodía, melodía acompañada, homofonía y contrapunto.', d: 9, try: 1, tryq: '¿Qué textura tiene un cantautor con guitarra?' },
  E(['Letra nueva, sección nueva', 'A′ = A variada', 'Escucha quién lleva la melodía']) ],
  { after: 2, q: 'Voz y guitarra con acordes:', o: ['monodía', 'melodía acompañada', 'canon', 'homofonía'], a: 1, why: 'Melodía + acordes.' }),
R('mu4-t4-timbre', 4, 'Timbre', 'La voz de cada instrumento', [
  { t: 'title', kick: 'TEMA 4', text: 'Timbre', sub: 'Instrumentos y agrupaciones', d: 6, say: 'Tema cuatro. Timbre, instrumentos y agrupaciones.' },
  { t: 'text', head: 'Armónicos', body: 'La fundamental marca la nota; los armónicos, el timbre.', d: 9 },
  { t: 'table', head: 'Familias', rows: [['Cuerda', 'violín, laúd'], ['Madera', 'flauta, saxo'], ['Metal', 'trompeta'], ['Percusión', 'timbales', 'c4']], d: 10, try: 1, tryq: '¿El saxofón es madera o metal?' },
  E(['Altura ≠ timbre', 'Saxo: madera', 'Cuadrillas: cuerda y percusión']) ],
  { after: 2, q: 'El saxofón es de…', o: ['metal', 'viento madera', 'cuerda', 'percusión'], a: 1, why: 'Lengüeta de caña.' }),
R('mu4-t5-sonido', 5, 'Sonido', 'Cuida tus oídos', [
  { t: 'title', kick: 'TEMA 5', text: 'El sonido', sub: 'Y la salud auditiva', d: 6, say: 'Tema cinco. El sonido y la salud auditiva.' },
  { t: 'table', head: 'Cualidades', rows: [['Altura', 'Hz'], ['Intensidad', 'dB'], ['Duración', 's'], ['Timbre', 'armónicos', 'c4']], d: 10 },
  { t: 'text', head: 'Riesgo', body: 'Más de 85 dB durante mucho tiempo daña el oído. Cada 3 dB más, la mitad de tiempo.', d: 10, try: 1, tryq: '¿Cuánto suman dos motos de 90 dB?' },
  E(['Auriculares al 60 %', 'Tapones en conciertos', 'El oído no se regenera']) ],
  { after: 2, q: 'Dos motos de 90 dB suman…', o: ['180 dB', '93 dB', '90 dB', '100 dB'], a: 1, why: '+3 dB.' }),
R('mu4-t6-tecnologia', 6, 'Tecnología', 'Del micrófono al MP3', [
  { t: 'title', kick: 'TEMA 6', text: 'Música y tecnología', sub: 'Grabar y producir', d: 6, say: 'Tema seis. Audio digital y producción.' },
  { t: 'formula', label: 'Calidad CD', f: '44 100 Hz · 16 bits · 2 canales', note: 'unos 10,6 MB por minuto', d: 10 },
  { t: 'table', head: 'Formatos', rows: [['WAV', 'sin comprimir'], ['FLAC', 'sin pérdida'], ['MP3', 'con pérdida'], ['MIDI', 'notas, no sonido', 'c4']], d: 10, try: 1, tryq: '¿Un MIDI contiene sonido grabado?' },
  E(['Pistas separadas', 'Ecualizador y reverberación', 'MP3 → WAV no recupera calidad']) ],
  { after: 2, q: 'Un archivo MIDI contiene…', o: ['sonido grabado', 'instrucciones de notas', 'vídeo', 'letras'], a: 1, why: 'Es como una partitura digital.' }),
R('mu4-t7-jazz', 7, 'Blues y jazz', 'Raíces afroamericanas', [
  { t: 'title', kick: 'TEMA 7', text: 'Blues y jazz', sub: 'Raíces de la música popular', d: 6, say: 'Tema siete. Blues y jazz.' },
  { t: 'formula', label: 'Blues de 12 compases', f: 'I I I I · IV IV I I · V IV I I', note: 'Tres acordes', d: 10 },
  { t: 'text', head: 'Jazz', body: 'Nueva Orleans, swing, bebop, fusión. El corazón: la improvisación.', d: 9, try: 1, tryq: '¿Qué ciudad es la cuna del jazz?' },
  E(['Llamada y respuesta', 'Swing: largo-corto', 'Jazz en San Javier']) ],
  { after: 2, q: 'Cuna del jazz:', o: ['Chicago', 'Nueva Orleans', 'Londres', 'París'], a: 1, why: 'Principios del siglo XX.' }),
R('mu4-t8-pop', 8, 'Pop y rock', 'Una década, un sonido', [
  { t: 'title', kick: 'TEMA 8', text: 'Rock, pop y más', sub: 'Músicas populares urbanas', d: 6, say: 'Tema ocho. Rock, pop, electrónica y hip hop.' },
  { t: 'table', head: 'Décadas', rows: [['50', 'rock and roll'], ['70', 'punk, disco, hip hop'], ['80', 'house, techno'], ['XXI', 'reguetón, streaming', 'c4']], d: 11 },
  { t: 'text', head: 'Hip hop', body: 'Nace hacia 1973 en el Bronx: DJ, rap, breakdance y grafiti.', d: 9, try: 1, tryq: '¿Qué es un sample?' },
  E(['Tecnología nueva, estilo nuevo', 'Rap ≠ hip hop', 'Samples con permiso']) ],
  { after: 2, q: 'Un sample es…', o: ['un baile', 'un fragmento de grabación reutilizado', 'una guitarra', 'una letra'], a: 1, why: 'Base del hip hop.' }),
R('mu4-t9-flamenco', 9, 'Flamenco', 'Cante, toque y baile', [
  { t: 'title', kick: 'TEMA 9', text: 'Flamenco', sub: 'Y música española', d: 6, say: 'Tema nueve. El flamenco y la música en España.' },
  { t: 'formula', label: 'Soleá', f: '1 2 3 4 5 6 7 8 9 10 11 12', note: 'Acentos: 3, 6, 8, 10, 12', d: 10 },
  { t: 'text', head: 'Cantes de las minas', body: 'Taranta, cartagenera y minera. Festival en La Unión desde 1961.', d: 9, try: 1, tryq: '¿En qué año fue declarado Patrimonio de la Humanidad?' },
  E(['Cada estilo, un palo', 'Palmas en el 12', 'Lámpara Minera']) ],
  { after: 2, q: 'El flamenco es Patrimonio Inmaterial desde…', o: ['1961', '2010', '1992', '2020'], a: 1, why: 'UNESCO, 2010.' }),
R('mu4-t10-folclore', 10, 'Folclore', 'Música de nuestra tierra', [
  { t: 'title', kick: 'TEMA 10', text: 'Folclore murciano', sub: 'Auroros, cuadrillas, parrandas', d: 6, say: 'Tema diez. Música tradicional de la Región de Murcia.' },
  { t: 'table', head: 'Tradiciones', rows: [['Auroros', 'salves con campana'], ['Cuadrillas', 'cuerda y percusión'], ['Parranda', 'baile ternario', 'c4']], d: 11 },
  { t: 'text', head: 'Barranda', body: 'La Fiesta de las Cuadrillas reúne cada año a grupos de toda la Región.', d: 9, try: 1, tryq: '¿Qué cantan los auroros?' },
  E(['Transmisión oral', 'Laúd y bandurria', 'Patrimonio vivo']) ],
  { after: 2, q: 'Los auroros cantan…', o: ['rap', 'salves y despertadores', 'ópera', 'jazz'], a: 1, why: 'Al amanecer.' }),
R('mu4-t11-medios', 11, 'Medios', 'Música que se ve', [
  { t: 'title', kick: 'TEMA 11', text: 'Música y medios', sub: 'Cine, anuncios y videojuegos', d: 6, say: 'Tema once. La música en los medios.' },
  { t: 'table', head: 'Cine', rows: [['Diegética', 'la oyen los personajes'], ['Extradiegética', 'solo el público'], ['Leitmotiv', 'tema de un personaje', 'c4']], d: 11 },
  { t: 'text', head: 'Videojuegos', body: 'Música adaptativa: capas y bucles que cambian con la acción.', d: 9, try: 1, tryq: '¿La radio del coche del protagonista es diegética?' },
  E(['¿La oyen? Diegética', 'Jingle = anuncio', 'Prueba sin sonido']) ],
  { after: 2, q: 'La radio que escucha el protagonista es…', o: ['extradiegética', 'diegética', 'un jingle', 'un leitmotiv'], a: 1, why: 'La oyen los personajes.' }),
R('mu4-t12-crear', 12, 'Crear', 'Tu propia música', [
  { t: 'title', kick: 'TEMA 12', text: 'Crear música', sub: 'Improvisación y derechos', d: 6, say: 'Tema doce. Crear, improvisar y compartir música.' },
  { t: 'text', head: 'Ritmo de rock', body: 'Bombo en 1 y 3, caja en 2 y 4, charles en corcheas.', d: 9 },
  { t: 'table', head: 'Compartir', rows: [['Propia', 'libre'], ['Creative Commons', 'según condiciones'], ['Ajena', 'con permiso', 'c4']], d: 10, try: 1, tryq: '¿Qué escala usarías para improvisar en grupo?' },
  E(['Pulso, escala y turnos', 'La Mar de Músicas', 'Respeta la autoría']) ],
  { after: 2, q: 'Para improvisar sin choques:', o: ['cromática', 'pentatónica', 'ninguna', 'de 12 tonos'], a: 1, why: 'Sin semitonos.' })
];
})();
