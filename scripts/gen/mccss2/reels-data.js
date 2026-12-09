/* Reels de Matemáticas Aplicadas a las CC. SS. II (2º Bachillerato). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function nf(v, d) { return v.toFixed(d).replace('.', ',').replace('-', '−'); }
window.REELS = [
/* ---------- 1 · Matrices ---------- */
{ id: 'mc-t1-matrices', tema: 'Álgebra', title: 'Matrices: ventas, precios y ecuaciones', link: 'tema-01.html#fondo', scenes: [
  { t: 'title', kick: 'TEMA 1', text: 'Matrices', sub: 'Tablas que se multiplican', d: 6, say: 'Tema uno. Una matriz es una tabla de números, y sirve para hacer muchas cuentas a la vez.' },
  { t: 'matmul', head: 'Ventas · precios', A: [['20', '50', '10'], ['15', '40', '25']], B: [['2'], ['0,5'], ['3']], C: [['95'], ['125']], calc: [['20·2 + 50·0,5 + 10·3 = 95'], ['15·2 + 40·0,5 + 25·3 = 125']], d: 18, cap: 'Dos papelerías de Cartagena: unidades vendidas por precios da lo que ingresa cada una.', say: 'Cada fila son las ventas de una papelería. Multiplicamos por los precios y sumamos: noventa y cinco euros la primera, ciento veinticinco la segunda.' },
  { t: 'formula', label: 'Inversa 2 × 2', f: '(a b; c d)⁻¹ = 1/(ad − bc) · (d −b; −c a)', note: 'Solo existe si ad − bc ≠ 0.', d: 10 },
  { t: 'steps', head: 'Resolver XA + I = C', items: ['XA = C − I', 'Multiplica por A⁻¹ por la DERECHA', 'X = (C − I)·A⁻¹', 'Con A = (2 1; 3 2), C = (3 1; 4 3): X = (1 0; 2 0)'], d: 17, try: 1, tryq: '¿Por qué lado se multiplica por A⁻¹?', cap: 'La matriz que acompaña a X se «quita» por el mismo lado en el que está.' },
  { t: 'text', head: 'Cuidado', body: 'AB ≠ BA en general. Y nunca se divide entre matrices: se multiplica por la inversa.', d: 9 },
  { t: 'end', items: ['Fila por columna', 'Inversa: 1/|A| · adjunta', 'X se despeja por el lado correcto'], d: 7 } ],
  stops: [{ after: 2, q: 'Si A es 2 × 3 y B es 3 × 1, AB es…', o: ['2 × 1', '3 × 3', '1 × 2', 'No se puede'], a: 0, why: 'Los de en medio coinciden (3) y los de fuera dan 2 × 1.' }] },

/* ---------- 2 · Sistemas ---------- */
{ id: 'mc-t2-gauss', tema: 'Álgebra', title: 'Sistemas por Gauss: entradas de cine', link: 'tema-02.html#fondo', scenes: [
  { t: 'title', kick: 'TEMA 2', text: 'Sistemas de ecuaciones', sub: 'El método de Gauss', d: 6, say: 'Tema dos. Con el método de Gauss se resuelve cualquier sistema haciendo ceros.' },
  { t: 'gauss', head: 'x + 2y + z = 8 · 2x − y + z = 3 · x + y − z = 0', bar: 3, states: [
    { M: [['1', '2', '1', '8'], ['2', '−1', '1', '3'], ['1', '1', '−1', '0']] },
    { M: [['1', '2', '1', '8'], ['0', '−5', '−1', '−13'], ['1', '1', '−1', '0']], op: 'F2 → F2 − 2F1', from: 0, to: 1 },
    { M: [['1', '2', '1', '8'], ['0', '−5', '−1', '−13'], ['0', '−1', '−2', '−8']], op: 'F3 → F3 − F1', from: 0, to: 2 },
    { M: [['1', '2', '1', '8'], ['0', '−5', '−1', '−13'], ['0', '0', '−9', '−27']], op: 'F3 → 5F3 − F2', from: 1, to: 2 }],
    end: 'z = 3, y = 2, x = 1', d: 22, cap: 'Escalona y despeja de abajo arriba.' },
  { t: 'table', head: 'Cine en Murcia: 200 entradas, 1240 €', rows: [['Adulto 8 €, joven 6 €, niño 4 €', 'precios'], ['a + j + n = 200', 'entradas'], ['8a + 6j + 4n = 1240', 'dinero'], ['a = j + n', 'condición'], ['a = 100, j = 20, n = 80', 'solución', 'c6']], d: 13, cap: 'Traduce cada frase del enunciado a una ecuación.' },
  { t: 'text', head: 'Cuidado', body: 'Si al escalonar aparece 0 0 0 | 5, el sistema es incompatible. Si aparece una fila entera de ceros, puede tener infinitas soluciones.', d: 10 },
  { t: 'end', items: ['Escalona con operaciones de fila', 'Despeja de abajo arriba', 'Comprueba en las tres ecuaciones'], d: 7 } ],
  stops: [{ after: 2, q: 'La última fila queda 0 0 0 | 4. El sistema es…', o: ['Incompatible', 'Compatible determinado', 'Compatible indeterminado', 'Homogéneo'], a: 0, why: '0 = 4 es imposible.' }] },

