from svgs import *
from ._fig import tabla


def figs():
    b = ''
    for i in range(8):
        x = 30 + i * 48
        fuerte = i in (0, 4)
        b += f'<circle cx="{x}" cy="50" r="{18 if fuerte else 12}" fill="{AC if fuerte else C3}" opacity=".7"/>' + txt(x, 55, str(i + 1), FG, 14, 'middle', True)
    b += txt(200, 100, 'un «ocho»: 8 pulsos para un paso de baile', MU, 13)
    f1 = svg(400, 115, b, 'Contar en ochos')
    rows = [('Gesto', 'cara y manos', C4), ('Postura', 'cómo colocas el cuerpo', C3), ('Espacio', 'cerca, lejos, arriba, abajo', AC), ('Tiempo', 'rápido, lento, al ritmo', C2), ('Energía', 'fuerte o suave', C5)]
    f2 = tabla(rows, x2=120, size=15, label='Herramientas de la expresión')
    return [('El ritmo del baile', f1, 'Las coreografías se cuentan de 8 en 8: «5, 6, 7, 8… ¡y empieza!».'),
            ('Comunicar con el cuerpo', f2, 'Con el cuerpo se puede contar una historia sin palabras.')]


T = dict(
    n=9, id='expresion', titulo='Expresión corporal y danza', bloque='Manifestaciones de la cultura motriz', saberes=['E2', 'E1'],
    objetivo='Expresar emociones e ideas con el cuerpo, seguir el pulso de la música contando en ochos y crear en grupo una coreografía sencilla, incluyendo danzas tradicionales.',
    flash=[
        'El cuerpo comunica: gesto, postura y movimiento.',
        'Espacio, tiempo y energía cambian el mensaje.',
        'Las coreografías se cuentan en ochos.',
        'Danzas tradicionales: parranda, jota, danzas del mundo.',
        'En grupo: sincronizarse escuchando la música.',
    ],
    cero=[
        'Sin hablar, puedes mostrar que tienes frío o que estás cansado.',
        'En la mímica, se imagina un objeto invisible.',
        'Muchas canciones se pueden bailar contando 1, 2, 3… hasta 8.',
    ],
    fondo=[
        ('Expresar con el cuerpo', r'''<p>Con el <b>gesto</b>, la <b>postura</b> y el <b>movimiento</b> comunicamos sin palabras. Moverse en distintos <b>espacios</b> (cerca, lejos, arriba, abajo), <b>tiempos</b> (rápido, lento) y <b>energías</b> (fuerte, suave) cambia lo que transmitimos. La <b>mímica</b> cuenta historias solo con el cuerpo.</p>'''),
        ('Bailar al ritmo', r'''<p>Para bailar hay que encontrar el <b>pulso</b> de la música. Las coreografías se organizan en <b>ochos</b>: 8 pulsos para cada paso o figura. El 1 y el 5 suelen ser los más marcados.</p>'''),
        ('Danzas de aquí y de allá', r'''<p>En la Región se bailan <b>parrandas</b> y <b>jotas</b> en las fiestas, y los grupos de coros y danzas las mantienen vivas. Conocer danzas de otros países ayuda a respetar otras culturas.</p>
<div class="box tip"><b>Idea</b> Para crear una coreografía: elegid música, contad los ochos, inventad un paso para cada uno y ensayad despacio antes de ir a la velocidad real.</div>'''),
    ],
    reel='e6p-t9-expresion', sim=('ritmo', 'Cuenta en ochos', 'Elige el tempo y pulsa iniciar. Sigue los ochos con palmas o con pasos.'),
    ejemplos=[
        dict(t='Ochos', enun='Una canción tiene un tempo de 120 pulsos por minuto. ¿Cuánto dura un ocho?',
             sol='<p>120 pulsos en 60 s: cada pulso dura 0,5 s; 8 × 0,5.</p><p class="sol-ok">4 segundos.</p>'),
        dict(t='Expresión', enun='Representa «tengo prisa» sin hablar.',
             sol='<p>Usa tiempo y energía.</p><p class="sol-ok">Pasos rápidos, mirar el reloj, gesto preocupado.</p>'),
        dict(t='Coreografía', enun='Tenéis 4 ochos. Proponed una estructura sencilla.',
             sol='<p>Un paso por ocho.</p><p class="sol-ok">1.º pasos laterales, 2.º palmas y giro, 3.º avanzar y retroceder, 4.º figura final.</p>'),
    ],
    test=[
        dict(q='Las coreografías se cuentan en…', o=[
            ('ochos', True, '8 pulsos.'),
            ('cincos', False, 'No.'),
            ('decenas', False, 'No.'),
            ('minutos', False, 'No.')]),
        dict(q='La mímica es…', o=[
            ('contar algo sin palabras', True, 'Solo con el cuerpo.'),
            ('cantar', False, 'No.'),
            ('correr rápido', False, 'No.'),
            ('leer en voz alta', False, 'No.')]),
        dict(q='Una danza tradicional de la Región es…', o=[
            ('la parranda', True, 'Y la jota.'),
            ('el vals vienés', False, 'Es de Austria.'),
            ('el tango', False, 'Es de Argentina.'),
            ('el hip hop', False, 'Es urbano.')]),
        dict(q='Moverse con energía suave transmite…', o=[
            ('calma o delicadeza', True, 'Suave.'),
            ('enfado', False, 'Eso es fuerte.'),
            ('prisa', False, 'Eso es rápido.'),
            ('nada', False, 'Todo comunica.')]),
    ],
    trucos=['«5, 6, 7, 8»: la cuenta para empezar.', 'Ensaya despacio y luego a velocidad real.'],
    errores=['Bailar sin escuchar la música.', 'Reírse de los compañeros que se expresan.', 'Empezar a la velocidad real sin ensayar.'],
    videos=[('_jy5Hij6e98', 'Expresión corporal en Educación Física', 'COLEGIO SAN JUAN BOSCO')],
    mas=r'''<p>Busca con tu familia una actuación de un grupo de coros y danzas en las fiestas de tu municipio. En ESO crearéis coreografías más largas.</p>''',
)
