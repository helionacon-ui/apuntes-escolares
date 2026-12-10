from svgs import *
from ._fig import tabla


def figs():
    rows = [('spring', 'March, April, May', AC), ('summer', 'June, July, August', C4), ('autumn', 'September, October, November', C3), ('winter', 'December, January, February', C2)]
    f1 = tabla(rows, x2=110, size=15, label='Seasons and months')
    rows2 = [('Halloween', '31st October', AC), ('Bonfire Night', '5th November (UK)', C3), ('Christmas', '25th December', C4), ('Easter', 'March or April', C6)]
    f2 = tabla(rows2, x2=140, size=15, label='Festivals')
    return [('The year', f1, 'Las estaciones del hemisferio norte, como en España.'),
            ('Celebrations', f2, 'Los meses se escriben con mayúscula.')]


T = dict(
    n=12, id='festivals', titulo='Months, seasons and festivals', bloque='Culture', saberes=['A5', 'C1', 'C2'],
    objetivo='Decir los meses y las estaciones, la fecha de tu cumpleaños y conocer fiestas de países de habla inglesa comparándolas con las nuestras.',
    flash=[
        'January, February, March… December.',
        'spring, summer, autumn, winter.',
        'My birthday is in May.',
        'Halloween, Christmas, Easter.',
        'Happy birthday! · Merry Christmas!',
    ],
    cero=[
        'En Murcia, en primavera, se celebra el Bando de la Huerta.',
        'En Reino Unido, el 5 de noviembre hay hogueras: Bonfire Night.',
        'Meses y días van con mayúscula en inglés.',
    ],
    fondo=[
        ('Months and seasons', r'''<p><i>January, February, March, April, May, June, July, August, September, October, November, December</i>. Estaciones: <i>spring, summer, autumn, winter</i>. Con meses y estaciones usamos <b>in</b>: <i>in July, in winter</i>.</p>
<p><i>When’s your birthday? — It’s in October.</i></p>'''),
        ('Festivals', r'''<p>En países de habla inglesa celebran <b>Halloween</b> (31 de octubre, disfraces y «trick or treat»), <b>Bonfire Night</b> en el Reino Unido (5 de noviembre, hogueras y fuegos artificiales), <b>Christmas</b> (25 de diciembre) y <b>Easter</b> (Pascua, con huevos de chocolate).</p>'''),
        ('Our festivals', r'''<p>Nosotros tenemos Semana Santa, el Bando de la Huerta, Carthagineses y Romanos o las fiestas de tu pueblo. ¡Puedes explicarlas en inglés! <i>In September there’s a big festival in Cartagena.</i></p>
<div class="box tip"><b>Idea</b> Compara una fiesta de aquí y una de allí: ¿en qué se parecen?</div>'''),
    ],
    reel='i4p-t12-festivals', sim=('months', 'Months and festivals', 'Responde preguntas sobre meses, estaciones y fiestas.'),
    ejemplos=[
        dict(t='Birthday', enun='Answer: When’s your birthday?',
             sol='<p>It’s in + mes.</p><p class="sol-ok">It’s in March.</p>'),
        dict(t='Seasons', enun='Which season is it in July in Spain?',
             sol='<p>Hace calor.</p><p class="sol-ok">It’s summer.</p>'),
        dict(t='Festivals', enun='What do people say on 25th December?',
             sol='<p>Navidad.</p><p class="sol-ok">Merry Christmas!</p>'),
    ],
    test=[
        dict(q='The month after August is…', o=[
            ('September', True, 'Septiembre.'),
            ('July', False, 'Va antes.'),
            ('October', False, 'Va después de septiembre.'),
            ('June', False, 'No.')]),
        dict(q='Halloween is on…', o=[
            ('31st October', True, 'La noche antes de Todos los Santos.'),
            ('25th December', False, 'Es Navidad.'),
            ('1st January', False, 'Año Nuevo.'),
            ('5th November', False, 'Es Bonfire Night.')]),
        dict(q='My birthday is ___ June.', o=[
            ('in', True, 'Meses: in.'),
            ('on', False, 'On es para días.'),
            ('at', False, 'At es para horas.'),
            ('of', False, 'No.')]),
        dict(q='«Otoño» is…', o=[
            ('autumn', True, 'O fall en EE. UU.'),
            ('spring', False, 'Primavera.'),
            ('summer', False, 'Verano.'),
            ('winter', False, 'Invierno.')]),
    ],
    trucos=['in + mes / estación.', 'Mayúscula en meses y días.'],
    errores=['Escribir *january en minúscula.', 'Decir *on May.', 'Pensar que todas las fiestas son iguales en todos los países.'],
    videos=[('Y-Idcas93f8', 'Months of the year song', 'FreddiesVilleVideos')],
    mas=r'''<p>Haz un calendario en inglés con los cumpleaños de tu familia y las fiestas del año.</p>''',
)
