from svgs import *
from ._fig import tabla


def figs():
    rows = [('I love', '❤️❤️', AC), ('I like', '❤️', C3), ('I don’t like', '✗', C4), ('I hate', '✗✗', C6)]
    f1 = tabla(rows, w=320, x2=150, size=16, label='Likes')
    rows2 = [('fruit', 'apple, orange, banana, lemon', AC), ('vegetables', 'tomato, potato, carrot', C3), ('drinks', 'water, milk, juice', C4), ('meals', 'breakfast, lunch, dinner', C6)]
    f2 = tabla(rows2, x2=120, size=15, label='Food')
    return [('How much do you like it?', f1, 'Do you like fish? — Yes, I do / No, I don’t.'),
            ('Food words', f2, 'Murcia es la huerta de Europa: lemons, oranges, peppers…')]


T = dict(
    n=6, id='food', titulo='Food I like', bloque='Daily life', saberes=['A3', 'A4', 'A5'],
    objetivo='Nombrar alimentos y comidas del día, decir lo que te gusta y lo que no, preguntar a otros y pedir algo con educación.',
    flash=[
        'I like apples. I don’t like fish.',
        'Do you like…? — Yes, I do. / No, I don’t.',
        'He likes… · She doesn’t like…',
        'a banana · an apple (delante de vocal: an).',
        'Can I have some water, please?',
    ],
    cero=[
        'En Murcia hay lemons (limones) y oranges por todas partes.',
        'Breakfast, lunch y dinner son las comidas del día.',
        'Se dice «an orange» porque empieza por vocal.',
    ],
    fondo=[
        ('Food', r'''<p><b>Fruit</b>: <i>apple, orange, banana, lemon, strawberry, grapes</i>. <b>Vegetables</b>: <i>tomato, potato, carrot, pepper, lettuce</i>. Otros: <i>bread, cheese, eggs, rice, chicken, fish, pasta</i>. <b>Drinks</b>: <i>water, milk, orange juice</i>.</p>'''),
        ('Likes and dislikes', r'''<p><i>I like / I love / I don’t like</i> + comida. Con he o she: <i>He <b>likes</b> pasta. She <b>doesn’t like</b> milk.</i></p>
<p>Preguntar: <i>Do you like grapes? — Yes, I do.</i> <i>Does he like eggs? — No, he doesn’t.</i></p>'''),
        ('At the table', r'''<p>Para pedir: <i>Can I have some bread, please?</i> Para dar: <i>Here you are.</i> Y siempre: <i>Thank you!</i></p>
<div class="box tip"><b>Idea</b> Di en inglés lo que hay en tu plato en la comida de hoy.</div>'''),
    ],
    reel='i4p-t6-food', sim=('likes', 'Food quiz', 'Completa frases con like, likes, do, does, don’t, a o an.'),
    ejemplos=[
        dict(t='Likes', enun='Write two foods you like and one you don’t like.',
             sol='<p>I like… I don’t like…</p><p class="sol-ok">I like oranges and rice. I don’t like peppers.</p>'),
        dict(t='He / she', enun='Change: «I like cheese» → My mum…',
             sol='<p>She → likes.</p><p class="sol-ok">My mum likes cheese.</p>'),
        dict(t='A / an', enun='Complete: ___ egg, ___ tomato, ___ apple.',
             sol='<p>Vocal → an.</p><p class="sol-ok">an egg, a tomato, an apple</p>'),
    ],
    test=[
        dict(q='Do you like bananas? — Yes, I ___.', o=[
            ('do', True, 'Respuesta corta.'),
            ('like', False, 'No.'),
            ('am', False, 'No.'),
            ('does', False, 'Con I es do.')]),
        dict(q='My friend ___ like milk.', o=[
            ('doesn’t', True, 'He/she → doesn’t.'),
            ('don’t', False, 'Con he/she, doesn’t.'),
            ('isn’t', False, 'No.'),
            ('not', False, 'No.')]),
        dict(q='___ orange', o=[
            ('an', True, 'Empieza por vocal.'),
            ('a', False, 'Delante de vocal, an.'),
            ('two', False, 'Haría falta plural.'),
            ('-', False, 'Hace falta artículo.')]),
        dict(q='«Desayuno» is…', o=[
            ('breakfast', True, 'La primera comida.'),
            ('lunch', False, 'Es la comida.'),
            ('dinner', False, 'Es la cena.'),
            ('snack', False, 'Es la merienda.')]),
    ],
    trucos=['He likes, she likes: con -s.', 'an + vocal.'],
    errores=['Decir *She like pizza.', 'Decir *a apple.', 'Olvidar «please».'],
    videos=[('unv3EbqRS6w', "Food and drinks: I like / I don't like", 'EngKids')],
    mas=r'''<p>Haz una encuesta en clase: «Do you like…?» y dibuja un gráfico con los resultados.</p>''',
)
