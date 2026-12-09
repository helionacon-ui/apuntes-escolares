/* Reels de Matemáticas II (2º Bachillerato). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
var PI = Math.PI;
function nf(v, d) { return v.toFixed(d).replace('.', ',').replace('-', '−'); }
window.REELS = [
/* ---------- 1 · Matrices ---------- */
{ id: 'm2-t1-producto', tema: 'Álgebra', title: 'Producto de matrices: fila por columna', link: 'tema-01.html#fondo', scenes: [
  { t: 'title', kick: 'TEMA 1', text: 'Multiplicar matrices', sub: 'Fila por columna, sin miedo', d: 6, say: 'Tema uno. Vamos a multiplicar matrices. Solo hay una regla: fila por columna.' },
  { t: 'formula', label: '¿Cuándo se puede?', f: '(m × n) · (n × p) = (m × p)', note: 'Las columnas de la primera tienen que coincidir con las filas de la segunda.', d: 9, cap: 'Escribe las dimensiones una al lado de otra: los números de en medio deben ser iguales y los de fuera dan el resultado.' },
  { t: 'matmul', head: 'A · B con A = (2 1; 1 3), B = (1 0; 2 1)', A: [['2', '1'], ['1', '3']], B: [['1', '0'], ['2', '1']], C: [['4', '1'], ['7', '3']], calc: [['2·1 + 1·2 = 4', '2·0 + 1·1 = 1'], ['1·1 + 3·2 = 7', '1·0 + 3·1 = 3']], d: 20, cap: 'Cada casilla del resultado es una fila de A «pegada» a una columna de B: multiplica pareja a pareja y suma.', say: 'Mira las flechas. La fila de A recorre la columna de B: multiplicamos pareja a pareja y sumamos. Dos por uno más uno por dos, cuatro. Y así con cada casilla.' },
  { t: 'matmul', head: 'Ahora B · A', A: [['1', '0'], ['2', '1']], B: [['2', '1'], ['1', '3']], C: [['2', '1'], ['5', '5']], calc: [['1·2 + 0·1 = 2', '1·1 + 0·3 = 1'], ['2·2 + 1·1 = 5', '2·1 + 1·3 = 5']], d: 18, cap: 'Mismas matrices, otro orden… y otro resultado.' },
  { t: 'text', head: 'Cuidado', body: 'AB ≠ BA en general. Por eso (A + B)² = A² + AB + BA + B², y no A² + 2AB + B².', d: 10, cap: 'Esta es la trampa favorita de la PAU.' },
  { t: 'table', head: 'Heladería de Cabo de Palos', rows: [['Precios (1,50 2,50 3,50)', 'matriz fila'], ['Ventas sábado y domingo', 'matriz 3 × 2'], ['Precios · Ventas', '227,50 € y 347,50 €', 'c6']], d: 11, cap: 'Un producto de matrices es una forma ordenada de hacer muchas multiplicaciones y sumas a la vez.' },
  { t: 'steps', head: 'Si A² = O, ¿cuánto vale (A + I)ⁿ?', items: ['(A + I)² = A² + 2A + I  (A e I sí conmutan)', 'Como A² = O: (A + I)² = 2A + I', '(A + I)³ = (2A + I)(A + I) = 3A + I', 'Patrón: (A + I)ⁿ = nA + I'], d: 18, try: 2, tryq: 'Calcula (A + I)³ multiplicando (2A + I) por (A + I).', cap: 'Calcula dos o tres potencias, busca el patrón y escríbelo con n.' },
  { t: 'end', items: ['Fila por columna', 'AB ≠ BA en general', 'Potencias: busca el patrón'], d: 7 } ],
  stops: [{ after: 3, q: 'Si A es 2 × 3 y B es 3 × 4, ¿qué dimensión tiene AB?', o: ['2 × 4', '3 × 3', '4 × 2', 'No se puede'], a: 0, why: 'Los de en medio (3 y 3) coinciden y los de fuera dan 2 × 4.' }] },

