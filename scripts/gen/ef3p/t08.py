from svgs import *
from ._fig import tabla


def figs():
    rows = [('Carreras', 'velocidad, relevos, resistencia', C4), ('Saltos', 'longitud, altura', C3), ('Lanzamientos', 'peso, jabalina de espuma', AC), ('Marcha', 'un pie siempre en el suelo', C2)]
    f1 = tabla(rows, x2=150, size=15, label='Pruebas de atletismo')
    rows2 = [('Salida', 'a la voz o al silbato', AC), ('Relevo', 'pasar el testigo en la zona', C6), ('Medir el salto', 'hasta la huella más cercana', C3), ('Mi marca', 'apuntar y comparar', C4)]
    f2 = tabla(rows2, x2=150, size=15, label='Normas y marcas')
    return [('Correr, saltar y lanzar', f1, 'El atletismo se basa en las habilidades más naturales del ser humano.'),
            ('En la pista', f2, 'En clase se usan versiones adaptadas y seguras: vallas bajas, jabalinas de espuma.')]


T = dict(
    n=8, id='atletismo', titulo='Atletismo: correr, saltar y lanzar', bloque='Resolución de problemas en situaciones motrices', saberes=['C1', 'A2'],
    objetivo='Practicar de forma segura y adaptada carreras de velocidad y de relevos, saltos y lanzamientos, mejorando la técnica y la marca propia.',
    flash=[
        'Atletismo: correr, saltar y lanzar.',
        'Carreras de velocidad y de relevos.',
        'Salto de longitud y de altura.',
        'Lanzamientos con material blando.',
        'Compite contigo: mejora tu marca.',
    ],
    cero=[
        'En un relevo se pasa el testigo al compañero.',
        'En el salto de longitud se mide hasta la huella más cercana.',
        'En clase se lanzan pelotas o jabalinas de espuma.',
    ],
    fondo=[
        ('Carreras', '<p>En las carreras de <b>velocidad</b> corremos lo más rápido posible una distancia corta. En los <b>relevos</b>, cada corredor pasa un <b>testigo</b> al siguiente. En las de <b>resistencia</b> se corre a un ritmo suave más tiempo.</p>'),
        ('Saltos y lanzamientos', '<p>En el <b>salto de longitud</b> se corre, se bate con un pie y se cae en la arena. En el <b>salto de altura</b> se pasa por encima de un listón o una goma. En los <b>lanzamientos</b> se lanza lo más lejos posible, en clase con material blando.</p>'),
        ('Tu marca', '<p>Lo importante es <b>mejorar tu propia marca</b>: correr un poco más rápido o saltar un poco más lejos que la vez anterior. Apunta tus resultados y verás tu progreso.</p>\n<div class="box tip"><b>Seguridad</b> Lanza solo cuando nadie esté delante y recoge cuando lo diga el profesorado.</div>'),
    ],
    reel='e3p-t8-atletismo', sim=('atletismo', 'Pruebas de atletismo', 'Responde sobre carreras, relevos, saltos y lanzamientos.'),
    ejemplos=[
        dict(t='Relevo', enun='¿Qué se pasan los corredores en un relevo?',
             sol='<p>Un objeto.</p><p class="sol-ok">El testigo.</p>'),
        dict(t='Medir', enun='En el salto de longitud caes y tocas la arena con la mano detrás de los pies. ¿Desde dónde se mide?',
             sol='<p>La huella más cercana.</p><p class="sol-ok">Desde la marca de la mano.</p>'),
        dict(t='Marca', enun='Ayer saltaste 2 m y hoy 2,20 m. ¿Cuánto has mejorado?',
             sol='<p>Resta.</p><p class="sol-ok">20 centímetros.</p>'),
    ],
    test=[
        dict(q='El atletismo se basa en…', o=[
            ('correr, saltar y lanzar', True, 'Movimientos naturales.'),
            ('nadar', False, 'Es natación.'),
            ('botar un balón', False, 'Eso es baloncesto.'),
            ('patinar', False, 'No.')]),
        dict(q='En un relevo se pasa…', o=[
            ('el testigo', True, 'Un tubo corto.'),
            ('un balón', False, 'No.'),
            ('una raqueta', False, 'No.'),
            ('una cuerda', False, 'No.')]),
        dict(q='En el salto de longitud se cae en…', o=[
            ('la arena', True, 'Foso de arena.'),
            ('el agua', False, 'No.'),
            ('una colchoneta alta', False, 'Eso es en altura.'),
            ('el asfalto', False, 'Peligroso.')]),
        dict(q='Lo más importante es…', o=[
            ('mejorar tu propia marca', True, 'Compite contigo.'),
            ('ganar siempre', False, 'No.'),
            ('no intentarlo', False, 'No.'),
            ('burlarse de los lentos', False, 'Nunca.')]),
    ],
    trucos=['Compite contigo mismo.', 'Lanza solo con el campo libre.'],
    errores=['Lanzar cuando hay alguien delante.', 'Salir antes de la señal.', 'Compararse siempre con los demás.'],
    videos=[('zn_QPVN7cmM', 'Tipos de pruebas en el atletismo', 'TEACHER DEPORTES')],
    mas='<p>Mide con tu familia cuánto saltas a pies juntos en la playa y apúntalo cada mes.</p>',
)
