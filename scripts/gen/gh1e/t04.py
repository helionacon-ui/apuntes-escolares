from svgs import *
from ._fig import tabla


def figs():
    b = ''
    zonas = [(90, 66, 'Zona fría (polar)', C3), (66, 23, 'Zona templada', C2), (23, -23, 'Zona cálida', C4), (-23, -66, 'Zona templada', C2), (-66, -90, 'Zona fría (polar)', C3)]
    for a, z, t, c in zonas:
        y1, y2 = 110 - a * 1.1, 110 - z * 1.1
        b += f'<rect x="40" y="{y1:.0f}" width="300" height="{y2 - y1:.0f}" fill="{c}" opacity=".18"/>' + txt(190, (y1 + y2) / 2 + 4, t, c, 12.5, 'middle', True)
    for la, n in [(66, 'Círculo polar ártico'), (23, 'Trópico de Cáncer'), (0, 'Ecuador'), (-23, 'Trópico de Capricornio'), (-66, 'Círculo polar antártico')]:
        y = 110 - la * 1.1
        b += line(40, y, 340, y, FG, 1, dash=True) + txt(350, y + 4, n, FG, 11.5, 'start')
    f1 = svg(540, 220, b, 'Zonas climáticas')
    rows = [('Ecuatorial', 'calor y lluvia todo el año: selva', C6), ('Tropical', 'calor, estación seca y húmeda: sabana', C4), ('Desértico', 'casi sin lluvias: desierto', C5),
            ('Mediterráneo', 'veranos secos y calurosos: bosque y matorral', AC), ('Oceánico', 'lluvias todo el año, suave: bosque caducifolio', C2), ('Continental', 'inviernos muy fríos: taiga, pradera', C3), ('Polar', 'hielo: tundra', MU)]
    f2 = tabla(rows, x2=115, size=12, label='Climas y paisajes')
    return [('Tres zonas', f1, 'La inclinación de los rayos del Sol explica las zonas.'),
            ('Paisajes', f2, 'Cada clima tiene su vegetación y su fauna.')]


T = dict(
    n=4, id='paisajes', titulo='Climas y paisajes del mundo', bloque='Medio físico', saberes=['A4', 'A5'],
    objetivo='Relacionar las zonas climáticas con la latitud, describir los principales climas de la Tierra con su vegetación, fauna y forma de vida, y valorar la conservación de los paisajes naturales.',
    flash=[
        'Zonas: cálida (entre trópicos), templadas, frías (polares).',
        'Zona cálida: ecuatorial (selva), tropical (sabana), desértica.',
        'Zona templada: mediterráneo, oceánico, continental.',
        'Zona fría: polar y de alta montaña (tundra).',
        'La deforestación y el cambio climático amenazan los paisajes.',
    ],
    cero=[
        'En el Ecuador hace calor y en los polos, frío: el Sol calienta distinto.',
        'Un paisaje es lo que vemos: relieve, clima, plantas y personas.',
        'Nosotros vivimos en clima mediterráneo.',
    ],
    fondo=[
        ('Zonas climáticas', r'''<p>Los rayos solares llegan más perpendiculares cerca del <b>Ecuador</b> y más inclinados hacia los polos. Por eso hay una <b>zona cálida</b> (entre los trópicos), dos <b>zonas templadas</b> (entre trópicos y círculos polares) y dos <b>zonas frías</b> (dentro de los círculos polares).</p>'''),
        ('Paisajes de la zona cálida y la fría', r'''<p><b>Ecuatorial</b>: temperaturas altas y lluvias todo el año; selva densa (Amazonía, Congo). <b>Tropical</b>: estación seca y otra húmeda; sabana con hierbas altas y acacias. <b>Desértico</b>: lluvias muy escasas y gran amplitud térmica entre día y noche (Sáhara). <b>Polar</b>: temperaturas bajo cero casi todo el año; tundra de musgos y líquenes.</p>'''),
        ('Paisajes de la zona templada', r'''<p><b>Mediterráneo</b>: veranos cálidos y secos, inviernos suaves, lluvias irregulares; bosque de encinas y pinos y matorral (romero, tomillo, lentisco). <b>Oceánico</b>: lluvias todo el año y temperaturas suaves; bosques de robles y hayas y prados. <b>Continental</b>: grandes contrastes de temperatura, inviernos muy fríos; taiga de coníferas y praderas.</p>
<div class="box trap"><b>Cuidado</b> El desierto no siempre es cálido: el de la Antártida es frío y también muy seco.</div>'''),
    ],
    reel='gh1e-t4-paisajes', sim=('latitud', 'Viaje en latitud', 'Mueve la latitud: verás en qué zona climática estás, qué paisaje típico hay y un ejemplo de lugar.'),
    ejemplos=[
        dict(t='Zona', enun='¿En qué zona climática está España?',
             sol='<p>Entre 36° y 44° N.</p><p class="sol-ok">En la zona templada del hemisferio norte.</p>'),
        dict(t='Paisaje', enun='Un lugar con veranos secos y calurosos, encinas y romero. ¿Qué clima es?',
             sol='<p>Vegetación adaptada a la sequía.</p><p class="sol-ok">Mediterráneo.</p>'),
        dict(t='Comparar', enun='Diferencia entre selva y sabana.',
             sol='<p>Lluvias todo el año o con estación seca.</p><p class="sol-ok">La selva tiene lluvias todo el año y árboles muy densos; la sabana tiene una estación seca y está cubierta sobre todo de hierbas altas con árboles dispersos.</p>'),
    ],
    test=[
        dict(q='La zona cálida está…', o=[
            ('entre los trópicos', True, 'Alrededor del Ecuador.'),
            ('en los polos', False, 'Zona fría.'),
            ('entre los círculos polares y los polos', False, 'Zona fría.'),
            ('solo en África', False, 'No.')]),
        dict(q='La taiga es propia del clima…', o=[
            ('continental', True, 'Bosques de coníferas.'),
            ('mediterráneo', False, 'No.'),
            ('ecuatorial', False, 'No.'),
            ('desértico', False, 'No.')]),
        dict(q='La vegetación mediterránea está adaptada a…', o=[
            ('la sequía del verano', True, 'Hojas duras y pequeñas.'),
            ('la nieve constante', False, 'No.'),
            ('las lluvias diarias', False, 'No.'),
            ('la oscuridad', False, 'No.')]),
        dict(q='La tundra tiene…', o=[
            ('musgos y líquenes', True, 'Clima polar.'),
            ('selva', False, 'No.'),
            ('palmeras', False, 'No.'),
            ('robles y hayas', False, 'Es oceánico.')]),
    ],
    trucos=['Cálida, templada, fría: del Ecuador a los polos.', 'Selva = lluvia siempre; sabana = estación seca.', 'Mediterráneo = verano seco.'],
    errores=['Pensar que todos los desiertos son cálidos.', 'Confundir taiga y tundra.', 'Situar la zona templada en el Ecuador.'],
    videos=[('bXPZoT-0BYI', 'Los paisajes y medios naturales (1.º ESO)', 'leccionesdehistoria')],
    mas=r'''<p>Elige un paisaje de cada zona climática y busca un animal adaptado a él. Explica en dos líneas qué adaptación le ayuda a vivir allí.</p>''',
)
