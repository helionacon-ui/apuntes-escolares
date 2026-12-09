/* Reels de Lengua Castellana y Literatura (4.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('l4-t1-variedades', 1, 'Variedades', 'Nadie habla sin acento', [
  { t: 'title', kick: 'TEMA 1', text: 'Lenguas y variedades', sub: 'Un país plurilingüe', d: 6, say: 'Tema uno. Las lenguas de España y las variedades del español.' },
  { t: 'table', head: 'Variedades', rows: [['Geográficas', 'dialectos'], ['Sociales', 'nivel cultural'], ['Situacionales', 'registros', 'c4']], d: 10 },
  { t: 'text', head: 'En Murcia', body: 'Diminutivo -ico, pérdida de -s final, léxico de la huerta: bajoca, zagal.', d: 9, try: 1, tryq: '¿Es un error decir «chiquico»?' },
  E(['Adecúate a la situación', 'Sin prejuicios', 'Cuatro lenguas cooficiales']) ],
  { after: 2, q: '«Chiquico» es…', o: ['un error', 'un rasgo dialectal', 'un anglicismo', 'un vulgarismo grave'], a: 1, why: 'Diminutivo murciano.' }),
R('l4-t2-comprension', 2, 'Comprensión', 'Del texto al resumen', [
  { t: 'title', kick: 'TEMA 2', text: 'Comprender textos', sub: 'Tema, estructura, resumen', d: 6, say: 'Tema dos. Comprender un texto.' },
  { t: 'table', head: 'Estructuras', rows: [['Deductiva', 'idea al principio'], ['Inductiva', 'idea al final'], ['Encuadrada', 'principio y final', 'c4']], d: 10, try: 1, tryq: 'Ejemplos primero y conclusión al final: ¿qué estructura?' },
  { t: 'text', head: 'Resumen', body: 'Ideas principales, palabras propias, sin opinión, un 25 % del original.', d: 9 },
  E(['Tema: frase nominal', 'Contrasta la fuente', 'No copies frases']) ],
  { after: 2, q: 'Ejemplos y conclusión al final:', o: ['deductiva', 'inductiva', 'encuadrada', 'paralela'], a: 1, why: 'La idea llega al final.' }),
R('l4-t3-argumentacion', 3, 'Argumentación', 'Razones, no gritos', [
  { t: 'title', kick: 'TEMA 3', text: 'Argumentar', sub: 'Y leer los medios', d: 6, say: 'Tema tres. La argumentación y los medios.' },
  { t: 'table', head: 'Argumentos', rows: [['Autoridad', 'un experto'], ['Datos', 'cifras'], ['Ejemplo', 'un caso'], ['Causa', 'si A, entonces B', 'c4']], d: 10 },
  { t: 'text', head: 'Falacias', body: 'Atacar a la persona, generalizar, falso dilema, «todo el mundo lo hace».', d: 9, try: 1, tryq: '«Todo el mundo lo hace» ¿es un argumento?' },
  E(['Tesis clara', 'Hecho u opinión', 'Conectores']) ],
  { after: 2, q: '«Todo el mundo lo hace» es…', o: ['autoridad', 'falacia de popularidad', 'dato', 'ejemplo'], a: 1, why: 'No prueba nada.' }),
R('l4-t4-cohesion', 4, 'Cohesión', 'Los hilos del texto', [
  { t: 'title', kick: 'TEMA 4', text: 'Coherencia y cohesión', sub: 'Que todo encaje', d: 6, say: 'Tema cuatro. Coherencia y cohesión.' },
  { t: 'table', head: 'Mecanismos', rows: [['Sinónimos', 'la laguna, el mar interior'], ['Pronombres', 'lo, ella'], ['Elipsis', 'se omite'], ['Conectores', 'además, pero', 'c4']], d: 10, try: 1, tryq: '«Te lo digo: estudia». ¿Anáfora o catáfora?' },
  { t: 'text', head: 'Coherencia', body: 'Un tema, ideas que progresan y ninguna contradicción.', d: 8 },
  E(['Evita repeticiones', 'Elige bien el conector', 'Pronombres claros']) ],
  { after: 2, q: '«Te lo digo: estudia». «Lo» es…', o: ['anáfora', 'catáfora', 'elipsis', 'conector'], a: 1, why: 'Anticipa lo que viene.' }),
R('l4-t5-lexico', 5, 'Léxico', 'Palabras por piezas', [
  { t: 'title', kick: 'TEMA 5', text: 'El léxico', sub: 'Formación y significado', d: 6, say: 'Tema cinco. Formación de palabras y significado.' },
  { t: 'table', head: 'Formación', rows: [['Derivada', 'pan → panadería'], ['Compuesta', 'sacapuntas'], ['Parasintética', 'en-roj-ecer', 'c4']], d: 10, try: 1, tryq: '¿Qué tipo es «atardecer»?' },
  { t: 'text', head: 'Del árabe', body: 'Acequia, noria, aljibe: la huerta habla árabe.', d: 8 },
  E(['Lexema + morfemas', 'Polisemia u homonimia', 'Denotación y connotación']) ],
  { after: 2, q: '«Atardecer» es…', o: ['compuesta', 'parasintética', 'simple', 'sigla'], a: 1, why: 'a- y -ecer a la vez.' }),
R('l4-t6-oracion', 6, 'Oración simple', 'Empieza por el verbo', [
  { t: 'title', kick: 'TEMA 6', text: 'La oración simple', sub: 'Funciones y pruebas', d: 6, say: 'Tema seis. La oración simple.' },
  { t: 'table', head: 'Pruebas', rows: [['Sujeto', 'concuerda'], ['CD', 'lo, la'], ['CI', 'le, les'], ['Atributo', 'lo, con ser/estar', 'c4']], d: 10, try: 1, tryq: '¿Sujeto de «Me encantan las playas»?' },
  { t: 'text', head: 'Ojo', body: '«Hay muchas aves»: impersonal, «muchas aves» es CD.', d: 8 },
  E(['Cambia el número del verbo', 'Predicativo concuerda', 'Clasifica al final']) ],
  { after: 2, q: '«Me encantan las playas»: sujeto…', o: ['me', 'las playas', 'elíptico', 'no tiene'], a: 1, why: 'encantan / encanta.' }),
R('l4-t7-compuesta', 7, 'Compuesta', 'Prueba de «eso»', [
  { t: 'title', kick: 'TEMA 7', text: 'Oración compuesta', sub: 'Coordinación y sustantivas', d: 6, say: 'Tema siete. Coordinación y subordinadas sustantivas.' },
  { t: 'table', head: 'Coordinadas', rows: [['Copulativas', 'y, ni'], ['Disyuntivas', 'o'], ['Adversativas', 'pero, sino', 'c4']], d: 9 },
  { t: 'text', head: 'Sustantivas', body: 'Sustitúyela por «eso»: Quiero [que vengas] → Quiero eso → CD.', d: 9, try: 1, tryq: '¿Función de «que no duermas» en «Me preocupa que no duermas»?' },
  E(['Corchetes primero', '«que» conjunción sin función', 'Yuxtapuestas: sin nexo']) ],
  { after: 2, q: '«Me preocupa que no duermas»:', o: ['CD', 'sujeto', 'CI', 'CC'], a: 1, why: 'Eso me preocupa.' }),
R('l4-t8-relativo', 8, 'Relativo y adverbiales', 'Busca el antecedente', [
  { t: 'title', kick: 'TEMA 8', text: 'Relativo y adverbiales', sub: 'Nexos con sentido', d: 6, say: 'Tema ocho. Subordinadas de relativo y adverbiales.' },
  { t: 'text', head: 'De relativo', body: 'El castillo [que visitamos]: «que» = el castillo, CD.', d: 9 },
  { t: 'table', head: 'Adverbiales', rows: [['Causa', 'porque'], ['Fin', 'para que'], ['Condición', 'si'], ['Concesión', 'aunque', 'c4']], d: 10, try: 1, tryq: '«Aunque llovía, salimos»: ¿qué tipo?' },
  E(['Comas = explicativa', 'El relativo tiene función', 'Cuyo concuerda con lo poseído']) ],
  { after: 3, q: '«Aunque llovía, salimos»:', o: ['causal', 'concesiva', 'final', 'temporal'], a: 1, why: 'Dificultad que no impide.' }),
R('l4-t9-siglo19', 9, 'Siglo XIX', 'Del yo a la sociedad', [
  { t: 'title', kick: 'TEMA 9', text: 'Romanticismo y Realismo', sub: 'El siglo XIX', d: 6, say: 'Tema nueve. Romanticismo y Realismo.' },
  { t: 'table', head: 'Romanticismo', rows: [['Espronceda', 'Canción del pirata'], ['Zorrilla', 'Don Juan Tenorio'], ['Bécquer', 'Rimas', 'c4']], d: 10 },
  { t: 'table', head: 'Realismo', rows: [['Galdós', 'Fortunata y Jacinta'], ['Clarín', 'La Regenta'], ['Pardo Bazán', 'Los pazos de Ulloa', 'c4']], d: 10, try: 1, tryq: '¿Narrador omnisciente: romántico o realista?' },
  E(['Yo y libertad', 'Sociedad burguesa', 'Naturalismo: herencia y ambiente']) ],
  { after: 3, q: 'Narrador omnisciente que describe la sociedad:', o: ['romántico', 'realista', 'modernista', 'vanguardista'], a: 1, why: 'Realismo.' }),
R('l4-t10-modernismo', 10, 'Modernismo y 98', 'Belleza y España', [
  { t: 'title', kick: 'TEMA 10', text: 'Modernismo y 98', sub: 'Principios del siglo XX', d: 6, say: 'Tema diez. Modernismo, Generación del 98 y vanguardias.' },
  { t: 'text', head: 'Modernismo', body: 'Rubén Darío: cisnes, princesas, musicalidad, alejandrinos.', d: 9 },
  { t: 'table', head: 'Generación del 98', rows: [['Unamuno', 'fe y existencia'], ['Machado', 'tiempo y Castilla'], ['Valle-Inclán', 'esperpento', 'c4']], d: 10, try: 1, tryq: '¿Qué hecho de 1898 marcó a esta generación?' },
  E(['Forma frente a contenido', 'Esperpento: espejo cóncavo', 'Greguería: humor + metáfora']) ],
  { after: 3, q: 'En 1898 España…', o: ['ganó una guerra', 'perdió sus últimas colonias', 'aprobó la Constitución', 'inició la Guerra Civil'], a: 1, why: 'Cuba, Puerto Rico, Filipinas.' }),
R('l4-t11-g27', 11, 'Generación del 27', 'Tradición y vanguardia', [
  { t: 'title', kick: 'TEMA 11', text: 'El 27 y Miguel Hernández', sub: 'La edad de plata', d: 6, say: 'Tema once. La Generación del 27 y Miguel Hernández.' },
  { t: 'text', head: 'Lorca', body: 'Romancero gitano: romance tradicional con metáforas nuevas. Luna, caballo y muerte.', d: 9 },
  { t: 'text', head: 'Miguel Hernández', body: 'De Orihuela. Vida, amor y muerte; de Perito en lunas al Cancionero de la cárcel.', d: 9, try: 1, tryq: '¿Dónde nació Miguel Hernández?' },
  E(['Homenaje a Góngora, 1927', 'Las Sinsombrero', 'Romance: 8 sílabas, asonancia en pares']) ],
  { after: 3, q: 'Miguel Hernández nació en…', o: ['Granada', 'Orihuela', 'Sevilla', 'Murcia'], a: 1, why: 'Vega Baja del Segura.' }),
R('l4-t12-posguerra', 12, 'Desde 1939', 'De la angustia a la variedad', [
  { t: 'title', kick: 'TEMA 12', text: 'Desde 1939', sub: 'Posguerra, boom y hoy', d: 6, say: 'Tema doce. La literatura desde 1939 hasta hoy.' },
  { t: 'table', head: 'Décadas', rows: [['40', 'angustia: Nada'], ['50', 'realismo social'], ['60', 'experimentación'], ['Boom', 'realismo mágico', 'c4']], d: 11, try: 1, tryq: '¿Quién escribió Cien años de soledad?' },
  { t: 'text', head: 'Hoy', body: 'Novela histórica, policiaca, autoficción, novela gráfica, muchas autoras.', d: 8 },
  E(['Exilio y censura', 'El boom es americano', 'Lee por tu cuenta']) ],
  { after: 2, q: 'Cien años de soledad es de…', o: ['Vargas Llosa', 'García Márquez', 'Cortázar', 'Borges'], a: 1, why: 'Colombiano, 1967.' })
];
})();
