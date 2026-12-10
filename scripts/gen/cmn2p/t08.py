from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Lavadora', 'lava la ropa', AC), ('Nevera', 'enfría la comida', C2), ('Horno', 'calienta y cocina', C4), ('Aspiradora', 'limpia el suelo', C6)], w=360, x2=126, size=16, label='Máquinas de casa')
    f2 = tabla([('Enchufes', 'no se tocan', C4), ('Cables', 'no se tiran', C3), ('Pantallas', 'con un adulto', AC), ('Imanes', 'atraen el hierro', C6)], w=360, x2=116, size=16, label='Seguridad')
    return [('Máquinas de casa', f1, 'Las máquinas nos ayudan a hacer el trabajo.'),
            ('Seguridad', f2, 'Con la electricidad, mucho cuidado.')]


T = dict(
    n=8, id='maquinas', titulo='Objetos y máquinas', bloque='Cultura científica', saberes=['A5', 'B1'],
    objetivo='Conocer máquinas de casa y del cole, para qué sirven, cómo usarlas con seguridad, qué hacen los imanes y cómo usar las pantallas con ayuda de un adulto.',
    flash=[
        'Las máquinas nos ayudan.',
        'Unas usan electricidad; otras, nuestra fuerza.',
        'Enchufes: no se tocan.',
        'Los imanes atraen el hierro.',
        'Pantallas, con un adulto.',
    ],
    cero=[
        'La lavadora lava la ropa.',
        'Unas tijeras son una máquina sencilla.',
        'Un imán de la nevera sujeta los dibujos.',
    ],
    fondo=[
        ('Máquinas', '<p>Las <b>máquinas</b> nos ayudan a hacer trabajos. Algunas son <b>sencillas</b> y funcionan con nuestra fuerza: tijeras, balancín, bicicleta. Otras usan <b>electricidad</b>: lavadora, nevera, ordenador.</p>'),
        ('Usar con cuidado', '<p>No tocamos los <b>enchufes</b> ni los cables, no usamos aparatos con las manos mojadas y pedimos ayuda a un adulto. Las <b>pantallas</b> (tableta, móvil) se usan poco rato y siempre con un adulto.</p>'),
        ('Los imanes', '<p>Un <b>imán</b> atrae los objetos de <b>hierro</b>: clips, clavos, tornillos. No atrae la madera, el papel ni el plástico.</p>\n<div class="box tip"><b>Experimento</b> Con un imán de nevera, busca en casa qué cosas atrae.</div>'),
    ],
    reel='c2p-t8-maquinas', sim=('maquinas2', 'Máquinas', 'Responde sobre máquinas, seguridad e imanes.'),
    ejemplos=[
        dict(t='Para qué', enun='¿Para qué sirve el horno?',
             sol='<p>Calor.</p><p class="sol-ok">Para cocinar con calor.</p>'),
        dict(t='Seguridad', enun='Ves un cable pelado. ¿Qué haces?',
             sol='<p>Peligro.</p><p class="sol-ok">No lo toco y aviso a un adulto.</p>'),
        dict(t='Imán', enun='¿Atrae un imán una goma de borrar?',
             sol='<p>No es de hierro.</p><p class="sol-ok">No.</p>'),
    ],
    test=[
        dict(q='¿Qué máquina enfría?', o=[
            ('la nevera', True, 'Frío.'),
            ('el horno', False, 'Calienta.'),
            ('la tostadora', False, 'Calienta.'),
            ('la plancha', False, 'Calienta.')]),
        dict(q='Una bicicleta funciona con…', o=[
            ('nuestra fuerza', True, 'Pedaleando.'),
            ('gasolina', False, 'No.'),
            ('enchufe', False, 'No.'),
            ('pilas', False, 'No.')]),
        dict(q='Un imán atrae…', o=[
            ('un clavo', True, 'De hierro.'),
            ('un papel', False, 'No.'),
            ('una goma', False, 'No.'),
            ('un lápiz', False, 'No.')]),
        dict(q='Con los enchufes…', o=[
            ('no se juega', True, 'Peligro.'),
            ('se mete el dedo', False, 'No.'),
            ('se tocan mojados', False, 'No.'),
            ('se meten llaves', False, 'No.')]),
    ],
    trucos=['Enchufes y cables: no se tocan.', 'Imán: hierro sí, plástico no.'],
    errores=['Usar aparatos con las manos mojadas.', 'Pensar que el imán atrae cualquier cosa.', 'Usar la tableta sin permiso.'],
    videos=[('aR6NfRBz7ME', 'Las máquinas simples y compuestas', 'Smile and Learn - Español')],
    mas='<p>Haz con tu familia una lista de las máquinas de casa y apunta si usan electricidad.</p>',
)