/* ---------- 3 · Programación lineal ---------- */
{ id: 'mc-t3-plineal', tema: 'Álgebra', title: 'Programación lineal: el mejor reparto', link: 'tema-03.html#fondo', scenes: [
  { t: 'title', kick: 'TEMA 3', text: 'Programación lineal', sub: 'Optimizar con restricciones', d: 6, say: 'Tema tres. Programación lineal: sacar el máximo beneficio sin pasarse de los recursos.' },
  { t: 'steps', head: 'Cooperativa de Torre-Pacheco', items: ['x: hectáreas de lechuga; y: de brócoli', 'Máx. B = 3000x + 2000y', 'x + y ≤ 10, 2x + y ≤ 16, x ≤ 7, x, y ≥ 0', 'Dibuja la región factible'], d: 16, try: 1, tryq: 'Escribe la función objetivo antes de seguir.' },
  { t: 'table', head: 'Evaluar los vértices', rows: [['(0, 0)', '0 €'], ['(7, 0)', '21 000 €'], ['(7, 2)', '25 000 €'], ['(6, 4)', '26 000 €', 'c6'], ['(0, 10)', '20 000 €']], d: 14, cap: 'El óptimo de una función lineal sobre un polígono está siempre en un vértice.', say: 'Calculamos el beneficio en cada vértice. El mayor es seis, cuatro: veintiséis mil euros.' },
  { t: 'text', head: 'Cuidado', body: 'Si dos vértices dan el mismo valor óptimo, son solución todos los puntos del lado que los une: infinitas soluciones.', d: 10 },
  { t: 'end', items: ['Variables y función objetivo', 'Restricciones → región factible', 'Evalúa todos los vértices'], d: 7 } ],
  stops: [{ after: 2, q: '¿Dónde se alcanza el óptimo?', o: ['En un vértice de la región', 'En el centro de la región', 'Fuera de la región', 'En el origen siempre'], a: 0, why: 'Teorema fundamental de la programación lineal.' }] },

/* ---------- 4 · Límites ---------- */
{ id: 'mc-t4-limites', tema: 'Análisis', title: 'Asíntotas y continuidad', link: 'tema-04.html#fondo', scenes: [
  { t: 'title', kick: 'TEMA 4', text: 'Límites y continuidad', sub: 'Hacia dónde va la función', d: 6 },
  { t: 'curve', head: 'f(x) = (2x + 1)/(x − 3)', fns: [{ fn: function (t) { var x = t * 12 - 3; if (Math.abs(x - 3) < .25) return NaN; return (2 * x + 1) / (x - 3) / 8; }, c: 'acc', w: 3.5 }], ymax: 1.2, readout: function (u) { return u < .5 ? 'AV: x = 3' : 'AH: y = 2'; }, d: 12, cap: 'Se dispara junto a x = 3 y se acerca a y = 2 en los extremos.', say: 'El denominador se anula en tres: asíntota vertical. Y lejos, la función se acerca a dos: asíntota horizontal.' },
  { t: 'steps', head: 'Continuidad a trozos', items: ['f(x) = x² + a si x < 2; 3x − 1 si x ≥ 2', 'Límite por la izquierda: 4 + a', 'Por la derecha y f(2): 5', '4 + a = 5 → a = 1'], d: 16, try: 2, tryq: '¿Qué tiene que pasar en x = 2 para que sea continua?' },
  { t: 'formula', label: 'Coste medio', f: 'lím (2x + 100)/x = 2  (x → ∞)', note: 'Al fabricar mucho, el coste fijo se reparte y el coste medio tiende a 2 €.', d: 10 },
  { t: 'end', items: ['AV: se anula el denominador', 'AH: límite en el infinito', 'Continua: laterales = valor'], d: 7 } ],
  stops: [{ after: 2, q: 'lím (3x² + 1)/(x² − 5) cuando x → ∞ es…', o: ['3', '0', '∞', '−1/5'], a: 0, why: 'Mismo grado: cociente de coeficientes principales.' }] },

