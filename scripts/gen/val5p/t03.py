from svgs import *
from ._fig import tabla


def figs():
    rows = [('En casa', 'tareas y horarios', C3), ('En el cole', 'normas de clase y de convivencia', AC), ('En la calle', 'leyes: tráfico, limpieza', C4), ('En el juego', 'reglas pactadas', C6)]
    f1 = tabla(rows, x2=120, size=15, label='Normas por todas partes')
    rows2 = [('Derecho', 'lo que puedo recibir o hacer', C2), ('Deber', 'lo que debo hacer por los demás', C4), ('Ejemplo', 'derecho a aprender, deber de estudiar', C3)]
    f2 = tabla(rows2, x2=110, size=15, label='Derechos y deberes')
    return [('Para convivir', f1, 'Sin normas, mandaría el más fuerte.'),
            ('Las dos caras', f2, 'Mis derechos son los deberes de otros, y al revés.')]


T = dict(
    n=3, id='normas', titulo='Normas, derechos y deberes', bloque='Autoconocimiento y autonomía moral', saberes=['A3'],
    objetivo='Explicar para qué sirven las normas, distinguir normas de casa, del colegio, leyes y reglas de juego, relacionar derechos y deberes y participar en la creación de normas justas.',
    flash=[
        'Las normas hacen posible convivir.',
        'Hay normas de casa, del cole, leyes y reglas de juego.',
        'Cada derecho va unido a un deber.',
        'Las normas justas protegen a todos por igual.',
        'Las normas de clase se pueden pactar entre todos.',
    ],
    cero=[
        'Sin turnos de palabra, en clase hablaríamos todos a la vez.',
        'Tienes derecho a jugar en el recreo y el deber de dejar jugar a los demás.',
        'El semáforo es una ley que nos protege.',
    ],
    fondo=[
        ('¿Para qué sirven las normas?', r'''<p>Las <b>normas</b> organizan la convivencia: dicen qué se puede hacer y qué no. Hay normas de <b>casa</b>, del <b>colegio</b>, <b>reglas</b> de los juegos y <b>leyes</b> que aprueban los parlamentos y que todos debemos cumplir. Una norma es <b>justa</b> si trata a todos por igual y protege a los más débiles.</p>'''),
        ('Derechos y deberes', r'''<p>Un <b>derecho</b> es algo que nos corresponde (aprender, jugar, que nos respeten). Un <b>deber</b> es algo que debemos hacer (estudiar, respetar, cuidar lo común). Van juntos: si tengo derecho a que me escuchen, tengo el deber de escuchar.</p>'''),
        ('Participar', r'''<p>En el colegio, los <b>delegados</b> de clase y las <b>asambleas</b> permiten que el alumnado opine. Una buena forma de crear normas es proponerlas en asamblea, votarlas y revisarlas.</p>
<div class="box tip"><b>Idea</b> Proponed en asamblea tres normas para el recreo y escribidlas en un cartel.</div>'''),
    ],
    reel='v5p-t3-normas', sim=('normas', '¿Qué tipo de norma es?', 'Lee cada norma y decide si es de casa, del cole, una ley o una regla de juego.'),
    ejemplos=[
        dict(t='Para qué', enun='¿Para qué sirve la norma de levantar la mano en clase?',
             sol='<p>Para organizar los turnos.</p><p class="sol-ok">Para que todos puedan hablar y ser escuchados.</p>'),
        dict(t='Derecho y deber', enun='Tienes derecho a un patio limpio. ¿Qué deber va unido?',
             sol='<p>Lo que pido a otros, lo hago yo.</p><p class="sol-ok">El deber de tirar la basura a la papelera.</p>'),
        dict(t='Justa', enun='«Solo los de 6.º pueden usar la pista de fútbol.» ¿Es una norma justa?',
             sol='<p>No trata a todos por igual.</p><p class="sol-ok">No: sería más justo un horario por turnos para todos los cursos.</p>'),
    ],
    test=[
        dict(q='Las leyes las aprueban…', o=[
            ('los parlamentos', True, 'Representan a la ciudadanía.'),
            ('los niños del patio', False, 'No.'),
            ('una sola persona', False, 'No en democracia.'),
            ('los anuncios', False, 'No.')]),
        dict(q='Un deber es…', o=[
            ('algo que debo hacer', True, 'Por mí y por los demás.'),
            ('algo que me regalan', False, 'No.'),
            ('un juego', False, 'No.'),
            ('una emoción', False, 'No.')]),
        dict(q='Una norma es justa si…', o=[
            ('trata a todos por igual', True, 'Y protege a los más débiles.'),
            ('beneficia solo a unos pocos', False, 'No.'),
            ('nadie la entiende', False, 'No.'),
            ('cambia cada día', False, 'No.')]),
        dict(q='Si tengo derecho a que me escuchen, tengo el deber de…', o=[
            ('escuchar a los demás', True, 'Van juntos.'),
            ('gritar', False, 'No.'),
            ('callar siempre', False, 'No.'),
            ('nada', False, 'Sí hay deber.')]),
    ],
    trucos=['Derecho ↔ deber: van de la mano.', '¿Es justa? Pregunta si trata igual a todos.'],
    errores=['Pensar que las normas solo sirven para castigar.', 'Exigir derechos sin cumplir deberes.', 'Cambiar las normas sin contar con los demás.'],
    videos=[('3X4qwBv53iQ', 'Derechos y deberes de los niños y niñas', 'Smile and Learn - Español')],
    mas=r'''<p>Mira en casa qué normas tenéis y por qué. Busca con tu familia la web de tu ayuntamiento: allí aparecen las ordenanzas de tu municipio.</p>''',
)
