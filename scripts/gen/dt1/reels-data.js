/* Reels de Dibujo Técnico I (1.º Bachillerato). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('dt1-t1-trazados', 1, 'Trazados', 'Regla y compás', [
  { t: 'title', kick: 'TEMA 1', text: 'Trazados fundamentales', sub: 'Mediatriz y bisectriz', d: 6, say: 'Tema uno. Los trazados básicos del dibujo técnico.' },
  { t: 'table', head: 'Lugares geométricos', rows: [['Mediatriz', 'equidista de A y B'], ['Bisectriz', 'equidista de los lados'], ['Circunferencia', 'equidista del centro', 'c4']], d: 11 },
  { t: 'text', head: 'Mediatriz', body: 'Dos arcos de igual radio desde A y B; une sus cortes.', d: 9, try: 1, tryq: '¿Qué ángulo da 45° + 30°?' },
  { t: 'text', head: 'Ángulos', body: 'Escuadra 45°, cartabón 30° y 60°: se suman y se restan.', d: 9 },
  E(['Arcos de igual radio', 'Auxiliares finas', 'Piensa en lugares']) ],
  { after: 2, q: '45° + 30° =', o: ['65°', '75°', '85°', '105°'], a: 1, why: 'Escuadra y cartabón.' }),
R('dt1-t2-tales', 2, 'Proporcionalidad', 'Dividir sin medir', [
  { t: 'title', kick: 'TEMA 2', text: 'Proporcionalidad', sub: 'Tales y escalas', d: 6, say: 'Tema dos. Proporcionalidad, semejanza y escalas.' },
  { t: 'text', head: 'Tales', body: 'Paralelas cortan segmentos proporcionales: así se divide un segmento.', d: 10 },
  { t: 'text', head: 'Media proporcional', body: 'x² = a · b: altura sobre la semicircunferencia.', d: 9, try: 1, tryq: 'En 1:100, ¿cuánto son 3 cm?' },
  { t: 'table', head: 'Escalas', rows: [['1:100', 'reducción'], ['1:1', 'natural'], ['2:1', 'ampliación', 'c4']], d: 9 },
  E(['Une el último y paralelas', 'Áreas k²', 'Mismas unidades']) ],
  { after: 2, q: 'En 1:100, 3 cm del plano son…', o: ['3 cm', '30 cm', '3 m', '30 m'], a: 2, why: '300 cm.' }),
R('dt1-t3-poligonos', 3, 'Polígonos', 'Puntos notables', [
  { t: 'title', kick: 'TEMA 3', text: 'Triángulos y polígonos', sub: 'Puntos notables', d: 6, say: 'Tema tres. Triángulos, cuadriláteros y polígonos regulares.' },
  { t: 'table', head: 'Puntos notables', rows: [['Circuncentro', 'mediatrices'], ['Incentro', 'bisectrices'], ['Baricentro', 'medianas'], ['Ortocentro', 'alturas', 'c4']], d: 12 },
  { t: 'text', head: 'Hexágono', body: 'El lado es igual al radio: seis veces sobre la circunferencia.', d: 9, try: 1, tryq: '¿Qué punto equidista de los lados?' },
  E(['Cuatro puntos notables', 'Recta de Euler', 'Hexágono = radio']) ],
  { after: 2, q: 'El punto que equidista de los lados es el…', o: ['circuncentro', 'incentro', 'baricentro', 'ortocentro'], a: 1, why: 'Bisectrices.' }),
R('dt1-t4-transformaciones', 4, 'Transformaciones', 'Mover, girar, reflejar, ampliar', [
  { t: 'title', kick: 'TEMA 4', text: 'Transformaciones', sub: 'En el plano', d: 6, say: 'Tema cuatro. Transformaciones geométricas.' },
  { t: 'table', head: 'Tipos', rows: [['Traslación', 'vector'], ['Giro', 'centro y ángulo'], ['Simetría', 'eje'], ['Homotecia', 'centro y razón', 'c4']], d: 12 },
  { t: 'text', head: 'Homotecia', body: 'OA′ = k · OA. Figuras semejantes con lados paralelos.', d: 9, try: 1, tryq: '¿Con k = −1 qué obtienes?' },
  E(['Isometrías: mismo tamaño', 'Homotecia: semejanza', 'Mosaicos']) ],
  { after: 2, q: 'Una homotecia de razón −1 es…', o: ['una traslación', 'una simetría central', 'una simetría axial', 'la identidad'], a: 1, why: 'Giro de 180°.' }),
R('dt1-t5-tangencias', 5, 'Tangencias', 'Uniones suaves', [
  { t: 'title', kick: 'TEMA 5', text: 'Tangencias y enlaces', sub: 'Sin picos', d: 6, say: 'Tema cinco. Tangencias y enlaces.' },
  { t: 'text', head: 'Regla de oro', body: 'El radio es perpendicular a la tangente en el punto de contacto.', d: 9 },
  { t: 'text', head: 'Desde un punto', body: 'Circunferencia de diámetro OP: corta en los puntos de tangencia.', d: 10, try: 1, tryq: 'Radios 3 y 5 tangentes exteriores: ¿distancia de centros?' },
  { t: 'text', head: 'Enlaces', body: 'Paralelas a distancia R: su corte es el centro del arco.', d: 9 },
  E(['Radio ⟂ tangente', 'Centros alineados', 'Marca la tangencia']) ],
  { after: 2, q: 'Radios 3 y 5 tangentes exteriores: distancia de centros…', o: ['2', '8', '15', '4'], a: 1, why: 'Suma de radios.' }),
R('dt1-t6-curvas', 6, 'Curvas', 'Óvalos y cónicas', [
  { t: 'title', kick: 'TEMA 6', text: 'Curvas técnicas', sub: 'Y cónicas', d: 6, say: 'Tema seis. Óvalos, espirales y cónicas.' },
  { t: 'table', head: 'Curvas', rows: [['Óvalo', '4 arcos, 2 ejes'], ['Ovoide', '1 eje'], ['Espiral', 'centros en polígono', 'c4']], d: 10 },
  { t: 'table', head: 'Cónicas', rows: [['Elipse', 'suma constante'], ['Hipérbola', 'diferencia constante'], ['Parábola', 'foco = directriz', 'c5']], d: 11, try: 1, tryq: '¿Un óvalo es una elipse?' },
  E(['Óvalo ≠ elipse', 'Método del jardinero', 'Parábola y antenas']) ],
  { after: 1, q: '¿Un óvalo es una elipse?', o: ['Sí', 'No, son arcos de circunferencia', 'Solo si es grande', 'Depende del compás'], a: 1, why: 'Curva técnica.' }),
R('dt1-t7-diedrico', 7, 'Diédrico', 'Dos vistas para un punto', [
  { t: 'title', kick: 'TEMA 7', text: 'Sistema diédrico', sub: 'Punto y recta', d: 6, say: 'Tema siete. El sistema diédrico.' },
  { t: 'table', head: 'Medidas', rows: [['Cota', 'altura: A₂'], ['Alejamiento', 'distancia al PV: A₁', 'c4']], d: 9 },
  { t: 'text', head: 'Regla', body: 'A₁ y A₂ siempre en la misma perpendicular a la LT.', d: 9, try: 1, tryq: 'A₁ y A₂ sobre la LT: ¿qué cuadrante?' },
  { t: 'text', head: 'Rectas', body: 'Horizontal, frontal, de punta, vertical, de perfil.', d: 8 },
  E(['Subíndice 1 abajo, 2 arriba', 'Trazas', 'Reversible']) ],
  { after: 2, q: 'Si A₁ y A₂ están sobre la LT, el punto está en el…', o: ['1.er cuadrante', '2.º cuadrante', '3.er cuadrante', '4.º cuadrante'], a: 1, why: 'Alejamiento negativo.' }),
R('dt1-t8-plano', 8, 'Plano', 'Trazas y pertenencia', [
  { t: 'title', kick: 'TEMA 8', text: 'El plano en diédrico', sub: 'Pertenencia e intersecciones', d: 6, say: 'Tema ocho. El plano en el sistema diédrico.' },
  { t: 'text', head: 'Trazas', body: 'α₁ y α₂: donde el plano corta al PH y al PV.', d: 9 },
  { t: 'text', head: 'Pertenencia', body: 'Una recta está en el plano si sus trazas están en las del plano.', d: 9, try: 1, tryq: 'La h₁ de una horizontal es paralela a…' },
  { t: 'text', head: 'Intersección', body: 'Une α₁∩β₁ con α₂∩β₂.', d: 8 },
  E(['Trazas homónimas', 'Horizontales y frontales', 'Planos proyectantes']) ],
  { after: 2, q: 'En una horizontal de plano, h₁ es paralela a…', o: ['la LT', 'α₂', 'α₁', 'nada'], a: 2, why: 'h₂ es la paralela a la LT.' }),
R('dt1-t9-axonometria', 9, 'Axonometría', 'Tres caras a la vez', [
  { t: 'title', kick: 'TEMA 9', text: 'Isometría y caballera', sub: 'Perspectivas', d: 6, say: 'Tema nueve. Perspectiva isométrica y caballera.' },
  { t: 'table', head: 'Comparación', rows: [['Isometría', 'ejes a 120°'], ['Caballera', 'frontal real, fondo reducido', 'c4']], d: 10 },
  { t: 'text', head: 'Coeficientes', body: 'Isométrico 0,816 (o 1). Caballera ½, ⅔ o ¾ en el fondo.', d: 9, try: 1, tryq: '50 mm de fondo en caballera ½: ¿cuánto?' },
  { t: 'text', head: 'Método', body: 'Encaja en un prisma y vacía.', d: 7 },
  E(['Mide en paralelo a los ejes', 'Óvalo isométrico', 'Caballera para curvas']) ],
  { after: 2, q: '50 mm de fondo en caballera ½ se dibujan…', o: ['50 mm', '25 mm', '100 mm', '41 mm'], a: 1, why: 'Coeficiente ½.' }),
R('dt1-t10-conica', 10, 'Cónica', 'Como lo ve el ojo', [
  { t: 'title', kick: 'TEMA 10', text: 'Perspectiva cónica', sub: 'Frontal', d: 6, say: 'Tema diez. La perspectiva cónica frontal.' },
  { t: 'table', head: 'Elementos', rows: [['LH', 'altura de los ojos'], ['P', 'punto principal'], ['D', 'punto de distancia', 'c4']], d: 10 },
  { t: 'text', head: 'Frontal', body: 'Todo lo que va hacia el fondo fuga a P.', d: 8, try: 1, tryq: '¿Adónde fugan las diagonales a 45°?' },
  { t: 'text', head: 'Horizonte', body: 'Alto: vista de pájaro. Bajo: vista de rana.', d: 8 },
  E(['Proyección central', 'Un punto de fuga', 'Medir con D']) ],
  { after: 2, q: 'Las diagonales a 45° fugan a…', o: ['P', 'los puntos de distancia', 'la LT', 'ningún sitio'], a: 1, why: 'Sirven para medir profundidades.' }),
R('dt1-t11-normas', 11, 'Normalización', 'El idioma de los planos', [
  { t: 'title', kick: 'TEMA 11', text: 'Normalización', sub: 'Vistas y cotas', d: 6, say: 'Tema once. Las normas del dibujo técnico.' },
  { t: 'table', head: 'Líneas', rows: [['Gruesa', 'aristas vistas'], ['Discontinua', 'ocultas'], ['Trazo y punto', 'ejes', 'c4']], d: 10 },
  { t: 'text', head: 'Sistema europeo', body: 'Planta debajo del alzado; perfil izquierdo a la derecha.', d: 9, try: 1, tryq: '¿Cuánto mide un A4?' },
  { t: 'text', head: 'Cotas', body: 'En mm, sin unidad, una sola vez, medida real.', d: 8 },
  E(['UNE, EN, ISO', 'Serie A', 'Mínimas vistas']) ],
  { after: 2, q: 'Un A4 mide…', o: ['200 × 300 mm', '210 × 297 mm', '297 × 420 mm', '216 × 279 mm'], a: 1, why: 'Serie A.' }),
R('dt1-t12-cad', 12, 'CAD', 'Del croquis al ordenador', [
  { t: 'title', kick: 'TEMA 12', text: 'Diseño y CAD', sub: 'Proyectos', d: 6, say: 'Tema doce. El proceso de diseño y el CAD.' },
  { t: 'text', head: 'Proceso', body: 'Necesidad, ideas, croquis, planos, prototipo, evaluación.', d: 9 },
  { t: 'table', head: 'CAD 3D', rows: [['Extrusión', 'espesor'], ['Revolución', 'giro de un perfil'], ['Booleanas', 'unir, restar', 'c4']], d: 10, try: 1, tryq: '¿Cómo modelas un vaso?' },
  E(['Croquis primero', 'Referencias a objetos', 'FreeCAD es libre']) ],
  { after: 2, q: 'Un vaso se modela con…', o: ['extrusión', 'revolución', 'empalme', 'capas'], a: 1, why: 'Perfil girado sobre el eje.' })
];
})();
