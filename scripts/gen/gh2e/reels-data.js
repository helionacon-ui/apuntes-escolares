/* Reels de Geografía e Historia (2.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('gh2-t1-germanicos', 1, 'Fin de Roma', 'Mil años empiezan', [
  { t: 'title', kick: 'TEMA 1', text: 'El fin de Roma', sub: 'y los reinos germánicos', d: 6, say: 'Tema uno. Empieza la Edad Media.' },
  { t: 'text', head: '476', body: 'Cae el último emperador de Occidente.', d: 9 },
  { t: 'table', head: 'Visigodos', rows: [['Capital', 'Toledo'], ['589', 'Recaredo, católico', 'c2'], ['711', 'Guadalete', 'c4']], d: 10 },
  { t: 'text', head: 'Tudmir', body: 'En 713 Teodomiro pacta con los musulmanes: así nace Tudmir.', d: 9, try: 1, tryq: '¿A qué siglo pertenece el año 711?' },
  E(['476', 'Visigodos en Toledo', 'Tudmir']) ],
  { after: 2, q: 'La Edad Media empieza en…', o: ['476', '711', '1492', '800'], a: 0, why: 'Fin del Imperio romano de Occidente.' }),
R('gh2-t2-imperios', 2, 'Imperios', 'Oriente y Occidente', [
  { t: 'title', kick: 'TEMA 2', text: 'Bizancio y Carlomagno', sub: 'dos imperios cristianos', d: 6, say: 'Tema dos. Bizancio y el Imperio carolingio.' },
  { t: 'table', head: 'Comparar', rows: [['Bizancio', 'Constantinopla, griego'], ['Carolingios', 'Aquisgrán, latín', 'c2']], d: 10 },
  { t: 'text', head: 'Justiniano', body: 'Derecho romano, Santa Sofía y hasta Cartagena fue bizantina.', d: 9 },
  { t: 'text', head: 'Carlomagno', body: 'Emperador en el año 800; condados y marcas.', d: 9, try: 1, tryq: '¿Qué fue la Marca Hispánica?' },
  E(['Bizancio hasta 1453', 'Carlomagno 800', 'Cisma de 1054']) ],
  { after: 2, q: 'Carlomagno fue coronado en…', o: ['800', '476', '1054', '711'], a: 0, why: 'En Roma, por el papa.' }),
R('gh2-t3-islam', 3, 'Islam', 'Una fe, un imperio', [
  { t: 'title', kick: 'TEMA 3', text: 'El islam', sub: 'origen y expansión', d: 6, say: 'Tema tres. El islam.' },
  { t: 'text', head: '622', body: 'La Hégira: Mahoma emigra a Medina.', d: 9 },
  { t: 'table', head: 'Cinco pilares', rows: [['Fe', 'oración'], ['Limosna', 'ayuno', 'c2'], ['Peregrinación', 'La Meca', 'c5']], d: 10 },
  { t: 'text', head: 'Legado', body: 'Números, álgebra, papel, norias y acequias.', d: 9, try: 1, tryq: '¿Qué palabras de la huerta vienen del árabe?' },
  E(['Mahoma y el Corán', 'Expansión rápida', 'Ciencia y regadío']) ],
  { after: 2, q: 'La Hégira fue en…', o: ['622', '711', '570', '929'], a: 0, why: 'Inicio del calendario musulmán.' }),
R('gh2-t4-alandalus', 4, 'Al-Ándalus', 'Ocho siglos', [
  { t: 'title', kick: 'TEMA 4', text: 'Al-Ándalus', sub: 'y la Murcia andalusí', d: 6, say: 'Tema cuatro. Al-Ándalus.' },
  { t: 'table', head: 'Etapas', rows: [['756', 'emirato'], ['929', 'califato', 'c2'], ['1031', 'taifas', 'c4'], ['1492', 'fin nazarí', 'c5']], d: 10 },
  { t: 'text', head: 'Murcia', body: 'Fundada en 825 por Abderramán II junto al Segura.', d: 9, try: 1, tryq: '¿Quién fue el Rey Lobo?' },
  { t: 'text', head: 'Huerta', body: 'Acequias, norias y azudes: herencia andalusí.', d: 9 },
  E(['Califato de Córdoba', 'Murcia 825', 'Regadío']) ],
  { after: 2, q: 'Murcia fue fundada en…', o: ['825', '711', '1266', '929'], a: 0, why: 'Por Abderramán II.' }),
R('gh2-t5-feudalismo', 5, 'Feudalismo', 'Rezar, combatir, trabajar', [
  { t: 'title', kick: 'TEMA 5', text: 'El feudalismo', sub: 'vasallos y estamentos', d: 6, say: 'Tema cinco. El feudalismo.' },
  { t: 'text', head: 'Vasallaje', body: 'Fidelidad a cambio de protección y un feudo.', d: 9 },
  { t: 'table', head: 'Estamentos', rows: [['Nobleza', 'combate'], ['Clero', 'reza', 'c2'], ['Campesinos', 'trabajan', 'c5']], d: 10 },
  { t: 'text', head: 'Señorío', body: 'Reserva para el señor y mansos para los campesinos.', d: 9, try: 1, tryq: '¿Quién cobraba el diezmo?' },
  E(['Vasallaje', 'Estamentos', 'Señorío']) ],
  { after: 2, q: 'El feudo era…', o: ['tierra entregada al vasallo', 'un impuesto', 'un castillo', 'un siervo'], a: 0, why: 'A cambio de fidelidad.' }),
R('gh2-t6-reinos', 6, 'Reinos cristianos', 'Del norte al sur', [
  { t: 'title', kick: 'TEMA 6', text: 'Los reinos cristianos', sub: 'expansión y repoblación', d: 6, say: 'Tema seis. Los reinos cristianos peninsulares.' },
  { t: 'table', head: 'Hitos', rows: [['722', 'Covadonga'], ['1085', 'Toledo', 'c2'], ['1212', 'Navas de Tolosa', 'c4'], ['1248', 'Sevilla', 'c5']], d: 10 },
  { t: 'text', head: 'Repoblar', body: 'Presura, fueros, órdenes militares y repartimientos.', d: 9, try: 1, tryq: '¿Por qué hay órdenes militares en el noroeste murciano?' },
  { t: 'text', head: 'Coronas', body: 'Castilla mira al sur; Aragón, al Mediterráneo.', d: 9 },
  E(['Expansión lenta', 'Repoblación', 'Dos coronas']) ],
  { after: 2, q: 'Las Navas de Tolosa fueron en…', o: ['1212', '1085', '722', '1492'], a: 0, why: 'Derrota almohade.' }),
R('gh2-t7-murcia', 7, 'Reino de Murcia', 'Un reino de frontera', [
  { t: 'title', kick: 'TEMA 7', text: 'El reino de Murcia', sub: 'en la Corona de Castilla', d: 6, say: 'Tema siete. El reino de Murcia medieval.' },
  { t: 'table', head: 'Fechas', rows: [['1243', 'Alcaraz'], ['1244', 'Almizra', 'c2'], ['1266', 'Jaime I', 'c4']], d: 10 },
  { t: 'text', head: 'Alfonso X', body: 'Partidas, Cantigas y feria; su corazón está en la catedral.', d: 9, try: 1, tryq: '¿Quiénes eran los mudéjares?' },
  { t: 'text', head: 'Frontera', body: 'Castillos de Lorca, Mula y Caravaca frente a Granada.', d: 9 },
  E(['Alcaraz 1243', 'Alfonso X', 'Frontera']) ],
  { after: 2, q: 'El Tratado de Alcaraz es de…', o: ['1243', '1266', '1304', '1492'], a: 0, why: 'Protectorado castellano.' }),
R('gh2-t8-ciudades', 8, 'Ciudades', 'El aire de la ciudad', [
  { t: 'title', kick: 'TEMA 8', text: 'Ciudades y comercio', sub: 'burgueses y gremios', d: 6, say: 'Tema ocho. Las ciudades medievales.' },
  { t: 'text', head: 'Renacer', body: 'Más cosechas, más gente y más comercio desde el siglo XI.', d: 9 },
  { t: 'table', head: 'Gremio', rows: [['Aprendiz', 'aprende'], ['Oficial', 'trabaja', 'c2'], ['Maestro', 'taller propio', 'c5']], d: 10 },
  { t: 'text', head: 'Murcia', body: 'Feria desde 1266; calles Platería y Trapería.', d: 9, try: 1, tryq: '¿Qué era la Hansa?' },
  E(['Burguesía', 'Gremios', 'Ferias']) ],
  { after: 2, q: 'En el gremio, quien tiene taller propio es el…', o: ['maestro', 'oficial', 'aprendiz', 'vasallo'], a: 0, why: 'Tras la obra maestra.' }),
R('gh2-t9-cultura', 9, 'Cultura', 'Monjes y estudiantes', [
  { t: 'title', kick: 'TEMA 9', text: 'Iglesia y cultura', sub: 'monasterios y universidades', d: 6, say: 'Tema nueve. La Iglesia y la cultura medieval.' },
  { t: 'text', head: 'Monasterios', body: 'Rezar, trabajar y copiar libros.', d: 9 },
  { t: 'table', head: 'Cultura', rows: [['Universidad', 'Salamanca 1218'], ['Traductores', 'Toledo', 'c2'], ['Camino', 'Santiago', 'c5']], d: 10 },
  { t: 'text', head: 'Lenguas', body: 'Del latín nacen el castellano, el catalán, el gallego…', d: 9, try: 1, tryq: '¿Qué son las Glosas Emilianenses?' },
  E(['Monasterios', 'Universidades', 'Lenguas romances']) ],
  { after: 2, q: 'La Universidad de Salamanca se fundó en…', o: ['1218', '1492', '1085', '800'], a: 0, why: 'Una de las más antiguas.' }),
R('gh2-t10-romanico', 10, 'Románico', 'Fortalezas de Dios', [
  { t: 'title', kick: 'TEMA 10', text: 'El arte románico', sub: 'siglos XI y XII', d: 6, say: 'Tema diez. El arte románico.' },
  { t: 'table', head: 'Rasgos', rows: [['Arco', 'medio punto'], ['Bóveda', 'de cañón', 'c2'], ['Muros', 'gruesos', 'c5']], d: 10 },
  { t: 'text', head: 'Escultura', body: 'Portadas y capiteles: libros de piedra.', d: 9, try: 1, tryq: '¿Qué es un Pantocrátor?' },
  { t: 'text', head: 'Camino', body: 'El Camino de Santiago difundió el románico.', d: 9 },
  E(['Medio punto', 'Muros gruesos', 'Libros de piedra']) ],
  { after: 2, q: 'El arco románico es…', o: ['de medio punto', 'apuntado', 'de herradura', 'lobulado'], a: 0, why: 'Semicircular.' }),
R('gh2-t11-gotico', 11, 'Gótico', 'Altura y luz', [
  { t: 'title', kick: 'TEMA 11', text: 'El arte gótico', sub: 'siglos XII a XV', d: 6, say: 'Tema once. El arte gótico.' },
  { t: 'table', head: 'Rasgos', rows: [['Arco', 'apuntado'], ['Bóveda', 'de crucería', 'c2'], ['Apoyos', 'arbotantes', 'c4']], d: 10 },
  { t: 'text', head: 'Luz', body: 'Muros finos y grandes vidrieras.', d: 9 },
  { t: 'text', head: 'Murcia', body: 'Catedral gótica desde 1394 y capilla de los Vélez.', d: 9, try: 1, tryq: '¿Es gótica la fachada de la catedral de Murcia?' },
  E(['Apuntado', 'Arbotantes', 'Vidrieras']) ],
  { after: 2, q: 'El arbotante sirve para…', o: ['llevar el empuje fuera', 'decorar', 'iluminar', 'sostener campanas'], a: 0, why: 'Hasta el contrafuerte.' }),
R('gh2-t12-crisis', 12, 'Crisis', 'Hambre, peste y guerra', [
  { t: 'title', kick: 'TEMA 12', text: 'La crisis del siglo XIV', sub: 'y el fin de la Edad Media', d: 6, say: 'Tema doce. La crisis de la Baja Edad Media.' },
  { t: 'table', head: 'Crisis', rows: [['Hambre', 'malas cosechas'], ['Peste', '1348', 'c4'], ['Guerra', 'Cien Años', 'c2']], d: 10 },
  { t: 'text', head: 'Peste negra', body: 'Murió entre un tercio y la mitad de los europeos.', d: 9, try: 1, tryq: '¿Qué causaba la peste?' },
  { t: 'text', head: 'Final', body: '1453 Constantinopla, 1469 boda de Isabel y Fernando, 1492.', d: 9 },
  E(['Peste negra', 'Revueltas', 'Nueva época']) ],
  { after: 2, q: 'La peste negra llegó en…', o: ['1348', '1212', '1492', '1085'], a: 0, why: 'Desde el mar Negro.' })
];
})();
