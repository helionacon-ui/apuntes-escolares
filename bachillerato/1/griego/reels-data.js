/* Reels de Griego I (1.º Bachillerato). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('gri1-t1-alfabeto', 1, 'Alfabeto', 'Veinticuatro letras', [
  { t: 'title', kick: 'TEMA 1', text: 'El alfabeto griego', sub: 'Letras, espíritus y acentos', d: 6, say: 'Tema uno. El alfabeto griego.' },
  { t: 'text', head: 'Origen', body: 'Los griegos tomaron el alfabeto fenicio y le añadieron vocales: el primer alfabeto completo.', d: 9 },
  { t: 'table', head: 'Falsos amigos', rows: [['η', 'e larga, no n'], ['ν', 'n, no v'], ['ρ', 'r, no p'], ['χ', 'j, no x', 'c4']], d: 10, try: 1, tryq: '¿Cómo suena η?' },
  { t: 'text', head: 'Signos', body: 'Espíritu áspero = h. Y el punto y coma griego es una interrogación.', d: 9 },
  E(['Siete vocales', 'Espíritu en toda vocal inicial', '; = ?']) ],
  { after: 2, q: 'La letra η suena…', o: ['n', 'e larga', 'i', 'h'], a: 1, why: 'Es la eta.' }),
R('gri1-t2-lengua', 2, 'Lengua', 'Tres mil años escrita', [
  { t: 'title', kick: 'TEMA 2', text: 'La lengua griega', sub: 'Historia y transcripción', d: 6, say: 'Tema dos. La historia de la lengua griega.' },
  { t: 'text', head: 'Etapas', body: 'Micénico → dialectos → koiné → bizantino → griego moderno.', d: 9 },
  { t: 'table', head: 'Transcribir', rows: [['θ', 't'], ['φ', 'f'], ['χ', 'c, qu'], ['υ', 'i'], ['αι, οι', 'e', 'c4']], d: 11, try: 1, tryq: '¿Cómo se transcribe φιλοσοφία?' },
  E(['Lengua indoeuropea', 'La koiné, lengua común', 'Pasa por el latín']) ],
  { after: 2, q: 'θέατρον da en castellano…', o: ['featro', 'teatro', 'zeatro', 'cheatro'], a: 1, why: 'θ > th > t.' }),
R('gri1-t3-declinaciones', 3, 'Declinaciones', 'El artículo manda', [
  { t: 'title', kick: 'TEMA 3', text: 'Artículo y declinaciones', sub: 'Primera y segunda', d: 6, say: 'Tema tres. El artículo y las dos primeras declinaciones.' },
  { t: 'table', head: 'Cinco casos', rows: [['Nominativo', 'sujeto'], ['Vocativo', 'llamada'], ['Acusativo', 'CD'], ['Genitivo', 'CN'], ['Dativo', 'CI', 'c4']], d: 11 },
  { t: 'text', head: 'Artículo', body: 'ὁ, ἡ, τό · οἱ, αἱ, τά. Te dice género, número y caso.', d: 9, try: 1, tryq: '¿Qué caso es τῷ λόγῳ?' },
  E(['No hay ablativo', 'Mira el artículo', 'Neutros en -α']) ],
  { after: 2, q: '«τῷ λόγῳ» es…', o: ['genitivo', 'dativo singular', 'acusativo', 'nominativo plural'], a: 1, why: 'Iota suscrita en singular: dativo.' }),
R('gri1-t4-adjetivos', 4, 'Adjetivos', 'Dentro o fuera', [
  { t: 'title', kick: 'TEMA 4', text: 'Adjetivos', sub: 'Concordancia y posición', d: 6, say: 'Tema cuatro. Los adjetivos y la posición del artículo.' },
  { t: 'text', head: 'ἀγαθός, -ή, -όν', body: 'Masculino y neutro como la 2.ª; femenino como la 1.ª.', d: 9 },
  { t: 'table', head: 'Posición', rows: [['ὁ σοφὸς ἀνήρ', 'el hombre sabio'], ['σοφὸς ὁ ἀνήρ', 'el hombre es sabio', 'c4']], d: 10, try: 1, tryq: '¿Qué significa καλὴ ἡ θάλαττα?' },
  E(['Concuerda en género, número y caso', 'Fuera del bloque: añade «es»', 'El artículo sustantiva']) ],
  { after: 2, q: '«καλὴ ἡ θάλαττα» significa…', o: ['el mar bello', 'el mar es bello', 'los mares bellos', 'la bella del mar'], a: 1, why: 'Predicativo.' }),
R('gri1-t5-verbo', 5, 'Verbo', 'El sujeto va dentro', [
  { t: 'title', kick: 'TEMA 5', text: 'El verbo', sub: 'Presente y εἰμί', d: 6, say: 'Tema cinco. El presente y el verbo ser.' },
  { t: 'formula', label: 'Presente', f: '-ω, -εις, -ει, -ομεν, -ετε, -ουσι', note: 'Infinitivo -ειν.', d: 10 },
  { t: 'text', head: 'εἰμί', body: 'εἰμί, εἶ, ἐστί, ἐσμέν, ἐστέ, εἰσί. Atributo en nominativo.', d: 9, try: 1, tryq: '¿Qué significa ἔστι μοι βιβλίον?' },
  E(['Busca primero el verbo', 'λύει ≠ λύειν', 'Dativo + ἐστί = tener']) ],
  { after: 2, q: '«ἔστι μοι βιβλίον» significa…', o: ['soy un libro', 'tengo un libro', 'es mi libro', 'hay libros'], a: 1, why: 'Dativo posesivo.' }),
R('gri1-t6-pasado', 6, 'Pasado y futuro', 'Una ε y una σ', [
  { t: 'title', kick: 'TEMA 6', text: 'Imperfecto, futuro, aoristo', sub: 'Aumento y sigma', d: 6, say: 'Tema seis. El aumento y la sigma.' },
  { t: 'table', head: 'Marcas', rows: [['ἔλυον', 'imperfecto'], ['λύσω', 'futuro'], ['ἔλυσα', 'aoristo', 'c4']], d: 10, try: 1, tryq: '¿Qué tiempo es γράψω?' },
  { t: 'text', head: 'Aspecto', body: 'Imperfecto: acción en curso. Aoristo: acción puntual.', d: 9 },
  E(['Aumento = pasado', 'σ sin aumento = futuro', 'Preverbio: aumento detrás']) ],
  { after: 1, q: '«γράψω» es…', o: ['aoristo', 'futuro', 'imperfecto', 'presente'], a: 1, why: 'φ + σ = ψ, sin aumento.' }),
R('gri1-t7-tercera', 7, 'Tercera', 'El genitivo dice la verdad', [
  { t: 'title', kick: 'TEMA 7', text: 'Tercera declinación', sub: 'Temas en consonante y vocal', d: 6, say: 'Tema siete. La tercera declinación.' },
  { t: 'text', head: 'Tema', body: 'Quita -ος al genitivo: φύλαξ, φύλακ-ος.', d: 9, try: 1, tryq: '¿Cuál es el tema de σῶμα, σώματος?' },
  { t: 'table', head: 'Ante σ', rows: [['κ, γ, χ', 'ξ'], ['π, β, φ', 'ψ'], ['τ, δ, θ, ν', 'caen', 'c4']], d: 10 },
  E(['Aprende el genitivo', 'Ac sg en -α', 'γένος es neutro']) ],
  { after: 1, q: 'Tema de «σῶμα, σώματος»…', o: ['σωμ-', 'σωματ-', 'σωμα-', 'σωματο-'], a: 1, why: 'Genitivo sin -ος.' }),
R('gri1-t8-pronombres', 8, 'Pronombres', 'Tres αὐτός', [
  { t: 'title', kick: 'TEMA 8', text: 'Pronombres', sub: 'Personales, demostrativos, relativo', d: 6, say: 'Tema ocho. Los pronombres.' },
  { t: 'table', head: 'αὐτός', rows: [['αὐτὸς ὁ ἀνήρ', 'el hombre mismo'], ['ὁ αὐτὸς ἀνήρ', 'el mismo hombre'], ['ὁρῶ αὐτόν', 'lo veo', 'c4']], d: 11, try: 1, tryq: '¿Qué significa ὁ αὐτὸς ἀνήρ?' },
  { t: 'text', head: 'Relativo', body: 'Género y número del antecedente; caso de su función.', d: 9 },
  E(['Mira el artículo', 'οὗτος «este», ἐκεῖνος «aquel»', 'ταῦτα = esto']) ],
  { after: 2, q: '«ὁ αὐτὸς ἀνήρ» es…', o: ['el hombre mismo', 'el mismo hombre', 'él, el hombre', 'este hombre'], a: 1, why: 'Atributivo: identidad.' }),
R('gri1-t9-sintaxis', 9, 'Sintaxis', 'Casos y preposiciones', [
  { t: 'title', kick: 'TEMA 9', text: 'Sintaxis', sub: 'Casos, preposiciones y método', d: 6, say: 'Tema nueve. Casos, preposiciones y traducción.' },
  { t: 'table', head: 'Preposiciones', rows: [['εἰς + Ac', 'hacia'], ['ἐν + D', 'en'], ['ἐκ + G', 'desde dentro'], ['ὑπό + G', 'por (agente)', 'c4']], d: 11, try: 1, tryq: '¿Qué indica ἐν τῇ πόλει?' },
  { t: 'text', head: 'Nexos', body: 'καί y, ἀλλά pero, δέ y/pero, γάρ pues. δέ y γάρ van en segundo lugar.', d: 9 },
  E(['Verbo primero', 'Agrupa artículo y nombre', 'Relee en castellano']) ],
  { after: 2, q: '«ἐν τῇ πόλει» indica…', o: ['dirección', 'lugar donde', 'origen', 'agente'], a: 1, why: 'ἐν + dativo.' }),
R('gri1-t10-lexico', 10, 'Léxico', 'Hablas griego', [
  { t: 'title', kick: 'TEMA 10', text: 'Helenismos', sub: 'Raíces, prefijos y sufijos', d: 6, say: 'Tema diez. Las palabras griegas que usamos cada día.' },
  { t: 'table', head: 'Piezas', rows: [['bio-', 'vida'], ['-logía', 'estudio'], ['tele-', 'lejos'], ['-itis', 'inflamación', 'c4']], d: 10, try: 1, tryq: '¿Qué significa hipopótamo?' },
  { t: 'text', head: 'Ojo', body: 'hipo- «debajo» (hipotermia) no es hipo- «caballo» (hipódromo).', d: 9 },
  E(['Divide en piezas', 'Ciencia = griego', 'Cuidado con los homófonos']) ],
  { after: 2, q: '«Hipopótamo» significa…', o: ['debajo del río', 'caballo de río', 'animal enorme', 'río de caballos'], a: 1, why: 'ἵππος + ποταμός.' }),
R('gri1-t11-historia', 11, 'Historia', 'Ciudades libres', [
  { t: 'title', kick: 'TEMA 11', text: 'Historia de Grecia', sub: 'La pólis, Atenas y Esparta', d: 6, say: 'Tema once. La historia de Grecia.' },
  { t: 'table', head: 'Fechas', rows: [['776 a. C.', 'Juegos Olímpicos'], ['508 a. C.', 'Clístenes'], ['490-480 a. C.', 'guerras médicas'], ['323 a. C.', 'muere Alejandro', 'c4']], d: 11, try: 1, tryq: '¿Votaban las mujeres en Atenas?' },
  { t: 'text', head: 'Democracia', body: 'Asamblea de ciudadanos, consejo por sorteo, jurados populares. Sin mujeres, metecos ni esclavos.', d: 10 },
  E(['Pólis = ciudad-estado', 'Atenas democrática', 'Esparta militar']) ],
  { after: 2, q: 'En la democracia ateniense votaban…', o: ['todos los habitantes', 'los ciudadanos varones', 'solo los ricos', 'los reyes'], a: 1, why: 'Una minoría de la población.' }),
R('gri1-t12-legado', 12, 'Legado', 'Mitos que siguen vivos', [
  { t: 'title', kick: 'TEMA 12', text: 'Religión, mitos y legado', sub: 'De Olimpo a Murcia', d: 6, say: 'Tema doce. Los mitos griegos y su legado.' },
  { t: 'table', head: 'Dioses', rows: [['Zeus', 'Júpiter'], ['Atenea', 'Minerva'], ['Afrodita', 'Venus'], ['Hermes', 'Mercurio', 'c4']], d: 10, try: 1, tryq: '¿De dónde viene «tener pánico»?' },
  { t: 'text', head: 'En Murcia', body: 'Vasos griegos en yacimientos íberos como El Cigarralejo (Mula) o Coimbra del Barranco Ancho (Jumilla).', d: 10 },
  E(['Homero, Esopo, teatro', 'Emporion, colonia griega', 'Mitos en las palabras']) ],
  { after: 2, q: '«Pánico» viene de…', o: ['Zeus', 'el dios Pan', 'Pandora', 'Apolo'], a: 1, why: 'Pan causaba terror súbito.' })
];
})();