/* ---------- 5 · Derivadas ---------- */
{ id: 'mc-t5-beneficio', tema: 'Análisis', title: 'Derivadas: el beneficio máximo', link: 'tema-05.html#fondo', scenes: [
  { t: 'title', kick: 'TEMA 5', text: 'Derivadas', sub: 'Cuánto cambia y dónde es máximo', d: 6 },
  { t: 'curve', head: 'Churrería en La Manga: B = −2x² + 120x − 1000', fns: [{ fn: function (t) { var x = t * 60; return (-2 * x * x + 120 * x - 1000) / 900; }, c: 'acc', w: 3.5 }], ymax: 1, readout: function (u) { var x = Math.min(60, u * 60); return 'x = ' + nf(x, 0) + ' → B = ' + nf(-2 * x * x + 120 * x - 1000, 0) + ' €'; }, d: 13, cap: 'La cima está donde la pendiente es cero.', say: 'El beneficio sube, llega a una cima y baja. En la cima la derivada vale cero.' },
  { t: 'steps', head: 'Optimizar', items: ['B′(x) = −4x + 120', 'B′ = 0 → x = 30', 'B(30) = 800 €', 'B′(20) = 40: aún conviene vender más'], d: 16, try: 1, tryq: 'Iguala la derivada a cero.' },
  { t: 'formula', label: 'Recta tangente', f: 'y − f(a) = f′(a)(x − a)', note: 'Para x² − 3x en a = 2: y = x − 4.', d: 10 },
  { t: 'end', items: ['f′ > 0 crece, f′ < 0 decrece', 'Extremo: f′ = 0 y cambio de signo', 'Interpreta las unidades'], d: 7 } ],
  stops: [{ after: 2, q: 'Si B′(50) < 0, vender una unidad más…', o: ['Reduce el beneficio', 'Lo aumenta', 'No lo cambia', 'No se sabe'], a: 0, why: 'Derivada negativa: la función decrece.' }] },

/* ---------- 6 · Integrales ---------- */
{ id: 'mc-t6-areas', tema: 'Análisis', title: 'Integrales: áreas con Barrow', link: 'tema-06.html#fondo', scenes: [
  { t: 'title', kick: 'TEMA 6', text: 'Integrales y áreas', sub: 'Deshacer la derivada', d: 6 },
  { t: 'formula', label: 'Primitivas básicas', f: '∫ xⁿ dx = xⁿ⁺¹/(n + 1) + C', f2: '∫ 1/x dx = ln|x| + C   ∫ eᵏˣ dx = eᵏˣ/k + C', d: 11 },
  { t: 'curve', head: 'Área entre y = x² y y = x + 2', fns: [{ fn: function (t) { var x = t * 4 - 2; return x * x / 4.5; }, c: 'acc', w: 3.5 }, { fn: function (t) { var x = t * 4 - 2; return (x + 2) / 4.5; }, c: 'c6', w: 3, delay: .3 }], ymax: 1, d: 12, cap: 'Se cortan en x = −1 y x = 2. La recta va por arriba.' },
  { t: 'steps', head: 'Calcular el área', items: ['Cortes: x² = x + 2 → x = −1, 2', '∫ (x + 2 − x²) dx de −1 a 2', '[x²/2 + 2x − x³/3] = 10/3 − (−7/6)', 'Área = 9/2'], d: 17, try: 1, tryq: '¿Qué función va arriba?' },
  { t: 'text', head: 'Cuidado', body: 'Si la función es negativa en un trozo, la integral sale negativa: para el área, toma valor absoluto en cada trozo.', d: 9 },
  { t: 'end', items: ['Busca los cortes', 'Arriba menos abajo', 'Barrow: F(b) − F(a)'], d: 7 } ],
  stops: [{ after: 2, q: '∫ de 0 a 3 de 2x dx vale…', o: ['9', '6', '3', '18'], a: 0, why: '[x²] de 0 a 3 = 9.' }] },