/* ---------- 2 · Determinantes ---------- */
{ id: 'm2-t2-sarrus', tema: 'Álgebra', title: 'Determinantes: regla de Sarrus e inversa', link: 'tema-02.html#fondo', scenes: [
  { t: 'title', kick: 'TEMA 2', text: 'Determinantes', sub: 'Un número que lo dice casi todo', d: 6, say: 'Tema dos. El determinante es un solo número que te dice si una matriz tiene inversa.' },
  { t: 'formula', label: 'Orden 2', f: '| a  b ; c  d | = ad − bc', note: 'Diagonal principal menos diagonal secundaria.', d: 8 },
  { t: 'sarrus', head: 'Sarrus para 3 × 3', M: [['1', '2', '0'], ['3', '−1', '2'], ['1', '0', '4']], terms: ['1·(−1)·4 = −4', '2·2·1 = 4', '0·3·0 = 0', '0·(−1)·1 = 0', '1·2·0 = 0', '2·3·4 = 24'], res: '|A| = 0 − 24 = −24', d: 24, cap: 'Tres diagonales hacia la derecha suman; tres hacia la izquierda restan.', say: 'Regla de Sarrus. Las tres diagonales hacia la derecha suman: menos cuatro, cuatro y cero. Las tres hacia la izquierda restan: cero, cero y veinticuatro. El determinante es menos veinticuatro.' },
  { t: 'table', head: 'Propiedades que ahorran cuentas', rows: [['Dos filas iguales o proporcionales', '|A| = 0', 'bad'], ['Cambiar dos filas', 'cambia el signo'], ['Multiplicar una fila por k', '|A| se multiplica por k'], ['|AB|', '|A|·|B|'], ['|kA| (orden n)', 'kⁿ·|A|', 'c4']], d: 13 },
  { t: 'formula', label: 'Matriz inversa', f: 'A⁻¹ = (1/|A|) · (Adj A)ᵗ', note: 'Solo existe si |A| ≠ 0. Comprueba siempre A·A⁻¹ = I.', d: 10, cap: 'Adjunta: cada elemento cambiado por su adjunto, con el signo del tablero de ajedrez + − +.' },
  { t: 'steps', head: 'Rango por menores', items: ['Busca un menor de orden 2 distinto de 0 → rango ≥ 2', 'Orla ese menor con las filas y columnas que faltan', 'Si algún orlado de orden 3 es ≠ 0 → rango 3', 'Si todos son 0 → rango 2'], d: 15, try: 1, tryq: 'Si encuentras un menor 2 × 2 no nulo, ¿cuál es el siguiente paso?', cap: 'Con parámetro: el determinante te dice para qué valores el rango baja.' },
  { t: 'end', items: ['Sarrus: 3 suman, 3 restan', '|A| ≠ 0 ⇔ existe A⁻¹', 'Rango: el mayor menor no nulo'], d: 7 } ],
  stops: [{ after: 3, q: 'Si A es 3 × 3 y |A| = 2, ¿cuánto vale |3A|?', o: ['54', '6', '18', '8'], a: 0, why: '|kA| = kⁿ|A| = 3³ · 2 = 54.' }] },

