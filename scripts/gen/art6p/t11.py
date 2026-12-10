from svgs import *
from ._fig import tabla


def figs():
    rows = [('Auroros', 'cantos de madrugada, campana', C2), ('Cuadrillas', 'aguilandos, parrandas, malagueñas', C4), ('Parranda', 'baile en compás ternario', AC),
            ('Jota', 'baile vivo en parejas', C3), ('Cante de las minas', 'taranta, minera, cartagenera', C5), ('Trovo', 'versos improvisados', C6)]
    f1 = tabla(rows, x2=170, size=15, label='Música tradicional')
    rows2 = [('Enero', 'Cuadrillas de Barranda (Caravaca)', C4), ('Primavera', 'Bando de la Huerta (Murcia)', C6), ('Agosto', 'Cante de las Minas (La Unión)', C5), ('Septiembre', 'Carthagineses y Romanos (Cartagena)', C3)]
    f2 = tabla(rows2, x2=130, size=15, label='Fiestas con música y danza')
    return [('Músicas de nuestra tierra', f1, 'Se aprendían de oído, de padres a hijos: es música de tradición oral.'),
            ('Un calendario de fiestas', f2, 'En casi todos los pueblos hay grupos de coros y danzas que mantienen la tradición.')]


T = dict(
    n=11, id='folclore', titulo='Música y danza de la Región de Murcia', bloque='Recepción y análisis', saberes=['A2', 'B7'],
    objetivo='Conocer y valorar la música, la danza y las fiestas tradicionales de la Región de Murcia, reconocer sus instrumentos y bailar o cantar una pieza sencilla del folclore.',
    flash=[
        'Folclore: música, bailes y costumbres que pasan de generación en generación.',
        'Cuadrillas, auroros, parrandas, jotas y malagueñas.',
        'Instrumentos: guitarra, laúd, bandurria, violín, castañuelas, platillos.',
        'Cante de las Minas en La Unión; trovo en Cartagena.',
        'El Bando de la Huerta: traje huertano, música y baile.',
    ],
    cero=[
        'Si has visto a una cuadrilla cantar aguilandos en Navidad, ya conoces el folclore murciano.',
        'La parranda se cuenta «UN-dos-tres», como un vals.',
        'El trovo es como una batalla de versos improvisados con música.',
    ],
    fondo=[
        ('Música de tradición oral', r'''<p>El <b>folclore</b> es la cultura popular de un lugar: canciones, bailes, trajes y fiestas que se aprenden de oído y se transmiten de padres a hijos. Los <b>auroros</b> cantan de madrugada, con una campana, en hermandades de la huerta y del campo. Las <b>cuadrillas</b> recorren los pueblos en Navidad con guitarras, laúdes, bandurrias, violín, castañuelas y platillos.</p>'''),
        ('Bailes y cantes', r'''<p>La <b>parranda</b> y la <b>jota</b> son bailes en compás ternario, en parejas y con castañuelas. En la sierra minera nacieron cantes flamencos como la <b>taranta</b>, la <b>minera</b> y la <b>cartagenera</b>; desde 1961 se celebra en La Unión el <b>Festival Internacional del Cante de las Minas</b>. El <b>trovo</b> del Campo de Cartagena consiste en improvisar versos cantados.</p>'''),
        ('Fiestas', r'''<p>En el <b>Bando de la Huerta</b> de Murcia, en primavera, la gente se viste con el traje huertano y hay música y bailes por las calles. En <b>Barranda</b> (Caravaca) se celebra en enero un encuentro de cuadrillas. En septiembre, Cartagena recuerda su historia en <b>Carthagineses y Romanos</b>.</p>
<div class="box tip"><b>Idea</b> Pregunta a tus abuelos qué canciones cantaban de pequeños. ¡Tú también puedes conservar el folclore!</div>'''),
    ],
    reel='a6p-t11-folclore', sim=('folclore', 'Tradiciones musicales', 'Elige una tradición y descubre qué es, dónde se celebra y qué música tiene.'),
    ejemplos=[
        dict(t='Instrumentos', enun='¿Qué familias de instrumentos aparecen en una cuadrilla?',
             sol='<p>Guitarra, laúd, bandurria y violín son cuerda; castañuelas y platillos, percusión.</p><p class="sol-ok">Cuerda y percusión.</p>'),
        dict(t='Compás', enun='En una parranda contamos «UN-dos-tres». ¿Qué compás es?',
             sol='<p>Tres pulsos por compás.</p><p class="sol-ok">Ternario (3/4).</p>'),
        dict(t='Patrimonio', enun='¿Por qué el folclore se llama «de tradición oral»?',
             sol='<p>Durante siglos no se escribía en partituras.</p><p class="sol-ok">Porque se aprendía escuchando y se transmitía de generación en generación.</p>'),
    ],
    test=[
        dict(q='El Cante de las Minas se celebra en…', o=[
            ('La Unión', True, 'En la sierra minera.'),
            ('Yecla', False, 'No.'),
            ('Mazarrón', False, 'No.'),
            ('Alhama', False, 'No.')]),
        dict(q='Los auroros cantan…', o=[
            ('de madrugada, con una campana', True, 'Cantos tradicionales.'),
            ('solo con guitarra eléctrica', False, 'No.'),
            ('en inglés', False, 'No.'),
            ('solo en la playa', False, 'No.')]),
        dict(q='El trovo consiste en…', o=[
            ('improvisar versos cantados', True, 'Típico del Campo de Cartagena.'),
            ('tocar el piano', False, 'No.'),
            ('bailar sin música', False, 'No.'),
            ('pintar murales', False, 'No.')]),
        dict(q='¿Qué instrumento es típico de las cuadrillas?', o=[
            ('el laúd', True, 'Cuerda pulsada.'),
            ('la tuba', False, 'Es de banda.'),
            ('el órgano', False, 'No.'),
            ('el saxofón', False, 'No.')]),
    ],
    trucos=['Cuadrilla = cuerda + percusión; banda = viento + percusión.', 'Parranda y jota: compás de tres.'],
    errores=['Pensar que el folclore es «música antigua» que ya no se toca.', 'Confundir cuadrilla y banda.', 'Creer que el flamenco solo es de Andalucía: los cantes de las minas son de aquí.'],
    videos=[('xdTySknuYvo', 'Rituales navideños en la Región de Murcia', 'Un Patrimonio de Cine')],
    mas=r'''<p>Aprende los pasos básicos de una parranda con tu clase o con un grupo de coros y danzas de tu municipio. En 1.º de ESO volverás a estudiar el folclore de la Región.</p>''',
)
