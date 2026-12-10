from svgs import *
from ._fig import rejilla


def figs():
    f1 = rejilla(['Contables', 'Incontables'],
                 [('Ejemplos', ['apple, chair, friend', 'water, bread, money']), ('Singular', ['There’s an apple.', 'There’s some water.']), ('Plural', ['There are some apples.', '— (no tienen plural)']),
                  ('Negativa', ['There aren’t any eggs.', 'There isn’t any milk.']), ('¿Cuántos?', ['How many…?', 'How much…?']), ('Mucho', ['many / a lot of', 'much / a lot of'])],
                 w0=86, cw=165, rh=29, size=12.5, label='Countable and uncountable')
    f2 = rejilla(['Afirmativa', 'Negativa y pregunta'],
                 [('Regla', ['some', 'any']), ('Ejemplo', ['I’ve got some milk.', 'Have you got any milk?']), ('Excepción', ['Would you like some tea?', '(ofrecer o pedir: some)'])],
                 w0=86, cw=180, rh=30, size=12.5, label='Some and any')
    return [('Contar o no contar', f1, 'Los incontables no llevan a/an ni -s: some bread, no *a bread.'),
            ('Some y any', f2, 'Some en afirmativas y ofrecimientos; any en negativas y preguntas.')]


T = dict(
    n=4, id='there-is-quantity', titulo='There is / there are and quantities', bloque='Grammar', saberes=['A4', 'A5'],
    objetivo='Describir lugares con there is/are y preposiciones, distinguir nombres contables e incontables y usar a/an, some, any, much, many y a lot of con el vocabulario de la comida y la casa.',
    flash=[
        'There is + singular / incontable; there are + plural.',
        'Contables (apples) e incontables (water).',
        'some en afirmativas; any en negativas y preguntas.',
        'How many + contable; how much + incontable.',
        'a lot of con ambos; many/much sobre todo en negativas y preguntas.',
    ],
    cero=[
        'There is = hay (una cosa). There are = hay (varias).',
        'El agua no se cuenta: se cuenta en vasos o botellas.',
        'Muy útil para describir tu casa o tu ciudad.',
    ],
    fondo=[
        ('There is / there are', r'''<p><i>There’s a park near my house. There are two supermarkets in my street. Is there a cinema? — Yes, there is. Are there any museums? — Yes, there are.</i> Con preposiciones de lugar: <i>in, on, under, next to, between, behind, in front of, opposite</i>: <i>There’s a fountain in front of the cathedral.</i></p>'''),
        ('Contables e incontables', r'''<p>Los <b>contables</b> tienen singular y plural (<i>an egg, three eggs</i>). Los <b>incontables</b> no tienen plural ni llevan a/an: <i>water, milk, bread, rice, cheese, money, information, homework</i>. Para contarlos usamos recipientes: <i>a bottle of water, a slice of bread, a kilo of tomatoes</i>.</p>'''),
        ('Cuantificadores', r'''<p><b>some</b> en afirmativas (<i>There’s some cheese</i>) y para ofrecer o pedir (<i>Would you like some lemonade?</i>); <b>any</b> en negativas y preguntas (<i>There aren’t any onions. Is there any juice?</i>). <b>How many</b> apples? <b>How much</b> sugar? <b>A lot of</b> sirve para ambos: <i>There are a lot of tourists in Cartagena in summer.</i></p>
<div class="box trap"><b>Cuidado</b> <i>homework</i> e <i>information</i> son incontables: <i>a lot of homework</i>, no *homeworks.</div>'''),
    ],
    reel='i1e-t4-quantity', sim=('quantity', 'Shopping list', 'Elige un alimento y una cantidad: verás si es contable o incontable y la frase correcta con some, any, many o much.'),
    ejemplos=[
        dict(t='Describir', enun='Describe your classroom with three sentences using there is/are.',
             sol='<p>Singular, plural y negativa.</p><p class="sol-ok">There’s a whiteboard. There are twenty-five desks. There isn’t a TV.</p>'),
        dict(t='Some / any', enun='Complete: «We haven’t got ___ eggs, but there’s ___ flour.»',
             sol='<p>Negativa → any; afirmativa → some.</p><p class="sol-ok">any / some.</p>'),
        dict(t='How much / many', enun='Ask about: oranges / milk.',
             sol='<p>Contable / incontable.</p><p class="sol-ok">How many oranges are there? How much milk is there?</p>'),
    ],
    test=[
        dict(q='There ___ two parks in my town.', o=[
            ('are', True, 'Plural.'),
            ('is', False, 'Singular.'),
            ('be', False, 'No.'),
            ('has', False, 'No.')]),
        dict(q='How ___ water do you drink?', o=[
            ('much', True, 'Incontable.'),
            ('many', False, 'Contable.'),
            ('lot', False, 'No.'),
            ('any', False, 'No.')]),
        dict(q='Is there ___ bread?', o=[
            ('any', True, 'Pregunta.'),
            ('some', False, 'Normalmente en afirmativas.'),
            ('a', False, 'Incontable.'),
            ('many', False, 'Incontable.')]),
        dict(q='I’d like ___ orange, please.', o=[
            ('an', True, 'Empieza por sonido vocálico.'),
            ('a', False, 'Delante de vocal, an.'),
            ('some', False, 'Es singular contable.'),
            ('any', False, 'No.')]),
    ],
    trucos=['¿Se puede contar? → many; si no → much.', 'Some: sí. Any: no y ¿?', 'Incontables: un vaso de, una barra de…'],
    errores=['*There are a park.', '*an information / *homeworks.', '*How much apples?'],
    videos=[('LGW6xCKzWEc', 'There is / there are, a/an, some, any y no', 'luisthree')],
    mas=r'''<p>Escribe en inglés la lista de la compra para una cena con tu familia: usa a/an, some y cantidades (a kilo of, a bottle of, a packet of).</p>''',
)
