/* Reels de Historia de la Filosofía. Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
window.REELS = [
R('f-t1-origenes', 1, 'Orígenes', 'Del mito al logos', [
  { t: 'title', kick: 'TEMA 1', text: 'Del mito al logos', sub: 'Presocráticos, sofistas y Sócrates', d: 6, say: 'Tema uno. Cuando los griegos empezaron a buscar razones en lugar de mitos.' },
  { t: 'table', head: 'El arjé', rows: [['Tales', 'agua'], ['Anaximandro', 'ápeiron'], ['Pitágoras', 'número'], ['Demócrito', 'átomos y vacío', 'c4']], d: 13 },
  { t: 'text', head: 'El cambio', body: 'Heráclito: todo fluye, con un logos. Parménides: el ser es uno e inmóvil; el cambio es apariencia.', d: 11 },
  { t: 'steps', head: 'Sócrates', items: ['Ironía: solo sé que no sé nada', 'Mayéutica: preguntar', 'Definiciones universales', 'Intelectualismo moral'], d: 12, try: 3, tryq: '¿Qué es el intelectualismo moral?' },
  { t: 'end', items: ['Mito → logos', 'Sofistas: relativismo', 'Sócrates: verdad moral universal'], d: 7 } ],
  { after: 2, q: '¿Quién dijo que el cambio es una apariencia?', o: ['Parménides', 'Heráclito', 'Protágoras', 'Tales'], a: 0, why: 'El ser es, el no ser no es.' }),
R('f-t2-platon', 2, 'Platón', 'Las Ideas y la caverna', [
  { t: 'title', kick: 'TEMA 2', text: 'Platón', sub: 'Dos mundos', d: 6, say: 'Tema dos. Platón y el mundo de las Ideas.' },
  { t: 'table', head: 'Línea dividida', rows: [['imaginación', 'sombras'], ['creencia', 'cosas'], ['razonamiento', 'matemáticas'], ['inteligencia', 'Ideas', 'c4']], d: 13 },
  { t: 'text', head: 'La caverna', body: 'Vivimos mirando sombras. Educar es girarse hacia la luz. El sol es la Idea de Bien.', d: 11 },
  { t: 'steps', head: 'Alma y ciudad', items: ['Razón: gobernantes', 'Ánimo: guardianes', 'Apetito: productores', 'Justicia: armonía'], d: 12, try: 3, tryq: '¿Qué es la justicia para Platón?' },
  { t: 'end', items: ['Ideas eternas, cosas copias', 'Conocer es recordar', 'Gobiernan los que saben'], d: 7 } ],
  { after: 1, q: 'Las matemáticas pertenecen a la…', o: ['diánoia', 'eikasía', 'pístis', 'doxa'], a: 0, why: 'Primer grado de la ciencia.' }),
R('f-t3-aristoteles', 3, 'Aristóteles', 'Sustancia y felicidad', [
  { t: 'title', kick: 'TEMA 3', text: 'Aristóteles', sub: 'La forma está en las cosas', d: 6, say: 'Tema tres. Aristóteles baja las Ideas a la tierra.' },
  { t: 'formula', label: 'Hilemorfismo', f: 'sustancia = materia + forma', note: 'El cambio: paso de la potencia al acto.', d: 10 },
  { t: 'table', head: 'Cuatro causas', rows: [['material', 'bronce'], ['formal', 'figura'], ['eficiente', 'escultor'], ['final', 'para qué', 'c4']], d: 12 },
  { t: 'steps', head: 'Ética', items: ['Fin último: felicidad', 'Virtud = hábito', 'Término medio', 'Prudencia decide'], d: 12, try: 2, tryq: '¿Cómo se adquiere la virtud ética?' },
  { t: 'end', items: ['Animal político', 'Polis natural', 'Politeia: forma recta'], d: 7 } ],
  { after: 2, q: 'La causa final responde a…', o: ['¿para qué?', '¿de qué?', '¿quién?', '¿qué es?'], a: 0, why: 'Teleología.' }),
R('f-t4-agustin', 4, 'Agustín', 'Interioridad y dos ciudades', [
  { t: 'title', kick: 'TEMA 4', text: 'Agustín de Hipona', sub: 'Fe y razón unidas', d: 6, say: 'Tema cuatro. Agustín, Platón y el cristianismo.' },
  { t: 'text', head: 'Contra el escéptico', body: 'Si me engaño, existo. La verdad está dentro: Dios ilumina la mente.', d: 11 },
  { t: 'steps', head: 'El mal', items: ['No es una sustancia', 'Es privación de bien', 'Libre albedrío mal usado', 'Necesitamos la gracia'], d: 12, try: 1, tryq: '¿Qué es el mal?' },
  { t: 'table', head: 'Dos ciudades', rows: [['de Dios', 'amor a Dios'], ['terrena', 'amor a sí'], ['historia', 'lineal, con fin', 'c4']], d: 11 },
  { t: 'end', items: ['Cree para comprender', 'Iluminación', 'Historia con sentido'], d: 7 } ],
  { after: 2, q: 'La historia para Agustín es…', o: ['lineal', 'cíclica', 'eterna', 'lucha de clases'], a: 0, why: 'De la creación al juicio.' }),
R('f-t5-tomas', 5, 'Tomás', 'Fe, razón y ley natural', [
  { t: 'title', kick: 'TEMA 5', text: 'Tomás de Aquino', sub: 'Aristóteles cristiano', d: 6, say: 'Tema cinco. Tomás de Aquino concilia fe y razón.' },
  { t: 'text', head: 'Fe y razón', body: 'Distintas, pero sin contradicción. Coinciden en los preámbulos de la fe.', d: 10 },
  { t: 'steps', head: 'Cinco vías', items: ['Movimiento', 'Causa eficiente', 'Contingencia', 'Grados', 'Finalidad'], d: 13, try: 2, tryq: '¿Qué vía habla de seres que pueden no ser?' },
  { t: 'table', head: 'Leyes', rows: [['eterna', 'plan de Dios'], ['natural', 'la razón la conoce'], ['positiva', 'la hacen los humanos', 'c4']], d: 11 },
  { t: 'end', items: ['Esencia ≠ existencia', 'Vías a posteriori', 'Ley injusta no es ley'], d: 7 } ],
  { after: 2, q: 'Las cinco vías son argumentos…', o: ['a posteriori', 'a priori', 'de fe', 'escépticos'], a: 0, why: 'Parten de los efectos.' }),
R('f-t6-descartes', 6, 'Descartes', 'Pienso, luego existo', [
  { t: 'title', kick: 'TEMA 6', text: 'Descartes', sub: 'La razón como método', d: 6, say: 'Tema seis. Descartes y el comienzo de la filosofía moderna.' },
  { t: 'steps', head: 'Reglas del método', items: ['Evidencia', 'Análisis', 'Síntesis', 'Enumeración'], d: 11, try: 1, tryq: '¿Cuál es la primera regla?' },
  { t: 'steps', head: 'La duda', items: ['Los sentidos', 'El sueño', 'El genio maligno', 'Cogito'], d: 12 },
  { t: 'formula', label: 'Primera verdad', f: 'pienso, luego existo', note: 'Criterio: claridad y distinción.', d: 9 },
  { t: 'end', items: ['Dios garantiza la verdad', 'Res cogitans y res extensa', 'Cuerpo = máquina'], d: 7 } ],
  { after: 2, q: '¿Qué duda afecta a las matemáticas?', o: ['genio maligno', 'sueño', 'sentidos', 'ninguna'], a: 0, why: 'Duda hiperbólica.' }),
R('f-t7-hume', 7, 'Hume', 'Impresiones y costumbre', [
  { t: 'title', kick: 'TEMA 7', text: 'Hume', sub: 'Empirismo radical', d: 6, say: 'Tema siete. Hume: todo viene de la experiencia.' },
  { t: 'formula', label: 'Principio de copia', f: 'idea ← impresión', note: 'Si no hay impresión, la idea no tiene contenido.', d: 10 },
  { t: 'table', head: 'Conocimiento', rows: [['relaciones de ideas', 'necesarias'], ['cuestiones de hecho', 'probables'], ['causalidad', 'costumbre', 'c4']], d: 12 },
  { t: 'steps', head: 'Sin impresión', items: ['Sustancia material', 'Yo: haz de percepciones', 'Dios', 'Conexión necesaria'], d: 12, try: 1, tryq: '¿Qué es el yo para Hume?' },
  { t: 'end', items: ['Razón esclava de las pasiones', 'Moral = sentimiento', 'Del es no sale el debe'], d: 7 } ],
  { after: 2, q: 'Creemos en la causalidad por…', o: ['costumbre', 'demostración', 'revelación', 'intuición'], a: 0, why: 'Conjunción constante.' }),
R('f-t8-kant', 8, 'Kant', 'Atrévete a saber', [
  { t: 'title', kick: 'TEMA 8', text: 'Ilustración y Kant', sub: 'Razón, deber y autonomía', d: 6, say: 'Tema ocho. La Ilustración y Kant.' },
  { t: 'text', head: 'Ilustración', body: 'Salir de la minoría de edad. Rousseau: contrato social y voluntad general.', d: 10 },
  { t: 'table', head: 'Conocer', rows: [['sensibilidad', 'espacio y tiempo'], ['entendimiento', 'categorías'], ['razón', 'alma, mundo, Dios', 'c4']], d: 12 },
  { t: 'steps', head: 'Imperativo categórico', items: ['Ley universal', 'Persona como fin', 'Por deber', 'Autonomía'], d: 12, try: 2, tryq: '¿Cómo hay que tratar a las personas?' },
  { t: 'end', items: ['Fenómeno, no noúmeno', 'Ética formal', 'Paz perpetua'], d: 7 } ],
  { after: 2, q: 'Para Kant solo conocemos…', o: ['fenómenos', 'noúmenos', 'Ideas', 'impresiones sueltas'], a: 0, why: 'La cosa en sí se piensa, no se conoce.' }),
R('f-t9-marx', 9, 'Marx', 'Transformar el mundo', [
  { t: 'title', kick: 'TEMA 9', text: 'Marx', sub: 'Materialismo histórico', d: 6, say: 'Tema nueve. Marx y la crítica del capitalismo.' },
  { t: 'steps', head: 'Alienación', items: ['Del producto', 'De la actividad', 'De la especie', 'De los demás'], d: 12, try: 1, tryq: '¿Qué es la alienación?' },
  { t: 'formula', label: 'Plusvalía', f: 'valor creado − salario', note: 'Trabajo no pagado: origen del beneficio.', d: 10 },
  { t: 'table', head: 'La sociedad', rows: [['infraestructura', 'economía'], ['superestructura', 'Estado, ideas'], ['motor', 'lucha de clases', 'c4']], d: 12 },
  { t: 'end', items: ['Religión: opio del pueblo', 'Revolución', 'Sociedad sin clases'], d: 7 } ],
  { after: 2, q: 'El Estado pertenece a la…', o: ['superestructura', 'infraestructura', 'fuerza productiva', 'plusvalía'], a: 0, why: 'Lo condiciona la base económica.' }),
R('f-t10-nietzsche', 10, 'Nietzsche', 'El martillo', [
  { t: 'title', kick: 'TEMA 10', text: 'Nietzsche', sub: 'Filosofía a martillazos', d: 6, say: 'Tema diez. Nietzsche contra la cultura occidental.' },
  { t: 'text', head: 'Crítica', body: 'Platón y el cristianismo inventaron otro mundo y despreciaron la vida. La verdad: metáforas olvidadas.', d: 11 },
  { t: 'table', head: 'Dos morales', rows: [['señores', 'afirman la vida'], ['esclavos', 'resentimiento', 'c4']], d: 10 },
  { t: 'steps', head: 'Tras la muerte de Dios', items: ['Nihilismo', 'Transmutación de valores', 'Voluntad de poder', 'Eterno retorno', 'Superhombre'], d: 13, try: 3, tryq: '¿Qué es el eterno retorno?' },
  { t: 'end', items: ['Camello, león, niño', 'Crear valores', 'Amor fati'], d: 7 } ],
  { after: 2, q: 'El cristianismo es para Nietzsche…', o: ['moral de esclavos', 'moral de señores', 'voluntad de poder sana', 'superhombre'], a: 0, why: 'Nacida del resentimiento.' }),
R('f-t11-ortega', 11, 'Ortega y Arendt', 'Vida y acción', [
  { t: 'title', kick: 'TEMA 11', text: 'Ortega y Arendt', sub: 'Razón vital y política', d: 6, say: 'Tema once. Ortega y Gasset y Hannah Arendt.' },
  { t: 'formula', label: 'Ortega', f: 'yo soy yo y mi circunstancia', note: 'La vida es la realidad radical.', d: 10 },
  { t: 'text', head: 'Perspectivismo', body: 'Cada punto de vista es verdadero pero parcial. La verdad se construye sumándolos.', d: 10 },
  { t: 'steps', head: 'Arendt', items: ['Labor', 'Trabajo', 'Acción', 'Pluralidad', 'Banalidad del mal'], d: 13, try: 4, tryq: '¿Qué significa la banalidad del mal?' },
  { t: 'end', items: ['Razón vital e histórica', 'Hombre-masa', 'Pensar por uno mismo'], d: 7 } ],
  { after: 1, q: 'Para Ortega la realidad radical es…', o: ['la vida', 'la materia', 'Dios', 'la razón pura'], a: 0, why: 'En ella aparece todo lo demás.' }),
R('f-t12-feminismo', 12, 'Feminismo', 'Igual razón, iguales derechos', [
  { t: 'title', kick: 'TEMA 12', text: 'Pensamiento feminista', sub: 'De Wollstonecraft a Beauvoir', d: 6, say: 'Tema doce. El pensamiento feminista.' },
  { t: 'table', head: 'Fechas', rows: [['1791', 'De Gouges'], ['1792', 'Wollstonecraft'], ['1931', 'voto en España'], ['1949', 'El segundo sexo', 'c4']], d: 12 },
  { t: 'text', head: 'Wollstonecraft', body: 'La razón es de todos. La inferioridad es fruto de la educación. Crítica a Rousseau.', d: 10 },
  { t: 'formula', label: 'Beauvoir', f: 'no se nace mujer: se llega a serlo', note: 'La mujer, definida como la Otra.', d: 10, try: 1, tryq: '¿Qué quiere decir la frase de Beauvoir?' },
  { t: 'end', items: ['Igualdad formal y real', 'Lo personal es político', 'Ética del cuidado'], d: 7 } ],
  { after: 1, q: '¿Quién escribió la Vindicación de los derechos de la mujer?', o: ['Wollstonecraft', 'Beauvoir', 'De Gouges', 'Arendt'], a: 0, why: 'En 1792.' })
];
})();
