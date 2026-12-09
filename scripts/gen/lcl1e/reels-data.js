/* Reels de Lengua Castellana y Literatura (1.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
window.REELS = [
R('l1e-t1-variedades', 1, 'Variedades', 'Hablar distinto no es hablar mal', [
  { t: 'title', kick: 'TEMA 1', text: 'Lenguas y variedades', sub: 'Del latín al murciano', d: 6, say: 'Tema uno. Las lenguas de España y sus variedades.' },
  { t: 'table', head: 'Variedades', rows: [['Tiempo', 'diacrónica'], ['Lugar', 'diatópica'], ['Nivel', 'diastrática'], ['Situación', 'diafásica', 'c4']], d: 11 },
  { t: 'text', head: 'El murciano', body: 'Pérdida de -d- (cansao), diminutivo -ico, palabras como bajoca o pésol.', d: 10, try: 1, tryq: '¿Qué significa «pésol»?' },
  { t: 'text', head: 'Diglosia', body: 'Cuando una lengua se reserva para los usos de prestigio y otra queda en casa.', d: 9 },
  { t: 'end', items: ['El euskera no es románico', 'Dialecto no es error', 'Adecúa el registro'], d: 7 } ],
  { after: 2, q: '«Pésol» significa…', o: ['guisante', 'judía', 'patata', 'pimiento'], a: 0, why: 'Murcianismo de origen catalán.' }),
R('l1e-t2-texto', 2, 'El texto', 'Lo que hace que un texto funcione', [
  { t: 'title', kick: 'TEMA 2', text: 'Propiedades del texto', sub: 'Adecuación, coherencia, cohesión', d: 6, say: 'Tema dos. Qué hace que un texto funcione.' },
  { t: 'table', head: 'Propiedades', rows: [['Adecuación', 'situación'], ['Coherencia', 'tema y orden'], ['Cohesión', 'conexión', 'c4']], d: 10 },
  { t: 'steps', head: 'Cohesión', items: ['Anáfora', 'Catáfora', 'Elipsis', 'Sinónimos', 'Conectores'], d: 10, try: 1, tryq: '«Lo vi ayer»: ¿qué es «lo»?' },
  { t: 'text', head: 'Funciones', body: 'Representativa, expresiva, apelativa, fática, metalingüística y poética.', d: 10 },
  { t: 'end', items: ['Pregunta la intención', 'Varía conectores', 'Registro formal en el examen'], d: 7 } ],
  { after: 2, q: '«Lo» que remite a algo dicho antes es…', o: ['anáfora', 'catáfora', 'deixis', 'elipsis'], a: 0, why: 'Remite hacia atrás.' }),
R('l1e-t3-comprension', 3, 'Comprensión', 'Tema, estructura y resumen', [
  { t: 'title', kick: 'TEMA 3', text: 'Comprender un texto', sub: 'Del tema al resumen', d: 6, say: 'Tema tres. Comprender un texto.' },
  { t: 'formula', label: 'Tema', f: 'asunto + enfoque', note: 'Un sintagma nominal, no una frase.', d: 10, try: 1, tryq: 'Formula el tema de una noticia sobre el Mar Menor' },
  { t: 'steps', head: 'Resumen', items: ['Palabras propias', 'Sin opinar', 'Un cuarto del texto', 'Con conectores'], d: 10 },
  { t: 'table', head: 'Estructuras', rows: [['Analizante', 'idea al inicio'], ['Sintetizante', 'al final'], ['Encuadrada', 'inicio y final', 'c4']], d: 10 },
  { t: 'end', items: ['Una idea por párrafo', 'Líneas de cada parte', 'Opinión aparte'], d: 7 } ],
  { after: 1, q: 'El tema se expresa mejor como…', o: ['un sintagma nominal', 'una pregunta', 'una oración larga', 'un refrán'], a: 0, why: 'Breve y abstracto.' }),
R('l1e-t4-narrar', 4, 'Narrar y describir', 'Contar, mostrar, hacer hablar', [
  { t: 'title', kick: 'TEMA 4', text: 'Narrar y describir', sub: 'Narración, descripción, diálogo', d: 6, say: 'Tema cuatro. Narrar, describir y dialogar.' },
  { t: 'table', head: 'Formas', rows: [['Narrar', 'hechos en el tiempo'], ['Describir', 'cómo es'], ['Dialogar', 'lo que dicen', 'c4']], d: 10, try: 1, tryq: '«La cala es pequeña y tranquila». ¿Narra o describe?' },
  { t: 'text', head: 'El diálogo', body: 'Raya para cada intervención. La raya no se cierra al final.', d: 8 },
  { t: 'end', items: ['Planteamiento, nudo, desenlace', 'Describe con orden', 'Raya en el diálogo'], d: 7 } ],
  { after: 2, q: '«La cala es pequeña y tranquila» es…', o: ['descripción', 'narración', 'diálogo', 'argumentación'], a: 0, why: 'Dice cómo es.' }),
R('l1e-t5-medios', 5, 'Medios', 'Informar, instruir, convencer', [
  { t: 'title', kick: 'TEMA 5', text: 'Medios', sub: 'Textos de cada día', d: 6, say: 'Tema cinco. Textos de la vida cotidiana y de los medios.' },
  { t: 'table', head: 'Géneros', rows: [['Instrucciones', 'pasos e imperativo'], ['Noticia', 'hecho reciente'], ['Columna', 'opinión'], ['Anuncio', 'persuadir', 'c4']], d: 10, try: 1, tryq: '¿Qué responde la entradilla?' },
  { t: 'text', head: 'Pirámide invertida', body: 'Lo más importante arriba: titular, entradilla, cuerpo.', d: 8 },
  { t: 'end', items: ['Seis preguntas', 'Información ≠ opinión', 'Comprueba la fuente'], d: 7 } ],
  { after: 2, q: 'La entradilla responde a…', o: ['qué, quién, cuándo, dónde, cómo, por qué', 'solo quién', 'la opinión del periodista', 'el precio del periódico'], a: 0, why: 'Resume lo esencial.' }),
R('l1e-t6-palabras', 6, 'Palabras', 'Piezas de las palabras', [
  { t: 'title', kick: 'TEMA 6', text: 'Las palabras', sub: 'Categorías, formación, significado', d: 6, say: 'Tema seis. Las palabras.' },
  { t: 'formula', label: 'Estructura', f: 'in · mort · al · idad · es', note: 'prefijo + raíz + sufijos + número', d: 10 },
  { t: 'table', head: 'Formación', rows: [['Derivación', 'útil → inútil'], ['Composición', 'sacacorchos'], ['Parasíntesis', 'en-roj-ecer', 'c4']], d: 10, try: 1, tryq: '¿Cómo se forma «aterrizar»?' },
  { t: 'text', head: 'Determinante o pronombre', body: '«Este libro»: determinante. «Quiero este»: pronombre.', d: 9 },
  { t: 'end', items: ['Categoría en contexto', 'Parasíntesis: sin forma intermedia', 'Define sin la familia'], d: 7 } ],
  { after: 2, q: '«Aterrizar» se forma por…', o: ['parasíntesis', 'composición', 'acortamiento', 'sigla'], a: 0, why: 'a- + tierra + -izar a la vez.' }),
R('l1e-t7-ortografia', 7, 'Ortografía', 'La tilde sin miedo', [
  { t: 'title', kick: 'TEMA 7', text: 'Ortografía', sub: 'Acentuación', d: 6, say: 'Tema siete. Las reglas de la tilde.' },
  { t: 'table', head: 'Reglas', rows: [['Aguda', 'vocal, n, s'], ['Llana', 'NO vocal, n, s'], ['Esdrújula', 'siempre', 'c4']], d: 10, try: 1, tryq: '¿Lleva tilde «arbol»?' },
  { t: 'text', head: 'Hiato', body: 'Vocal cerrada tónica junto a abierta: siempre tilde. Día, baúl.', d: 8 },
  { t: 'end', items: ['Separa y busca la tónica', 'Aplica la regla', 'Ojo a los hiatos'], d: 7 } ],
  { after: 2, q: '«Arbol» se escribe…', o: ['árbol', 'arból', 'arbol', 'árból'], a: 0, why: 'Llana acabada en -l.' }),
R('l1e-t8-oracion', 8, 'Oración simple', 'Analizar sin miedo', [
  { t: 'title', kick: 'TEMA 8', text: 'La oración simple', sub: 'Sujeto, predicado y complementos', d: 6, say: 'Tema ocho. La oración simple.' },
  { t: 'steps', head: 'Orden', items: ['Verbo', 'Sujeto (concordancia)', 'CD → lo', 'CI → le', 'Resto de complementos'], d: 11 },
  { t: 'text', head: 'Ojo con gustar', body: '«Me gustan las fresas»: el sujeto es «las fresas»; «me» es CI.', d: 10, try: 1, tryq: '¿Sujeto de «Me duelen los pies»?' },
  { t: 'text', head: 'Pasiva refleja', body: '«Se venden pisos»: «pisos» es sujeto; el verbo concuerda.', d: 9 },
  { t: 'end', items: ['Empieza por el verbo', 'Prueba lo/le', 'Atributo con ser/estar/parecer'], d: 7 } ],
  { after: 2, q: 'En «Me duelen los pies», el sujeto es…', o: ['los pies', 'me', 'yo', 'no tiene'], a: 0, why: 'Concuerda con «duelen».' }),
R('l1e-t9-narrativa', 9, 'Narrativa', '¿Quién cuenta la historia?', [
  { t: 'title', kick: 'TEMA 9', text: 'Narrativa', sub: 'Géneros y narrativa', d: 6, say: 'Tema nueve. Los géneros literarios y la narrativa.' },
  { t: 'table', head: 'Géneros', rows: [['Narrativa', 'cuenta'], ['Lírica', 'siente'], ['Teatro', 'representa', 'c4']], d: 10, try: 1, tryq: '«Abrí la puerta y no vi a nadie». ¿Qué narrador?' },
  { t: 'text', head: 'Subgéneros', body: 'Mito, leyenda, fábula, cuento y novela.', d: 8 },
  { t: 'end', items: ['Narrador no es autor', 'Interno o externo', 'Leyenda: lugar concreto'], d: 7 } ],
  { after: 2, q: '«Abrí la puerta y no vi a nadie»: narrador…', o: ['interno protagonista', 'omnisciente', 'observador', 'testigo'], a: 0, why: 'Primera persona que vive la historia.' }),
R('l1e-t10-lirica', 10, 'Lírica', 'Contar sílabas', [
  { t: 'title', kick: 'TEMA 10', text: 'Lírica', sub: 'Verso, rima y recursos', d: 6, say: 'Tema diez. La lírica: verso, rima y recursos.' },
  { t: 'table', head: 'Medir', rows: [['Sinalefa', 'vocal + vocal = 1'], ['Aguda', '+1'], ['Llana', 'igual'], ['Esdrújula', '−1', 'c4']], d: 10, try: 1, tryq: '«la mañana de San Juan»: ¿cuántas sílabas?' },
  { t: 'text', head: 'Recursos', body: 'Comparación, metáfora, personificación, hipérbole, anáfora.', d: 8 },
  { t: 'end', items: ['Arte menor hasta 8', 'Asonante: solo vocales', 'Metáfora sin «como»'], d: 7 } ],
  { after: 2, q: '«la mañana de San Juan» tiene…', o: ['8 sílabas', '7 sílabas', '9 sílabas', '6 sílabas'], a: 0, why: '7 + 1 por acabar en aguda.' }),
R('l1e-t11-teatro', 11, 'Teatro', 'Arriba el telón', [
  { t: 'title', kick: 'TEMA 11', text: 'Teatro', sub: 'El teatro', d: 6, say: 'Tema once. El teatro.' },
  { t: 'table', head: 'Partes', rows: [['Diálogo', 'hablan los personajes'], ['Acotación', 'entre paréntesis'], ['Aparte', 'al público', 'c4']], d: 10, try: 1, tryq: '¿Qué indica una acotación?' },
  { t: 'text', head: 'Subgéneros', body: 'Tragedia acaba mal, comedia acaba bien, drama mezcla.', d: 8 },
  { t: 'end', items: ['No hay narrador', 'Actos y escenas', 'Se escribe para representarse'], d: 7 } ],
  { after: 2, q: 'Una acotación indica…', o: ['decorado, gestos y movimientos', 'lo que piensa el narrador', 'la rima', 'el resumen'], a: 0, why: 'Son indicaciones del autor.' }),
R('l1e-t12-tradicion', 12, 'Tradición oral', 'De boca en boca', [
  { t: 'title', kick: 'TEMA 12', text: 'Tradición oral', sub: 'Tradición oral', d: 6, say: 'Tema doce. La literatura de tradición oral.' },
  { t: 'table', head: 'Formas', rows: [['Romance', 'octosílabos'], ['Cuento popular', 'Érase una vez'], ['Refrán', 'enseñanza breve'], ['Trovo', 'improvisación', 'c4']], d: 10, try: 1, tryq: '¿Cómo riman los romances?' },
  { t: 'text', head: 'En la Región', body: 'Trovo en Cartagena y La Unión; Cante de las Minas desde 1961.', d: 8 },
  { t: 'end', items: ['Anónima', 'Muchas variantes', 'Pregunta en casa'], d: 7 } ],
  { after: 2, q: 'El romance rima…', o: ['en asonante en los versos pares', 'en consonante en todos', 'no rima', 'en pareados'], a: 0, why: 'Octosílabos, asonante en pares.' })
];
})();
