/* Reels de Historia del Mundo Contemporáneo (1.º Bachillerato). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('hm1-t1-antiguo', 1, 'Antiguo Régimen', 'Privilegios y razón', [
  { t: 'title', kick: 'TEMA 1', text: 'El Antiguo Régimen', sub: 'y la Ilustración', d: 6, say: 'Tema uno. El mundo antes de las revoluciones.' },
  { t: 'table', head: 'Estamentos', rows: [['Nobleza', 'privilegiada'], ['Clero', 'privilegiado'], ['Tercer estado', 'paga', 'c5']], d: 10 },
  { t: 'text', head: 'Absolutismo', body: 'El rey concentra todos los poderes y dice que vienen de Dios.', d: 9, try: 1, tryq: '¿Quién propuso separar los poderes?' },
  { t: 'text', head: 'Ilustración', body: 'Razón, tolerancia, progreso: Locke, Montesquieu, Voltaire, Rousseau.', d: 10 },
  E(['Estamento = nacimiento', 'Rey absoluto', 'La razón contra el privilegio']) ],
  { after: 2, q: 'La separación de poderes la propuso…', o: ['Voltaire', 'Montesquieu', 'Luis XIV', 'Adam Smith'], a: 1, why: 'El espíritu de las leyes.' }),
R('hm1-t2-revolucion', 2, 'Revoluciones', 'Libertad, igualdad, fraternidad', [
  { t: 'title', kick: 'TEMA 2', text: 'Las revoluciones', sub: '1776 y 1789', d: 6, say: 'Tema dos. Las revoluciones que acabaron con el Antiguo Régimen.' },
  { t: 'text', head: 'Estados Unidos', body: '1776: independencia. 1787: primera constitución escrita.', d: 9 },
  { t: 'table', head: 'Francia', rows: [['1789', 'Bastilla y Derechos'], ['1793', 'Terror'], ['1799', 'Napoleón', 'c4']], d: 11, try: 1, tryq: '¿Qué día cayó la Bastilla?' },
  { t: 'text', head: 'Límites', body: 'Olympe de Gouges reclamó los derechos de la mujer.', d: 8 },
  E(['Fin de los estamentos', 'Soberanía nacional', 'Derechos, pero no para todos']) ],
  { after: 2, q: 'La Bastilla cayó el…', o: ['4 de julio de 1776', '14 de julio de 1789', '18 de brumario', '1815'], a: 1, why: 'Fiesta nacional francesa.' }),
R('hm1-t3-liberalismo', 3, 'Liberalismo', 'Naciones y constituciones', [
  { t: 'title', kick: 'TEMA 3', text: 'Liberalismo y nacionalismo', sub: '1815-1871', d: 6, say: 'Tema tres. De la Restauración a las unificaciones.' },
  { t: 'text', head: 'Viena 1815', body: 'Los reyes intentan volver al absolutismo.', d: 8 },
  { t: 'table', head: 'Oleadas', rows: [['1820', 'sur de Europa'], ['1830', 'Francia, Bélgica'], ['1848', 'toda Europa', 'c5']], d: 10, try: 1, tryq: '¿Qué Estado unificó Alemania?' },
  { t: 'text', head: 'Unificaciones', body: 'Italia 1861 (Piamonte). Alemania 1871 (Prusia, Bismarck).', d: 10 },
  E(['Restauración', '1820, 1830, 1848', 'Italia y Alemania']) ],
  { after: 2, q: 'La unificación alemana la dirigió…', o: ['Austria', 'Baviera', 'Prusia', 'Francia'], a: 2, why: 'Bismarck.' }),
R('hm1-t4-industria', 4, 'Industria', 'Máquinas que cambiaron el mundo', [
  { t: 'title', kick: 'TEMA 4', text: 'La Revolución industrial', sub: 'Vapor y electricidad', d: 6, say: 'Tema cuatro. La Revolución industrial.' },
  { t: 'table', head: 'Dos revoluciones', rows: [['1.ª', 'carbón, vapor, textil'], ['2.ª', 'electricidad, petróleo', 'c4']], d: 10 },
  { t: 'text', head: 'Ferrocarril', body: '1830: Liverpool-Mánchester. El transporte se abarata.', d: 9, try: 1, tryq: '¿Dónde empezó todo?' },
  { t: 'text', head: 'La Unión', body: 'Plomo y plata de la Sierra Minera para la industria europea.', d: 9 },
  E(['Empieza en Gran Bretaña', 'Ciudades y proletariado', 'También contaminación']) ],
  { after: 2, q: 'La Revolución industrial empezó en…', o: ['Alemania', 'EE. UU.', 'Francia', 'Gran Bretaña'], a: 3, why: 'Finales del XVIII.' }),
R('hm1-t5-obrero', 5, 'Movimiento obrero', 'Los trabajadores se organizan', [
  { t: 'title', kick: 'TEMA 5', text: 'El movimiento obrero', sub: 'Y las sufragistas', d: 6, say: 'Tema cinco. La lucha de los trabajadores.' },
  { t: 'text', head: 'Cuestión social', body: 'Catorce horas de trabajo, niños en las fábricas, barrios insalubres.', d: 9 },
  { t: 'table', head: 'Ideologías', rows: [['Marx', 'partido, Estado obrero'], ['Bakunin', 'sin Estado', 'c5']], d: 10, try: 1, tryq: '¿Quién quería abolir el Estado ya?' },
  { t: 'text', head: 'Sufragistas', body: 'Nueva Zelanda, 1893. España, 1931.', d: 8 },
  E(['Ludismo → sindicatos → partidos', 'Marx frente a Bakunin', '1.º de Mayo']) ],
  { after: 2, q: 'Abolir el Estado de inmediato es idea…', o: ['marxista', 'liberal', 'anarquista', 'conservadora'], a: 2, why: 'Bakunin.' }),
R('hm1-t6-imperialismo', 6, 'Imperialismo', 'El reparto del mundo', [
  { t: 'title', kick: 'TEMA 6', text: 'Imperialismo', sub: '1870-1914', d: 6, say: 'Tema seis. Las potencias se reparten el mundo.' },
  { t: 'text', head: 'Causas', body: 'Materias primas, mercados, prestigio y racismo.', d: 9 },
  { t: 'text', head: 'Berlín 1884-1885', body: 'Reglas para repartirse África.', d: 8, try: 1, tryq: '¿Qué es un protectorado?' },
  { t: 'table', head: 'Formas', rows: [['Colonia', 'gobierno directo'], ['Protectorado', 'autoridad local controlada'], ['Dominio', 'autogobierno', 'c4']], d: 11 },
  E(['Economía y prestigio', 'Fronteras artificiales', 'Rivalidades → guerra']) ],
  { after: 2, q: 'En un protectorado…', o: ['gobierna la metrópoli directamente', 'se mantiene una autoridad local controlada', 'hay autogobierno pleno', 'no hay control'], a: 1, why: 'Por ejemplo, Marruecos.' }),
R('hm1-t7-guerra', 7, 'Gran Guerra', 'La guerra de las trincheras', [
  { t: 'title', kick: 'TEMA 7', text: 'La Primera Guerra Mundial', sub: 'Y la Revolución rusa', d: 6, say: 'Tema siete. La Gran Guerra y la Revolución rusa.' },
  { t: 'text', head: 'Sarajevo', body: '28 de junio de 1914: el atentado activa las alianzas.', d: 9 },
  { t: 'text', head: '1917', body: 'Entra EE. UU. y Rusia hace dos revoluciones.', d: 9, try: 1, tryq: '¿Quién dirigió la revolución de octubre?' },
  { t: 'table', head: 'Versalles 1919', rows: [['Alemania', 'culpable, paga'], ['Imperios', 'desaparecen'], ['Sociedad de Naciones', 'nace', 'c4']], d: 11 },
  E(['Alianzas + nacionalismo', 'Guerra total', 'Lenin y la URSS']) ],
  { after: 2, q: 'La revolución de octubre la dirigió…', o: ['Nicolás II', 'Stalin', 'Kérenski', 'Lenin'], a: 3, why: 'Bolcheviques.' }),
R('hm1-t8-crisis', 8, 'Entreguerras', 'Del crac a los dictadores', [
  { t: 'title', kick: 'TEMA 8', text: 'Entreguerras', sub: 'Crisis y totalitarismos', d: 6, say: 'Tema ocho. La crisis de 1929 y los totalitarismos.' },
  { t: 'text', head: 'Crac de 1929', body: 'La bolsa de Wall Street se hunde en octubre.', d: 8 },
  { t: 'text', head: 'New Deal', body: 'Roosevelt: el Estado invierte para salir de la crisis.', d: 9, try: 1, tryq: '¿Cuándo fue Hitler canciller?' },
  { t: 'table', head: 'Totalitarismos', rows: [['Mussolini', '1922'], ['Hitler', '1933'], ['Stalin', 'URSS', 'c4']], d: 10 },
  E(['Especulación → crac', 'Estado interviene', 'Partido único y terror']) ],
  { after: 2, q: 'Hitler fue nombrado canciller en…', o: ['1922', '1929', '1933', '1939'], a: 2, why: 'Enero de 1933.' }),
R('hm1-t9-segunda', 9, 'Segunda Guerra', 'La guerra más mortífera', [
  { t: 'title', kick: 'TEMA 9', text: 'La Segunda Guerra Mundial', sub: '1939-1945', d: 6, say: 'Tema nueve. La Segunda Guerra Mundial y el Holocausto.' },
  { t: 'table', head: 'Fases', rows: [['1939-41', 'el Eje avanza'], ['1942-43', 'el giro'], ['1944-45', 'ganan los Aliados', 'c4']], d: 11 },
  { t: 'text', head: 'Holocausto', body: 'Seis millones de judíos asesinados en un genocidio planificado.', d: 10, try: 1, tryq: '¿Qué batalla cambió el frente oriental?' },
  { t: 'text', head: 'Después', body: 'ONU (1945) y Declaración Universal de Derechos Humanos (1948).', d: 9 },
  E(['Polonia 1939', 'Stalingrado y Normandía', 'Nunca más']) ],
  { after: 2, q: 'La gran derrota alemana en el Este fue…', o: ['Stalingrado', 'Normandía', 'Midway', 'Verdún'], a: 0, why: '1942-1943.' }),
R('hm1-t10-fria', 10, 'Guerra Fría', 'Dos mundos enfrentados', [
  { t: 'title', kick: 'TEMA 10', text: 'La Guerra Fría', sub: 'Y la descolonización', d: 6, say: 'Tema diez. La Guerra Fría y la descolonización.' },
  { t: 'table', head: 'Bloques', rows: [['EE. UU.', 'OTAN 1949'], ['URSS', 'Varsovia 1955', 'c4']], d: 10 },
  { t: 'text', head: 'Crisis', body: 'Berlín, Corea, Cuba, Vietnam.', d: 8, try: 1, tryq: '¿Cuándo se construyó el muro de Berlín?' },
  { t: 'text', head: 'Descolonización', body: 'India 1947 con Gandhi; África hacia 1960; Bandung 1955.', d: 10 },
  E(['Sin guerra directa', 'Telón de acero', 'Nuevos países']) ],
  { after: 2, q: 'El muro de Berlín se construyó en…', o: ['1949', '1961', '1989', '1945'], a: 1, why: 'Cayó en 1989.' }),
R('hm1-t11-global', 11, 'Globalización', 'Un mundo conectado', [
  { t: 'title', kick: 'TEMA 11', text: 'Mundo global y Europa', sub: 'De 1989 a hoy', d: 6, say: 'Tema once. El fin de la URSS, la globalización y la Unión Europea.' },
  { t: 'text', head: '1989-1991', body: 'Cae el Muro y se disuelve la URSS.', d: 8 },
  { t: 'table', head: 'Europa', rows: [['1957', 'Roma'], ['1986', 'España'], ['1992', 'Maastricht'], ['2002', 'euro', 'c4']], d: 11, try: 1, tryq: '¿Cuándo entró España en la CEE?' },
  { t: 'text', head: 'Globalización', body: 'Comercio, finanzas e internet a escala mundial.', d: 8 },
  E(['Fin de la bipolaridad', 'Unión Europea', 'Ventajas y riesgos']) ],
  { after: 2, q: 'España entró en la CEE en…', o: ['1978', '1992', '1986', '2002'], a: 2, why: '1 de enero de 1986.' }),
R('hm1-t12-retos', 12, 'Retos', 'Pensar el presente', [
  { t: 'title', kick: 'TEMA 12', text: 'Retos del mundo actual', sub: 'Y compromiso cívico', d: 6, say: 'Tema doce. Los retos del presente vistos con ojos de historiador.' },
  { t: 'table', head: 'Retos', rows: [['Clima', 'París 2015'], ['Migraciones', 'asilo'], ['Desigualdad', 'Agenda 2030', 'c4']], d: 10 },
  { t: 'text', head: 'Fuentes', body: '¿Quién lo dice, cuándo, con qué pruebas?', d: 9, try: 1, tryq: '¿Cuántos ODS tiene la Agenda 2030?' },
  { t: 'text', head: 'Cerca', body: 'Mar Menor, sequía, migraciones en la Región de Murcia.', d: 8 },
  E(['Raíces históricas', 'Contrasta fuentes', 'Participa']) ],
  { after: 2, q: 'La Agenda 2030 tiene…', o: ['10 objetivos', '17 objetivos', '30 objetivos', '5 objetivos'], a: 1, why: 'Objetivos de Desarrollo Sostenible.' })
];
})();
