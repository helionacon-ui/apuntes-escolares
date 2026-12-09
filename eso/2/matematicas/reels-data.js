/* Reels de Matemáticas (2.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('m2-t1-enteros', 1, 'Enteros', 'Signos y primos', [
  { t: 'title', kick: 'TEMA 1', text: 'Enteros y divisibilidad', sub: 'signos, primos, m.c.m. y m.c.d.', d: 6, say: 'Tema uno. Números enteros y divisibilidad.' },
  { t: 'table', head: 'Signos', rows: [['(+)·(+)', '+'], ['(−)·(−)', '+', 'c6'], ['(+)·(−)', '−', 'c4']], d: 10 },
  { t: 'text', head: 'Factorizar', body: '360 = 2³ · 3² · 5. Divide entre 2, 3, 5, 7… mientras puedas.', d: 9, try: 1, tryq: '¿Es 91 un número primo?' },
  { t: 'text', head: 'm.c.m. o m.c.d.', body: 'Si algo coincide, m.c.m. Si hay que repartir en partes iguales, m.c.d.', d: 9 },
  E(['Regla de los signos', 'Factores primos', 'Coincidir o repartir']) ],
  { after: 2, q: 'm.c.m.(4, 6) =', o: ['12', '24', '2', '10'], a: 0, why: '2² · 3 = 12.' }),
R('m2-t2-racionales', 2, 'Racionales', 'Partes de un todo', [
  { t: 'title', kick: 'TEMA 2', text: 'Números racionales', sub: 'Fracciones y decimales', d: 6, say: 'Tema dos. Números racionales.' },
  { t: 'table', head: 'Operar', rows: [['+ −', 'común denominador'], ['×', 'en línea'], ['÷', 'en cruz', 'c4']], d: 10, try: 1, tryq: '¿Cuánto es 1/2 + 1/3?' },
  { t: 'formula', label: 'Generatriz', f: '0,333… = 3/9 = 1/3', note: 'Un 9 por cifra del periodo.', d: 9 },
  E(['Simplifica siempre', 'Respeta la jerarquía', 'π y √2 son irracionales']) ],
  { after: 2, q: '1/2 + 1/3 =', o: ['2/5', '5/6', '1/6', '2/6'], a: 1, why: '3/6 + 2/6.' }),
R('m2-t3-potencias', 3, 'Potencias', 'Exponentes y ceros', [
  { t: 'title', kick: 'TEMA 3', text: 'Potencias y raíces', sub: 'Y notación científica', d: 6, say: 'Tema tres. Potencias, raíces y notación científica.' },
  { t: 'table', head: 'Reglas', rows: [['aᵐ·aⁿ', 'aᵐ⁺ⁿ'], ['aᵐ : aⁿ', 'aᵐ⁻ⁿ'], ['a⁻ⁿ', '1/aⁿ', 'c4']], d: 10, try: 1, tryq: '¿2⁻³?' },
  { t: 'formula', label: 'Notación científica', f: '0,00045 = 4,5 · 10⁻⁴', note: 'Una cifra no nula antes de la coma.', d: 9 },
  E(['a⁰ = 1', '(−3)² ≠ −3²', '√(a + b) ≠ √a + √b']) ],
  { after: 2, q: '2⁻³ =', o: ['−8', '1/8', '−6', '1/6'], a: 1, why: '1/2³.' }),
R('m2-t4-proporcionalidad', 4, 'Proporcionalidad', 'Más es más, más es menos', [
  { t: 'title', kick: 'TEMA 4', text: 'Proporcionalidad', sub: 'y porcentajes', d: 6, say: 'Tema cuatro. Proporcionalidad y porcentajes.' },
  { t: 'table', head: 'Dos tipos', rows: [['Directa', 'y/x constante'], ['Inversa', 'x·y constante', 'c4']], d: 10 },
  { t: 'text', head: 'Índice', body: 'Subir un 20 %: multiplicar por 1,20. Bajar un 20 %: por 0,80.', d: 9, try: 1, tryq: '¿Subir y bajar un 10 % te deja igual?' },
  { t: 'text', head: 'Encadenados', body: 'Se multiplican los índices: 1,10 · 0,90 = 0,99.', d: 9 },
  E(['¿Directa o inversa?', 'Índices', 'Multiplica, no sumes']) ],
  { after: 2, q: 'Para quitar el IVA del 21 % se…', o: ['divide entre 1,21', 'resta un 21 %', 'multiplica por 0,79', 'divide entre 21'], a: 0, why: 'Se deshace la multiplicación.' }),
R('m2-t5-algebra', 5, 'Álgebra', 'Aritmética con letras', [
  { t: 'title', kick: 'TEMA 5', text: 'Lenguaje algebraico', sub: 'monomios y polinomios', d: 6, say: 'Tema cinco. Lenguaje algebraico y polinomios.' },
  { t: 'text', head: 'Traducir', body: 'El doble de un número más tres: 2x + 3.', d: 8 },
  { t: 'text', head: 'Semejantes', body: '3x² + 5x² = 8x². Pero 3x² + 5x no se puede juntar.', d: 9, try: 1, tryq: '¿Cuánto vale (x + 3)²?' },
  { t: 'table', head: 'Identidades', rows: [['(a + b)²', 'a² + 2ab + b²'], ['(a − b)²', 'a² − 2ab + b²', 'c4'], ['(a + b)(a − b)', 'a² − b²', 'c6']], d: 10 },
  E(['Traducir', 'Semejantes', 'Identidades notables']) ],
  { after: 2, q: '(x + 3)² =', o: ['x² + 6x + 9', 'x² + 9', 'x² + 3x + 9', '2x + 6'], a: 0, why: 'Falta el doble producto si pones x² + 9.' }),
R('m2-t6-ecuaciones', 6, 'Ecuaciones', 'El discriminante decide', [
  { t: 'title', kick: 'TEMA 6', text: 'Ecuaciones', sub: 'Primer y segundo grado', d: 6, say: 'Tema seis. Ecuaciones.' },
  { t: 'formula', label: 'Fórmula', f: 'x = (−b ± √(b² − 4ac)) / 2a', note: 'Δ > 0 dos, Δ = 0 una, Δ < 0 ninguna.', d: 10, try: 1, tryq: '¿Cuántas soluciones tiene x² + x + 1 = 0?' },
  { t: 'text', head: 'Primer grado', body: 'Paréntesis, denominadores (m.c.m.), agrupar y despejar.', d: 9 },
  E(['Comprueba siempre', 'No dividas entre x', 'Suma −b/a, producto c/a']) ],
  { after: 2, q: 'x² + x + 1 = 0 tiene…', o: ['2 soluciones', '0 soluciones reales', '1 solución', 'infinitas'], a: 1, why: 'Δ = −3.' }),
R('m2-t7-sistemas', 7, 'Sistemas', 'Dos rectas, un punto', [
  { t: 'title', kick: 'TEMA 7', text: 'Sistemas', sub: 'Dos ecuaciones a la vez', d: 6, say: 'Tema siete. Sistemas de ecuaciones.' },
  { t: 'table', head: 'Métodos', rows: [['Sustitución', 'despejar y sustituir'], ['Igualación', 'despejar lo mismo e igualar'], ['Reducción', 'sumar para cancelar', 'c4']], d: 10 },
  { t: 'text', head: 'Tipos', body: 'Secantes: una solución. Paralelas: ninguna. Coincidentes: infinitas.', d: 9, try: 1, tryq: '¿Qué pasa si llegas a 0 = 5?' },
  E(['Comprueba en las dos', 'Soluciones por parejas', 'Elige el método fácil']) ],
  { after: 2, q: 'Si llegas a 0 = 5, el sistema…', o: ['tiene infinitas', 'no tiene solución', 'tiene x = 5', 'tiene x = 0'], a: 1, why: 'Incompatible.' }),
R('m2-t8-funciones', 8, 'Funciones', 'Rectas que cuentan', [
  { t: 'title', kick: 'TEMA 8', text: 'Funciones y rectas', sub: 'pendiente y ordenada', d: 6, say: 'Tema ocho. Funciones y rectas.' },
  { t: 'text', head: 'Función', body: 'A cada x le corresponde un único y.', d: 8 },
  { t: 'table', head: 'Rectas', rows: [['y = mx', 'lineal: pasa por el origen'], ['y = mx + n', 'afín: corta el eje Y en n', 'c2']], d: 10 },
  { t: 'text', head: 'Pendiente', body: 'm = (y₂ − y₁)/(x₂ − x₁). Positiva sube, negativa baja.', d: 9, try: 1, tryq: '¿Qué pendiente tiene la recta y = 4?' },
  E(['Cuatro formas', 'Lineal y afín', 'Pendiente']) ],
  { after: 2, q: 'La recta y = −2x + 5 corta al eje Y en…', o: ['(0, 5)', '(5, 0)', '(0, −2)', '(−2, 0)'], a: 0, why: 'n = 5.' }),
R('m2-t9-geometria', 9, 'Geometría', 'Pitágoras y Tales', [
  { t: 'title', kick: 'TEMA 9', text: 'Geometría plana', sub: 'Pitágoras, Tales y áreas', d: 6, say: 'Tema nueve. Geometría plana.' },
  { t: 'formula', label: 'Pitágoras', f: 'c² = a² + b²', note: '3, 4, 5: 9 + 16 = 25.', d: 9, try: 1, tryq: 'Catetos 6 y 8: ¿hipotenusa?' },
  { t: 'text', head: 'Semejanza', body: 'Longitudes × k, áreas × k². Las sombras miden alturas.', d: 9 },
  E(['Solo triángulos rectángulos', 'Escala = razón', 'Descompón figuras']) ],
  { after: 2, q: 'Catetos 6 y 8: hipotenusa', o: ['14', '10', '12', '48'], a: 1, why: '√(36 + 64).' }),
R('m2-t10-cuerpos', 10, 'Cuerpos', 'Cuánto cabe dentro', [
  { t: 'title', kick: 'TEMA 10', text: 'Cuerpos geométricos', sub: 'Movimientos y volúmenes', d: 6, say: 'Tema diez. Movimientos y cuerpos geométricos.' },
  { t: 'table', head: 'Volumen', rows: [['Prisma, cilindro', 'base · h'], ['Pirámide, cono', 'base · h / 3'], ['Esfera', '4/3 π r³', 'c4']], d: 10, try: 1, tryq: '¿Litros en 1 m³?' },
  { t: 'text', head: 'Movimientos', body: 'Traslación, giro y simetría: misma forma y tamaño.', d: 8 },
  E(['1 dm³ = 1 L', 'Radio, no diámetro', 'Misma unidad']) ],
  { after: 2, q: '1 m³ =', o: ['100 L', '1000 L', '10 L', '1 L'], a: 1, why: '1000 dm³.' }),
R('m2-t11-estadistica', 11, 'Estadística', 'Resumir muchos datos', [
  { t: 'title', kick: 'TEMA 11', text: 'Estadística', sub: 'Centro y dispersión', d: 6, say: 'Tema once. Estadística.' },
  { t: 'table', head: 'Parámetros', rows: [['Media', 'reparto'], ['Mediana', 'dato central'], ['Moda', 'más frecuente'], ['σ', 'dispersión', 'c4']], d: 10, try: 1, tryq: '¿Cuál resiste mejor un dato extremo?' },
  { t: 'text', head: 'Gráficos', body: 'Barras, histograma o sectores según el tipo de variable.', d: 9 },
  E(['Ordena para la mediana', 'CV para comparar', 'Mira el gráfico primero']) ],
  { after: 2, q: 'Resiste mejor un dato extremo…', o: ['la media', 'la mediana', 'el rango', 'la varianza'], a: 1, why: 'Solo depende del orden.' }),
R('m2-t12-probabilidad', 12, 'Probabilidad', 'Contar y apostar bien', [
  { t: 'title', kick: 'TEMA 12', text: 'Probabilidad', sub: 'Laplace, árboles y recuento', d: 6, say: 'Tema doce. Combinatoria y probabilidad.' },
  { t: 'formula', label: 'Laplace', f: 'P = favorables / posibles', note: 'Suma 7 con dos dados: 6/36.', d: 9 },
  { t: 'text', head: 'Árbol', body: 'Multiplica por las ramas, suma las ramas que interesan. Sin reemplazo, cambian los totales.', d: 10, try: 1, tryq: '¿P(dos caras) con dos monedas?' },
  E(['«Al menos uno»: contrario', '¿Importa el orden?', 'Las ramas suman 1']) ],
  { after: 2, q: 'P(dos caras) =', o: ['1/2', '1/4', '1/3', '2/3'], a: 1, why: '½ · ½.' })
];
})();
