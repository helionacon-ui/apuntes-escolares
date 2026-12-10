from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Día', 'vemos el sol', C3), ('Noche', 'luna y estrellas', C2), ('Sol', 'nos da luz y calor', C4), ('Tierra', 'es redonda y gira', C6)], w=360, x2=100, size=16, label='El cielo')
    f2 = tabla([('Soleado', '☀ gorra y agua', C3), ('Lluvioso', '☂ paraguas', C2), ('Nublado', '☁ chaqueta', AC), ('Ventoso', 'cortavientos', C6)], w=360, x2=106, size=16, label='El tiempo que hace')
    return [('El cielo', f1, 'La Tierra gira: por eso hay día y noche.'),
            ('El tiempo que hace', f2, 'En la Región hay muchos días de sol.')]


T = dict(
    n=10, id='cielo', titulo='El cielo y el tiempo', bloque='Sociedades y territorios', saberes=['C1'],
    objetivo='Observar el cielo de día y de noche, saber que la Tierra es redonda y gira, y reconocer el tiempo que hace para vestirnos bien.',
    flash=[
        'De día vemos el sol.',
        'De noche, la luna y las estrellas.',
        'La Tierra es redonda y gira.',
        'Soleado, nublado, lluvioso, ventoso.',
        'Nos vestimos según el tiempo.',
    ],
    cero=[
        'En verano el sol calienta mucho en Murcia.',
        'La luna cambia de forma cada noche.',
        'Cuando llueve, crecen las plantas.',
    ],
    fondo=[
        ('Día y noche', '<p>De <b>día</b> vemos el <b>Sol</b>, que nos da luz y calor. De <b>noche</b> vemos la <b>Luna</b> y las <b>estrellas</b>. La <b>Tierra</b> es redonda como una pelota y <b>gira</b>: por eso hay día y noche.</p>'),
        ('El tiempo', '<p>El tiempo puede estar <b>soleado</b>, <b>nublado</b>, <b>lluvioso</b> o <b>ventoso</b>; puede hacer <b>calor</b> o <b>frío</b>. En la Región de Murcia llueve poco y hay muchos días de sol.</p>'),
        ('Vestirse bien', '<p>Si hace sol: gorra, agua y crema. Si llueve: chubasquero y botas. Si hace frío: abrigo y bufanda.</p>\n<div class="box tip"><b>Observa</b> Dibuja la Luna cada noche durante una semana: ¿cambia?</div>'),
    ],
    reel='c2p-t10-cielo', sim=('cielo', 'El tiempo y el cielo', 'Elige el tiempo que hace y mira qué te pones. Luego responde las preguntas.'),
    ejemplos=[
        dict(t='Día', enun='¿Qué vemos en el cielo de día?',
             sol='<p>Luz y calor.</p><p class="sol-ok">El Sol.</p>'),
        dict(t='Tiempo', enun='Hay nubes negras y cae agua. ¿Qué tiempo hace?',
             sol='<p>Agua.</p><p class="sol-ok">Está lluvioso.</p>'),
        dict(t='Ropa', enun='Hace mucho sol en la playa. ¿Qué llevas?',
             sol='<p>Protección.</p><p class="sol-ok">Gorra, agua y crema solar.</p>'),
    ],
    test=[
        dict(q='De noche vemos…', o=[
            ('la Luna y las estrellas', True, 'Si no hay nubes.'),
            ('el Sol', False, 'Es de día.'),
            ('el arcoíris', False, 'No.'),
            ('nada nunca', False, 'No.')]),
        dict(q='La Tierra es…', o=[
            ('redonda', True, 'Como una pelota.'),
            ('plana', False, 'No.'),
            ('cuadrada', False, 'No.'),
            ('triangular', False, 'No.')]),
        dict(q='Si llueve, me pongo…', o=[
            ('chubasquero y botas', True, 'Para no mojarme.'),
            ('bañador', False, 'No.'),
            ('sandalias', False, 'No.'),
            ('gorra solo', False, 'No.')]),
        dict(q='El Sol nos da…', o=[
            ('luz y calor', True, 'Es una estrella.'),
            ('lluvia', False, 'No.'),
            ('frío', False, 'No.'),
            ('viento', False, 'No.')]),
    ],
    trucos=['Día: Sol. Noche: Luna y estrellas.', 'Vístete según el tiempo.'],
    errores=['Mirar el Sol directamente.', 'Pensar que el Sol se apaga por la noche.', 'Ir sin agua ni gorra en días de calor.'],
    videos=[('cnHqYcLDTQ4', 'El sistema solar: los planetas y el Sol', 'radiocfg')],
    mas='<p>Haz un calendario del tiempo y dibuja cada día si hace sol, nubes, lluvia o viento.</p>',
)
