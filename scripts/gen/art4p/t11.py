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
    objetivo='Conocer canciones, bailes, instrumentos y fiestas tradicionales de la Región de Murcia y valorarlos como patrimonio que se transmite de generación en generación.',
    flash=[
        'Folclore: música y bailes del pueblo.',
        'Cuadrillas: aguilandos en Navidad.',
        'Parranda y jota: bailes en pareja.',
        'Cante de las Minas en La Unión.',
        'Trovo: versos improvisados.',
    ],
    cero=[
        'En el Bando de la Huerta se baila con traje huertano.',
        'Los aguilandos se cantan en Navidad.',
        'Muchas canciones se aprendían de oído, de abuelos a nietos.',
    ],
    fondo=[
        ('Nuestra música', r'''<p>El <b>folclore</b> son las canciones, bailes y costumbres del pueblo. En la Región hay <b>cuadrillas</b> que cantan <b>aguilandos</b> en Navidad, <b>auroros</b> que cantan de madrugada, bailes como la <b>parranda</b> y la <b>jota</b>, y el <b>cante de las minas</b> en La Unión.</p>'''),
        ('Instrumentos y trajes', r'''<p>Las cuadrillas usan <b>guitarra</b>, <b>laúd</b>, <b>bandurria</b>, <b>violín</b>, <b>pandereta</b>, <b>castañuelas</b> y <b>platillos</b>. En las fiestas se visten trajes tradicionales, como el huertano o la huertana con su refajo y su chaleco.</p>'''),
        ('Fiestas', r'''<p>El Bando de la Huerta (Murcia, primavera), las Cuadrillas de Barranda (Caravaca, enero) o el Festival del Cante de las Minas (La Unión, verano) mantienen viva la tradición.</p>
<div class="box tip"><b>Pregunta en casa</b> ¿Qué canciones tradicionales conocen tus abuelos?</div>'''),
    ],
    reel='a4p-t11-folclore', sim=('folclore', 'Tradiciones musicales', 'Elige una tradición y descubre qué es, dónde se celebra y qué música o baile tiene.'),
    ejemplos=[
        dict(t='Tradición', enun='¿Qué cantan las cuadrillas en Navidad?',
             sol='<p>Cantos navideños murcianos.</p><p class="sol-ok">Aguilandos.</p>'),
        dict(t='Instrumentos', enun='Nombra tres instrumentos de una cuadrilla.',
             sol='<p>Cuerda y percusión.</p><p class="sol-ok">Guitarra, laúd y pandereta.</p>'),
        dict(t='Fiesta', enun='¿En qué fiesta de Murcia se viste el traje huertano?',
             sol='<p>Primavera.</p><p class="sol-ok">En el Bando de la Huerta.</p>'),
    ],
    test=[
        dict(q='El folclore es…', o=[
            ('la música y costumbres tradicionales del pueblo', True, 'Patrimonio.'),
            ('música moderna de la radio', False, 'No.'),
            ('un instrumento', False, 'No.'),
            ('un cuadro', False, 'No.')]),
        dict(q='El Cante de las Minas se celebra en…', o=[
            ('La Unión', True, 'Antigua zona minera.'),
            ('Yecla', False, 'No.'),
            ('Águilas', False, 'No.'),
            ('Cieza', False, 'No.')]),
        dict(q='Un baile tradicional murciano es…', o=[
            ('la parranda', True, 'En compás de tres.'),
            ('el vals vienés', False, 'Es de Austria.'),
            ('el tango', False, 'Es de Argentina.'),
            ('el ballet', False, 'No es folclore murciano.')]),
        dict(q='El trovo consiste en…', o=[
            ('improvisar versos', True, 'Con rima.'),
            ('tocar el tambor', False, 'No.'),
            ('bailar en fila', False, 'No.'),
            ('pintar trajes', False, 'No.')]),
    ],
    trucos=['Navidad → aguilandos.', 'La Unión → cante de las minas.'],
    errores=['Pensar que lo tradicional es aburrido.', 'Confundir cuadrilla con orquesta.', 'Olvidar preguntar a los mayores.'],
    videos=[('xdTySknuYvo', 'Rituales navideños en la Región de Murcia', 'Un Patrimonio de Cine')],
    mas=r'''<p>Aprende con tu familia una canción tradicional de tu pueblo y cántala en clase.</p>''',
)
