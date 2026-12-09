/* Reels de Física y Química (2.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('fq2-t1-metodo', 1, 'La medida', 'Medir es comparar', [
  { t: 'title', kick: 'TEMA 1', text: 'La medida', sub: 'Método y unidades', d: 6, say: 'Tema uno. La ciencia y la medida.' },
  { t: 'table', head: 'SI', rows: [['Longitud', 'm'], ['Masa', 'kg'], ['Tiempo', 's']], d: 10, try: 1, tryq: '¿72 km/h en m/s?' },
  { t: 'text', head: 'Error', body: 'Repite la medida y haz la media.', d: 8 },
  E(['Unidad siempre', 'Factores de conversión', 'Seguridad en el laboratorio']) ],
  { after: 2, q: '¿72 km/h en m/s?', o: ['20', '72', '7,2', '200'], a: 0, why: '72 · 1000 / 3600.' }),
R('fq2-t2-materia', 2, 'Materia', 'Partículas en movimiento', [
  { t: 'title', kick: 'TEMA 2', text: 'Materia', sub: 'Estados y gases', d: 6, say: 'Tema dos. La materia, sus estados y los gases.' },
  { t: 'table', head: 'Leyes de los gases', rows: [['Boyle', 'P·V = cte'], ['Charles', 'V/T = cte'], ['Gay-Lussac', 'P/T = cte']], d: 10, try: 1, tryq: '¿20 °C en kelvin?' },
  { t: 'text', head: 'Cambios de estado', body: 'La temperatura no cambia mientras dura el cambio.', d: 8 },
  E(['d = m / V', 'Siempre en kelvin', 'Evaporación ≠ ebullición']) ],
  { after: 2, q: '¿20 °C en kelvin?', o: ['293 K', '253 K', '20 K', '68 K'], a: 0, why: '20 + 273.' }),
R('fq2-t3-mezclas', 3, 'Mezclas', 'Separar lo que se junta', [
  { t: 'title', kick: 'TEMA 3', text: 'Sustancias y mezclas', sub: 'disoluciones y separación', d: 6, say: 'Tema tres. Sustancias puras, mezclas y disoluciones.' },
  { t: 'table', head: 'Clasificar', rows: [['Sustancia pura', 'elemento o compuesto'], ['Homogénea', 'disolución: agua de mar', 'c2'], ['Heterogénea', 'se ven las partes', 'c5']], d: 10 },
  { t: 'text', head: 'Concentración', body: 'Gramos de soluto entre litros de disolución: 30 g en 0,5 L son 60 g/L.', d: 9, try: 1, tryq: '¿Cómo separas agua y aceite?' },
  { t: 'text', head: 'Salinas', body: 'En San Pedro del Pinatar se obtiene sal evaporando el agua: cristalización.', d: 9 },
  E(['Pura o mezcla', 'g/L', 'Un método por propiedad']) ],
  { after: 2, q: 'El agua del grifo es…', o: ['una mezcla homogénea', 'una sustancia pura', 'un elemento', 'una mezcla heterogénea'], a: 0, why: 'Lleva sales disueltas.' }),
R('fq2-t4-atomo', 4, 'Átomo', 'Dentro del átomo', [
  { t: 'title', kick: 'TEMA 4', text: 'El átomo', sub: 'y el sistema periódico', d: 6, say: 'Tema cuatro. El átomo y la tabla periódica.' },
  { t: 'table', head: 'Partículas', rows: [['Protones', 'Z'], ['Neutrones', 'A − Z', 'c2'], ['Electrones', 'Z si es neutro']], d: 10 },
  { t: 'text', head: 'Modelos', body: 'Dalton, Thomson, Rutherford, Bohr y los orbitales.', d: 8, try: 1, tryq: '¿Quién descubrió el núcleo?' },
  { t: 'text', head: 'Tabla', body: 'Periodos: capas. Grupos: electrones de valencia.', d: 8 },
  E(['Z y A', 'Isótopos e iones', 'Moeller']) ],
  { after: 2, q: 'El núcleo atómico lo descubrió…', o: ['Dalton', 'Rutherford', 'Thomson', 'Bohr'], a: 1, why: 'Con la lámina de oro, en 1911.' }),
R('fq2-t5-reacciones', 5, 'Reacciones', 'Átomos que se reordenan', [
  { t: 'title', kick: 'TEMA 5', text: 'Reacciones químicas', sub: 'ajuste y velocidad', d: 6, say: 'Tema cinco. Las reacciones químicas.' },
  { t: 'text', head: 'Lavoisier', body: 'La masa se conserva: ajusta con coeficientes.', d: 8, try: 1, tryq: '¿Qué hace un catalizador?' },
  { t: 'table', head: 'Más rápida si…', rows: [['sube T', 'choques más fuertes'], ['más concentración', 'más choques', 'c2'], ['troceado', 'más superficie']], d: 10 },
  { t: 'text', head: 'Energía', body: 'Exotérmica desprende; endotérmica absorbe.', d: 7 },
  E(['Ajustar', 'Colisiones', 'Catalizador']) ],
  { after: 1, q: 'Un catalizador…', o: ['se gasta', 'acelera sin gastarse', 'cambia los productos', 'enfría'], a: 1, why: 'Baja la energía de activación.' }),
R('fq2-t6-mrua', 6, 'Movimiento', 'Rápido y más rápido', [
  { t: 'title', kick: 'TEMA 6', text: 'MRU y MRUA', sub: 'el movimiento', d: 6, say: 'Tema seis. El movimiento rectilíneo.' },
  { t: 'text', head: 'Unidades', body: 'Para pasar de km/h a m/s, divide entre 3,6.', d: 8, try: 1, tryq: '¿Cuántos m/s son 72 km/h?' },
  { t: 'table', head: 'Ecuaciones', rows: [['MRU', 'x = x₀ + v·t'], ['MRUA', 'v = v₀ + a·t', 'c4']], d: 9 },
  { t: 'text', head: 'Gráficas', body: 'En v-t, la pendiente es la aceleración.', d: 7 },
  E(['Pasa al SI', 'Elige la ecuación', 'Signo al frenar']) ],
  { after: 1, q: '72 km/h son…', o: ['7,2 m/s', '20 m/s', '259 m/s', '36 m/s'], a: 1, why: '72 entre 3,6.' }),
R('fq2-t7-fuerzas', 7, 'Fuerzas', 'Empujar y deformar', [
  { t: 'title', kick: 'TEMA 7', text: 'Fuerzas', sub: 'Hooke y peso', d: 6, say: 'Tema siete. Las fuerzas y sus efectos.' },
  { t: 'table', head: 'Fórmulas', rows: [['Hooke', 'F = k·Δl'], ['Peso', 'P = m·g']], d: 10, try: 1, tryq: '¿Unidad de fuerza?' },
  { t: 'text', head: 'Masa y peso', body: 'La masa no cambia en la Luna; el peso sí.', d: 8 },
  E(['Fuerzas = vectores', 'Opuestas se restan', 'Dinamómetro']) ],
  { after: 2, q: '¿Unidad de fuerza?', o: ['newton', 'kilogramo', 'julio', 'vatio'], a: 0, why: 'N.' }),
R('fq2-t8-energia', 8, 'Energía', 'Transformar sin perder', [
  { t: 'title', kick: 'TEMA 8', text: 'Energía y calor', sub: 'trabajo y potencia', d: 6, say: 'Tema ocho. La energía.' },
  { t: 'table', head: 'Energías', rows: [['Cinética', '½·m·v²', 'c2'], ['Potencial', 'm·g·h', 'c4'], ['Calor', 'm·c·ΔT', 'c5']], d: 10 },
  { t: 'text', head: 'Conservación', body: 'Sin rozamiento, la energía mecánica se mantiene.', d: 8, try: 1, tryq: '¿Qué pasa con Ec si la velocidad se duplica?' },
  { t: 'text', head: 'Fuentes', body: 'Murcia tiene mucho sol: energía fotovoltaica.', d: 7 },
  E(['Julios', 'Se transforma', 'Ahorra energía']) ],
  { after: 2, q: 'Si la velocidad se duplica, Ec…', o: ['se duplica', 'se multiplica por 4', 'no cambia', 'se reduce'], a: 1, why: 'Depende de v al cuadrado.' }),
R('fq2-t9-luz', 9, 'Luz', 'Rebota y se tuerce', [
  { t: 'title', kick: 'TEMA 9', text: 'La luz', sub: 'reflexión, refracción y color', d: 6, say: 'Tema nueve. La luz.' },
  { t: 'text', head: 'En línea recta', body: 'A unos 300 000 km/s. Por eso hay sombras y eclipses.', d: 8 },
  { t: 'table', head: 'Fenómenos', rows: [['Reflexión', 'rebota: espejo'], ['Refracción', 'se desvía: lápiz roto', 'c4'], ['Dispersión', 'colores: arcoíris', 'c5']], d: 10 },
  { t: 'text', head: 'Color', body: 'Vemos el color que el objeto refleja. El negro lo absorbe casi todo.', d: 9, try: 1, tryq: '¿Por qué se calienta más la ropa negra?' },
  E(['Línea recta', 'Reflexión y refracción', 'Protégete del UV']) ],
  { after: 2, q: 'En la reflexión, el ángulo reflejado es…', o: ['igual al de incidencia', 'el doble', 'siempre 90°', 'la mitad'], a: 0, why: 'Medidos desde la normal.' }),
R('fq2-t10-sonido', 10, 'Sonido', 'Vibraciones que viajan', [
  { t: 'title', kick: 'TEMA 10', text: 'El sonido', sub: 'tono, intensidad y timbre', d: 6, say: 'Tema diez. El sonido.' },
  { t: 'text', head: 'Necesita un medio', body: 'En el aire, unos 340 m/s. En el vacío no hay sonido.', d: 8 },
  { t: 'table', head: 'Cualidades', rows: [['Tono', 'frecuencia, Hz'], ['Intensidad', 'amplitud, dB', 'c2'], ['Timbre', 'forma de la onda', 'c5']], d: 10 },
  { t: 'text', head: 'Eco', body: 'Va y vuelve: la distancia es v · t / 2.', d: 9, try: 1, tryq: '¿A qué distancia está la tormenta si el trueno tarda 6 s?' },
  E(['Onda mecánica', 'Hz y dB', 'Cuida tus oídos']) ],
  { after: 2, q: 'El tono depende de…', o: ['la frecuencia', 'la amplitud', 'el timbre', 'el medio'], a: 0, why: 'Agudo o grave.' }),
R('fq2-t11-electricidad', 11, 'Electricidad', 'Cargas en marcha', [
  { t: 'title', kick: 'TEMA 11', text: 'Electricidad', sub: 'Ohm y circuitos', d: 6, say: 'Tema once. La electricidad.' },
  { t: 'table', head: 'Magnitudes', rows: [['V', 'voltios'], ['I', 'amperios'], ['R', 'ohmios']], d: 10, try: 1, tryq: '¿Ley de Ohm?' },
  { t: 'text', head: 'Serie o paralelo', body: 'En casa, paralelo: si se funde una bombilla, las demás siguen.', d: 8 },
  E(['Amperímetro en serie', 'kWh en la factura', 'Seguridad']) ],
  { after: 2, q: '¿Ley de Ohm?', o: ['V = I · R', 'P = V · I', 'E = P · t', 'F = k · Δl'], a: 0, why: 'Voltaje = intensidad × resistencia.' }),
R('fq2-t12-acidos', 12, 'Ácidos', 'pH y fuego', [
  { t: 'title', kick: 'TEMA 12', text: 'Ácidos, bases', sub: 'y combustiones', d: 6, say: 'Tema doce. Ácidos, bases y combustiones.' },
  { t: 'table', head: 'pH', rows: [['< 7', 'ácido', 'c4'], ['7', 'neutro'], ['> 7', 'básico', 'c2']], d: 9, try: 1, tryq: '¿Qué se forma al neutralizar?' },
  { t: 'text', head: 'Neutralización', body: 'Ácido más base da sal y agua.', d: 7 },
  { t: 'text', head: 'Combustión', body: 'Libera energía y CO₂; si falta oxígeno, CO tóxico.', d: 8 },
  E(['Escala de pH', 'Sal + agua', 'No mezcles limpiadores']) ],
  { after: 1, q: 'Ácido + base forman…', o: ['CO₂ y agua', 'sal y agua', 'oxígeno', 'solo sal'], a: 1, why: 'Neutralización.' })
];
})();
