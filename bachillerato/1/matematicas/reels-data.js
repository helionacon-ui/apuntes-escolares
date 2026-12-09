/* Reels de Matemáticas I. Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
window.REELS = [
R('m1-t1-reales', 1, 'Números reales', 'Logaritmos sin miedo', [
  { t: 'title', kick: 'TEMA 1', text: 'Números reales', sub: 'Intervalos, radicales, logaritmos', d: 6, say: 'Tema uno. Números reales, radicales y logaritmos.' },
  { t: 'formula', label: 'Logaritmo', f: 'logₐ x = y  ⇔  aʸ = x', note: 'log₂ 8 = 3 porque 2³ = 8.', d: 10, try: 1, tryq: '¿Cuánto vale log₃ 81?' },
  { t: 'table', head: 'Propiedades', rows: [['log(x·y)', 'log x + log y'], ['log(x/y)', 'log x − log y'], ['log xⁿ', 'n·log x', 'c4']], d: 11 },
  { t: 'formula', label: 'Racionalizar', f: '1/(√5 − √3) = (√5 + √3)/2', note: 'Multiplica por el conjugado.', d: 10 },
  { t: 'end', items: ['|x − a| < r: intervalo', 'Radicales semejantes', 'log(a + b) no se separa'], d: 7 } ],
  { after: 1, q: 'log₃ 81 =', o: ['4', '27', '3', '9'], a: 0, why: '3⁴ = 81.' }),
R('m1-t2-complejos', 2, 'Complejos', 'El número i', [
  { t: 'title', kick: 'TEMA 2', text: 'Números complejos', sub: 'Cuando la raíz es negativa', d: 6, say: 'Tema dos. Los números complejos.' },
  { t: 'formula', label: 'Unidad imaginaria', f: 'i² = −1', note: 'i, −1, −i, 1: se repiten cada 4.', d: 9 },
  { t: 'formula', label: 'Polar', f: 'a + bi = r_α ;  r = √(a² + b²)', note: 'Ojo al cuadrante del argumento.', d: 11, try: 1, tryq: '¿Módulo de 3 + 4i?' },
  { t: 'text', head: 'Producto', body: 'En polar se multiplican los módulos y se suman los argumentos. Multiplicar por i es girar 90°.', d: 10 },
  { t: 'end', items: ['Divide con el conjugado', 'Potencias: De Moivre', 'n raíces n-ésimas'], d: 7 } ],
  { after: 2, q: 'El módulo de 3 + 4i es…', o: ['5', '7', '25', '1'], a: 0, why: '√(9 + 16) = 5.' }),
R('m1-t3-ecuaciones', 3, 'Ecuaciones', 'Resolver y comprobar', [
  { t: 'title', kick: 'TEMA 3', text: 'Ecuaciones', sub: 'E inecuaciones y sistemas', d: 6, say: 'Tema tres. Ecuaciones, inecuaciones y sistemas.' },
  { t: 'table', head: 'Estrategias', rows: [['Irracional', 'aísla y eleva'], ['Exponencial', 'misma base o logs'], ['Logarítmica', 'agrupa y quita logs', 'c4']], d: 11 },
  { t: 'text', head: 'Comprueba', body: '√(x + 7) = x + 1 da x = 2 y x = −3, pero −3 no cumple la ecuación original.', d: 11, try: 1, tryq: '¿Por qué falla x = −3?' },
  { t: 'text', head: 'Inecuaciones', body: 'Raíces en la recta y tabla de signos. Si multiplicas por un negativo, cambia el sentido.', d: 10 },
  { t: 'end', items: ['Comprueba siempre', 'Tabla de signos', 'Gauss: escalonar'], d: 7 } ],
  { after: 2, q: 'x² − 9 < 0 se cumple en…', o: ['(−3, 3)', '(3, ∞)', '[−3, 3]', 'ningún x'], a: 0, why: 'Entre las raíces la parábola es negativa.' }),
R('m1-t4-triangulos', 4, 'Trigonometría', 'Seno y coseno', [
  { t: 'title', kick: 'TEMA 4', text: 'Triángulos', sub: 'Teoremas del seno y del coseno', d: 6, say: 'Tema cuatro. Resolver cualquier triángulo.' },
  { t: 'formula', label: 'Seno', f: 'a/sen α = b/sen β = c/sen γ', note: 'Con dos ángulos y un lado.', d: 10 },
  { t: 'formula', label: 'Coseno', f: 'a² = b² + c² − 2bc·cos α', note: 'Con dos lados y el ángulo que forman.', d: 10, try: 1, tryq: 'b = 8, c = 5, α = 60°: ¿a?' },
  { t: 'formula', label: 'Área', f: 'S = ½·b·c·sen α', note: 'No hace falta la altura.', d: 9 },
  { t: 'end', items: ['Mira qué datos tienes', 'Calculadora en grados', 'Caso ambiguo del seno'], d: 7 } ],
  { after: 2, q: 'b = 8, c = 5, α = 60°. Entonces a =', o: ['7', '√89', '13', '3'], a: 0, why: '64 + 25 − 40 = 49.' }),
R('m1-t5-formulas', 5, 'Fórmulas trigonométricas', 'Ecuaciones con senos', [
  { t: 'title', kick: 'TEMA 5', text: 'Fórmulas', sub: 'Y ecuaciones trigonométricas', d: 6, say: 'Tema cinco. Fórmulas y ecuaciones trigonométricas.' },
  { t: 'formula', label: 'Ángulo doble', f: 'sen 2a = 2·sen a·cos a', note: 'cos 2a = cos² a − sen² a.', d: 10 },
  { t: 'text', head: 'Dos soluciones', body: 'sen x = ½ en 30° y en 150°, y en todos los que se obtienen sumando vueltas.', d: 10, try: 1, tryq: '¿Otra solución de cos x = ½ además de 60°?' },
  { t: 'text', head: 'Factoriza', body: 'En sen 2x = cos x, saca factor común cos x. No dividas: perderías soluciones.', d: 10 },
  { t: 'end', items: ['Todo al mismo ángulo', 'Factoriza', '+ 360°·k'], d: 7 } ],
  { after: 2, q: 'cos x = ½ en [0°, 360°):', o: ['60° y 300°', '60° y 120°', 'solo 60°', '30° y 330°'], a: 0, why: '±60°.' }),
R('m1-t6-vectores', 6, 'Vectores', 'El producto escalar', [
  { t: 'title', kick: 'TEMA 6', text: 'Vectores', sub: 'En el plano', d: 6, say: 'Tema seis. Vectores y producto escalar.' },
  { t: 'formula', label: 'Vector AB', f: 'AB = B − A', note: 'Módulo: √(u₁² + u₂²).', d: 9 },
  { t: 'formula', label: 'Producto escalar', f: 'u·v = u₁v₁ + u₂v₂ = |u||v|cos α', note: 'Si vale 0, son perpendiculares.', d: 11, try: 1, tryq: '¿(2, 1)·(−1, 2)?' },
  { t: 'text', head: 'Truco', body: 'Un perpendicular a (a, b) es (−b, a).', d: 8 },
  { t: 'end', items: ['B − A, no A − B', 'u·v es un número', 'Ángulo con el coseno'], d: 7 } ],
  { after: 2, q: '(2, 1)·(−1, 2) =', o: ['0', '4', '−4', '(−2, 2)'], a: 0, why: '−2 + 2 = 0: perpendiculares.' }),
R('m1-t7-rectas', 7, 'Rectas', 'Ecuaciones de la recta', [
  { t: 'title', kick: 'TEMA 7', text: 'Rectas', sub: 'Geometría analítica', d: 6, say: 'Tema siete. Ecuaciones de la recta, posiciones y distancias.' },
  { t: 'table', head: 'Formas', rows: [['Continua', '(x − a₁)/v₁ = (y − a₂)/v₂'], ['General', 'Ax + By + C = 0'], ['Explícita', 'y = mx + n', 'c4']], d: 11 },
  { t: 'formula', label: 'Distancia punto-recta', f: 'd = |Ax₀ + By₀ + C| / √(A² + B²)', note: 'La recta, en forma general.', d: 11, try: 1, tryq: 'Distancia del origen a 3x + 4y − 10 = 0' },
  { t: 'text', head: 'Perpendiculares', body: 'Las pendientes cumplen m·m′ = −1.', d: 8 },
  { t: 'end', items: ['Normal (A, B)', 'Director (−B, A)', 'Valor absoluto en d'], d: 7 } ],
  { after: 2, q: 'Distancia de (0, 0) a 3x + 4y − 10 = 0:', o: ['2', '10', '5', '10/7'], a: 0, why: '10/5 = 2.' }),
R('m1-t8-conicas', 8, 'Cónicas', 'Elipse, hipérbola, parábola', [
  { t: 'title', kick: 'TEMA 8', text: 'Cónicas', sub: 'Lugares geométricos', d: 6, say: 'Tema ocho. Las cónicas como lugares geométricos.' },
  { t: 'table', head: 'Definiciones', rows: [['Elipse', 'PF + PF′ = 2a'], ['Hipérbola', '|PF − PF′| = 2a'], ['Parábola', 'PF = d(P, directriz)', 'c4']], d: 12 },
  { t: 'formula', label: 'Elipse', f: 'x²/a² + y²/b² = 1 ;  a² = b² + c²', note: 'e = c/a < 1.', d: 10, try: 1, tryq: 'a = 5, b = 3: ¿c?' },
  { t: 'text', head: 'Hipérbola', body: 'c² = a² + b² y asíntotas y = ±(b/a)·x.', d: 9 },
  { t: 'end', items: ['Completa cuadrados', 'Suma → elipse, resta → hipérbola', 'e = c/a'], d: 7 } ],
  { after: 2, q: 'Elipse con a = 5, b = 3: c =', o: ['4', '√34', '2', '8'], a: 0, why: '√(25 − 9) = 4.' }),
R('m1-t9-funciones', 9, 'Funciones', 'Familias y transformaciones', [
  { t: 'title', kick: 'TEMA 9', text: 'Funciones', sub: 'Elementales', d: 6, say: 'Tema nueve. Funciones elementales y transformaciones.' },
  { t: 'table', head: 'Dominio', rows: [['1/g(x)', 'g ≠ 0'], ['√g(x)', 'g ≥ 0'], ['ln g(x)', 'g > 0', 'c4']], d: 11 },
  { t: 'text', head: 'Trasladar', body: 'f(x − 2) + 1: dos a la derecha y uno arriba.', d: 9, try: 1, tryq: '¿Hacia dónde va f(x + 3)?' },
  { t: 'formula', label: 'Inversa', f: 'y = 2x + 3  →  f⁻¹(x) = (x − 3)/2', note: 'Despeja x e intercambia.', d: 10 },
  { t: 'end', items: ['Dominio primero', 'Dentro: al revés', 'g∘f: primero f'], d: 7 } ],
  { after: 2, q: 'f(x + 3) desplaza la gráfica…', o: ['3 a la izquierda', '3 a la derecha', '3 arriba', '3 abajo'], a: 0, why: 'x + 3 = x − (−3).' }),
R('m1-t10-limites', 10, 'Límites', 'Indeterminaciones', [
  { t: 'title', kick: 'TEMA 10', text: 'Límites', sub: 'Y continuidad', d: 6, say: 'Tema diez. Límites, asíntotas y continuidad.' },
  { t: 'text', head: '0/0', body: '(x² − 4)/(x − 2): factoriza, simplifica y sustituye. Sale 4.', d: 10 },
  { t: 'text', head: '∞/∞', body: 'Compara grados. Mismo grado: cociente de los coeficientes principales.', d: 10, try: 1, tryq: '¿lím (3x² + 1)/(2x²) en el infinito?' },
  { t: 'text', head: 'Continuidad', body: 'Continua si el límite existe y coincide con f(a).', d: 9 },
  { t: 'end', items: ['Sustituye primero', 'Laterales con k/0', 'Bolzano para raíces'], d: 7 } ],
  { after: 2, q: 'lím (3x² + 1)/(2x²) cuando x → ∞:', o: ['3/2', '∞', '0', '1'], a: 0, why: 'Mismo grado.' }),
R('m1-t11-derivadas', 11, 'Derivadas', 'Pendiente y cambio', [
  { t: 'title', kick: 'TEMA 11', text: 'Derivadas', sub: 'Tasa de variación instantánea', d: 6, say: 'Tema once. La derivada y sus aplicaciones.' },
  { t: 'formula', label: 'Tangente', f: 'y − f(a) = f′(a)·(x − a)', note: 'f′(a) es la pendiente.', d: 10 },
  { t: 'table', head: 'Reglas', rows: [['xⁿ', 'n·xⁿ⁻¹'], ['u·v', 'u′v + uv′'], ['f(g(x))', 'f′(g)·g′', 'c4']], d: 11, try: 1, tryq: '¿Derivada de e^(x²)?' },
  { t: 'text', head: 'Extremos', body: 'f′ = 0 y cambio de signo: de + a − máximo, de − a + mínimo.', d: 9 },
  { t: 'end', items: ['Cadena: de fuera a dentro', 'Tabla de signos de f′', 'Da el punto completo'], d: 7 } ],
  { after: 2, q: 'La derivada de e^(x²) es…', o: ['2x·e^(x²)', 'e^(x²)', 'x²·e^(x²)', '2e^x'], a: 0, why: 'Regla de la cadena.' }),
R('m1-t12-regresion', 12, 'Estadística', 'Correlación y regresión', [
  { t: 'title', kick: 'TEMA 12', text: 'Bidimensional', sub: 'Dos variables a la vez', d: 6, say: 'Tema doce. Estadística bidimensional.' },
  { t: 'formula', label: 'Correlación', f: 'r = sxy / (sx·sy)', note: 'Entre −1 y 1.', d: 10 },
  { t: 'formula', label: 'Regresión', f: 'y − ȳ = (sxy/sx²)(x − x̄)', note: 'Pasa por (x̄, ȳ).', d: 11, try: 1, tryq: 'Si r = −0,9, ¿cómo es la relación?' },
  { t: 'text', head: 'Ojo', body: 'Correlación no es causalidad, y extrapolar es arriesgado.', d: 9 },
  { t: 'end', items: ['Tabla x, y, x², y², xy', '|r| ≤ 1', 'Predice dentro del rango'], d: 7 } ],
  { after: 2, q: 'r = −0,9 indica una relación…', o: ['negativa y fuerte', 'positiva y fuerte', 'débil', 'nula'], a: 0, why: 'Cerca de −1.' })
];
})();