/* ---------- 3 · Sistemas ---------- */
{ id: 'm2-t3-gauss', tema: 'Álgebra', title: 'Sistemas: Gauss y Rouché-Frobenius', link: 'tema-03.html#fondo', scenes: [
  { t: 'title', kick: 'TEMA 3', text: 'Sistemas de ecuaciones', sub: 'Gauss para resolver, rangos para discutir', d: 6 },
  { t: 'gauss', head: 'x + y + z = 6 · 2x − y + z = 3 · x + 2y − z = 2', bar: 3, states: [
    { M: [['1', '1', '1', '6'], ['2', '−1', '1', '3'], ['1', '2', '−1', '2']] },
    { M: [['1', '1', '1', '6'], ['0', '−3', '−1', '−9'], ['1', '2', '−1', '2']], op: 'F2 → F2 − 2F1', from: 0, to: 1 },
    { M: [['1', '1', '1', '6'], ['0', '−3', '−1', '−9'], ['0', '1', '−2', '−4']], op: 'F3 → F3 − F1', from: 0, to: 2 },
    { M: [['1', '1', '1', '6'], ['0', '−3', '−1', '−9'], ['0', '0', '−7', '−21']], op: 'F3 → 3F3 + F2', from: 1, to: 2 } ], end: 'z = 3 → y = 2 → x = 1', d: 26, cap: 'Haz ceros debajo de la diagonal y despeja de abajo arriba.', say: 'Método de Gauss. Restamos a la segunda fila el doble de la primera; a la tercera, la primera; y luego combinamos la segunda y la tercera. Queda una escalera: z vale tres, y vale dos y x vale uno.' },
  { t: 'table', head: 'Teorema de Rouché-Frobenius', rows: [['rg A = rg A* = n.º de incógnitas', 'SCD: una solución', 'c6'], ['rg A = rg A* < n.º de incógnitas', 'SCI: infinitas', 'c4'], ['rg A ≠ rg A*', 'SI: ninguna', 'bad']], d: 14, cap: 'A es la matriz de coeficientes; A*, la ampliada con los términos independientes.' },
  { t: 'steps', head: 'Discutir con parámetro k', items: ['Calcula |A| y factoriza: −(k − 1)²(k + 2)', 'k ≠ 1 y k ≠ −2 → |A| ≠ 0 → SCD', 'k = 1: las tres ecuaciones son iguales → SCI', 'k = −2: un menor de A* vale −9 ≠ 0 → SI'], d: 20, try: 1, tryq: 'Si |A| ≠ 0, ¿qué rangos tienen A y A*?', cap: 'Primero el determinante; después, estudia aparte cada valor que lo anula.' },
  { t: 'text', head: 'Cuidado', body: 'Si |A| = 0, no digas «incompatible» sin más: tienes que comparar el rango de A con el de A*.', d: 9 },
  { t: 'end', items: ['Gauss: escalera y despejar', 'Rouché: compara rangos', 'Parámetro: anula |A| y estudia casos'], d: 7 } ],
  stops: [{ after: 2, q: 'Sistema de 3 incógnitas con rg A = rg A* = 2. Es…', o: ['Compatible indeterminado', 'Compatible determinado', 'Incompatible', 'No se puede saber'], a: 0, why: 'Rangos iguales pero menores que 3: infinitas soluciones con 1 parámetro.' }] },

/* ---------- 4 · Vectores ---------- */
{ id: 'm2-t4-vectorial', tema: 'Geometría', title: 'Producto escalar, vectorial y mixto', link: 'tema-04.html#fondo', scenes: [
  { t: 'title', kick: 'TEMA 4', text: 'Vectores en el espacio', sub: 'Tres productos, tres preguntas', d: 6 },
  { t: 'formula', label: 'Producto escalar → ángulos', f: 'u · v = |u||v| cos α', note: 'Si u · v = 0, los vectores son perpendiculares.', f2: 'u · v = u₁v₁ + u₂v₂ + u₃v₃', d: 11 },
  { t: 'formula', label: 'Producto vectorial → áreas', f: '|u × v| = área del paralelogramo', note: 'u × v es perpendicular a u y a v. Se calcula con un determinante con i, j, k en la primera fila.', f2: 'Triángulo: área = |u × v| / 2', d: 13 },
  { t: 'formula', label: 'Producto mixto → volúmenes', f: '[u, v, w] = det(u, v, w)', note: 'Su valor absoluto es el volumen del paralelepípedo. Si vale 0, los tres vectores son coplanarios.', f2: 'Tetraedro: V = |[u, v, w]| / 6', d: 13 },
  { t: 'steps', head: 'Área de un triángulo ABC', items: ['Vectores AB y AC', 'AB × AC con el determinante de i, j, k', 'Módulo del resultado', 'Área = módulo / 2  → en el ejemplo, 7/2 u²'], d: 16, try: 3, tryq: '¿Qué haces con el módulo del producto vectorial para obtener el área del triángulo?' },
  { t: 'table', head: '¿Qué producto uso?', rows: [['Ángulo o perpendicularidad', 'escalar'], ['Área o vector normal', 'vectorial', 'c4'], ['Volumen o coplanarios', 'mixto', 'c6']], d: 10 },
  { t: 'end', items: ['Escalar: número, ángulos', 'Vectorial: vector, áreas', 'Mixto: número, volúmenes'], d: 7 } ],
  stops: [{ after: 3, q: 'Si [u, v, w] = 0, los vectores…', o: ['Son coplanarios', 'Son perpendiculares', 'Forman base', 'Son unitarios'], a: 0, why: 'El paralelepípedo es «plano»: volumen 0.' }] },

