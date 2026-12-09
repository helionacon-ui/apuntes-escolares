/* Reels de Matemáticas Aplicadas a las CC. SS. I. Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
window.REELS = [
R('c1-t1-porcentajes', 1, 'Porcentajes', 'Los porcentajes no se suman', [
  { t: 'title', kick: 'TEMA 1', text: 'Porcentajes', sub: 'Índices de variación', d: 6, say: 'Tema uno. Porcentajes encadenados sin errores.' },
  { t: 'formula', label: 'Índice de variación', f: 'subir r %: × (1 + r/100)', note: 'Bajar r %: × (1 − r/100).', d: 10 },
  { t: 'text', head: 'Encadenados', body: 'Subir un 10 % y bajar un 10 %: 1,1 · 0,9 = 0,99. Pierdes un 1 %.', d: 10, try: 1, tryq: '¿Sube 8 % y luego 5 %: total?' },
  { t: 'text', head: 'Quitar el IVA', body: '363 € con IVA: 363 / 1,21 = 300 €. No restes el 21 %.', d: 9 },
  { t: 'end', items: ['Multiplica índices', 'Divide para deshacer', 'Puntos ≠ porcentaje'], d: 7 } ],
  { after: 2, q: 'Sube un 8 % y luego un 5 %. En total…', o: ['+13,4 %', '+13 %', '+40 %', '+3 %'], a: 0, why: '1,08 · 1,05 = 1,134.' }),
R('c1-t2-financiera', 2, 'Finanzas', 'Interés compuesto y TAE', [
  { t: 'title', kick: 'TEMA 2', text: 'Matemática financiera', sub: 'Intereses, TAE y préstamos', d: 6, say: 'Tema dos. Interés compuesto, TAE y préstamos.' },
  { t: 'formula', label: 'Compuesto', f: 'Cf = C₀·(1 + i)ᵗ', note: '5000 € al 3 % 4 años: 5627,54 €.', d: 10 },
  { t: 'formula', label: 'TAE', f: '(1 + i/n)ⁿ − 1', note: '3 % mensual → 3,04 % TAE.', d: 10, try: 1, tryq: '¿Por qué la TAE es mayor que el 3 %?' },
  { t: 'formula', label: 'Cuota', f: 'a = C·i / (1 − (1 + i)⁻ⁿ)', note: 'i y n en la misma unidad.', d: 10 },
  { t: 'end', items: ['Compara con la TAE', 'Meses con tipo mensual', 'Inflación resta poder de compra'], d: 7 } ],
  { after: 2, q: 'Para comparar dos depósitos miras…', o: ['la TAE', 'el TIN', 'el logo del banco', 'la cuota'], a: 0, why: 'Incluye frecuencia y comisiones.' }),
R('c1-t3-polinomios', 3, 'Polinomios', 'Ruffini y factorización', [
  { t: 'title', kick: 'TEMA 3', text: 'Polinomios', sub: 'Factorizar', d: 6, say: 'Tema tres. Factorizar polinomios con Ruffini.' },
  { t: 'steps', head: 'Orden', items: ['Factor común', 'Identidades notables', 'Segundo grado', 'Ruffini'], d: 10 },
  { t: 'text', head: 'Teorema del resto', body: 'El resto de dividir P(x) entre x − a es P(a). Si es 0, a es raíz.', d: 10, try: 1, tryq: '¿Es 2 raíz de x² − 4?' },
  { t: 'text', head: 'Fracciones', body: 'Solo se tachan factores, nunca sumandos.', d: 8 },
  { t: 'end', items: ['Prueba divisores del término independiente', 'Ceros en los huecos', 'Factoriza antes de simplificar'], d: 7 } ],
  { after: 2, q: 'El resto de x³ − 2x + 5 entre x + 1 es…', o: ['6', '4', '0', '2'], a: 0, why: 'P(−1) = −1 + 2 + 5.' }),
R('c1-t4-sistemas', 4, 'Sistemas', 'Plantear y resolver', [
  { t: 'title', kick: 'TEMA 4', text: 'Ecuaciones y sistemas', sub: 'Del enunciado a la solución', d: 6, say: 'Tema cuatro. Ecuaciones y sistemas.' },
  { t: 'steps', head: 'Plantear', items: ['Nombra las incógnitas', 'Traduce cada frase', 'Resuelve', 'Comprueba'], d: 10 },
  { t: 'table', head: 'Tipos', rows: [['Secantes', 'una solución'], ['Paralelas', 'ninguna'], ['Coincidentes', 'infinitas', 'c4']], d: 10, try: 1, tryq: 'Si Gauss da 0 = 5, ¿qué tipo es?' },
  { t: 'text', head: 'Gauss', body: 'Haz ceros por debajo de la diagonal y despeja de abajo arriba.', d: 9 },
  { t: 'end', items: ['Comprueba en todas', 'Sentido en el contexto', 'Exponenciales: logaritmos'], d: 7 } ],
  { after: 2, q: 'Gauss da la fila 0 = 5. El sistema es…', o: ['incompatible', 'determinado', 'indeterminado', 'homogéneo'], a: 0, why: '0 = 5 es imposible.' }),
R('c1-t5-inecuaciones', 5, 'Inecuaciones', 'Regiones del plano', [
  { t: 'title', kick: 'TEMA 5', text: 'Inecuaciones', sub: 'Y regiones factibles', d: 6, say: 'Tema cinco. Inecuaciones y sistemas de inecuaciones.' },
  { t: 'text', head: 'Ojo', body: 'Al multiplicar o dividir por un negativo, la desigualdad cambia de sentido.', d: 9 },
  { t: 'steps', head: 'Dos incógnitas', items: ['Dibuja la recta', 'Prueba un punto', 'Elige el semiplano', 'Intersecta'], d: 11, try: 1, tryq: '¿Cumple (0, 0) la inecuación x + y ≥ 4?' },
  { t: 'text', head: 'Vértices', body: 'Cortes de las rectas dos a dos que cumplen todas las restricciones.', d: 9 },
  { t: 'end', items: ['(0, 0) como prueba', 'x ≥ 0, y ≥ 0', 'Base de la programación lineal'], d: 7 } ],
  { after: 2, q: '¿Cumple (0, 0) la inecuación x + y ≥ 4?', o: ['No', 'Sí', 'Está en la recta', 'Depende'], a: 0, why: '0 ≥ 4 es falso.' }),
R('c1-t6-funciones', 6, 'Funciones', 'Modelos y tramos', [
  { t: 'title', kick: 'TEMA 6', text: 'Funciones', sub: 'Modelos de la realidad', d: 6, say: 'Tema seis. Funciones elementales e interpolación.' },
  { t: 'table', head: 'Familias', rows: [['Lineal', 'taxi'], ['Cuadrática', 'ingresos'], ['Exponencial', 'población, capital', 'c4']], d: 11 },
  { t: 'text', head: 'A trozos', body: 'Tarifas por tramos: cada tramo con su precio.', d: 9, try: 1, tryq: '¿Qué familia describe crecer un 3 % al año?' },
  { t: 'formula', label: 'Interpolación', f: 'y = y₁ + (y₂ − y₁)/(x₂ − x₁)·(x − x₁)', note: 'Solo entre los datos.', d: 10 },
  { t: 'end', items: ['Dominio con sentido', 'Vértice −b/2a', 'Extrapolar con cuidado'], d: 7 } ],
  { after: 2, q: 'Crecer un 3 % cada año es un modelo…', o: ['exponencial', 'lineal', 'cuadrático', 'constante'], a: 0, why: 'Porcentaje constante.' }),
R('c1-t7-limites', 7, 'Límites', 'Hacia dónde va', [
  { t: 'title', kick: 'TEMA 7', text: 'Límites', sub: 'Tendencias y saltos', d: 6, say: 'Tema siete. Límites y continuidad.' },
  { t: 'text', head: 'En el infinito', body: 'Compara grados: mismo grado, cociente de coeficientes; mayor abajo, 0.', d: 10, try: 1, tryq: '¿Límite de (500 + 2x)/x en el infinito?' },
  { t: 'text', head: '0/0', body: 'Factoriza y simplifica antes de sustituir.', d: 8 },
  { t: 'text', head: 'Saltos', body: 'Si los límites laterales no coinciden, la función salta.', d: 9 },
  { t: 'end', items: ['Sustituye primero', 'Asíntota = tendencia', 'Mira los laterales'], d: 7 } ],
  { after: 1, q: '(500 + 2x)/x cuando x → ∞ tiende a…', o: ['2', '500', '∞', '0'], a: 0, why: 'Mismo grado: 2/1.' }),
R('c1-t8-derivadas', 8, 'Derivadas', 'Beneficio máximo', [
  { t: 'title', kick: 'TEMA 8', text: 'Derivadas', sub: 'Cambio instantáneo', d: 6, say: 'Tema ocho. Derivadas y beneficio máximo.' },
  { t: 'table', head: 'Reglas', rows: [['xⁿ', 'n·xⁿ⁻¹'], ['eˣ', 'eˣ'], ['ln x', '1/x', 'c4']], d: 10 },
  { t: 'text', head: 'Máximo', body: 'B′(x) = 0 y B′ pasa de + a −: ahí está el beneficio máximo.', d: 10, try: 1, tryq: 'B′(x) = −x + 40. ¿Dónde es máximo?' },
  { t: 'text', head: 'Marginal', body: 'C′(x) aproxima lo que cuesta producir una unidad más.', d: 9 },
  { t: 'end', items: ['Deriva término a término', 'Tabla de signos', 'Respuesta con unidades'], d: 7 } ],
  { after: 2, q: 'B′(x) = −x + 40. El máximo está en x =', o: ['40', '0', '−40', '20'], a: 0, why: 'B′ = 0 en 40 y cambia de + a −.' }),
R('c1-t9-descriptiva', 9, 'Estadística', 'Media, mediana, desviación', [
  { t: 'title', kick: 'TEMA 9', text: 'Estadística', sub: 'Una variable', d: 6, say: 'Tema nueve. Estadística descriptiva.' },
  { t: 'text', head: 'Media o mediana', body: 'Con valores extremos, la mediana describe mejor lo típico.', d: 9, try: 1, tryq: '¿Sueldo típico de un barrio con dos millonarios?' },
  { t: 'formula', label: 'Desviación típica', f: 'σ = √(Σxᵢ²fᵢ/N − x̄²)', note: 'Cuánto se separan de la media.', d: 10 },
  { t: 'formula', label: 'Coef. de variación', f: 'CV = σ / x̄', note: 'Compara dispersiones.', d: 9 },
  { t: 'end', items: ['Marca de clase', 'Ordena para la mediana', 'Mira el eje del gráfico'], d: 7 } ],
  { after: 1, q: 'Con unos pocos sueldos altísimos, el valor típico lo da mejor…', o: ['la mediana', 'la media', 'el rango', 'la varianza'], a: 0, why: 'No la mueven los extremos.' }),
R('c1-t10-regresion', 10, 'Bidimensional', 'Correlación y regresión', [
  { t: 'title', kick: 'TEMA 10', text: 'Dos variables', sub: 'Nube, r y recta', d: 6, say: 'Tema diez. Correlación y regresión.' },
  { t: 'formula', label: 'Correlación', f: 'r = sxy / (sx·sy)', note: 'Entre −1 y 1.', d: 10 },
  { t: 'formula', label: 'Regresión', f: 'y − ȳ = (sxy/sx²)(x − x̄)', note: 'Pasa por (x̄, ȳ).', d: 10, try: 1, tryq: 'Con y = 0,9x + 1,2, ¿nota con 7 h?' },
  { t: 'text', head: 'Ojo', body: 'Correlación no es causalidad.', d: 7 },
  { t: 'end', items: ['Tabla x, y, x², y², xy', 'Predice dentro del rango', '|r| alto = fiable'], d: 7 } ],
  { after: 2, q: 'Con y = 0,9x + 1,2 y x = 7, y =', o: ['7,5', '6,3', '8,1', '7'], a: 0, why: '6,3 + 1,2.' }),
R('c1-t11-probabilidad', 11, 'Probabilidad', 'Árboles y Bayes', [
  { t: 'title', kick: 'TEMA 11', text: 'Probabilidad', sub: 'Árboles, tablas y Bayes', d: 6, say: 'Tema once. Probabilidad condicionada y Bayes.' },
  { t: 'formula', label: 'Condicionada', f: 'P(A|B) = P(A ∩ B) / P(B)', note: 'P(A|B) ≠ P(B|A).', d: 10 },
  { t: 'text', head: 'Árbol', body: 'Multiplica a lo largo de una rama; suma las ramas que llevan al suceso.', d: 10, try: 1, tryq: '0,4·0,05 + 0,6·0,02 = ?' },
  { t: 'text', head: 'Bayes', body: 'Rama buscada dividida entre la probabilidad total.', d: 9 },
  { t: 'end', items: ['Ramas de un nudo suman 1', 'Con o sin devolución', 'Mira la condición'], d: 7 } ],
  { after: 2, q: '0,4·0,05 + 0,6·0,02 =', o: ['0,032', '0,07', '0,02', '0,5'], a: 0, why: '0,02 + 0,012.' }),
R('c1-t12-normal', 12, 'Distribuciones', 'Binomial y normal', [
  { t: 'title', kick: 'TEMA 12', text: 'Distribuciones', sub: 'Binomial y normal', d: 6, say: 'Tema doce. Distribución binomial y normal.' },
  { t: 'formula', label: 'Binomial', f: 'P(X = k) = C(n,k)·pᵏ·(1 − p)ⁿ⁻ᵏ', note: 'Media np.', d: 11 },
  { t: 'formula', label: 'Tipificar', f: 'Z = (X − μ)/σ', note: 'Y busca en la tabla N(0, 1).', d: 10, try: 1, tryq: 'N(170, 8): ¿z de 180?' },
  { t: 'text', head: '68-95-99,7', body: 'Así de datos hay a 1, 2 y 3 desviaciones de la media.', d: 9 },
  { t: 'end', items: ['Identifica n y p', 'Dibuja la campana', 'La tabla da el área de la izquierda'], d: 7 } ],
  { after: 2, q: 'En N(170, 8), el valor 180 tipificado es…', o: ['1,25', '10', '0,8', '−1,25'], a: 0, why: '(180 − 170)/8.' })
];
})();
