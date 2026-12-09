/* Reels de Tecnología e Ingeniería II. Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
window.REELS = [
R('t-t1-materiales', 1, 'Materiales', 'Tensión y deformación', [
  { t: 'title', kick: 'TEMA 1', text: 'Materiales', sub: 'Cuánto aguanta una barra', d: 6, say: 'Tema uno. Propiedades de los materiales y cuánto aguanta una barra.' },
  { t: 'formula', label: 'Tensión', f: 'σ = F / S', note: 'N/mm² = MPa. Una barra de 10 mm con 15 kN: σ ≈ 191 MPa.', d: 11 },
  { t: 'formula', label: 'Ley de Hooke', f: 'σ = E·ε   ·   ΔL = σ·L / E', note: 'Acero: E ≈ 210 GPa. Solo vale en la zona elástica.', d: 11, try: 1, tryq: '¿Qué pasa con ΔL si duplicas la longitud?' },
  { t: 'formula', label: 'Coeficiente de seguridad', f: 'σ_adm = σ_e / n', note: 'Se diseña con la tensión admisible, no con el límite.', d: 10 },
  { t: 'end', items: ['Pasa todo a N y mm', 'σ = F/S, ε = ΔL/L₀', 'Diseña con σ admisible'], d: 7 } ],
  { after: 2, q: 'Si el diámetro de una barra se duplica, la tensión…', o: ['se divide entre 4', 'se divide entre 2', 'se duplica', 'no cambia'], a: 0, why: 'La sección va con d²: el doble de diámetro es cuatro veces la sección.' }),
R('t-t2-ensayos', 2, 'Ensayos', 'El ensayo de tracción', [
  { t: 'title', kick: 'TEMA 2', text: 'Ensayos', sub: 'Tracción, dureza, resiliencia', d: 6, say: 'Tema dos. Los ensayos que dicen cómo se comporta un material.' },
  { t: 'steps', head: 'Curva σ-ε', items: ['Zona elástica (recta)', 'Límite elástico', 'Zona plástica', 'Carga máxima σR', 'Estricción', 'Rotura'], d: 13 },
  { t: 'table', head: 'Dureza', rows: [['Brinell', 'bola, HB = F/S casquete'], ['Vickers', 'pirámide, HV = 1,854·F/d²'], ['Rockwell', 'profundidad', 'c4']], d: 11 },
  { t: 'formula', label: 'Charpy', f: 'ρ = m·g·(h₀ − h₁) / S', note: 'Energía absorbida por unidad de sección: J/cm².', d: 11, try: 1, tryq: '¿Un material frágil absorbe mucha o poca energía?' },
  { t: 'end', items: ['E es la pendiente', 'Dureza: huella', 'Resiliencia: péndulo'], d: 7 } ],
  { after: 2, q: 'El módulo de Young es…', o: ['la pendiente de la zona elástica', 'la tensión de rotura', 'el alargamiento final', 'la dureza'], a: 0, why: 'E = σ/ε en el tramo recto de la curva.' }),
R('t-t3-fases', 3, 'Diagramas de fases', 'Regla de la palanca', [
  { t: 'title', kick: 'TEMA 3', text: 'Diagramas de fases', sub: 'Aleaciones y tratamientos', d: 6, say: 'Tema tres. Diagramas de fases, la regla de la palanca y los tratamientos térmicos.' },
  { t: 'steps', head: 'Leer un punto', items: ['Sitúa C₀ y T', '¿Qué zona es?', 'Traza la horizontal', 'Lee C_L y C_α', 'Aplica la palanca'], d: 12 },
  { t: 'formula', label: 'Regla de la palanca', f: '%L = (C_α − C₀) / (C_α − C_L)', note: 'El brazo opuesto da la proporción de cada fase.', d: 12, try: 1, tryq: 'Si C₀ está pegado al sólidus, ¿hay mucho líquido?' },
  { t: 'table', head: 'Tratamientos', rows: [['Temple', 'dureza'], ['Revenido', 'quita fragilidad'], ['Recocido', 'ablanda'], ['Normalizado', 'afina grano', 'c4']], d: 11 },
  { t: 'end', items: ['Horizontal en la zona bifásica', 'Brazo opuesto', 'Temple + revenido'], d: 7 } ],
  { after: 2, q: 'En la regla de la palanca, la fracción de líquido usa…', o: ['el brazo del lado del sólido', 'el brazo del lado del líquido', 'solo la temperatura', 'la suma de brazos'], a: 0, why: 'Cada fase se mide con el brazo opuesto a ella.' }),
R('t-t4-vigas', 4, 'Estructuras', 'Reacciones y flectores', [
  { t: 'title', kick: 'TEMA 4', text: 'Vigas', sub: 'Equilibrio y diagramas', d: 6, say: 'Tema cuatro. Cómo calcular reacciones y momentos en una viga.' },
  { t: 'formula', label: 'Equilibrio', f: 'ΣF = 0   ·   ΣM = 0', note: 'Toma momentos en un apoyo: una incógnita menos.', d: 10 },
  { t: 'table', head: 'Casos típicos', rows: [['Carga P en el centro', 'M = P·L/4'], ['Carga q repartida', 'M = q·L²/8'], ['Voladizo con P', 'M = P·L', 'c4']], d: 12, try: 1, tryq: 'Viga de 4 m con 20 kN en el centro: ¿M máximo?' },
  { t: 'text', head: 'Truco', body: 'El momento flector es máximo donde el cortante cambia de signo.', d: 9 },
  { t: 'end', items: ['Dibuja el diagrama de cuerpo libre', 'ΣM en un apoyo', 'M máx donde V = 0'], d: 7 } ],
  { after: 2, q: 'Viga de 4 m, 20 kN en el centro. M máximo:', o: ['20 kN·m', '80 kN·m', '10 kN·m', '40 kN·m'], a: 0, why: 'P·L/4 = 20·4/4 = 20 kN·m.' }),
R('t-t5-termica', 5, 'Termodinámica', 'Carnot y el rendimiento', [
  { t: 'title', kick: 'TEMA 5', text: 'Máquinas térmicas', sub: 'Primer y segundo principio', d: 6, say: 'Tema cinco. Por qué ninguna máquina térmica convierte todo el calor en trabajo.' },
  { t: 'formula', label: 'Balance', f: 'Q₁ = W + Q₂   ·   η = W / Q₁', note: 'Siempre se cede calor al foco frío.', d: 10 },
  { t: 'formula', label: 'Carnot', f: 'η = 1 − T₂ / T₁', note: 'En kelvin. Entre 500 °C y 27 °C: η ≈ 61 %.', d: 11, try: 1, tryq: '¿Por qué hay que usar kelvin?' },
  { t: 'formula', label: 'Combustible', f: 'Q = m·Pc', note: 'Pc: poder calorífico, en J/kg.', d: 9 },
  { t: 'end', items: ['Temperaturas en K', 'Carnot es el máximo', 'Real < Carnot'], d: 7 } ],
  { after: 2, q: 'Para subir el rendimiento de Carnot conviene…', o: ['subir T₁ o bajar T₂', 'bajar T₁', 'subir T₂', 'usar °C'], a: 0, why: 'η = 1 − T₂/T₁ crece cuando T₂/T₁ baja.' }),
R('t-t6-motores', 6, 'Motores', 'Cilindrada y potencia', [
  { t: 'title', kick: 'TEMA 6', text: 'Motores', sub: 'Combustión interna', d: 6, say: 'Tema seis. Los números de un motor de combustión interna.' },
  { t: 'formula', label: 'Cilindrada', f: 'V = z·π·D²/4·L', note: 'D calibre, L carrera, z cilindros.', d: 10 },
  { t: 'formula', label: 'Compresión', f: 'rc = (Vu + Vc) / Vc', note: 'Gasolina 8–12. Diésel 15–22.', d: 10 },
  { t: 'formula', label: 'Potencia', f: 'P = M·ω = M·2π·n/60', note: '1 CV = 736 W.', d: 10, try: 1, tryq: '150 N·m a 4000 rpm: ¿cuántos kW?' },
  { t: 'end', items: ['Cuatro tiempos: 2 vueltas por ciclo', 'rpm → rad/s', 'Otto ideal: 1 − 1/rc^(γ−1)'], d: 8 } ],
  { after: 3, q: '150 N·m a 4000 rpm dan unos…', o: ['62,8 kW', '600 kW', '6,3 kW', '15 kW'], a: 0, why: 'ω = 418,9 rad/s; 150·418,9 ≈ 62 800 W.' }),
R('t-t7-frigorificas', 7, 'Frío y calor', 'La eficiencia COP', [
  { t: 'title', kick: 'TEMA 7', text: 'Máquinas frigoríficas', sub: 'Y bombas de calor', d: 6, say: 'Tema siete. Neveras, aires acondicionados y bombas de calor.' },
  { t: 'steps', head: 'Ciclo', items: ['Compresor', 'Condensador (cede calor)', 'Válvula de expansión', 'Evaporador (absorbe calor)'], d: 11 },
  { t: 'formula', label: 'COP', f: 'COP_f = Q₂/W   ·   COP_bc = Q₁/W', note: 'COP_bc = COP_f + 1. Ideal: T₂/(T₁ − T₂).', d: 12, try: 1, tryq: '¿Por qué el COP puede ser mayor que 1?' },
  { t: 'text', head: 'Ojo', body: 'Un COP de 4 no viola nada: la máquina no crea calor, lo traslada.', d: 9 },
  { t: 'end', items: ['Q₁ = Q₂ + W', 'Bomba de calor: COP + 1', 'Temperaturas en K'], d: 7 } ],
  { after: 2, q: 'Una nevera con COP 3 y 100 W de compresor extrae…', o: ['300 W', '33 W', '400 W', '103 W'], a: 0, why: 'Q₂ = COP·W = 3·100 = 300 W.' }),
R('t-t8-neumatica', 8, 'Neumática', 'Cilindros y circuitos', [
  { t: 'title', kick: 'TEMA 8', text: 'Neumática', sub: 'Aire comprimido que empuja', d: 6, say: 'Tema ocho. Neumática e hidráulica: fuerzas, consumos y circuitos.' },
  { t: 'formula', label: 'Fuerza', f: 'F = p·S', note: 'En el retroceso se resta el vástago: S = π(D² − d²)/4.', d: 11 },
  { t: 'table', head: 'Válvulas', rows: [['3/2', 'cilindro de simple efecto'], ['5/2', 'doble efecto'], ['Selectora', 'función O'], ['Simultaneidad', 'función Y', 'c4']], d: 12, try: 1, tryq: '¿Qué válvula usas para mandar desde dos sitios?' },
  { t: 'formula', label: 'Pascal (hidráulica)', f: 'F₁/S₁ = F₂/S₂', note: 'La prensa multiplica la fuerza.', d: 9 },
  { t: 'end', items: ['Retroceso: menos fuerza', '1 bar = 0,1 N/mm²', 'Aire libre: (p + 1)/1'], d: 7 } ],
  { after: 2, q: 'Para activar un cilindro desde dos pulsadores, cualquiera de ellos:', o: ['válvula selectora', 'válvula de simultaneidad', 'reguladora de caudal', 'antirretorno'], a: 0, why: 'La selectora hace la función O.' }),
R('t-t9-alterna', 9, 'Corriente alterna', 'Impedancia y potencias', [
  { t: 'title', kick: 'TEMA 9', text: 'Corriente alterna', sub: 'R, L y C', d: 6, say: 'Tema nueve. Circuitos de corriente alterna y triángulo de potencias.' },
  { t: 'formula', label: 'Reactancias', f: 'X_L = ωL   ·   X_C = 1/(ωC)', note: 'ω = 2π·50 = 314 rad/s en la red.', d: 10 },
  { t: 'formula', label: 'Impedancia serie', f: 'Z = √(R² + (X_L − X_C)²)', note: 'I = V/Z. φ: ángulo del triángulo.', d: 11 },
  { t: 'formula', label: 'Potencias', f: 'P = V·I·cos φ   Q = V·I·sen φ   S = V·I', note: 'W, var y VA.', d: 11, try: 1, tryq: '¿Para qué sirve un condensador en paralelo?' },
  { t: 'end', items: ['Triángulo R, X, Z', 'cos φ alto = mejor', 'Resonancia: X_L = X_C'], d: 7 } ],
  { after: 3, q: 'Se pone un condensador en paralelo con un motor para…', o: ['mejorar el factor de potencia', 'subir la tensión', 'subir la potencia activa', 'bajar la frecuencia'], a: 0, why: 'Compensa la reactiva inductiva y baja la corriente de línea.' }),
R('t-t10-digital', 10, 'Electrónica digital', 'Karnaugh paso a paso', [
  { t: 'title', kick: 'TEMA 10', text: 'Sistemas digitales', sub: 'Tabla, función, puertas', d: 6, say: 'Tema diez. Del enunciado a la tabla de verdad y a las puertas.' },
  { t: 'steps', head: 'Método', items: ['Variables y salida', 'Tabla de verdad', 'Mapa de Karnaugh', 'Grupos de 1, 2, 4, 8', 'Función simplificada', 'Puertas'], d: 13 },
  { t: 'table', head: 'Álgebra de Boole', rows: [['a + a·b', 'a'], ['a + ā·b', 'a + b'], ['(a·b)̄', 'ā + b̄', 'c4']], d: 11, try: 1, tryq: '¿Cuánto vale a + a·b?' },
  { t: 'text', head: 'Mayoría', body: 'Sale 1 si al menos dos de tres valen 1: F = ab + bc + ac.', d: 9 },
  { t: 'end', items: ['Grupos lo más grandes posible', 'Los bordes se tocan', 'NAND lo hace todo'], d: 7 } ],
  { after: 2, q: 'En Karnaugh, un grupo de 4 casillas elimina…', o: ['2 variables', '1 variable', '4 variables', 'ninguna'], a: 0, why: '2ⁿ casillas eliminan n variables.' }),
R('t-t11-control', 11, 'Control', 'Lazo abierto y cerrado', [
  { t: 'title', kick: 'TEMA 11', text: 'Sistemas de control', sub: 'Realimentar para corregir', d: 6, say: 'Tema once. Sistemas de control y funciones de transferencia.' },
  { t: 'steps', head: 'Lazo cerrado', items: ['Consigna', 'Comparador (error)', 'Controlador', 'Actuador y planta', 'Sensor (realimentación)'], d: 12 },
  { t: 'formula', label: 'Función de transferencia', f: 'M = G / (1 + G·H)', note: 'Realimentación negativa.', d: 11, try: 1, tryq: 'G = 10/(s + 2), H = 1: ¿M?' },
  { t: 'text', head: 'Estabilidad', body: 'Estable si todos los polos tienen parte real negativa.', d: 9 },
  { t: 'end', items: ['Lazo cerrado corrige perturbaciones', 'M = G/(1 + GH)', 'Polos a la izquierda'], d: 7 } ],
  { after: 2, q: 'G = 10/(s + 2) con H = 1 da M =', o: ['10/(s + 12)', '10/(s + 2)', '10/(s − 8)', '1/(s + 12)'], a: 0, why: 'M = G/(1 + G) = 10/(s + 2 + 10).' }),
R('t-t12-automatizacion', 12, 'Automatización', 'Sensores, PLC y ahorro', [
  { t: 'title', kick: 'TEMA 12', text: 'Automatización', sub: 'Y sostenibilidad', d: 6, say: 'Tema doce. Automatización, tecnologías emergentes y sostenibilidad.' },
  { t: 'steps', head: 'Un sistema automático', items: ['Sensores', 'Controlador (PLC o placa)', 'Programa', 'Actuadores'], d: 10 },
  { t: 'text', head: 'Histéresis', body: 'Encender por encima de 28 °C y apagar por debajo de 24 °C evita que el ventilador oscile.', d: 10, try: 1, tryq: '¿Qué pasaría con un único umbral?' },
  { t: 'formula', label: 'Ahorro', f: 'E = P·t   ·   ahorro = ΔE·precio', note: 'Amortización = inversión / ahorro anual.', d: 10 },
  { t: 'end', items: ['Sensor → decisión → actuador', 'Histéresis', 'Calcula la amortización'], d: 7 } ],
  { after: 2, q: 'La histéresis en un termostato sirve para…', o: ['evitar encendidos y apagados continuos', 'medir mejor', 'gastar más', 'ir más rápido'], a: 0, why: 'Dos umbrales separados dan estabilidad.' })
];
})();