/* ---------- 5 · Rectas y planos ---------- */
{ id: 'm2-t5-posiciones', tema: 'Geometría', title: 'Posiciones relativas de rectas y planos', link: 'tema-05.html#fondo', scenes: [
  { t: 'title', kick: 'TEMA 5', text: 'Rectas y planos', sub: 'Ecuaciones y posiciones relativas', d: 6 },
  { t: 'table', head: 'Ecuaciones de la recta', rows: [['Vectorial', '(x,y,z) = P + λv'], ['Paramétricas', 'x = p₁ + λv₁ …'], ['Continua', '(x − p₁)/v₁ = …'], ['Implícitas', 'dos planos', 'c4']], d: 12 },
  { t: 'formula', label: 'Plano', f: 'Ax + By + Cz + D = 0', note: '(A, B, C) es el vector normal: perpendicular al plano.', d: 9 },
  { t: 'steps', head: 'Dos rectas: el método rápido', items: ['Toma P y u de r; Q y v de s', '¿u y v proporcionales? Paralelas o coincidentes', 'Si no: calcula det(u, v, PQ)', '= 0 → se cortan · ≠ 0 → se cruzan'], d: 17, try: 3, tryq: 'Si el determinante de u, v y PQ no es cero, ¿cómo son las rectas?', cap: 'Con el ejemplo del tema el determinante vale −12: se cruzan.' },
  { t: 'table', head: 'Recta y plano', rows: [['v · n ≠ 0', 'se cortan en un punto', 'c6'], ['v · n = 0 y P ∉ π', 'paralelos', 'c4'], ['v · n = 0 y P ∈ π', 'recta contenida']], d: 12 },
  { t: 'text', head: 'Cuidado', body: 'Rectas que se cruzan no son paralelas: no tienen puntos comunes pero tampoco la misma dirección.', d: 8 },
  { t: 'end', items: ['Normal del plano: (A, B, C)', 'Rectas: det(u, v, PQ)', 'Recta-plano: v · n'], d: 7 } ],
  stops: [{ after: 3, q: 'r y s tienen direcciones no proporcionales y det(u, v, PQ) = 0. Entonces…', o: ['Se cortan', 'Se cruzan', 'Son paralelas', 'Coinciden'], a: 0, why: 'Están en el mismo plano y no son paralelas: se cortan.' }] },

