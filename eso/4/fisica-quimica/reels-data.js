/* Reels de Física y Química (4.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('fq4-t1-atomo', 1, 'Átomo', 'Dentro del átomo', [
  { t: 'title', kick: 'TEMA 1', text: 'El átomo', sub: 'y el sistema periódico', d: 6, say: 'Tema uno. El átomo y la tabla periódica.' },
  { t: 'table', head: 'Partículas', rows: [['Protones', 'Z'], ['Neutrones', 'A − Z', 'c2'], ['Electrones', 'Z si es neutro']], d: 10 },
  { t: 'text', head: 'Modelos', body: 'Dalton, Thomson, Rutherford, Bohr y los orbitales.', d: 8, try: 1, tryq: '¿Quién descubrió el núcleo?' },
  { t: 'text', head: 'Tabla', body: 'Periodos: capas. Grupos: electrones de valencia.', d: 8 },
  E(['Z y A', 'Isótopos e iones', 'Moeller']) ],
  { after: 2, q: 'El núcleo atómico lo descubrió…', o: ['Dalton', 'Rutherford', 'Thomson', 'Bohr'], a: 1, why: 'Con la lámina de oro, en 1911.' }),
R('fq4-t2-enlace', 2, 'Enlace', 'Cómo se unen los átomos', [
  { t: 'title', kick: 'TEMA 2', text: 'El enlace químico', sub: 'y la formulación', d: 6, say: 'Tema dos. Cómo se unen los átomos.' },
  { t: 'table', head: 'Enlaces', rows: [['Iónico', 'metal + no metal'], ['Covalente', 'no metales', 'c2'], ['Metálico', 'metales', 'c5']], d: 10, try: 1, tryq: '¿Qué enlace tiene la sal común?' },
  { t: 'text', head: 'Octeto', body: 'Los átomos buscan ocho electrones en la última capa.', d: 8 },
  { t: 'text', head: 'Nombres', body: 'CO₂ es dióxido de carbono: prefijos según los átomos.', d: 8 },
  E(['Octeto', 'Tres enlaces', 'Prefijos IUPAC']) ],
  { after: 1, q: 'La sal común (NaCl) tiene enlace…', o: ['covalente', 'iónico', 'metálico', 'de hidrógeno'], a: 1, why: 'Metal más no metal.' }),
R('fq4-t3-mol', 3, 'Mol', 'Contar átomos pesando', [
  { t: 'title', kick: 'TEMA 3', text: 'El mol', sub: 'y las disoluciones', d: 6, say: 'Tema tres. El mol y las disoluciones.' },
  { t: 'text', head: 'Mol', body: '6,022 · 10²³ partículas: el número de Avogadro.', d: 8 },
  { t: 'table', head: 'Fórmulas', rows: [['Moles', 'n = m / M'], ['Molaridad', 'n / V(L)', 'c2']], d: 9, try: 1, tryq: '¿Cuántos moles hay en 36 g de agua?' },
  { t: 'text', head: 'Laboratorio', body: 'Pesar, disolver, pasar al matraz aforado y enrasar.', d: 8 },
  E(['n = m / M', 'mol/L', 'Volumen de disolución']) ],
  { after: 2, q: '36 g de agua (M = 18) son…', o: ['1 mol', '2 mol', '18 mol', '0,5 mol'], a: 1, why: '36 entre 18.' }),
R('fq4-t4-carbono', 4, 'Carbono', 'La química de la vida', [
  { t: 'title', kick: 'TEMA 4', text: 'La química del carbono', sub: 'hidrocarburos y grupos', d: 6, say: 'Tema cuatro. La química del carbono.' },
  { t: 'text', head: 'Cuatro enlaces', body: 'El carbono forma cadenas, ramas y anillos.', d: 8 },
  { t: 'table', head: 'Hidrocarburos', rows: [['-ano', 'simples'], ['-eno', 'doble', 'c2'], ['-ino', 'triple', 'c4']], d: 9, try: 1, tryq: '¿Cuántos carbonos indica but-?' },
  { t: 'text', head: 'Grupos', body: 'Alcohol -OH, ácido -COOH, cetona C=O.', d: 8 },
  E(['Met, et, prop, but', 'Alcanos CₙH₂ₙ₊₂', 'Grupo funcional']) ],
  { after: 2, q: 'El prefijo but- indica…', o: ['2 carbonos', '4 carbonos', '3 carbonos', '5 carbonos'], a: 1, why: 'Butano: C₄H₁₀.' }),
R('fq4-t5-reacciones', 5, 'Reacciones', 'Átomos que se reordenan', [
  { t: 'title', kick: 'TEMA 5', text: 'Reacciones químicas', sub: 'ajuste y velocidad', d: 6, say: 'Tema cinco. Las reacciones químicas.' },
  { t: 'text', head: 'Lavoisier', body: 'La masa se conserva: ajusta con coeficientes.', d: 8, try: 1, tryq: '¿Qué hace un catalizador?' },
  { t: 'table', head: 'Más rápida si…', rows: [['sube T', 'choques más fuertes'], ['más concentración', 'más choques', 'c2'], ['troceado', 'más superficie']], d: 10 },
  { t: 'text', head: 'Energía', body: 'Exotérmica desprende; endotérmica absorbe.', d: 7 },
  E(['Ajustar', 'Colisiones', 'Catalizador']) ],
  { after: 1, q: 'Un catalizador…', o: ['se gasta', 'acelera sin gastarse', 'cambia los productos', 'enfría'], a: 1, why: 'Baja la energía de activación.' }),
R('fq4-t6-esteq', 6, 'Estequiometría', 'La receta química', [
  { t: 'title', kick: 'TEMA 6', text: 'Estequiometría', sub: 'cálculos con reacciones', d: 6, say: 'Tema seis. Cálculos con reacciones.' },
  { t: 'text', head: 'Moles', body: 'Los coeficientes son proporciones de moles.', d: 8 },
  { t: 'table', head: 'Pasos', rows: [['1', 'gramos a moles'], ['2', 'proporción', 'c2'], ['3', 'moles a gramos']], d: 9, try: 1, tryq: '¿Qué es el reactivo limitante?' },
  { t: 'text', head: 'Bocadillos', body: 'Con 10 panes y 6 lonchas solo salen 6 bocadillos.', d: 8 },
  E(['Ajusta primero', 'Pasa por moles', 'Limitante']) ],
  { after: 2, q: 'El reactivo limitante es el que…', o: ['sobra', 'se acaba primero', 'pesa más', 'es gas'], a: 1, why: 'Decide cuánto producto sale.' }),
R('fq4-t7-acidos', 7, 'Ácidos', 'pH y fuego', [
  { t: 'title', kick: 'TEMA 7', text: 'Ácidos, bases', sub: 'y combustiones', d: 6, say: 'Tema siete. Ácidos, bases y combustiones.' },
  { t: 'table', head: 'pH', rows: [['< 7', 'ácido', 'c4'], ['7', 'neutro'], ['> 7', 'básico', 'c2']], d: 9, try: 1, tryq: '¿Qué se forma al neutralizar?' },
  { t: 'text', head: 'Neutralización', body: 'Ácido más base da sal y agua.', d: 7 },
  { t: 'text', head: 'Combustión', body: 'Libera energía y CO₂; si falta oxígeno, CO tóxico.', d: 8 },
  E(['Escala de pH', 'Sal + agua', 'No mezcles limpiadores']) ],
  { after: 1, q: 'Ácido + base forman…', o: ['CO₂ y agua', 'sal y agua', 'oxígeno', 'solo sal'], a: 1, why: 'Neutralización.' }),
R('fq4-t8-mrua', 8, 'Movimiento', 'Rápido y más rápido', [
  { t: 'title', kick: 'TEMA 8', text: 'MRU y MRUA', sub: 'el movimiento', d: 6, say: 'Tema ocho. El movimiento rectilíneo.' },
  { t: 'text', head: 'Unidades', body: 'Para pasar de km/h a m/s, divide entre 3,6.', d: 8, try: 1, tryq: '¿Cuántos m/s son 72 km/h?' },
  { t: 'table', head: 'Ecuaciones', rows: [['MRU', 'x = x₀ + v·t'], ['MRUA', 'v = v₀ + a·t', 'c4']], d: 9 },
  { t: 'text', head: 'Gráficas', body: 'En v-t, la pendiente es la aceleración.', d: 7 },
  E(['Pasa al SI', 'Elige la ecuación', 'Signo al frenar']) ],
  { after: 1, q: '72 km/h son…', o: ['7,2 m/s', '20 m/s', '259 m/s', '36 m/s'], a: 1, why: '72 entre 3,6.' }),
R('fq4-t9-circular', 9, 'Circular', 'Girar y caer', [
  { t: 'title', kick: 'TEMA 9', text: 'Circular y gravitación', sub: 'MCU y caída libre', d: 6, say: 'Tema nueve. Girar y caer.' },
  { t: 'text', head: 'Caída libre', body: 'Sin aire, todo cae con 9,8 m/s².', d: 8 },
  { t: 'table', head: 'MCU', rows: [['ω', '2π / T'], ['v', 'ω · r', 'c2'], ['a', 'v² / r', 'c4']], d: 9, try: 1, tryq: '¿Qué pasa con la fuerza si la distancia se duplica?' },
  { t: 'text', head: 'Newton', body: 'F = G·M·m/d²: la misma fuerza para la manzana y la Luna.', d: 8 },
  E(['a = g', 'Aceleración al centro', 'Masa ≠ peso']) ],
  { after: 2, q: 'Al duplicar la distancia, la gravedad…', o: ['se duplica', 'se divide entre 4', 'no cambia', 'se divide entre 2'], a: 1, why: 'Inversa del cuadrado.' }),
R('fq4-t10-newton', 10, 'Fuerzas', 'Las tres leyes', [
  { t: 'title', kick: 'TEMA 10', text: 'Leyes de Newton', sub: 'fuerzas', d: 6, say: 'Tema diez. Las leyes de Newton.' },
  { t: 'table', head: 'Leyes', rows: [['1.ª', 'inercia'], ['2.ª', 'F = m·a', 'c4'], ['3.ª', 'acción y reacción', 'c2']], d: 10, try: 1, tryq: '¿Qué aceleración da 30 N a 10 kg?' },
  { t: 'text', head: 'Cinturón', body: 'Por inercia, en una frenada el cuerpo sigue hacia delante.', d: 8 },
  { t: 'text', head: 'Rozamiento', body: 'Se opone al deslizamiento: Fr = μ·N.', d: 7 },
  E(['Diagrama de fuerzas', 'ΣF = m·a', 'No se anulan']) ],
  { after: 1, q: '30 N sobre 10 kg dan…', o: ['300 m/s²', '3 m/s²', '0,3 m/s²', '30 m/s²'], a: 1, why: 'a = F/m.' }),
R('fq4-t11-presion', 11, 'Presión', 'Bucear y flotar', [
  { t: 'title', kick: 'TEMA 11', text: 'Presión y fluidos', sub: 'Pascal y Arquímedes', d: 6, say: 'Tema once. Presión y fluidos.' },
  { t: 'text', head: 'Presión', body: 'p = F/S: menos superficie, más presión.', d: 7 },
  { t: 'text', head: 'Buceo', body: 'Cada 10 m de mar, una atmósfera más.', d: 8, try: 1, tryq: '¿Cuándo flota un cuerpo?' },
  { t: 'table', head: 'Principios', rows: [['Pascal', 'prensa hidráulica'], ['Arquímedes', 'empuje', 'c6']], d: 9 },
  E(['p = d·g·h', '1 atm ≈ 101 300 Pa', 'Mar Menor: se flota mejor']) ],
  { after: 2, q: 'Un cuerpo flota si su densidad es…', o: ['mayor que la del líquido', 'menor que la del líquido', 'igual a cero', 'muy grande'], a: 1, why: 'El empuje equilibra el peso.' }),
R('fq4-t12-energia', 12, 'Energía', 'Transformar sin perder', [
  { t: 'title', kick: 'TEMA 12', text: 'Energía y calor', sub: 'trabajo y potencia', d: 6, say: 'Tema doce. La energía.' },
  { t: 'table', head: 'Energías', rows: [['Cinética', '½·m·v²', 'c2'], ['Potencial', 'm·g·h', 'c4'], ['Calor', 'm·c·ΔT', 'c5']], d: 10 },
  { t: 'text', head: 'Conservación', body: 'Sin rozamiento, la energía mecánica se mantiene.', d: 8, try: 1, tryq: '¿Qué pasa con Ec si la velocidad se duplica?' },
  { t: 'text', head: 'Fuentes', body: 'Murcia tiene mucho sol: energía fotovoltaica.', d: 7 },
  E(['Julios', 'Se transforma', 'Ahorra energía']) ],
  { after: 2, q: 'Si la velocidad se duplica, Ec…', o: ['se duplica', 'se multiplica por 4', 'no cambia', 'se reduce'], a: 1, why: 'Depende de v al cuadrado.' })
];
})();
