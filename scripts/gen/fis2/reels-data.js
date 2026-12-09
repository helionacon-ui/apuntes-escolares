/* Reels de Física (2º Bachillerato). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function nf(v, d) { return v.toFixed(d).replace('.', ',').replace('-', '−'); }
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
window.REELS = [
R('f-t1-gravedad', 1, 'Gravitación', 'Gravitación: fuerza y campo', [
  { t: 'title', kick: 'TEMA 1', text: 'Gravitación universal', sub: 'Todo atrae a todo', d: 6, say: 'Tema uno. Todo lo que tiene masa atrae a todo lo demás.' },
  { t: 'formula', label: 'Ley de Newton', f: 'F = G·M·m / r²', note: 'G = 6,67·10⁻¹¹ N·m²/kg². Siempre atractiva.', d: 10 },
  { t: 'curve', head: 'g frente a la distancia', fns: [{ fn: function (t) { var r = 1 + t * 5; return 1 / (r * r); }, c: 'acc', w: 3.5 }], ymax: 1.1, readout: function (u) { var r = 1 + Math.min(1, u) * 5; return 'r = ' + nf(r, 1) + ' R → g = ' + nf(9.8 / (r * r), 2) + ' m/s²'; }, d: 11, cap: 'Al doble de distancia del centro, la cuarta parte de g.' },
  { t: 'steps', head: 'g en la Estación Espacial (h = 400 km)', items: ['r = 6400 + 400 = 6800 km', 'g = GM / r²', 'g = 6,67·10⁻¹¹ · 6·10²⁴ / (6,8·10⁶)²', 'g ≈ 8,65 m/s²'], d: 16, try: 1, tryq: '¿Qué distancia usas: la altura o la distancia al centro?' },
  { t: 'formula', label: 'Tercera ley de Kepler', f: 'T² / r³ = 4π² / GM', note: 'Marte, a 1,52 UA: T = 1,52^1,5 ≈ 1,87 años.', d: 10 },
  { t: 'end', items: ['F ∝ Mm / r²', 'g = GM / r² (distancia al centro)', 'L se conserva: r_P·v_P = r_A·v_A'], d: 7 } ],
  { after: 2, q: 'Si r se triplica, g se divide entre…', o: ['9', '3', '6', '27'], a: 0, why: 'g ∝ 1/r².' }),
R('f-t2-satelites', 2, 'Gravitación', 'Satélites y velocidad de escape', [
  { t: 'title', kick: 'TEMA 2', text: 'Satélites', sub: 'Caer sin llegar nunca', d: 6 },
  { t: 'formula', label: 'Gravedad = fuerza centrípeta', f: 'GMm/r² = m·v²/r  →  v = √(GM/r)', note: 'No depende de la masa del satélite.', d: 11 },
  { t: 'table', head: 'Satélite a 400 km', rows: [['r', '6,8·10⁶ m'], ['v', '7,67 km/s'], ['T', '≈ 93 min'], ['E (1000 kg)', '−2,94·10¹⁰ J', 'c6']], d: 13, cap: 'La energía es negativa: el satélite está ligado a la Tierra.' },
  { t: 'formula', label: 'Velocidad de escape', f: 'v_e = √(2GM/R) ≈ 11,2 km/s', note: '√2 veces la velocidad orbital a ras de suelo.', d: 10 },
  { t: 'text', head: 'Cuidado', body: 'Para subir a una órbita más alta hay que dar energía, aunque allí el satélite vaya más despacio.', d: 9 },
  { t: 'end', items: ['v = √(GM/r)', 'E = −GMm/2r', 'v_e = √(2GM/R)'], d: 7 } ],
  { after: 2, q: 'Un satélite más alto va…', o: ['Más despacio', 'Más rápido', 'Igual', 'Depende de su masa'], a: 0, why: 'v = √(GM/r).' }),
R('f-t3-electrico', 3, 'Electromagnetismo', 'Campo y potencial eléctrico', [
  { t: 'title', kick: 'TEMA 3', text: 'Campo eléctrico', sub: 'Cargas que se atraen y se repelen', d: 6 },
  { t: 'formula', label: 'Coulomb', f: 'E = k·q / r²     V = k·q / r', note: 'k = 9·10⁹. El campo es un vector; el potencial, un número con signo.', d: 11 },
  { t: 'steps', head: '+2 μC y −2 μC separadas 4 m', items: ['En el punto medio, cada una: 4500 N/C', 'Las dos apuntan hacia la negativa', 'E = 9000 N/C', 'V = k·q/2 − k·q/2 = 0'], d: 17, try: 2, tryq: '¿Se suman o se restan los dos campos?' },
  { t: 'formula', label: 'Acelerar un electrón', f: '|q|·ΔV = ½·m·v²', note: 'Con 100 V: v ≈ 5,9·10⁶ m/s.', d: 10 },
  { t: 'end', items: ['Sale de +, entra en −', 'Campos: vectores · potenciales: sumas', 'W = q(V_A − V_B)'], d: 7 } ],
  { after: 2, q: 'Entre dos cargas iguales positivas, en el punto medio…', o: ['E = 0, V ≠ 0', 'E ≠ 0, V = 0', 'E = 0, V = 0', 'E y V máximos'], a: 0, why: 'Los campos se cancelan, los potenciales se suman.' }),
R('f-t4-lorentz', 4, 'Electromagnetismo', 'Fuerza de Lorentz', [
  { t: 'title', kick: 'TEMA 4', text: 'Campo magnético', sub: 'Empuja de lado', d: 6 },
  { t: 'formula', label: 'Fuerza de Lorentz', f: 'F = q · v × B', note: 'Perpendicular a v: cambia la dirección, no la rapidez.', d: 11 },
  { t: 'steps', head: 'Protón a 10⁶ m/s en 0,1 T', items: ['qvB = m·v²/r', 'r = m·v / (q·B)', 'r ≈ 0,104 m', 'T = 2πm/(qB) ≈ 0,66 μs'], d: 16, try: 1, tryq: 'Iguala la fuerza magnética a la centrípeta.' },
  { t: 'formula', label: 'Campo de un hilo', f: 'B = μ₀·I / (2π·d)', note: '10 A a 5 cm: 4·10⁻⁵ T.', d: 10 },
  { t: 'text', head: 'Cuidado', body: 'Corrientes en el mismo sentido se atraen; en sentido contrario se repelen. Para un electrón, la fuerza va al revés de v × B.', d: 10 },
  { t: 'end', items: ['r = mv/|q|B', 'Hilo: μ₀I/2πd', 'La fuerza magnética no hace trabajo'], d: 7 } ],
  { after: 2, q: 'Si v es paralela a B, la fuerza es…', o: ['Cero', 'Máxima', 'qvB', 'Depende de la carga'], a: 0, why: 'sen 0° = 0.' }),
R('f-t5-faraday', 5, 'Electromagnetismo', 'Inducción: Faraday y Lenz', [
  { t: 'title', kick: 'TEMA 5', text: 'Inducción', sub: 'Electricidad a partir de imanes', d: 6 },
  { t: 'formula', label: 'Faraday', f: 'ε = −N · dΦ/dt', note: 'Φ = B·S·cos θ. Solo hay fem si el flujo cambia.', d: 11 },
  { t: 'steps', head: '100 espiras, 0,01 m², B de 0,5 T a 0 en 0,1 s', items: ['ΔΦ por espira = 0,5 · 0,01 = 0,005 Wb', 'ε = 100 · 0,005 / 0,1', 'ε = 5 V'], d: 15, try: 1, tryq: 'Calcula cuánto cambia el flujo.' },
  { t: 'curve', head: 'Alternador: Φ y ε', fns: [{ fn: function (t) { return Math.cos(4 * Math.PI * t); }, c: 'acc', w: 3 }, { fn: function (t) { return Math.sin(4 * Math.PI * t); }, c: 'c4', w: 3, delay: .3 }], ymax: 1.2, d: 10, cap: 'Cuando el flujo es máximo, la fem es cero, y al revés.' },
  { t: 'end', items: ['ε = −N dΦ/dt', 'Lenz: se opone al cambio', 'V₂/V₁ = N₂/N₁'], d: 7 } ],
  { after: 2, q: 'Un imán quieto dentro de una bobina induce…', o: ['Nada', 'Continua', 'Alterna', 'Depende del imán'], a: 0, why: 'El flujo no cambia.' }),
R('f-t6-mas', 6, 'Ondas', 'Movimiento armónico simple', [
  { t: 'title', kick: 'TEMA 6', text: 'MAS', sub: 'Ir y volver', d: 6 },
  { t: 'curve', head: 'x(t) y v(t)', fns: [{ fn: function (t) { return Math.sin(4 * Math.PI * t); }, c: 'acc', w: 3.5 }, { fn: function (t) { return Math.cos(4 * Math.PI * t); }, c: 'c6', w: 3, delay: .2 }], ymax: 1.2, d: 11, cap: 'La velocidad es máxima al pasar por el centro.' },
  { t: 'formula', label: 'Muelle', f: 'ω = √(k/m)   E = ½·k·A²', note: 'a = −ω²·x: siempre hacia el centro.', d: 10 },
  { t: 'table', head: 'k = 200 N/m, m = 0,5 kg, A = 10 cm', rows: [['ω', '20 rad/s'], ['T', '0,314 s'], ['v máx', '2 m/s'], ['E', '1 J', 'c6']], d: 13 },
  { t: 'end', items: ['x = A sen(ωt + φ₀)', 'v máx = Aω, a máx = Aω²', 'Péndulo: T = 2π√(L/g)'], d: 7 } ],
  { after: 2, q: 'Si se duplica la amplitud, la energía…', o: ['Se cuadruplica', 'Se duplica', 'No cambia', 'Se reduce'], a: 0, why: 'E ∝ A².' }),
R('f-t7-ondas', 7, 'Ondas', 'Ondas y decibelios', [
  { t: 'title', kick: 'TEMA 7', text: 'Ondas y sonido', sub: 'Energía que viaja', d: 6 },
  { t: 'curve', head: 'Onda que avanza', fns: [{ fn: function (t, u) { return Math.sin(2 * Math.PI * (3 * t - 2 * u)); }, c: 'acc', w: 3.5 }], ymax: 1.3, full: true, d: 10, cap: 'Avanza la forma; cada punto solo sube y baja.' },
  { t: 'formula', label: 'Ecuación', f: 'y = A·sen(ωt − kx)', note: 'v = ω/k = λ·f. Vibración máxima: A·ω.', d: 10 },
  { t: 'steps', head: 'y = 2 sen(3x − 6t)', items: ['k = 3, ω = 6', 'v = ω/k = 2 m/s', 'v vibración máx = Aω = 12 m/s'], d: 14, try: 1, tryq: 'Identifica k y ω.' },
  { t: 'formula', label: 'Decibelios', f: 'β = 10·log(I / 10⁻¹²)', note: 'I = P / (4π r²). Al doble de distancia, −6 dB.', d: 10 },
  { t: 'end', items: ['v = λf', 'I = P/4πr²', 'Se suman intensidades, no dB'], d: 7 } ],
  { after: 3, q: 'Al pasar del aire al agua, ¿qué no cambia?', o: ['La frecuencia', 'La velocidad', 'La longitud de onda', 'Nada se mantiene'], a: 0, why: 'La frecuencia la fija la fuente.' }),
R('f-t8-snell', 8, 'Óptica', 'Refracción y reflexión total', [
  { t: 'title', kick: 'TEMA 8', text: 'La luz', sub: 'Una onda electromagnética', d: 6 },
  { t: 'formula', label: 'Snell', f: 'n₁·sen θ₁ = n₂·sen θ₂', note: 'n = c/v. Al entrar en el agua, el rayo se acerca a la normal.', d: 11 },
  { t: 'steps', head: 'Del aire al agua (n = 1,33) con 30°', items: ['sen θ₂ = sen 30° / 1,33', 'sen θ₂ = 0,376', 'θ₂ ≈ 22,1°'], d: 14, try: 1, tryq: 'Despeja sen θ₂.' },
  { t: 'formula', label: 'Ángulo límite', f: 'sen θ_L = n₂ / n₁', note: 'Agua → aire: 48,8°. Diamante: 25°.', d: 10 },
  { t: 'text', head: 'Cuidado', body: 'Solo hay ángulo límite al pasar a un medio de menor índice. La frecuencia nunca cambia; la longitud de onda sí.', d: 10 },
  { t: 'end', items: ['n = c/v', 'Snell', 'Reflexión total: fibra óptica'], d: 7 } ],
  { after: 2, q: '¿De qué medio a cuál puede haber reflexión total?', o: ['Vidrio → aire', 'Aire → vidrio', 'Aire → agua', 'Siempre'], a: 0, why: 'De mayor a menor índice.' }),
R('f-t9-lentes', 9, 'Óptica', 'Lentes y el ojo', [
  { t: 'title', kick: 'TEMA 9', text: 'Lentes', sub: 'Imágenes con rayos', d: 6 },
  { t: 'formula', label: 'Lente delgada (DIN)', f: "1/s' − 1/s = 1/f'", note: "Aumento A = s'/s. Potencia P = 1/f' (dioptrías).", d: 11 },
  { t: 'steps', head: "f' = 10 cm, objeto a 30 cm", items: ['s = −30 cm', "1/s' = 1/10 − 1/30", "s' = +15 cm", 'A = −0,5: real, invertida, mitad'], d: 16, try: 1, tryq: '¿Qué signo tiene s?' },
  { t: 'table', head: 'Gafas', rows: [['Miopía', 'divergente (P < 0)'], ['Hipermetropía', 'convergente'], ['Presbicia', 'convergente para cerca', 'c6']], d: 11 },
  { t: 'end', items: ['Objeto real: s < 0', 'Divergente: virtual, derecha, menor', 'P en dioptrías con f en metros'], d: 7 } ],
  { after: 2, q: 'Una lente de −4 D es…', o: ['Divergente, f = −25 cm', 'Convergente, f = 25 cm', 'Divergente, f = −4 m', 'Convergente, f = 4 cm'], a: 0, why: "f' = 1/P = −0,25 m." }),
R('f-t10-relatividad', 10, 'Física moderna', 'Relatividad especial', [
  { t: 'title', kick: 'TEMA 10', text: 'Relatividad', sub: 'El tiempo no es igual para todos', d: 6 },
  { t: 'curve', head: 'γ frente a v/c', fns: [{ fn: function (t) { var b = Math.min(t, .985); return (1 / Math.sqrt(1 - b * b)) / 3 - .3; }, c: 'acc', w: 3.5 }], ymax: 2, readout: function (u) { var b = Math.min(u, .985); return 'v = ' + nf(b, 2) + 'c → γ = ' + nf(1 / Math.sqrt(1 - b * b), 2); }, d: 11, cap: 'Cerca de c, γ se dispara.' },
  { t: 'formula', label: 'Tiempo y longitud', f: 'Δt = γ·Δt₀     L = L₀ / γ', note: 'Δt₀ y L₀: medidos en reposo respecto al objeto.', d: 11 },
  { t: 'steps', head: 'Muones a 0,99c', items: ['γ ≈ 7,09', 'Viven 2,2 μs × 7,09 ≈ 15,6 μs', 'Recorren ≈ 4,6 km', 'Por eso llegan al suelo'], d: 16, try: 1, tryq: 'Calcula γ para 0,99c.' },
  { t: 'formula', label: 'Einstein', f: 'E = γ·m·c²     E_c = (γ − 1)·m·c²', d: 9 },
  { t: 'end', items: ['c es igual para todos', 'Relojes en movimiento atrasan', 'Masa = energía'], d: 7 } ],
  { after: 2, q: 'γ para 0,6c vale…', o: ['1,25', '0,8', '1,6', '0,6'], a: 0, why: '1/√(1 − 0,36) = 1/0,8.' }),
R('f-t11-fotoelectrico', 11, 'Física moderna', 'Fotones y efecto fotoeléctrico', [
  { t: 'title', kick: 'TEMA 11', text: 'Física cuántica', sub: 'La luz viene en paquetes', d: 6 },
  { t: 'formula', label: 'Fotón', f: 'E = h·f = h·c / λ', note: 'h = 6,63·10⁻³⁴ J·s. 500 nm → 2,49 eV.', d: 10 },
  { t: 'formula', label: 'Efecto fotoeléctrico', f: 'h·f = W₀ + E_c,máx', note: 'Si h·f < W₀ no sale ningún electrón, por intensa que sea la luz.', d: 11 },
  { t: 'steps', head: 'Sodio (W₀ = 2,3 eV) con 400 nm', items: ['E fotón = 3,11 eV', 'E_c = 3,11 − 2,3 = 0,81 eV', 'V₀ = 0,81 V', 'λ umbral = hc/W₀ ≈ 540 nm'], d: 16, try: 1, tryq: 'Calcula la energía del fotón en eV.' },
  { t: 'formula', label: 'De Broglie', f: 'λ = h / (m·v)', note: 'Electrón a 10⁶ m/s: 7,3·10⁻¹⁰ m.', d: 9 },
  { t: 'end', items: ['E = hf', 'hf = W₀ + E_c', 'λ = h/p'], d: 7 } ],
  { after: 3, q: 'Más intensidad de luz (por encima del umbral) da…', o: ['Más electrones', 'Electrones más rápidos', 'Otro umbral', 'Nada'], a: 0, why: 'Más fotones, cada uno con la misma energía.' }),
R('f-t12-nuclear', 12, 'Física moderna', 'Núcleos y radiactividad', [
  { t: 'title', kick: 'TEMA 12', text: 'Física nuclear', sub: 'Energía del corazón del átomo', d: 6 },
  { t: 'formula', label: 'Defecto de masa', f: 'E = Δm · c²', note: 'He-4: Δm = 0,0304 u → 28,3 MeV.', d: 10 },
  { t: 'curve', head: 'Desintegración (T = 8 días)', fns: [{ fn: function (t) { return Math.pow(.5, t * 4) * 1.6 - .5; }, c: 'acc', w: 3.5 }], ymax: 1.2, readout: function (u) { var d = Math.min(1, u) * 32; return nf(d, 0) + ' días → queda ' + nf(100 * Math.pow(.5, d / 8), 1) + ' %'; }, d: 11, cap: 'Cada periodo, la mitad.' },
  { t: 'steps', head: 'Tc-99m: de 4800 a 300 MBq', items: ['4800 / 300 = 16', '16 = 2⁴: cuatro periodos', 'T = 6 h → 24 h'], d: 14, try: 1, tryq: '¿Cuántas veces hay que dividir entre 2?' },
  { t: 'table', head: 'Modelo estándar', rows: [['Protón', 'u u d'], ['Neutrón', 'u d d'], ['Portadores', 'fotón, gluón, W, Z', 'c6']], d: 10 },
  { t: 'end', items: ['E = Δm c²', 'N = N₀ e^(−λt)', 'Se conservan A y Z'], d: 7 } ],
  { after: 3, q: 'Tras 3 periodos queda…', o: ['1/8', '1/3', '1/6', '1/9'], a: 0, why: '(1/2)³.' })
];
})();
