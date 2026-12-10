from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Con dos pies', 'como un canguro', AC), ('A la pata coja', 'con un pie', C3), ('A la comba', 'con cuerda', C4), ('Caer', 'flexionando las rodillas', C6)], w=400, x2=164, size=16, label='Saltar')
    f2 = tabla([('Sobre mí', 'como una peonza', AC), ('Croqueta', 'rodando tumbado', C3), ('Voltereta', 'en colchoneta y con ayuda', C4)], w=361, x2=116, size=16, label='Girar')
    return [('Saltar', f1, 'Cae suave, como un gato.'),
            ('Girar', f2, 'Los giros, siempre en colchoneta.')]


T = dict(
    n=3, id='saltos-giros', titulo='Saltos y giros', bloque='Habilidades', saberes=['C1'],
    objetivo='Saltar de distintas formas cayendo con suavidad y girar sobre uno mismo y en el suelo con seguridad.',
    flash=[
        'Saltar con dos pies o a la pata coja.',
        'Caer suave, rodillas dobladas.',
        'Girar como una peonza.',
        'Croqueta y voltereta en colchoneta.',
        'Siempre con cuidado.',
    ],
    cero=[
        'La rayuela se juega a la pata coja.',
        'Saltar a la comba es un juego de toda la vida.',
        'Rodar por la hierba como una croqueta.',
    ],
    fondo=[
        ('Saltar', '<p>Saltamos con <b>dos pies</b> (como un canguro), a la <b>pata coja</b> (con un pie) o a la <b>comba</b>. Al caer, <b>doblamos las rodillas</b> para caer suave.</p>'),
        ('Girar', '<p>Giramos <b>de pie</b> sobre nosotros, como una peonza, y <b>en el suelo</b>: la <b>croqueta</b> (rodar tumbados) y la <b>voltereta</b> (siempre en colchoneta y con ayuda).</p>'),
        ('Con seguridad', '<p>Saltamos y giramos en lugares <b>seguros</b>, sin objetos alrededor y esperando el <b>turno</b>.</p>\n<div class="box tip"><b>Juego</b> Dibuja una rayuela con tiza y juega con tu familia.</div>'),
    ],
    reel='e1p-t3-saltar', sim=('habilidades', '¿Saltar, girar o desplazarse?', 'Di qué tipo de acción es cada una.'),
    ejemplos=[
        dict(t='Caer', enun='¿Cómo caes después de un salto?',
             sol='<p>Suave.</p><p class="sol-ok">Doblando las rodillas.</p>'),
        dict(t='Juego', enun='¿Cómo se salta en la rayuela?',
             sol='<p>Con un pie.</p><p class="sol-ok">A la pata coja.</p>'),
        dict(t='Giro', enun='¿Dónde hacemos la voltereta?',
             sol='<p>Seguridad.</p><p class="sol-ok">En una colchoneta, con ayuda.</p>'),
    ],
    test=[
        dict(q='Saltar con un pie es…', o=[
            ('a la pata coja', True, 'Un pie.'),
            ('a la comba', False, 'Con cuerda.'),
            ('reptar', False, 'No.'),
            ('girar', False, 'No.')]),
        dict(q='Al caer de un salto…', o=[
            ('doblo las rodillas', True, 'Suave.'),
            ('caigo recto', False, 'No.'),
            ('caigo de culo', False, 'No.'),
            ('cierro los ojos', False, 'No.')]),
        dict(q='La croqueta es…', o=[
            ('rodar tumbado', True, 'Giro.'),
            ('un salto', False, 'No.'),
            ('correr', False, 'No.'),
            ('lanzar', False, 'No.')]),
        dict(q='La voltereta se hace…', o=[
            ('en colchoneta', True, 'Seguridad.'),
            ('en el asfalto', False, 'No.'),
            ('en la escalera', False, 'No.'),
            ('en la mesa', False, 'No.')]),
    ],
    trucos=['Cae como un gato.', 'Giros en colchoneta.'],
    errores=['Caer con las piernas rectas.', 'Hacer volteretas sin colchoneta.', 'Saltar sin mirar si hay alguien.'],
    videos=[('ZvB5QiH9Mdc', 'Habilidades motrices básicas: saltos y giros', 'Sor Rosa Larrabure_Académico')],
    mas='<p>Saltad a la comba en familia y contad cuántos saltos seguidos hacéis.</p>',
)
