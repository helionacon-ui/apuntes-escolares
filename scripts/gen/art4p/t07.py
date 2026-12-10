import math
from svgs import *
from ._fig import tabla


def figs():
    b = ''
    def onda(x0, y0, ciclos, amp, c, w=170):
        pts = ' '.join(f'{x0 + x:.1f},{y0 - amp * math.sin(2 * math.pi * ciclos * x / w):.1f}' for x in range(0, w + 1, 2))
        return line(x0, y0, x0 + w, y0, MU, .8) + f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2.5"/>'
    b += onda(15, 55, 2, 30, C2) + txt(100, 108, 'grave (pocas vibraciones)', C2, 12.5, 'middle', True)
    b += onda(215, 55, 7, 30, C4) + txt(300, 108, 'agudo (muchas vibraciones)', C4, 12.5, 'middle', True)
    b += onda(15, 165, 3, 12, AC) + txt(100, 212, 'suave (piano)', AC, 12.5, 'middle', True)
    b += onda(215, 165, 3, 36, C5) + txt(300, 212, 'fuerte (forte)', C5, 12.5, 'middle', True)
    f1 = svg(400, 222, b, 'Altura e intensidad')
    rows = [('Altura', 'agudo o grave', C4), ('Duración', 'largo o corto', C3), ('Intensidad', 'fuerte o suave', C5), ('Timbre', 'quién suena: voz, flauta…', AC)]
    f2 = tabla(rows, x2=130, size=15, label='Cualidades del sonido')
    return [('Cómo se ve un sonido', f1, 'El sonido es una vibración que viaja por el aire hasta nuestros oídos.'),
            ('Cuatro cualidades', f2, 'Con el timbre reconoces la voz de tu madre por teléfono sin verla.')]


T = dict(
    n=7, id='sonido', titulo='El sonido y sus cualidades', bloque='Creación e interpretación', saberes=['B5'],
    objetivo='Distinguir sonido, ruido y silencio, y reconocer las cuatro cualidades del sonido: altura, duración, intensidad y timbre.',
    flash=[
        'Sonido, ruido y silencio.',
        'Altura: agudo o grave.',
        'Duración: largo o corto.',
        'Intensidad: fuerte o suave.',
        'Timbre: quién o qué suena.',
    ],
    cero=[
        'El canto de un pájaro es agudo; un trueno, grave.',
        'Reconoces la voz de tu amiga sin verla: es su timbre.',
        'En la biblioteca hablamos con intensidad suave.',
    ],
    fondo=[
        ('Sonido, ruido y silencio', r'''<p>El <b>sonido</b> es una vibración que viaja por el aire hasta nuestros oídos. Si es agradable y ordenado lo llamamos sonido musical; si es molesto, <b>ruido</b>. El <b>silencio</b> también es parte de la música.</p>'''),
        ('Las cualidades', r'''<p><b>Altura</b>: agudo (un silbato) o grave (un tambor grande). <b>Duración</b>: largo (una sirena) o corto (una palmada). <b>Intensidad</b>: fuerte (forte) o suave (piano). <b>Timbre</b>: lo que nos dice qué instrumento o qué persona suena.</p>'''),
        ('Cuidar el oído', r'''<p>Los ruidos muy fuertes dañan el oído. Baja el volumen de los cascos y aléjate de los altavoces en las fiestas. Cuidar el silencio también es cuidar a los demás.</p>
<div class="box tip"><b>Juego</b> Cierra los ojos y adivina qué objetos suenan: llaves, papel, agua…</div>'''),
    ],
    reel='a4p-t7-sonido', sim=('cualidades', 'Juega con el sonido', 'Cambia la altura, la duración, la intensidad y el timbre. Mira cómo cambia la onda y escucha el resultado.'),
    ejemplos=[
        dict(t='Altura', enun='¿Es agudo o grave el sonido de un contrabajo?',
             sol='<p>Instrumento grande.</p><p class="sol-ok">Grave.</p>'),
        dict(t='Intensidad', enun='¿Cómo es la intensidad de una nana?',
             sol='<p>Para dormir.</p><p class="sol-ok">Suave (piano).</p>'),
        dict(t='Timbre', enun='Suenan una flauta y un violín con la misma nota. ¿Qué cualidad los diferencia?',
             sol='<p>Quién suena.</p><p class="sol-ok">El timbre.</p>'),
    ],
    test=[
        dict(q='Un silbato tiene un sonido…', o=[
            ('agudo', True, 'Altura alta.'),
            ('grave', False, 'No.'),
            ('silencioso', False, 'No.'),
            ('largo siempre', False, 'No.')]),
        dict(q='La cualidad que dice si suena fuerte o suave es…', o=[
            ('la intensidad', True, 'Forte o piano.'),
            ('la altura', False, 'Agudo o grave.'),
            ('el timbre', False, 'Quién suena.'),
            ('la duración', False, 'Largo o corto.')]),
        dict(q='Reconocer la voz de alguien es gracias a…', o=[
            ('el timbre', True, 'Cada voz es distinta.'),
            ('la duración', False, 'No.'),
            ('la intensidad', False, 'No.'),
            ('el silencio', False, 'No.')]),
        dict(q='Una palmada es un sonido…', o=[
            ('corto', True, 'Dura poco.'),
            ('largo', False, 'No.'),
            ('grave siempre', False, 'No.'),
            ('silencioso', False, 'No.')]),
    ],
    trucos=['A-D-I-T: altura, duración, intensidad, timbre.', 'Piano = suave, forte = fuerte.'],
    errores=['Confundir agudo con fuerte.', 'Poner los cascos muy altos.', 'Pensar que el silencio no es música.'],
    videos=[('vviXL9u_2V4', 'Cualidades del sonido explicadas paso a paso', 'Canal domisol - Música Fácil y Divertida')],
    mas=r'''<p>Graba con permiso los sonidos de tu barrio y clasifícalos en agudos y graves, fuertes y suaves.</p>''',
)
