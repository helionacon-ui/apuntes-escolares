from svgs import *
from ._fig import tabla


def figs():
    rows = [('Countable', 'an apple, two apples, some eggs', AC), ('Uncountable', 'some water, some bread, some rice', C2), ('some', 'frases afirmativas', C3), ('any', 'negativas y preguntas', C4)]
    f1 = tabla(rows, x2=130, size=15, label='Some and any')
    rows2 = [('I like', 'me gusta', C6), ('I love', 'me encanta', AC), ('I don’t like', 'no me gusta', C4), ('I hate', 'lo odio', C5), ('Would you like…?', '¿quieres…? (educado)', C2)]
    f2 = tabla(rows2, x2=170, size=15, label='Likes and dislikes')
    return [('Can you count it?', f1, 'Agua, pan o arroz no se cuentan: no llevan «a» ni plural.'),
            ('Do you like it?', f2, 'Después de like se pone el nombre o el verbo con -ing: I like swimming.')]


T = dict(
    n=4, id='food', titulo='Food and likes', bloque='Daily life', saberes=['A3', 'A4', 'A5'],
    objetivo='Nombrar alimentos y comidas del día, distinguir nombres contables e incontables, usar some y any, expresar gustos y pedir comida de forma educada.',
    flash=[
        'breakfast, lunch, dinner.',
        'a / an + contable singular: an orange.',
        'some (afirmativa) · any (negativa y pregunta).',
        'I like / love / don’t like / hate.',
        'Can I have…, please? · Would you like…?',
    ],
    cero=[
        'Muchas frutas tienen nombres parecidos en inglés: banana, melon, lemon.',
        'En el Reino Unido se toma «tea» por la tarde.',
        'Pedir por favor (please) y dar las gracias (thank you) es muy importante.',
    ],
    fondo=[
        ('Food vocabulary', r'''<p><i>Fruit: apple, orange, lemon, banana, strawberry, watermelon.</i> <i>Vegetables: tomato, lettuce, carrot, potato, onion.</i> <i>Other: bread, rice, pasta, fish, chicken, eggs, milk, cheese, water.</i></p>
<p>La huerta de Murcia produce muchos <i>lemons</i>, <i>lettuces</i> y <i>tomatoes</i>.</p>'''),
        ('Countable and uncountable', r'''<p>Los nombres <b>contables</b> tienen singular y plural: <i>an egg, three eggs</i>. Los <b>incontables</b> no: <i>water, milk, bread, rice</i>.</p>
<p><b>some</b> en afirmativas (<i>There’s some milk</i>) y <b>any</b> en negativas y preguntas (<i>There isn’t any bread. Are there any apples?</i>).</p>
<div class="box trap"><b>Cuidado</b> No se dice *a bread ni *breads: se dice <i>some bread</i> o <i>a loaf of bread</i>.</div>'''),
        ('Likes and ordering', r'''<p><i>I love paella. I don’t like onions. Do you like fish? — Yes, I do.</i></p>
<p>En un restaurante: <i>Can I have a sandwich and some orange juice, please? — Here you are. — Thank you!</i></p>'''),
    ],
    reel='i5p-t4-food', sim=('quantity', 'Some, any, much, many', 'Elige el alimento y el tipo de frase y mira qué palabra usar.'),
    ejemplos=[
        dict(t='a / an', enun='Complete: «___ apple and ___ banana».',
             sol='<p>an delante de sonido vocal.</p><p class="sol-ok">an apple and a banana.</p>'),
        dict(t='some / any', enun='Complete: «There isn’t ___ milk, but there are ___ oranges».',
             sol='<p>Negativa → any; afirmativa → some.</p><p class="sol-ok">any / some.</p>'),
        dict(t='Pedir', enun='Ask politely for water.',
             sol='<p>Can I have… please?</p><p class="sol-ok">Can I have some water, please?</p>'),
    ],
    test=[
        dict(q='Is there ___ cheese?', o=[
            ('any', True, 'Pregunta → any.'),
            ('some', False, 'some va en afirmativas.'),
            ('a', False, 'Cheese es incontable.'),
            ('an', False, 'No.')]),
        dict(q='Which word is uncountable?', o=[
            ('rice', True, 'No se puede contar grano a grano en la frase.'),
            ('egg', False, 'Es contable.'),
            ('apple', False, 'Es contable.'),
            ('tomato', False, 'Es contable.')]),
        dict(q='I ___ chocolate! It’s my favourite.', o=[
            ('love', True, 'Me encanta.'),
            ('hate', False, 'Es lo contrario.'),
            ('don’t like', False, 'No encaja con «favourite».'),
            ('am', False, 'No.')]),
        dict(q='«Desayuno» is…', o=[
            ('breakfast', True, 'break + fast.'),
            ('lunch', False, 'Es la comida del mediodía.'),
            ('dinner', False, 'Es la cena.'),
            ('snack', False, 'Es un tentempié.')]),
    ],
    trucos=['Si se puede poner un número delante, es contable.', '«Please» y «thank you» abren muchas puertas.'],
    errores=['Decir *a water o *breads.', 'Usar some en preguntas normales.', 'Olvidar «do» en las preguntas con like.'],
    videos=[('unv3EbqRS6w', "Food and drinks: I like / I don't like", 'EngKids')],
    mas=r'''<p>Escribe el menú de un restaurante imaginario en inglés con precios en euros. En ESO usarás much, many y how much / how many.</p>''',
)
