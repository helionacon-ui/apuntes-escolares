from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Percusión', 'se golpean o agitan', C4), ('Cuerda', 'tienen cuerdas', AC), ('Viento', 'se soplan', C2)], w=360, x2=116, size=16, label='Familias de instrumentos')
    f2 = tabla([('Percusión', 'tambor, maracas, pandereta', C4), ('Cuerda', 'guitarra, violín, laúd', AC), ('Viento', 'flauta, trompeta', C2)], w=369, x2=116, size=16, label='Ejemplos')
    return [('Familias de instrumentos', f1, 'Hay instrumentos de todo el mundo.'),
            ('Ejemplos', f2, 'Las castañuelas son de percusión.')]


T = dict(
    n=10, id='instrumentos', titulo='Los instrumentos', bloque='Música', saberes=['B6', 'A1'],
    objetivo='Reconocer instrumentos de percusión, cuerda y viento por su forma y su sonido, y fabricar instrumentos con material reciclado.',
    flash=[
        'Percusión: se golpean o agitan.',
        'Cuerda: tienen cuerdas.',
        'Viento: se soplan.',
        'Cada uno suena distinto.',
        'Podemos fabricar instrumentos.',
    ],
    cero=[
        'En las bandas de música de los pueblos hay muchos instrumentos de viento.',
        'Las cuadrillas usan guitarras y laúdes.',
        'Un bote con arroz es una maraca.',
    ],
    fondo=[
        ('Percusión', '<p>Los instrumentos de <b>percusión</b> suenan al <b>golpearlos</b> o <b>agitarlos</b>: tambor, pandereta, maracas, triángulo, castañuelas.</p>'),
        ('Cuerda y viento', '<p>Los de <b>cuerda</b> tienen cuerdas que se pulsan o se frotan: guitarra, laúd, violín. Los de <b>viento</b> suenan al <b>soplar</b>: flauta, trompeta, clarinete.</p>'),
        ('Fabrica instrumentos', '<p>Con material reciclado podemos hacer instrumentos: un bote con arroz (maraca), una caja con gomas (guitarra), una lata con globo (tambor).</p>\n<div class="box tip"><b>Taller</b> Haz unas maracas con dos botes de yogur, garbanzos y cinta adhesiva.</div>'),
    ],
    reel='a2p-t10-instrumentos', sim=('instrumentos', 'Toca los instrumentos', 'Pulsa un instrumento, escucha su sonido y descubre su familia.'),
    ejemplos=[
        dict(t='Familia', enun='¿De qué familia es el tambor?',
             sol='<p>Se golpea.</p><p class="sol-ok">Percusión.</p>'),
        dict(t='Familia', enun='¿De qué familia es la flauta?',
             sol='<p>Se sopla.</p><p class="sol-ok">Viento.</p>'),
        dict(t='Fabricar', enun='¿Cómo harías una maraca?',
             sol='<p>Algo que suene al agitarlo.</p><p class="sol-ok">Con un bote cerrado y arroz o garbanzos dentro.</p>'),
    ],
    test=[
        dict(q='La guitarra es de…', o=[
            ('cuerda', True, 'Tiene cuerdas.'),
            ('viento', False, 'No.'),
            ('percusión', False, 'No.'),
            ('ninguna', False, 'No.')]),
        dict(q='La trompeta es de…', o=[
            ('viento', True, 'Se sopla.'),
            ('cuerda', False, 'No.'),
            ('percusión', False, 'No.'),
            ('agua', False, 'No.')]),
        dict(q='Las castañuelas son de…', o=[
            ('percusión', True, 'Se golpean.'),
            ('viento', False, 'No.'),
            ('cuerda', False, 'No.'),
            ('ninguna', False, 'No.')]),
        dict(q='¿Qué instrumento se sopla?', o=[
            ('la flauta', True, 'Viento.'),
            ('el tambor', False, 'No.'),
            ('el violín', False, 'No.'),
            ('las maracas', False, 'No.')]),
    ],
    trucos=['Golpear: percusión. Cuerdas: cuerda. Soplar: viento.', 'Cada instrumento tiene su timbre.'],
    errores=['Pensar que el piano es de viento.', 'Golpear fuerte los instrumentos y romperlos.', 'Confundir violín y guitarra.'],
    videos=[('Ieuxuvo3wF0', 'Los instrumentos de cuerda para niños (episodio 1)', 'Smile and Learn - Español')],
    mas='<p>Fabrica un instrumento con material reciclado y toca el pulso de una canción.</p>',
)
