from svgs import *
from ._fig import tabla


def figs():
    b = ''
    for i, (t, c) in enumerate([('Peligrosidad', C5), ('Exposición', C4), ('Vulnerabilidad', C3)]):
        x = 15 + i * 150
        b += f'<rect x="{x}" y="25" width="120" height="40" rx="10" fill="{c}" opacity=".2" stroke="{c}"/>' + txt(x + 60, 50, t, c, 12.5, 'middle', True)
        if i < 2:
            b += txt(x + 135, 51, '×', FG, 18, 'middle', True)
    b += txt(240, 100, '= RIESGO', AC, 16, 'middle', True)
    b += txt(240, 130, 'Probabilidad del suceso × personas y bienes × daños esperables', FG, 11, 'middle')
    f1 = svg(480, 145, b, 'Factores del riesgo')
    rows = [('Sísmico', 'Lorca 2011: magnitud 5,1, nueve víctimas', C5), ('Inundaciones', 'DANA, ramblas, avenida de Santa Teresa (1879)', AC), ('Volcánico', 'La Palma 2021', C4),
            ('Movimientos de ladera', 'deslizamientos y desprendimientos', C3), ('Medidas', 'mapas de riesgo, normas sismorresistentes', C6)]
    f2 = tabla(rows, x2=170, size=13, label='Riesgos geológicos y medidas')
    return [('Riesgo', f1, 'Reducir la vulnerabilidad y la exposición es lo más eficaz.'),
            ('En la Región', f2, 'Terremotos e inundaciones son los principales riesgos de la Región.')]


T = dict(
    n=8, id='riesgos', titulo='Los riesgos geológicos', bloque='Dinámica y composición terrestres', saberes=['D4'],
    objetivo='Analizar los riesgos geológicos (sísmico, volcánico, inundaciones, movimientos de ladera), sus factores y las medidas de predicción y prevención, con ejemplos de la Región de Murcia.',
    flash=[
        'Riesgo = peligrosidad × exposición × vulnerabilidad.',
        'Magnitud (energía, escala de momento) frente a intensidad (daños, escala EMS).',
        'Terremoto de Lorca (11 de mayo de 2011): magnitud 5,1, muy superficial.',
        'Las DANAs y ramblas generan inundaciones súbitas.',
        'Prevención: ordenación del territorio, construcción sismorresistente, planes de emergencia.',
    ],
    cero=[
        'No podemos evitar un terremoto, pero sí reducir sus daños.',
        'La Región de Murcia es una de las zonas con más actividad sísmica de España.',
        'Construir en una rambla es exponerse a una inundación.',
    ],
    fondo=[
        ('Conceptos', r'''<p>La <b>peligrosidad</b> es la probabilidad de que ocurra un fenómeno de cierta intensidad. La <b>exposición</b>, la cantidad de personas y bienes en la zona. La <b>vulnerabilidad</b>, el porcentaje de daños esperables (depende de la calidad de las construcciones y de la preparación). La <b>predicción</b> anticipa cuándo y dónde; la <b>prevención</b> reduce los daños.</p>'''),
        ('Riesgo sísmico', r'''<p>Un terremoto es la liberación brusca de energía acumulada en una falla. Se mide por su <b>magnitud</b> (energía liberada; cada punto supone unas 32 veces más energía) y su <b>intensidad</b> (efectos observados en un lugar). El <b>terremoto de Lorca</b> (2011) tuvo una magnitud moderada (5,1), pero su foco muy superficial y su cercanía a la ciudad causaron nueve víctimas y grandes daños. Prevención: norma sismorresistente, no construir sobre fallas activas, simulacros.</p>'''),
        ('Inundaciones y laderas', r'''<p>El clima mediterráneo produce lluvias torrenciales (DANAs) que llenan de golpe ramblas secas. La riada de Santa Teresa (1879) arrasó la huerta de Murcia. Las medidas son estructurales (presas, encauzamientos) y no estructurales (mapas de zonas inundables, alertas, no edificar en cauces). Los <b>movimientos de ladera</b> (deslizamientos, desprendimientos) dependen de la pendiente, el agua y el tipo de roca.</p>'''),
        ('Riesgo volcánico', r'''<p>Depende del tipo de erupción: efusivas (lava fluida, como La Palma en 2021) o explosivas (piroclastos, nubes ardientes). La predicción usa sismicidad, deformación del terreno y emisión de gases. España tiene volcanes activos en Canarias.</p>
<div class="box trap"><b>Cuidado</b> Magnitud e intensidad no son lo mismo: un terremoto tiene una magnitud, pero distintas intensidades según el lugar.</div>'''),
    ],
    reel='bg1-t8-riesgos', sim=('riesgo', 'Calcula el riesgo', 'Ajusta peligrosidad, exposición y vulnerabilidad de un municipio y aplica medidas de prevención para ver cómo baja el riesgo.'),
    ejemplos=[
        dict(t='Magnitud', enun='¿Cuánta más energía libera un terremoto de magnitud 7 que uno de magnitud 5?',
             sol=r'''<p>Cada punto ≈ 32 veces: \(32^2 \approx 1000\).</p><p class="sol-ok">Unas mil veces más.</p>'''),
        dict(t='Lorca', enun='¿Por qué un terremoto de magnitud 5,1 causó tantos daños en Lorca?',
             sol=r'''<p class="sol-ok">El foco estaba a muy poca profundidad y muy cerca de la ciudad, y muchos edificios antiguos eran vulnerables.</p>'''),
        dict(t='Prevención', enun='Propón dos medidas no estructurales contra inundaciones en un pueblo junto a una rambla.',
             sol=r'''<p class="sol-ok">Prohibir construir en la zona inundable y crear un sistema de alerta y evacuación.</p>'''),
    ],
    test=[
        dict(q='La intensidad de un terremoto mide…', o=[('sus efectos en un lugar', True, 'Escala EMS.'), ('la energía liberada', False, 'Magnitud.'), ('la profundidad', False, 'No.'), ('la duración', False, 'No.')]),
        dict(q='Reforzar los edificios reduce…', o=[('la vulnerabilidad', True, 'Menos daños.'), ('la peligrosidad', False, 'No.'), ('la magnitud', False, 'No.'), ('la exposición', False, 'No.')]),
        dict(q='El terremoto de Lorca fue en…', o=[('2011', True, '11 de mayo.'), ('2001', False, 'No.'), ('1879', False, 'Riada.'), ('2021', False, 'No.')]),
        dict(q='La erupción de La Palma (2021) fue sobre todo…', o=[('efusiva', True, 'Coladas de lava.'), ('explosiva', False, 'No principalmente.'), ('submarina', False, 'No.'), ('inactiva', False, 'No.')]),
    ],
    trucos=['Riesgo = P × E × V.', 'Magnitud = energía; intensidad = efectos.', 'Medidas estructurales y no estructurales.'],
    errores=['Confundir magnitud e intensidad.', 'Decir que se pueden predecir los terremotos con exactitud.', 'Olvidar la ordenación del territorio.'],
    videos=[('YcotZLl8Jz0', 'Terremotos, volcanes y erosión', 'Manuel Greciano')],
    mas=r'''<p>Busca el plan de emergencias ante inundaciones de tu municipio o el mapa de zonas inundables del Ministerio (SNCZI).</p>''',
)
