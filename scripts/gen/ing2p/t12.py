from svgs import *
from ._fig import tabla


def figs():
    rows = [('Monday', 'lunes', AC), ('Tuesday', 'martes', C3), ('Wednesday', 'miércoles', C4), ('Thursday · Friday', 'jueves · viernes', C6), ('Saturday · Sunday', 'sábado · domingo', C2)]
    f1 = tabla([(a, b, c) for a, b, c in rows], w=367, x2=193, size=16, label='Days of the week')
    rows2 = [('spring', 'primavera', C3), ('summer', 'verano', C4), ('autumn', 'otoño', AC), ('winter', 'invierno', C6)]
    f2 = tabla([(a, b, c) for a, b, c in rows2], w=360, x2=100, size=16, label='Seasons')
    return [('Days of the week', f1, 'En inglés los días se escriben con mayúscula.'),
            ('Seasons', f2, 'Christmas es en winter.')]


T = dict(
    n=12, id='days', titulo='Days, seasons and festivals', bloque='Time', saberes=['A5', 'C1', 'C2'],
    objetivo='Decir los días de la semana y las estaciones en inglés y conocer algunas fiestas de países donde se habla inglés.',
    flash=[
        'Monday, Tuesday, Wednesday…',
        'Saturday and Sunday: weekend.',
        'spring, summer, autumn, winter',
        'Christmas, Halloween, Easter',
        'Happy birthday!',
    ],
    cero=[
        'Los días en inglés van con mayúscula: Monday.',
        'En Reino Unido celebran Bonfire Night en noviembre.',
        'Happy birthday! = ¡feliz cumpleaños!',
    ],
    fondo=[
        ('Days', '<p><i>Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday</i>. El sábado y el domingo son el <i>weekend</i>. En inglés se escriben con <b>mayúscula</b>.</p>'),
        ('Seasons', '<p><i>spring</i> (primavera: flores), <i>summer</i> (verano: calor y playa), <i>autumn</i> (otoño: caen las hojas) y <i>winter</i> (invierno: frío).</p>'),
        ('Festivals', '<p>En los países donde se habla inglés celebran <i>Christmas</i> (Navidad), <i>Halloween</i> (31 de octubre), <i>Easter</i> (Pascua) y <i>Thanksgiving</i> (en Estados Unidos). Y siempre: <i>Happy birthday!</i></p>\n<div class="box tip"><b>Canta</b> Canta los días de la semana con una melodía que ya conozcas.</div>'),
    ],
    reel='i2p-t12-days', sim=('days', 'Days and seasons', 'Responde preguntas sobre los días, las estaciones y las fiestas.'),
    ejemplos=[
        dict(t='Day', enun='What day is after Friday?',
             sol='<p>…Thursday, Friday…</p><p class="sol-ok">Saturday.</p>'),
        dict(t='Season', enun='It’s hot and we go to the beach. What season is it?',
             sol='<p>Calor.</p><p class="sol-ok">Summer.</p>'),
        dict(t='Festival', enun='¿Qué dices el día del cumpleaños de un amigo?',
             sol='<p>Feliz cumpleaños.</p><p class="sol-ok">Happy birthday!</p>'),
    ],
    test=[
        dict(q='«Monday» es…', o=[
            ('lunes', True, 'Primer día de cole.'),
            ('martes', False, 'Es Tuesday.'),
            ('domingo', False, 'Es Sunday.'),
            ('sábado', False, 'Es Saturday.')]),
        dict(q='Invierno es…', o=[
            ('winter', True, 'Frío.'),
            ('summer', False, 'Verano.'),
            ('spring', False, 'Primavera.'),
            ('autumn', False, 'Otoño.')]),
        dict(q='El fin de semana es…', o=[
            ('weekend', True, 'Saturday and Sunday.'),
            ('weekday', False, 'No.'),
            ('Monday', False, 'No.'),
            ('winter', False, 'No.')]),
        dict(q='Christmas es en…', o=[
            ('December', True, 'Diciembre.'),
            ('July', False, 'No.'),
            ('April', False, 'No.'),
            ('August', False, 'No.')]),
    ],
    trucos=['Días con mayúscula.', 'Weekend: Saturday y Sunday.'],
    errores=['Escribir los días con minúscula en inglés.', 'Confundir Tuesday y Thursday.', 'Decir «Wednesday» tal como se escribe: suena «uénsdei».'],
    videos=[('7AvNq2CQnOI', 'Days of the week song', 'KidsTV123')],
    mas='<p>Haz un calendario de la semana en inglés y apunta qué haces cada día.</p>',
)
