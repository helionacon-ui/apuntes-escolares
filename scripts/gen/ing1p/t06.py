from svgs import *
from ._fig import tabla


def figs():
    rows = [('head', 'cabeza', AC), ('arm', 'brazo', C3), ('leg', 'pierna', C4), ('hand · foot', 'mano · pie', C6)]
    f1 = tabla([(a, b, c) for a, b, c in rows], w=360, x2=135, size=16, label='Body')
    rows2 = [('eyes', 'ojos', AC), ('ears', 'orejas', C3), ('nose', 'nariz', C4), ('mouth', 'boca', C6)]
    f2 = tabla([(a, b, c) for a, b, c in rows2], w=360, x2=100, size=16, label='Face')
    return [('Body', f1, 'Two feet: un pie es foot, dos son feet.'),
            ('Face', f2, 'Face = cara.')]


T = dict(
    n=6, id='body', titulo='My body', bloque='Me', saberes=['A5', 'A3', 'A6'],
    objetivo='Nombrar las partes del cuerpo y de la cara en inglés y seguir canciones y juegos de movimiento.',
    flash=[
        'head, arms, legs',
        'hands, feet',
        'eyes, ears, nose, mouth',
        'Touch your nose!',
        'I’ve got two eyes.',
    ],
    cero=[
        'Hay canciones para mover la cabeza, los hombros, las rodillas y los pies.',
        'Wash your hands = lávate las manos.',
        'Ten fingers = diez dedos.',
    ],
    fondo=[
        ('My body', '<p><i>head</i> (cabeza), <i>shoulders</i> (hombros), <i>arms</i> (brazos), <i>hands</i> (manos), <i>legs</i> (piernas), <i>knees</i> (rodillas), <i>feet</i> (pies).</p>'),
        ('My face', '<p><i>eyes</i> (ojos), <i>ears</i> (orejas), <i>nose</i> (nariz), <i>mouth</i> (boca), <i>hair</i> (pelo).</p>'),
        ('I’ve got…', '<p>Para decir lo que tienes: <i>I’ve got two eyes. I’ve got ten fingers.</i> Para jugar: <i>Touch your nose!</i> (¡Tócate la nariz!)</p>\n<div class="box tip"><b>Juego</b> Tu familia dice «Touch your…» y tú tocas esa parte del cuerpo.</div>'),
    ],
    reel='i1p-t6-body', sim=('body', 'My body', 'Mira el dibujo, escucha y elige la parte del cuerpo.'),
    ejemplos=[
        dict(t='Touch', enun='¿Qué tocas si oyes «Touch your ears»?',
             sol='<p>Ears = orejas.</p><p class="sol-ok">Las orejas.</p>'),
        dict(t='I’ve got', enun='Di: «Tengo dos manos».',
             sol='<p>I’ve got…</p><p class="sol-ok">I’ve got two hands.</p>'),
        dict(t='Plural', enun='Un pie: foot. Dos pies:',
             sol='<p>Es especial.</p><p class="sol-ok">feet</p>'),
    ],
    test=[
        dict(q='«Nose» es…', o=[
            ('nariz', True, 'En la cara.'),
            ('boca', False, 'Es mouth.'),
            ('oreja', False, 'Es ear.'),
            ('ojo', False, 'Es eye.')]),
        dict(q='Pierna es…', o=[
            ('leg', True, 'Para andar.'),
            ('arm', False, 'Brazo.'),
            ('head', False, 'Cabeza.'),
            ('hand', False, 'Mano.')]),
        dict(q='«Touch your head» significa…', o=[
            ('tócate la cabeza', True, 'Orden.'),
            ('mueve los pies', False, 'No.'),
            ('abre la boca', False, 'No.'),
            ('cierra los ojos', False, 'No.')]),
        dict(q='Dos pies en inglés:', o=[
            ('two feet', True, 'Plural especial.'),
            ('two foots', False, 'No.'),
            ('two foot', False, 'No.'),
            ('two feets', False, 'No.')]),
    ],
    trucos=['Head, shoulders, knees and toes.', 'Foot → feet.'],
    errores=['Decir «foots».', 'Confundir hand (mano) y head (cabeza).', 'Olvidar la -s del plural: two eye.'],
    videos=[('ZanHgPprl-0', 'Head, shoulders, knees and toes (sing it)', 'Super Simple Songs - Kids Songs')],
    mas='<p>Baila una canción de partes del cuerpo en inglés con tu familia.</p>',
)
