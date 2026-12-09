/* Reels de Geografía e Historia (4.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('gh4-t1-antiguo', 1, 'Antiguo Régimen', 'Privilegios y razón', [
  { t: 'title', kick: 'TEMA 1', text: 'El Antiguo Régimen', sub: 'y la Ilustración', d: 6, say: 'Tema uno. Cómo era el mundo antes de las revoluciones.' },
  { t: 'table', head: 'Estamentos', rows: [['Nobleza', 'privilegiada'], ['Clero', 'privilegiado'], ['Tercer estado', 'paga impuestos', 'c5']], d: 10 },
  { t: 'text', head: 'Absolutismo', body: 'El rey reúne todos los poderes y dice que vienen de Dios.', d: 9, try: 1, tryq: '¿Quién propuso separar los poderes?' },
  { t: 'text', head: 'Ilustración', body: 'Razón, tolerancia y progreso frente a los privilegios.', d: 10 },
  E(['Se nace en un estamento', 'Rey absoluto', 'La razón critica el privilegio']) ],
  { after: 2, q: 'La separación de poderes la propuso…', o: ['Voltaire', 'Montesquieu', 'Luis XIV', 'Napoleón'], a: 1, why: 'En El espíritu de las leyes.' }),
R('gh4-t2-revoluciones', 2, 'Revoluciones', 'Libertad e igualdad', [
  { t: 'title', kick: 'TEMA 2', text: 'Las revoluciones liberales', sub: '1776 y 1789', d: 6, say: 'Tema dos. Las revoluciones que acabaron con el Antiguo Régimen.' },
  { t: 'text', head: '1776', body: 'Las trece colonias se independizan y crean una república con constitución.', d: 9 },
  { t: 'text', head: '1789', body: 'Toma de la Bastilla y Declaración de los Derechos del Hombre.', d: 9, try: 1, tryq: '¿Qué fue el Terror?' },
  { t: 'table', head: 'Fases en Francia', rows: [['1789-1792', 'monarquía constitucional'], ['1792-1794', 'República y Terror', 'c4'], ['1799-1815', 'Napoleón']], d: 10 },
  E(['Soberanía nacional', 'Constitución', 'Igualdad ante la ley']) ],
  { after: 2, q: 'La Bastilla cayó en…', o: ['1776', '1789', '1815', '1848'], a: 1, why: 'El 14 de julio de 1789.' }),
R('gh4-t3-espana19', 3, 'España 1808-1874', 'Un Estado liberal difícil', [
  { t: 'title', kick: 'TEMA 3', text: 'España de 1808 a 1874', sub: 'el Estado liberal', d: 6, say: 'Tema tres. España en el siglo diecinueve.' },
  { t: 'text', head: '1812', body: 'En Cádiz se aprueba la primera Constitución: soberanía nacional.', d: 9 },
  { t: 'text', head: 'Vaivenes', body: 'Absolutismo de Fernando VII, guerras carlistas y reinado de Isabel II.', d: 9, try: 1, tryq: '¿Qué fue el Cantón de Cartagena?' },
  { t: 'table', head: 'Sexenio', rows: [['1868', 'la Gloriosa'], ['1871', 'Amadeo I'], ['1873', 'I República', 'c5']], d: 10 },
  E(['Cádiz 1812', 'Moderados y progresistas', 'Cartagena cantonal']) ],
  { after: 2, q: 'La Constitución de Cádiz es de…', o: ['1808', '1812', '1868', '1876'], a: 1, why: 'Conocida como la Pepa.' }),
R('gh4-t4-industria', 4, 'Industria', 'Máquinas y obreros', [
  { t: 'title', kick: 'TEMA 4', text: 'La Revolución industrial', sub: 'y el movimiento obrero', d: 6, say: 'Tema cuatro. Las máquinas cambian el mundo.' },
  { t: 'table', head: 'Dos revoluciones', rows: [['1.ª', 'carbón, vapor, textil'], ['2.ª', 'electricidad, petróleo', 'c2']], d: 10 },
  { t: 'text', head: 'Fábricas', body: 'Jornadas largas, trabajo infantil y barrios obreros insalubres.', d: 9, try: 1, tryq: '¿Qué defendía Bakunin?' },
  { t: 'text', head: 'En la Región', body: 'Minas de La Unión y fundiciones en Cartagena.', d: 9 },
  E(['Vapor', 'Proletariado', 'Sindicatos']) ],
  { after: 2, q: 'La máquina de vapor usaba sobre todo…', o: ['petróleo', 'carbón', 'electricidad', 'viento'], a: 1, why: 'Era la energía de la primera revolución.' }),
R('gh4-t5-imperialismo', 5, 'Imperialismo', 'El reparto del mundo', [
  { t: 'title', kick: 'TEMA 5', text: 'El imperialismo', sub: '1870-1914', d: 6, say: 'Tema cinco. Las potencias se reparten el mundo.' },
  { t: 'text', head: 'Por qué', body: 'Materias primas, mercados, prestigio y racismo.', d: 9 },
  { t: 'text', head: 'Berlín', body: 'En 1884-1885 las potencias se reparten África sin preguntar a sus pueblos.', d: 9, try: 1, tryq: '¿Qué es un protectorado?' },
  { t: 'table', head: 'Formas', rows: [['Colonia', 'control total'], ['Protectorado', 'gobierno local tutelado', 'c2']], d: 10 },
  E(['Causas variadas', 'Reparto de África', 'Huella hasta hoy']) ],
  { after: 2, q: 'La Conferencia de Berlín repartió…', o: ['Asia', 'África', 'América', 'Oceanía'], a: 1, why: 'Fijó reglas para ocupar África.' }),
R('gh4-t6-restauracion', 6, 'Restauración', 'Turno y caciques', [
  { t: 'title', kick: 'TEMA 6', text: 'La Restauración', sub: '1874-1931', d: 6, say: 'Tema seis. La monarquía restaurada.' },
  { t: 'text', head: 'Turno', body: 'Conservadores y liberales se turnan gracias al fraude electoral.', d: 9, try: 1, tryq: '¿Qué hacía un cacique?' },
  { t: 'table', head: 'Crisis', rows: [['1898', 'pérdida de Cuba'], ['1909', 'Semana Trágica'], ['1923', 'Primo de Rivera', 'c4']], d: 10 },
  { t: 'text', head: 'Fin', body: 'En 1931 cae la monarquía y llega la República.', d: 8 },
  E(['Turno pacífico', 'Caciquismo', 'Crisis acumuladas']) ],
  { after: 1, q: 'El cacique…', o: ['era el rey', 'controlaba el voto local', 'era un sindicalista', 'era un militar'], a: 1, why: 'Manipulaba las elecciones.' }),
R('gh4-t7-guerra', 7, '1914-1918', 'La Gran Guerra', [
  { t: 'title', kick: 'TEMA 7', text: 'La Primera Guerra Mundial', sub: 'y la Revolución rusa', d: 6, say: 'Tema siete. La primera guerra mundial.' },
  { t: 'table', head: 'Bloques', rows: [['Triple Alianza', 'Alemania, Austria'], ['Triple Entente', 'Francia, R. Unido, Rusia', 'c2']], d: 10 },
  { t: 'text', head: 'Trincheras', body: 'Un frente inmóvil y millones de muertos.', d: 8, try: 1, tryq: '¿Qué impuso Versalles a Alemania?' },
  { t: 'text', head: 'Rusia 1917', body: 'Cae el zar y los bolcheviques de Lenin toman el poder.', d: 9 },
  E(['Sarajevo 1914', 'Versalles 1919', 'URSS 1922']) ],
  { after: 2, q: 'La Revolución de octubre la dirigió…', o: ['Stalin', 'Lenin', 'el zar', 'Kerenski'], a: 1, why: 'Con los bolcheviques.' }),
R('gh4-t8-crisis', 8, 'Entreguerras', 'Crisis y dictaduras', [
  { t: 'title', kick: 'TEMA 8', text: 'Entreguerras', sub: '1929 y los totalitarismos', d: 6, say: 'Tema ocho. De la crisis a los totalitarismos.' },
  { t: 'text', head: '1929', body: 'La bolsa de Nueva York se hunde y llega la Gran Depresión.', d: 9, try: 1, tryq: '¿Qué fue el New Deal?' },
  { t: 'table', head: 'Totalitarismos', rows: [['Italia', 'Mussolini'], ['Alemania', 'Hitler', 'c4'], ['URSS', 'Stalin']], d: 10 },
  { t: 'text', head: 'Rasgos', body: 'Partido único, culto al líder, propaganda y represión.', d: 9 },
  E(['Burbuja', 'Paro masivo', 'Fin de la democracia']) ],
  { after: 1, q: 'El New Deal lo aplicó…', o: ['Hitler', 'Roosevelt', 'Stalin', 'Mussolini'], a: 1, why: 'Para salir de la crisis en EE. UU.' }),
R('gh4-t9-republica', 9, '1931-1939', 'República y guerra', [
  { t: 'title', kick: 'TEMA 9', text: 'La Segunda República', sub: 'y la Guerra Civil', d: 6, say: 'Tema nueve. La República y la guerra.' },
  { t: 'text', head: '1931', body: 'Constitución con voto de la mujer, Estado laico y reformas.', d: 9, try: 1, tryq: '¿Quién defendió el voto femenino?' },
  { t: 'text', head: '1936', body: 'Un golpe militar fracasa en parte y empieza la guerra.', d: 9 },
  { t: 'table', head: 'Cartagena', rows: [['Base naval', 'republicana'], ['Bombardeos', 'refugios', 'c4'], ['Marzo 1939', 'cae']], d: 10 },
  E(['Reformas', 'Golpe', 'Guerra y exilio']) ],
  { after: 1, q: 'El voto femenino lo defendió…', o: ['Azaña', 'Clara Campoamor', 'Franco', 'Suárez'], a: 1, why: 'En las Cortes en 1931.' }),
R('gh4-t10-mundial', 10, '1939-1945', 'La guerra total', [
  { t: 'title', kick: 'TEMA 10', text: 'La Segunda Guerra Mundial', sub: 'y el Holocausto', d: 6, say: 'Tema diez. La guerra más mortífera.' },
  { t: 'table', head: 'Fases', rows: [['1939-1942', 'avanza el Eje', 'c4'], ['1943-1945', 'ganan los aliados', 'c2']], d: 10 },
  { t: 'text', head: 'Holocausto', body: 'Genocidio planificado de unos seis millones de judíos.', d: 9, try: 1, tryq: '¿Qué organización nació en 1945?' },
  { t: 'text', head: 'Final', body: 'Alemania se rinde en mayo; Japón, tras Hiroshima y Nagasaki.', d: 9 },
  E(['Polonia 1939', 'Stalingrado', 'ONU 1945']) ],
  { after: 2, q: 'En 1945 se creó…', o: ['la OTAN', 'la ONU', 'la CEE', 'el euro'], a: 1, why: 'Para mantener la paz.' }),
R('gh4-t11-bloques', 11, 'Guerra Fría', 'Dos bloques y una dictadura', [
  { t: 'title', kick: 'TEMA 11', text: 'Guerra Fría', sub: 'y franquismo', d: 6, say: 'Tema once. Bloques, independencias y dictadura.' },
  { t: 'table', head: 'Bloques', rows: [['EE. UU.', 'OTAN'], ['URSS', 'Pacto de Varsovia', 'c4']], d: 10 },
  { t: 'text', head: 'Descolonización', body: 'India en 1947; gran parte de África hacia 1960.', d: 9 },
  { t: 'text', head: 'Franquismo', body: 'De la autarquía y el hambre al desarrollismo, sin libertades.', d: 9, try: 1, tryq: '¿Qué abrió la economía en 1959?' },
  E(['Telón de acero', 'Nuevos Estados', 'Dictadura hasta 1975']) ],
  { after: 3, q: 'La economía española se abrió con…', o: ['la autarquía', 'el Plan de Estabilización', 'la CEE', 'el euro'], a: 1, why: 'En 1959.' }),
R('gh4-t12-democracia', 12, 'Democracia', 'De la Transición a hoy', [
  { t: 'title', kick: 'TEMA 12', text: 'Transición y democracia', sub: 'y los retos actuales', d: 6, say: 'Tema doce. La democracia y el mundo de hoy.' },
  { t: 'table', head: 'Fechas', rows: [['1977', 'elecciones'], ['1978', 'Constitución', 'c2'], ['1986', 'CEE']], d: 10 },
  { t: 'text', head: 'Región', body: 'Estatuto de 1982; Asamblea Regional en Cartagena.', d: 8, try: 1, tryq: '¿Dónde está la Asamblea Regional?' },
  { t: 'text', head: 'Retos', body: 'Clima, Mar Menor, desigualdad y desinformación.', d: 8 },
  E(['Consenso', 'Autonomías', 'Contrasta fuentes']) ],
  { after: 2, q: 'La Asamblea Regional de Murcia está en…', o: ['Murcia', 'Cartagena', 'Lorca', 'Águilas'], a: 1, why: 'Lo fija el Estatuto de Autonomía.' })
];
})();