/* ---------- 7 · Probabilidad ---------- */
{ id: 'mc-t7-tablas', tema: 'Estadística', title: 'Probabilidad: tablas y Bayes', link: 'tema-07.html#fondo', scenes: [
  { t: 'title', kick: 'TEMA 7', text: 'Probabilidad', sub: 'Tablas, árboles y Bayes', d: 6 },
  { t: 'table', head: '200 estudiantes de un instituto', rows: [['Chicas que hacen deporte', '70 de 120'], ['Chicos que hacen deporte', '30 de 80'], ['P(deporte)', '100/200 = 0,5'], ['P(chica | deporte)', '70/100 = 0,7', 'c6']], d: 13, cap: 'En una tabla, la condición te dice en qué fila o columna mirar.' },
  { t: 'steps', head: 'Conservera de Molina de Segura', items: ['Máquinas: 45 %, 35 %, 20 %', 'Defectuosas: 2 %, 3 %, 5 %', 'P(D) = 0,009 + 0,0105 + 0,01 = 0,0295', 'P(M3 | D) = 0,01/0,0295 = 0,339'], d: 18, try: 2, tryq: 'Calcula la probabilidad total de defectuosa.', say: 'Probabilidad total: sumamos las ramas que acaban en defectuosa. Bayes: la rama que nos interesa entre el total.' },
  { t: 'formula', label: 'Bayes', f: 'P(Aₖ | B) = P(Aₖ)·P(B | Aₖ) / P(B)', d: 9 },
  { t: 'end', items: ['Tabla o árbol según el enunciado', 'Total: suma de ramas', 'Bayes: rama / total'], d: 7 } ],
  stops: [{ after: 2, q: 'P(A) = 0,4, P(B) = 0,5, P(A ∩ B) = 0,2. ¿Son independientes?', o: ['Sí', 'No', 'Depende', 'Son incompatibles'], a: 0, why: '0,4 · 0,5 = 0,2.' }] },

/* ---------- 8 · Binomial y normal ---------- */
{ id: 'mc-t8-normal', tema: 'Estadística', title: 'Binomial y normal', link: 'tema-08.html#fondo', scenes: [
  { t: 'title', kick: 'TEMA 8', text: 'Binomial y normal', sub: 'Dos modelos que lo explican casi todo', d: 6 },
  { t: 'stems', head: 'B(8; 0,25): tiros acertados', rows: [{ label: 'P(X = k)', v: [0.100, 0.267, 0.311, 0.208, 0.087, 0.023, 0.004, 0, 0], c: 'acc', max: 0.32, vals: ['0,10', '0,27', '0,31', '0,21', '0,09', '', '', '', ''] }], d: 11, cap: 'La barra más alta está cerca de la media np = 2.' },
  { t: 'curve', head: 'Gasto en ocio: N(120, 30)', fns: [{ fn: function (t) { var z = (t - .5) * 7; return Math.exp(-z * z / 2) * 2.2 - .2; }, c: 'acc', w: 3.5 }], ymax: 2.2, d: 9, cap: 'Campana simétrica alrededor de 120 €.' },
  { t: 'steps', head: 'P(100 < X < 150)', items: ['Tipificar: z = −0,67 y z = 1', 'P(Z < 1) − P(Z < −0,67)', '0,8413 − (1 − 0,7486)', '= 0,5899'], d: 17, try: 1, tryq: 'Tipifica 100 y 150.' },
  { t: 'formula', label: 'Problema inverso', f: 'P(X < k) = 0,95 → k = 120 + 1,645 · 30 = 169,35', d: 10 },
  { t: 'end', items: ['Binomial: éxitos en n pruebas', 'Normal: tipifica y usa la tabla', 'Inverso: busca dentro de la tabla'], d: 7 } ],
  stops: [{ after: 3, q: 'P(Z > 1) si P(Z ≤ 1) = 0,8413…', o: ['0,1587', '0,8413', '0,3413', '−0,8413'], a: 0, why: 'Complementario.' }] },