/* ---------- 6 · Métrica ---------- */
{ id: 'm2-t6-proyeccion', tema: 'Geometría', title: 'Distancias, proyecciones y simétricos', link: 'tema-06.html#fondo', scenes: [
  { t: 'title', kick: 'TEMA 6', text: 'Problemas métricos', sub: 'Distancias, ángulos y simétricos', d: 6 },
  { t: 'formula', label: 'Distancia punto-plano', f: 'd(P, π) = |Ax₀ + By₀ + Cz₀ + D| / √(A² + B² + C²)', fs: 30, note: 'Sustituye el punto en la ecuación del plano y divide entre el módulo de la normal.', d: 12 },
  { t: 'steps', head: 'Proyección y simétrico de P en π', items: ['Recta por P con dirección n (perpendicular a π)', 'Corta la recta con π → M, la proyección', 'M es el punto medio de P y P′', 'P′ = 2M − P'], d: 18, try: 3, tryq: 'Si M es el punto medio de P y P′, ¿cómo despejas P′?' },
  { t: 'formula', label: 'Distancia entre rectas que se cruzan', f: 'd(r, s) = |[PQ, u, v]| / |u × v|', fs: 32, note: 'Volumen del paralelepípedo entre área de la base: la altura.', d: 13 },
  { t: 'table', head: 'Ángulos', rows: [['Dos rectas', 'cos α = |u·v| / (|u||v|)'], ['Dos planos', 'con las normales'], ['Recta y plano', 'sen α = |v·n| / (|v||n|)', 'c4']], d: 12, cap: 'Recta-plano usa seno porque la normal es perpendicular al plano.' },
  { t: 'end', items: ['Punto-plano: fórmula directa', 'Simétrico: P′ = 2M − P', 'Rectas que se cruzan: mixto / vectorial'], d: 7 } ],
  stops: [{ after: 2, q: 'P = (1, 0, 2) y su proyección en un plano es M = (2, 1, 2). ¿Cuál es el simétrico?', o: ['(3, 2, 2)', '(1, 1, 0)', '(1,5; 0,5; 2)', '(0, −1, 2)'], a: 0, why: 'P′ = 2M − P = (4 − 1, 2 − 0, 4 − 2) = (3, 2, 2).' }] },

/* ---------- 7 · Límites ---------- */
{ id: 'm2-t7-lhopital', tema: 'Análisis', title: 'Límites: indeterminaciones y L’Hôpital', link: 'tema-07.html#fondo', scenes: [
  { t: 'title', kick: 'TEMA 7', text: 'Límites y continuidad', sub: 'Indeterminaciones y L’Hôpital', d: 6 },
  { t: 'table', head: 'Indeterminaciones', rows: [['0/0  ·  ∞/∞', 'L’Hôpital o factorizar', 'c4'], ['∞ − ∞', 'operar o conjugado'], ['0 · ∞', 'pasar a cociente'], ['1^∞', 'e^{lím (f − 1)·g}', 'c6']], d: 13 },
  { t: 'formula', label: 'Regla de L’Hôpital', f: 'lím f/g = lím f′/g′', note: 'Solo si es 0/0 o ∞/∞. Se derivan numerador y denominador por separado, no el cociente.', d: 11 },
  { t: 'steps', head: 'lím (1 − cos x) / x²  con x → 0', items: ['Sustituir: 0/0 → L’Hôpital', 'sen x / (2x): otra vez 0/0', 'cos x / 2', 'x → 0: el límite es 1/2'], d: 16, try: 2, tryq: 'Vuelves a tener 0/0. ¿Qué haces?' },
  { t: 'curve', head: 'Bolzano: x³ + x − 1 = 0 en [0, 1]', fns: [{ fn: function (t) { var x = t; return (x * x * x + x - 1); }, c: 'acc', w: 3.5 }], ymax: 1.2, readout: function (u) { return u < .5 ? 'f(0) = −1 < 0' : 'f(1) = 1 > 0 → hay raíz'; }, d: 11, cap: 'Continua, y cambia de signo entre 0 y 1: tiene que cruzar el eje (en x ≈ 0,68).' },
  { t: 'text', head: 'Cuidado', body: 'Para que una función definida a trozos sea continua en el punto de unión, los dos límites laterales tienen que coincidir con el valor de la función.', d: 9 },
  { t: 'end', items: ['Identifica la indeterminación', 'L’Hôpital: deriva arriba y abajo', 'Bolzano: continua + cambio de signo'], d: 7 } ],
  stops: [{ after: 2, q: 'lím (eˣ − 1)/x con x → 0 vale…', o: ['1', '0', 'e', '∞'], a: 0, why: 'Es 0/0. Con L’Hôpital: eˣ/1 → 1.' }] },

