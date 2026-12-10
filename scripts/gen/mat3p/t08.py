import math
from svgs import *
from ._fig import tabla


def figs():
    b = f'<circle cx="100" cy="100" r="85" fill="none" stroke="{FG}" stroke-width="3"/>'
    for k in range(1, 13):
        a = math.radians(k * 30 - 90)
        b += txt(100 + 68 * math.cos(a), 105 + 68 * math.sin(a), str(k), FG, 15, 'middle', True)
    ah = math.radians(4 * 30 + 22.5 - 90)
    b += line(100, 100, 100 + 45 * math.cos(ah), 100 + 45 * math.sin(ah), C4, 6)
    b += line(100, 100, 100 + 68 * math.cos(math.radians(45 * 6 - 90)), 100 + 68 * math.sin(math.radians(45 * 6 - 90)), AC, 3.5)
    b += txt(290, 80, '16:45', FG, 26, 'middle', True) + txt(290, 115, 'las cinco menos cuarto', MU, 13) + txt(290, 135, 'de la tarde', MU, 13)
    f1 = svg(380, 200, b, 'Reloj analógico y digital')
    rows = [('1 minuto', '60 segundos', AC), ('1 hora', '60 minutos', C2), ('1 día', '24 horas', C3), ('1 semana', '7 días', C4), ('1 año', '12 meses · 365 días (366 bisiesto)', C5)]
    f2 = tabla(rows, x2=110, size=15, label='Unidades de tiempo')
    return [('Leer la hora', f1, 'Aguja corta: horas. Aguja larga: minutos. Cada número son 5 minutos.'),
            ('Cuánto dura', f2, 'Un siglo son 100 años.')]


T = dict(
    n=8, id='tiempo', titulo='La hora y el calendario', bloque='Medida', saberes=['B2'],
    objetivo='Leer la hora en relojes analógicos y digitales, pasar de una forma a otra, usar el calendario y calcular duraciones sencillas.',
    flash=[
        'Aguja corta: horas. Aguja larga: minutos.',
        'En punto, y cuarto, y media, menos cuarto.',
        'Reloj digital de 24 horas: las 16:00 son las 4 de la tarde.',
        '1 hora = 60 minutos; 1 día = 24 horas.',
        'El año tiene 12 meses y 365 días (366 en bisiesto).',
    ],
    cero=[
        'Si el cole empieza a las 9:00 y acaba a las 14:00, estás 5 horas.',
        'Las 20:30 son las ocho y media de la tarde.',
        'Febrero tiene 28 días, y 29 en los años bisiestos.',
    ],
    fondo=[
        ('El reloj', r'''<p>En el reloj de agujas, la <b>aguja corta</b> marca las horas y la <b>larga</b>, los minutos. Cada número equivale a <b>5 minutos</b>. Decimos «en punto» (:00), «y cuarto» (:15), «y media» (:30) y «menos cuarto» (:45 de la hora anterior).</p>'''),
        ('Reloj digital', r'''<p>Los relojes digitales pueden usar <b>24 horas</b>: después de las 12:00 siguen 13:00, 14:00… Para pasarlo a la forma habitual, resta 12: 17:30 son las cinco y media de la tarde.</p>'''),
        ('Calendario y duraciones', r'''<p>El año tiene <b>12 meses</b> y <b>365 días</b>; cada 4 años hay un año <b>bisiesto</b> con 366. Para calcular cuánto dura algo, cuenta desde el principio hasta el final: de 10:45 a 12:15 van 1 hora y media.</p>
<div class="box tip"><b>Truco</b> Meses de 31 días: cuéntalos con los nudillos de la mano.</div>'''),
    ],
    reel='m3p-t8-hora', sim=('reloj', 'Pon la hora', 'Mueve las horas y los minutos. Mira el reloj de agujas, el digital y cómo se dice.'),
    ejemplos=[
        dict(t='Leer', enun='Un reloj digital marca 19:15. ¿Cómo lo dices?',
             sol='<p>19 − 12 = 7.</p><p class="sol-ok">Las siete y cuarto de la tarde.</p>'),
        dict(t='Duración', enun='Una película empieza a las 17:30 y dura 1 h 45 min. ¿A qué hora acaba?',
             sol='<p>17:30 + 1 h = 18:30; + 45 min = 19:15.</p><p class="sol-ok">A las 19:15.</p>'),
        dict(t='Calendario', enun='Hoy es 26 de marzo. ¿Qué día será dentro de 10 días?',
             sol='<p>Marzo tiene 31 días: del 26 al 31 van 5; faltan 5 más.</p><p class="sol-ok">El 5 de abril.</p>'),
    ],
    test=[
        dict(q='Las 15:00 son…', o=[
            ('las tres de la tarde', True, '15 − 12 = 3.'),
            ('las cinco', False, 'No.'),
            ('las tres de la mañana', False, 'Esas son las 3:00.'),
            ('la una', False, 'No.')]),
        dict(q='¿Cuántos minutos tiene una hora?', o=[
            ('60', True, 'Sesenta.'),
            ('100', False, 'No.'),
            ('24', False, 'Son las horas de un día.'),
            ('30', False, 'Es media hora.')]),
        dict(q='Las «seis menos cuarto» son las…', o=[
            ('5:45', True, 'Faltan 15 min para las 6.'),
            ('6:15', False, 'Esas son las seis y cuarto.'),
            ('6:45', False, 'No.'),
            ('5:15', False, 'No.')]),
        dict(q='Un año bisiesto tiene…', o=[
            ('366 días', True, 'Febrero tiene 29.'),
            ('365 días', False, 'Ese es el normal.'),
            ('360 días', False, 'No.'),
            ('400 días', False, 'No.')]),
    ],
    trucos=['De 13:00 en adelante, resta 12.', 'Cuarto = 15 min; media = 30 min.'],
    errores=['Confundir la aguja corta con la larga.', 'Decir «las cinco y cuarenta y cinco» en vez de «las seis menos cuarto» (las dos valen, pero hay que saber las dos).', 'Olvidar que no todos los meses tienen 30 días.'],
    videos=[('M77RobE9wIc', 'La hora: en punto, y cuarto, y media y menos cuarto', 'Smile and Learn - Español')],
    mas=r'''<p>Haz tu horario de la semana con las horas en formato de 24 horas. En 6.º verás los ángulos, que también se miden en el reloj.</p>''',
)
