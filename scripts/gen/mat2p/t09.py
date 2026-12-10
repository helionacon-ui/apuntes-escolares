from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('En punto', 'la aguja larga en el 12', AC), ('Y cuarto', 'la aguja larga en el 3', C3), ('Y media', 'la aguja larga en el 6', C4), ('Menos cuarto', 'la aguja larga en el 9', C6)]
    f1 = tabla(rows, w=400, x2=120, size=15, label='Leer el reloj')
    rows2 = [('1 día', '24 horas', AC), ('1 semana', '7 días', C3), ('1 año', '12 meses', C4)]
    f2 = tabla(rows2, w=320, x2=130, size=16, label='El tiempo')
    return [('La aguja larga manda en los minutos', f1, 'La aguja corta señala la hora.'),
            ('Días, semanas y meses', f2, 'Lunes, martes, miércoles, jueves, viernes, sábado y domingo.')]


T = dict(
    n=9, id='tiempo', titulo='El reloj y el calendario', bloque='Medida', saberes=['B2'],
    objetivo='Leer la hora en punto, y cuarto, y media y menos cuarto en relojes de agujas y digitales, y usar los días de la semana, los meses y el calendario.',
    flash=[
        'Aguja corta: horas. Aguja larga: minutos.',
        'En punto, y cuarto, y media, menos cuarto.',
        '7 días tiene la semana.',
        '12 meses tiene el año.',
        'Ayer, hoy, mañana.',
    ],
    cero=[
        'Entras al cole a las nueve en punto.',
        'El recreo puede empezar a las once y media.',
        'Tu cumpleaños es un día del calendario.',
    ],
    fondo=[
        ('El reloj', '<p>El reloj de agujas tiene una <b>aguja corta</b> que señala la <b>hora</b> y una <b>aguja larga</b> que señala los <b>minutos</b>. Si la larga está en el 12, es <b>en punto</b>; en el 3, <b>y cuarto</b>; en el 6, <b>y media</b>; en el 9, <b>menos cuarto</b>.</p>'),
        ('El reloj digital', '<p>El reloj digital muestra la hora con números: <b>8:30</b> son las ocho y media; <b>4:15</b>, las cuatro y cuarto.</p>'),
        ('El calendario', '<p>La semana tiene <b>7 días</b>: lunes, martes, miércoles, jueves, viernes, sábado y domingo. El año tiene <b>12 meses</b>: enero, febrero, marzo, abril, mayo, junio, julio, agosto, septiembre, octubre, noviembre y diciembre.</p>\n<div class="box tip"><b>Idea</b> Marca en un calendario los cumpleaños de tu familia.</div>'),
    ],
    reel='m2p-t9-reloj', sim=('reloj', 'Pon la hora', 'Mueve la hora y los minutos. Mira dónde van las agujas y cómo se dice.'),
    ejemplos=[
        dict(t='Leer', enun='La aguja corta está en el 5 y la larga en el 12. ¿Qué hora es?',
             sol='<p>Larga en el 12: en punto.</p><p class="sol-ok">Las cinco en punto.</p>'),
        dict(t='Digital', enun='¿Cómo se dice 7:30?',
             sol='<p>30 minutos = y media.</p><p class="sol-ok">Las siete y media.</p>'),
        dict(t='Calendario', enun='Si hoy es martes, ¿qué día es mañana?',
             sol='<p>Sigue el orden.</p><p class="sol-ok">Miércoles.</p>'),
    ],
    test=[
        dict(q='La aguja corta marca…', o=[
            ('la hora', True, 'Las horas.'),
            ('los minutos', False, 'Es la larga.'),
            ('los días', False, 'No.'),
            ('los meses', False, 'No.')]),
        dict(q='Si la aguja larga está en el 6, es…', o=[
            ('y media', True, 'Media vuelta.'),
            ('en punto', False, 'Está en el 12.'),
            ('y cuarto', False, 'Está en el 3.'),
            ('menos cuarto', False, 'Está en el 9.')]),
        dict(q='¿Cuántos días tiene una semana?', o=[
            ('7', True, 'De lunes a domingo.'),
            ('5', False, 'Son los de cole.'),
            ('12', False, 'Son los meses.'),
            ('30', False, 'Son los de un mes.')]),
        dict(q='El mes que va después de marzo es…', o=[
            ('abril', True, 'Marzo, abril, mayo.'),
            ('febrero', False, 'Va antes.'),
            ('mayo', False, 'Va después de abril.'),
            ('junio', False, 'No.')]),
    ],
    trucos=['Corta = hora, larga = minutos.', '12 en punto, 3 y cuarto, 6 y media, 9 menos cuarto.'],
    errores=['Confundir las agujas.', 'Decir «las seis menos cuarto» cuando son las seis y cuarto.', 'Desordenar los días de la semana.'],
    videos=[('M77RobE9wIc', 'La hora: en punto, y cuarto, y media y menos cuarto', 'Smile and Learn - Español')],
    mas='<p>Haz un reloj de cartón con agujas que se muevan y practica las horas de tu día.</p>',
)
