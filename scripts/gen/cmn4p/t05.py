from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('Vista', 'ojos', AC), ('Oído', 'orejas', C2), ('Olfato', 'nariz', C3), ('Gusto', 'lengua', C4), ('Tacto', 'piel', C6)]
    f1 = tabla(rows, w=320, x2=110, size=16, label='Los cinco sentidos')
    f2 = flujo([('Huesos', ['sostienen', 'y protegen'], AC), ('Articulaciones', ['unen los', 'huesos'], C3), ('Músculos', ['mueven', 'los huesos'], C6)], label='El aparato locomotor', bw=125, gap=26, h=78, size=14)
    return [('Sentir el mundo', f1, 'Los sentidos envían información al cerebro por los nervios.'),
            ('Moverse', f2, 'Tenemos más de 200 huesos y más de 600 músculos.')]


T = dict(
    n=5, id='cuerpo', titulo='El cuerpo: sentidos y movimiento', bloque='Cultura científica', saberes=['A3'],
    objetivo='Reconocer los cinco sentidos y sus órganos, explicar el papel del cerebro y conocer los huesos, músculos y articulaciones que nos permiten movernos, con hábitos para cuidarlos.',
    flash=[
        'Vista, oído, olfato, gusto y tacto.',
        'El cerebro recibe la información y da las órdenes.',
        'Huesos: sostienen y protegen.',
        'Músculos: mueven los huesos.',
        'Articulaciones: rodilla, codo, hombro.',
    ],
    cero=[
        'El olor del azahar en primavera te llega por el olfato.',
        'El cráneo protege el cerebro como un casco.',
        'Al doblar el codo, un músculo del brazo se encoge.',
    ],
    fondo=[
        ('Los sentidos', r'''<p>Con los <b>sentidos</b> notamos lo que pasa a nuestro alrededor: la <b>vista</b> (ojos), el <b>oído</b> (orejas), el <b>olfato</b> (nariz), el <b>gusto</b> (lengua) y el <b>tacto</b> (piel). Los <b>nervios</b> llevan la información al <b>cerebro</b>, que decide qué hacer y manda órdenes a los músculos.</p>'''),
        ('Huesos, músculos y articulaciones', r'''<p>El <b>esqueleto</b> está formado por <b>huesos</b> que sostienen el cuerpo y protegen órganos: el cráneo protege el cerebro y las costillas, el corazón y los pulmones. Los huesos se unen en las <b>articulaciones</b>. Los <b>músculos</b> se contraen y tiran de los huesos para movernos.</p>'''),
        ('Cuidarse', r'''<p>Para cuidar los sentidos: no mirar al Sol, no poner la música muy alta, usar gafas de sol. Para el aparato locomotor: hacer ejercicio, sentarse bien, no cargar mochilas muy pesadas y beber leche o tomar alimentos con calcio.</p>
<div class="box tip"><b>Experimento</b> Tápate la nariz y prueba una manzana: ¿sabe igual? El olfato ayuda al gusto.</div>'''),
    ],
    reel='c4p-t5-cuerpo', sim=('sentidos', 'Sentidos y movimiento', 'Responde: qué sentido usas, qué hace el cerebro y cómo funcionan huesos y músculos.'),
    ejemplos=[
        dict(t='Sentidos', enun='Al comer un paparajote, ¿qué sentidos usas?',
             sol='<p>Piensa en todos.</p><p class="sol-ok">Vista, olfato, gusto y tacto (y oído si cruje).</p>'),
        dict(t='Proteger', enun='¿Qué huesos protegen el corazón?',
             sol='<p>Forman una caja.</p><p class="sol-ok">Las costillas.</p>'),
        dict(t='Articulación', enun='Nombra tres articulaciones.',
             sol='<p>Donde se dobla el cuerpo.</p><p class="sol-ok">Rodilla, codo y tobillo.</p>'),
    ],
    test=[
        dict(q='El órgano del tacto es…', o=[
            ('la piel', True, 'Cubre todo el cuerpo.'),
            ('la lengua', False, 'Es del gusto.'),
            ('la nariz', False, 'Es del olfato.'),
            ('el ojo', False, 'Es de la vista.')]),
        dict(q='¿Quién da las órdenes al cuerpo?', o=[
            ('el cerebro', True, 'Por los nervios.'),
            ('el estómago', False, 'Digiere.'),
            ('los pies', False, 'No.'),
            ('la piel', False, 'No.')]),
        dict(q='Los músculos sirven para…', o=[
            ('mover los huesos', True, 'Se contraen.'),
            ('ver', False, 'No.'),
            ('respirar solo', False, 'No solo.'),
            ('pensar', False, 'No.')]),
        dict(q='El cráneo protege…', o=[
            ('el cerebro', True, 'Como un casco.'),
            ('los pulmones', False, 'Las costillas.'),
            ('el estómago', False, 'No.'),
            ('las piernas', False, 'No.')]),
    ],
    trucos=['5 sentidos, 5 órganos.', 'Hueso sostiene, músculo mueve, articulación une.'],
    errores=['Llevar la mochila colgada de un solo hombro.', 'Poner los cascos muy altos.', 'Confundir tendones con huesos.'],
    videos=[('09D2nTdbrs0', 'Los cinco sentidos: vista, oído, gusto, olfato y tacto', 'Patico De Hule')],
    mas=r'''<p>Haz un circuito de sentidos con tu familia: adivina objetos con los ojos tapados usando el tacto y el olfato.</p>''',
)
