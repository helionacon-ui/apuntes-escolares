from svgs import *
from ._fig import tabla, eje


def figs():
    f1 = eje([(1948, 'Declaración Universal', AC, 0), (1978, 'Constitución española', C3, 1), (1989, 'Derechos del Niño', C4, 0)], 1940, 2000, w=420, label='Fechas de los derechos')
    rows = [('Vida y salud', 'crecer sano y protegido', C4), ('Educación', 'ir a la escuela gratis', AC), ('Juego', 'descansar y jugar', C6), ('Opinión', 'ser escuchado', C2), ('Protección', 'contra el maltrato y la explotación', C5), ('Identidad', 'nombre y nacionalidad', C3)]
    f2 = tabla(rows, x2=130, size=15, label='Derechos de la infancia')
    return [('Una historia reciente', f1, 'Los derechos humanos son de todas las personas, sin excepción.'),
            ('Derechos de niñas y niños', f2, 'La Convención sobre los Derechos del Niño es el tratado más firmado del mundo.')]


T = dict(
    n=5, id='derechos', titulo='Derechos humanos y de la infancia', bloque='Sociedad, justicia y democracia', saberes=['B1'],
    objetivo='Conocer la Declaración Universal de los Derechos Humanos y la Convención sobre los Derechos del Niño, reconocer cuándo se vulnera un derecho y valorar a quienes los defienden.',
    flash=[
        '1948: Declaración Universal de los Derechos Humanos.',
        '1989: Convención sobre los Derechos del Niño.',
        'Derechos para todas las personas: dignidad e igualdad.',
        'Niñas y niños: educación, juego, salud, protección, opinión.',
        'En muchos lugares del mundo aún no se cumplen.',
    ],
    cero=[
        'Ir al colegio gratis es un derecho que no todos los niños del mundo tienen.',
        'Tienes derecho a jugar y a descansar.',
        'Si alguien te hace daño, tienes derecho a ser protegido.',
    ],
    fondo=[
        ('Derechos humanos', r'''<p>Después de la Segunda Guerra Mundial, la ONU aprobó en <b>1948</b> la <b>Declaración Universal de los Derechos Humanos</b>: todas las personas nacen <b>libres e iguales en dignidad y derechos</b>. Incluye derechos como la vida, la libertad, la educación, la salud o la libertad de expresión.</p>'''),
        ('Derechos de la infancia', r'''<p>En <b>1989</b> se aprobó la <b>Convención sobre los Derechos del Niño</b>, que protege a todas las personas menores de 18 años: derecho a la <b>vida</b> y la <b>salud</b>, a la <b>educación</b>, al <b>juego</b>, a tener un <b>nombre</b> y una <b>nacionalidad</b>, a dar su <b>opinión</b> y a ser <b>protegidos</b> del maltrato y del trabajo infantil. Cada 20 de noviembre se celebra el Día Universal de la Infancia.</p>'''),
        ('Cuando no se cumplen', r'''<p>Todavía hay niños que trabajan en lugar de ir a la escuela o que huyen de guerras. Organizaciones como UNICEF y muchas personas voluntarias trabajan para que esos derechos se cumplan.</p>
<div class="box tip"><b>Idea</b> Los derechos van con deberes: respetar los derechos de los demás es el primero.</div>'''),
    ],
    reel='v5p-t5-derechos', sim=('ddhh', '¿Qué derecho se vulnera?', 'Lee cada caso y elige qué derecho no se está respetando.'),
    ejemplos=[
        dict(t='Caso', enun='Una niña de 10 años trabaja en un taller en lugar de ir a la escuela. ¿Qué derechos se vulneran?',
             sol='<p>No puede estudiar y la explotan.</p><p class="sol-ok">El derecho a la educación y a la protección contra el trabajo infantil.</p>'),
        dict(t='Opinión', enun='En tu clase se decide la excursión sin preguntar a nadie del alumnado. ¿Qué derecho tenéis?',
             sol='<p>La Convención reconoce el derecho a opinar.</p><p class="sol-ok">El derecho a ser escuchados en lo que os afecta.</p>'),
        dict(t='Fechas', enun='¿Cuántos años pasaron entre la Declaración Universal y la Convención sobre los Derechos del Niño?',
             sol='<p>1989 − 1948.</p><p class="sol-ok">41 años.</p>'),
    ],
    test=[
        dict(q='La Declaración Universal de los Derechos Humanos es de…', o=[
            ('1948', True, 'Aprobada por la ONU.'),
            ('1492', False, 'No.'),
            ('2000', False, 'No.'),
            ('1812', False, 'Esa es la Constitución de Cádiz.')]),
        dict(q='La Convención sobre los Derechos del Niño protege a…', o=[
            ('los menores de 18 años', True, 'A toda la infancia.'),
            ('solo a los bebés', False, 'No.'),
            ('solo a los adultos', False, 'No.'),
            ('solo a los deportistas', False, 'No.')]),
        dict(q='¿Cuál es un derecho de la infancia?', o=[
            ('jugar y descansar', True, 'Reconocido en la Convención.'),
            ('trabajar en una fábrica', False, 'Está prohibido.'),
            ('no ir nunca al colegio', False, 'La educación es un derecho.'),
            ('mandar a los adultos', False, 'No.')]),
        dict(q='Los derechos humanos son…', o=[
            ('de todas las personas', True, 'Sin excepción.'),
            ('solo de algunos países', False, 'Son universales.'),
            ('solo de los ricos', False, 'No.'),
            ('solo de los adultos', False, 'No.')]),
    ],
    trucos=['1948 derechos humanos, 1989 derechos del niño.', 'Derecho + deber: respetar los de los demás.'],
    errores=['Pensar que los derechos solo existen en algunos países.', 'Creer que los niños no tienen derecho a opinar.', 'Olvidar los deberes.'],
    videos=[('3X4qwBv53iQ', 'Derechos y deberes de los niños y niñas', 'Smile and Learn - Español')],
    mas=r'''<p>Lee con tu familia la versión para niños de la Convención en la web de UNICEF España. Elige tu derecho favorito y dibújalo.</p>''',
)
