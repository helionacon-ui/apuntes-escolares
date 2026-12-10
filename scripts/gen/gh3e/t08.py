from svgs import *
from ._fig import tabla


def figs():
    f1 = tabla([('1488', 'Bartolomé Dias dobla el cabo de Buena Esperanza', C2), ('1492', 'Colón llega a América', AC), ('1494', 'Tratado de Tordesillas', C3),
                ('1498', 'Vasco da Gama llega a la India', C2), ('1521', 'Cortés conquista Tenochtitlan', C4), ('1522', 'Elcano completa la vuelta al mundo', C5),
                ('1533', 'Pizarro entra en Cuzco', C6)], x2=80, size=12.5, label='Descubrimientos y conquistas')
    rows = [('Causas', 'especias, oro, curiosidad y fe', AC), ('Técnicas', 'carabela, brújula, astrolabio', C2), ('Portugal', 'ruta africana hacia la India', C3),
            ('Castilla', 'ruta atlántica: América', C4), ('Organización', 'virreinatos; Casa de Contratación', C5), ('Consecuencias', 'intercambio, mestizaje, epidemias', C6)]
    f2 = tabla(rows, x2=125, size=12.5, label='Claves de los descubrimientos')
    return [('Cronología', f1, 'En medio siglo los europeos se lanzan a conocer y dominar el mundo.'),
            ('Causas y consecuencias', f2, 'El intercambio colombino llevó a Europa maíz, patata y tomate, y a América caballos, trigo y vacas.')]


T = dict(
    n=8, id='descubrimientos', titulo='Los descubrimientos y América', bloque='Sociedades y territorios: la Edad Moderna', saberes=['B2', 'B3'],
    objetivo='Explicar las causas de los viajes de exploración, ordenar los principales descubrimientos portugueses y castellanos, describir las culturas precolombinas y valorar las consecuencias de la conquista y colonización de América.',
    flash=[
        'Causas: comercio de especias, metales preciosos, nuevas técnicas, afán de conocer y de evangelizar.',
        'Portugal bordea África; Castilla navega hacia el oeste (Colón, 12 de octubre de 1492).',
        'Tratado de Tordesillas (1494): reparto entre Castilla y Portugal.',
        'Culturas precolombinas: mayas, aztecas (mexicas) e incas.',
        'Virreinatos de Nueva España y del Perú; Casa de Contratación en Sevilla.',
    ],
    cero=[
        'En 1490 ningún europeo sabía que existía América.',
        'Las especias valían tanto como el oro.',
        'La conquista cambió para siempre la vida de millones de personas.',
    ],
    fondo=[
        ('Por qué y cómo', r'''<p>Los turcos dominaban el Mediterráneo oriental y encarecían las especias. Portugal buscó una ruta bordeando África (Bartolomé Dias, Vasco da Gama). Colón, con el apoyo de los Reyes Católicos (Capitulaciones de Santa Fe), quiso llegar a Asia por el oeste y llegó a una isla de las Antillas. La <b>carabela</b>, la <b>brújula</b> y el <b>astrolabio</b> lo hicieron posible. Magallanes inició y <b>Juan Sebastián Elcano</b> completó la primera vuelta al mundo (1519-1522).</p>'''),
        ('América antes de 1492', r'''<p>Los <b>mayas</b> (Yucatán) tenían escritura y un calendario muy preciso; los <b>aztecas</b> o mexicas, capital en Tenochtitlan (actual Ciudad de México); los <b>incas</b>, un gran imperio andino con capital en Cuzco y una red de caminos. Hernán Cortés conquistó el imperio azteca (1521) y Francisco Pizarro el inca (1532-1533).</p>'''),
        ('Colonización y consecuencias', r'''<p>Castilla organizó América en <b>virreinatos</b>, audiencias y gobernaciones; el Consejo de Indias y la Casa de Contratación de Sevilla controlaban el comercio. La población indígena cayó drásticamente, sobre todo por las epidemias (viruela) y por el trabajo forzoso (encomienda). Bartolomé de las Casas denunció los abusos y las <b>Leyes Nuevas</b> (1542) intentaron protegerlos. Se trajeron personas esclavizadas de África. Hubo un gran intercambio de especies, de lenguas y de culturas.</p>
<div class="box trap"><b>Cuidado</b> Valora los hechos con los ojos de hoy, pero entiende también la mentalidad de su época.</div>'''),
    ],
    reel='gh3-t8-descubrimientos', sim=('viajes', 'Ordena los viajes', 'Coloca en orden cronológico los grandes viajes y conquistas.'),
    ejemplos=[
        dict(t='Causas', enun='Explica dos causas económicas de los viajes de descubrimiento.',
             sol='<p>Piensa en qué buscaban.</p><p class="sol-ok">Encontrar una ruta propia hacia las especias de Asia sin pasar por territorio turco, y conseguir oro y plata.</p>'),
        dict(t='Intercambio', enun='Cita tres alimentos americanos que hoy son básicos en la huerta murciana.',
             sol='<p>Mira tu plato.</p><p class="sol-ok">Tomate, pimiento (el pimentón de la Región) y patata; también el maíz y la judía.</p>'),
        dict(t='Tordesillas', enun='¿Qué acordaron Castilla y Portugal en Tordesillas?',
             sol='<p>Un meridiano en el Atlántico.</p><p class="sol-ok">Repartirse las tierras por descubrir con una línea a 370 leguas al oeste de Cabo Verde: por eso Brasil es lusófono.</p>'),
    ],
    test=[
        dict(q='Colón llegó a América en…', o=[
            ('1492', True, '12 de octubre.'),
            ('1453', False, 'Caída de Constantinopla.'),
            ('1522', False, 'Vuelta de Elcano.'),
            ('1588', False, 'Armada Invencible.')]),
        dict(q='La primera vuelta al mundo la completó…', o=[
            ('Juan Sebastián Elcano', True, 'Tras la muerte de Magallanes.'),
            ('Vasco da Gama', False, 'Llegó a la India.'),
            ('Pizarro', False, 'Conquistó Perú.'),
            ('Colón', False, 'No.')]),
        dict(q='La capital azteca era…', o=[
            ('Tenochtitlan', True, 'Hoy Ciudad de México.'),
            ('Cuzco', False, 'Era inca.'),
            ('Lima', False, 'Fundada por los españoles.'),
            ('Chichén Itzá', False, 'Era maya.')]),
        dict(q='La principal causa del descenso de la población indígena fue…', o=[
            ('las epidemias traídas de Europa', True, 'Viruela, sarampión…'),
            ('la emigración a Europa', False, 'No.'),
            ('las guerras entre incas y mayas', False, 'No.'),
            ('los terremotos', False, 'No.')]),
    ],
    trucos=['Portugal: este (África-India). Castilla: oeste (América).', 'Aztecas en el centro de México, mayas en Yucatán, incas en los Andes.', 'Intercambio colombino en las dos direcciones.'],
    errores=['Decir que Colón sabía que llegaba a un continente nuevo.', 'Confundir aztecas e incas.', 'Olvidar las consecuencias para los pueblos indígenas.'],
    videos=[('1p9BOJzcYCk', 'La llegada de Colón a América', 'Learning With Amalia')],
    mas=r'''<p>Dibuja en un mapamundi las rutas de Colón (primer viaje), Vasco da Gama y Magallanes-Elcano con colores distintos y calcula de forma aproximada cuántos kilómetros recorrió cada uno.</p>''',
)
