from svgs import *
from ._fig import tabla


def figs():
    rows = [('apple', 'manzana', AC), ('banana', 'plátano', C3), ('orange', 'naranja', C4), ('tomato', 'tomate', C6)]
    f1 = tabla([(a, b, c) for a, b, c in rows], w=360, x2=100, size=16, label='Fruit and vegetables')
    rows2 = [('I like…', 'me gusta…', AC), ('I don’t like…', 'no me gusta…', C4), ('Yummy!', '¡qué rico!', C3)]
    f2 = tabla([(a, b, c) for a, b, c in rows2], w=360, x2=154, size=16, label='Likes')
    return [('Fruit and vegetables', f1, 'La Región de Murcia es la huerta de Europa.'),
            ('Likes', f2, 'Pon cara de gusto o de asco al decirlo.')]


T = dict(
    n=8, id='food', titulo='Food I like', bloque='Food', saberes=['A5', 'A3', 'A4', 'B1'],
    objetivo='Nombrar alimentos en inglés y decir lo que nos gusta y lo que no.',
    flash=[
        'apple, banana, orange',
        'tomato, carrot, lettuce',
        'bread, milk, cheese, pizza',
        'I like apples.',
        'I don’t like milk.',
    ],
    cero=[
        'En Murcia se cultivan lemons y oranges.',
        'Breakfast = desayuno.',
        'Water = agua: la mejor bebida.',
    ],
    fondo=[
        ('Food', '<p>Fruta (<i>fruit</i>): <i>apple, banana, orange, lemon, strawberry</i>. Verduras (<i>vegetables</i>): <i>tomato, carrot, lettuce</i>. Y también <i>bread, milk, cheese, eggs, pizza</i>. Algunas se parecen mucho al castellano: <i>banana, tomato, pizza, chocolate</i>.</p>'),
        ('I like…', '<p>Para decir lo que te gusta: <i>I like bananas.</i> Para lo que no: <i>I don’t like carrots.</i> Para preguntar: <i>Do you like pizza?</i> — <i>Yes!</i> / <i>No!</i></p>'),
        ('Healthy food', '<p>La fruta y la verdura son <i>healthy</i> (sanas). En la huerta de Murcia se cultivan muchas: <i>lemons, oranges, lettuce, tomatoes</i>.</p>\n<div class="box tip"><b>Juego</b> En el súper, di en inglés las frutas que veas.</div>'),
    ],
    reel='i2p-t8-food', sim=('food', 'I like…', 'Elige una comida y si te gusta o no. Escucha la frase.'),
    ejemplos=[
        dict(t='Like', enun='Di que te gustan las naranjas.',
             sol='<p>I like + plural.</p><p class="sol-ok">I like oranges.</p>'),
        dict(t='Don’t like', enun='Di que no te gusta el queso.',
             sol='<p>I don’t like…</p><p class="sol-ok">I don’t like cheese.</p>'),
        dict(t='Fruit', enun='Di tres frutas en inglés.',
             sol='<p>Fruit.</p><p class="sol-ok">apple, banana, orange</p>'),
    ],
    test=[
        dict(q='«Apple» es…', o=[
            ('manzana', True, 'Fruta.'),
            ('plátano', False, 'Es banana.'),
            ('naranja', False, 'Es orange.'),
            ('pan', False, 'Es bread.')]),
        dict(q='«I don’t like» significa…', o=[
            ('no me gusta', True, 'Negativa.'),
            ('me gusta', False, 'Es I like.'),
            ('quiero', False, 'No.'),
            ('tengo', False, 'No.')]),
        dict(q='Leche es…', o=[
            ('milk', True, 'Bebida.'),
            ('water', False, 'Agua.'),
            ('cheese', False, 'Queso.'),
            ('egg', False, 'Huevo.')]),
        dict(q='«Do you like pizza?» —', o=[
            ('Yes!', True, 'Respuesta corta.'),
            ('I’m pizza.', False, 'No.'),
            ('Pizza is.', False, 'No.'),
            ('Hello!', False, 'No.')]),
    ],
    trucos=['I like / I don’t like.', 'Fruit and vegetables: healthy.'],
    errores=['Decir «I no like».', 'Confundir orange (naranja) con el color: ¡son la misma palabra!', 'Olvidar la -s: I like apple.'],
    videos=[('unv3EbqRS6w', "Food and drinks: I like / I don't like", 'EngKids')],
    mas='<p>Haz con tu familia el menú de la cena en inglés.</p>',
)