/* ---------- 8 · Derivadas ---------- */
{ id: 'm2-t8-optimizacion', tema: 'Análisis', title: 'Derivadas y optimización', link: 'tema-08.html#fondo', scenes: [
  { t: 'title', kick: 'TEMA 8', text: 'Derivadas', sub: 'Pendientes, extremos y optimización', d: 6 },
  { t: 'formula', label: 'Recta tangente en x = a', f: 'y − f(a) = f′(a)(x − a)', note: 'La derivada es la pendiente de la tangente.', d: 9 },
  { t: 'table', head: 'Lo que dice la derivada', rows: [['f′ > 0', 'crece', 'c6'], ['f′ < 0', 'decrece', 'bad'], ['f′ = 0 y f″ < 0', 'máximo', 'c4'], ['f′ = 0 y f″ > 0', 'mínimo', 'c4'], ['f″ cambia de signo', 'punto de inflexión']], d: 13 },
  { t: 'steps', head: 'Huerto junto a una tapia, 60 m de valla', items: ['Lados x (dos) e y (uno): 2x + y = 60', 'Área A = x·y = x(60 − 2x)', 'A′ = 60 − 4x = 0 → x = 15', 'A″ = −4 < 0: máximo. 15 × 30 = 450 m²'], d: 20, try: 2, tryq: 'Deriva A(x) = 60x − 2x² e iguala a cero.', cap: 'Optimizar: función de una variable, derivar, igualar a 0 y comprobar que es máximo.' },
  { t: 'curve', head: 'A(x) = x(60 − 2x)', fns: [{ fn: function (t) { var x = t * 30; return x * (60 - 2 * x) / 450 - .1; }, c: 'acc', w: 3.5 }], ymax: 1, readout: function (u) { var x = Math.min(30, u * 30); return 'x = ' + nf(x, 1) + ' m → A = ' + nf(x * (60 - 2 * x), 0) + ' m²'; }, d: 11, cap: 'La cima de la parábola está en x = 15.' },
  { t: 'end', items: ['Tangente: y − f(a) = f′(a)(x − a)', 'Extremos: f′ = 0 y signo de f″', 'Optimizar: una variable y derivar'], d: 7 } ],
  stops: [{ after: 2, q: 'Si f′(2) = 0 y f″(2) = 3, en x = 2 hay…', o: ['Un mínimo relativo', 'Un máximo relativo', 'Un punto de inflexión', 'Una asíntota'], a: 0, why: 'f″ > 0: la gráfica es cóncava hacia arriba, mínimo.' }] },

/* ---------- 9 · Primitivas ---------- */
{ id: 'm2-t9-partes', tema: 'Análisis', title: 'Integración por partes y racionales', link: 'tema-09.html#fondo', scenes: [
  { t: 'title', kick: 'TEMA 9', text: 'Primitivas', sub: 'Derivar al revés', d: 6 },
  { t: 'formula', label: 'Por partes', f: '∫ u dv = u·v − ∫ v du', note: 'Elige u lo que se simplifica al derivar (orden ALPES: arcos, logaritmos, polinomios, exponenciales, senos).', d: 12 },
  { t: 'steps', head: '∫ x eˣ dx', items: ['u = x → du = dx', 'dv = eˣ dx → v = eˣ', 'x eˣ − ∫ eˣ dx', '= eˣ(x − 1) + C'], d: 15, try: 2, tryq: 'Aplica la fórmula u·v − ∫ v du.' },
  { t: 'steps', head: 'Racional: ∫ (x + 5)/(x² − x − 2) dx', items: ['Raíces del denominador: 2 y −1', '(x + 5)/((x − 2)(x + 1)) = A/(x − 2) + B/(x + 1)', 'x = 2 → A = 7/3 · x = −1 → B = −4/3', '7/3 ln|x − 2| − 4/3 ln|x + 1| + C'], d: 18 },
  { t: 'text', head: 'Cuidado', body: 'No olvides la constante C y comprueba derivando: la derivada de tu resultado tiene que ser el integrando.', d: 8 },
  { t: 'end', items: ['Partes: u = lo que se simplifica', 'Racionales: fracciones simples', 'Comprueba derivando'], d: 7 } ],
  stops: [{ after: 2, q: 'En ∫ x ln x dx, ¿qué eliges como u?', o: ['ln x', 'x', 'x ln x', 'dx'], a: 0, why: 'El logaritmo se simplifica al derivar (1/x) y x es fácil de integrar.' }] },

