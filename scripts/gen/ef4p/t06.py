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
    objetivo='Conocer y practicar juegos populares y tradicionales de la Región de Murcia y de otras culturas, respetando sus reglas y aprendiéndolos de los mayores.',
    flash=[
        'Juegos tradicionales: se aprenden de los mayores.',
        'Comba, rayuela, canicas, peonza, escondite.',
        'Pocas normas y material sencillo.',
        'Cada cultura tiene sus juegos.',
        'Respetar las reglas y a los demás.',
    ],
    cero=[
        'Tus abuelos jugaban a la comba en la calle.',
        'La rayuela se dibuja con tiza en el suelo.',
        'Muchos niños de otros países juegan a juegos parecidos.',
    ],
    fondo=[
        ('Juegos de siempre', '<p>Los <b>juegos tradicionales</b> pasan de padres a hijos. Usan material sencillo: una cuerda (comba), una tiza (rayuela), canicas, una peonza o un pañuelo. Muchos tienen canciones para saltar o contar.</p>'),
        ('Juegos de aquí y de allí', '<p>En la Región se jugaba al <b>tángano</b>, a la <b>billarda</b>, al <b>pañuelo</b> o al <b>escondite</b>. Tus compañeros de otros países conocen juegos que podemos aprender todos.</p>'),
        ('Las reglas', '<p>Antes de empezar, poneos de acuerdo en las <b>normas</b>. Respetarlas y aceptar perder hacen que el juego sea divertido para todos.</p>\n<div class="box tip"><b>Pregunta</b> ¿A qué jugaban tus abuelos en la calle? Pídeles que te lo enseñen.</div>'),
    ],
    reel='e4p-t6-juegos', sim=('juegos', 'Juegos tradicionales', 'Elige un juego y descubre cómo se juega, qué material necesita y qué capacidades trabaja.'),
    ejemplos=[
        dict(t='Material', enun='¿Qué material necesitas para la rayuela?',
             sol='<p>Algo para dibujar y lanzar.</p><p class="sol-ok">Una tiza y una piedra plana.</p>'),
        dict(t='Habilidad', enun='¿Qué habilidad trabajas en la comba?',
             sol='<p>Pasar la cuerda.</p><p class="sol-ok">El salto y la coordinación.</p>'),
        dict(t='Normas', enun='En el pañuelo, dos jugadores cogen el pañuelo a la vez. ¿Qué hacéis?',
             sol='<p>Normas acordadas.</p><p class="sol-ok">Aplicar la norma pactada antes de empezar, por ejemplo repetir la jugada.</p>'),
    ],
    test=[
        dict(q='Los juegos tradicionales se aprenden…', o=[
            ('de los mayores', True, 'De generación en generación.'),
            ('solo en internet', False, 'No.'),
            ('en la tele', False, 'No.'),
            ('nunca', False, 'No.')]),
        dict(q='Para jugar a la comba necesitas…', o=[
            ('una cuerda', True, 'Para saltar.'),
            ('una pelota', False, 'No.'),
            ('una raqueta', False, 'No.'),
            ('un casco', False, 'No.')]),
        dict(q='Antes de un juego hay que…', o=[
            ('ponerse de acuerdo en las normas', True, 'Así no hay discusiones.'),
            ('empezar sin hablar', False, 'No.'),
            ('elegir quién gana', False, 'No.'),
            ('hacer trampas', False, 'Nunca.')]),
        dict(q='Un juego popular usa material…', o=[
            ('sencillo', True, 'Cuerda, tiza, pañuelo.'),
            ('muy caro', False, 'No.'),
            ('electrónico', False, 'No.'),
            ('peligroso', False, 'No.')]),
    ],
    trucos=['Pregunta a tus abuelos a qué jugaban.', 'Normas claras antes de empezar.'],
    errores=['Cambiar las reglas a mitad del juego.', 'Excluir a alguien.', 'Enfadarse al perder.'],
    videos=[('mx8pNoOUjU4', '15 juegos tradicionales con los que jugaban padres y abuelos', 'MUNDO DE LA ACTIVIDAD FÍSICA.')],
    mas='<p>Organiza con tu familia una tarde de juegos tradicionales en el parque.</p>',
)
