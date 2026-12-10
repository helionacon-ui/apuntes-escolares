from svgs import *
from ._fig import tabla


def figs():
    rows = [('Shahada', 'profesión de fe: un solo Dios y Mahoma, su profeta', AC), ('Salat', 'rezar cinco veces al día mirando a La Meca', C2), ('Zakat', 'limosna a los necesitados', C3),
            ('Sawm', 'ayuno en el mes de Ramadán', C4), ('Hajj', 'peregrinación a La Meca al menos una vez', C5)]
    f1 = tabla(rows, x2=90, size=12.5, label='Los cinco pilares del islam')
    rows2 = [('570', 'nace Mahoma en La Meca', AC), ('622', 'Hégira: huida a Medina; año 1 del calendario musulmán', C2), ('632', 'muere Mahoma; Arabia unificada', C3),
             ('661-750', 'califato omeya, capital Damasco', C4), ('750', 'califato abasí, capital Bagdad', C5), ('711', 'llegada a la península ibérica', C6)]
    f2 = tabla(rows2, x2=90, size=12.5, label='Origen y expansión')
    return [('Una religión', f1, 'El libro sagrado del islam es el Corán; sus fieles se llaman musulmanes.'),
            ('Un imperio en cien años', f2, 'En un siglo el islam se extendió desde la India hasta la península ibérica.')]


T = dict(
    n=3, id='islam', titulo='El islam: origen y expansión', bloque='Sociedades y territorios: la Edad Media', saberes=['B2', 'C1'],
    objetivo='Explicar el origen del islam y sus principios, describir su rápida expansión y la organización del mundo islámico, y valorar sus aportaciones a la ciencia y la cultura.',
    flash=[
        'Mahoma predicó el islam en Arabia; Hégira en 622.',
        'Corán, mezquita y cinco pilares.',
        'Califas omeyas (Damasco) y abasíes (Bagdad).',
        'Expansión rápida: Oriente Próximo, norte de África, península ibérica.',
        'Aportaciones: numeración, álgebra, medicina, astronomía, papel.',
    ],
    cero=[
        'El islam es una de las grandes religiones monoteístas, como el judaísmo y el cristianismo.',
        'Los números que usamos los transmitieron los árabes.',
        'Muchas palabras españolas vienen del árabe: aceite, azúcar, acequia.',
    ],
    fondo=[
        ('Mahoma y el islam', r'''<p>A comienzos del siglo VII, <b>Mahoma</b>, un comerciante de La Meca, predicó una nueva religión monoteísta: el <b>islam</b> («sumisión a Dios»). Perseguido, huyó a Medina en <b>622</b>: es la <b>Hégira</b>, que marca el inicio del calendario musulmán. Sus enseñanzas se recogen en el <b>Corán</b>. Los fieles rezan en la <b>mezquita</b>, que tiene un patio con fuente para las abluciones, una sala de oración y un muro, la <i>quibla</i>, orientado a La Meca, con un nicho llamado <i>mihrab</i>.</p>'''),
        ('Una expansión muy rápida', r'''<p>Tras la muerte de Mahoma (632), sus sucesores, los <b>califas</b>, conquistaron en pocas décadas Siria, Persia, Egipto y el norte de África. Los <b>omeyas</b> gobernaron desde <b>Damasco</b> y en 711 llegaron a la península ibérica; en 750 los <b>abasíes</b> tomaron el poder y llevaron la capital a <b>Bagdad</b>. La expansión fue posible por la debilidad de Bizancio y Persia, la fuerza de su ejército y los pactos con las poblaciones conquistadas, que podían conservar su religión pagando un impuesto.</p>'''),
        ('Ciencia y cultura', r'''<p>El mundo islámico tradujo y conservó obras griegas y persas, y difundió la <b>numeración</b> de origen indio con el cero, el <b>álgebra</b> (al-Juarismi), avances en <b>medicina</b> y <b>astronomía</b>, el <b>papel</b> y nuevos cultivos y técnicas de regadío como la <b>noria</b> y la acequia, muy presentes en la huerta de Murcia. Las ciudades islámicas tenían <b>zoco</b> (mercado), baños públicos y barrios de calles estrechas.</p>
<div class="box trap"><b>Cuidado</b> Árabe es un pueblo y una lengua; musulmán, quien practica el islam. No son sinónimos.</div>'''),
    ],
    reel='gh2-t3-islam', sim=('islam', 'Islam: comprueba lo que sabes', 'Responde a las preguntas sobre la religión, la mezquita y la expansión del islam.'),
    ejemplos=[
        dict(t='Calendario', enun='¿Por qué el año 622 es tan importante para los musulmanes?',
             sol='<p>Piensa en la Hégira.</p><p class="sol-ok">Porque es el año de la Hégira, cuando Mahoma emigró de La Meca a Medina; con él empieza su calendario.</p>'),
        dict(t='Expansión', enun='Cita tres causas de la rápida expansión del islam.',
             sol='<p>Políticas, militares y religiosas.</p><p class="sol-ok">La debilidad de los imperios bizantino y persa, un ejército muy móvil y la tolerancia a cambio de tributos con los pueblos sometidos.</p>'),
        dict(t='Legado', enun='Cita tres palabras de la huerta murciana que vienen del árabe.',
             sol='<p>Agua y cultivos.</p><p class="sol-ok">Acequia, noria, aljibe (también azud, alberca, naranja o azúcar).</p>'),
    ],
    test=[
        dict(q='La Hégira tuvo lugar en…', o=[
            ('622', True, 'Inicio del calendario musulmán.'),
            ('711', False, 'Llegada a la península.'),
            ('570', False, 'Nacimiento de Mahoma.'),
            ('750', False, 'Abasíes.')]),
        dict(q='El libro sagrado del islam es…', o=[
            ('el Corán', True, 'Recoge las revelaciones a Mahoma.'),
            ('la Biblia', False, 'No.'),
            ('la Torá', False, 'Es judía.'),
            ('el Talmud', False, 'Es judío.')]),
        dict(q='El mihrab es…', o=[
            ('el nicho de la quibla, orientado a La Meca', True, 'En la sala de oración.'),
            ('la torre de la mezquita', False, 'Es el alminar.'),
            ('el patio', False, 'No.'),
            ('el mercado', False, 'Es el zoco.')]),
        dict(q='La capital abasí fue…', o=[
            ('Bagdad', True, 'Desde el siglo VIII.'),
            ('Damasco', False, 'Omeya.'),
            ('Córdoba', False, 'Omeya en al-Ándalus.'),
            ('La Meca', False, 'Ciudad santa.')]),
    ],
    trucos=['622 Hégira, 632 muerte de Mahoma, 711 península.', 'Omeyas Damasco, abasíes Bagdad.', 'Cinco pilares: fe, oración, limosna, ayuno, peregrinación.'],
    errores=['Confundir árabe y musulmán.', 'Pensar que todos los conquistados tuvieron que convertirse.', 'Confundir mihrab y alminar.'],
    videos=[('VNA0vLIhl6I', 'Nacimiento y expansión del islam (2.º ESO)', 'Fran Profe Sociales')],
    mas=r'''<p>Busca en un diccionario etimológico diez palabras españolas de origen árabe relacionadas con el agua, la agricultura o la casa. ¿Cuántas usas a diario?</p>''',
)