/* ---------- 10 · Integral definida ---------- */
{ id: 'm2-t10-area', tema: 'Análisis', title: 'Integral definida y áreas', link: 'tema-10.html#fondo', scenes: [
  { t: 'title', kick: 'TEMA 10', text: 'Integral definida', sub: 'De sumar rectángulos al área exacta', d: 6 },
  { t: 'curve', head: 'Rectángulos bajo y = 2x − x²', fns: [{ fn: function (t) { var x = t * 2; return 2 * x - x * x; }, c: 'acc', w: 3.5, samples: 16, sc: 'c4' }], ymax: 1.2, d: 11, cap: 'Cuantos más rectángulos, más se parece su suma al área: eso es la integral.' },
  { t: 'formula', label: 'Regla de Barrow', f: '∫ₐᵇ f(x) dx = F(b) − F(a)', note: 'F es una primitiva de f. Así se calcula la integral sin sumar rectángulos.', d: 11 },
  { t: 'steps', head: 'Área entre y = 2x − x² y el eje X', items: ['Cortes con el eje: x = 0 y x = 2', 'Primitiva: x² − x³/3', 'F(2) − F(0) = 4 − 8/3', 'Área = 4/3 u²'], d: 17, try: 3, tryq: 'Calcula F(2) − F(0) con F(x) = x² − x³/3.' },
  { t: 'text', head: 'Cuidado', body: 'Si la función cambia de signo, parte el intervalo en los cortes con el eje y suma los valores absolutos de cada trozo.', d: 9 },
  { t: 'formula', label: 'Área entre dos curvas', f: 'A = ∫ₐᵇ |f(x) − g(x)| dx', note: 'Los límites son los puntos de corte de las dos curvas.', d: 10 },
  { t: 'end', items: ['Barrow: F(b) − F(a)', 'Cortes con el eje primero', 'Cada trozo en valor absoluto'], d: 7 } ],
  stops: [{ after: 3, q: '∫₀¹ 3x² dx vale…', o: ['1', '3', '1/3', '6'], a: 0, why: 'Primitiva x³: 1³ − 0³ = 1.' }] },

