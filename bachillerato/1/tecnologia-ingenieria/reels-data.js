/* Reels de Tecnología e Ingeniería I (1.º Bachillerato). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('tec1-t1-proyectos', 1, 'Proyectos', 'Del problema al prototipo', [
  { t: 'title', kick: 'TEMA 1', text: 'Proyectos técnicos', sub: 'Planificar sin perderse', d: 6, say: 'Tema uno. Cómo se organiza un proyecto técnico.' },
  { t: 'table', head: 'Fases', rows: [['Necesidad', 'qué problema'], ['Diseño', 'croquis y cálculos'], ['Planificación', 'Gantt y presupuesto'], ['Evaluación', 'probar y mejorar', 'c4']], d: 12 },
  { t: 'text', head: 'Camino crítico', body: 'La cadena de tareas más larga. Si una se retrasa, se retrasa todo.', d: 9, try: 1, tryq: '¿La duración es la suma de todas las tareas?' },
  { t: 'formula', label: 'Punto de equilibrio', f: 'unidades = fijos / (precio − variable)', note: '600 € / 2,10 € ≈ 286 unidades.', d: 10 },
  E(['Define bien la necesidad', 'Vigila el camino crítico', 'Cuenta la mano de obra']) ],
  { after: 2, q: 'La duración de un proyecto es…', o: ['la suma de las tareas', 'la del camino crítico', 'la tarea más larga', 'la mitad de la suma'], a: 1, why: 'Las tareas en paralelo se solapan.' }),
R('tec1-t2-documentacion', 2, 'Documentación', 'Dibujar para fabricar', [
  { t: 'title', kick: 'TEMA 2', text: 'Expresión gráfica', sub: 'Vistas, cotas y escalas', d: 6, say: 'Tema dos. Cómo se dibuja un objeto para que otra persona lo fabrique.' },
  { t: 'table', head: 'Del boceto al plano', rows: [['Boceto', 'idea rápida'], ['Croquis', 'proporcionado y acotado'], ['Plano', 'a escala y normalizado', 'c4']], d: 11 },
  { t: 'text', head: 'Sistema europeo', body: 'Planta debajo del alzado; perfil izquierdo a su derecha.', d: 9 },
  { t: 'formula', label: 'Escala', f: 'E = dibujo / realidad', note: '4,2 m a 1:50 → 84 mm. La cota sigue diciendo 4200.', d: 10, try: 1, tryq: '¿Qué cota escribes si 80 mm se dibujan a 1:2?' },
  E(['Alzado: la vista más clara', 'Cotas en mm, una vez', 'La cota es la medida real']) ],
  { after: 3, q: '80 mm dibujados a 1:2 se acotan…', o: ['40', '80', '160', '40 (1:2)'], a: 1, why: 'Se acota la medida real.' }),
R('tec1-t3-materiales', 3, 'Materiales', 'Estirar hasta romper', [
  { t: 'title', kick: 'TEMA 3', text: 'Materiales', sub: 'Propiedades y ensayos', d: 6, say: 'Tema tres. Por qué cada pieza está hecha de un material.' },
  { t: 'table', head: 'Familias', rows: [['Metales', 'dúctiles, conductores'], ['Cerámicos', 'duros, frágiles'], ['Polímeros', 'ligeros, aislantes'], ['Compuestos', 'matriz + refuerzo', 'c4']], d: 12 },
  { t: 'formula', label: 'Tensión y Hooke', f: 'σ = F / S  ·  σ = E · ε', note: 'N/mm² = MPa. Acero: E ≈ 210 GPa.', d: 11, try: 1, tryq: '5000 N sobre 50 mm²: ¿tensión?' },
  { t: 'text', head: 'Zonas', body: 'Elástica: recupera. Plástica: deformación permanente. Luego estricción y rotura.', d: 10 },
  E(['Trabaja en N y mm²', 'Coeficiente de seguridad', 'Dureza no es tenacidad']) ],
  { after: 2, q: '5000 N sobre 50 mm² dan…', o: ['10 MPa', '100 MPa', '250 MPa', '0,01 MPa'], a: 1, why: '5000 / 50.' }),
R('tec1-t4-fabricacion', 4, 'Fabricación', 'Moldear, cortar, unir, imprimir', [
  { t: 'title', kick: 'TEMA 4', text: 'Fabricación', sub: 'Y ciclo de vida', d: 6, say: 'Tema cuatro. Las formas de fabricar una pieza.' },
  { t: 'table', head: 'Técnicas', rows: [['Conformación', 'moldeo, forja, extrusión'], ['Mecanizado', 'torno, fresa, taladro'], ['Unión', 'soldadura, tornillos'], ['Aditiva', 'impresión 3D', 'c4']], d: 12 },
  { t: 'text', head: '¿Cuántas piezas?', body: 'Miles: molde de inyección. Una sola y compleja: impresora 3D.', d: 9, try: 1, tryq: 'Molde 3000 € + 0,10 €/pieza o impresión a 1,60 €: ¿dónde se cruzan?' },
  { t: 'text', head: 'Ecodiseño', body: 'Menos material, materiales reciclables y uniones que se puedan desmontar.', d: 9 },
  E(['Elige por la cantidad', 'Gafas siempre', 'Piensa en el fin de vida']) ],
  { after: 2, q: 'Molde 3000 € + 0,10 €/pieza frente a 1,60 €/pieza: se igualan en…', o: ['200', '1875', '2000', '3000'], a: 2, why: '3000 / 1,50.' }),
R('tec1-t5-transmision', 5, 'Transmisión', 'Ruedas que se ayudan', [
  { t: 'title', kick: 'TEMA 5', text: 'Transmisión del movimiento', sub: 'Poleas y engranajes', d: 6, say: 'Tema cinco. Cómo se lleva el giro de un motor a donde hace falta.' },
  { t: 'formula', label: 'Engranajes', f: 'n₁ · z₁ = n₂ · z₂', note: '1500 rpm con 12 dientes a 30 dientes: 600 rpm.', d: 11 },
  { t: 'formula', label: 'Tren compuesto', f: 'i = (z₁ · z₃) / (z₂ · z₄)', note: 'Se multiplican las relaciones de cada pareja.', d: 10, try: 1, tryq: 'Si un reductor ideal divide la velocidad entre 5, ¿qué pasa con el par?' },
  { t: 'formula', label: 'Potencia', f: 'P = M · ω', note: 'ω = 2π n / 60. Menos velocidad, más par.', d: 10 },
  E(['n · z igual en cada pareja', 'Mismo eje, misma velocidad', 'rpm → rad/s']) ],
  { after: 2, q: 'Reductor ideal que divide la velocidad entre 5: el par…', o: ['÷ 5', '× 5', 'igual', '× 25'], a: 1, why: 'P = M · ω se conserva.' }),
R('tec1-t6-transformacion', 6, 'Transformación', 'De girar a empujar', [
  { t: 'title', kick: 'TEMA 6', text: 'Transformar el movimiento', sub: 'Y sostener los ejes', d: 6, say: 'Tema seis. Mecanismos que convierten un giro en un desplazamiento.' },
  { t: 'table', head: 'Mecanismos', rows: [['Piñón-cremallera', 'giro ↔ recta'], ['Tornillo-tuerca', 'avance = paso'], ['Biela-manivela', 'giro ↔ vaivén'], ['Leva', 'perfil a medida', 'c4']], d: 12 },
  { t: 'formula', label: 'Biela-manivela', f: 'carrera = 2 · r', note: 'Manivela de 30 mm: carrera de 60 mm.', d: 9, try: 1, tryq: 'Husillo de paso 2 mm y 4 entradas: ¿avance por vuelta?' },
  { t: 'text', head: 'Soportes', body: 'Rodamientos para girar con poco rozamiento; embrague para conectar; freno para parar.', d: 9 },
  E(['Avance = paso × entradas', 'Carrera = 2r', 'Rodamiento ≠ mecanismo']) ],
  { after: 3, q: 'Husillo de paso 2 mm y 4 entradas: avance por vuelta…', o: ['2 mm', '4 mm', '8 mm', '0,5 mm'], a: 2, why: 'Paso × entradas.' }),
R('tec1-t7-continua', 7, 'Corriente continua', 'Ohm y Kirchhoff', [
  { t: 'title', kick: 'TEMA 7', text: 'Corriente continua', sub: 'Circuitos', d: 6, say: 'Tema siete. Cómo se resuelve un circuito de corriente continua.' },
  { t: 'formula', label: 'Ley de Ohm', f: 'V = I · R', note: '12 V sobre 8 Ω: 1,5 A.', d: 9 },
  { t: 'table', head: 'Serie y paralelo', rows: [['Serie', 'misma I · R se suman'], ['Paralelo', 'misma V · 1/R se suman'], ['Dos en paralelo', 'R₁R₂ / (R₁ + R₂)', 'c4']], d: 12, try: 1, tryq: '¿Dos de 10 Ω en paralelo?' },
  { t: 'text', head: 'Kirchhoff', body: 'Lo que entra en un nudo sale. En una malla, las subidas igualan a las caídas.', d: 10 },
  E(['Reduce por pasos', 'Comprueba los nudos', 'W no es Wh']) ],
  { after: 2, q: 'Dos resistencias de 10 Ω en paralelo…', o: ['20 Ω', '10 Ω', '5 Ω', '100 Ω'], a: 2, why: '100 / 20.' }),
R('tec1-t8-maquinas', 8, 'Máquinas CC', 'Motores y componentes', [
  { t: 'title', kick: 'TEMA 8', text: 'Máquinas de continua', sub: 'Y componentes electrónicos', d: 6, say: 'Tema ocho. Motores de corriente continua y componentes electrónicos.' },
  { t: 'formula', label: 'Motor', f: 'V = E′ + Ri · I', note: '24 V, 5 A, 0,4 Ω: E′ = 22 V.', d: 10, try: 1, tryq: '¿Por qué la corriente de arranque es tan alta?' },
  { t: 'formula', label: 'Rendimiento', f: 'η = P útil / P absorbida', note: '102 W / 120 W = 85 %.', d: 9 },
  { t: 'formula', label: 'LED', f: 'R = (V − V LED) / I', note: '(5 − 2) / 0,02 = 150 Ω.', d: 9 },
  E(['E′ = 0 al arrancar', 'Balance de potencias', 'LED siempre con resistencia']) ],
  { after: 1, q: 'En el arranque de un motor CC…', o: ['E′ es máxima', 'E′ = 0 y la corriente es V/Ri', 'la tensión baja', 'no hay corriente'], a: 1, why: 'Solo limita Ri.' }),
R('tec1-t9-programacion', 9, 'Programación', 'Pensar en pasos', [
  { t: 'title', kick: 'TEMA 9', text: 'Programación', sub: 'Algoritmos y código', d: 6, say: 'Tema nueve. Fundamentos de programación.' },
  { t: 'table', head: 'Estructuras', rows: [['Secuencia', 'una tras otra'], ['if / else', 'decidir'], ['while / for', 'repetir'], ['def', 'funciones', 'c4']], d: 12 },
  { t: 'text', head: 'Traza', body: 'Una columna por variable, una fila por vuelta del bucle: así se encuentran los errores.', d: 9, try: 1, tryq: '¿Cuántas vueltas da range(3, 8)?' },
  { t: 'text', head: 'Cuidado', body: '= asigna, == compara. range(a, b) no incluye b.', d: 8 },
  E(['Resuelve a mano primero', 'Haz la traza', 'Prueba casos límite']) ],
  { after: 2, q: 'range(3, 8) da…', o: ['3 vueltas', '5 vueltas', '6 vueltas', '8 vueltas'], a: 1, why: '3, 4, 5, 6, 7.' }),
R('tec1-t10-iot', 10, 'IoT y ciberseguridad', 'Objetos conectados', [
  { t: 'title', kick: 'TEMA 10', text: 'Internet de las cosas', sub: 'Datos y ciberseguridad', d: 6, say: 'Tema diez. Objetos conectados, datos y seguridad.' },
  { t: 'table', head: 'Arquitectura', rows: [['Sensor', 'mide'], ['Controlador', 'decide'], ['Red', 'transmite'], ['Servidor y app', 'guarda y muestra', 'c4']], d: 11 },
  { t: 'formula', label: 'Bits y bytes', f: '1 byte = 8 bits', note: '80 Mbit/s descargan como mucho 10 MB/s.', d: 9, try: 1, tryq: '¿Qué protege más: longitud o símbolos raros?' },
  { t: 'text', head: 'Defensas', body: 'Actualizar, contraseñas largas y únicas, doble factor, copias. Desconfía de las prisas.', d: 10 },
  E(['Mb no es MB', 'La longitud manda', 'Cambia la clave de fábrica']) ],
  { after: 2, q: '¿Qué aumenta más la fuerza de una contraseña?', o: ['un símbolo raro', 'más longitud', 'tu fecha', 'usar la misma'], a: 1, why: 'Cada carácter multiplica las combinaciones.' }),
R('tec1-t11-automaticos', 11, 'Sistemas automáticos', 'Sentir, pensar, actuar', [
  { t: 'title', kick: 'TEMA 11', text: 'Sistemas automáticos', sub: 'Control y robótica', d: 6, say: 'Tema once. Sistemas que funcionan solos.' },
  { t: 'table', head: 'Lazos', rows: [['Abierto', 'no mide el resultado'], ['Cerrado', 'sensor + realimentación'], ['Error', 'consigna − medida', 'c4']], d: 11, try: 1, tryq: '¿Una tostadora con temporizador es lazo abierto o cerrado?' },
  { t: 'text', head: 'Histéresis', body: 'Enciende por debajo de un umbral y apaga por encima de otro: evita conmutar sin parar.', d: 9 },
  { t: 'text', head: 'Microcontrolador', body: 'setup una vez; loop siempre: leer sensores, decidir, actuar.', d: 9 },
  E(['¿Mide lo que controla?', 'Dibuja los bloques', 'Motor con driver']) ],
  { after: 2, q: 'Una tostadora con temporizador es…', o: ['lazo cerrado', 'lazo abierto', 'un robot', 'un PID'], a: 1, why: 'No mide el tostado.' }),
R('tec1-t12-energia', 12, 'Energía', 'Del generador al enchufe', [
  { t: 'title', kick: 'TEMA 12', text: 'Energía', sub: 'Red, factura y ahorro', d: 6, say: 'Tema doce. La energía eléctrica, desde la central hasta tu casa.' },
  { t: 'formula', label: 'Energía', f: 'E (kWh) = P (kW) · t (h)', note: '1500 W durante 2 h: 3 kWh.', d: 9 },
  { t: 'text', head: 'Alta tensión', body: 'Se transporta a 400 y 220 kV: menos intensidad, menos pérdidas I²R.', d: 9, try: 1, tryq: '¿Qué protege a las personas en el cuadro: diferencial o magnetotérmico?' },
  { t: 'text', head: 'Ahorro', body: 'LED, bomba de calor, aislamiento, adiós al modo de espera, horas baratas.', d: 9 },
  E(['kW no es kWh', 'Potencia se paga siempre', 'Lo que más horas funciona']) ],
  { after: 2, q: 'Contra las fugas a tierra protege…', o: ['el magnetotérmico', 'el diferencial', 'el contador', 'el ICP'], a: 1, why: 'Corta si hay fuga.' })
];
})();
