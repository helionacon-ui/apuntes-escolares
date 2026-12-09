/* Reels de Matemáticas (4.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('m4-t1-reales', 1, 'Reales', 'Números que llenan la recta', [
  { t: 'title', kick: 'TEMA 1', text: 'Números reales', sub: 'Racionales e irracionales', d: 6, say: 'Tema uno. Los números reales.' },
  { t: 'table', head: 'Conjuntos', rows: [['ℚ', 'fracciones: exactos o periódicos'], ['𝕀', '√2, π: infinitos sin periodo'], ['ℝ', 'todos juntos', 'c4']], d: 10 },
  { t: 'formula', label: 'Intervalo', f: '[−1, 3) ⇔ −1 ≤ x < 3', note: 'Corchete entra, paréntesis no.', d: 9, try: 1, tryq: '¿Es 0,333… racional?' },
  E(['Periódico = fracción', 'Con ∞, paréntesis', 'Mantisa entre 1 y 10']) ],
  { after: 2, q: '0,333… es…', o: ['irracional', 'racional', 'entero', 'imaginario'], a: 1, why: 'Es 1/3.' }),
R('m4-t2-potencias', 2, 'Potencias', 'Exponentes, raíces y logaritmos', [
  { t: 'title', kick: 'TEMA 2', text: 'Potencias y raíces', sub: 'Y logaritmos', d: 6, say: 'Tema dos. Potencias, radicales y logaritmos.' },
  { t: 'formula', label: 'Fraccionario', f: 'a^(m/n) = ⁿ√aᵐ', note: '27^(2/3) = 9.', d: 9 },
  { t: 'formula', label: 'Logaritmo', f: 'logₐ x = y ⇔ aʸ = x', note: 'log₂ 32 = 5.', d: 9, try: 1, tryq: '¿Cuánto vale log₃ 81?' },
  E(['Misma base para operar', 'Solo radicales semejantes se suman', 'log(x+y) ≠ log x + log y']) ],
  { after: 2, q: 'log₃ 81 =', o: ['3', '4', '27', '9'], a: 1, why: '3⁴ = 81.' }),
R('m4-t3-polinomios', 3, 'Polinomios', 'Factoriza como un número', [
  { t: 'title', kick: 'TEMA 3', text: 'Polinomios', sub: 'Ruffini y factorización', d: 6, say: 'Tema tres. Polinomios y fracciones algebraicas.' },
  { t: 'text', head: 'Teorema del resto', body: 'El resto de dividir P(x) entre x − a es P(a). Si vale 0, a es raíz.', d: 9, try: 1, tryq: '¿Es 2 raíz de x³ − 8?' },
  { t: 'table', head: 'Factorizar', rows: [['1', 'factor común'], ['2', 'identidades notables'], ['3', 'ecuación de 2.º grado'], ['4', 'Ruffini', 'c4']], d: 10 },
  E(['Raíces: divisores del término independiente', 'Ceros en los huecos', 'Tacha factores, no sumandos']) ],
  { after: 2, q: '¿Es 2 raíz de x³ − 8?', o: ['no', 'sí', 'solo si x > 0', 'no se puede saber'], a: 1, why: '2³ − 8 = 0.' }),
R('m4-t4-ecuaciones', 4, 'Ecuaciones', 'El discriminante decide', [
  { t: 'title', kick: 'TEMA 4', text: 'Ecuaciones', sub: 'Segundo grado y más', d: 6, say: 'Tema cuatro. Ecuaciones.' },
  { t: 'formula', label: 'Fórmula', f: 'x = (−b ± √(b² − 4ac)) / 2a', note: 'Δ > 0 dos, Δ = 0 una, Δ < 0 ninguna.', d: 10, try: 1, tryq: '¿Cuántas soluciones tiene x² + x + 1 = 0?' },
  { t: 'text', head: 'Bicuadradas', body: 'x⁴ − 5x² + 4 = 0 → t = x² → t = 1, 4 → x = ±1, ±2.', d: 9 },
  E(['Comprueba las irracionales', 'No dividas entre x', 'Suma −b/a, producto c/a']) ],
  { after: 2, q: 'x² + x + 1 = 0 tiene…', o: ['2 soluciones', '0 soluciones reales', '1 solución', 'infinitas'], a: 1, why: 'Δ = −3.' }),
R('m4-t5-sistemas', 5, 'Sistemas', 'Dos rectas, un punto', [
  { t: 'title', kick: 'TEMA 5', text: 'Sistemas', sub: 'Dos ecuaciones a la vez', d: 6, say: 'Tema cinco. Sistemas de ecuaciones.' },
  { t: 'table', head: 'Métodos', rows: [['Sustitución', 'despejar y sustituir'], ['Igualación', 'despejar lo mismo e igualar'], ['Reducción', 'sumar para cancelar', 'c4']], d: 10 },
  { t: 'text', head: 'Tipos', body: 'Secantes: una solución. Paralelas: ninguna. Coincidentes: infinitas.', d: 9, try: 1, tryq: '¿Qué pasa si llegas a 0 = 5?' },
  E(['Comprueba en las dos', 'Soluciones por parejas', 'Elige el método fácil']) ],
  { after: 2, q: 'Si llegas a 0 = 5, el sistema…', o: ['tiene infinitas', 'no tiene solución', 'tiene x = 5', 'tiene x = 0'], a: 1, why: 'Incompatible.' }),
R('m4-t6-inecuaciones', 6, 'Inecuaciones', 'Gira el signo', [
  { t: 'title', kick: 'TEMA 6', text: 'Inecuaciones', sub: 'Soluciones en intervalos', d: 6, say: 'Tema seis. Inecuaciones.' },
  { t: 'text', head: 'Regla de oro', body: 'Si multiplicas o divides por un negativo, el sentido se invierte.', d: 9, try: 1, tryq: '¿Solución de −2x > 6?' },
  { t: 'text', head: 'Segundo grado', body: 'Raíces → tramos → signo. Con a > 0: positiva fuera, negativa dentro.', d: 9 },
  E(['Intervalos como respuesta', 'Prueba un valor por tramo', 'Sistema = intersección']) ],
  { after: 2, q: '−2x > 6 ⇒', o: ['x > −3', 'x < −3', 'x > 3', 'x < 3'], a: 1, why: 'Se invierte al dividir entre −2.' }),
R('m4-t7-funciones', 7, 'Funciones', 'Formas que cuentan historias', [
  { t: 'title', kick: 'TEMA 7', text: 'Funciones', sub: 'Familias y características', d: 6, say: 'Tema siete. Funciones.' },
  { t: 'table', head: 'Familias', rows: [['Lineal', 'recta: y = mx + n'], ['Cuadrática', 'parábola'], ['Inversa', 'hipérbola: y = k/x'], ['Exponencial', 'y = aˣ', 'c4']], d: 11 },
  { t: 'formula', label: 'Vértice', f: 'xᵥ = −b / 2a', note: 'y = x² − 4x + 3 → (2, −1).', d: 9, try: 1, tryq: '¿Dónde está el vértice de y = x² + 6x?' },
  E(['Dominio y recorrido', 'Crece o decrece', 'TVM = cambio medio']) ],
  { after: 3, q: 'Vértice de y = x² + 6x en x =', o: ['3', '−3', '6', '0'], a: 1, why: '−6/2.' }),
R('m4-t8-finanzas', 8, 'Porcentajes', 'Multiplica por el índice', [
  { t: 'title', kick: 'TEMA 8', text: 'Porcentajes e interés', sub: 'Matemáticas del bolsillo', d: 6, say: 'Tema ocho. Porcentajes e interés.' },
  { t: 'table', head: 'Índices', rows: [['Sube 21 %', '× 1,21'], ['Baja 30 %', '× 0,70'], ['Encadenados', 'se multiplican', 'c4']], d: 10, try: 1, tryq: '¿Sube y baja un 50 % = igual?' },
  { t: 'formula', label: 'Compuesto', f: 'Cf = C · (1 + r/100)ᵗ', note: '1000 € al 5 % 10 años ≈ 1628,89 €.', d: 9 },
  E(['Precio inicial: divide', 'No sumes porcentajes', 'Compara la TAE']) ],
  { after: 2, q: 'Subir 50 % y bajar 50 % es…', o: ['igual', 'bajar 25 %', 'subir 25 %', 'bajar 50 %'], a: 1, why: '1,5 · 0,5 = 0,75.' }),
R('m4-t9-trigonometria', 9, 'Trigonometría', 'Medir sin llegar', [
  { t: 'title', kick: 'TEMA 9', text: 'Trigonometría', sub: 'Semejanza y razones', d: 6, say: 'Tema nueve. Semejanza y trigonometría.' },
  { t: 'formula', label: 'Razones', f: 'sen = op/hip · cos = cont/hip · tg = op/cont', note: 'sen² + cos² = 1.', d: 10 },
  { t: 'text', head: 'Semejanza', body: 'Longitudes × k, áreas × k², volúmenes × k³.', d: 9, try: 1, tryq: 'Si duplicas las medidas, ¿qué le pasa al área?' },
  E(['Calculadora en DEG', '30°, 45°, 60° exactos', 'Dibuja el triángulo']) ],
  { after: 2, q: 'Duplicar medidas: el área…', o: ['× 2', '× 4', '× 8', 'igual'], a: 1, why: 'k² = 4.' }),
R('m4-t10-analitica', 10, 'Analítica', 'Geometría con coordenadas', [
  { t: 'title', kick: 'TEMA 10', text: 'Geometría analítica', sub: 'Vectores y rectas', d: 6, say: 'Tema diez. Geometría analítica.' },
  { t: 'formula', label: 'Distancia', f: '|AB| = √((x₂−x₁)² + (y₂−y₁)²)', note: 'A(1,1), B(5,4): 5.', d: 9 },
  { t: 'table', head: 'Rectas', rows: [['Paralelas', 'misma pendiente'], ['Perpendiculares', 'm · m′ = −1'], ['Secantes', 'se cortan en un punto', 'c4']], d: 10, try: 1, tryq: '¿Pendiente perpendicular a m = 2?' },
  E(['AB = B − A', 'Punto medio: media', 'Recta: punto + dirección']) ],
  { after: 3, q: 'Perpendicular a m = 2:', o: ['2', '−1/2', '1/2', '−2'], a: 1, why: 'm · m′ = −1.' }),
R('m4-t11-estadistica', 11, 'Estadística', 'Resumir muchos datos', [
  { t: 'title', kick: 'TEMA 11', text: 'Estadística', sub: 'Centro y dispersión', d: 6, say: 'Tema once. Estadística.' },
  { t: 'table', head: 'Parámetros', rows: [['Media', 'reparto'], ['Mediana', 'dato central'], ['Moda', 'más frecuente'], ['σ', 'dispersión', 'c4']], d: 10, try: 1, tryq: '¿Cuál resiste mejor un dato extremo?' },
  { t: 'text', head: 'Dos variables', body: 'Nube de puntos y correlación. Correlación no es causalidad.', d: 9 },
  E(['Ordena para la mediana', 'CV para comparar', 'Mira el gráfico primero']) ],
  { after: 2, q: 'Resiste mejor un dato extremo…', o: ['la media', 'la mediana', 'el rango', 'la varianza'], a: 1, why: 'Solo depende del orden.' }),
R('m4-t12-probabilidad', 12, 'Probabilidad', 'Contar y apostar bien', [
  { t: 'title', kick: 'TEMA 12', text: 'Probabilidad', sub: 'Laplace, árboles y recuento', d: 6, say: 'Tema doce. Combinatoria y probabilidad.' },
  { t: 'formula', label: 'Laplace', f: 'P = favorables / posibles', note: 'Suma 7 con dos dados: 6/36.', d: 9 },
  { t: 'text', head: 'Árbol', body: 'Multiplica por las ramas, suma las ramas que interesan. Sin reemplazo, cambian los totales.', d: 10, try: 1, tryq: '¿P(dos caras) con dos monedas?' },
  E(['«Al menos uno»: contrario', '¿Importa el orden?', 'Las ramas suman 1']) ],
  { after: 2, q: 'P(dos caras) =', o: ['1/2', '1/4', '1/3', '2/3'], a: 1, why: '½ · ½.' })
];
})();
