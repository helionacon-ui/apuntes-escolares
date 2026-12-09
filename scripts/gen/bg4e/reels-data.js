/* Reels de Biología y Geología (4.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('bg4-t1-metodo', 1, 'Método', 'Piensa como científico', [
  { t: 'title', kick: 'TEMA 1', text: 'El trabajo científico', sub: 'preguntas y pruebas', d: 6, say: 'Tema uno. Cómo trabaja la ciencia.' },
  { t: 'text', head: 'Hipótesis', body: 'Una respuesta provisional que se puede comprobar con datos.', d: 9 },
  { t: 'table', head: 'Variables', rows: [['Independiente', 'la que cambio'], ['Dependiente', 'la que mido', 'c2'], ['Controladas', 'iguales']], d: 10, try: 1, tryq: '¿Para qué sirve el grupo control?' },
  { t: 'text', head: 'Repite', body: 'Muchos individuos y varias repeticiones: así el azar no engaña.', d: 8 },
  E(['Una variable cada vez', 'Grupo control', 'Correlación no es causa']) ],
  { after: 2, q: 'La variable que mido es la…', o: ['independiente', 'dependiente', 'controlada', 'aleatoria'], a: 1, why: 'Depende de la que cambio.' }),
R('bg4-t2-celula', 2, 'Célula', 'La unidad de vida', [
  { t: 'title', kick: 'TEMA 2', text: 'La célula', sub: 'estructura y tipos', d: 6, say: 'Tema dos. La célula, unidad de vida.' },
  { t: 'table', head: 'Tipos', rows: [['Procariota', 'sin núcleo'], ['Eucariota', 'con núcleo', 'c2']], d: 9 },
  { t: 'text', head: 'Vegetal', body: 'Pared de celulosa, cloroplastos y una gran vacuola.', d: 9, try: 1, tryq: '¿Dónde se hace la fotosíntesis?' },
  { t: 'text', head: 'Ósmosis', body: 'El agua pasa hacia donde hay más sales disueltas.', d: 8 },
  E(['Teoría celular', 'Orgánulos', 'Ósmosis']) ],
  { after: 2, q: 'La fotosíntesis ocurre en…', o: ['la mitocondria', 'el cloroplasto', 'el ribosoma', 'el núcleo'], a: 1, why: 'Tiene clorofila.' }),
R('bg4-t3-division', 3, 'División', 'Copiar y mezclar', [
  { t: 'title', kick: 'TEMA 3', text: 'Mitosis y meiosis', sub: 'el ciclo celular', d: 6, say: 'Tema tres. Cómo se dividen las células.' },
  { t: 'text', head: 'Interfase', body: 'La célula crece y copia su ADN antes de dividirse.', d: 8 },
  { t: 'table', head: 'Comparación', rows: [['Mitosis', '2 células iguales'], ['Meiosis', '4 células, mitad de cromosomas', 'c5']], d: 10, try: 1, tryq: '¿Cuántos cromosomas tiene un óvulo humano?' },
  { t: 'text', head: 'Variedad', body: 'El sobrecruzamiento mezcla genes: cada gameto es único.', d: 8 },
  E(['Profase, metafase, anafase, telofase', '46 y 23', 'Meiosis = gametos']) ],
  { after: 2, q: 'Un óvulo humano tiene…', o: ['46 cromosomas', '23 cromosomas', '92 cromosomas', '12 cromosomas'], a: 1, why: 'Es haploide.' }),
R('bg4-t4-adn', 4, 'ADN', 'Las instrucciones de la vida', [
  { t: 'title', kick: 'TEMA 4', text: 'El ADN', sub: 'del gen a la proteína', d: 6, say: 'Tema cuatro. El ADN y los genes.' },
  { t: 'text', head: 'Doble hélice', body: 'Dos cadenas unidas: A con T y G con C.', d: 9, try: 1, tryq: '¿Cuál es la complementaria de ATG?' },
  { t: 'table', head: 'Del gen a la proteína', rows: [['Transcripción', 'ADN → ARNm'], ['Traducción', 'ARNm → proteína', 'c2']], d: 10 },
  { t: 'text', head: 'Código', body: 'Cada tres bases, un aminoácido.', d: 7 },
  E(['A-T, G-C', 'En el ARN, U', 'Codón = 3 bases']) ],
  { after: 1, q: 'La complementaria de ATG es…', o: ['ATG', 'TAC', 'UAC', 'GCA'], a: 1, why: 'A-T, T-A, G-C.' }),
R('bg4-t5-mendel', 5, 'Mendel', 'Guisantes y probabilidades', [
  { t: 'title', kick: 'TEMA 5', text: 'Las leyes de Mendel', sub: 'herencia', d: 6, say: 'Tema cinco. Las leyes de la herencia.' },
  { t: 'text', head: 'Alelos', body: 'De cada gen llevamos dos versiones: una de cada progenitor.', d: 8 },
  { t: 'table', head: 'Aa × Aa', rows: [['AA', '1/4'], ['Aa', '2/4', 'c2'], ['aa', '1/4', 'c5']], d: 10, try: 1, tryq: '¿Qué fracción muestra el carácter recesivo?' },
  { t: 'text', head: 'Prueba', body: 'Cruza con un aa para saber si un dominante es AA o Aa.', d: 8 },
  E(['Dominante y recesivo', '3:1', '9:3:3:1']) ],
  { after: 2, q: 'Aa × Aa da recesivos en proporción…', o: ['1/2', '1/4', '3/4', '0'], a: 1, why: 'Solo los aa.' }),
R('bg4-t6-biotec', 6, 'Herencia humana', 'Del daltonismo a CRISPR', [
  { t: 'title', kick: 'TEMA 6', text: 'Herencia humana', sub: 'y biotecnología', d: 6, say: 'Tema seis. Herencia humana y biotecnología.' },
  { t: 'text', head: 'Ligado al X', body: 'El daltonismo es más frecuente en varones: solo tienen un X.', d: 9, try: 1, tryq: '¿Quién determina el sexo del bebé?' },
  { t: 'table', head: 'Técnicas', rows: [['PCR', 'copiar ADN'], ['Transgénicos', 'genes de otra especie', 'c2'], ['CRISPR', 'editar genes']], d: 10 },
  { t: 'text', head: 'Cerca', body: 'Francis Mojica estudió microbios de las salinas de Santa Pola: clave para CRISPR.', d: 9 },
  E(['XX y XY', 'Mutaciones', 'Ética']) ],
  { after: 1, q: 'El sexo del bebé lo determina…', o: ['el óvulo', 'el espermatozoide', 'la dieta', 'el azar del útero'], a: 1, why: 'Lleva X o Y.' }),
R('bg4-t7-evolucion', 7, 'Evolución', 'Variación y selección', [
  { t: 'title', kick: 'TEMA 7', text: 'La evolución', sub: 'de Darwin a hoy', d: 6, say: 'Tema siete. Cómo cambian las especies.' },
  { t: 'table', head: 'Teorías', rows: [['Lamarck', 'uso y herencia', 'c4'], ['Darwin', 'selección natural', 'c2']], d: 9 },
  { t: 'text', head: 'Selección', body: 'Hay variación; los mejor adaptados dejan más descendientes.', d: 9, try: 1, tryq: '¿Por qué aparecen bacterias resistentes?' },
  { t: 'text', head: 'En Murcia', body: 'Cueva Victoria y la Sima de las Palomas guardan fósiles humanos.', d: 8 },
  E(['Variación', 'Selección', 'Antepasado común']) ],
  { after: 2, q: 'La selección natural la propuso…', o: ['Lamarck', 'Darwin', 'Mendel', 'Wegener'], a: 1, why: 'Con Wallace, en 1858-1859.' }),
R('bg4-t8-historia', 8, 'Historia de la Tierra', 'Leer las rocas', [
  { t: 'title', kick: 'TEMA 8', text: 'La historia de la Tierra', sub: '4 600 millones de años', d: 6, say: 'Tema ocho. La historia escrita en las rocas.' },
  { t: 'text', head: 'Superposición', body: 'Lo de abajo es más antiguo; lo que corta, más moderno.', d: 9, try: 1, tryq: '¿Qué fósil indica el Mesozoico?' },
  { t: 'table', head: 'Eras', rows: [['Paleozoico', 'trilobites'], ['Mesozoico', 'dinosaurios', 'c2'], ['Cenozoico', 'mamíferos']], d: 10 },
  { t: 'text', head: 'Relojes', body: 'Los isótopos radiactivos se reducen a la mitad a ritmo fijo.', d: 8 },
  E(['Estratos', 'Fósiles guía', 'Datación absoluta']) ],
  { after: 1, q: 'Los ammonites son fósiles guía del…', o: ['Paleozoico', 'Mesozoico', 'Cenozoico', 'Precámbrico'], a: 1, why: 'Se extinguieron hace 66 Ma.' }),
R('bg4-t9-estructura', 9, 'Interior', 'Viaje al centro de la Tierra', [
  { t: 'title', kick: 'TEMA 9', text: 'El interior de la Tierra', sub: 'capas y ondas', d: 6, say: 'Tema nueve. Cómo es el interior de la Tierra.' },
  { t: 'text', head: 'Ondas', body: 'Las P atraviesan todo; las S, solo sólidos.', d: 8, try: 1, tryq: '¿Qué capa no atraviesan las ondas S?' },
  { t: 'table', head: 'Capas', rows: [['Corteza', '5-70 km'], ['Manto', 'hasta 2 900 km', 'c5'], ['Núcleo', 'hierro y níquel', 'c4']], d: 10 },
  { t: 'text', head: 'Convección', body: 'El calor interno mueve el manto y las placas.', d: 8 },
  E(['P y S', 'Moho y Gutenberg', 'Núcleo externo líquido']) ],
  { after: 1, q: 'Las ondas S no atraviesan…', o: ['la corteza', 'el núcleo externo', 'el manto', 'la litosfera'], a: 1, why: 'Es líquido.' }),
R('bg4-t10-placas', 10, 'Placas', 'Un puzle en movimiento', [
  { t: 'title', kick: 'TEMA 10', text: 'Tectónica de placas', sub: 'de Pangea a hoy', d: 6, say: 'Tema diez. La tectónica de placas.' },
  { t: 'text', head: 'Wegener', body: 'Los continentes estuvieron unidos en Pangea.', d: 8 },
  { t: 'table', head: 'Bordes', rows: [['Divergente', 'dorsal'], ['Convergente', 'cordillera, fosa', 'c4'], ['Transformante', 'falla']], d: 10, try: 1, tryq: '¿Qué placas chocan bajo Murcia?' },
  { t: 'text', head: 'Murcia', body: 'África empuja a Eurasia: Béticas y terremotos como el de Lorca en 2011.', d: 9 },
  E(['Pangea', 'Tres bordes', 'Riesgo sísmico']) ],
  { after: 2, q: 'Bajo Murcia chocan…', o: ['América y Eurasia', 'África y Eurasia', 'Nazca y Pacífico', 'India y Asia'], a: 1, why: 'Por eso hay Béticas.' }),
R('bg4-t11-relieve', 11, 'Relieve', 'Agua, viento y riesgo', [
  { t: 'title', kick: 'TEMA 11', text: 'El relieve', sub: 'y los riesgos', d: 6, say: 'Tema once. Cómo se modela el paisaje.' },
  { t: 'text', head: 'Procesos', body: 'Meteorización, erosión, transporte y sedimentación.', d: 8 },
  { t: 'text', head: 'Ramblas', body: 'Cauces secos que con lluvia intensa llevan avenidas en minutos.', d: 9, try: 1, tryq: '¿Qué factor baja si no construimos en zonas inundables?' },
  { t: 'table', head: 'Riesgo', rows: [['Peligrosidad', 'el fenómeno'], ['Exposición', 'lo que hay', 'c2'], ['Vulnerabilidad', 'cuánto se daña', 'c4']], d: 10 },
  E(['Internos construyen', 'Externos desgastan', 'Prevenir']) ],
  { after: 2, q: 'No construir en ramblas reduce…', o: ['la peligrosidad', 'la exposición', 'la lluvia', 'la erosión'], a: 1, why: 'Hay menos bienes en peligro.' }),
R('bg4-t12-ecologia', 12, 'Ecología', 'Energía, materia y Mar Menor', [
  { t: 'title', kick: 'TEMA 12', text: 'Ecosistemas', sub: 'y sostenibilidad', d: 6, say: 'Tema doce. Ecosistemas y sostenibilidad.' },
  { t: 'table', head: 'Niveles', rows: [['Productores', 'luz → materia'], ['Consumidores', 'comen a otros', 'c2'], ['Descomponedores', 'reciclan']], d: 10 },
  { t: 'text', head: '10 %', body: 'Solo una pequeña parte de la energía pasa al siguiente nivel.', d: 8, try: 1, tryq: '¿Qué causa la eutrofización?' },
  { t: 'text', head: 'Mar Menor', body: 'Exceso de nitratos, algas, falta de oxígeno y muerte de peces.', d: 9 },
  E(['Energía fluye', 'Materia circula', 'Actúa sostenible']) ],
  { after: 2, q: 'La eutrofización se debe a…', o: ['falta de sal', 'exceso de nutrientes', 'el frío', 'los terremotos'], a: 1, why: 'Sobre todo nitratos.' })
];
})();
