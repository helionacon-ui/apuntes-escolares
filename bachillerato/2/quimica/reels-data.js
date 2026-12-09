/* Reels de Química (2º Bachillerato). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function nf(v, d) { return v.toFixed(d).replace('.', ',').replace('-', '−'); }
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
window.REELS = [
R('q-t1-atomo', 1, 'Estructura atómica', 'El átomo por dentro', [
  { t: 'title', kick: 'TEMA 1', text: 'Estructura atómica', sub: 'Dónde están los electrones', d: 6, say: 'Tema uno. Vamos a colocar los electrones de un átomo.' },
  { t: 'formula', label: 'Energía de un fotón', f: 'E = h·ν = h·c / λ', note: 'El salto del nivel 3 al 2 del hidrógeno da luz roja de unos 658 nm (la línea Hα).', d: 10 },
  { t: 'table', head: 'Números cuánticos', rows: [['n', '1, 2, 3… (capa)'], ['l', '0 … n−1 (s, p, d, f)'], ['m_l', '−l … +l (orientación)'], ['m_s', '+½ o −½ (espín)', 'c4']], d: 12 },
  { t: 'steps', head: 'Configuración del hierro (Z = 26)', items: ['Orden: 1s 2s 2p 3s 3p 4s 3d', '1s² 2s² 2p⁶ 3s² 3p⁶ = 18 e⁻ = [Ar]', 'Faltan 8: 4s² 3d⁶', 'Hund: 4 electrones desapareados'], d: 16, try: 2, tryq: '¿Qué subcapa se llena antes, la 4s o la 3d?' },
  { t: 'text', head: 'Al quitar electrones', body: 'En el Fe³⁺ se quitan primero los dos 4s y luego uno 3d: [Ar] 3d⁵, con 5 desapareados.', d: 9 },
  { t: 'end', items: ['Aufbau: n + l menor primero', 'Pauli: dos e⁻ por orbital', 'Hund: desapareados primero'], d: 7 } ],
  { after: 2, q: '¿Qué conjunto es imposible?', o: ['(2, 1, 2, ½)', '(2, 1, −1, −½)', '(3, 2, 0, ½)', '(1, 0, 0, −½)'], a: 0, why: 'Con l = 1, m_l solo puede ser −1, 0 o 1.' }),
R('q-t2-periodica', 2, 'Tabla periódica', 'Tendencias de la tabla', [
  { t: 'title', kick: 'TEMA 2', text: 'La tabla periódica', sub: 'Todo tiene un porqué', d: 6, say: 'Tema dos. Las propiedades cambian con un patrón.' },
  { t: 'table', head: 'Hacia la derecha en un periodo', rows: [['Carga nuclear efectiva', 'aumenta'], ['Radio', 'disminuye', 'c4'], ['Energía de ionización', 'aumenta'], ['Electronegatividad', 'aumenta']], d: 12 },
  { t: 'curve', head: 'Energía de ionización (Z = 1 a 20)', fns: [{ fn: function (t) { var EI = [13.6, 24.6, 5.4, 9.3, 8.3, 11.3, 14.5, 13.6, 17.4, 21.6, 5.1, 7.6, 6.0, 8.2, 10.5, 10.4, 13.0, 15.8, 4.3, 6.1]; var i = Math.min(19, Math.floor(t * 19.99)); return EI[i] / 25; }, c: 'acc', w: 3.5 }], ymax: 1.05, d: 11, cap: 'Picos en los gases nobles y caídas en los alcalinos.' },
  { t: 'steps', head: 'Ordena Na, Mg y Cl por radio', items: ['Mismo periodo (3)', 'Más protones → más atracción', 'Radio: Na > Mg > Cl'], d: 12, try: 1, tryq: '¿Quién atrae más a sus electrones?' },
  { t: 'end', items: ['Radio: ↙ crece', 'EI y EN: ↗ crecen', 'Aniones mayores que su átomo'], d: 7 } ],
  { after: 2, q: '¿Qué es mayor, O²⁻ o F⁻?', o: ['O²⁻', 'F⁻', 'Iguales', 'Depende'], a: 0, why: 'Mismos electrones y un protón menos.' }),
R('q-t3-enlace', 3, 'Enlace químico', 'Formas de las moléculas', [
  { t: 'title', kick: 'TEMA 3', text: 'Enlace químico', sub: 'Por qué el agua es angular', d: 6, say: 'Tema tres. Los pares de electrones se repelen y deciden la forma.' },
  { t: 'table', head: 'TRPECV', rows: [['2 pares', 'lineal 180°'], ['3 pares', 'trigonal 120°'], ['4 pares', 'tetraédrica 109,5°'], ['4 con 1 solitario', 'piramidal (NH₃)', 'c4'], ['4 con 2 solitarios', 'angular (H₂O)', 'c4']], d: 13 },
  { t: 'steps', head: '¿Por qué el CS₂ es líquido y el CO₂ gas?', items: ['Ambos lineales y apolares', 'Solo fuerzas de dispersión', 'El S es más grande y polarizable', 'Más dispersión → CS₂ líquido'], d: 15, try: 2, tryq: '¿Qué fuerza queda en moléculas apolares?' },
  { t: 'formula', label: 'Energía reticular', f: 'U ∝ q₁·q₂ / (r₊ + r₋)', note: 'Más carga y menos tamaño: más dura y mayor punto de fusión.', d: 9 },
  { t: 'end', items: ['Geometría: cuenta pares', 'Polar si no se anulan', 'Puente de H: N, O, F con H'], d: 7 } ],
  { after: 2, q: 'El NH₃ es…', o: ['piramidal', 'trigonal plano', 'tetraédrico', 'lineal'], a: 0, why: 'Un par solitario y tres enlazantes.' }),
R('q-t4-hess', 4, 'Termoquímica', 'Calor de las reacciones', [
  { t: 'title', kick: 'TEMA 4', text: 'Termoquímica', sub: 'La bombona de butano', d: 6, say: 'Tema cuatro. Cuánto calor da una reacción.' },
  { t: 'formula', label: 'Con entalpías de formación', f: 'ΔH° = Σ ΔH°f(prod) − Σ ΔH°f(reac)', note: 'Los elementos en estado estándar valen 0.', d: 10 },
  { t: 'steps', head: 'Combustión del butano', items: ['C₄H₁₀ + 13/2 O₂ → 4CO₂ + 5H₂O', '4(−393,5) + 5(−285,8) − (−125,6)', 'ΔH = −2877 kJ/mol', 'Bombona 12,5 kg: 6,2·10⁵ kJ'], d: 16, try: 2, tryq: '¿Qué valor de ΔHf tiene el O₂?' },
  { t: 'text', head: 'Ley de Hess', body: 'La entalpía no depende del camino: puedes sumar reacciones como ecuaciones, dándoles la vuelta (cambia el signo) o multiplicándolas.', d: 10 },
  { t: 'end', items: ['ΔH < 0: exotérmica', 'Hess: suma reacciones', 'Enlaces: rotos − formados'], d: 7 } ],
  { after: 2, q: 'Si inviertes una reacción, ΔH…', o: ['cambia de signo', 'no cambia', 'se duplica', 'se hace cero'], a: 0, why: 'El camino inverso tiene el calor opuesto.' }),
R('q-t5-gibbs', 5, 'Espontaneidad', 'Energía libre de Gibbs', [
  { t: 'title', kick: 'TEMA 5', text: 'Espontaneidad', sub: 'ΔG decide', d: 6, say: 'Tema cinco. ¿Ocurre la reacción por sí sola?' },
  { t: 'formula', label: 'Gibbs', f: 'ΔG = ΔH − T·ΔS', note: 'Espontánea si ΔG < 0. Pasa ΔS a kJ/K.', d: 10 },
  { t: 'curve', head: 'ΔG de la caliza frente a T', fns: [{ fn: function (t) { var T = t * 1600; return (178.3 - T * .1605) / 200 + .5; }, c: 'acc', w: 3.5 }], ymax: 1.4, readout: function (u) { var T = Math.min(1, u) * 1600; return 'T = ' + nf(T, 0) + ' K → ΔG = ' + nf(178.3 - T * .1605, 1) + ' kJ'; }, d: 11, cap: 'Cruza el cero a unos 1111 K.' },
  { t: 'steps', head: 'CaCO₃ → CaO + CO₂', items: ['ΔH = +178,3 kJ, ΔS = +160,5 J/K', 'A 298 K: ΔG = 178,3 − 298·0,1605', 'ΔG = +130,5 kJ: no espontánea', 'T = ΔH/ΔS ≈ 1111 K'], d: 15, try: 3, tryq: '¿A qué temperatura ΔG = 0?' },
  { t: 'end', items: ['ΔG < 0 espontánea', 'T = ΔH/ΔS', 'Espontánea ≠ rápida'], d: 7 } ],
  { after: 3, q: 'ΔH < 0 y ΔS > 0: la reacción es…', o: ['siempre espontánea', 'nunca', 'solo a T alta', 'solo a T baja'], a: 0, why: 'Los dos términos hacen ΔG negativa.' }),
R('q-t6-cinetica', 6, 'Cinética', 'Velocidad de reacción', [
  { t: 'title', kick: 'TEMA 6', text: 'Cinética química', sub: 'Lo rápido que ocurre', d: 6, say: 'Tema seis. Cómo de rápida es una reacción y de qué depende.' },
  { t: 'formula', label: 'Ecuación de velocidad', f: 'v = k·[A]^α·[B]^β', note: 'Los órdenes se miden, no se copian de la ecuación.', d: 10 },
  { t: 'steps', head: 'Orden a partir de datos', items: ['Exp. 1 → 2: [NO] ×2', 'La velocidad ×4', '2ⁿ = 4 → n = 2', 'Orden 2 respecto de NO'], d: 13, try: 2, tryq: '¿Qué exponente da 4 al duplicar?' },
  { t: 'curve', head: 'Primer orden: semivida constante', fns: [{ fn: function (t) { return Math.exp(-3 * t); }, c: 'acc', w: 3.5 }], ymax: 1.05, d: 10, cap: 'Cada semivida queda la mitad.' },
  { t: 'formula', label: 'Arrhenius', f: 'k = A·e^(−Ea/RT)', note: '10 °C más con Ea = 50 kJ/mol: k casi se duplica.', d: 9 },
  { t: 'end', items: ['Órdenes experimentales', 'Catalizador: baja Ea', 'No cambia ΔH ni K'], d: 7 } ],
  { after: 2, q: 'Al duplicar [A] en orden 1, v…', o: ['se duplica', 'se cuadruplica', 'no cambia', 'se divide entre 2'], a: 0, why: 'v ∝ [A].' }),
R('q-t7-equilibrio', 7, 'Equilibrio', 'Equilibrio químico', [
  { t: 'title', kick: 'TEMA 7', text: 'Equilibrio químico', sub: 'Dos reacciones a la vez', d: 6, say: 'Tema siete. En el equilibrio la reacción sigue, en los dos sentidos.' },
  { t: 'formula', label: 'Constante', f: 'Kc = [C]^c[D]^d / [A]^a[B]^b', note: 'Sólidos y líquidos puros no entran.', f2: 'Kp = Kc·(RT)^Δn', d: 11 },
  { t: 'steps', head: 'H₂ + I₂ ⇌ 2HI, Kc = 50', items: ['Inicio: 1 M de H₂ y de I₂', 'Equilibrio: 1 − x, 1 − x, 2x', '2x/(1 − x) = √50', 'x = 0,78 → [HI] = 1,56 M'], d: 15, try: 2, tryq: '¿Cómo quedan las concentraciones en el equilibrio?' },
  { t: 'table', head: 'Le Chatelier', rows: [['Añadir reactivo', '→ productos'], ['Subir P', 'menos moles de gas'], ['Subir T', 'sentido endotérmico', 'c4'], ['Catalizador', 'no desplaza']], d: 12 },
  { t: 'end', items: ['Q < K: hacia productos', 'Solo T cambia K', 'Δn: solo gases'], d: 7 } ],
  { after: 3, q: '¿Qué cambia el valor de K?', o: ['la temperatura', 'la presión', 'un catalizador', 'la concentración'], a: 0, why: 'Lo demás solo desplaza.' }),
R('q-t8-solubilidad', 8, 'Solubilidad', 'Precipitados', [
  { t: 'title', kick: 'TEMA 8', text: 'Solubilidad', sub: 'La cal del hervidor', d: 6, say: 'Tema ocho. Cuándo se forma un sólido en una disolución.' },
  { t: 'formula', label: 'Producto de solubilidad', f: 'AgCl ⇌ Ag⁺ + Cl⁻   Ks = s²', note: 'CaF₂: Ks = s·(2s)² = 4s³.', d: 10 },
  { t: 'steps', head: '¿Precipita el PbI₂?', items: ['Mezcla 50 + 50 mL: se diluye a la mitad', '[Pb²⁺] = 2·10⁻³, [I⁻] = 4·10⁻³', 'Q = 2·10⁻³·(4·10⁻³)² = 3,2·10⁻⁸', 'Q > Ks = 7,1·10⁻⁹: precipita'], d: 16, try: 0, tryq: '¿Qué pasa con las concentraciones al mezclar?' },
  { t: 'text', head: 'Ion común', body: 'Añadir Cl⁻ a una disolución de AgCl la hace mucho menos soluble: con 0,1 M de NaCl, la solubilidad baja de 1,3·10⁻⁵ a 1,8·10⁻⁹ M.', d: 10 },
  { t: 'end', items: ['Q > Ks: precipita', 'Diluye al mezclar', 'Ion común: menos soluble'], d: 7 } ],
  { after: 2, q: 'Para Ag₂CrO₄, Ks =', o: ['4s³', 's²', '2s²', '27s⁴'], a: 0, why: '(2s)²·s.' }),
R('q-t9-acidobase', 9, 'Ácidos y bases', 'pH paso a paso', [
  { t: 'title', kick: 'TEMA 9', text: 'Ácidos y bases', sub: 'Del limón a la lejía', d: 6, say: 'Tema nueve. Calculamos el pH.' },
  { t: 'formula', label: 'pH', f: 'pH = −log[H₃O⁺]', note: 'pH + pOH = 14 a 25 °C.', d: 9 },
  { t: 'steps', head: 'Ácido fórmico 0,1 M (Ka = 1,8·10⁻⁴)', items: ['HCOOH ⇌ HCOO⁻ + H₃O⁺', 'x² / (0,1 − x) = 1,8·10⁻⁴', 'x = 4,15·10⁻³ M', 'pH = 2,38 · α = 4,2 %'], d: 15, try: 1, tryq: '¿Puedes suponer que se disocia todo?' },
  { t: 'table', head: 'Hidrólisis de sales', rows: [['NaCl', 'neutra'], ['CH₃COONa', 'básica', 'c4'], ['NH₄Cl', 'ácida'], ['NaHCO₃', 'anfótero']], d: 11 },
  { t: 'end', items: ['Débil: resuelve el equilibrio', 'Ka·Kb = Kw', 'Equivalencia ≠ pH 7'], d: 7 } ],
  { after: 2, q: 'pH de NaOH 0,01 M', o: ['12', '2', '10', '7'], a: 0, why: 'pOH = 2.' }),
R('q-t10-redox', 10, 'Redox', 'Ajustar una redox', [
  { t: 'title', kick: 'TEMA 10', text: 'Reacciones redox', sub: 'Electrones que viajan', d: 6, say: 'Tema diez. Un reactivo pierde electrones y otro los gana.' },
  { t: 'table', head: 'Quién es quién', rows: [['Oxidación', 'pierde e⁻, sube n.º ox.'], ['Reducción', 'gana e⁻, baja n.º ox.'], ['Oxidante', 'se reduce', 'c4'], ['Reductor', 'se oxida']], d: 11 },
  { t: 'steps', head: 'Cu + HNO₃ (ion-electrón)', items: ['Cu → Cu²⁺ + 2e⁻ (×3)', 'NO₃⁻ + 4H⁺ + 3e⁻ → NO + 2H₂O (×2)', 'Suma: 3Cu + 2NO₃⁻ + 8H⁺ → …', '3Cu + 8HNO₃ → 3Cu(NO₃)₂ + 2NO + 4H₂O'], d: 17, try: 1, tryq: '¿Con qué ajustas el oxígeno en medio ácido?' },
  { t: 'formula', label: 'Valoración con permanganato', f: 'MnO₄⁻ + 5Fe²⁺ + 8H⁺ → Mn²⁺ + 5Fe³⁺ + 4H₂O', note: 'Viraje a rosa con el primer exceso.', d: 10 },
  { t: 'end', items: ['O con H₂O, H con H⁺', 'Iguala electrones', 'Comprueba cargas'], d: 7 } ],
  { after: 2, q: 'En K₂Cr₂O₇ el cromo es…', o: ['+6', '+3', '+7', '+12'], a: 0, why: '2 + 2x − 14 = 0.' }),
R('q-t11-pilas', 11, 'Electroquímica', 'Pilas y electrólisis', [
  { t: 'title', kick: 'TEMA 11', text: 'Electroquímica', sub: 'Electricidad y reacciones', d: 6, say: 'Tema once. Una pila convierte una redox en corriente.' },
  { t: 'formula', label: 'Fuerza electromotriz', f: 'E° = E°cátodo − E°ánodo', note: 'Daniell: 0,34 − (−0,76) = 1,10 V.', f2: 'ΔG° = −n·F·E°', d: 11 },
  { t: 'table', head: 'Pila frente a cuba', rows: [['Pila', 'ánodo −, espontánea'], ['Electrólisis', 'ánodo +, forzada', 'c4'], ['En los dos', 'ánodo = oxidación']], d: 10 },
  { t: 'steps', head: 'Cobrear con 2 A durante 1 h', items: ['Q = I·t = 7200 C', 'n(e⁻) = 7200 / 96 485 = 0,0746 mol', 'Cu²⁺ + 2e⁻ → Cu: 0,0373 mol', 'm = 2,37 g'], d: 15, try: 2, tryq: '¿Cuántos electrones necesita cada Cu²⁺?' },
  { t: 'end', items: ['Mayor E°: cátodo', 'Ánodo de sacrificio: más reductor', 'm = I·t·M / (n·F)'], d: 7 } ],
  { after: 1, q: 'Para proteger el hierro (−0,44 V) sirve…', o: ['Zn (−0,76 V)', 'Cu (+0,34 V)', 'Ag (+0,80 V)', 'ninguno'], a: 0, why: 'Debe oxidarse antes que el hierro.' }),
R('q-t12-organica', 12, 'Química orgánica', 'La química del carbono', [
  { t: 'title', kick: 'TEMA 12', text: 'Química orgánica', sub: 'Millones de compuestos', d: 6, say: 'Tema doce. El carbono forma cadenas y familias de compuestos.' },
  { t: 'table', head: 'Grupos funcionales', rows: [['–OH', 'alcohol (-ol)'], ['–CHO', 'aldehído (-al)'], ['–CO–', 'cetona (-ona)'], ['–COOH', 'ácido (-oico)', 'c4'], ['–COO–', 'éster']], d: 12 },
  { t: 'steps', head: 'Propeno + HBr', items: ['Adición al doble enlace', 'Markovnikov: H al C con más H', 'Br al carbono central', 'CH₃–CHBr–CH₃: 2-bromopropano'], d: 14, try: 1, tryq: '¿A qué carbono va el hidrógeno?' },
  { t: 'text', head: 'Polímeros', body: 'De adición: el polietileno y el PVC. De condensación, soltando agua: el PET de las botellas y el nailon.', d: 9 },
  { t: 'end', items: ['Grupo funcional = familia', 'Isómeros: misma fórmula', 'Adición, sustitución, eliminación, condensación'], d: 7 } ],
  { after: 2, q: 'Etanol + ácido acético dan…', o: ['un éster', 'una cetona', 'un alqueno', 'un aldehído'], a: 0, why: 'Esterificación con pérdida de agua.' })
];
})();
