from svgs import *
from ._fig import tabla


def figs():
    rows = [('Estereotipo', 'idea fija sobre un grupo', C3), ('Prejuicio', 'juzgar sin conocer', C5), ('Discriminación', 'tratar peor por ser distinto', C4)]
    f1 = tabla(rows, x2=160, size=15, label='Tres escalones peligrosos')
    rows2 = [('Origen', 'familias de muchos países', AC), ('Capacidades', 'cada uno con sus ritmos', C2), ('Creencias', 'religiones y opiniones', C3), ('Familias', 'de muchos tipos', C6), ('Gustos', 'música, deporte, ropa', C5)]
    f2 = tabla(rows2, x2=140, size=15, label='Somos diversos')
    return [('De la idea al daño', f1, 'Se empieza con una idea y se acaba excluyendo: frénalo en el primer escalón.'),
            ('La diversidad nos enriquece', f2, 'En la Región de Murcia viven personas de muchos países.')]


T = dict(
    n=8, id='diversidad', titulo='Diversidad e inclusión', bloque='Sociedad, justicia y democracia', saberes=['B4'],
    objetivo='Valorar la diversidad de personas, familias y culturas, distinguir estereotipo, prejuicio y discriminación, y actuar para que nadie quede excluido.',
    flash=[
        'Todos somos diferentes y todos valemos lo mismo.',
        'Estereotipo → prejuicio → discriminación.',
        'Inclusión: que todos puedan participar.',
        'Hay familias de muchos tipos.',
        'Rechazar el racismo y cualquier exclusión.',
    ],
    cero=[
        'En tu clase quizá haya compañeros con familias de otros países: ¡aprende de ellos!',
        'Una rampa en la entrada del colegio es inclusión.',
        'Juzgar a alguien por su acento sin conocerle es un prejuicio.',
    ],
    fondo=[
        ('Somos diversos', r'''<p>Las personas somos <b>diversas</b>: en origen, lengua, aspecto, capacidades, creencias, gustos y tipos de familia. La diversidad hace la vida más rica: comidas, fiestas, músicas y formas de pensar distintas.</p>'''),
        ('Cuidado con los escalones', r'''<p>Un <b>estereotipo</b> es una idea fija sobre un grupo («todos los de… son…»). Un <b>prejuicio</b> es juzgar a alguien sin conocerle. La <b>discriminación</b> es tratar peor a alguien por ser diferente: excluirle, insultarle o no dejarle participar. El <b>racismo</b> es discriminar por el origen o el color de la piel. La ley lo prohíbe.</p>'''),
        ('Inclusión', r'''<p><b>Incluir</b> es hacer lo necesario para que todos puedan participar: adaptar un juego, explicar algo de otra manera, poner una rampa o aprender unas palabras en lengua de signos.</p>
<div class="box tip"><b>Idea</b> Antes de opinar de alguien, conócele: pregúntale por sus gustos y su historia.</div>'''),
    ],
    reel='v5p-t8-diversidad', sim=('prejuicio', 'Estereotipo, prejuicio o discriminación', 'Lee cada situación y decide en qué escalón está.'),
    ejemplos=[
        dict(t='Escalón', enun='«No juego con él porque es de otro país.» ¿Qué es?',
             sol='<p>Es una exclusión por el origen.</p><p class="sol-ok">Discriminación.</p>'),
        dict(t='Inclusión', enun='Un compañero va en silla de ruedas y vais a jugar al pañuelo. ¿Cómo lo adaptáis?',
             sol='<p>Que todos puedan participar.</p><p class="sol-ok">Por ejemplo, que él diga los números o jugar por parejas con distancias adaptadas.</p>'),
        dict(t='Familias', enun='Una niña vive con su abuela y otro niño con dos padres. ¿Son familias?',
             sol='<p>Hay muchos tipos de familia.</p><p class="sol-ok">Sí: una familia es quien te quiere y te cuida.</p>'),
    ],
    test=[
        dict(q='Juzgar a alguien sin conocerle es…', o=[
            ('un prejuicio', True, 'Pre-juicio: juzgar antes.'),
            ('inclusión', False, 'Lo contrario.'),
            ('empatía', False, 'No.'),
            ('una norma', False, 'No.')]),
        dict(q='No dejar jugar a alguien por su religión es…', o=[
            ('discriminación', True, 'Trato desigual.'),
            ('un juego', False, 'No.'),
            ('una opinión sin importancia', False, 'Hace daño.'),
            ('inclusión', False, 'Lo contrario.')]),
        dict(q='Incluir es…', o=[
            ('hacer que todos puedan participar', True, 'Adaptando lo necesario.'),
            ('jugar siempre con los mismos', False, 'No.'),
            ('ignorar a los nuevos', False, 'No.'),
            ('elegir a los mejores', False, 'No.')]),
        dict(q='La diversidad…', o=[
            ('nos enriquece', True, 'Aprendemos unos de otros.'),
            ('es un problema', False, 'No.'),
            ('está prohibida', False, 'No.'),
            ('solo existe en otros países', False, 'Está en tu clase.')]),
    ],
    trucos=['Frena en el primer escalón: «no todos los… son…».', 'Pregunta en lugar de suponer.'],
    errores=['Reírse de un acento o de una costumbre.', 'Pensar que solo hay un tipo de familia.', 'Callarse ante el racismo.'],
    videos=[],
    mas=r'''<p>Organizad en clase una jornada de juegos y palabras de los países de origen de vuestras familias.</p>''',
)
