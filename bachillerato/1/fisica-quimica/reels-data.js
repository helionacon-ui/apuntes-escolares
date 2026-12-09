/* Reels de Física y Química de 1.º de Bachillerato. Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
window.REELS = [
R('f1-t1-mol', 1, 'El mol', 'Contar átomos pesando', [
  { t: 'title', kick: 'TEMA 1', text: 'El mol', sub: 'Leyes ponderales y teoría atómica', d: 6, say: 'Tema uno. El mol: contar átomos pesando.' },
  { t: 'formula', label: 'Número de Avogadro', f: 'Nₐ = 6,022·10²³ /mol', note: 'Un mol de cualquier cosa tiene Nₐ partículas.', d: 10 },
  { t: 'formula', label: 'Moles', f: 'n = m / M', note: '18 g de agua son 1 mol.', d: 10, try: 1, tryq: '¿Cuántos moles son 88 g de CO₂?' },
  { t: 'steps', head: 'Fórmula empírica', items: ['% ÷ masa atómica', 'Divide por el menor', 'Redondea a enteros', 'Molecular: M ÷ M empírica'], d: 11 },
  { t: 'end', items: ['Pasa siempre por moles', 'Moléculas ≠ átomos', 'No redondees pronto'], d: 7 } ],
  { after: 2, q: '88 g de CO₂ son…', o: ['2 mol', '1 mol', '44 mol', '0,5 mol'], a: 0, why: '88 / 44 = 2.' }),
R('f1-t2-gases', 2, 'Gases', 'pV = nRT', [
  { t: 'title', kick: 'TEMA 2', text: 'Gases y disoluciones', sub: 'Presión, volumen, temperatura', d: 6, say: 'Tema dos. Gases y disoluciones.' },
  { t: 'formula', label: 'Gases ideales', f: 'pV = nRT', note: 'R = 0,082 atm·L/(mol·K). T siempre en kelvin.', d: 10, try: 1, tryq: '1 mol a 273 K y 1 atm: ¿volumen?' },
  { t: 'table', head: 'Leyes', rows: [['Boyle', 'pV = cte'], ['Charles', 'V/T = cte'], ['Gay-Lussac', 'p/T = cte', 'c4']], d: 11 },
  { t: 'formula', label: 'Molaridad', f: 'M = n soluto / V disolución', note: 'Diluir: M₁V₁ = M₂V₂.', d: 10 },
  { t: 'end', items: ['°C + 273 = K', 'Volumen en litros', 'Volumen de disolución, no de disolvente'], d: 7 } ],
  { after: 1, q: '1 mol a 0 °C y 1 atm ocupa…', o: ['22,4 L', '1 L', '24,5 L', '273 L'], a: 0, why: '0,082 · 273 = 22,4.' }),
R('f1-t3-atomo', 3, 'Átomo', 'Dónde están los electrones', [
  { t: 'title', kick: 'TEMA 3', text: 'Estructura atómica', sub: 'Configuraciones y tabla periódica', d: 6, say: 'Tema tres. El átomo y la tabla periódica.' },
  { t: 'steps', head: 'Modelos', items: ['Thomson: pudin', 'Rutherford: núcleo', 'Bohr: órbitas', 'Cuántico: orbitales'], d: 10 },
  { t: 'formula', label: 'Orden de llenado', f: '1s 2s 2p 3s 3p 4s 3d 4p', note: 's 2, p 6, d 10, f 14 electrones.', d: 10, try: 1, tryq: 'Configuración del Na (Z = 11)' },
  { t: 'text', head: 'Periodicidad', body: 'Hacia la derecha el radio baja y la energía de ionización sube. Hacia abajo, al revés.', d: 10 },
  { t: 'end', items: ['4s antes que 3d', 'Grupo = electrones de valencia', 'F: el más electronegativo'], d: 7 } ],
  { after: 2, q: 'El Na (Z = 11) termina en…', o: ['3s¹', '2p⁶', '3p¹', '4s¹'], a: 0, why: '1s² 2s² 2p⁶ 3s¹.' }),
R('f1-t4-enlace', 4, 'Enlace', 'Por qué se unen los átomos', [
  { t: 'title', kick: 'TEMA 4', text: 'Enlace químico', sub: 'Iónico, covalente y metálico', d: 6, say: 'Tema cuatro. El enlace químico.' },
  { t: 'table', head: 'Tipos', rows: [['Iónico', 'metal + no metal'], ['Covalente', 'no metales'], ['Metálico', 'metales', 'c4']], d: 10 },
  { t: 'text', head: 'Geometría', body: 'Los pares de electrones se repelen: CH₄ tetraédrica, NH₃ piramidal, H₂O angular.', d: 11, try: 1, tryq: '¿Por qué el CO₂ es apolar?' },
  { t: 'text', head: 'Puentes de hidrógeno', body: 'Por ellos el agua es líquida a temperatura ambiente.', d: 9 },
  { t: 'end', items: ['Polar ≠ molécula polar', 'NaCl no forma moléculas', 'Formula cruzando valencias'], d: 7 } ],
  { after: 2, q: 'El CO₂ es apolar porque…', o: ['es lineal y los dipolos se anulan', 'no tiene enlaces polares', 'es iónico', 'es un gas'], a: 0, why: 'O=C=O: simetría.' }),
R('f1-t5-esteq', 5, 'Estequiometría', 'La receta química', [
  { t: 'title', kick: 'TEMA 5', text: 'Estequiometría', sub: 'Cuánto reacciona y cuánto se forma', d: 6, say: 'Tema cinco. Estequiometría.' },
  { t: 'steps', head: 'Método', items: ['Ajusta', 'Pasa a moles', 'Usa los coeficientes', 'Vuelve a gramos o litros'], d: 10 },
  { t: 'formula', label: 'Ejemplo', f: 'CH₄ + 2 O₂ → CO₂ + 2 H₂O', note: '16 g de metano dan 44 g de CO₂.', d: 10, try: 1, tryq: '¿Y con 32 g de metano?' },
  { t: 'text', head: 'Reactivo limitante', body: 'El que se acaba primero. Divide los moles entre el coeficiente: el menor limita.', d: 10 },
  { t: 'end', items: ['Proporciones de moles, no de gramos', 'Pureza al reactivo', 'Rendimiento al producto'], d: 7 } ],
  { after: 2, q: '32 g de CH₄ dan unos…', o: ['88 g de CO₂', '44 g de CO₂', '32 g de CO₂', '176 g de CO₂'], a: 0, why: '2 mol de CH₄ → 2 mol de CO₂.' }),
R('f1-t6-organica', 6, 'Orgánica', 'El carbono', [
  { t: 'title', kick: 'TEMA 6', text: 'Química del carbono', sub: 'Nombrar y formular', d: 6, say: 'Tema seis. La química del carbono.' },
  { t: 'table', head: 'Prefijos', rows: [['1 C', 'met-'], ['2 C', 'et-'], ['3 C', 'prop-'], ['4 C', 'but-', 'c4']], d: 10 },
  { t: 'table', head: 'Sufijos', rows: [['-ano / -eno / -ino', 'hidrocarburos'], ['-ol', 'alcohol'], ['-al / -ona', 'aldehído / cetona'], ['-oico', 'ácido', 'c4']], d: 11, try: 1, tryq: '¿Cómo se llama CH₃–CH₂OH?' },
  { t: 'text', head: 'Isómeros', body: 'Misma fórmula molecular, distinta estructura. Etanol y dimetil éter: C₂H₆O.', d: 10 },
  { t: 'end', items: ['Cadena más larga', 'Localizadores más bajos', '4 enlaces por carbono'], d: 7 } ],
  { after: 2, q: 'CH₃–CH₂OH es…', o: ['etanol', 'etanal', 'etano', 'ácido etanoico'], a: 0, why: 'Dos carbonos y –OH.' }),
R('f1-t7-mrua', 7, 'Cinemática', 'Frenar a tiempo', [
  { t: 'title', kick: 'TEMA 7', text: 'Cinemática', sub: 'MRU y MRUA', d: 6, say: 'Tema siete. Movimientos rectilíneos.' },
  { t: 'formula', label: 'MRUA', f: 'x = x₀ + v₀t + ½at²', note: 'v = v₀ + at ; v² − v₀² = 2aΔx', d: 11 },
  { t: 'text', head: 'Frenada', body: 'A 108 km/h (30 m/s) con 5 m/s² de frenada: 6 s y 90 m hasta parar.', d: 10, try: 1, tryq: '¿Y si vas al doble de velocidad?' },
  { t: 'text', head: 'Gráficas', body: 'Pendiente de x-t: velocidad. Pendiente de v-t: aceleración. Área de v-t: desplazamiento.', d: 10 },
  { t: 'end', items: ['km/h ÷ 3,6 = m/s', 'Arriba v = 0, a = g', 'Mismo origen para todos'], d: 7 } ],
  { after: 2, q: 'Al doble de velocidad, la distancia de frenada…', o: ['se cuadruplica', 'se duplica', 'no cambia', 'se triplica'], a: 0, why: 'Δx = v²/2a.' }),
R('f1-t8-tiro', 8, 'Tiro', 'Dos movimientos a la vez', [
  { t: 'title', kick: 'TEMA 8', text: 'Tiro y movimiento circular', sub: 'Composición de movimientos', d: 6, say: 'Tema ocho. Tiro parabólico y movimiento circular.' },
  { t: 'table', head: 'Tiro', rows: [['eje x', 'MRU: x = v₀ cos α · t'], ['eje y', 'MRUA: a = −g', 'c4']], d: 10 },
  { t: 'formula', label: 'Alcance', f: 'R = v₀² sen 2α / g', note: 'Máximo a 45°; 30° y 60° llegan igual.', d: 10, try: 1, tryq: '20 m/s a 45°: ¿alcance?' },
  { t: 'formula', label: 'Circular', f: 'v = ωR ;  aₙ = v²/R', note: 'La aceleración normal apunta al centro.', d: 10 },
  { t: 'end', items: ['Descompón v₀', 'Arriba queda vₓ', 'rpm × 2π/60 = rad/s'], d: 7 } ],
  { after: 2, q: '20 m/s a 45° llega a unos…', o: ['41 m', '20 m', '82 m', '10 m'], a: 0, why: '400 / 9,8 ≈ 40,8 m.' }),
R('f1-t9-dinamica', 9, 'Dinámica', 'Las leyes de Newton', [
  { t: 'title', kick: 'TEMA 9', text: 'Dinámica', sub: 'Fuerzas y movimiento', d: 6, say: 'Tema nueve. Las leyes de Newton.' },
  { t: 'formula', label: 'Segunda ley', f: 'ΣF = m·a', note: 'Un diagrama de fuerzas por cuerpo.', d: 10 },
  { t: 'formula', label: 'Plano inclinado', f: 'a = g(sen α − μ cos α)', note: 'N = mg cos α, no mg.', d: 11, try: 1, tryq: 'α = 30°, μ = 0: ¿aceleración?' },
  { t: 'text', head: 'Momento lineal', body: 'p = m·v. Sin fuerzas externas se conserva: el cañón retrocede al disparar.', d: 10 },
  { t: 'end', items: ['Acción y reacción: cuerpos distintos', 'Rozamiento: μN', 'Choques: conserva p'], d: 7 } ],
  { after: 2, q: 'Sin rozamiento, en un plano de 30°, a =', o: ['4,9 m/s²', '9,8 m/s²', '8,5 m/s²', '0'], a: 0, why: 'g · sen 30° = 4,9.' }),
R('f1-t10-fuerzas', 10, 'Fuerzas', 'Curvas, muelles y planetas', [
  { t: 'title', kick: 'TEMA 10', text: 'Fuerzas y equilibrio', sub: 'Circular, Hooke, gravitación', d: 6, say: 'Tema diez. Curvas, muelles y gravitación.' },
  { t: 'formula', label: 'Curva', f: 'μmg = mv²/R', note: 'v máx = √(μgR).', d: 10 },
  { t: 'formula', label: 'Gravitación', f: 'F = G·M·m / r²', note: 'g = GM/R²: 9,8 en la Tierra, 3,7 en Marte.', d: 10, try: 1, tryq: 'Si r se duplica, ¿la fuerza?' },
  { t: 'formula', label: 'Hooke', f: 'F = k·Δx', note: 'Equilibrio: ΣF = 0 y ΣM = 0.', d: 9 },
  { t: 'end', items: ['No hay fuerza centrífuga', 'r desde el centro', 'Palanca: F₁d₁ = F₂d₂'], d: 7 } ],
  { after: 2, q: 'Si r se duplica, F gravitatoria…', o: ['÷ 4', '÷ 2', '× 2', 'igual'], a: 0, why: 'Inversa del cuadrado.' }),
R('f1-t11-energia', 11, 'Energía', 'Nada se pierde', [
  { t: 'title', kick: 'TEMA 11', text: 'Trabajo y energía', sub: 'Conservación de la energía', d: 6, say: 'Tema once. Trabajo y energía.' },
  { t: 'table', head: 'Energías', rows: [['Cinética', '½mv²'], ['Potencial', 'mgh'], ['Elástica', '½kx²', 'c4']], d: 10 },
  { t: 'formula', label: 'Conservación', f: 'mgh = ½mv²  →  v = √(2gh)', note: 'Sin rozamiento la masa no importa.', d: 10, try: 1, tryq: 'Bajando 20 m: ¿v?' },
  { t: 'text', head: 'Rozamiento', body: 'La energía mecánica disminuye: se convierte en calor.', d: 9 },
  { t: 'end', items: ['W = F·d·cos α', 'kW·h es energía', 'Estados inicial y final'], d: 7 } ],
  { after: 2, q: 'Bajando 20 m sin rozamiento…', o: ['19,8 m/s', '20 m/s', '196 m/s', '9,8 m/s'], a: 0, why: '√(2·9,8·20).' }),
R('f1-t12-calor', 12, 'Calor', 'Calor no es temperatura', [
  { t: 'title', kick: 'TEMA 12', text: 'Calor y termodinámica', sub: 'Primer principio', d: 6, say: 'Tema doce. Calor y primer principio.' },
  { t: 'formula', label: 'Calor sensible', f: 'Q = m·c·ΔT', note: 'c del agua = 4180 J/(kg·K).', d: 10 },
  { t: 'formula', label: 'Cambio de estado', f: 'Q = m·L', note: 'La temperatura no cambia mientras dura.', d: 10, try: 1, tryq: '200 g a 80 °C + 300 g a 20 °C: ¿Tₑ?' },
  { t: 'formula', label: 'Primer principio', f: 'ΔU = Q + W', note: 'Criterio IUPAC: lo que entra es positivo.', d: 10 },
  { t: 'end', items: ['Σ Q = 0 en mezclas', 'No olvides el calor latente', 'η siempre < 100 %'], d: 7 } ],
  { after: 2, q: 'La mezcla queda a…', o: ['44 °C', '50 °C', '56 °C', '40 °C'], a: 0, why: '(200·80 + 300·20)/500.' })
];
})();
