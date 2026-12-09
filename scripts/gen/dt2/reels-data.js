/* Reels de Dibujo Técnico II. Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
window.REELS = [
R('d-t1-potencia', 1, 'Potencia', 'Potencia y eje radical', [
  { t: 'title', kick: 'TEMA 1', text: 'Potencia', sub: 'y eje radical', d: 6, say: 'Tema uno. La potencia de un punto, la herramienta de las tangencias.' },
  { t: 'formula', label: 'Potencia de P', f: 'PA · PB = d² − r²', note: 'Igual para cualquier secante. Si P es exterior, vale PT².', d: 11 },
  { t: 'steps', head: 'Eje radical', items: ['Igual potencia a las dos', 'Recta ⊥ a la línea de centros', 'Secantes: por los cortes', 'Exteriores: circunferencia auxiliar'], d: 13, try: 1, tryq: '¿Qué dirección tiene el eje radical?' },
  { t: 'text', head: 'Centro radical', body: 'Tres circunferencias: los tres ejes se cortan en un punto con la misma potencia respecto a todas.', d: 10 },
  { t: 'end', items: ['d² − r²', 'Eje ⊥ O₁O₂', 'Centro radical'], d: 7 } ],
  { after: 1, q: 'Si P es interior, su potencia es…', o: ['negativa', 'positiva', 'nula', 'infinita'], a: 0, why: 'd < r.' }),
R('d-t2-tangencias', 2, 'Tangencias', 'Problemas de Apolonio', [
  { t: 'title', kick: 'TEMA 2', text: 'Tangencias', sub: 'Apolonio con potencia', d: 6, say: 'Tema dos. Circunferencias tangentes sin tanteos.' },
  { t: 'steps', head: 'Caso PPR', items: ['M = AB ∩ r', 'MT = √(MA·MB)', 'T₁ y T₂ sobre r', 'Centros: perpendiculares y mediatriz'], d: 14, try: 1, tryq: '¿Cuánto mide MT?' },
  { t: 'table', head: 'Métodos', rows: [['PPP', 'circuncentro'], ['PPC', 'centro radical'], ['PRR', 'bisectriz + simétrico'], ['RRR', 'incentro', 'c4']], d: 12 },
  { t: 'text', head: 'Regla de oro', body: 'Centros y punto de tangencia, siempre alineados. Marca los puntos de tangencia.', d: 9 },
  { t: 'end', items: ['Media geométrica', 'Dos soluciones', 'Comprueba con el compás'], d: 7 } ],
  { after: 1, q: 'Si MA = 8 y MB = 18, MT =…', o: ['12', '13', '26', '144'], a: 0, why: '√144 = 12.' }),
R('d-t3-inversion', 3, 'Inversión', 'El espejo circular', [
  { t: 'title', kick: 'TEMA 3', text: 'Inversión', sub: 'OP · OP′ = k', d: 6, say: 'Tema tres. La inversión, un espejo circular.' },
  { t: 'formula', label: 'Definición', f: 'OP · OP′ = k', note: 'P y P′ alineados con O. Puntos dobles: radio √k.', d: 10 },
  { t: 'table', head: 'Transformaciones', rows: [['recta por O', 'ella misma'], ['recta', 'circunf. por O'], ['circunf.', 'circunf.'], ['ángulos', 'se conservan', 'c4']], d: 13 },
  { t: 'text', head: 'Para qué', body: 'Centro en un punto dato: las soluciones se vuelven rectas tangentes, más fáciles.', d: 10 },
  { t: 'end', items: ['Involutiva', 'Conforme', 'Simplifica tangencias'], d: 7 } ],
  { after: 1, q: 'Con k = 900 y OP = 30, OP′ =…', o: ['30', '60', '900', '15'], a: 0, why: 'P está en la circunferencia de puntos dobles.' }),
R('d-t4-homologia', 4, 'Homología', 'Homología y afinidad', [
  { t: 'title', kick: 'TEMA 4', text: 'Homología', sub: 'y afinidad', d: 6, say: 'Tema cuatro. Transformaciones con centro y eje.' },
  { t: 'steps', head: 'Homólogo de B', items: ['AB corta al eje en M', 'Une M con A′', 'Traza OB', 'B′ = OB ∩ MA′'], d: 13, try: 3, tryq: '¿Dónde está B′?' },
  { t: 'text', head: 'Afinidad', body: 'Centro en el infinito: rectas paralelas. Circunferencia → elipse.', d: 10 },
  { t: 'table', head: 'En sólidos', rows: [['pirámide', 'homología'], ['prisma', 'afinidad'], ['abatimiento', 'afinidad', 'c4']], d: 11 },
  { t: 'end', items: ['Alineados con O', 'Se cortan en el eje', 'Rectas límite'], d: 7 } ],
  { after: 2, q: 'La sección de un prisma y su base son…', o: ['afines', 'homólogas con centro en un vértice', 'inversas', 'iguales'], a: 0, why: 'Dirección: aristas laterales.' }),
R('d-t5-conicas', 5, 'Cónicas', 'Elipse, hipérbola y parábola', [
  { t: 'title', kick: 'TEMA 5', text: 'Cónicas', sub: 'Tres cortes de un cono', d: 6, say: 'Tema cinco. Elipse, hipérbola y parábola.' },
  { t: 'table', head: 'Definiciones', rows: [['elipse', 'PF₁ + PF₂ = 2a'], ['hipérbola', '|PF₁ − PF₂| = 2a'], ['parábola', 'PF = PD', 'c4']], d: 12 },
  { t: 'formula', label: 'Elipse', f: 'a² = b² + c²', note: 'Focos: compás en el extremo del eje menor con radio a.', d: 10, try: 1, tryq: '¿Cómo se hallan los focos?' },
  { t: 'text', head: 'Tangentes', body: 'Bisectriz exterior en la elipse, interior en la hipérbola. Circunferencias focal y principal.', d: 11 },
  { t: 'end', items: ['e < 1, = 1, > 1', 'Focal: radio 2a', 'Principal: radio a'], d: 7 } ],
  { after: 2, q: 'En una elipse con a = 50 y b = 30, c =…', o: ['40', '20', '80', '58'], a: 0, why: '√(2500 − 900).' }),
R('d-t6-diedrico', 6, 'Diédrico I', 'Verdaderas magnitudes', [
  { t: 'title', kick: 'TEMA 6', text: 'Diédrico I', sub: 'Abatir, girar, cambiar', d: 6, say: 'Tema seis. Cómo ver de verdad una figura inclinada.' },
  { t: 'table', head: 'Punto', rows: [['A′', 'planta: alejamiento'], ['A″', 'alzado: cota'], ['LT', 'línea de tierra', 'c4']], d: 10 },
  { t: 'steps', head: 'Tres métodos', items: ['Abatimiento: charnela α₁', 'Giro: la cota no cambia', 'Cambio de plano: nueva LT'], d: 13, try: 2, tryq: '¿Qué se conserva en un giro de eje vertical?' },
  { t: 'formula', label: 'Verdadera magnitud', f: 'VM = √(planta² + Δcota²)', note: 'Triángulo de verdadera magnitud.', d: 10 },
  { t: 'end', items: ['LT₁ ∥ A′B′', 'Cotas desde LT₁', 'Afinidad al abatir'], d: 7 } ],
  { after: 2, q: 'En un cambio de plano vertical se conserva…', o: ['la cota', 'el alejamiento', 'el alzado', 'nada'], a: 0, why: 'Se lleva desde la nueva LT.' }),
R('d-t7-intersecciones', 7, 'Diédrico II', 'Intersecciones y perpendicularidad', [
  { t: 'title', kick: 'TEMA 7', text: 'Diédrico II', sub: 'Cortes y perpendiculares', d: 6, say: 'Tema siete. Intersecciones, paralelismo y perpendicularidad.' },
  { t: 'steps', head: 'Plano ∩ plano', items: ['H = α₁ ∩ β₁', 'V = α₂ ∩ β₂', 'Une H′V′ y H″V″'], d: 11 },
  { t: 'steps', head: 'Recta ∩ plano', items: ['Plano proyectante por r', 'Intersección i', 'I = i ∩ r', 'Visibilidad'], d: 12, try: 1, tryq: '¿Qué plano auxiliar se usa?' },
  { t: 'formula', label: 'Recta ⊥ plano', f: 'r′ ⊥ α₁ y r″ ⊥ α₂', note: 'Teorema de las tres perpendiculares.', d: 10 },
  { t: 'end', items: ['Paralelas: proyecciones paralelas', 'Distancias = perpendicular + VM', 'Nombra las trazas'], d: 7 } ],
  { after: 3, q: 'Si r ⊥ α, entonces r′ es perpendicular a…', o: ['α₁', 'α₂', 'la LT', 'r″'], a: 0, why: 'Mismo nombre.' }),
R('d-t8-poliedros', 8, 'Poliedros', 'Sólidos platónicos', [
  { t: 'title', kick: 'TEMA 8', text: 'Poliedros regulares', sub: 'Tetraedro, cubo, octaedro', d: 6, say: 'Tema ocho. Los poliedros regulares en diédrico.' },
  { t: 'table', head: 'Medidas clave', rows: [['tetraedro', 'h = 0,816 a'], ['cubo', 'diagonal a√3'], ['octaedro', 'diagonal a√2', 'c4']], d: 12 },
  { t: 'text', head: 'Sección principal', body: 'Triángulo de lados a, altura de cara y altura de cara: su altura es la del tetraedro.', d: 10 },
  { t: 'formula', label: 'Euler', f: 'C + V = A + 2', note: 'Cubo: 6 + 8 = 12 + 2.', d: 9, try: 1, tryq: 'Compruébalo con el octaedro.' },
  { t: 'end', items: ['Visibilidad', 'Secciones en VM', 'Cubo ⊥ diagonal: hexágono'], d: 7 } ],
  { after: 1, q: 'Altura de un tetraedro de arista 60:', o: ['≈ 49', '≈ 52', '60', '≈ 85'], a: 0, why: '60 · 0,816.' }),
R('d-t9-superficies', 9, 'Superficies', 'Cono, cilindro y esfera', [
  { t: 'title', kick: 'TEMA 9', text: 'Superficies', sub: 'Cono, cilindro, esfera', d: 6, say: 'Tema nueve. Superficies de revolución.' },
  { t: 'table', head: 'Puntos sobre…', rows: [['cono', 'generatrices o paralelos'], ['cilindro', 'generatrices'], ['esfera', 'paralelos', 'c4']], d: 11 },
  { t: 'formula', label: 'Sección de la esfera', f: 'r = √(R² − d²)', note: 'Siempre una circunferencia.', d: 10 },
  { t: 'formula', label: 'Desarrollo del cono', f: 'θ = 360° · r / g', note: 'Sector de radio la generatriz.', d: 10, try: 1, tryq: 'r = 30, g = 50: ¿θ?' },
  { t: 'end', items: ['Puntos notables primero', 'Cilindro oblicuo: elipse', 'Gira las generatrices'], d: 7 } ],
  { after: 3, q: 'r = 30, h = 40: el ángulo del desarrollo es…', o: ['216°', '270°', '180°', '120°'], a: 0, why: 'g = 50; 360 · 30/50.' }),
R('d-t10-axonometria', 10, 'Axonometría', 'Isométrica y caballera', [
  { t: 'title', kick: 'TEMA 10', text: 'Axonometría', sub: 'Dibujar en 3D midiendo', d: 6, say: 'Tema diez. El sistema axonométrico.' },
  { t: 'formula', label: 'Isométrica', f: 'coef. = √(2/3) ≈ 0,816', note: 'Ejes a 120°. u² + v² + w² = 2.', d: 10 },
  { t: 'table', head: 'Tipos', rows: [['isométrica', '3 iguales'], ['dimétrica', '2 iguales'], ['caballera', 'frontal en VM'], ['militar', 'planta en VM', 'c4']], d: 12 },
  { t: 'steps', head: 'Método', items: ['Prisma envolvente', 'Recortar', 'Repasar visibles', 'Acotar'], d: 11, try: 0, tryq: '¿Por dónde empiezas?' },
  { t: 'end', items: ['Perspectiva ≠ dibujo isométrico', 'Óvalos para circunferencias', 'Caballera: y × 0,5'], d: 7 } ],
  { after: 1, q: '50 mm en perspectiva isométrica miden…', o: ['≈ 40,8', '50', '25', '≈ 61'], a: 0, why: '50 · 0,816.' }),
R('d-t11-conica', 11, 'Perspectiva cónica', 'Como lo ve el ojo', [
  { t: 'title', kick: 'TEMA 11', text: 'Perspectiva cónica', sub: 'Puntos de fuga', d: 6, say: 'Tema once. La perspectiva cónica.' },
  { t: 'table', head: 'Elementos', rows: [['LT', 'suelo y cuadro'], ['LH', 'altura de los ojos'], ['P', 'punto principal'], ['D', 'distancia', 'c4']], d: 12 },
  { t: 'text', head: 'Regla', body: 'Rectas paralelas fugan al mismo punto. Las horizontales, a un punto de la LH.', d: 10 },
  { t: 'steps', head: 'Frontal', items: ['Lado en la LT', 'Fuga a P', 'Diagonal a D', 'Cierra el cuadrado'], d: 12, try: 2, tryq: '¿Para qué sirve D?' },
  { t: 'end', items: ['Alturas en el cuadro', 'Cono de visión 60°', 'Horizonte alto o bajo'], d: 7 } ],
  { after: 2, q: 'Las rectas perpendiculares al cuadro fugan a…', o: ['P', 'D', 'el infinito', 'V'], a: 0, why: 'Punto principal.' }),
R('d-t12-normalizacion', 12, 'Normalización', 'Vistas, cotas y escalas', [
  { t: 'title', kick: 'TEMA 12', text: 'Normalización', sub: 'El idioma de los planos', d: 6, say: 'Tema doce. Normalización y CAD.' },
  { t: 'text', head: 'Sistema europeo', body: 'Planta debajo del alzado, perfil izquierdo a la derecha.', d: 9 },
  { t: 'table', head: 'Líneas', rows: [['gruesa', 'contornos visibles'], ['fina', 'cotas y rayados'], ['trazos', 'aristas ocultas'], ['trazo y punto', 'ejes', 'c4']], d: 12 },
  { t: 'formula', label: 'Escala', f: 'E = dibujo : realidad', note: '1:50 reduce; 2:1 amplía.', d: 9, try: 1, tryq: '84 mm a 1:50, ¿cuánto es?' },
  { t: 'end', items: ['Cada cota una vez', 'Rayado a 45°', 'A4 = 210 × 297'], d: 7 } ],
  { after: 3, q: '84 mm en un plano 1:50 son…', o: ['4,2 m', '84 cm', '1,68 m', '42 m'], a: 0, why: '84 · 50 = 4200 mm.' })
];
})();