/* ---------- 9 · Muestreo ---------- */
{ id: 'mc-t9-muestras', tema: 'Estadística', title: 'Muestras y medias muestrales', link: 'tema-09.html#fondo', scenes: [
  { t: 'title', kick: 'TEMA 9', text: 'Muestreo', sub: 'Conocer a muchos preguntando a pocos', d: 6 },
  { t: 'table', head: 'Estratificado: muestra de 50 de 1000', rows: [['1.º ESO: 200', '10'], ['2.º ESO: 180', '9'], ['3.º ESO: 160', '8'], ['4.º ESO: 140', '7'], ['Bachillerato: 320', '16', 'c6']], d: 13, cap: 'Cada curso aporta en proporción a su tamaño.' },
  { t: 'curve', head: 'X frente a X̄ (n = 25)', fns: [{ fn: function (t) { var z = (t - .5) * 7; return Math.exp(-z * z / 2) * .9 - .1; }, c: 'c3', w: 3 }, { fn: function (t) { var z = (t - .5) * 35; return Math.exp(-z * z / 2) * 2.1 - .1; }, c: 'acc', w: 3.5, delay: .3 }], ymax: 2.2, d: 11, cap: 'Las medias de muestras se concentran mucho más: σ/√n.', say: 'Las medias de muestras de veinticinco tienen la misma media, pero cinco veces menos dispersión.' },
  { t: 'steps', head: 'Estaturas N(165, 10), n = 25', items: ['X̄ ~ N(165, 10/√25) = N(165, 2)', 'P(X̄ > 168) = P(Z > 1,5)', '= 1 − 0,9332 = 0,0668'], d: 15, try: 1, tryq: '¿Cuál es la desviación de la media muestral?' },
  { t: 'end', items: ['Muestra representativa y al azar', 'X̄ ~ N(μ, σ/√n)', 'p̂ ~ N(p, √(p(1 − p)/n))'], d: 7 } ],
  stops: [{ after: 2, q: 'σ = 12 y n = 36. La desviación de X̄ es…', o: ['2', '12', '1/3', '6'], a: 0, why: '12/√36 = 2.' }] },

/* ---------- 10 · Intervalos ---------- */
{ id: 'mc-t10-intervalo', tema: 'Estadística', title: 'Intervalos de confianza', link: 'tema-10.html#fondo', scenes: [
  { t: 'title', kick: 'TEMA 10', text: 'Intervalos de confianza', sub: 'Estimar con un margen de error', d: 6 },
  { t: 'formula', label: 'Para la media', f: 'x̄ ± z · σ/√n', note: '90 % → 1,645 · 95 % → 1,96 · 99 % → 2,575', d: 11 },
  { t: 'steps', head: 'σ = 15, n = 36, x̄ = 100, 95 %', items: ['σ/√n = 15/6 = 2,5', 'E = 1,96 · 2,5 = 4,9', 'Intervalo: (95,1; 104,9)'], d: 15, try: 1, tryq: 'Calcula el error máximo.', say: 'El error es uno con noventa y seis por dos y medio: cuatro con nueve. El intervalo va de noventa y cinco con uno a ciento cuatro con nueve.' },
  { t: 'steps', head: '¿Cuántos encuestar?', items: ['σ = 8, E < 2, 99 %', 'n ≥ (2,575 · 8 / 2)² = 106,09', 'Redondea hacia arriba: n = 107'], d: 14 },
  { t: 'text', head: 'Cuidado', body: 'Más confianza ensancha el intervalo. Para estrecharlo sin perder confianza, hace falta una muestra mayor.', d: 9 },
  { t: 'end', items: ['Centro x̄, radio E', 'E = z·σ/√n', 'Tamaño: siempre hacia arriba'], d: 7 } ],
  stops: [{ after: 2, q: 'El intervalo es (48, 56). ¿Cuánto vale x̄?', o: ['52', '48', '56', '4'], a: 0, why: 'Es el punto medio.' }] }
];
})();
