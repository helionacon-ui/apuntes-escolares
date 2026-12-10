from svgs import *
from ._fig import tabla


def figs():
    rows = [('bakery', 'panadería', AC), ('library', 'biblioteca', C2), ('park', 'parque', C3), ('supermarket', 'supermercado', C4), ('train station', 'estación de tren', C5), ('hospital', 'hospital', C6)]
    f1 = tabla(rows, x2=140, size=15, label='Places in town')
    rows2 = [('next to', 'al lado de', AC), ('opposite', 'enfrente de', C3), ('between', 'entre', C4), ('turn left / right', 'gira a la izq. / dcha.', C5), ('go straight on', 'sigue recto', C6)]
    f2 = tabla(rows2, x2=150, size=15, label='Directions')
    return [('My town', f1, '«Library» es biblioteca, ¡no librería! (bookshop).'),
            ('How do I get to…?', f2, 'Excuse me, where’s the park? — Go straight on and turn left.')]


T = dict(
    n=11, id='town', titulo='My town', bloque='Places', saberes=['A3', 'A4', 'A5', 'B1', 'A1', 'A2'],
    objetivo='Nombrar los lugares de la ciudad, decir dónde están con next to, opposite y between, y pedir y dar indicaciones sencillas.',
    flash=[
        'bakery, library, park, school, hospital, museum.',
        'The bank is next to the café.',
        'The park is opposite the school.',
        'Excuse me, where’s the library?',
        'Go straight on. Turn left. Turn right.',
    ],
    cero=[
        'En Cartagena hay un museum junto al puerto.',
        '«Library» parece «librería», pero es biblioteca: es un falso amigo.',
        'Para preguntar, empieza con «Excuse me».',
    ],
    fondo=[
        ('Places', r'''<p><i>bakery, butcher’s, supermarket, bank, post office, library, museum, park, playground, cinema, hospital, police station, train station, swimming pool</i>.</p>
<p><i>In my town there’s a big park. There are two supermarkets.</i></p>'''),
        ('Where is it?', r'''<p><i>The café is <b>next to</b> the bank. The library is <b>opposite</b> the park. The bakery is <b>between</b> the bank and the school.</i></p>'''),
        ('Directions', r'''<p>Para preguntar: <i>Excuse me, where’s the museum?</i> Para responder: <i>Go straight on. Turn left. Turn right. It’s on the left.</i></p>
<div class="box trap"><b>Falsos amigos</b> library = biblioteca; bookshop = librería.</div>'''),
    ],
    reel='i4p-t11-town', sim=('town', 'Around town', 'Responde preguntas sobre lugares de la ciudad e indicaciones.'),
    ejemplos=[
        dict(t='Places', enun='Where do you buy bread? Where do you borrow books?',
             sol='<p>Lugares.</p><p class="sol-ok">At the bakery. At the library.</p>'),
        dict(t='Where?', enun='Translate: «El cine está enfrente del parque».',
             sol='<p>Enfrente = opposite.</p><p class="sol-ok">The cinema is opposite the park.</p>'),
        dict(t='Directions', enun='Give directions: recto y luego a la derecha.',
             sol='<p>Imperativos.</p><p class="sol-ok">Go straight on and turn right.</p>'),
    ],
    test=[
        dict(q='You see doctors at the…', o=[
            ('hospital', True, 'Médicos.'),
            ('bakery', False, 'Pan.'),
            ('library', False, 'Libros.'),
            ('park', False, 'Juegos.')]),
        dict(q='«Biblioteca» is…', o=[
            ('library', True, 'Falso amigo.'),
            ('bookshop', False, 'Es librería.'),
            ('bakery', False, 'Es panadería.'),
            ('museum', False, 'Es museo.')]),
        dict(q='The shop is ___ the bank and the café.', o=[
            ('between', True, 'Entre dos cosas.'),
            ('next', False, 'Falta «to».'),
            ('on', False, 'No.'),
            ('in', False, 'No.')]),
        dict(q='«Gira a la izquierda» is…', o=[
            ('Turn left', True, 'Left = izquierda.'),
            ('Turn right', False, 'Derecha.'),
            ('Go straight on', False, 'Recto.'),
            ('Stop', False, 'Para.')]),
    ],
    trucos=['Left: la L que forma tu mano izquierda con el pulgar y el índice.', 'Excuse me… Thank you!'],
    errores=['Decir library para «librería».', 'Decir *next the bank (falta to).', 'Confundir left y right.'],
    videos=[('vzHDBOxn5ts', 'Places in town: 20 places in the city', 'Smart future')],
    mas=r'''<p>Dibuja el mapa de tu barrio con los nombres en inglés y explica cómo ir de tu casa al colegio.</p>''',
)
