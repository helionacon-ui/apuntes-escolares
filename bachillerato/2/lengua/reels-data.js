/* Reels de Lengua Castellana y Literatura II. Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
window.REELS = [
R('l-t1-variedades', 1, 'Variedades', 'Una lengua, muchas formas', [
  { t: 'title', kick: 'TEMA 1', text: 'El español y sus variedades', sub: 'Ninguna es mejor que otra', d: 6, say: 'Tema uno. El español cambia según el lugar, el grupo y la situación.' },
  { t: 'table', head: 'Cuatro variedades', rows: [['Diacrónica', 'el tiempo'], ['Diatópica', 'el lugar: murciano, andaluz…'], ['Diastrática', 'el nivel social', 'c4'], ['Diafásica', 'la situación: formal, coloquial']], d: 12 },
  { t: 'text', head: 'El habla de Murcia', body: 'Pérdida de la -s final, diminutivo en -ico y palabras como «acho» o «bajoca». Son rasgos del dialecto, no errores.', d: 10 },
  { t: 'steps', head: 'Hazlo adecuado', items: ['«q me deis el certificado ya»', 'Saludo: «Buenos días:»', 'Petición cortés: «les escribo para solicitar…»', 'Cierre: «Gracias por su atención»'], d: 14, try: 1, tryq: '¿Cómo empezarías un correo a la secretaría?' },
  { t: 'end', items: ['Variedad ≠ error', 'Adecuación: registro según la situación', 'En el examen: registro formal'], d: 7 } ],
  { after: 1, q: '«Ustedes» por «vosotros» en Canarias es variedad…', o: ['diatópica', 'diastrática', 'diafásica', 'vulgar'], a: 0, why: 'Depende del lugar.' }),
R('l-t2-resumen', 2, 'Comprensión', 'Tema, resumen y estructura', [
  { t: 'title', kick: 'TEMA 2', text: 'Comprender un texto', sub: 'Tema, resumen y estructura', d: 6, say: 'Tema dos. Contar un texto en pocas palabras sin traicionarlo.' },
  { t: 'formula', label: 'El tema', f: 'Sintagma nominal: asunto + enfoque', note: '«La degradación del Mar Menor y la falta de voluntad para salvarlo».', d: 10 },
  { t: 'steps', head: 'Cuatro pasos para resumir', items: ['Lee dos veces y subraya', 'Una idea por párrafo', 'Ordena y enlaza con conectores', 'Redacta con tus palabras: ¼ del texto'], d: 14, try: 3, tryq: '¿Qué extensión debe tener un resumen?' },
  { t: 'table', head: 'Dónde está la tesis', rows: [['Al principio', 'analizante'], ['Al final', 'sintetizante'], ['En los dos sitios', 'encuadrada', 'c4']], d: 10 },
  { t: 'end', items: ['Tema sin verbo', 'Resumen objetivo', 'Estructura: partes y líneas'], d: 7 } ],
  { after: 3, q: 'Tesis al final del texto: estructura…', o: ['sintetizante', 'analizante', 'encuadrada', 'paralela'], a: 0, why: 'Los argumentos llevan a la conclusión.' }),
R('l-t3-argumentos', 3, 'Argumentación', 'Convencer con razones', [
  { t: 'title', kick: 'TEMA 3', text: 'La argumentación', sub: 'Analizar y escribir opiniones', d: 6, say: 'Tema tres. Cómo argumenta un texto y cómo argumentas tú.' },
  { t: 'table', head: 'Tipos de argumentos', rows: [['Autoridad', 'según la OMS…'], ['Datos', 'el 70 %…'], ['Ejemplo', 'como pasó en…'], ['Causa-efecto', 'si…, entonces…'], ['Refutación', 'se dice que…, pero…', 'c4']], d: 13 },
  { t: 'text', head: 'Cuidado con las falacias', body: 'Atacar a la persona, generalizar desde un caso o reducirlo todo a dos opciones no son buenos argumentos.', d: 10 },
  { t: 'steps', head: 'Tu opinión en 5 bloques', items: ['Introducción con la tesis', 'Argumento 1 con un dato', 'Argumento 2 con un ejemplo', 'Contraargumento rebatido', 'Conclusión y propuesta'], d: 15, try: 3, tryq: '¿Para qué sirve el contraargumento?' },
  { t: 'end', items: ['Tesis clara', 'Argumentos variados', 'Registro formal y conectores'], d: 7 } ],
  { after: 2, q: '«O estás conmigo o contra mí» es…', o: ['falso dilema', 'autoridad', 'analogía', 'refutación'], a: 0, why: 'Reduce todo a dos opciones.' }),
R('l-t4-cohesion', 4, 'Cohesión', 'Los hilos del texto', [
  { t: 'title', kick: 'TEMA 4', text: 'Coherencia y cohesión', sub: 'Cómo se enlazan las frases', d: 6, say: 'Tema cuatro. Los mecanismos que unen un texto.' },
  { t: 'table', head: 'Referencia', rows: [['Anáfora', 'remite a algo anterior'], ['Catáfora', 'anticipa algo posterior'], ['Deixis', 'remite a la situación: yo, aquí, hoy', 'c4']], d: 11 },
  { t: 'table', head: 'Léxico', rows: [['Sinonimia', 'Mar Menor → la laguna'], ['Hiperonimia', 'peces → animales'], ['Campo semántico', 'nitratos, vertidos, humedales']], d: 11 },
  { t: 'steps', head: 'Cómo comentarlo', items: ['Nombre del mecanismo', 'Ejemplo del texto con su línea', 'Función: evitar repetir, insistir, contrastar'], d: 12, try: 2, tryq: '¿Basta con hacer una lista?' },
  { t: 'end', items: ['Referencia', 'Sustituciones léxicas', 'Conectores con su valor'], d: 7 } ],
  { after: 2, q: '«Lo dijo claro: no volvería». «Lo» es…', o: ['catáfora', 'anáfora', 'deixis', 'elipsis'], a: 0, why: 'Anticipa lo que viene.' }),
R('l-t5-palabras', 5, 'Léxico', 'Desmontar palabras', [
  { t: 'title', kick: 'TEMA 5', text: 'El léxico', sub: 'Palabras como piezas', d: 6, say: 'Tema cinco. Cómo se forman las palabras y qué significan.' },
  { t: 'formula', label: 'Segmentar', f: 'in + mort + al + idad', note: 'Prefijo + lexema + sufijos: palabra derivada.', d: 10 },
  { t: 'table', head: 'Procedimientos', rows: [['Derivación', 'marino, rehacer'], ['Composición', 'sacacorchos, girasol'], ['Parasíntesis', 'entristecer, sietemesino', 'c4'], ['Siglas y acrónimos', 'ONU, ovni']], d: 12 },
  { t: 'steps', head: 'Definir «erraba» en contexto', items: ['Lee la frase: «erraba por las calles»', 'Misma categoría: verbo en imperfecto', 'Sin usar la familia de la palabra', '«Vagaba sin rumbo»'], d: 13, try: 1, tryq: '¿Puedes definir un verbo con un sustantivo?' },
  { t: 'end', items: ['Lexema + morfemas', 'Parasíntesis: prefijo y sufijo a la vez', 'Definición adaptada al contexto'], d: 7 } ],
  { after: 2, q: '«Enrojecer» es…', o: ['parasintética', 'compuesta', 'simple', 'acrónimo'], a: 0, why: 'No existen «enrojo» ni «rojecer».' }),
R('l-t6-morfologia', 6, 'Morfología', 'Categorías gramaticales', [
  { t: 'title', kick: 'TEMA 6', text: 'Morfología', sub: 'Cada palabra en su familia', d: 6, say: 'Tema seis. Las categorías gramaticales y sus rasgos.' },
  { t: 'table', head: 'Variables e invariables', rows: [['Variables', 'sustantivo, adjetivo, determinante, pronombre, verbo'], ['Invariables', 'adverbio, preposición, conjunción, interjección', 'c4']], d: 10 },
  { t: 'steps', head: '«Aparecieron»', items: ['Verbo aparecer, 2.ª conjugación', '3.ª persona del plural', 'Pretérito perfecto simple de indicativo', 'Aspecto perfectivo, voz activa'], d: 13, try: 2, tryq: '¿Qué tiempo verbal es «aparecieron»?' },
  { t: 'table', head: 'Los tres «que»', rows: [['Relativo', 'el libro que leí (= el cual)'], ['Conjunción', 'dijo que vendría'], ['Comparativo', 'más alto que tú', 'c4']], d: 11 },
  { t: 'end', items: ['Con sustantivo: determinante', 'Solo: pronombre', 'Verbo: persona, número, tiempo, modo'], d: 7 } ],
  { after: 3, q: '«Quiero ese»: «ese» es…', o: ['pronombre', 'determinante', 'adverbio', 'adjetivo'], a: 0, why: 'No acompaña a un sustantivo.' }),
R('l-t7-oracion', 7, 'Oración simple', 'Analizar una oración', [
  { t: 'title', kick: 'TEMA 7', text: 'La oración simple', sub: 'Verbo, sujeto y complementos', d: 6, say: 'Tema siete. Analizamos una oración paso a paso.' },
  { t: 'steps', head: '«Los vecinos entregaron sus quejas al alcalde»', items: ['Verbo: entregaron', 'Sujeto: los vecinos (concuerda)', 'CD: sus quejas → las entregaron', 'CI: al alcalde → le entregaron'], d: 16, try: 2, tryq: '¿Cómo compruebas el complemento directo?' },
  { t: 'table', head: 'Pruebas', rows: [['CD', 'lo, la, los, las'], ['CI', 'le, les'], ['Atributo', 'lo (con ser, estar, parecer)'], ['C. régimen', 'preposición exigida', 'c4']], d: 12 },
  { t: 'text', head: 'Pasiva refleja', body: '«Se alquilan apartamentos»: «apartamentos» es el sujeto, por eso el verbo va en plural.', d: 9 },
  { t: 'end', items: ['Primero el verbo', 'Sujeto: concordancia', 'Escribe la prueba'], d: 7 } ],
  { after: 2, q: 'En «Hay muchas dudas», «muchas dudas» es…', o: ['CD', 'sujeto', 'atributo', 'CRég'], a: 0, why: 'Haber es impersonal: «las hay».' }),
R('l-t8-sustantivas', 8, 'Sustantivas', 'Coordinación y sustantivas', [
  { t: 'title', kick: 'TEMA 8', text: 'Oración compuesta I', sub: 'Coordinadas y sustantivas', d: 6, say: 'Tema ocho. Cuando hay más de un verbo.' },
  { t: 'table', head: 'Coordinadas', rows: [['Copulativas', 'y, e, ni'], ['Disyuntivas', 'o, u'], ['Adversativas', 'pero, sino', 'c4'], ['Explicativas', 'es decir']], d: 11 },
  { t: 'formula', label: 'Prueba de la sustantiva', f: 'subordinada → «eso»', note: '«Dijo [que vendría]» → «lo dijo»: CD.', d: 10 },
  { t: 'steps', head: '«Me preocupa que no llueva»', items: ['Dos verbos: preocupa, llueva', '«Que no llueva» → «eso»', '«Eso me preocupa»: concuerda', 'Sustantiva de sujeto'], d: 14, try: 2, tryq: '¿Qué función hace «eso» en «eso me preocupa»?' },
  { t: 'end', items: ['Cuenta los verbos', 'Sustituye por «eso»', 'El «que» conjunción no tiene función'], d: 7 } ],
  { after: 3, q: '«Se olvidó [de que había examen]»', o: ['CRég', 'CD', 'CN', 'sujeto'], a: 0, why: '«Se olvidó de eso».' }),
R('l-t9-relativas', 9, 'Relativas y adverbiales', 'Relativas y adverbiales', [
  { t: 'title', kick: 'TEMA 9', text: 'Oración compuesta II', sub: 'Relativas y adverbiales', d: 6, say: 'Tema nueve. Subordinadas de relativo y adverbiales.' },
  { t: 'steps', head: '«El libro que me prestaste»', items: ['«Que» = el cual: relativo', 'Antecedente: libro', 'Me prestaste el libro → CD', 'La subordinada es CN de «libro»'], d: 15, try: 2, tryq: '¿Qué función tiene el relativo?' },
  { t: 'table', head: 'Adverbiales', rows: [['Causal', 'porque, ya que'], ['Final', 'para que'], ['Condicional', 'si'], ['Concesiva', 'aunque, a pesar de que', 'c4'], ['Consecutiva', 'así que, tan… que']], d: 12 },
  { t: 'text', head: 'Truco de la concesiva', body: 'Si puedes decir «a pesar de eso», es concesiva: «Aunque llueva, iremos».', d: 8 },
  { t: 'end', items: ['Relativo con función', 'Especificativa sin comas', 'Nexo = tipo de adverbial'], d: 7 } ],
  { after: 2, q: '«Habló tanto que se quedó afónico»', o: ['consecutiva', 'comparativa', 'causal', 'relativa'], a: 0, why: 'Tanto… que.' }),
R('l-t10-hernandez', 10, 'Poesía', 'Miguel Hernández', [
  { t: 'title', kick: 'TEMA 10', text: 'Miguel Hernández', sub: 'Del amor a la guerra', d: 6, say: 'Tema diez. El poeta de Orihuela.' },
  { t: 'table', head: 'Obras clave', rows: [['1933', 'Perito en lunas'], ['1936', 'El rayo que no cesa', 'c4'], ['1937', 'Vientos del pueblo'], ['1938-41', 'Cancionero y romancero de ausencias']], d: 11 },
  { t: 'formula', label: 'Medir un verso', f: 'No-ce-sa-rá‿es-te-ra-yo-que-me‿ha-bi-ta', note: '13 sílabas − 2 sinalefas = 11: endecasílabo.', d: 12 },
  { t: 'table', head: 'Símbolos de El rayo', rows: [['Rayo', 'pasión que no cesa'], ['Toro', 'fuerza y destino trágico'], ['Cuchillo, sangre', 'dolor de amor', 'c4']], d: 11 },
  { t: 'end', items: ['Sinalefa: une vocales', 'Aguda +1, esdrújula −1', 'Del yo amoroso al nosotros'], d: 7 } ],
  { after: 2, q: '«Andaluces de Jaén» tiene…', o: ['8 sílabas', '7 sílabas', '9 sílabas', '6 sílabas'], a: 0, why: '7 + 1 por terminar en aguda.' }),
R('l-t11-bernarda', 11, 'Teatro', 'La casa de Bernarda Alba', [
  { t: 'title', kick: 'TEMA 11', text: 'La casa de Bernarda Alba', sub: 'Drama de mujeres', d: 6, say: 'Tema once. La última obra de Lorca.' },
  { t: 'text', head: 'Argumento', body: 'Bernarda impone ocho años de luto a sus cinco hijas. Pepe el Romano corteja a Angustias por su dinero y se ve en secreto con Adela.', d: 11 },
  { t: 'table', head: 'Símbolos', rows: [['Negro', 'luto, represión'], ['Verde', 'deseo de Adela'], ['Bastón', 'autoridad'], ['Silencio', 'primera y última palabra', 'c4']], d: 11 },
  { t: 'steps', head: 'Final', items: ['Martirio descubre a Adela', 'Bernarda dispara a Pepe', 'Martirio miente: «ha muerto»', 'Adela se suicida; Bernarda exige silencio'], d: 14, try: 2, tryq: '¿Quién provoca el suicidio de Adela?' },
  { t: 'end', items: ['Autoritarismo frente a libertad', 'Honra y apariencias', 'Pepe nunca sale a escena'], d: 7 } ],
  { after: 2, q: '¿Qué color asociamos a Adela?', o: ['verde', 'negro', 'blanco', 'rojo'], a: 0, why: 'Su vestido verde.' }),
R('l-t12-narrativa', 12, 'Narrativa', 'Nada y Crónica', [
  { t: 'title', kick: 'TEMA 12', text: 'Narrativa del siglo XX', sub: 'Nada y Crónica de una muerte anunciada', d: 6, say: 'Tema doce. Dos novelas, dos narradores.' },
  { t: 'table', head: 'Nada (1945)', rows: [['Autora', 'Carmen Laforet'], ['Narradora', 'Andrea, en primera persona'], ['Espacio', 'Barcelona, calle de Aribau', 'c4']], d: 11 },
  { t: 'table', head: 'Crónica (1981)', rows: [['Autor', 'Gabriel García Márquez'], ['Narrador', 'testigo que investiga'], ['Estructura', 'circular: final anunciado', 'c4']], d: 11 },
  { t: 'text', head: 'Tema común', body: 'El grupo (la familia, el pueblo) pesa más que la persona: apariencias, honor y falta de libertad.', d: 9 },
  { t: 'end', items: ['Sitúa el fragmento', 'Narrador y tiempo', 'Relaciona con el conjunto'], d: 7 } ],
  { after: 2, q: 'Anunciar el final al principio es…', o: ['prolepsis', 'analepsis', 'in medias res', 'monólogo'], a: 0, why: 'Anticipa hechos.' })
];
})();
