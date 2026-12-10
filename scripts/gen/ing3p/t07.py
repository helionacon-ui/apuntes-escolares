from svgs import *
from ._fig import tabla


def figs():
    rows = [('bedroom', 'dormitorio', AC), ('bathroom', 'cuarto de baño', C2), ('kitchen', 'cocina', C3), ('living room', 'salón', C4), ('garden', 'jardín', C6)]
    f1 = tabla(rows, x2=130, size=15, label='Rooms')
    rows2 = [('There is', 'a bed (uno)', AC), ('There are', 'two chairs (varios)', C3), ('Is there…?', 'Yes, there is.', C4), ('Are there…?', 'No, there aren’t.', C6)]
    f2 = tabla(rows2, x2=130, size=15, label='There is / there are')
    return [('My house', f1, 'Upstairs (arriba) y downstairs (abajo).'),
            ('What is there?', f2, 'There’s = there is.')]


T = dict(
    n=7, id='house', titulo='My house', bloque='Places', saberes=['A3', 'A4', 'A5'],
    objetivo='Nombrar las habitaciones y los muebles de la casa y describirla con there is, there are y preposiciones.',
    flash=[
        'bedroom, bathroom, kitchen, living room, garden.',
        'There is a bed. There are two chairs.',
        'Is there a TV? — Yes, there is.',
        'Are there any plants? — No, there aren’t.',
        'In my bedroom there’s a desk.',
    ],
    cero=[
        'Muchas casas de Murcia tienen un patio o una terraza.',
        'There is = hay (uno). There are = hay (varios).',
        'Bed, sofa, table, chair, lamp, fridge.',
    ],
    fondo=[
        ('Rooms and furniture', r'''<p>Habitaciones: <i>bedroom, bathroom, kitchen, living room, dining room, garden, terrace</i>. Muebles: <i>bed, sofa, table, chair, desk, wardrobe, shelf, lamp, fridge, cooker</i>.</p>'''),
        ('There is / there are', r'''<p><b>There is</b> (there’s) + uno: <i>There’s a sofa in the living room.</i> <b>There are</b> + varios: <i>There are three bedrooms.</i> Negativa: <i>There isn’t a garden. There aren’t any pets.</i></p>'''),
        ('Questions', r'''<p><i>Is there a bath? — Yes, there is.</i> <i>Are there any windows? — Yes, there are.</i></p>
<div class="box tip"><b>Truco</b> Dibuja el plano de tu casa y escribe el nombre de cada habitación en inglés.</div>'''),
    ],
    reel='i3p-t7-house', sim=('thereis', 'There is or there are?', 'Elige una cosa, cuántas hay y en qué habitación, y mira cómo cambia la frase.'),
    ejemplos=[
        dict(t='Describe', enun='Describe your bedroom in two sentences.',
             sol='<p>There is / there are.</p><p class="sol-ok">There’s a bed and a desk. There are two windows.</p>'),
        dict(t='Question', enun='Ask if there is a garden.',
             sol='<p>Is there a…?</p><p class="sol-ok">Is there a garden?</p>'),
        dict(t='Negative', enun='Translate: «No hay sillas en la cocina».',
             sol='<p>Plural negativo.</p><p class="sol-ok">There aren’t any chairs in the kitchen.</p>'),
    ],
    test=[
        dict(q='There ___ two beds in my room.', o=[
            ('are', True, 'Plural.'),
            ('is', False, 'Es singular.'),
            ('am', False, 'No.'),
            ('be', False, 'No.')]),
        dict(q='You cook in the…', o=[
            ('kitchen', True, 'Cocina.'),
            ('bedroom', False, 'Dormitorio.'),
            ('bathroom', False, 'Baño.'),
            ('garden', False, 'Jardín.')]),
        dict(q='Is there a TV? — Yes, there ___.', o=[
            ('is', True, 'Respuesta corta.'),
            ('are', False, 'Es singular.'),
            ('has', False, 'No.'),
            ('does', False, 'No.')]),
        dict(q='«Armario» is…', o=[
            ('wardrobe', True, 'Para la ropa.'),
            ('shelf', False, 'Estantería.'),
            ('fridge', False, 'Nevera.'),
            ('cooker', False, 'Cocina (aparato).')]),
    ],
    trucos=['Uno → there is. Varios → there are.', 'Any en preguntas y negativas.'],
    errores=['Decir *There are a sofa.', 'Decir *There is two chairs.', 'Confundir kitchen y chicken.'],
    videos=[('4HqXrSaYh9Y', 'Parts of the house: vocabulary for kids', 'Little CoCo - Learn and Play')],
    mas=r'''<p>Construye con una caja de zapatos tu habitación soñada y preséntala en inglés.</p>''',
)
