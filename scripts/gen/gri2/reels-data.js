/* Reels de Griego II. Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
window.REELS = [
R('g-t1-alfabeto', 1, 'Alfabeto', 'Leer y transcribir', [
  { t: 'title', kick: 'TEMA 1', text: 'El alfabeto griego', sub: 'Leer, transcribir, traducir', d: 6, say: 'Tema uno. El alfabeto griego y cómo sus palabras llegaron al castellano.' },
  { t: 'table', head: 'Transcripción', rows: [['θ', 'th, t'], ['φ', 'ph, f'], ['χ', 'ch, c'], ['υ', 'y, i'], ['αι', 'ae, e', 'c4']], d: 13, try: 1, tryq: '¿Cómo pasa φιλοσοφία al castellano?' },
  { t: 'text', head: 'Signos', body: 'Espíritu áspero: una h. Iota suscrita: casi siempre dativo. El punto y coma es una interrogación.', d: 11 },
  { t: 'steps', head: 'Traducir', items: ['Lee el texto y las notas', 'Busca los verbos', 'Separa oraciones', 'Sujeto', 'Complementos', 'Traduce y revisa'], d: 13 },
  { t: 'end', items: ['24 letras', 'Artículo = caso', 'Diccionario: presente'], d: 7 } ],
  { after: 2, q: 'ἱστορία empieza por h en castellano por…', o: ['el espíritu áspero', 'el acento', 'la iota suscrita', 'la ρ'], a: 0, why: 'El espíritu áspero era una aspiración.' }),
R('g-t2-nombre', 2, 'Artículo', 'Primera y segunda declinación', [
  { t: 'title', kick: 'TEMA 2', text: 'El artículo y el nombre', sub: 'ὁ, ἡ, τό', d: 6, say: 'Tema dos. El artículo y las dos primeras declinaciones.' },
  { t: 'table', head: 'Artículo', rows: [['ὁ, ἡ, τό', 'nominativo'], ['τόν, τήν, τό', 'acusativo'], ['τοῦ, τῆς, τοῦ', 'genitivo'], ['τῷ, τῇ, τῷ', 'dativo', 'c4']], d: 13 },
  { t: 'table', head: 'Declinaciones', rows: [['χώρα, γνώμη', '1.ª femeninos'], ['πολίτης', '1.ª masculino'], ['λόγος, δῶρον', '2.ª', 'c4']], d: 11, try: 1, tryq: '¿De qué declinación es πολίτης, πολίτου?' },
  { t: 'text', head: 'Regla ática', body: 'Neutro plural con verbo en singular: τὰ ζῷα τρέχει, los animales corren.', d: 10 },
  { t: 'end', items: ['Sin ablativo', 'Neutros: N = Ac', 'Iota suscrita = dativo'], d: 7 } ],
  { after: 2, q: 'τῆς χώρας es…', o: ['genitivo singular', 'acusativo plural', 'nominativo', 'dativo'], a: 0, why: 'Lo dice el artículo τῆς.' }),
R('g-t3-tercera', 3, 'Tercera', 'Temas en consonante', [
  { t: 'title', kick: 'TEMA 3', text: 'Tercera declinación', sub: 'El tema está en el genitivo', d: 6, say: 'Tema tres. La tercera declinación y los adjetivos.' },
  { t: 'table', head: 'Ejemplos', rows: [['φύλαξ', 'φύλακος'], ['σῶμα', 'σώματος'], ['πόλις', 'πόλεως'], ['γένος', 'γένους', 'c4']], d: 12, try: 1, tryq: '¿Cuál es el tema de σῶμα?' },
  { t: 'text', head: 'Dativo plural', body: 'Termina en -σι: φύλαξι, σώμασι, πόλεσι.', d: 9 },
  { t: 'table', head: 'Grados', rows: [['σοφός', 'sabio'], ['σοφώτερος', 'más sabio'], ['σοφώτατος', 'sapientísimo'], ['ἄριστος', 'el mejor', 'c4']], d: 12 },
  { t: 'end', items: ['Tema = genitivo sin -ος', 'Atributiva o predicativa', 'Segundo término en genitivo'], d: 7 } ],
  { after: 2, q: 'πόλεως es…', o: ['genitivo singular', 'genitivo plural', 'acusativo plural', 'dativo'], a: 0, why: 'Tema en -ι.' }),
R('g-t4-pronombres', 4, 'Pronombres', 'αὐτός y compañía', [
  { t: 'title', kick: 'TEMA 4', text: 'Pronombres', sub: 'Pequeños y frecuentes', d: 6, say: 'Tema cuatro. Los pronombres y los tres valores de autós.' },
  { t: 'table', head: 'αὐτός', rows: [['αὐτόν', 'lo, a él'], ['αὐτὸς ὁ', 'él mismo'], ['ὁ αὐτός', 'el mismo', 'c4']], d: 12, try: 1, tryq: '¿Qué significa ὁ αὐτὸς ἀνήρ?' },
  { t: 'table', head: 'Demostrativos', rows: [['οὗτος', 'este'], ['ὅδε', 'este (lo que sigue)'], ['ἐκεῖνος', 'aquel', 'c4']], d: 11 },
  { t: 'text', head: 'τίς o τις', body: 'Con acento, interrogativo: ¿quién? Sin acento, indefinido: alguien.', d: 10 },
  { t: 'end', items: ['Relativo ὅς, ἥ, ὅ', 'Reflexivo ἑαυτοῦ', 'γνῶθι σεαυτόν'], d: 7 } ],
  { after: 2, q: 'αὐτὸς ὁ βασιλεύς significa…', o: ['el rey en persona', 'el mismo rey', 'su rey', 'este rey'], a: 0, why: 'Posición predicativa.' }),
R('g-t5-verbo', 5, 'Verbo', 'Aumento y tiempos', [
  { t: 'title', kick: 'TEMA 5', text: 'El verbo griego', sub: 'Capas que se quitan', d: 6, say: 'Tema cinco. El verbo griego: aumento, tema y desinencias.' },
  { t: 'table', head: 'λύω', rows: [['λύω', 'presente'], ['ἔλυον', 'imperfecto'], ['λύσω', 'futuro'], ['ἔλυσα', 'aoristo'], ['λέλυκα', 'perfecto', 'c4']], d: 13, try: 1, tryq: '¿Qué tiempo es ἔλυσα?' },
  { t: 'text', head: 'Aumento', body: 'Solo en los pasados del indicativo. En los compuestos, después de la preposición: ἀπέβαλον.', d: 11 },
  { t: 'table', head: 'Aoristos raros', rows: [['λέγω', 'εἶπον'], ['ὁράω', 'εἶδον'], ['ἔρχομαι', 'ἦλθον', 'c4']], d: 11 },
  { t: 'end', items: ['σ = futuro o aoristo', 'Reduplicación = perfecto', 'Aoristo fuera del indicativo: aspecto'], d: 7 } ],
  { after: 2, q: 'εἶπον es el aoristo de…', o: ['λέγω', 'ὁράω', 'ἔρχομαι', 'φέρω'], a: 0, why: 'Aoristo de otra raíz.' }),
R('g-t6-voces', 6, 'Voces', 'Media, pasiva y contractos', [
  { t: 'title', kick: 'TEMA 6', text: 'Voces y contractos', sub: 'Activa, media, pasiva', d: 6, say: 'Tema seis. Las voces del verbo, los contractos y el verbo ser.' },
  { t: 'table', head: 'Voces', rows: [['λύω', 'desato'], ['λύομαι', 'desato para mí / soy desatado'], ['ἐλύθην', 'fui desatado', 'c4']], d: 12, try: 1, tryq: '¿Qué marca tiene el aoristo pasivo?' },
  { t: 'text', head: 'Agente', body: 'ὑπό más genitivo: ὑπὸ τῶν πολεμίων, por los enemigos.', d: 9 },
  { t: 'table', head: 'Contractos', rows: [['τιμάω', 'τιμῶ'], ['ποιέω', 'ποιῶ'], ['δηλόω', 'δηλῶ', 'c4']], d: 11 },
  { t: 'end', items: ['Deponentes: βούλομαι', 'εἰμί, εἶ, ἐστί', 'Verbos en -μι'], d: 7 } ],
  { after: 2, q: '-θη- indica…', o: ['voz pasiva', 'voz media', 'futuro activo', 'perfecto'], a: 0, why: 'ἐλύθην, λυθήσομαι.' }),
R('g-t7-participio', 7, 'Participio', 'El rey de la sintaxis', [
  { t: 'title', kick: 'TEMA 7', text: 'Participio e infinitivo', sub: 'Lo que más cae', d: 6, say: 'Tema siete. Participios e infinitivos, en casi todas las frases.' },
  { t: 'table', head: 'Participios', rows: [['λύων', 'presente'], ['λύσας', 'aoristo'], ['λυθείς', 'aoristo pasivo'], ['ὤν', 'de εἰμί', 'c4']], d: 12 },
  { t: 'text', head: 'Genitivo absoluto', body: 'τοῦ ἡλίου δύνοντος: al ponerse el sol. Nombre y participio en genitivo.', d: 11, try: 1, tryq: '¿Cómo traducirías Κύρου βασιλεύοντος?' },
  { t: 'text', head: 'Infinitivo', body: 'λέγουσι τὸν Ὅμηρον τυφλὸν εἶναι: dicen que Homero era ciego.', d: 11 },
  { t: 'end', items: ['Atributivo: οἱ λέγοντες', 'Predicativo: τυγχάνω', 'τὸ φιλοσοφεῖν'], d: 7 } ],
  { after: 2, q: 'τοῦ ἡλίου δύνοντος es…', o: ['genitivo absoluto', 'complemento del nombre', 'infinitivo', 'dativo'], a: 0, why: 'Equivale al ablativo absoluto latino.' }),
R('g-t8-casos', 8, 'Casos', 'Casos y preposiciones', [
  { t: 'title', kick: 'TEMA 8', text: 'Sintaxis de los casos', sub: 'Y las preposiciones', d: 6, say: 'Tema ocho. Para qué sirve cada caso.' },
  { t: 'table', head: 'Casos', rows: [['Acusativo', 'CD, duración'], ['Genitivo', 'CN, separación'], ['Dativo', 'CI, instrumento, fecha', 'c4']], d: 12 },
  { t: 'table', head: 'Preposiciones', rows: [['ἐν + D', 'en'], ['εἰς + Ac', 'hacia'], ['ἐκ + G', 'desde'], ['μετά', 'G con / Ac después', 'c4']], d: 12, try: 1, tryq: '¿Qué significa μετὰ τὴν μάχην?' },
  { t: 'text', head: 'Posesión', body: 'ἔστι μοι ἵππος: tengo un caballo. Dativo más el verbo ser.', d: 10 },
  { t: 'end', items: ['Sin ablativo', 'ὑπό + G: agente', 'τρεῖς ἡμέρας: durante tres días'], d: 7 } ],
  { after: 2, q: 'τῇ ὑστεραίᾳ significa…', o: ['al día siguiente', 'durante un día', 'antes del día', 'el día de ayer'], a: 0, why: 'Dativo de tiempo.' }),
R('g-t9-compuesta', 9, 'Compuesta', 'Nexos y modos', [
  { t: 'title', kick: 'TEMA 9', text: 'Oración compuesta', sub: 'Nexos y modos', d: 6, say: 'Tema nueve. Coordinación y subordinación en griego.' },
  { t: 'table', head: 'Coordinación', rows: [['καί', 'y'], ['δέ', 'y, pero'], ['γάρ', 'pues'], ['οὖν', 'así pues', 'c4']], d: 11 },
  { t: 'table', head: 'Subordinación', rows: [['ὅτι', 'que, porque'], ['ἵνα', 'para que'], ['ἐπεί', 'cuando'], ['ὥστε', 'de modo que'], ['ἐάν', 'si', 'c4']], d: 13, try: 1, tryq: '¿Qué introduce ἵνα con subjuntivo?' },
  { t: 'text', head: 'ἄν', body: 'Con optativo, posibilidad. Con pasado de indicativo, irrealidad.', d: 10 },
  { t: 'end', items: ['Pospositivas: δέ, γάρ, οὖν', 'Optativo oblicuo', 'μή tras temor = que'], d: 7 } ],
  { after: 2, q: 'γάρ se traduce…', o: ['pues', 'pero', 'y', 'así pues'], a: 0, why: 'Explicativa.' }),
R('g-t10-lexico', 10, 'Léxico', 'Helenismos', [
  { t: 'title', kick: 'TEMA 10', text: 'Helenismos', sub: 'El griego que hablamos', d: 6, say: 'Tema diez. Las palabras griegas del castellano.' },
  { t: 'table', head: 'Raíces', rows: [['θεός', 'dios'], ['βίος', 'vida'], ['γράφω', 'escribir'], ['δῆμος', 'pueblo', 'c4']], d: 12 },
  { t: 'text', head: 'Ejemplo', body: 'Caligrafía: kalós, bello, y grafo, escribir. Escritura bella.', d: 10, try: 1, tryq: '¿Qué significa oligarquía?' },
  { t: 'table', head: 'Prefijos', rows: [['ἀ-', 'sin'], ['ἐπι-', 'sobre'], ['ὑπο-', 'debajo'], ['-ίτις', 'inflamación', 'c4']], d: 11 },
  { t: 'end', items: ['Palabra griega + significado', 'Componentes', 'Sentido actual'], d: 7 } ],
  { after: 2, q: 'Epidemia: ἐπί + …', o: ['δῆμος', 'δέρμα', 'δρόμος', 'δῶρον'], a: 0, why: 'Sobre el pueblo.' }),
R('g-t11-epica', 11, 'Épica', 'Homero y Esopo', [
  { t: 'title', kick: 'TEMA 11', text: 'Épica, lírica y fábula', sub: 'Homero y Esopo', d: 6, say: 'Tema once. Homero, los líricos y las fábulas de Esopo.' },
  { t: 'table', head: 'Homero', rows: [['Ilíada', 'la cólera de Aquiles'], ['Odisea', 'el regreso de Odiseo'], ['Verso', 'hexámetro', 'c4']], d: 12, try: 1, tryq: '¿De qué trata la Odisea?' },
  { t: 'text', head: 'Estilo oral', body: 'Epítetos como Aquiles el de los pies ligeros, fórmulas y símiles.', d: 10 },
  { t: 'text', head: 'Esopo', body: 'Animales con rasgos humanos, prosa breve y moraleja final.', d: 10 },
  { t: 'end', items: ['Safo y Píndaro', 'Hesíodo', 'Fedro, La Fontaine, Samaniego'], d: 7 } ],
  { after: 2, q: 'La Ilíada empieza con la palabra…', o: ['cólera', 'hombre', 'Musa', 'Troya'], a: 0, why: 'μῆνιν.' }),
R('g-t12-teatro', 12, 'Teatro', 'Teatro y legado', [
  { t: 'title', kick: 'TEMA 12', text: 'Teatro, prosa y legado', sub: 'Atenas, siglo V', d: 6, say: 'Tema doce. Teatro, historia, filosofía y el legado griego.' },
  { t: 'table', head: 'Tragedia', rows: [['Esquilo', 'Orestíada'], ['Sófocles', 'Antígona'], ['Eurípides', 'Medea', 'c4']], d: 11, try: 1, tryq: '¿Quién escribió Edipo rey?' },
  { t: 'table', head: 'Prosa', rows: [['Heródoto', 'guerras médicas'], ['Tucídides', 'Peloponeso'], ['Platón', 'diálogos', 'c4']], d: 11 },
  { t: 'text', head: 'En Murcia', body: 'Vasos áticos en necrópolis ibéricas y el modelo griego del Teatro Romano de Cartagena.', d: 11 },
  { t: 'end', items: ['Catarsis', 'Aristófanes', 'Democracia y ciencia'], d: 7 } ],
  { after: 2, q: 'Antígona es de…', o: ['Sófocles', 'Esquilo', 'Eurípides', 'Aristófanes'], a: 0, why: 'Hacia 442 a. C.' })
];
})();
