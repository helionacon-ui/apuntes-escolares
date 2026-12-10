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
    objetivo='Explicar qué es el sonido, distinguir sus cuatro cualidades (altura, duración, intensidad y timbre), diferenciar sonido, ruido y silencio, y cuidar la salud de los oídos.',
    flash=[
        'El sonido es una vibración que viaja por el aire.',
        'Altura: agudo o grave.',
        'Duración: largo o corto.',
        'Intensidad: fuerte (forte) o suave (piano).',
        'Timbre: lo que nos dice quién o qué suena.',
    ],
    cero=[
        'El canto de un pájaro es agudo; el bombo de una banda, grave.',
        'Una campana suena largo; una palmada, corto.',
        'Cuidado con los auriculares: si los oyen los demás, están demasiado altos.',
    ],
    fondo=[
        ('¿Qué es el sonido?', r'''<p>Cuando algo <b>vibra</b> (una cuerda, la piel de un tambor, nuestras cuerdas vocales), mueve el aire y esa vibración llega a nuestros oídos. El <b>ruido</b> es un sonido desordenado o molesto, y el <b>silencio</b> es la ausencia de sonido, que también forma parte de la música.</p>'''),
        ('Las cualidades', r'''<p><b>Altura</b>: depende de lo rápido que vibra; si vibra muy rápido, el sonido es <b>agudo</b>; si vibra despacio, <b>grave</b>. <b>Duración</b>: el tiempo que dura (<b>largo</b> o <b>corto</b>). <b>Intensidad</b>: la fuerza; en música se dice <b>piano</b> (suave) y <b>forte</b> (fuerte); <b>crescendo</b> es ir subiendo poco a poco. <b>Timbre</b>: el «color» del sonido, que nos permite reconocer una trompeta, un violín o una voz.</p>'''),
        ('Cuida tus oídos', r'''<p>Los sonidos muy fuertes dañan el oído para siempre. Baja el volumen de los auriculares, descansa de ellos y aléjate de los altavoces en las fiestas y los conciertos.</p>
<div class="box trap"><b>Cuidado</b> Si después de un ruido fuerte oyes un pitido, tus oídos te están avisando: necesitan silencio.</div>'''),
    ],
    reel='a5p-t7-sonido', sim=('cualidades', 'Juega con el sonido', 'Cambia la altura, la duración, la intensidad y el timbre. Mira cómo cambia la onda y pulsa para escucharla.'),
    ejemplos=[
        dict(t='Altura', enun='Ordena de grave a agudo: silbato, tuba, voz de un niño.',
             sol='<p>La tuba vibra muy despacio; el silbato, muy rápido.</p><p class="sol-ok">Tuba, voz de un niño, silbato.</p>'),
        dict(t='Intensidad', enun='La partitura dice «piano» y después «crescendo». ¿Cómo tocas?',
             sol='<p>Piano es suave; crescendo, cada vez más fuerte.</p><p class="sol-ok">Empiezas suave y vas subiendo el volumen poco a poco.</p>'),
        dict(t='Timbre', enun='Con los ojos cerrados distingues un piano de una guitarra tocando la misma nota. ¿Por qué cualidad?',
             sol='<p>Misma altura, pero distinto «color».</p><p class="sol-ok">Por el timbre.</p>'),
    ],
    test=[
        dict(q='Un sonido agudo es el que…', o=[
            ('vibra muy rápido', True, 'Como un silbato.'),
            ('vibra muy despacio', False, 'Eso es grave.'),
            ('dura mucho', False, 'Eso es duración.'),
            ('suena muy fuerte', False, 'Eso es intensidad.')]),
        dict(q='«Forte» significa…', o=[
            ('fuerte', True, 'Intensidad alta.'),
            ('suave', False, 'Eso es piano.'),
            ('agudo', False, 'No.'),
            ('rápido', False, 'No.')]),
        dict(q='La cualidad que nos permite reconocer quién suena es…', o=[
            ('el timbre', True, 'El color del sonido.'),
            ('la altura', False, 'No.'),
            ('la duración', False, 'No.'),
            ('la intensidad', False, 'No.')]),
        dict(q='¿Qué es bueno para los oídos?', o=[
            ('bajar el volumen de los auriculares', True, 'Y descansar.'),
            ('dormir con música alta', False, 'No.'),
            ('ponerse junto a los altavoces', False, 'Daña el oído.'),
            ('subir el volumen para tapar el ruido', False, 'No.')]),
    ],
    trucos=['Altura = agudo/grave, intensidad = fuerte/suave: no los confundas.', 'Piano = suave, forte = fuerte, como «fortaleza».'],
    errores=['Decir «más alto» cuando se quiere decir «más fuerte».', 'Pensar que el silencio no es música.', 'Llevar los auriculares al máximo.'],
    videos=[('vviXL9u_2V4', 'Cualidades del sonido explicadas paso a paso', 'Canal domisol - Música Fácil y Divertida')],
    mas=r'''<p>Haz un «mapa de sonidos» de tu calle: apunta qué oyes durante dos minutos y clasifícalo en agudo o grave, fuerte o suave.</p>''',
)
