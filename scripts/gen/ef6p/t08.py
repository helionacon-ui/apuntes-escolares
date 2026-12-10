from svgs import *
from ._fig import tabla


def figs():
    rows = [('Carreras', 'velocidad, relevos, resistencia', C4), ('Saltos', 'longitud, altura', C3), ('Lanzamientos', 'peso, jabalina de espuma', AC), ('Marcha', 'un pie siempre en el suelo', C2)]
    f1 = tabla(rows, x2=150, size=15, label='Pruebas de atletismo')
    rows2 = [('Velocidad', 'distancia ÷ tiempo', C4), ('m/s → km/h', 'multiplicar por 3,6', C3), ('Relevo', 'pasar el testigo en la zona', C6), ('Salida', 'a la voz o al silbato', AC)]
    f2 = tabla(rows2, x2=150, size=15, label='Medir y competir')
    return [('Correr, saltar y lanzar', f1, 'El atletismo se basa en las habilidades más naturales del ser humano.'),
            ('Números en la pista', f2, 'En clase se usan versiones adaptadas y seguras: vallas bajas, jabalinas de espuma.')]


T = dict(
    n=8, id='atletismo', titulo='Atletismo: correr, saltar y lanzar', bloque='Resolución de problemas en situaciones motrices', saberes=['C1', 'A2'],
    objetivo='Practicar de forma segura carreras, saltos y lanzamientos adaptados, medir tiempos y distancias, calcular velocidades y valorar la mejora personal por encima de la comparación.',
    flash=[
        'Atletismo: carreras, saltos, lanzamientos y marcha.',
        'Velocidad = distancia ÷ tiempo.',
        'm/s × 3,6 = km/h.',
        'En los relevos el testigo se pasa en una zona marcada.',
        'Lo importante es mejorar tu propia marca.',
    ],
    cero=[
        'Si corres 60 m en 12 s, vas a 5 m cada segundo.',
        'En el salto de longitud se mide desde la tabla hasta la marca más cercana.',
        'En un relevo, cada corredor hace un tramo.',
    ],
    fondo=[
        ('Carreras', r'''<p>En las carreras de <b>velocidad</b> se sale rápido y se corre sin frenar hasta pasar la meta. En las de <b>resistencia</b> hay que repartir el esfuerzo. En los <b>relevos</b>, cada corredor pasa el <b>testigo</b> al siguiente dentro de una zona marcada.</p>'''),
        ('Saltos y lanzamientos', r'''<p>En el <b>salto de longitud</b> se corre, se pisa la tabla o una zona, se vuela y se cae en el foso de arena. En los <b>lanzamientos</b> del colegio se usan balones medicinales ligeros o jabalinas de espuma, siempre lanzando todos hacia la misma dirección y recogiendo cuando el profesor lo indique.</p>'''),
        ('Medir y mejorar', r'''<p>La <b>velocidad media</b> se calcula dividiendo la distancia entre el tiempo. Si corres 60 m en 10 s, vas a 6 m/s, que son 6 × 3,6 = 21,6 km/h.</p>
<p>Apunta tus marcas en un cuaderno: lo valioso es <b>superarte a ti mismo</b>, no compararte con los demás.</p>
<div class="box trap"><b>Cuidado</b> Nunca cruces la zona de lanzamiento mientras otros lanzan.</div>'''),
    ],
    reel='e6p-t8-atletismo', sim=('velocidad', 'Calcula tu velocidad', 'Elige la distancia y el tiempo que has hecho. Mira tu velocidad en m/s y en km/h.'),
    ejemplos=[
        dict(t='Velocidad', enun='Corres 50 m en 10 segundos. ¿A qué velocidad vas?',
             sol='<p>50 ÷ 10 = 5 m/s; 5 × 3,6 = 18.</p><p class="sol-ok">5 m/s, que son 18 km/h.</p>'),
        dict(t='Mejora', enun='En septiembre hiciste 60 m en 12 s y en marzo en 11 s. ¿Cuánto has mejorado?',
             sol='<p>12 − 11 = 1 segundo.</p><p class="sol-ok">Un segundo menos: has mejorado.</p>'),
        dict(t='Seguridad', enun='Tu compañero acaba de lanzar y la jabalina de espuma ha caído lejos. ¿Vas a por ella?',
             sol='<p>Otros pueden estar lanzando.</p><p class="sol-ok">Espera a que el profesor dé la señal de recoger.</p>'),
    ],
    test=[
        dict(q='La velocidad se calcula…', o=[
            ('distancia ÷ tiempo', True, 'Metros entre segundos.'),
            ('distancia × tiempo', False, 'No.'),
            ('tiempo ÷ distancia', False, 'Al revés.'),
            ('distancia + tiempo', False, 'No.')]),
        dict(q='En un relevo se pasa…', o=[
            ('el testigo', True, 'En la zona marcada.'),
            ('el balón', False, 'No.'),
            ('la jabalina', False, 'No.'),
            ('el dorsal', False, 'No.')]),
        dict(q='En la marcha atlética…', o=[
            ('siempre hay un pie en el suelo', True, 'No se puede correr.'),
            ('se salta', False, 'No.'),
            ('se corre lo más rápido posible', False, 'No se puede correr.'),
            ('se va en bici', False, 'No.')]),
        dict(q='Lo más importante en el atletismo escolar es…', o=[
            ('mejorar tu propia marca', True, 'Superarte.'),
            ('ganar siempre', False, 'No.'),
            ('burlarte del último', False, 'Nunca.'),
            ('no participar', False, 'No.')]),
    ],
    trucos=['m/s × 3,6 = km/h.', 'Corre hasta pasar la meta, no frenes antes.'],
    errores=['Frenar antes de la línea de meta.', 'Recoger material mientras otros lanzan.', 'Compararte siempre con el más rápido.'],
    videos=[('zn_QPVN7cmM', 'Tipos de pruebas en el atletismo', 'TEACHER DEPORTES')],
    mas=r'''<p>En muchos municipios de la Región hay pistas de atletismo y escuelas deportivas municipales. Lleva un registro de tus marcas durante el curso.</p>''',
)