/* ---------- 11 · Probabilidad ---------- */
{ id: 'm2-t11-bayes', tema: 'Probabilidad', title: 'Probabilidad total y Bayes', link: 'tema-11.html#fondo', scenes: [
  { t: 'title', kick: 'TEMA 11', text: 'Probabilidad', sub: 'Del efecto a la causa con Bayes', d: 6 },
  { t: 'formula', label: 'Probabilidad condicionada', f: 'P(A | B) = P(A ∩ B) / P(B)', note: 'Saber que ocurrió B reduce el universo a B.', d: 10 },
  { t: 'table', head: 'Mar Menor: tres zonas', rows: [['Zona A: 50 % · exceso 10 %', '0,05'], ['Zona B: 30 % · exceso 20 %', '0,06'], ['Zona C: 20 % · exceso 40 %', '0,08'], ['Probabilidad total P(N)', '0,19', 'c6']], d: 16, cap: 'Cada rama del árbol: probabilidad de la zona por probabilidad de exceso en esa zona.', say: 'Árbol del Mar Menor. Cada camino se multiplica: cero coma cinco por cero coma uno, cero coma cero cinco. Y así las tres zonas. Sumando los caminos con exceso, la probabilidad total es cero coma diecinueve.' },
  { t: 'formula', label: 'Teorema de Bayes', f: 'P(C | N) = 0,08 / 0,19 ≈ 0,42', note: 'La rama que te interesa entre todas las que acaban en lo observado.', d: 12 },
  { t: 'text', head: 'Cuidado', body: 'P(A | B) y P(B | A) son distintas. Que casi todos los de la zona C tengan exceso no significa que casi todos los excesos sean de C.', d: 10 },
  { t: 'table', head: 'Incompatibles ≠ independientes', rows: [['Incompatibles', 'P(A ∩ B) = 0'], ['Independientes', 'P(A ∩ B) = P(A)·P(B)', 'c6']], d: 10 },
  { t: 'end', items: ['Árbol: multiplica y suma', 'Bayes: rama / total', 'P(A | B) ≠ P(B | A)'], d: 7 } ],
  stops: [{ after: 3, q: 'P(A) = 0,5, P(B) = 0,4, P(A ∩ B) = 0,2. ¿Independientes?', o: ['Sí', 'No', 'Solo si son incompatibles', 'No se puede saber'], a: 0, why: '0,5 · 0,4 = 0,2 = P(A ∩ B).' }] },

/* ---------- 12 · Binomial y normal ---------- */
{ id: 'm2-t12-normal', tema: 'Probabilidad', title: 'Binomial, normal y tipificación', link: 'tema-12.html#fondo', scenes: [
  { t: 'title', kick: 'TEMA 12', text: 'Binomial y normal', sub: 'Contar éxitos y medir campanas', d: 6 },
  { t: 'formula', label: 'Binomial B(n, p)', f: 'P(X = k) = C(n, k) pᵏ (1 − p)ⁿ⁻ᵏ', note: 'μ = np  ·  σ = √(np(1 − p))', d: 11 },
  { t: 'stems', head: 'B(10; 0,3): pasajeros mareados', rows: [{ label: 'P(X = k)', v: [0.028, 0.121, 0.233, 0.267, 0.200, 0.103, 0.037, 0.009, 0.001, 0, 0], c: 'acc', max: 0.3, vals: ['', '0,12', '0,23', '0,27', '0,20', '0,10', '', '', '', '', ''] }], d: 11, cap: 'La barra más alta está en k = 3, la media np.' },
  { t: 'curve', head: 'Normal N(0, 1)', fns: [{ fn: function (t) { var z = (t - .5) * 7; return Math.exp(-z * z / 2) * 2.2 - .2; }, c: 'acc', w: 3.5 }], ymax: 2.2, d: 9, cap: 'Campana simétrica: la tabla da el área a la izquierda de z.' },
  { t: 'steps', head: 'Estaturas N(170, 8): P(X > 180)', items: ['Tipificar: z = (180 − 170)/8 = 1,25', 'P(Z > 1,25) = 1 − P(Z ≤ 1,25)', 'Tabla: P(Z ≤ 1,25) = 0,8944', 'Resultado: 0,1056'], d: 17, try: 1, tryq: '¿Cómo pasas «mayor que» a algo que esté en la tabla?' },
  { t: 'formula', label: 'Binomial ≈ normal', f: 'B(n, p) ≈ N(np, √(np(1 − p)))', note: 'Si np ≥ 5 y n(1 − p) ≥ 5. Corrección por continuidad: P(X ≤ k) ≈ P(X′ ≤ k + 0,5).', fs: 32, d: 13 },
  { t: 'end', items: ['Binomial: n pruebas, prob. p', 'Normal: tipifica y tabla', 'Aproximar: ± 0,5'], d: 7 } ],
  stops: [{ after: 4, q: 'P(Z ≤ −1,25) vale…', o: ['0,1056', '0,8944', '−0,8944', '0,25'], a: 0, why: 'Por simetría: 1 − P(Z ≤ 1,25) = 1 − 0,8944.' }] }
];
})();
