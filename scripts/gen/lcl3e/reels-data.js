/* Reels de Lengua Castellana y Literatura I. Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
window.REELS = [
R('l3-t1-variedades', 1, 'Variedades', 'Hablar distinto no es hablar mal', [
  { t: 'title', kick: 'TEMA 1', text: 'Lenguas y variedades', sub: 'Del latín al murciano', d: 6, say: 'Tema uno. Las lenguas de España y sus variedades.' },
  { t: 'table', head: 'Variedades', rows: [['Tiempo', 'diacrónica'], ['Lugar', 'diatópica'], ['Nivel', 'diastrática'], ['Situación', 'diafásica', 'c4']], d: 11 },
  { t: 'text', head: 'El murciano', body: 'Pérdida de -d- (cansao), diminutivo -ico, palabras como bajoca o pésol.', d: 10, try: 1, tryq: '¿Qué significa «pésol»?' },
  { t: 'text', head: 'Diglosia', body: 'Cuando una lengua se reserva para los usos de prestigio y otra queda en casa.', d: 9 },
  { t: 'end', items: ['El euskera no es románico', 'Dialecto no es error', 'Adecúa el registro'], d: 7 } ],
  { after: 2, q: '«Pésol» significa…', o: ['guisante', 'judía', 'patata', 'pimiento'], a: 0, why: 'Murcianismo de origen catalán.' }),
R('l3-t2-texto', 2, 'El texto', 'Lo que hace que un texto funcione', [
  { t: 'title', kick: 'TEMA 2', text: 'Propiedades del texto', sub: 'Adecuación, coherencia, cohesión', d: 6, say: 'Tema dos. Qué hace que un texto funcione.' },
  { t: 'table', head: 'Propiedades', rows: [['Adecuación', 'situación'], ['Coherencia', 'tema y orden'], ['Cohesión', 'conexión', 'c4']], d: 10 },
  { t: 'steps', head: 'Cohesión', items: ['Anáfora', 'Catáfora', 'Elipsis', 'Sinónimos', 'Conectores'], d: 10, try: 1, tryq: '«Lo vi ayer»: ¿qué es «lo»?' },
  { t: 'text', head: 'Funciones', body: 'Representativa, expresiva, apelativa, fática, metalingüística y poética.', d: 10 },
  { t: 'end', items: ['Pregunta la intención', 'Varía conectores', 'Registro formal en el examen'], d: 7 } ],
  { after: 2, q: '«Lo» que remite a algo dicho antes es…', o: ['anáfora', 'catáfora', 'deixis', 'elipsis'], a: 0, why: 'Remite hacia atrás.' }),
R('l3-t3-comprension', 3, 'Comprensión', 'Tema, estructura y resumen', [
  { t: 'title', kick: 'TEMA 3', text: 'Comprender un texto', sub: 'Del tema al resumen', d: 6, say: 'Tema tres. Comprender un texto.' },
  { t: 'formula', label: 'Tema', f: 'asunto + enfoque', note: 'Un sintagma nominal, no una frase.', d: 10, try: 1, tryq: 'Formula el tema de una noticia sobre el Mar Menor' },
  { t: 'steps', head: 'Resumen', items: ['Palabras propias', 'Sin opinar', 'Un cuarto del texto', 'Con conectores'], d: 10 },
  { t: 'table', head: 'Estructuras', rows: [['Analizante', 'idea al inicio'], ['Sintetizante', 'al final'], ['Encuadrada', 'inicio y final', 'c4']], d: 10 },
  { t: 'end', items: ['Una idea por párrafo', 'Líneas de cada parte', 'Opinión aparte'], d: 7 } ],
  { after: 1, q: 'El tema se expresa mejor como…', o: ['un sintagma nominal', 'una pregunta', 'una oración larga', 'un refrán'], a: 0, why: 'Breve y abstracto.' }),
R('l3-t4-argumentos', 4, 'Argumentación', 'Convencer con razones', [
  { t: 'title', kick: 'TEMA 4', text: 'La argumentación', sub: 'Tesis, argumentos, falacias', d: 6, say: 'Tema cuatro. Convencer con razones.' },
  { t: 'steps', head: 'Esquema', items: ['Tesis', 'Argumento 1', 'Argumento 2', 'Contraargumento', 'Conclusión'], d: 10 },
  { t: 'table', head: 'Argumentos', rows: [['Datos', 'cifras'], ['Autoridad', 'experto'], ['Ejemplo', 'caso'], ['Analogía', 'comparación', 'c4']], d: 10, try: 1, tryq: '«Según la OMS…»: ¿qué tipo es?' },
  { t: 'text', head: 'Falacias', body: 'Atacar a la persona, generalizar, falso dilema: parecen razones pero no lo son.', d: 10 },
  { t: 'end', items: ['Un argumento por párrafo', 'Refuta la objeción', 'Revisa la ortografía'], d: 7 } ],
  { after: 2, q: '«Según la OMS…» es un argumento de…', o: ['autoridad', 'analogía', 'ejemplo', 'falacia'], a: 0, why: 'Cita a una institución.' }),
R('l3-t5-palabras', 5, 'Palabras', 'Piezas de las palabras', [
  { t: 'title', kick: 'TEMA 5', text: 'Las palabras', sub: 'Categorías, formación, significado', d: 6, say: 'Tema cinco. Las palabras.' },
  { t: 'formula', label: 'Estructura', f: 'in · mort · al · idad · es', note: 'prefijo + raíz + sufijos + número', d: 10 },
  { t: 'table', head: 'Formación', rows: [['Derivación', 'útil → inútil'], ['Composición', 'sacacorchos'], ['Parasíntesis', 'en-roj-ecer', 'c4']], d: 10, try: 1, tryq: '¿Cómo se forma «aterrizar»?' },
  { t: 'text', head: 'Determinante o pronombre', body: '«Este libro»: determinante. «Quiero este»: pronombre.', d: 9 },
  { t: 'end', items: ['Categoría en contexto', 'Parasíntesis: sin forma intermedia', 'Define sin la familia'], d: 7 } ],
  { after: 2, q: '«Aterrizar» se forma por…', o: ['parasíntesis', 'composición', 'acortamiento', 'sigla'], a: 0, why: 'a- + tierra + -izar a la vez.' }),
R('l3-t6-oracion', 6, 'Oración simple', 'Analizar sin miedo', [
  { t: 'title', kick: 'TEMA 6', text: 'La oración simple', sub: 'Sujeto, predicado y complementos', d: 6, say: 'Tema seis. La oración simple.' },
  { t: 'steps', head: 'Orden', items: ['Verbo', 'Sujeto (concordancia)', 'CD → lo', 'CI → le', 'Resto de complementos'], d: 11 },
  { t: 'text', head: 'Ojo con gustar', body: '«Me gustan las fresas»: el sujeto es «las fresas»; «me» es CI.', d: 10, try: 1, tryq: '¿Sujeto de «Me duelen los pies»?' },
  { t: 'text', head: 'Pasiva refleja', body: '«Se venden pisos»: «pisos» es sujeto; el verbo concuerda.', d: 9 },
  { t: 'end', items: ['Empieza por el verbo', 'Prueba lo/le', 'Atributo con ser/estar/parecer'], d: 7 } ],
  { after: 2, q: 'En «Me duelen los pies», el sujeto es…', o: ['los pies', 'me', 'yo', 'no tiene'], a: 0, why: 'Concuerda con «duelen».' }),
R('l3-t7-compuesta', 7, 'Oración compuesta', 'Dos verbos, dos oraciones', [
  { t: 'title', kick: 'TEMA 7', text: 'La oración compuesta', sub: 'Coordinar y subordinar', d: 6, say: 'Tema siete. La oración compuesta.' },
  { t: 'table', head: 'Coordinadas', rows: [['y, ni', 'copulativas'], ['o, u', 'disyuntivas'], ['pero, sino', 'adversativas', 'c4']], d: 10 },
  { t: 'table', head: 'Subordinadas', rows: [['→ eso', 'sustantiva'], ['→ el cual', 'de relativo'], ['→ adverbio', 'adverbial', 'c4']], d: 10, try: 1, tryq: '«Dijo que vendría»: ¿qué tipo?' },
  { t: 'text', head: '«Aunque»', body: 'Introduce subordinadas concesivas, no coordinadas adversativas.', d: 9 },
  { t: 'end', items: ['Cuenta verbos', 'Marca nexos', 'Función del relativo'], d: 7 } ],
  { after: 2, q: '«Dijo que vendría»: la subordinada es…', o: ['sustantiva de CD', 'de relativo', 'causal', 'adversativa'], a: 0, why: 'Lo dijo.' }),
R('l3-t8-medieval', 8, 'Edad Media', 'Juglares y clérigos', [
  { t: 'title', kick: 'TEMA 8', text: 'Literatura medieval', sub: 'Del Cid a La Celestina', d: 6, say: 'Tema ocho. La literatura medieval.' },
  { t: 'table', head: 'Corrientes', rows: [['Juglaría', 'Cantar de mio Cid'], ['Clerecía', 'Berceo'], ['Prosa', 'El conde Lucanor', 'c4']], d: 10 },
  { t: 'formula', label: 'Manrique', f: 'Recuerde el alma dormida', note: 'Octosílabo: «de el» hace sinalefa.', d: 10, try: 1, tryq: '¿Cuántas sílabas tiene?' },
  { t: 'text', head: 'La Celestina', body: '1499, Fernando de Rojas: Calisto, Melibea y la alcahueta. La codicia lo destruye todo.', d: 10 },
  { t: 'end', items: ['Cuaderna vía: 4 × 14', 'Romance: 8, asonante en pares', 'Muerte igualadora'], d: 7 } ],
  { after: 2, q: '«Recuerde el alma dormida» tiene…', o: ['8 sílabas', '9 sílabas', '7 sílabas', '11 sílabas'], a: 0, why: 'Sinalefa de-el.' }),
R('l3-t9-renacimiento', 9, 'Renacimiento', 'El ser humano en el centro', [
  { t: 'title', kick: 'TEMA 9', text: 'El Renacimiento', sub: 'Garcilaso, místicos y Lazarillo', d: 6, say: 'Tema nueve. El Renacimiento.' },
  { t: 'table', head: 'Tópicos', rows: [['Carpe diem', 'disfruta'], ['Beatus ille', 'vida retirada'], ['Locus amoenus', 'lugar ideal', 'c4']], d: 10, try: 1, tryq: '«Coged de vuestra alegre primavera…»: ¿tópico?' },
  { t: 'text', head: 'Ascética y mística', body: 'Fray Luis busca la paz interior; san Juan, la unión con Dios.', d: 10 },
  { t: 'text', head: 'Lazarillo', body: '1554, anónimo, primera persona. Ciego, clérigo, escudero: hambre y apariencias.', d: 10 },
  { t: 'end', items: ['Soneto y lira', 'Picaresca', 'Humanismo'], d: 7 } ],
  { after: 1, q: '«Coged de vuestra alegre primavera…» es…', o: ['carpe diem', 'beatus ille', 'memento mori', 'ubi sunt'], a: 0, why: 'Disfruta la juventud.' }),
R('l3-t10-quijote', 10, 'Quijote', 'La primera novela moderna', [
  { t: 'title', kick: 'TEMA 10', text: 'Cervantes y el Quijote', sub: '1605 y 1615', d: 6, say: 'Tema diez. Cervantes y el Quijote.' },
  { t: 'table', head: 'Pareja', rows: [['Don Quijote', 'idealismo'], ['Sancho', 'realismo', 'c4']], d: 9 },
  { t: 'text', head: 'Molinos', body: 'Ve gigantes donde Sancho ve molinos: dos miradas sobre la misma realidad.', d: 10, try: 1, tryq: '¿Cómo se llama esa técnica?' },
  { t: 'text', head: 'Modernidad', body: 'Personajes que cambian, juego de narradores, humor e ironía.', d: 10 },
  { t: 'end', items: ['Tres salidas', 'Cide Hamete', 'Quijotización de Sancho'], d: 7 } ],
  { after: 2, q: 'Distintos puntos de vista sobre la misma realidad es…', o: ['perspectivismo', 'costumbrismo', 'culteranismo', 'didactismo'], a: 0, why: 'Clave de la modernidad.' }),
R('l3-t11-barroco', 11, 'Barroco', 'Desengaño y espectáculo', [
  { t: 'title', kick: 'TEMA 11', text: 'El Barroco', sub: 'Góngora, Quevedo, Lope, Calderón', d: 6, say: 'Tema once. El Barroco.' },
  { t: 'table', head: 'Poesía', rows: [['Góngora', 'culteranismo'], ['Quevedo', 'conceptismo', 'c4']], d: 9 },
  { t: 'formula', label: 'Góngora', f: 'en tierra, en humo, en polvo, en sombra, en nada', note: 'Gradación hacia la nada.', d: 10, try: 1, tryq: '¿Qué recurso es?' },
  { t: 'text', head: 'Teatro', body: 'Lope: tres actos y gracioso. Calderón: La vida es sueño.', d: 10 },
  { t: 'end', items: ['Pesimismo', 'Contraste', 'Comedia nueva'], d: 7 } ],
  { after: 2, q: '«en tierra, en humo, en polvo…» es una…', o: ['gradación', 'metáfora', 'aliteración', 'pregunta retórica'], a: 0, why: 'Orden descendente.' }),
R('l3-t12-romanticismo', 12, 'Romanticismo', 'Razón y sentimiento', [
  { t: 'title', kick: 'TEMA 12', text: 'Ilustración y Romanticismo', sub: 'De Moratín a Bécquer', d: 6, say: 'Tema doce. Ilustración y Romanticismo.' },
  { t: 'table', head: 'Contraste', rows: [['Neoclásico', 'razón, normas'], ['Romántico', 'sentimiento, libertad', 'c4']], d: 10 },
  { t: 'text', head: 'Obras', body: 'El sí de las niñas (1806), Don Álvaro (1835), Don Juan Tenorio (1844).', d: 10, try: 1, tryq: '¿Cuál es neoclásica?' },
  { t: 'formula', label: 'Bécquer', f: 'Volverán las oscuras golondrinas', note: 'Rimas: breves, íntimas, musicales.', d: 10 },
  { t: 'end', items: ['Larra: artículos', 'Espronceda: libertad', 'Rosalía y Bécquer'], d: 7 } ],
  { after: 2, q: 'La obra neoclásica es…', o: ['El sí de las niñas', 'Don Álvaro', 'Don Juan Tenorio', 'Rimas'], a: 0, why: 'Moratín, tres unidades.' })
];
})();
