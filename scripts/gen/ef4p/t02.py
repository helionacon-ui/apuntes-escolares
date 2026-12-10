from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('Desplazamientos', 'andar, correr, reptar, trepar', AC), ('Saltos', 'con pies juntos, a la pata coja', C4), ('Giros', 'volteretas, rueda, pivotar', C3),
            ('Lanzamientos', 'tirar, pasar, golpear', C5), ('Recepciones', 'atrapar, parar, controlar', C2)]
    f1 = tabla(rows, x2=170, size=15, label='Habilidades motrices básicas')
    f2 = flujo([('Equilibrio', ['mantener', 'la postura'], C6), ('Coordinación', ['mover partes', 'a la vez'], AC), ('Lateralidad', ['lado', 'dominante'], C4)],
               label='Lo que las hace posibles', bw=120, gap=24, h=78, size=14)
    return [('Cinco familias de habilidades', f1, 'Casi todos los deportes combinan estas habilidades.'),
            ('Control del cuerpo', f2, 'Ser diestro o zurdo es la lateralidad: trabaja también tu lado menos hábil.')]


T = dict(
    n=2, id='habilidades', titulo='Habilidades motrices: correr, saltar, girar y lanzar', bloque='Resolución de problemas en situaciones motrices', saberes=['C1'],
    objetivo='Practicar desplazamientos, saltos, giros, lanzamientos y recepciones, y mejorar el equilibrio y la coordinación en juegos.',
    flash=[
        'Desplazarse: andar, correr, reptar, trepar.',
        'Saltar: con uno o dos pies.',
        'Girar: sobre ti mismo, voltereta.',
        'Lanzar y recibir: con una o dos manos.',
        'Equilibrio y coordinación.',
    ],
    cero=[
        'Al jugar a la comba saltas y coordinas.',
        'Una voltereta es un giro.',
        'Pasar el balón a un compañero es lanzar; cogerlo, recibir.',
    ],
    fondo=[
        ('Las habilidades básicas', '<p>Son los movimientos que usamos en todos los juegos: <b>desplazamientos</b> (andar, correr, cuadrupedia, reptar), <b>saltos</b>, <b>giros</b>, <b>lanzamientos</b> y <b>recepciones</b>.</p>'),
        ('Equilibrio y coordinación', '<p>El <b>equilibrio</b> es mantener el cuerpo sin caerse (a la pata coja, sobre un banco). La <b>coordinación</b> es mover varias partes del cuerpo a la vez de forma ordenada (botar el balón mientras corres).</p>'),
        ('Lanzar y recibir', '<p>Para <b>lanzar</b>: mira al objetivo, el pie contrario a la mano delante y acompaña con el brazo. Para <b>recibir</b>: manos preparadas y amortigua, como si cogieras un huevo.</p>\n<div class="box tip"><b>Juego</b> Lanza una pelota contra la pared y recógela: ¿cuántas seguidas sin que caiga?</div>'),
    ],
    reel='e4p-t2-habilidades', sim=('habilidades', '¿Qué habilidad es?', 'Lee cada acción y elige a qué habilidad motriz básica pertenece.'),
    ejemplos=[
        dict(t='Clasificar', enun='¿Qué habilidad es la rueda lateral?',
             sol='<p>El cuerpo da una vuelta.</p><p class="sol-ok">Un giro.</p>'),
        dict(t='Lanzar', enun='Si lanzas con la mano derecha, ¿qué pie adelantas?',
             sol='<p>El contrario.</p><p class="sol-ok">El izquierdo.</p>'),
        dict(t='Equilibrio', enun='Propón un ejercicio de equilibrio.',
             sol='<p>Sin caerse.</p><p class="sol-ok">Andar por una línea del suelo con un saquito en la cabeza.</p>'),
    ],
    test=[
        dict(q='Trepar por una espaldera es…', o=[
            ('un desplazamiento', True, 'Te mueves de un sitio a otro.'),
            ('un giro', False, 'No.'),
            ('una recepción', False, 'No.'),
            ('un lanzamiento', False, 'No.')]),
        dict(q='Coger un balón que te pasan es…', o=[
            ('una recepción', True, 'Recibir.'),
            ('un salto', False, 'No.'),
            ('un giro', False, 'No.'),
            ('un desplazamiento', False, 'No.')]),
        dict(q='Mantenerse a la pata coja trabaja…', o=[
            ('el equilibrio', True, 'No caerse.'),
            ('la velocidad', False, 'No.'),
            ('el lanzamiento', False, 'No.'),
            ('la recepción', False, 'No.')]),
        dict(q='Para lanzar con la derecha adelantas…', o=[
            ('el pie izquierdo', True, 'El contrario.'),
            ('el pie derecho', False, 'Mejor el contrario.'),
            ('los dos', False, 'No.'),
            ('ninguno', False, 'No.')]),
    ],
    trucos=['Mira al objetivo antes de lanzar.', 'Recibe con manos blandas.'],
    errores=['Lanzar sin mirar.', 'Recibir con los brazos rígidos.', 'Correr mirando al suelo.'],
    videos=[('EaaUQTZS9X0', 'Habilidades motrices básicas', 'Nacho Pérez EF')],
    mas='<p>Juega en el parque a la rayuela, a la comba y a pasarte la pelota con tu familia.</p>',
)
