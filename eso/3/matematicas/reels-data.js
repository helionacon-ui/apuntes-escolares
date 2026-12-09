/* Reels de Matemáticas (3.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('m3-t1-racionales', 1, 'Racionales', 'Partes de un todo', [
  { t: 'title', kick: 'TEMA 1', text: 'Números racionales', sub: 'Fracciones y decimales', d: 6, say: 'Tema uno. Números racionales.' },
  { t: 'table', head: 'Operar', rows: [['+ −', 'común denominador'], ['×', 'en línea'], ['÷', 'en cruz', 'c4']], d: 10, try: 1, tryq: '¿Cuánto es 1/2 + 1/3?' },
  { t: 'formula', label: 'Generatriz', f: '0,333… = 3/9 = 1/3', note: 'Un 9 por cifra del periodo.', d: 9 },
  E(['Simplifica siempre', 'Respeta la jerarquía', 'π y √2 son irracionales']) ],
  { after: 2, q: '1/2 + 1/3 =', o: ['2/5', '5/6', '1/6', '2/6'], a: 1, why: '3/6 + 2/6.' }),
R('m3-t2-potencias', 2, 'Potencias', 'Exponentes y ceros', [
  { t: 'title', kick: 'TEMA 2', text: 'Potencias y raíces', sub: 'Y notación científica', d: 6, say: 'Tema dos. Potencias, raíces y notación científica.' },
  { t: 'table', head: 'Reglas', rows: [['aᵐ·aⁿ', 'aᵐ⁺ⁿ'], ['aᵐ : aⁿ', 'aᵐ⁻ⁿ'], ['a⁻ⁿ', '1/aⁿ', 'c4']], d: 10, try: 1, tryq: '¿2⁻³?' },
  { t: 'formula', label: 'Notación científica', f: '0,00045 = 4,5 · 10⁻⁴', note: 'Una cifra no nula antes de la coma.', d: 9 },
  E(['a⁰ = 1', '(−3)² ≠ −3²', '√(a + b) ≠ √a + √b']) ],
  { after: 2, q: '2⁻³ =', o: ['−8', '1/8', '−6', '1/6'], a: 1, why: '1/2³.' }),
R('m3-t3-polinomios', 3, 'Polinomios', 'Factoriza como un número', [
  { t: 'title', kick: 'TEMA 3', text: 'Polinomios', sub: 'Ruffini y factorización', d: 6, say: 'Tema tres. Polinomios e identidades notables.' },
  { t: 'text', head: 'Teorema del resto', body: 'El resto de dividir P(x) entre x − a es P(a). Si vale 0, a es raíz.', d: 9, try: 1, tryq: '¿Es 2 raíz de x³ − 8?' },
  { t: 'table', head: 'Factorizar', rows: [['1', 'factor común'], ['2', 'identidades notables'], ['3', 'ecuación de 2.º grado'], ['4', 'Ruffini', 'c4']], d: 10 },
  E(['Raíces: divisores del término independiente', 'Ceros en los huecos', 'Tacha factores, no sumandos']) ],
  { after: 2, q: '¿Es 2 raíz de x³ − 8?', o: ['no', 'sí', 'solo si x > 0', 'no se puede saber'], a: 1, why: '2³ − 8 = 0.' }),
R('m3-t4-ecuaciones', 4, 'Ecuaciones', 'El discriminante decide', [
  { t: 'title', kick: 'TEMA 4', text: 'Ecuaciones', sub: 'Primer y segundo grado', d: 6, say: 'Tema cuatro. Ecuaciones.' },
  { t: 'formula', label: 'Fórmula', f: 'x = (−b ± √(b² − 4ac)) / 2a', note: 'Δ > 0 dos, Δ = 0 una, Δ < 0 ninguna.', d: 10, try: 1, tryq: '¿Cuántas soluciones tiene x² + x + 1 = 0?' },
  { t: 'text', head: 'Primer grado', body: 'Paréntesis, denominadores (m.c.m.), agrupar y despejar.', d: 9 },
  E(['Comprueba siempre', 'No dividas entre x', 'Suma −b/a, producto c/a']) ],
  { after: 2, q: 'x² + x + 1 = 0 tiene…', o: ['2 soluciones', '0 soluciones reales', '1 solución', 'infinitas'], a: 1, why: 'Δ = −3.' }),
R('m3-t5-sistemas', 5, 'Sistemas', 'Dos rectas, un punto', [
  { t: 'title', kick: 'TEMA 5', text: 'Sistemas', sub: 'Dos ecuaciones a la vez', d: 6, say: 'Tema cinco. Sistemas de ecuaciones.' },
  { t: 'table', head: 'Métodos', rows: [['Sustitución', 'despejar y sustituir'], ['Igualación', 'despejar lo mismo e igualar'], ['Reducción', 'sumar para cancelar', 'c4']], d: 10 },
  { t: 'text', head: 'Tipos', body: 'Secantes: una solución. Paralelas: ninguna. Coincidentes: infinitas.', d: 9, try: 1, tryq: '¿Qué pasa si llegas a 0 = 5?' },
  E(['Comprueba en las dos', 'Soluciones por parejas', 'Elige el método fácil']) ],
  { after: 2, q: 'Si llegas a 0 = 5, el sistema…', o: ['tiene infinitas', 'no tiene solución', 'tiene x = 5', 'tiene x = 0'], a: 1, why: 'Incompatible.' }),
R('m3-t6-progresiones', 6, 'Progresiones', 'Sumar o multiplicar', [
  { t: 'title', kick: 'TEMA 6', text: 'Progresiones', sub: 'Aritméticas y geométricas', d: 6, say: 'Tema seis. Sucesiones y progresiones.' },
  { t: 'table', head: 'Tipos', rows: [['+ d', 'aritmética: 2, 5, 8…'], ['× r', 'geométrica: 2, 6, 18…', 'c4']], d: 10, try: 1, tryq: '¿Siguiente de 3, 6, 12, 24?' },
  { t: 'formula', label: 'Suma aritmética', f: 'Sₙ = (a₁ + aₙ)·n / 2', note: '1 + 2 + … + 100 = 5050.', d: 9 },
  E(['n − 1 en el exponente', 'Resta o divide consecutivos', 'Comprueba con n = 1']) ],
  { after: 2, q: '3, 6, 12, 24…', o: ['27', '48', '36', '30'], a: 1, why: 'Razón 2.' }),
R('m3-t7-funciones', 7, 'Funciones', 'Formas que cuentan historias', [
  { t: 'title', kick: 'TEMA 7', text: 'Funciones', sub: 'Familias y características', d: 6, say: 'Tema siete. Funciones.' },
  { t: 'table', head: 'Familias', rows: [['Lineal', 'recta: y = mx + n'], ['Cuadrática', 'parábola'], ['Inversa', 'hipérbola: y = k/x'], ['Exponencial', 'y = aˣ', 'c4']], d: 11 },
  { t: 'formula', label: 'Vértice', f: 'xᵥ = −b / 2a', note: 'y = x² − 4x + 3 → (2, −1).', d: 9, try: 1, tryq: '¿Dónde está el vértice de y = x² + 6x?' },
  E(['Dominio y recorrido', 'Crece o decrece', 'TVM = cambio medio']) ],
  { after: 3, q: 'Vértice de y = x² + 6x en x =', o: ['3', '−3', '6', '0'], a: 1, why: '−6/2.' }),
R('m3-t8-finanzas', 8, 'Porcentajes', 'Multiplica por el índice', [
  { t: 'title', kick: 'TEMA 8', text: 'Porcentajes e interés', sub: 'Matemáticas del bolsillo', d: 6, say: 'Tema ocho. Porcentajes e interés.' },
  { t: 'table', head: 'Índices', rows: [['Sube 21 %', '× 1,21'], ['Baja 30 %', '× 0,70'], ['Encadenados', 'se multiplican', 'c4']], d: 10, try: 1, tryq: '¿Sube y baja un 50 % = igual?' },
  { t: 'formula', label: 'Compuesto', f: 'Cf = C · (1 + r/100)ᵗ', note: '1000 € al 5 % 10 años ≈ 1628,89 €.', d: 9 },
  E(['Precio inicial: divide', 'No sumes porcentajes', 'Compara la TAE']) ],
  { after: 2, q: 'Subir 50 % y bajar 50 % es…', o: ['igual', 'bajar 25 %', 'subir 25 %', 'bajar 50 %'], a: 1, why: '1,5 · 0,5 = 0,75.' }),
R('m3-t9-geometria', 9, 'Geometría', 'Pitágoras y Tales', [
  { t: 'title', kick: 'TEMA 9', text: 'Geometría plana', sub: 'Pitágoras, Tales y áreas', d: 6, say: 'Tema nueve. Geometría plana.' },
  { t: 'formula', label: 'Pitágoras', f: 'c² = a² + b²', note: '3, 4, 5: 9 + 16 = 25.', d: 9, try: 1, tryq: 'Catetos 6 y 8: ¿hipotenusa?' },
  { t: 'text', head: 'Semejanza', body: 'Longitudes × k, áreas × k². Las sombras miden alturas.', d: 9 },
  E(['Solo triángulos rectángulos', 'Escala = razón', 'Descompón figuras']) ],
  { after: 2, q: 'Catetos 6 y 8: hipotenusa', o: ['14', '10', '12', '48'], a: 1, why: '√(36 + 64).' }),
R('m3-t10-cuerpos', 10, 'Cuerpos', 'Cuánto cabe dentro', [
  { t: 'title', kick: 'TEMA 10', text: 'Cuerpos geométricos', sub: 'Movimientos y volúmenes', d: 6, say: 'Tema diez. Movimientos y cuerpos geométricos.' },
  { t: 'table', head: 'Volumen', rows: [['Prisma, cilindro', 'base · h'], ['Pirámide, cono', 'base · h / 3'], ['Esfera', '4/3 π r³', 'c4']], d: 10, try: 1, tryq: '¿Litros en 1 m³?' },
  { t: 'text', head: 'Movimientos', body: 'Traslación, giro y simetría: misma forma y tamaño.', d: 8 },
  E(['1 dm³ = 1 L', 'Radio, no diámetro', 'Misma unidad']) ],
  { after: 2, q: '1 m³ =', o: ['100 L', '1000 L', '10 L', '1 L'], a: 1, why: '1000 dm³.' }),
R('m3-t11-estadistica', 11, 'Estadística', 'Resumir muchos datos', [
  { t: 'title', kick: 'TEMA 11', text: 'Estadística', sub: 'Centro y dispersión', d: 6, say: 'Tema once. Estadística.' },
  { t: 'table', head: 'Parámetros', rows: [['Media', 'reparto'], ['Mediana', 'dato central'], ['Moda', 'más frecuente'], ['σ', 'dispersión', 'c4']], d: 10, try: 1, tryq: '¿Cuál resiste mejor un dato extremo?' },
  { t: 'text', head: 'Gráficos', body: 'Barras, histograma o sectores según el tipo de variable.', d: 9 },
  E(['Ordena para la mediana', 'CV para comparar', 'Mira el gráfico primero']) ],
  { after: 2, q: 'Resiste mejor un dato extremo…', o: ['la media', 'la mediana', 'el rango', 'la varianza'], a: 1, why: 'Solo depende del orden.' }),
R('m3-t12-probabilidad', 12, 'Probabilidad', 'Contar y apostar bien', [
  { t: 'title', kick: 'TEMA 12', text: 'Probabilidad', sub: 'Laplace, árboles y recuento', d: 6, say: 'Tema doce. Combinatoria y probabilidad.' },
  { t: 'formula', label: 'Laplace', f: 'P = favorables / posibles', note: 'Suma 7 con dos dados: 6/36.', d: 9 },
  { t: 'text', head: 'Árbol', body: 'Multiplica por las ramas, suma las ramas que interesan. Sin reemplazo, cambian los totales.', d: 10, try: 1, tryq: '¿P(dos caras) con dos monedas?' },
  E(['«Al menos uno»: contrario', '¿Importa el orden?', 'Las ramas suman 1']) ],
  { after: 2, q: 'P(dos caras) =', o: ['1/2', '1/4', '1/3', '2/3'], a: 1, why: '½ · ½.' })
];
})();
