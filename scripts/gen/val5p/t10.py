from svgs import *
from ._fig import tabla


def figs():
    b = ''
    alturas = [(40, 'bajo'), (80, 'medio'), (120, 'alto')]
    for k, (titulo, extra) in enumerate((('Igualdad', [30, 30, 30]), ('Equidad', [80, 40, 0]))):
        ox = 10 + k * 200
        b += txt(ox + 90, 20, titulo, AC if k else C3, 15, 'middle', True)
        b += line(ox, 170, ox + 180, 170, MU, 1.5) + line(ox, 70, ox + 180, 70, C4, 1.5)
        for i, ((h, n), e) in enumerate(zip(alturas, extra)):
            x = ox + 20 + i * 55
            b += f'<rect x="{x}" y="{170 - e}" width="40" height="{e}" fill="{MU}" opacity=".35"/>'
            b += f'<rect x="{x + 8}" y="{170 - e - h}" width="24" height="{h}" rx="6" fill="{C2 if (170 - e - h) <= 70 else C5}" opacity=".8"/>'
    b += txt(200, 192, 'la línea roja es la valla: ¿quién ve el partido?', MU, 12)
    f1 = svg(400, 200, b, 'Igualdad y equidad')
    rows = [('Solidaridad', 'ayudar a quien lo necesita', C6), ('Voluntariado', 'dar tiempo a los demás', AC), ('Bien común', 'lo que es de todos', C3), ('Impuestos', 'pagan colegios y hospitales', C2)]
    f2 = tabla(rows, x2=140, size=15, label='Cuidar de todos')
    return [('Dar a cada uno lo que necesita', f1, 'A veces, para ser justos, hay que dar más a quien tiene menos.'),
            ('Justicia y solidaridad', f2, 'Los colegios y los hospitales públicos se pagan entre todos.')]


T = dict(
    n=10, id='solidaridad', titulo='Justicia y solidaridad', bloque='Sociedad, justicia y democracia', saberes=['B6'],
    objetivo='Distinguir igualdad y equidad, reconocer situaciones de pobreza e injusticia cercanas y lejanas, y valorar la solidaridad, el voluntariado y el cuidado de los bienes comunes.',
    flash=[
        'Igualdad: dar a todos lo mismo.',
        'Equidad: dar a cada uno lo que necesita.',
        'Solidaridad: ayudar a quien lo necesita.',
        'Los servicios públicos se pagan con los impuestos de todos.',
        'Cuidar lo común: parques, colegios, fuentes.',
    ],
    cero=[
        'Si un compañero se ha roto el brazo, darle más tiempo en el examen es equidad.',
        'Una recogida de alimentos en el cole es solidaridad.',
        'El parque es de todos: si lo rompes, lo pagamos todos.',
    ],
    fondo=[
        ('Igualdad y equidad', r'''<p><b>Igualdad</b> es dar a todos lo mismo. Pero las personas no parten del mismo sitio: a veces lo justo es la <b>equidad</b>, que es dar a cada uno lo que necesita para tener las mismas oportunidades. Por eso hay becas de comedor y libros, o apoyos para alumnos que los necesitan.</p>'''),
        ('Pobreza y solidaridad', r'''<p>En el mundo y también cerca de nosotros hay familias que no tienen lo básico: comida, casa o calefacción. La <b>solidaridad</b> es ayudar: compartir, colaborar con una recogida de alimentos o hacer <b>voluntariado</b>. La ayuda debe respetar siempre la dignidad de quien la recibe.</p>'''),
        ('El bien común', r'''<p>Los <b>bienes comunes</b> (parques, colegios, hospitales, carreteras) se pagan con los <b>impuestos</b> que aportamos entre todos. Cuidarlos es una forma de justicia.</p>
<div class="box tip"><b>Idea</b> Proponed en clase una acción solidaria: una recogida de material escolar, de juguetes o de alimentos.</div>'''),
    ],
    reel='v5p-t10-solidaridad', sim=('reparto', 'Reparto justo', 'Reparte 100 € entre tres familias con necesidades distintas. Compara un reparto igual con uno equitativo.'),
    ejemplos=[
        dict(t='Equidad', enun='Hay 30 lápices y una alumna nueva llega sin material. ¿Cómo se reparten de forma equitativa?',
             sol='<p>Ella necesita más porque no tiene nada.</p><p class="sol-ok">Darle primero lo que le falta y repartir el resto entre los demás.</p>'),
        dict(t='Bien común', enun='Alguien pinta las paredes del parque. ¿Quién paga la limpieza?',
             sol='<p>El parque es público.</p><p class="sol-ok">Todos, con nuestros impuestos: por eso cuidarlo es responsabilidad de todos.</p>'),
        dict(t='Solidaridad', enun='Propón una acción solidaria que pueda hacer tu clase.',
             sol='<p>Algo concreto y posible.</p><p class="sol-ok">Una recogida de alimentos para el banco de alimentos de tu municipio.</p>'),
    ],
    test=[
        dict(q='Dar a cada uno lo que necesita es…', o=[
            ('equidad', True, 'Igualdad de oportunidades.'),
            ('egoísmo', False, 'No.'),
            ('desorden', False, 'No.'),
            ('discriminación', False, 'No.')]),
        dict(q='Los colegios públicos se pagan con…', o=[
            ('los impuestos de todos', True, 'Bien común.'),
            ('los anuncios', False, 'No.'),
            ('nada', False, 'Tienen un coste.'),
            ('el dinero de un solo alumno', False, 'No.')]),
        dict(q='La solidaridad es…', o=[
            ('ayudar a quien lo necesita', True, 'Compartir.'),
            ('quedarse todo', False, 'No.'),
            ('reírse de los demás', False, 'No.'),
            ('no compartir nunca', False, 'No.')]),
        dict(q='Al ayudar a alguien hay que respetar su…', o=[
            ('dignidad', True, 'Sin humillar.'),
            ('ropa', False, 'No es lo importante.'),
            ('edad', False, 'No es lo importante.'),
            ('móvil', False, 'No.')]),
    ],
    trucos=['Igualdad = lo mismo; equidad = lo que cada uno necesita.', 'Lo público es de todos: cuídalo como tuyo.'],
    errores=['Pensar que lo justo es siempre dar lo mismo.', 'Ayudar presumiendo o humillando.', 'Romper lo público porque «no es de nadie».'],
    videos=[('3X4qwBv53iQ', 'Derechos y deberes de los niños y niñas', 'Smile and Learn - Español')],
    mas=r'''<p>Busca con tu familia qué asociaciones de tu municipio ayudan a otras personas y cómo se puede colaborar.</p>''',
)
