/* Reels de Historia de España. Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
window.REELS = [
R('h-t1-raices', 1, 'Raíces', 'De Carthago Nova a Guadalete', [
  { t: 'title', kick: 'TEMA 1', text: 'Raíces', sub: 'De la Prehistoria a los visigodos', d: 6, say: 'Tema uno. Mil años de historia antes de al-Ándalus.' },
  { t: 'table', head: 'Fechas ancla', rows: [['227 a. C.', 'Carthago Nova'], ['218 a. C.', 'llega Roma'], ['589', 'Recaredo católico'], ['711', 'Guadalete', 'c4']], d: 13 },
  { t: 'text', head: 'Romanización', body: 'Latín, derecho, ciudades, calzadas y cristianismo. Cartagena: teatro, foro y minas de plata.', d: 10 },
  { t: 'steps', head: 'Reino visigodo', items: ['Capital en Toledo', 'Leovigildo unifica', 'Recaredo: catolicismo (589)', 'Liber Iudiciorum (654)'], d: 12, try: 2, tryq: '¿Qué pasó en 589?' },
  { t: 'end', items: ['Cartagena fue cartaginesa, romana y bizantina', 'Romanización = cultura, no solo conquista', '711: fin del reino visigodo'], d: 7 } ],
  { after: 1, q: '¿Quién fundó Carthago Nova?', o: ['los cartagineses', 'los romanos', 'los griegos', 'los visigodos'], a: 0, why: 'Asdrúbal, hacia 227 a. C.' }),
R('h-t2-medieval', 2, 'Edad Media', 'Al-Ándalus y los reinos cristianos', [
  { t: 'title', kick: 'TEMA 2', text: 'Al-Ándalus', sub: 'y los reinos cristianos', d: 6, say: 'Tema dos. Ocho siglos de convivencia y conflicto.' },
  { t: 'table', head: 'Al-Ándalus', rows: [['711', 'conquista'], ['756', 'emirato independiente'], ['929', 'califato'], ['1031', 'taifas', 'c4']], d: 13 },
  { t: 'steps', head: 'Repoblación', items: ['Presura', 'Concejos', 'Órdenes militares', 'Repartimientos'], d: 12, try: 3, tryq: '¿Cómo se repobló Murcia?' },
  { t: 'text', head: 'Murcia', body: 'Protectorado castellano en 1243; Jaime I la conquista en 1266 y la entrega a Castilla.', d: 10 },
  { t: 'end', items: ['Califato: Abderramán III', 'Navas de Tolosa: 1212', 'Granada: 1492'], d: 7 } ],
  { after: 1, q: '¿Cuándo se proclamó el califato?', o: ['929', '711', '756', '1031'], a: 0, why: 'Abderramán III.' }),
R('h-t3-monarquia', 3, 'Edad Moderna', 'La Monarquía hispánica', [
  { t: 'title', kick: 'TEMA 3', text: 'Reyes Católicos y Austrias', sub: 'Auge y crisis', d: 6, say: 'Tema tres. De la unión dinástica a la crisis del siglo diecisiete.' },
  { t: 'table', head: '1492', rows: [['enero', 'Granada'], ['marzo', 'expulsión de los judíos'], ['abril', 'Capitulaciones de Santa Fe'], ['octubre', 'Colón llega a América', 'c4']], d: 13 },
  { t: 'steps', head: 'Herencia de Carlos I', items: ['Isabel: Castilla e Indias', 'Fernando: Aragón e Italia', 'Maximiliano: Austria', 'María: Países Bajos'], d: 13, try: 3, tryq: '¿De quién vienen los Países Bajos?' },
  { t: 'text', head: 'Siglo XVII', body: 'Validos, expulsión de los moriscos, rebeliones de 1640 y pérdida de la hegemonía.', d: 10 },
  { t: 'end', items: ['Unión dinástica, no fusión', 'Comunidades: Villalar 1521', 'Lepanto 1571, Armada 1588'], d: 7 } ],
  { after: 2, q: 'Los Países Bajos vienen de…', o: ['María de Borgoña', 'Isabel', 'Fernando', 'Juana'], a: 0, why: 'Abuela paterna de Carlos I.' }),
R('h-t4-borbones', 4, 'Siglo XVIII', 'Los Borbones', [
  { t: 'title', kick: 'TEMA 4', text: 'El siglo XVIII', sub: 'Nueva Planta e Ilustración', d: 6, say: 'Tema cuatro. Un nuevo modelo de Estado.' },
  { t: 'table', head: 'Guerra de Sucesión', rows: [['Felipe V', 'Borbón · Castilla'], ['Archiduque Carlos', 'Austria · Corona de Aragón'], ['Utrecht 1713', 'Gibraltar y Menorca a Gran Bretaña', 'c4']], d: 12 },
  { t: 'text', head: 'Nueva Planta', body: 'Fin de los fueros de Aragón, Valencia, Mallorca y Cataluña. Navarra y el País Vasco los conservan.', d: 11 },
  { t: 'steps', head: 'Carlos III', items: ['Motín de Esquilache (1766)', 'Expulsión de jesuitas (1767)', 'Libre comercio (1778)', 'Floridablanca, ministro murciano'], d: 13, try: 1, tryq: '¿Qué pasó después del motín?' },
  { t: 'end', items: ['Centralización', 'Reformas sin democracia', 'Cartagena, gran base naval'], d: 7 } ],
  { after: 2, q: '¿Quién conservó sus fueros?', o: ['Navarra y el País Vasco', 'Cataluña', 'Valencia', 'Aragón'], a: 0, why: 'Apoyaron a Felipe V.' }),
R('h-t5-cadiz', 5, '1808-1833', 'Guerra, Cádiz y Fernando VII', [
  { t: 'title', kick: 'TEMA 5', text: 'Crisis del Antiguo Régimen', sub: '1808-1833', d: 6, say: 'Tema cinco. Guerra, revolución y vuelta atrás.' },
  { t: 'steps', head: '1808', items: ['Motín de Aranjuez', 'Abdicaciones de Bayona', '2 de mayo', 'Juntas'], d: 12, try: 1, tryq: '¿Qué pasó en Bayona?' },
  { t: 'formula', label: 'Constitución de 1812, art. 3', f: 'La soberanía reside esencialmente en la Nación', note: 'Fin del poder absoluto del rey. Pero católica y sin libertad religiosa.', d: 11 },
  { t: 'table', head: 'Fernando VII', rows: [['1814-1820', 'absolutismo'], ['1820-1823', 'Trienio Liberal'], ['1823-1833', 'Década Ominosa', 'c4']], d: 11 },
  { t: 'end', items: ['Manifiesto de los Persas', 'Riego, 1820', 'Pragmática Sanción → carlismo'], d: 7 } ],
  { after: 2, q: 'La Constitución de 1812 establece la soberanía…', o: ['nacional', 'compartida', 'del rey', 'popular femenina'], a: 0, why: 'Art. 3.' }),
R('h-t6-liberal', 6, '1833-1874', 'El Estado liberal', [
  { t: 'title', kick: 'TEMA 6', text: 'El Estado liberal', sub: 'Isabel II y el Sexenio', d: 6, say: 'Tema seis. Constituciones, pronunciamientos y una revolución.' },
  { t: 'table', head: 'Constituciones', rows: [['1837', 'progresista'], ['1845', 'moderada: soberanía compartida'], ['1869', 'democrática: libertad de cultos', 'c4']], d: 12 },
  { t: 'text', head: 'Desamortizaciones', body: 'Mendizábal (1836): bienes de la Iglesia. Madoz (1855): también los de los ayuntamientos.', d: 10 },
  { t: 'steps', head: 'Sexenio', items: ['La Gloriosa (1868)', 'Amadeo I (1871)', 'I República (1873)', 'Cantón de Cartagena'], d: 13, try: 3, tryq: '¿Cuál fue el cantón más duradero?' },
  { t: 'end', items: ['Carlismo: tres guerras', 'Moderados y progresistas', '1874: Sagunto'], d: 7 } ],
  { after: 1, q: 'La constitución de 1845 es…', o: ['moderada', 'progresista', 'democrática', 'republicana'], a: 0, why: 'Soberanía compartida, sufragio muy restringido.' }),
R('h-t7-restauracion', 7, '1874-1931', 'La Restauración', [
  { t: 'title', kick: 'TEMA 7', text: 'La Restauración', sub: 'El turno y su crisis', d: 6, say: 'Tema siete. Estabilidad con elecciones amañadas.' },
  { t: 'steps', head: 'El turno', items: ['El rey elige Gobierno', 'Disolución de Cortes', 'Encasillado', 'Caciques y pucherazo'], d: 13, try: 2, tryq: '¿Qué es el encasillado?' },
  { t: 'text', head: '1898', body: 'Guerra con EE. UU. y Tratado de París: se pierden Cuba, Puerto Rico y Filipinas. Nace el regeneracionismo.', d: 11 },
  { t: 'table', head: 'Crisis', rows: [['1909', 'Semana Trágica'], ['1917', 'triple crisis'], ['1921', 'Annual'], ['1923', 'Primo de Rivera', 'c4']], d: 12 },
  { t: 'end', items: ['Cánovas y Sagasta', 'Constitución de 1876', '14 de abril de 1931'], d: 7 } ],
  { after: 1, q: 'El reparto previo de escaños se llamaba…', o: ['encasillado', 'pucherazo', 'turno', 'pronunciamiento'], a: 0, why: 'Desde Gobernación.' }),
R('h-t8-economia', 8, 'Economía', 'Industria y obreros', [
  { t: 'title', kick: 'TEMA 8', text: 'Economía y sociedad', sub: 'Siglos XIX y XX', d: 6, say: 'Tema ocho. Una industrialización tardía y desigual.' },
  { t: 'table', head: 'Focos', rows: [['Cataluña', 'textil'], ['País Vasco', 'siderurgia'], ['Asturias', 'carbón'], ['La Unión', 'plomo y plata', 'c4']], d: 12 },
  { t: 'text', head: 'Ferrocarril', body: 'Barcelona-Mataró en 1848; Ley de 1855; red radial con capital extranjero.', d: 10 },
  { t: 'table', head: 'Movimiento obrero', rows: [['Anarquismo', 'CNT 1910'], ['Socialismo', 'PSOE 1879, UGT 1888']], d: 10 },
  { t: 'end', items: ['Desamortizar = vender', 'Capital extranjero en minas', 'De estamentos a clases'], d: 7 } ],
  { after: 1, q: '¿Qué se extraía en La Unión?', o: ['plomo y plata', 'carbón', 'cobre', 'oro'], a: 0, why: 'Y cinc.' }),
R('h-t9-republica', 9, 'II República', 'La Segunda República', [
  { t: 'title', kick: 'TEMA 9', text: 'La II República', sub: '1931-1936', d: 6, say: 'Tema nueve. Cinco años de reformas y tensiones.' },
  { t: 'text', head: 'Constitución de 1931', body: 'Estado laico, Cortes unicamerales, autonomías y voto de las mujeres.', d: 10 },
  { t: 'table', head: 'Etapas', rows: [['1931-1933', 'bienio reformista (Azaña)'], ['1933-1935', 'radical-cedista'], ['1936', 'Frente Popular', 'c4']], d: 12 },
  { t: 'steps', head: 'Reformas', items: ['Agraria', 'Militar', 'Religiosa', 'Educativa'], d: 11, try: 0, tryq: '¿Qué reforma buscaba acabar con el latifundio?' },
  { t: 'end', items: ['Mujeres votan en 1933', 'Octubre de 1934', 'Golpe de julio de 1936'], d: 7 } ],
  { after: 1, q: 'Las mujeres votaron por primera vez en…', o: ['1933', '1931', '1936', '1977'], a: 0, why: 'Elecciones de noviembre.' }),
R('h-t10-guerra', 10, 'Guerra Civil', 'La Guerra Civil', [
  { t: 'title', kick: 'TEMA 10', text: 'La Guerra Civil', sub: '1936-1939', d: 6, say: 'Tema diez. Un golpe fallido que se convirtió en guerra.' },
  { t: 'steps', head: 'Fases', items: ['Avance hacia Madrid', 'Norte (Guernica)', 'Teruel y el Mediterráneo', 'Ebro y Cataluña'], d: 13, try: 3, tryq: '¿Cuál fue la batalla más larga?' },
  { t: 'table', head: 'Ayuda exterior', rows: [['Sublevados', 'Alemania e Italia'], ['República', 'URSS y Brigadas'], ['No Intervención', 'Reino Unido y Francia', 'c4']], d: 12 },
  { t: 'text', head: 'Cartagena', body: 'Base de la flota republicana hasta marzo de 1939. Desde su puerto salió el oro del Banco de España.', d: 10 },
  { t: 'end', items: ['Franco, jefe único', 'Represión en las dos zonas', '1 de abril de 1939'], d: 7 } ],
  { after: 2, q: 'Alemania e Italia ayudaron a…', o: ['los sublevados', 'la República', 'nadie', 'ambos'], a: 0, why: 'Legión Cóndor y CTV.' }),
R('h-t11-franquismo', 11, 'Franquismo', 'La dictadura de Franco', [
  { t: 'title', kick: 'TEMA 11', text: 'El franquismo', sub: '1939-1975', d: 6, say: 'Tema once. Casi cuarenta años de dictadura.' },
  { t: 'table', head: 'Pilares', rows: [['Ejército', 'poder'], ['Iglesia', 'nacionalcatolicismo'], ['Movimiento', 'partido único', 'c4']], d: 11 },
  { t: 'table', head: 'Exterior', rows: [['1946', 'aislamiento'], ['1953', 'Concordato y EE. UU.'], ['1955', 'ONU']], d: 11 },
  { t: 'steps', head: 'Economía', items: ['Autarquía', 'Plan de Estabilización 1959', 'Desarrollismo', 'Turismo y emigración'], d: 12, try: 1, tryq: '¿Qué plan cambió la economía?' },
  { t: 'end', items: ['Leyes Fundamentales', 'Represión y exilio', 'Muere Franco: 20-N-1975'], d: 7 } ],
  { after: 2, q: 'España entró en la ONU en…', o: ['1955', '1945', '1975', '1986'], a: 0, why: 'Guerra Fría.' }),
R('h-t12-transicion', 12, 'Transición', 'De la dictadura a la democracia', [
  { t: 'title', kick: 'TEMA 12', text: 'La Transición', sub: 'y la democracia', d: 6, say: 'Tema doce. De la ley a la ley.' },
  { t: 'steps', head: 'Pasos', items: ['Suárez y la Reforma Política (1976)', 'Elecciones (1977)', 'Constitución (1978)', 'PSOE gana (1982)'], d: 13, try: 2, tryq: '¿Cuándo se votó la Constitución?' },
  { t: 'formula', label: 'Constitución de 1978', f: 'Monarquía parlamentaria', note: 'Soberanía nacional, derechos, aconfesionalidad y autonomías.', d: 10 },
  { t: 'text', head: 'Región de Murcia', body: 'Estatuto de Autonomía en 1982. Asamblea Regional en Cartagena.', d: 9 },
  { t: 'end', items: ['23-F fracasa', 'CEE en 1986', 'Consenso y conflicto'], d: 7 } ],
  { after: 1, q: 'El referéndum constitucional fue el…', o: ['6 de diciembre de 1978', '15 de junio de 1977', '23 de febrero de 1981', '20 de noviembre de 1975'], a: 0, why: 'Día de la Constitución.' })
];
})();
