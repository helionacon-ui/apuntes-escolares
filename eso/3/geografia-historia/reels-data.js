/* Reels de Geografía e Historia (3.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('gh3-t1-poblacion', 1, 'Población', 'Contar personas', [
  { t: 'title', kick: 'TEMA 1', text: 'La población', sub: 'del mundo, de España y de Murcia', d: 6, say: 'Tema uno. Cómo se estudia la población.' },
  { t: 'table', head: 'Tasas', rows: [['Natalidad', 'nacidos por mil habitantes'], ['Mortalidad', 'fallecidos por mil'], ['Crecimiento natural', 'natalidad menos mortalidad', 'c5']], d: 10 },
  { t: 'text', head: 'Pirámides', body: 'Base ancha: población joven. Base estrecha y cima ancha: población envejecida.', d: 9, try: 1, tryq: '¿Cómo es la pirámide de España?' },
  { t: 'text', head: 'Región de Murcia', body: 'Una de las comunidades más jóvenes de España, aunque también envejece.', d: 9 },
  E(['Tasas por mil', 'Pirámide', 'Envejecimiento']) ],
  { after: 2, q: 'Una pirámide de base estrecha indica…', o: ['población envejecida', 'mucha natalidad', 'guerra reciente', 'emigración'], a: 0, why: 'Nacen pocos niños.' }),
R('gh3-t2-migraciones', 2, 'Migraciones', 'Gente en movimiento', [
  { t: 'title', kick: 'TEMA 2', text: 'Las migraciones', sub: 'causas y consecuencias', d: 6, say: 'Tema dos. Por qué las personas cambian de lugar.' },
  { t: 'table', head: 'Causas', rows: [['Económicas', 'buscar trabajo'], ['Políticas', 'guerras, persecución', 'c4'], ['Ambientales', 'sequías, desastres']], d: 10 },
  { t: 'text', head: 'Saldo migratorio', body: 'Inmigrantes que llegan menos emigrantes que se van.', d: 9, try: 1, tryq: '¿Qué es un refugiado?' },
  { t: 'text', head: 'Murcia', body: 'Fue tierra de emigración y hoy recibe inmigrantes que trabajan en el campo y los servicios.', d: 9 },
  E(['Emigrar e inmigrar', 'Causas', 'Diversidad']) ],
  { after: 2, q: 'El saldo migratorio es…', o: ['inmigrantes menos emigrantes', 'nacimientos menos muertes', 'habitantes por km²', 'turistas al año'], a: 0, why: 'Mide el efecto de las migraciones.' }),
R('gh3-t3-ciudades', 3, 'Ciudades', 'Leer una ciudad', [
  { t: 'title', kick: 'TEMA 3', text: 'Las ciudades', sub: 'y el mundo urbano', d: 6, say: 'Tema tres. Cómo crecen y se organizan las ciudades.' },
  { t: 'table', head: 'Partes', rows: [['Casco antiguo', 'calles estrechas'], ['Ensanche', 'siglo XIX, calles anchas', 'c2'], ['Periferia', 'barrios y polígonos']], d: 10 },
  { t: 'text', head: 'Planos', body: 'Irregular, ortogonal en cuadrícula o radiocéntrico.', d: 9, try: 1, tryq: '¿Qué plano tiene un ensanche?' },
  { t: 'text', head: 'Retos', body: 'Tráfico, vivienda, contaminación y zonas verdes.', d: 9 },
  E(['Casco, ensanche, periferia', 'Tres planos', 'Ciudad sostenible']) ],
  { after: 2, q: 'El plano en cuadrícula se llama…', o: ['ortogonal', 'irregular', 'radiocéntrico', 'lineal'], a: 0, why: 'Calles que se cortan en ángulo recto.' }),
R('gh3-t4-economia', 4, 'Economía', 'Producir y repartir', [
  { t: 'title', kick: 'TEMA 4', text: 'La actividad económica', sub: 'sectores y sistemas', d: 6, say: 'Tema cuatro. Cómo producimos lo que necesitamos.' },
  { t: 'table', head: 'Sectores', rows: [['Primario', 'naturaleza'], ['Secundario', 'transformación', 'c2'], ['Terciario', 'servicios', 'c5']], d: 10 },
  { t: 'text', head: 'Sistemas', body: 'Mercado, planificación o economía mixta como la española.', d: 9, try: 1, tryq: '¿En qué sector trabaja un camarero?' },
  { t: 'text', head: 'España', body: 'Tres de cada cuatro empleos son del sector terciario.', d: 9 },
  E(['Tres sectores', 'Factores de producción', 'Economía mixta']) ],
  { after: 2, q: 'Una conservera pertenece al sector…', o: ['secundario', 'primario', 'terciario', 'cuaternario'], a: 0, why: 'Transforma alimentos.' }),
R('gh3-t5-primario', 5, 'Campo e industria', 'Agua, fábricas y energía', [
  { t: 'title', kick: 'TEMA 5', text: 'Agricultura, industria', sub: 'y energía', d: 6, say: 'Tema cinco. Del campo a la fábrica.' },
  { t: 'text', head: 'Huerta de Europa', body: 'Regadío intensivo que depende del trasvase, los acuíferos y las desaladoras.', d: 9 },
  { t: 'text', head: 'Industria', body: 'Se sitúa cerca de materias primas, energía, transporte y mercado.', d: 9, try: 1, tryq: '¿Por qué hay una refinería en Escombreras?' },
  { t: 'table', head: 'Energía', rows: [['Renovable', 'sol, viento, agua', 'c6'], ['No renovable', 'petróleo, gas, carbón, uranio', 'c4']], d: 10 },
  E(['Agua escasa', 'Localización', 'Renovables']) ],
  { after: 2, q: 'Es renovable…', o: ['la eólica', 'el gas', 'el carbón', 'el petróleo'], a: 0, why: 'El viento no se agota.' }),
R('gh3-t6-servicios', 6, 'Servicios', 'Un mundo conectado', [
  { t: 'title', kick: 'TEMA 6', text: 'Servicios y globalización', sub: 'turismo, comercio, transporte', d: 6, say: 'Tema seis. El sector que más empleo da.' },
  { t: 'text', head: 'Turismo', body: 'Sol y playa, cultural y rural. Crea empleo y también presión sobre el agua y la vivienda.', d: 9 },
  { t: 'text', head: 'Globalización', body: 'Productos, dinero e información recorren el mundo en poco tiempo.', d: 9, try: 1, tryq: '¿Qué mide el IDH?' },
  { t: 'table', head: 'Medir el desarrollo', rows: [['PIB por habitante', 'riqueza'], ['IDH', 'salud, educación y renta', 'c6']], d: 10 },
  E(['Terciario', 'Globalización', 'IDH y ODS']) ],
  { after: 2, q: 'El IDH combina…', o: ['salud, educación y renta', 'solo renta', 'turistas y población', 'exportaciones'], a: 0, why: 'Tres dimensiones del desarrollo.' }),
R('gh3-t7-renacimiento', 7, 'Renacimiento', 'El ser humano al centro', [
  { t: 'title', kick: 'TEMA 7', text: 'Humanismo y Renacimiento', sub: 'siglos XV y XVI', d: 6, say: 'Tema siete. Europa vuelve a mirar a Grecia y Roma.' },
  { t: 'text', head: 'Humanismo', body: 'Antropocentrismo, estudio de los clásicos y confianza en la razón.', d: 9 },
  { t: 'text', head: 'Imprenta', body: 'Gutenberg, hacia 1450: los libros se multiplican.', d: 9, try: 1, tryq: '¿Quién pintó la Capilla Sixtina?' },
  { t: 'table', head: 'Arte', rows: [['Quattrocento', 'Florencia: Brunelleschi, Botticelli'], ['Cinquecento', 'Roma: Leonardo, Miguel Ángel, Rafael', 'c2']], d: 10 },
  E(['Antropocentrismo', 'Imprenta', 'Perspectiva']) ],
  { after: 2, q: 'El Renacimiento nació en…', o: ['Italia', 'España', 'Inglaterra', 'Alemania'], a: 0, why: 'En Florencia.' }),
R('gh3-t8-descubrimientos', 8, 'Descubrimientos', 'Nuevos mundos', [
  { t: 'title', kick: 'TEMA 8', text: 'Los descubrimientos', sub: 'y América', d: 6, say: 'Tema ocho. Los europeos cruzan los océanos.' },
  { t: 'table', head: 'Viajes', rows: [['1492', 'Colón llega a América'], ['1498', 'Gama llega a la India', 'c2'], ['1522', 'Elcano da la vuelta al mundo', 'c5']], d: 10 },
  { t: 'text', head: 'América', body: 'Mayas, aztecas e incas; conquista de Cortés y Pizarro.', d: 9, try: 1, tryq: '¿Qué se repartió en Tordesillas?' },
  { t: 'text', head: 'Consecuencias', body: 'Intercambio de alimentos y animales, mestizaje y una gran caída de la población indígena.', d: 9 },
  E(['Causas', 'Viajes', 'Consecuencias']) ],
  { after: 2, q: 'La primera vuelta al mundo la completó…', o: ['Elcano', 'Colón', 'Gama', 'Cortés'], a: 0, why: 'En 1522.' }),
R('gh3-t9-reformas', 9, 'Reformas', 'Europa se divide', [
  { t: 'title', kick: 'TEMA 9', text: 'Las reformas religiosas', sub: 'siglo XVI', d: 6, say: 'Tema nueve. La cristiandad occidental se divide.' },
  { t: 'text', head: '1517', body: 'Lutero critica las indulgencias: salvación por la fe y Biblia para todos.', d: 9 },
  { t: 'table', head: 'Confesiones', rows: [['Luteranos', 'Alemania'], ['Calvinistas', 'Ginebra', 'c2'], ['Anglicanos', 'Inglaterra', 'c3']], d: 10 },
  { t: 'text', head: 'Contrarreforma', body: 'Trento, seminarios y jesuitas.', d: 9, try: 1, tryq: '¿Qué fue el Concilio de Trento?' },
  E(['Lutero', 'Calvino y Enrique VIII', 'Trento']) ],
  { after: 2, q: 'La predestinación la defendía…', o: ['Calvino', 'Lutero', 'el papa', 'Erasmo'], a: 0, why: 'Dios ya ha elegido a los salvados.' }),
R('gh3-t10-austrias', 10, 'Monarquía Hispánica', 'Un imperio mundial', [
  { t: 'title', kick: 'TEMA 10', text: 'Reyes Católicos y Austrias', sub: 'la Monarquía Hispánica', d: 6, say: 'Tema diez. La gran potencia del siglo dieciséis.' },
  { t: 'text', head: 'Reyes Católicos', body: 'Unión dinástica, Granada y América en 1492.', d: 9 },
  { t: 'table', head: 'Austrias mayores', rows: [['Carlos I', '1516-1556'], ['Felipe II', '1556-1598', 'c2']], d: 10 },
  { t: 'text', head: 'Cartagena', body: 'Base de galeras y puerto fortificado del Mediterráneo.', d: 9, try: 1, tryq: '¿Contra quién se luchó en Lepanto?' },
  E(['1469 y 1492', 'Carlos I = Carlos V', 'Lepanto y la Invencible']) ],
  { after: 2, q: 'Lepanto fue en…', o: ['1571', '1492', '1588', '1648'], a: 0, why: 'Contra los otomanos.' }),
R('gh3-t11-siglo-xvii', 11, 'Siglo XVII', 'Crisis y ciencia', [
  { t: 'title', kick: 'TEMA 11', text: 'El siglo XVII', sub: 'crisis, absolutismo y ciencia', d: 6, say: 'Tema once. Un siglo de crisis y de descubrimientos.' },
  { t: 'table', head: 'Crisis', rows: [['Hambre', 'malas cosechas'], ['Peste', 'epidemias', 'c4'], ['Guerra', 'Treinta Años']], d: 10 },
  { t: 'text', head: 'Política', body: 'Luis XIV absoluto; en Inglaterra manda el Parlamento.', d: 9, try: 1, tryq: '¿Qué era un valido?' },
  { t: 'text', head: 'Ciencia', body: 'Galileo, Kepler y Newton: observar, experimentar y medir.', d: 9 },
  E(['Crisis', 'Absolutismo', 'Revolución científica']) ],
  { after: 2, q: 'La gravitación universal la formuló…', o: ['Newton', 'Galileo', 'Kepler', 'Copérnico'], a: 0, why: 'En 1687.' }),
R('gh3-t12-barroco', 12, 'Barroco', 'Arte que emociona', [
  { t: 'title', kick: 'TEMA 12', text: 'El Barroco', sub: 'y la Región en la Edad Moderna', d: 6, say: 'Tema doce. Un arte para conmover.' },
  { t: 'table', head: 'Comparar', rows: [['Renacimiento', 'calma, recta, luz uniforme'], ['Barroco', 'movimiento, curva, claroscuro', 'c2']], d: 10 },
  { t: 'text', head: 'Siglo de Oro', body: 'Cervantes, Lope, Calderón; Velázquez y Las Meninas.', d: 9, try: 1, tryq: '¿Quién hizo la fachada de la catedral de Murcia?' },
  { t: 'text', head: 'Murcia', body: 'Fachada de Jaime Bort y pasos de Salzillo.', d: 9 },
  E(['Movimiento', 'Velázquez', 'Bort y Salzillo']) ],
  { after: 2, q: 'El tenebrismo es típico de…', o: ['Caravaggio', 'Rafael', 'Botticelli', 'Brunelleschi'], a: 0, why: 'Contrastes fuertes de luz.' })
];
})();
