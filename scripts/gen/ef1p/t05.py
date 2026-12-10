from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Estático', 'quieto: la estatua', AC), ('Dinámico', 'andando por una línea', C3), ('Con objetos', 'un saquito en la cabeza', C4)], w=362, x2=135, size=16, label='Equilibrio')
    f2 = tabla([('Brazos abiertos', 'como un avión', AC), ('Mirar al frente', 'un punto fijo', C3), ('Despacio', 'sin prisa', C6)], w=360, x2=174, size=16, label='Trucos')
    return [('Equilibrio', f1, 'Los brazos abiertos ayudan.'),
            ('Trucos', f2, 'Si te caes, vuelve a intentarlo.')]


T = dict(
    n=5, id='equilibrio', titulo='Equilibrio y coordinación', bloque='Habilidades', saberes=['C1', 'A2'],
    objetivo='Mantener el equilibrio quietos y en movimiento, coordinar brazos y piernas y no rendirse al probar retos nuevos.',
    flash=[
        'Equilibrio quieto: la estatua.',
        'Equilibrio andando: la línea.',
        'Brazos abiertos.',
        'Mira al frente.',
        'Coordina brazos y piernas.',
    ],
    cero=[
        'Andar por el bordillo de la mano de un adulto.',
        'Jugar a las estatuas.',
        'Ir en bici sin ruedines.',
    ],
    fondo=[
        ('El equilibrio', '<p>Tener <b>equilibrio</b> es no caerse. Podemos estar <b>quietos</b> en un pie, como una estatua, o <b>andar</b> por una línea o un banco.</p>'),
        ('Trucos', '<p>Abrimos los <b>brazos</b> como un avión, <b>miramos al frente</b> y vamos <b>despacio</b>. Con dos pies es más fácil que con uno.</p>'),
        ('La coordinación', '<p>Coordinar es mover <b>varias partes del cuerpo a la vez</b> y bien: botar una pelota mientras andamos, saltar a la comba, dar palmas y pasos juntos.</p>\n<div class="box tip"><b>Reto</b> ¿Cuántos segundos aguantas a la pata coja? ¿Y con los ojos cerrados?</div>'),
    ],
    reel='e1p-t5-equilibrio', sim=('equilibrio', 'Equilibrio', 'Responde sobre trucos para mantener el equilibrio.'),
    ejemplos=[
        dict(t='Truco', enun='¿Qué haces con los brazos al andar por un banco?',
             sol='<p>Como un avión.</p><p class="sol-ok">Los abro.</p>'),
        dict(t='Fácil', enun='¿Es más fácil con uno o con dos pies?',
             sol='<p>Apoyo.</p><p class="sol-ok">Con dos pies.</p>'),
        dict(t='Coordinar', enun='Di un ejemplo de coordinación.',
             sol='<p>Varias cosas a la vez.</p><p class="sol-ok">Botar una pelota mientras ando.</p>'),
    ],
    test=[
        dict(q='La estatua es equilibrio…', o=[
            ('quieto', True, 'Estático.'),
            ('corriendo', False, 'No.'),
            ('saltando', False, 'No.'),
            ('nadando', False, 'No.')]),
        dict(q='Para no caerme, abro…', o=[
            ('los brazos', True, 'Como un avión.'),
            ('la boca', False, 'No.'),
            ('los ojos mucho', False, 'No.'),
            ('la mochila', False, 'No.')]),
        dict(q='Si me caigo…', o=[
            ('lo intento otra vez', True, 'Así aprendo.'),
            ('lloro y me voy', False, 'No.'),
            ('me enfado', False, 'No.'),
            ('no juego más', False, 'No.')]),
        dict(q='Botar una pelota andando es…', o=[
            ('coordinación', True, 'Varias cosas a la vez.'),
            ('reptar', False, 'No.'),
            ('girar', False, 'No.'),
            ('dormir', False, 'No.')]),
    ],
    trucos=['Brazos abiertos, mirada al frente.', 'Si caes, otra vez.'],
    errores=['Ir demasiado deprisa.', 'Mirar los pies.', 'Rendirse al primer intento.'],
    videos=[('UKCiXA8Pa7g', '7 ejercicios de equilibrio y coordinación para niños', 'Little Sports Español')],
    mas='<p>Haz un circuito en casa con cojines y una cuerda en el suelo para andar en equilibrio.</p>',
)
