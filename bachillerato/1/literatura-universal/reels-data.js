/* Reels de Literatura Universal (1.º Bachillerato). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('lit1-t1-epica', 1, 'Épica', 'Los primeros héroes', [
  { t: 'title', kick: 'TEMA 1', text: 'Épica y mito', sub: 'De Gilgamesh a Ulises', d: 6, say: 'Tema uno. La épica y los primeros héroes.' },
  { t: 'table', head: 'Epopeyas', rows: [['Gilgamesh', 'inmortalidad'], ['Ilíada', 'cólera de Aquiles'], ['Odisea', 'regreso de Ulises'], ['Eneida', 'origen de Roma', 'c4']], d: 11, try: 1, tryq: '¿Qué epopeya cuenta el regreso a Ítaca?' },
  { t: 'text', head: 'Rasgos', body: 'Epítetos, fórmulas, dioses que intervienen, inicio in medias res.', d: 9 },
  E(['Épica = héroe + pueblo', 'Huella de la oralidad', 'El viaje del héroe sigue vivo']) ],
  { after: 2, q: 'El regreso a Ítaca se cuenta en…', o: ['la Ilíada', 'la Odisea', 'la Eneida', 'Gilgamesh'], a: 1, why: 'Ulises vuelve a casa.' }),
R('lit1-t2-tragedia', 2, 'Tragedia', 'Caer desde lo alto', [
  { t: 'title', kick: 'TEMA 2', text: 'Teatro griego', sub: 'Tragedia y comedia', d: 6, say: 'Tema dos. La tragedia y la comedia griegas.' },
  { t: 'table', head: 'Conceptos', rows: [['Hybris', 'desmesura'], ['Anagnórisis', 'reconocimiento'], ['Catarsis', 'purificación', 'c4']], d: 10, try: 1, tryq: '¿Qué descubre Edipo?' },
  { t: 'text', head: 'Autores', body: 'Esquilo, Sófocles y Eurípides; en comedia, Aristófanes.', d: 8 },
  E(['Nace en las fiestas de Dioniso', 'Máscaras y coro', 'Antígona sigue siendo actual']) ],
  { after: 2, q: 'El reconocimiento de la verdad se llama…', o: ['catarsis', 'anagnórisis', 'hybris', 'coro'], a: 1, why: 'Como en Edipo rey.' }),
R('lit1-t3-medieval', 3, 'Edad Media', 'Caballeros y cuentos', [
  { t: 'title', kick: 'TEMA 3', text: 'La Edad Media', sub: 'Dante y los relatos enmarcados', d: 6, say: 'Tema tres. La literatura medieval.' },
  { t: 'text', head: 'Dante', body: 'Infierno, Purgatorio y Paraíso: Virgilio y Beatriz como guías.', d: 9 },
  { t: 'table', head: 'Marcos', rows: [['Mil y una noches', 'Sherezade'], ['Decamerón', 'la peste'], ['Canterbury', 'peregrinos', 'c4']], d: 10, try: 1, tryq: '¿Por qué cuenta historias Sherezade?' },
  E(['Amor cortés', 'Materia de Bretaña', 'Contar para vivir']) ],
  { after: 2, q: 'Sherezade cuenta historias para…', o: ['ganar dinero', 'salvar su vida', 'huir de la peste', 'peregrinar'], a: 1, why: 'Cada noche aplaza su muerte.' }),
R('lit1-t4-renacimiento', 4, 'Renacimiento', 'Catorce versos', [
  { t: 'title', kick: 'TEMA 4', text: 'El Renacimiento', sub: 'Petrarca y el soneto', d: 6, say: 'Tema cuatro. El Renacimiento y el soneto.' },
  { t: 'formula', label: 'Soneto', f: 'ABBA ABBA CDE CDE', note: '14 endecasílabos.', d: 10 },
  { t: 'text', head: 'Petrarca', body: 'El amor por Laura y sus contradicciones: arde y se hiela.', d: 8, try: 1, tryq: '¿Cómo termina un soneto isabelino?' },
  E(['Humanismo', 'Soneto isabelino: pareado final', 'Montaigne inventa el ensayo']) ],
  { after: 2, q: 'El soneto isabelino acaba en…', o: ['un terceto', 'un pareado', 'un cuarteto', 'un estribillo'], a: 1, why: 'ABAB CDCD EFEF GG.' }),
R('lit1-t5-shakespeare', 5, 'Shakespeare', 'Ser o no ser… actual', [
  { t: 'title', kick: 'TEMA 5', text: 'Shakespeare', sub: 'El teatro isabelino', d: 6, say: 'Tema cinco. Shakespeare.' },
  { t: 'table', head: 'Una pasión por obra', rows: [['Hamlet', 'duda'], ['Otelo', 'celos'], ['Macbeth', 'ambición'], ['Lear', 'ingratitud', 'c4']], d: 11, try: 1, tryq: '¿Qué obra trata de los celos?' },
  { t: 'text', head: 'Libertad', body: 'Mezcla tragedia y comedia, verso y prosa; no respeta las tres unidades.', d: 9 },
  E(['El Globo', 'Personajes complejos', 'Adaptado sin parar']) ],
  { after: 2, q: 'La obra de los celos es…', o: ['Hamlet', 'Otelo', 'Macbeth', 'La tempestad'], a: 1, why: 'Yago lo manipula.' }),
R('lit1-t6-ilustracion', 6, 'Ilustración', 'Reír para corregir', [
  { t: 'title', kick: 'TEMA 6', text: 'Clasicismo e Ilustración', sub: 'Molière, Voltaire, Swift', d: 6, say: 'Tema seis. El clasicismo y la Ilustración.' },
  { t: 'text', head: 'Clasicismo', body: 'Orden, razón y tres unidades. Molière ridiculiza vicios.', d: 9 },
  { t: 'table', head: 'Sátiras', rows: [['Tartufo', 'hipocresía'], ['Gulliver', 'política'], ['Cándido', 'optimismo', 'c4']], d: 10, try: 1, tryq: '¿Quién escribió Cándido?' },
  E(['Razón y tolerancia', 'Nace la novela inglesa', 'La mirada extranjera']) ],
  { after: 2, q: 'Cándido es de…', o: ['Swift', 'Voltaire', 'Molière', 'Defoe'], a: 1, why: '1759.' }),
R('lit1-t7-romanticismo', 7, 'Romanticismo', 'El corazón manda', [
  { t: 'title', kick: 'TEMA 7', text: 'El Romanticismo', sub: 'Yo, libertad, noche', d: 6, say: 'Tema siete. El Romanticismo.' },
  { t: 'table', head: 'Mitos modernos', rows: [['Werther', 'Goethe'], ['Frankenstein', 'Mary Shelley'], ['Los miserables', 'Victor Hugo'], ['El cuervo', 'Poe', 'c4']], d: 11, try: 1, tryq: '¿Quién es Frankenstein?' },
  { t: 'text', head: 'Rasgos', body: 'Sentimiento, naturaleza salvaje, rebeldía, pasado medieval, lo sobrenatural.', d: 9 },
  E(['Frente a la razón ilustrada', 'Héroe rebelde', 'Nace el terror moderno']) ],
  { after: 2, q: 'Frankenstein es…', o: ['el monstruo', 'el científico', 'un vampiro', 'un pueblo'], a: 1, why: 'La criatura no tiene nombre.' }),
R('lit1-t8-realismo', 8, 'Realismo', 'Un espejo en el camino', [
  { t: 'title', kick: 'TEMA 8', text: 'Realismo', sub: 'La gran novela del XIX', d: 6, say: 'Tema ocho. El Realismo.' },
  { t: 'table', head: 'Novelas', rows: [['Madame Bovary', 'Flaubert'], ['Anna Karénina', 'Tolstói'], ['Crimen y castigo', 'Dostoievski'], ['Oliver Twist', 'Dickens', 'c4']], d: 11 },
  { t: 'text', head: 'Estilo indirecto libre', body: 'Tercera persona con la voz del personaje: «¡Otra vez la lluvia!».', d: 9, try: 1, tryq: '¿Quién escribió Crimen y castigo?' },
  E(['Narrador omnisciente', 'Naturalismo: herencia y ambiente', 'Vidas corrientes']) ],
  { after: 3, q: 'Crimen y castigo es de…', o: ['Tolstói', 'Dostoievski', 'Chéjov', 'Zola'], a: 1, why: 'Raskólnikov.' }),
R('lit1-t9-poesia', 9, 'Poesía moderna', 'Sugerir, no explicar', [
  { t: 'title', kick: 'TEMA 9', text: 'Poesía moderna', sub: 'Baudelaire y el simbolismo', d: 6, say: 'Tema nueve. Baudelaire y la poesía moderna.' },
  { t: 'text', head: 'Baudelaire', body: 'Las flores del mal: la ciudad, el spleen, la belleza en lo feo.', d: 9 },
  { t: 'table', head: 'Recursos', rows: [['Sinestesia', 'silencio azul'], ['Símbolo', 'el albatros'], ['Verso libre', 'Whitman', 'c4']], d: 10, try: 1, tryq: '¿Qué figura es «un grito amarillo»?' },
  E(['Simbolismo = música + sugerencia', 'Poetas malditos', 'Recurso + efecto']) ],
  { after: 2, q: '«Un grito amarillo» es…', o: ['anáfora', 'sinestesia', 'símil', 'antítesis'], a: 1, why: 'Oído y vista.' }),
R('lit1-t10-novela', 10, 'Novela del XX', 'Dentro de la mente', [
  { t: 'title', kick: 'TEMA 10', text: 'La novela del siglo XX', sub: 'Proust, Kafka, Joyce, Woolf', d: 6, say: 'Tema diez. La renovación de la novela.' },
  { t: 'table', head: 'Claves', rows: [['Proust', 'memoria'], ['Kafka', 'absurdo'], ['Joyce', 'un día'], ['Woolf', 'conciencia', 'c4']], d: 10, try: 1, tryq: '¿Qué le pasa a Gregor Samsa?' },
  { t: 'text', head: 'Técnicas', body: 'Monólogo interior, flujo de conciencia, saltos en el tiempo, varios puntos de vista.', d: 9 },
  E(['Crisis del Realismo', 'Lo kafkiano', 'Lector activo']) ],
  { after: 2, q: 'Gregor Samsa amanece…', o: ['en Dublín', 'convertido en insecto', 'en un sanatorio', 'detenido'], a: 1, why: 'La metamorfosis.' }),
R('lit1-t11-siglo20', 11, 'Siglo XX', 'Esperar y advertir', [
  { t: 'title', kick: 'TEMA 11', text: 'Teatro y distopías', sub: 'Brecht, Beckett, Orwell', d: 6, say: 'Tema once. El teatro del siglo veinte y las distopías.' },
  { t: 'text', head: 'Teatro', body: 'Ibsen: Nora se va. Brecht: piensa, no llores. Beckett: esperar a Godot.', d: 9 },
  { t: 'table', head: 'Distopías', rows: [['Un mundo feliz', 'placer'], ['1984', 'vigilancia'], ['Fahrenheit 451', 'libros quemados', 'c4']], d: 10, try: 1, tryq: '¿En qué distopía se queman libros?' },
  E(['Existencialismo y absurdo', 'Distopía = advertencia', 'Muy actuales']) ],
  { after: 3, q: 'Los bomberos queman libros en…', o: ['1984', 'Fahrenheit 451', 'Un mundo feliz', 'El extranjero'], a: 1, why: 'Bradbury, 1953.' }),
R('lit1-t12-actual', 12, 'Literatura del mundo', 'Tu propio canon', [
  { t: 'title', kick: 'TEMA 12', text: 'Literatura del mundo', sub: 'Y tu itinerario lector', d: 6, say: 'Tema doce. La literatura de todo el mundo y tus lecturas.' },
  { t: 'text', head: 'Realismo mágico', body: 'Macondo: lo extraordinario contado con naturalidad.', d: 8, try: 1, tryq: '¿Quién escribió Cien años de soledad?' },
  { t: 'table', head: 'Mapa', rows: [['América', 'García Márquez'], ['África', 'Achebe'], ['Cómic', 'Maus'], ['Murcia', 'bibliotecas y clubes', 'c4']], d: 10 },
  E(['Lee de todos los continentes', 'Diario de lectura', 'Recomienda sin destripar']) ],
  { after: 1, q: 'Cien años de soledad es de…', o: ['Borges', 'García Márquez', 'Cortázar', 'Rulfo'], a: 1, why: '1967.' })
];
})();
