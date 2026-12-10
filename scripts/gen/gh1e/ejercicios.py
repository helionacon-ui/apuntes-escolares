from ej import *

E = {
    1: [
        num('En un mapa a escala <b>1:100 000</b>, dos pueblos están a <b>7 cm</b>. ¿Distancia real en km?', 7, ['1 cm = 100 000 cm = 1 km.'], ['7 cm → 7 km.'], u='km'),
        rel('Une cada línea con la coordenada que da.', [('paralelos', 'latitud (N/S)'), ('meridianos', 'longitud (E/O)')], ['El Ecuador es un paralelo.'], ['Paralelos: latitud; meridianos: longitud.']),
        num('¿Cuántos grados de longitud abarca cada huso horario?', 15, ['360° / 24.'], ['360 / 24 = 15°.'], u='°'),
    ],
    2: [
        opc('Las grandes cordilleras se forman por…', ['el choque de placas tectónicas', 'la erosión del viento', 'la lluvia'], 0, ['Himalaya: India contra Asia.'], ['El choque de placas.']),
        rel('Une cada forma de relieve.', [('meseta', 'llanura elevada'), ('depresión', 'zona hundida respecto a lo que la rodea'), ('cordillera', 'conjunto de montañas')], ['Meseta: alta y plana.'], ['Meseta, depresión y cordillera.']),
        vf('¿Agente externo que modela el relieve?', [('agua', True), ('viento', True), ('hielo', True), ('choque de placas', False)], ['Externo: actúa desde fuera.'], ['Agua, viento, hielo y seres vivos.']),
    ],
    3: [
        opc('«Mañana lloverá en Murcia» habla de…', ['el tiempo', 'el clima', 'el relieve'], 0, ['El clima es la media de 30 años.'], ['Del tiempo atmosférico.']),
        rel('¿Elemento o factor del clima?', [('temperatura', 'elemento'), ('latitud', 'factor'), ('precipitación', 'elemento'), ('distancia al mar', 'factor')], ['Factor: lo que modifica los elementos.'], ['Temperatura y precipitación: elementos; latitud y distancia al mar: factores.']),
        opc('Un mes con 18 °C y 20 mm, ¿es seco?', ['Sí, porque 20 < 2 · 18 = 36', 'No', 'Solo si hace viento'], 0, ['P < 2T.'], ['20 < 36: mes seco.']),
    ],
    4: [
        rel('Une cada clima con su paisaje.', [('ecuatorial', 'selva'), ('tropical', 'sabana'), ('mediterráneo', 'bosque de encinas y matorral'), ('polar', 'tundra y hielo')], ['La sabana tiene estación seca.'], ['Selva, sabana, encinar y tundra.']),
        opc('La zona cálida está…', ['entre los trópicos', 'en los polos', 'entre los círculos polares y los trópicos'], 0, ['Cerca del Ecuador.'], ['Entre los trópicos.']),
        opc('El clima de la Región de Murcia es…', ['mediterráneo (semiárido)', 'oceánico', 'ecuatorial'], 0, ['Pocas lluvias, veranos calurosos.'], ['Mediterráneo semiárido.']),
    ],
    5: [
        rel('Une cada vertiente con sus ríos.', [('cantábrica', 'cortos y caudalosos'), ('atlántica', 'largos'), ('mediterránea', 'irregulares')], ['El Segura es mediterráneo.'], ['Cantábricos, atlánticos y mediterráneos.']),
        opc('El principal río de la Región de Murcia es…', ['el Segura', 'el Ebro', 'el Tajo'], 0, ['Pasa por la capital.'], ['El Segura.']),
        vf('Riesgos naturales en la Región de Murcia:', [('sequía', True), ('DANA (lluvias torrenciales)', True), ('terremotos', True), ('huracanes tropicales', False)], ['Lorca 2011.'], ['Sequía, DANA y terremotos.']),
    ],
    6: [
        orden('Ordena las etapas de la Prehistoria.', ['Paleolítico', 'Neolítico', 'Edad de los Metales'], ['Paleo = antiguo.'], ['Paleolítico → Neolítico → Edad de los Metales.']),
        vf('Forma de vida en el Paleolítico:', [('nómadas', True), ('cazadores-recolectores', True), ('agricultura', False), ('piedra tallada', True)], ['La agricultura llega con el Neolítico.'], ['Nómadas, cazadores-recolectores, piedra tallada.']),
        opc('¿Qué hecho marca el fin de la Prehistoria?', ['la invención de la escritura', 'el descubrimiento del fuego', 'la agricultura'], 0, ['Empieza la Historia.'], ['La escritura.']),
    ],
    7: [
        vf('Novedades del Neolítico:', [('agricultura', True), ('ganadería', True), ('sedentarismo', True), ('escritura', False)], ['Revolución neolítica.'], ['Agricultura, ganadería, sedentarismo, cerámica.']),
        orden('Ordena los metales según su uso en el tiempo.', ['Cobre', 'Bronce', 'Hierro'], ['El bronce es cobre + estaño.'], ['Cobre → bronce → hierro.']),
        opc('La cultura de El Argar (La Bastida, Totana) es de la Edad del…', ['Bronce', 'Hierro', 'Paleolítico'], 0, ['Sureste, h. 2200 a. C.'], ['Bronce.']),
    ],
    8: [
        rel('¿Mesopotamia o Egipto?', [('faraón', 'Egipto'), ('cuneiforme', 'Mesopotamia'), ('Código de Hammurabi', 'Mesopotamia'), ('jeroglíficos', 'Egipto')], ['Mesopotamia: entre el Tigris y el Éufrates.'], ['Faraón y jeroglíficos: Egipto; cuneiforme y Hammurabi: Mesopotamia.']),
        opc('Las primeras civilizaciones surgieron junto a…', ['grandes ríos', 'montañas', 'desiertos sin agua'], 0, ['Regadío.'], ['Grandes ríos (Nilo, Tigris, Éufrates).']),
        num('¿Hacia qué año (a. C.) aparece la escritura? Escribe solo el número.', 3200, ['Cuarto milenio a. C.'], ['Hacia el 3200 a. C.'], tol=200),
    ],
    9: [
        rel('¿Atenas o Esparta?', [('democracia', 'Atenas'), ('oligarquía militar', 'Esparta'), ('Pericles', 'Atenas')], ['Esparta formaba guerreros.'], ['Atenas democrática; Esparta militar.']),
        opc('Una polis era…', ['una ciudad-estado independiente', 'un templo', 'un ejército'], 0, ['Cada una con su gobierno.'], ['Ciudad-estado.']),
        vf('En la democracia ateniense podían votar…', [('ciudadanos varones libres', True), ('mujeres', False), ('esclavos', False), ('extranjeros (metecos)', False)], ['Tenía límites.'], ['Solo los ciudadanos varones libres.']),
    ],
    10: [
        orden('Ordena las etapas de Roma.', ['Monarquía', 'República (509 a. C.)', 'Imperio (27 a. C.)'], ['Augusto, primer emperador.'], ['Monarquía → República → Imperio.']),
        num('¿En qué año cae el Imperio romano de Occidente?', 476, ['Fin de la Edad Antigua.'], ['476.']),
        rel('Une cada grupo social romano.', [('patricios', 'familias ricas y antiguas'), ('plebeyos', 'ciudadanos libres no patricios'), ('esclavos', 'sin libertad ni derechos')], ['Los patricios dominaban el Senado.'], ['Patricios, plebeyos y esclavos.']),
    ],
    11: [
        opc('Qart Hadasht, actual Cartagena, la fundaron…', ['los cartagineses', 'los griegos', 'los romanos'], 0, ['Asdrúbal, h. 227 a. C.'], ['Los cartagineses.']),
        vf('La romanización trajo:', [('el latín', True), ('calzadas', True), ('el derecho romano', True), ('la imprenta', False)], ['La imprenta es del s. XV.'], ['Latín, ciudades, calzadas, derecho.']),
        rel('Une cada pueblo con su zona.', [('íberos', 'este y sur'), ('celtas', 'centro y oeste')], ['La Dama de Elche es íbera.'], ['Íberos este y sur; celtas centro y oeste.']),
    ],
    12: [
        orden('Ordena los órdenes griegos del más sencillo al más decorado.', ['Dórico', 'Jónico', 'Corintio'], ['El corintio tiene hojas de acanto.'], ['Dórico → jónico → corintio.']),
        rel('¿Grecia o Roma?', [('Partenón', 'Grecia'), ('acueducto de Segovia', 'Roma'), ('escultura de belleza ideal', 'Grecia'), ('retrato realista', 'Roma')], ['Roma: obras públicas.'], ['Partenón e ideal: Grecia; acueducto y retrato: Roma.']),
        vf('¿Es legado del mundo clásico?', [('democracia', True), ('derecho', True), ('Juegos Olímpicos', True), ('internet', False)], ['Grecia y Roma.'], ['Democracia, derecho, filosofía, lenguas, Olimpiadas.']),
    ],
}
