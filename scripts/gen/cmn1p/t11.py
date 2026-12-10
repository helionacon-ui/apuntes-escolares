from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Casa', 'vivo con mi familia', AC), ('Colegio', 'aprendo y juego', C3), ('Calle', 'paseo con cuidado', C4), ('Localidad', 'mi pueblo o ciudad', C6)], w=360, x2=116, size=16, label='Mi entorno')
    f2 = tabla([('Médica', 'nos cura', AC), ('Bombero', 'apaga fuegos', C4), ('Agricultora', 'cultiva la huerta', C6), ('Pescador', 'pesca en el mar', C2)], w=360, x2=135, size=16, label='Oficios')
    return [('Mi entorno', f1, 'En la localidad hay un ayuntamiento que la cuida.'),
            ('Oficios', f2, 'Todos los trabajos son importantes.')]


T = dict(
    n=11, id='localidad', titulo='Mi casa, mi cole y mi localidad', bloque='Sociedades y territorios', saberes=['C3', 'C4'],
    objetivo='Conocer la casa, el colegio, la calle y la localidad, los oficios de las personas, las normas para convivir y las normas para ir seguros por la calle.',
    flash=[
        'Casa, colegio, calle, localidad.',
        'Pueblo o ciudad.',
        'Oficios: todos importantes.',
        'Semáforo: rojo paro, verde cruzo.',
        'Cuidamos la calle: no ensuciamos.',
    ],
    cero=[
        'Cartagena y Murcia son ciudades; Bullas es un pueblo.',
        'En el ayuntamiento trabaja el alcalde o la alcaldesa.',
        'En el puerto de Cartagena trabajan pescadores.',
    ],
    fondo=[
        ('Mi entorno', '<p>Vivimos en una <b>casa</b> con nuestra familia, vamos al <b>colegio</b> y paseamos por la <b>calle</b>. Todo eso está en nuestra <b>localidad</b>, que puede ser un <b>pueblo</b> o una <b>ciudad</b>. El <b>ayuntamiento</b> cuida la localidad.</p>'),
        ('Oficios', '<p>Las personas trabajan en muchos <b>oficios</b>: médicos, maestras, bomberos, agricultoras, pescadores, conductores… Todos los trabajos son importantes y los pueden hacer mujeres y hombres.</p>'),
        ('Por la calle', '<p>Cruzamos por el <b>paso de cebra</b>, cuando el muñeco del <b>semáforo</b> está en <b>verde</b>, mirando a los dos lados y de la mano de un adulto. En el coche, siempre con <b>cinturón</b> o silla. Y tiramos la basura a la <b>papelera</b>.</p>\n<div class="box tip"><b>Paseo</b> Con tu familia, busca en tu barrio el ayuntamiento, el centro de salud y la biblioteca.</div>'),
    ],
    reel='c1p-t11-localidad', sim=('semaforo', 'El semáforo', 'Cambia la luz de los coches y mira qué deben hacer los peatones.'),
    ejemplos=[
        dict(t='Cruzar', enun='El muñeco del semáforo está en rojo. ¿Qué haces?',
             sol='<p>Rojo: parar.</p><p class="sol-ok">Espero en la acera.</p>'),
        dict(t='Oficio', enun='¿Quién apaga los incendios?',
             sol='<p>Oficio.</p><p class="sol-ok">Los bomberos y las bomberas.</p>'),
        dict(t='Localidad', enun='¿Cómo se llama el edificio donde se gobierna la localidad?',
             sol='<p>Lo dirige el alcalde o la alcaldesa.</p><p class="sol-ok">El ayuntamiento.</p>'),
    ],
    test=[
        dict(q='Cruzamos la calle por…', o=[
            ('el paso de cebra', True, 'Es seguro.'),
            ('cualquier sitio', False, 'No.'),
            ('entre coches', False, 'No.'),
            ('la rotonda', False, 'No.')]),
        dict(q='El muñeco verde significa…', o=[
            ('puedo cruzar con cuidado', True, 'Mirando.'),
            ('corre', False, 'No.'),
            ('para', False, 'Es el rojo.'),
            ('nada', False, 'No.')]),
        dict(q='¿Quién cultiva la huerta?', o=[
            ('la agricultora', True, 'Oficio.'),
            ('el bombero', False, 'No.'),
            ('el pescador', False, 'No.'),
            ('la médica', False, 'No.')]),
        dict(q='La basura se tira…', o=[
            ('a la papelera', True, 'Calle limpia.'),
            ('al suelo', False, 'No.'),
            ('al mar', False, 'No.'),
            ('al parque', False, 'No.')]),
    ],
    trucos=['Rojo paro, verde cruzo mirando.', 'Todos los oficios son importantes.'],
    errores=['Cruzar sin mirar.', 'Ir en el coche sin cinturón.', 'Pensar que algunos trabajos son solo de chicos o de chicas.'],
    videos=[('Xsg3ntmmlC0', 'La localidad para niños de Primaria', 'Clases Particulares en Ávila')],
    mas='<p>Dibuja un mapa sencillo del camino de tu casa al cole con los semáforos y pasos de cebra.</p>',
)
