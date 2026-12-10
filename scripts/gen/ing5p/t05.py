from svgs import *
from ._fig import tabla


def figs():
    b = ''
    b += f'<rect x="150" y="80" width="90" height="60" fill="{C2}" fill-opacity=".18" stroke="{C2}" stroke-width="2"/>' + txt(195, 115, 'box', C2, 14, 'middle', True)
    P = [(195, 60, 'on', AC), (195, 108, 'in', C4), (195, 162, 'under', C5), (115, 115, 'next to', C3), (270, 115, 'next to', C3)]
    for x, y, t, c in P[:4]:
        b += f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/>' if t != 'in' else f'<circle cx="{x}" cy="{y - 18}" r="9" fill="{c}"/>'
    b += txt(195, 40, 'on', AC, 15, 'middle', True) + txt(215, 95, 'in', C4, 15, 'start', True) + txt(195, 190, 'under', C5, 15, 'middle', True) + txt(100, 140, 'next to', C3, 15, 'middle', True)
    f1 = svg(390, 200, b, 'Prepositions of place')
    rows = [('There is', 'a park near my house', AC), ('There are', 'two supermarkets', C2), ('There isn’t', 'a cinema', C4), ('Is there…?', 'Is there a library? — Yes, there is.', C3)]
    f2 = tabla(rows, x2=120, size=15, label='There is / there are')
    return [('Where is the ball?', f1, 'Otras preposiciones: behind (detrás), in front of (delante), between (entre).'),
            ('My town', f2, 'There is + singular; there are + plural.')]


T = dict(
    n=5, id='home-town', titulo='My house and my town', bloque='Places', saberes=['A4', 'A5', 'A3'],
    objetivo='Describir la casa y la ciudad con there is y there are, situar objetos y lugares con preposiciones y dar indicaciones sencillas.',
    flash=[
        'There is a sofa. There are two bedrooms.',
        'in, on, under, next to, behind, in front of, between.',
        'Rooms: kitchen, living room, bedroom, bathroom.',
        'Places: park, library, hospital, beach, port.',
        'Go straight on, turn left, turn right.',
    ],
    cero=[
        'There is = hay (uno). There are = hay (varios).',
        'Cartagena has got a big port and a Roman theatre.',
        'Para dar indicaciones se usa el imperativo: turn left.',
    ],
    fondo=[
        ('My house', r'''<p><i>I live in a flat in Murcia. There is a kitchen, a living room and a bathroom. There are three bedrooms. There isn’t a garden, but there is a balcony.</i></p>'''),
        ('Prepositions of place', r'''<ul><li><b>in</b>: dentro · <b>on</b>: encima · <b>under</b>: debajo.</li><li><b>next to</b>: al lado · <b>behind</b>: detrás · <b>in front of</b>: delante.</li><li><b>between</b>: entre dos cosas · <b>opposite</b>: enfrente.</li></ul>
<p><i>The cat is under the table. The library is between the bank and the park.</i></p>'''),
        ('My town and directions', r'''<p><i>In my town there is a port, a castle and a beach. There are lots of shops.</i></p>
<p>Indicaciones: <i>Go straight on. Turn left. Turn right. It’s on the corner.</i></p>
<div class="box trap"><b>Cuidado</b> Con plural, <b>there are</b>: *There is two parks.</div>'''),
    ],
    reel='i5p-t5-town', sim=('prep', 'Where is it?', 'Mira el dibujo y elige la preposición correcta.'),
    ejemplos=[
        dict(t='There is / are', enun='Complete: «There ___ a beach and there ___ two hotels».',
             sol='<p>Singular / plural.</p><p class="sol-ok">is / are.</p>'),
        dict(t='Preposición', enun='Translate: «El libro está debajo de la cama».',
             sol='<p>debajo = under.</p><p class="sol-ok">The book is under the bed.</p>'),
        dict(t='Pregunta', enun='Ask if there is a swimming pool in the town.',
             sol='<p>Is there…?</p><p class="sol-ok">Is there a swimming pool in the town?</p>'),
    ],
    test=[
        dict(q='There ___ three parks in my town.', o=[
            ('are', True, 'Plural.'),
            ('is', False, 'Three es plural.'),
            ('has', False, 'No.'),
            ('be', False, 'No.')]),
        dict(q='The cat is ___ the box (dentro).', o=[
            ('in', True, 'Dentro.'),
            ('on', False, 'Encima.'),
            ('under', False, 'Debajo.'),
            ('next to', False, 'Al lado.')]),
        dict(q='«Cocina» is…', o=[
            ('kitchen', True, 'La habitación donde se cocina.'),
            ('bathroom', False, 'Es el baño.'),
            ('bedroom', False, 'Es el dormitorio.'),
            ('chicken', False, '¡Es pollo!')]),
        dict(q='«Gira a la derecha» is…', o=[
            ('Turn right.', True, 'Imperativo.'),
            ('Turn left.', False, 'Es a la izquierda.'),
            ('Go straight on.', False, 'Es todo recto.'),
            ('It’s right.', False, 'Significa «es correcto».')]),
    ],
    trucos=['Dibuja tu casa y escribe los nombres de las habitaciones.', 'Kitchen y chicken suenan parecido: ¡cuidado!'],
    errores=['*There is two…', 'Confundir in y on.', 'Confundir left y right.'],
    videos=[('4HqXrSaYh9Y', 'Parts of the house: vocabulary for kids', 'Little CoCo - Learn and Play')],
    mas=r'''<p>Dibuja un mapa sencillo de tu barrio y escribe cómo ir del colegio a tu casa. En ESO describirás ciudades y compararás lugares.</p>''',
)
