/* Reels de Geografía. Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
window.REELS = [
R('g-t1-espana', 1, 'España', 'España en Europa', [
  { t: 'title', kick: 'TEMA 1', text: 'España', sub: 'Organización territorial y UE', d: 6, say: 'Tema uno. Cómo se organiza el territorio español.' },
  { t: 'table', head: 'Niveles', rows: [['Municipios', 'más de 8 100'], ['Provincias', '50'], ['Comunidades', '17 + Ceuta y Melilla', 'c4']], d: 12 },
  { t: 'text', head: 'Unión Europea', body: 'España entró en 1986. La política de cohesión reparte fondos para reducir desequilibrios.', d: 10 },
  { t: 'formula', label: 'Escala', f: 'real = mapa × denominador', note: '1:50 000 → 1 cm = 500 m.', d: 10, try: 1, tryq: '2 cm a 1:25 000, ¿cuántos metros?' },
  { t: 'end', items: ['Constitución de 1978', 'Murcia: uniprovincial, 45 municipios', 'FEDER, FSE+, PAC'], d: 7 } ],
  { after: 3, q: '2 cm a escala 1:25 000 son…', o: ['500 m', '50 m', '5 km', '250 m'], a: 0, why: '50 000 cm = 500 m.' }),
R('g-t2-relieve', 2, 'Relieve', 'Meseta y cordilleras', [
  { t: 'title', kick: 'TEMA 2', text: 'El relieve', sub: 'Unidades y roquedo', d: 6, say: 'Tema dos. Cómo es y cómo se formó el relieve de España.' },
  { t: 'steps', head: 'Historia geológica', items: ['Herciniana: zócalo', 'Secundaria: sedimentos', 'Alpina: Pirineos y Béticas', 'Cuaternario: glaciares'], d: 12 },
  { t: 'table', head: 'Unidades', rows: [['Meseta', 'centro'], ['Rebordes', 'Cantábrica, Ibérico, S. Morena'], ['Exteriores', 'Pirineos, Béticas'], ['Depresiones', 'Ebro, Guadalquivir', 'c4']], d: 13, try: 1, tryq: '¿Las Béticas son reborde o exterior?' },
  { t: 'table', head: 'Roquedo', rows: [['Silíceo', 'oeste'], ['Calizo', 'Z invertida'], ['Arcilloso', 'depresiones', 'c4']], d: 10 },
  { t: 'end', items: ['Murcia: Béticas', 'Campo de Cartagena volcánico', 'Teide: 3 715 m'], d: 7 } ],
  { after: 2, q: 'La Meseta se formó en la orogenia…', o: ['herciniana', 'alpina', 'volcánica', 'cuaternaria'], a: 0, why: 'Zócalo antiguo.' }),
R('g-t3-clima', 3, 'Clima', 'Climas de España', [
  { t: 'title', kick: 'TEMA 3', text: 'El clima', sub: 'Del oceánico al subdesértico', d: 6, say: 'Tema tres. Por qué en Galicia llueve cuatro veces más que en Murcia.' },
  { t: 'text', head: 'Factores', body: 'Latitud, relieve, mar, anticiclón de las Azores, borrascas atlánticas y DANA en otoño.', d: 11 },
  { t: 'formula', label: 'Mes seco (Gaussen)', f: 'P < 2T', note: 'Murcia: siete meses secos.', d: 10, try: 1, tryq: 'Julio: 12 mm y 25 °C. ¿Es seco?' },
  { t: 'table', head: 'Dominios', rows: [['Oceánico', '> 800 mm'], ['Mediterráneo', 'verano seco'], ['Continentalizado', 'amplitud > 18 °C'], ['Seco', '< 300 mm', 'c4']], d: 13 },
  { t: 'end', items: ['Murcia: 297 mm', 'A Coruña: 1 014 mm', 'Comenta T, P, aridez y factores'], d: 7 } ],
  { after: 2, q: 'Julio con 12 mm y 25 °C es…', o: ['seco', 'húmedo', 'frío', 'imposible'], a: 0, why: '12 < 50.' }),
R('g-t4-aguas', 4, 'Aguas', 'Ríos y agua', [
  { t: 'title', kick: 'TEMA 4', text: 'Las aguas', sub: 'Vertientes y gestión', d: 6, say: 'Tema cuatro. Los ríos españoles y la gestión del agua.' },
  { t: 'table', head: 'Vertientes', rows: [['Cantábrica', 'cortos y regulares'], ['Atlántica', 'largos'], ['Mediterránea', 'cortos e irregulares', 'c4']], d: 12 },
  { t: 'steps', head: 'Regímenes', items: ['Pluvial oceánico: invierno', 'Nival: primavera', 'Mediterráneo: otoño y estiaje'], d: 11 },
  { t: 'text', head: 'Segura', body: 'Embalses, trasvase Tajo-Segura desde 1979, desalación y reutilización.', d: 11, try: 1, tryq: '¿Qué causa la eutrofización del Mar Menor?' },
  { t: 'end', items: ['Ramblas', 'Acuíferos', 'Ley del Mar Menor (2022)'], d: 7 } ],
  { after: 3, q: 'El Ebro desemboca en…', o: ['el Mediterráneo', 'el Atlántico', 'el Cantábrico', 'una laguna'], a: 0, why: 'Vertiente mediterránea.' }),
R('g-t5-vegetacion', 5, 'Vegetación', 'Paisajes vegetales', [
  { t: 'title', kick: 'TEMA 5', text: 'Vegetación', sub: 'Del hayedo al espartal', d: 6, say: 'Tema cinco. La vegetación y los paisajes naturales.' },
  { t: 'table', head: 'Formaciones', rows: [['Oceánica', 'haya, roble'], ['Mediterránea', 'encina, alcornoque'], ['Degradada', 'maquia, garriga'], ['Canaria', 'laurisilva', 'c4']], d: 13 },
  { t: 'steps', head: 'Cliserie', items: ['Basal', 'Montano', 'Subalpino', 'Alpino', 'Nival'], d: 11 },
  { t: 'text', head: 'Protección', body: '16 parques nacionales y Red Natura 2000. En Murcia, Sierra Espuña, Calblanque y San Pedro.', d: 10, try: 1, tryq: '¿Quién reforestó Sierra Espuña?' },
  { t: 'end', items: ['Clima → vegetación', 'Acción humana', 'Biodiversidad'], d: 7 } ],
  { after: 1, q: 'La encina es…', o: ['perennifolia', 'caducifolia', 'de ribera', 'canaria'], a: 0, why: 'Hoja dura todo el año.' }),
R('g-t6-riesgos', 6, 'Riesgos', 'Riesgos y sostenibilidad', [
  { t: 'title', kick: 'TEMA 6', text: 'Riesgos', sub: 'Naturaleza y sociedad', d: 6, say: 'Tema seis. Riesgos naturales y problemas ambientales.' },
  { t: 'formula', label: 'Riesgo', f: 'peligro × exposición × vulnerabilidad', note: 'La prevención baja el riesgo.', d: 11 },
  { t: 'table', head: 'En Murcia', rows: [['Inundaciones', 'Santa Teresa 1879, DANA 2019'], ['Terremoto', 'Lorca 2011'], ['Sequía', 'estructural', 'c4']], d: 12, try: 1, tryq: '¿Qué componente reduce no construir en ramblas?' },
  { t: 'steps', head: 'Cambio climático', items: ['Más calor', 'Más extremos', 'Mitigar: emisiones', 'Adaptar: agua y ciudad'], d: 12 },
  { t: 'end', items: ['Desertificación', 'Desarrollo sostenible', 'ODS 2030'], d: 7 } ],
  { after: 2, q: 'No construir en zonas inundables reduce…', o: ['la exposición', 'el peligro', 'la lluvia', 'el caudal'], a: 0, why: 'Menos bienes expuestos.' }),
R('g-t7-poblacion', 7, 'Población', 'Natalidad y envejecimiento', [
  { t: 'title', kick: 'TEMA 7', text: 'Población', sub: 'Tasas y pirámides', d: 6, say: 'Tema siete. Cómo crece y envejece la población española.' },
  { t: 'formula', label: 'Tasa de natalidad', f: 'nacimientos / población × 1 000', note: 'Crecimiento natural = TBN − TBM.', d: 10 },
  { t: 'table', head: 'España 2024 (INE)', rows: [['Nacimientos', '318 005'], ['Hijos por mujer', '1,10'], ['Esperanza de vida', '84 años', 'c4']], d: 12 },
  { t: 'steps', head: 'Pirámides', items: ['Progresiva: base ancha', 'Estacionaria', 'Regresiva: base estrecha'], d: 11, try: 2, tryq: '¿Qué tipo es la española?' },
  { t: 'end', items: ['Transición demográfica', 'Envejecimiento', 'Murcia: más joven'], d: 7 } ],
  { after: 3, q: 'La pirámide española actual es…', o: ['regresiva', 'progresiva', 'estacionaria', 'triangular'], a: 0, why: 'Base estrecha, envejecida.' }),
R('g-t8-migraciones', 8, 'Migraciones', 'Del éxodo a la inmigración', [
  { t: 'title', kick: 'TEMA 8', text: 'Migraciones', sub: 'Y distribución', d: 6, say: 'Tema ocho. De país de emigrantes a país de inmigración.' },
  { t: 'steps', head: 'Etapas', items: ['América: hasta 1930', 'Éxodo rural: 1950-1975', 'Europa: 1960-1975', 'Inmigración: desde 2000'], d: 13 },
  { t: 'formula', label: 'Densidad', f: 'habitantes / km²', note: 'España ≈ 97 hab/km².', d: 10, try: 1, tryq: '3 200 hab en 640 km²: ¿densidad?' },
  { t: 'text', head: 'España vaciada', body: 'Zonas del interior con menos de 10 hab/km²: envejecimiento y falta de servicios.', d: 10 },
  { t: 'end', items: ['Litoral y Madrid: densos', 'Interior: vacío', 'Murcia: inmigración agraria'], d: 7 } ],
  { after: 2, q: '3 200 hab en 640 km² son…', o: ['5 hab/km²', '50 hab/km²', '0,2 hab/km²', '200 hab/km²'], a: 0, why: '3 200 / 640.' }),
R('g-t9-urbano', 9, 'Ciudad', 'El plano urbano', [
  { t: 'title', kick: 'TEMA 9', text: 'La ciudad', sub: 'Morfología y sistema urbano', d: 6, say: 'Tema nueve. Cómo leer una ciudad.' },
  { t: 'table', head: 'Planos', rows: [['Irregular', 'casco medieval'], ['Ortogonal', 'ensanche'], ['Radiocéntrico', 'en torno a un centro', 'c4']], d: 12 },
  { t: 'steps', head: 'Estructura', items: ['Casco histórico', 'Ensanche', 'Periferia', 'Urbanizaciones', 'Área metropolitana'], d: 12, try: 1, tryq: '¿Dónde está el plano en cuadrícula?' },
  { t: 'text', head: 'Emplazamiento y situación', body: 'Cartagena: puerto natural entre colinas (emplazamiento) en la ruta del Mediterráneo (situación).', d: 11 },
  { t: 'end', items: ['Madrid y Barcelona en la cima', 'Ejes: Mediterráneo, Ebro', 'Problemas: vivienda, tráfico'], d: 7 } ],
  { after: 2, q: 'El ensanche tiene plano…', o: ['ortogonal', 'irregular', 'radiocéntrico', 'lineal'], a: 0, why: 'Cuadrícula.' }),
R('g-t10-rural', 10, 'Rural', 'Paisajes agrarios', [
  { t: 'title', kick: 'TEMA 10', text: 'Espacio rural', sub: 'Del secano al regadío', d: 6, say: 'Tema diez. Agricultura, ganadería y pesca.' },
  { t: 'table', head: 'Elementos', rows: [['Parcela', 'openfield o bocage'], ['Propiedad', 'latifundio o minifundio'], ['Poblamiento', 'concentrado o disperso', 'c4']], d: 12 },
  { t: 'table', head: 'Paisajes', rows: [['Oceánico', 'prados'], ['Interior', 'cereal, vid, olivo'], ['Litoral', 'regadío intensivo', 'c4']], d: 12, try: 2, tryq: '¿Qué es la trilogía mediterránea?' },
  { t: 'text', head: 'Regadío murciano', body: 'Hortalizas y frutas para exportar; agua escasa; retos ambientales y laborales.', d: 10 },
  { t: 'end', items: ['PAC desde 1986', 'Acuicultura', 'Nuevas funciones rurales'], d: 7 } ],
  { after: 2, q: 'La trilogía mediterránea es…', o: ['cereal, vid y olivo', 'arroz y cítricos', 'prados y maíz', 'plátano y tomate'], a: 0, why: 'Secano mediterráneo.' }),
R('g-t11-industria', 11, 'Industria', 'Industria y energía', [
  { t: 'title', kick: 'TEMA 11', text: 'Industria', sub: 'Y transición energética', d: 6, say: 'Tema once. La industria española y la energía.' },
  { t: 'steps', head: 'Etapas', items: ['Siglo XIX: Cataluña y País Vasco', '1959: Estabilización', '1975-85: reconversión', '1986: CEE'], d: 13 },
  { t: 'text', head: 'Murcia', body: 'Agroalimentaria, energía y química en Escombreras, industria naval en Cartagena, mueble en Yecla.', d: 11 },
  { t: 'table', head: 'Energía', rows: [['Renovables', 'más de la mitad de la electricidad'], ['Petróleo y gas', 'importados'], ['Nuclear', 'cierre previsto', 'c4']], d: 12, try: 1, tryq: '¿Por qué hay una refinería en Escombreras?' },
  { t: 'end', items: ['Factores de localización', 'Ejes: Mediterráneo, Ebro', 'Industria 4.0'], d: 7 } ],
  { after: 2, q: 'El Plan de Estabilización fue en…', o: ['1959', '1975', '1986', '1939'], a: 0, why: 'Fin de la autarquía.' }),
R('g-t12-servicios', 12, 'Servicios', 'Turismo y desequilibrios', [
  { t: 'title', kick: 'TEMA 12', text: 'Servicios', sub: 'Turismo, transporte y desequilibrios', d: 6, say: 'Tema doce. El sector servicios y las diferencias entre territorios.' },
  { t: 'text', head: 'Terciarización', body: 'Unas tres cuartas partes del empleo están en los servicios.', d: 9 },
  { t: 'table', head: 'Transporte', rows: [['Red', 'radial desde Madrid'], ['AVE a Murcia', '2022'], ['Corredor', 'Mediterráneo', 'c4']], d: 11 },
  { t: 'formula', label: 'Función turística', f: 'plazas / habitantes × 100', note: 'Cerca de 94 millones de turistas en 2024.', d: 11, try: 1, tryq: '45 000 plazas y 18 000 habitantes: ¿IFT?' },
  { t: 'end', items: ['Estacionalidad', 'Turistificación', 'Cohesión territorial'], d: 7 } ],
  { after: 3, q: '45 000 plazas y 18 000 habitantes: IFT =', o: ['250', '40', '2,5', '25'], a: 0, why: '45 000 / 18 000 × 100.' })
];
})();
