from svgs import *
from ._fig import tabla


def figs():
    rows = [('El pañuelo', 'reacción y estrategia', C4), ('La comba', 'salto y ritmo', C3), ('Las chapas', 'precisión', AC), ('La peonza', 'coordinación', C5), ('La rayuela', 'equilibrio', C2), ('Bolos', 'puntería', C6)]
    f1 = tabla(rows, x2=140, size=15, label='Juegos tradicionales')
    rows2 = [('Cooperación', 'todos juntos por un objetivo', C6), ('Oposición', 'uno contra otro', C4), ('Colaboración-oposición', 'equipo contra equipo', AC), ('Reglas', 'las pactamos y las respetamos', C3)]
    f2 = tabla(rows2, x2=210, size=15, label='Tipos de juegos')
    return [('Juegos de siempre', f1, 'Se transmiten de abuelos a nietos y cambian un poco en cada pueblo.'),
            ('Cómo se juega', f2, 'Si cambiamos una regla, el juego cambia: probad variantes.')]


T = dict(
    n=6, id='juegos', titulo='Juegos populares y tradicionales', bloque='Manifestaciones de la cultura motriz', saberes=['E1', 'D1'],
    objetivo='Practicar y valorar juegos populares y tradicionales de la Región de Murcia y de otras culturas, clasificar los juegos por su tipo y crear o adaptar reglas de forma consensuada.',
    flash=[
        'Juegos tradicionales: pañuelo, comba, chapas, peonza, rayuela, bolos.',
        'Se transmiten de generación en generación.',
        'Juegos de cooperación, de oposición y de colaboración-oposición.',
        'Las reglas se pactan y se respetan.',
        'Muchos se juegan con poco material o con ninguno.',
    ],
    cero=[
        'Tus abuelos jugaban a la comba cantando canciones en la calle.',
        'En el pañuelo, cada equipo tiene números y gana quien coge el pañuelo y vuelve sin que le pillen.',
        'Una peonza bien lanzada puede bailar mucho rato.',
    ],
    fondo=[
        ('Juegos de siempre', r'''<p>Los <b>juegos populares y tradicionales</b> se han jugado durante generaciones en las calles y plazas, con poco material: el <b>pañuelo</b>, la <b>comba</b>, las <b>chapas</b>, la <b>peonza</b>, la <b>rayuela</b> o los <b>bolos</b>. Cada pueblo tiene sus variantes y sus nombres.</p>
<p>Otras culturas tienen sus propios juegos; compartirlos en clase es una forma de conocernos mejor.</p>'''),
        ('Tipos de juegos', r'''<p>En los juegos de <b>cooperación</b> todos colaboran (mantener un globo en el aire). En los de <b>oposición</b>, uno contra otro (un pulso de equilibrio). En los de <b>colaboración-oposición</b>, un equipo contra otro (el pañuelo, el balón prisionero).</p>'''),
        ('Las reglas', r'''<p>Las <b>reglas</b> hacen que el juego sea justo y divertido. Se pueden cambiar si todos están de acuerdo, por ejemplo para que juegue todo el mundo o para que sea más difícil.</p>
<div class="box tip"><b>Idea</b> Pregunta a tus abuelos a qué jugaban y enséñaselo a tu clase.</div>'''),
    ],
    reel='e5p-t6-juegos', sim=('juegos', 'Juegos tradicionales', 'Elige un juego y descubre cómo se juega, qué material necesita y qué capacidades trabaja.'),
    ejemplos=[
        dict(t='Clasificar', enun='¿De qué tipo es el balón prisionero?',
             sol='<p>Un equipo contra otro.</p><p class="sol-ok">Colaboración-oposición.</p>'),
        dict(t='Adaptar', enun='En el pañuelo siempre salen los más rápidos. ¿Qué regla podríais cambiar?',
             sol='<p>Que todos participen.</p><p class="sol-ok">Decir dos números a la vez, o que nadie repita hasta que hayan salido todos.</p>'),
        dict(t='Material', enun='Queréis jugar a la rayuela en el patio. ¿Qué necesitáis?',
             sol='<p>Poco material.</p><p class="sol-ok">Tiza para dibujar las casillas y una piedra plana.</p>'),
    ],
    test=[
        dict(q='Un juego tradicional es aquel que…', o=[
            ('se transmite de generación en generación', True, 'Como la comba.'),
            ('acaba de inventarse', False, 'No.'),
            ('solo se juega en el ordenador', False, 'No.'),
            ('no tiene reglas', False, 'Sí las tiene.')]),
        dict(q='Mantener un globo en el aire entre todos es un juego de…', o=[
            ('cooperación', True, 'Todos colaboran.'),
            ('oposición', False, 'No hay rival.'),
            ('colaboración-oposición', False, 'No hay equipos rivales.'),
            ('velocidad pura', False, 'No.')]),
        dict(q='Las reglas de un juego…', o=[
            ('se pueden cambiar si todos están de acuerdo', True, 'Pactadas.'),
            ('las decide solo el que gana', False, 'No.'),
            ('no sirven para nada', False, 'Hacen el juego justo.'),
            ('se cambian a mitad sin avisar', False, 'No.')]),
        dict(q='¿Qué trabaja sobre todo la rayuela?', o=[
            ('el equilibrio', True, 'A la pata coja.'),
            ('la fuerza de brazos', False, 'No.'),
            ('la natación', False, 'No.'),
            ('la flexibilidad del cuello', False, 'No.')]),
    ],
    trucos=['Antes de jugar, repasad las reglas en voz alta.', 'Si un juego excluye a alguien, cambiad una regla.'],
    errores=['Cambiar las reglas a mitad para ganar.', 'Pensar que los juegos tradicionales son aburridos.', 'Dejar siempre fuera a los mismos.'],
    videos=[('mx8pNoOUjU4', '15 juegos tradicionales con los que jugaban padres y abuelos', 'MUNDO DE LA ACTIVIDAD FÍSICA.')],
    mas=r'''<p>Organizad en clase una «feria de juegos tradicionales» con estaciones. Podéis preguntar en la biblioteca municipal por libros de juegos de la Región.</p>''',
)
