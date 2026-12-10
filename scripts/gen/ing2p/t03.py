from svgs import *
from ._fig import tabla


def figs():
    rows = [('red', 'rojo', AC), ('blue', 'azul', C3), ('yellow', 'amarillo', C4), ('green', 'verde', C6)]
    f1 = tabla([(a, b, c) for a, b, c in rows], w=360, x2=100, size=16, label='Colours 1')
    rows2 = [('orange', 'naranja', AC), ('pink', 'rosa', C3), ('purple', 'morado', C4), ('black · white', 'negro · blanco', C6)]
    f2 = tabla([(a, b, c) for a, b, c in rows2], w=360, x2=154, size=16, label='Colours 2')
    return [('Colours 1', f1, 'Los colores del arcoíris: rainbow.'),
            ('Colours 2', f2, 'Brown = marrón. Grey = gris.')]


T = dict(
    n=3, id='colours', titulo='Colours', bloque='Colours', saberes=['A5', 'A3'],
    objetivo='Nombrar los colores en inglés y decir de qué color son las cosas.',
    flash=[
        'red, blue, yellow, green',
        'orange, pink, purple',
        'black, white, brown, grey',
        'What colour is it? — It’s red.',
        'Un color va antes de la cosa: a red ball.',
    ],
    cero=[
        'El mar es blue.',
        'Un limón es yellow.',
        'El arcoíris tiene muchos colores.',
    ],
    fondo=[
        ('Colours', '<p><i>red, blue, yellow, green, orange, pink, purple, brown, black, white, grey</i>. ¡Son muchos! Apréndelos poco a poco.</p>'),
        ('What colour is it?', '<p>Para preguntar el color: <i>What colour is it?</i> Respondemos: <i>It’s green.</i></p>'),
        ('A red ball', '<p>En inglés el color va <b>antes</b> de la cosa: <i>a <b>red</b> ball</i> (una pelota roja), <i>a <b>blue</b> car</i> (un coche azul).</p>\n<div class="box tip"><b>Juego</b> Veo, veo en inglés: «I spy something red».</div>'),
    ],
    reel='i2p-t3-colours', sim=('colours', 'Colours', 'Pulsa un color y escucha cómo se dice en inglés.'),
    ejemplos=[
        dict(t='Colour', enun='What colour is a banana?',
             sol='<p>Piensa en el color.</p><p class="sol-ok">It’s yellow.</p>'),
        dict(t='Order', enun='¿Cómo se dice «un coche rojo»?',
             sol='<p>Color antes.</p><p class="sol-ok">a red car</p>'),
        dict(t='Mix', enun='Red + yellow = …',
             sol='<p>Mezcla de pintura.</p><p class="sol-ok">orange</p>'),
    ],
    test=[
        dict(q='«Green» es…', o=[
            ('verde', True, 'Como la hierba.'),
            ('gris', False, 'Es grey.'),
            ('rojo', False, 'Es red.'),
            ('rosa', False, 'Es pink.')]),
        dict(q='Azul es…', o=[
            ('blue', True, 'Como el mar.'),
            ('black', False, 'Negro.'),
            ('brown', False, 'Marrón.'),
            ('white', False, 'Blanco.')]),
        dict(q='«Una pelota roja» es…', o=[
            ('a red ball', True, 'Color antes.'),
            ('a ball red', False, 'Orden del castellano.'),
            ('red a ball', False, 'No.'),
            ('a ball of red', False, 'No.')]),
        dict(q='What colour is the sun?', o=[
            ('yellow', True, 'Amarillo.'),
            ('purple', False, 'No.'),
            ('black', False, 'No.'),
            ('blue', False, 'No.')]),
    ],
    trucos=['Color antes de la cosa.', 'What colour is it? — It’s…'],
    errores=['Decir «a ball red».', 'Confundir brown (marrón) y black (negro).', 'Pronunciar «blue» como en castellano.'],
    videos=[('Ra5Xxrlb-kw', "Let's learn colors by singing", 'Smile and Learn - English')],
    mas='<p>Pinta un arcoíris y escribe el nombre de cada color en inglés.</p>',
)
