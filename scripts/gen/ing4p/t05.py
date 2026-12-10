from svgs import *
from ._fig import tabla


def figs():
    rows = [('7:00', 'I get up', AC), ('7:30', 'I have breakfast', C2), ('9:00', 'I go to school', C3), ('2:00', 'I have lunch', C4), ('5:00', 'I do my homework', C5), ('9:00', 'I go to bed', C6)]
    f1 = tabla(rows, x2=80, size=15, label='My day')
    rows2 = [('I / You / We / They', 'play', AC), ('He / She / It', 'plays', C4), ('go · watch', 'goes · watches', C6)]
    f2 = tabla(rows2, x2=170, size=15, label='He / she: + s')
    return [('Daily routine', f1, 'It’s seven o’clock: son las siete en punto.'),
            ('The -s of he and she', f2, 'Con he, she e it el verbo añade -s.')]


T = dict(
    n=5, id='routine', titulo='My day', bloque='Daily life', saberes=['A3', 'A4', 'A5'],
    objetivo='Contar la rutina diaria con el presente simple, decir la hora en punto y y media, y nombrar los días de la semana.',
    flash=[
        'I get up at 7 o’clock.',
        'He gets up · She goes · He watches.',
        'What time is it? — It’s half past eight.',
        'Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday.',
        'Los días van con mayúscula.',
    ],
    cero=[
        'Cada mañana: I brush my teeth.',
        'Mi hermana: she brushes her teeth.',
        'On Saturday I don’t go to school!',
    ],
    fondo=[
        ('My routine', r'''<p>Para hablar de lo que haces todos los días usamos el <b>presente simple</b>: <i>I get up at seven. I have breakfast. I go to school at nine.</i></p>
<p>Con <b>he, she, it</b> el verbo lleva <b>-s</b>: <i>My dad gets up at six. My sister watches TV.</i></p>'''),
        ('The time', r'''<p><i>What time is it?</i> — <i>It’s eight o’clock</i> (8:00). <i>It’s half past eight</i> (8:30). Para decir a qué hora: <b>at</b>: <i>at nine o’clock</i>.</p>'''),
        ('Days of the week', r'''<p><i>Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday</i>. En inglés se escriben con <b>mayúscula</b>. Con días usamos <b>on</b>: <i>on Monday</i>.</p>
<div class="box tip"><b>Truco</b> Wednesday se escribe con «d» que no se pronuncia: «Wens-dei».</div>'''),
    ],
    reel='i4p-t5-routine', sim=('routine', 'My day', 'Elige quién, qué y cuándo, y escucha la frase. Mira cuándo el verbo lleva -s.'),
    ejemplos=[
        dict(t='Routine', enun='Write three things you do in the morning.',
             sol='<p>Presente simple.</p><p class="sol-ok">I get up. I have breakfast. I go to school.</p>'),
        dict(t='He / she', enun='Change: «I watch TV» → My brother…',
             sol='<p>-ch + es.</p><p class="sol-ok">My brother watches TV.</p>'),
        dict(t='Time', enun='Write: 10:30.',
             sol='<p>Y media = half past.</p><p class="sol-ok">It’s half past ten.</p>'),
    ],
    test=[
        dict(q='She ___ up at 8.', o=[
            ('gets', True, 'She → -s.'),
            ('get', False, 'Falta -s.'),
            ('getting', False, 'No.'),
            ('is get', False, 'No.')]),
        dict(q='The day after Monday is…', o=[
            ('Tuesday', True, 'Martes.'),
            ('Thursday', False, 'Es jueves.'),
            ('Sunday', False, 'Es domingo.'),
            ('Friday', False, 'Es viernes.')]),
        dict(q='5:30 is…', o=[
            ('half past five', True, 'Y media.'),
            ('five o’clock', False, 'Es 5:00.'),
            ('half past six', False, 'Es 6:30.'),
            ('quarter to five', False, 'No.')]),
        dict(q='I go to school ___ Monday.', o=[
            ('on', True, 'Días: on.'),
            ('in', False, 'No.'),
            ('at', False, 'At es para horas.'),
            ('of', False, 'No.')]),
    ],
    trucos=['He, she, it: ¡no te olvides de la -s!', 'at + hora · on + día.'],
    errores=['Decir *She get up.', 'Escribir los días con minúscula.', 'Decir *in Monday.'],
    videos=[('1eGkW3JnthI', 'What time is it? Telling the time song', 'Busy Beavers - Kids Learn ABCs 123s & More')],
    mas=r'''<p>Haz tu horario semanal en inglés y pégalo en la nevera.</p>''',
)
