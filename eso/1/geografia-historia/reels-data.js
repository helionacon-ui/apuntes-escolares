/* Reels de Geografía e Historia (1.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('gh1e-t1-mapas', 1, 'Mapas', 'Dónde está cada cosa', [
  { t: 'title', kick: 'TEMA 1', text: 'La Tierra y los mapas', sub: 'coordenadas y escala', d: 6, say: 'Tema uno. Cómo situar cualquier lugar de la Tierra.' },
  { t: 'table', head: 'Coordenadas', rows: [['Latitud', 'paralelos, N o S'], ['Longitud', 'meridianos, E u O', 'c2']], d: 10 },
  { t: 'text', head: 'Cartagena', body: 'Unos 37,6° N y 1° O: cerca del meridiano de Greenwich.', d: 9 },
  { t: 'text', head: 'Escala 1:50 000', body: '1 cm del mapa son 50 000 cm reales, es decir, 500 m.', d: 9, try: 1, tryq: '¿Cuántos km son 4 cm a escala 1:50 000?' },
  E(['Latitud y longitud', 'Escala numérica y gráfica', 'Mapas y SIG']) ],
  { after: 2, q: 'La latitud se mide desde…', o: ['el Ecuador', 'Greenwich', 'el Polo Norte', 'Madrid'], a: 0, why: 'De 0° a 90° al norte o al sur del Ecuador.' }),
R('gh1e-t2-relieve', 2, 'Relieve', 'Una Tierra que se mueve', [
  { t: 'title', kick: 'TEMA 2', text: 'El relieve', sub: 'placas, agua y viento', d: 6, say: 'Tema dos. Cómo se forma y se gasta el relieve.' },
  { t: 'table', head: 'Fuerzas', rows: [['Internas', 'placas, volcanes, terremotos'], ['Externas', 'agua, viento, hielo', 'c2']], d: 10 },
  { t: 'text', head: 'Costa murciana', body: 'Cabo de Palos, golfo de Mazarrón y la laguna del Mar Menor.', d: 9 },
  { t: 'text', head: 'Erosión', body: 'Las ramblas arrastran sedimentos en cada gota fría.', d: 9, try: 1, tryq: '¿Qué forma de relieve es el Mar Menor?' },
  E(['Placas tectónicas', 'Erosión y sedimentación', 'Formas de costa']) ],
  { after: 2, q: 'El Mar Menor es…', o: ['una laguna costera', 'un golfo', 'un cabo', 'una meseta'], a: 0, why: 'Agua salada separada del mar por La Manga.' }),
R('gh1e-t3-clima', 3, 'Clima', 'Tiempo no es clima', [
  { t: 'title', kick: 'TEMA 3', text: 'Tiempo y clima', sub: 'del parte del día a la media de 30 años', d: 6, say: 'Tema tres. Tiempo y clima.' },
  { t: 'table', head: 'Diferencia', rows: [['Tiempo', 'hoy, en un lugar'], ['Clima', 'media de unos 30 años', 'c2']], d: 10 },
  { t: 'text', head: 'Climograma', body: 'Barras azules para la lluvia, línea roja para la temperatura.', d: 9 },
  { t: 'text', head: 'Murcia', body: 'Veranos muy calurosos y menos de 300 mm de lluvia al año.', d: 9, try: 1, tryq: '¿Qué meses son secos en un climograma mediterráneo?' },
  E(['Elementos y factores', 'Climograma', 'Clima semiárido']) ],
  { after: 2, q: '«Mañana lloverá en Lorca» habla de…', o: ['tiempo', 'clima', 'relieve', 'paisaje'], a: 0, why: 'Es la situación de un momento concreto.' }),
R('gh1e-t4-paisajes', 4, 'Paisajes', 'Zonas de la Tierra', [
  { t: 'title', kick: 'TEMA 4', text: 'Climas y paisajes', sub: 'de la selva a la tundra', d: 6, say: 'Tema cuatro. Climas y paisajes del mundo.' },
  { t: 'table', head: 'Zonas', rows: [['Cálida', 'selva, sabana, desierto'], ['Templada', 'mediterráneo, oceánico', 'c2'], ['Fría', 'tundra, hielo', 'c4']], d: 10 },
  { t: 'text', head: 'Mediterráneo', body: 'Encinas, pinos, palmitos y lentiscos que aguantan la sequía.', d: 9 },
  { t: 'text', head: 'Riesgo', body: 'Sequías, inundaciones y desertificación.', d: 9, try: 1, tryq: '¿En qué zona climática está la Región de Murcia?' },
  E(['Tres zonas', 'Vegetación adaptada', 'Cuidar el paisaje']) ],
  { after: 2, q: 'La sabana pertenece a la zona…', o: ['cálida', 'templada', 'fría', 'polar'], a: 0, why: 'Entre los trópicos, con estación seca.' }),
R('gh1e-t5-murcia', 5, 'España y Murcia', 'Nuestro territorio', [
  { t: 'title', kick: 'TEMA 5', text: 'España y Murcia', sub: 'relieve, ríos y clima', d: 6, say: 'Tema cinco. El medio físico de España y de la Región de Murcia.' },
  { t: 'table', head: 'España', rows: [['Centro', 'Meseta'], ['Bordes', 'Pirineos, Béticas', 'c2'], ['Ríos', 'Tajo, Ebro, Segura', 'c5']], d: 10 },
  { t: 'text', head: 'Segura', body: 'Nace en Jaén, cruza Murcia y Orihuela y desemboca en Guardamar.', d: 9 },
  { t: 'text', head: 'Revolcadores', body: 'Con unos 2 000 m, el techo de la Región.', d: 9, try: 1, tryq: '¿A qué vertiente pertenece el Segura?' },
  E(['Meseta y cordilleras', 'Vertientes', 'Segura y ramblas']) ],
  { after: 2, q: 'El Segura desemboca en…', o: ['el Mediterráneo', 'el Atlántico', 'el Cantábrico', 'el Mar Menor'], a: 0, why: 'En Guardamar del Segura.' }),
R('gh1e-t6-paleolitico', 6, 'Paleolítico', 'Cazadores y recolectores', [
  { t: 'title', kick: 'TEMA 6', text: 'El Paleolítico', sub: 'la edad de la piedra tallada', d: 6, say: 'Tema seis. La Prehistoria: el Paleolítico.' },
  { t: 'table', head: 'Hominización', rows: [['Bipedismo', 'andar sobre dos pies'], ['Cerebro', 'más grande', 'c2'], ['Útiles', 'piedra tallada', 'c5']], d: 10 },
  { t: 'text', head: 'Neandertales', body: 'En la Sima de las Palomas y la Cueva de los Aviones.', d: 9 },
  { t: 'text', head: 'Vida nómada', body: 'Caza, pesca y recolección; el fuego cambió todo.', d: 9, try: 1, tryq: '¿Por qué eran nómadas?' },
  E(['Evolución humana', 'Nómadas', 'Arte rupestre']) ],
  { after: 2, q: 'En el Paleolítico la piedra se…', o: ['tallaba', 'pulía', 'fundía', 'compraba'], a: 0, why: 'Piedra tallada; la pulida llega en el Neolítico.' }),
R('gh1e-t7-neolitico', 7, 'Neolítico', 'Sembrar y quedarse', [
  { t: 'title', kick: 'TEMA 7', text: 'Neolítico y Metales', sub: 'agricultura y poblados', d: 6, say: 'Tema siete. El Neolítico y la Edad de los Metales.' },
  { t: 'table', head: 'Cambios', rows: [['Economía', 'agricultura y ganadería'], ['Vida', 'sedentaria', 'c2'], ['Útiles', 'piedra pulida, cerámica', 'c5']], d: 10 },
  { t: 'text', head: 'El Argar', body: 'La Bastida de Totana: un poblado con muralla de la Edad del Bronce.', d: 9 },
  { t: 'text', head: 'Metales', body: 'Cobre, bronce y hierro: armas, comercio y desigualdad.', d: 9, try: 1, tryq: '¿De qué dos metales se hace el bronce?' },
  E(['Revolución neolítica', 'Cobre, bronce, hierro', 'El Argar']) ],
  { after: 2, q: 'El bronce es una aleación de…', o: ['cobre y estaño', 'hierro y carbono', 'oro y plata', 'cobre y plomo'], a: 0, why: 'Más duro que el cobre solo.' }),
R('gh1e-t8-egipto', 8, 'Primeras civilizaciones', 'Ríos y escritura', [
  { t: 'title', kick: 'TEMA 8', text: 'Mesopotamia y Egipto', sub: 'las primeras civilizaciones', d: 6, say: 'Tema ocho. Mesopotamia y Egipto.' },
  { t: 'table', head: 'Comparar', rows: [['Mesopotamia', 'Tigris y Éufrates'], ['Egipto', 'Nilo', 'c2']], d: 10 },
  { t: 'text', head: 'Escritura', body: 'Hacia el 3200 a. C. empieza la Historia.', d: 9 },
  { t: 'text', head: 'Pirámides', body: 'Tumbas de faraones, como la de Keops en Guiza.', d: 9, try: 1, tryq: '¿Por qué nacen junto a grandes ríos?' },
  E(['Cuneiforme y jeroglíficos', 'Faraón', 'Zigurat y pirámide']) ],
  { after: 2, q: 'La Historia empieza con…', o: ['la escritura', 'el fuego', 'la agricultura', 'el hierro'], a: 0, why: 'Hacia el 3200 a. C. en Mesopotamia.' }),
R('gh1e-t9-grecia', 9, 'Grecia', 'Polis y democracia', [
  { t: 'title', kick: 'TEMA 9', text: 'La Grecia antigua', sub: 'polis, Atenas y Esparta', d: 6, say: 'Tema nueve. La Grecia antigua.' },
  { t: 'table', head: 'Dos polis', rows: [['Atenas', 'democracia, comercio'], ['Esparta', 'oligarquía, guerra', 'c2']], d: 10 },
  { t: 'text', head: 'Democracia', body: 'Votaban solo los ciudadanos varones: ni mujeres, ni metecos, ni esclavos.', d: 9 },
  { t: 'text', head: 'Alejandro', body: 'Un imperio hasta la India y la cultura helenística.', d: 9, try: 1, tryq: '¿En qué se diferencia de nuestra democracia?' },
  E(['Polis', 'Atenas y Esparta', 'Helenismo']) ],
  { after: 2, q: 'En Atenas podían votar…', o: ['los ciudadanos varones', 'todos los habitantes', 'las mujeres', 'los esclavos'], a: 0, why: 'Una minoría de la población.' }),
R('gh1e-t10-roma', 10, 'Roma', 'De aldea a imperio', [
  { t: 'title', kick: 'TEMA 10', text: 'Roma', sub: 'Monarquía, República, Imperio', d: 6, say: 'Tema diez. Roma.' },
  { t: 'table', head: 'Etapas', rows: [['753 a. C.', 'Monarquía'], ['509 a. C.', 'República', 'c2'], ['27 a. C.', 'Imperio', 'c4'], ['476', 'fin de Occidente', 'c5']], d: 10 },
  { t: 'text', head: 'Romanización', body: 'Latín, ciudades, calzadas y derecho por todo el Mediterráneo.', d: 9 },
  { t: 'text', head: 'Cristianismo', body: 'Perseguido, tolerado en 313 y oficial en 380.', d: 9, try: 1, tryq: '¿Qué idiomas actuales vienen del latín?' },
  E(['Tres etapas', 'Romanización', 'Cristianismo']) ],
  { after: 2, q: 'El primer emperador fue…', o: ['Augusto', 'Julio César', 'Rómulo', 'Nerón'], a: 0, why: 'Desde el 27 a. C.' }),
R('gh1e-t11-hispania', 11, 'Hispania', 'Qart Hadasht', [
  { t: 'title', kick: 'TEMA 11', text: 'Hispania', sub: 'íberos, cartagineses y romanos', d: 6, say: 'Tema once. Íberos, cartagineses e Hispania romana.' },
  { t: 'table', head: 'Cartagena', rows: [['227 a. C.', 'Asdrúbal funda Qart Hadasht'], ['209 a. C.', 'Escipión: Carthago Nova', 'c2']], d: 10 },
  { t: 'text', head: 'Íberos', body: 'El Cigarralejo de Mula y la Dama de Elche.', d: 9 },
  { t: 'text', head: 'Teatro romano', body: 'Descubierto en 1988, hoy es museo.', d: 9, try: 1, tryq: '¿Qué minas hicieron rica a Carthago Nova?' },
  E(['Pueblos prerromanos', 'Qart Hadasht', 'Carthago Nova']) ],
  { after: 2, q: 'Qart Hadasht la fundó…', o: ['Asdrúbal', 'Escipión', 'Augusto', 'Aníbal'], a: 0, why: 'Hacia el 227 a. C.' }),
R('gh1e-t12-legado', 12, 'Legado', 'Lo que nos dejaron', [
  { t: 'title', kick: 'TEMA 12', text: 'El legado clásico', sub: 'arte, lengua y derecho', d: 6, say: 'Tema doce. Arte y legado del mundo clásico.' },
  { t: 'table', head: 'Órdenes', rows: [['Dórico', 'sencillo'], ['Jónico', 'volutas', 'c2'], ['Corintio', 'hojas de acanto', 'c4']], d: 10 },
  { t: 'text', head: 'Roma', body: 'Arco, bóveda, hormigón: acueductos, puentes y anfiteatros.', d: 9 },
  { t: 'text', head: 'Hoy', body: 'Palabras, leyes, Juegos Olímpicos y teatro.', d: 9, try: 1, tryq: '¿Qué edificio de Cartagena es herencia romana?' },
  E(['Órdenes', 'Ingeniería romana', 'Legado vivo']) ],
  { after: 2, q: 'El capitel con hojas de acanto es…', o: ['corintio', 'dórico', 'jónico', 'toscano'], a: 0, why: 'El más decorado.' })
];
})();
