from svgs import *
from ._fig import tabla
import math


def figs():
    rows = [('13 · 30', 'thirteen · thirty', AC), ('15 · 50', 'fifteen · fifty', C2), ('100', 'a hundred', C3), ('1st · 2nd · 3rd', 'first · second · third', C4), ('21st', 'twenty-first', C5)]
    f1 = tabla(rows, x2=130, size=15, label='Numbers')
    b = ''
    cx, cy, r = 100, 100, 80
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{C2}" fill-opacity=".1" stroke="{C2}" stroke-width="3"/>'
    for k in range(12):
        a = math.radians(90 - k * 30)
        b += txt(cx + 64 * math.cos(a), cy - 64 * math.sin(a) + 5, str(12 if k == 0 else k), FG, 14)
    b += line(cx, cy, cx + 55 * math.cos(math.radians(90 - 3 * 30 - 7.5)), cy - 55 * math.sin(math.radians(90 - 3 * 30 - 7.5)), FG, 4)
    b += line(cx, cy, cx + 70, cy, C4, 3)
    b += txt(205, 60, "It’s three o’clock?", MU, 14, 'start') + txt(205, 90, 'No!', MU, 14, 'start')
    b += txt(205, 125, "It’s quarter past three.", C4, 15, 'start', True) + txt(205, 150, '(las tres y cuarto: 3:15)', MU, 13, 'start')
    f2 = svg(400, 200, b, 'What time is it?')
    b = ''
    return [('Thirteen or thirty?', f1, 'En «thirteen» el acento va al final (thir-TEEN); en «thirty», al principio (THIR-ty).'),
            ('Telling the time', f2, 'past = y; to = menos; quarter = cuarto; half = media.')]


T = dict(
    n=2, id='numbers-time', titulo='Numbers, dates and time', bloque='Me and my world', saberes=['A5', 'A6'],
    objetivo='Usar los números hasta el 100 y los ordinales, decir los días de la semana, los meses y las fechas, y preguntar y decir la hora.',
    flash=[
        'Days: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday.',
        'Months: January … December (con mayúscula).',
        'Dates: the 4th of May (May the fourth).',
        'What time is it? It’s half past five (5:30).',
        'quarter past = y cuarto · quarter to = menos cuarto.',
    ],
    cero=[
        'En inglés, los días y los meses se escriben con mayúscula.',
        'Para las fechas se usan los ordinales: first, second, third…',
        '«o’clock» es «en punto».',
    ],
    fondo=[
        ('Numbers', r'''<p>Del 13 al 19 acaban en <b>-teen</b>: <i>thirteen, fourteen…</i>. Las decenas acaban en <b>-ty</b>: <i>twenty, thirty, forty</i> (sin u), <i>fifty</i>. Para unir: <i>twenty-five, sixty-three</i>.</p>
<p>Ordinales: <i>first (1st), second (2nd), third (3rd)</i> y luego <b>-th</b>: <i>fourth, fifth, twelfth, twentieth</i>.</p>'''),
        ('Days, months and dates', r'''<p><i>When’s your birthday? — It’s on the 15th of March.</i></p>
<p>Las estaciones: <i>spring, summer, autumn, winter</i>. Usamos <b>on</b> con días y fechas (<i>on Monday, on 3rd June</i>) e <b>in</b> con meses y estaciones (<i>in July, in winter</i>).</p>'''),
        ('Telling the time', r'''<ul><li>3:00 → <i>It’s three o’clock.</i></li><li>3:15 → <i>It’s quarter past three.</i></li><li>3:30 → <i>It’s half past three.</i></li><li>3:45 → <i>It’s quarter to four.</i></li><li>3:10 → <i>It’s ten past three.</i> · 3:50 → <i>It’s ten to four.</i></li></ul>
<div class="box trap"><b>Cuidado</b> «Half past three» es las tres y media, no las dos y media.</div>'''),
    ],
    reel='i6p-t2-time', sim=('numeros', 'Listen and choose', 'Pulsa para escuchar y elige el número o la fecha que oyes.'),
    ejemplos=[
        dict(t='Fecha', enun='Write in English: «Mi cumpleaños es el 22 de octubre».',
             sol='<p>Ordinal + of + mes.</p><p class="sol-ok">My birthday is on the 22nd of October.</p>'),
        dict(t='Hora', enun='What time is it? 7:45.',
             sol='<p>Faltan 15 minutos para las 8.</p><p class="sol-ok">It’s quarter to eight.</p>'),
        dict(t='Números', enun='Write in words: 48 and 90.',
             sol='<p>forty (sin u) + eight; ninety.</p><p class="sol-ok">forty-eight · ninety.</p>'),
    ],
    test=[
        dict(q='«Miércoles» is…', o=[
            ('Wednesday', True, 'Se escribe con una d muda: Wed-nes-day.'),
            ('Thursday', False, 'Es jueves.'),
            ('Tuesday', False, 'Es martes.'),
            ('Monday', False, 'Es lunes.')]),
        dict(q='It’s half past two =', o=[
            ('2:30', True, 'half past = y media.'),
            ('1:30', False, 'Error típico.'),
            ('2:15', False, 'Eso es quarter past two.'),
            ('2:45', False, 'Eso es quarter to three.')]),
        dict(q='«40» in English is…', o=[
            ('forty', True, 'Sin u.'),
            ('fourty', False, 'Error típico: no lleva u.'),
            ('fourteen', False, 'Eso es 14.'),
            ('four', False, 'Eso es 4.')]),
        dict(q='My birthday is ___ June.', o=[
            ('in', True, 'in + mes.'),
            ('on', False, 'on va con días y fechas.'),
            ('at', False, 'at va con horas.'),
            ('of', False, 'No.')]),
    ],
    trucos=['Canta los días de la semana con una melodía que conozcas.', 'at + hora · on + día · in + mes.'],
    errores=['Escribir los meses con minúscula.', 'Confundir thirteen y thirty al escuchar.', 'Escribir «fourty».'],
    videos=[('1eGkW3JnthI', 'What time is it? Telling the time song', 'Busy Beavers - Kids Learn ABCs 123s & More')],
    mas=r'''<p>Haz un calendario de cumpleaños de la clase en inglés. En ESO usarás las fechas y las horas para quedar y hacer planes.</p>''',
)
