from svgs import *
from ._fig import tabla


def figs():
    rows = [('bedroom', 'dormitorio', AC), ('kitchen', 'cocina', C3), ('bathroom', 'baño', C4), ('living room', 'salón', C6)]
    f1 = tabla([(a, b, c) for a, b, c in rows], w=360, x2=135, size=16, label='Rooms')
    rows2 = [('bed', 'cama', AC), ('sofa', 'sofá', C3), ('table', 'mesa', C4), ('Where’s…?', '¿dónde está…?', C6)]
    f2 = tabla([(a, b, c) for a, b, c in rows2], w=360, x2=116, size=16, label='Furniture')
    return [('Rooms', f1, 'Garden = jardín.'),
            ('Furniture', f2, 'Where’s mum? — In the kitchen.')]


T = dict(
    n=11, id='house', titulo='My house', bloque='Places', saberes=['A5', 'A3', 'A4'],
    objetivo='Nombrar las habitaciones y algunos muebles de la casa en inglés y decir dónde está alguien.',
    flash=[
        'bedroom, kitchen, bathroom',
        'living room, garden',
        'bed, sofa, table, chair',
        'Where’s dad?',
        'In the kitchen.',
    ],
    cero=[
        'Muchas casas de la Región tienen patio o terraza.',
        'I sleep in my bedroom.',
        'We cook in the kitchen.',
    ],
    fondo=[
        ('Rooms', '<p><i>bedroom</i> (dormitorio), <i>kitchen</i> (cocina), <i>bathroom</i> (baño), <i>living room</i> (salón), <i>garden</i> (jardín).</p>'),
        ('Furniture', '<p><i>bed</i> (cama), <i>sofa</i> (sofá), <i>table</i> (mesa), <i>chair</i> (silla), <i>bath</i> (bañera), <i>fridge</i> (nevera).</p>'),
        ('Where is…?', '<p>Para preguntar dónde está alguien: <i>Where’s grandma?</i> — <i>In the garden.</i></p>\n<div class="box tip"><b>Juego</b> Escondite en inglés: quien busca pregunta «Where’s…?».</div>'),
    ],
    reel='i1p-t11-house', sim=('house', 'Rooms', 'Mira el dibujo, escucha y elige la habitación.'),
    ejemplos=[
        dict(t='Room', enun='¿Dónde duermes? Responde en inglés.',
             sol='<p>Habitación para dormir.</p><p class="sol-ok">In my bedroom.</p>'),
        dict(t='Where', enun='Where’s the fridge?',
             sol='<p>Donde se cocina.</p><p class="sol-ok">In the kitchen.</p>'),
        dict(t='Word', enun='¿Cómo se dice «salón»?',
             sol='<p>Living + room.</p><p class="sol-ok">living room</p>'),
    ],
    test=[
        dict(q='«Kitchen» es…', o=[
            ('cocina', True, 'Se cocina.'),
            ('baño', False, 'Es bathroom.'),
            ('dormitorio', False, 'Es bedroom.'),
            ('jardín', False, 'Es garden.')]),
        dict(q='Cama es…', o=[
            ('bed', True, 'Para dormir.'),
            ('sofa', False, 'Sofá.'),
            ('table', False, 'Mesa.'),
            ('chair', False, 'Silla.')]),
        dict(q='«Where’s dad?» pregunta…', o=[
            ('dónde está papá', True, 'Where = dónde.'),
            ('quién es papá', False, 'No.'),
            ('cómo está papá', False, 'No.'),
            ('cuántos años tiene', False, 'No.')]),
        dict(q='Bathroom es…', o=[
            ('cuarto de baño', True, 'Bath = bañera.'),
            ('dormitorio', False, 'No.'),
            ('cocina', False, 'No.'),
            ('salón', False, 'No.')]),
    ],
    trucos=['Where’s…? — In the…', 'Bed → bedroom.'],
    errores=['Confundir kitchen y chicken (pollo).', 'Decir «in the bed room» separado y sin sentido: es bedroom.', 'Olvidar «the»: in kitchen.'],
    videos=[('4HqXrSaYh9Y', 'Parts of the house: vocabulary for kids', 'Little CoCo - Learn and Play')],
    mas='<p>Dibuja el plano de tu casa y escribe el nombre de cada habitación en inglés.</p>',
)
