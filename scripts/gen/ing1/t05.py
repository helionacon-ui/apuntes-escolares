from svgs import *
from ._fig import tabla


def figs():
    rows = [('Cortos', 'cheap → cheaper → the cheapest', AC), ('-y', 'easy → easier → the easiest', C2), ('Largos', 'expensive → more expensive → the most expensive', C3),
            ('Irregulares', 'good-better-best; bad-worse-worst; far-further-furthest', C4), ('Igualdad', 'as tall as; not as/so tall as', C5), ('Progresión', 'the more you read, the better you write', C6)]
    f1 = tabla(rows, w=600, x2=110, size=12.5, label='Comparativos y superlativos')
    rows = [('Contables', 'many, a few, few, a number of', AC), ('Incontables', 'much, a little, little, a great deal of', C2), ('Ambos', 'a lot of, some, any, no, plenty of', C3),
            ('a / an', 'uno cualquiera, primera mención', C4), ('the', 'conocido o único: the sun, the Mediterranean', C5), ('Sin artículo', 'en general: I love music; Spain, Murcia', C6)]
    f2 = tabla(rows, w=600, x2=110, size=12.5, label='Cuantificadores y artículos')
    return [('Comparar', f1, 'Una sílaba: -er/-est; dos o más: more/most (salvo las terminadas en -y).'),
            ('Cantidades', f2, 'Few (pocos, matiz negativo) ≠ a few (algunos).')]


T = dict(
    n=5, id='compare', titulo='Comparatives, quantifiers and articles', bloque='Grammar', saberes=['A4', 'A5'],
    objetivo='Comparar personas, lugares y cosas con comparativos y superlativos, usar cuantificadores con nombres contables e incontables y elegir correctamente a/an, the o ningún artículo.',
    flash=[
        'cheap → cheaper → the cheapest; expensive → more expensive → the most expensive.',
        'good → better → best; bad → worse → worst; far → further → furthest.',
        'as … as (igualdad); much/far/a bit + comparativo (intensificar).',
        'many/few con contables; much/little con incontables; a lot of con ambos.',
        'Sin artículo para hablar en general: Life is short. Dogs are loyal.',
    ],
    cero=[
        'Para comparar en inglés añadimos -er o usamos more.',
        'Información, consejo y dinero son incontables: no llevan -s.',
        'En español decimos «el arte»; en inglés, «art» si hablas en general.',
    ],
    fondo=[
        ('Comparativos y superlativos', r'''<p>Adjetivos de una sílaba y de dos terminadas en -y: <i>older, the biggest, happier</i>. Resto: <i>more interesting, the most beautiful</i>. Se compara con <b>than</b>: <i>Cartagena is <b>older than</b> Murcia.</i> El superlativo lleva <b>the</b> y suele ir con <b>in</b> para lugares: <i>the highest mountain <b>in</b> the Region</i>. Para intensificar: <i>much / far / a lot bigger</i>; para suavizar: <i>a bit / slightly bigger</i>.</p>'''),
        ('Otras comparaciones', r'''<p>Igualdad: <i>as fast <b>as</b></i>. Inferioridad: <i>less expensive than</i> o <i>not as expensive as</i>. Doble comparativo: <i>It's getting <b>hotter and hotter</b></i>. Proporción: <i><b>The</b> more you practise, <b>the</b> better you get.</i></p>'''),
        ('Cuantificadores', r'''<p>Contables: <i>many students, a few friends, few people</i>. Incontables: <i>much time, a little money, little hope</i>. <b>a few / a little</b> = algunos, suficiente; <b>few / little</b> = pocos, casi nada. Incontables frecuentes: <i>information, advice, news, furniture, homework, luggage</i>: <i>a piece of advice</i>, no <i>an advice</i>.</p>'''),
        ('Artículos', r'''<p><b>a/an</b> en la primera mención y con profesiones: <i>She's <b>an</b> engineer.</i> <b>the</b> para lo ya conocido o único: <i>the sun, the Mar Menor, the UK</i>. Sin artículo con sustantivos en general, la mayoría de países y ciudades, comidas y deportes: <i>I play football. Breakfast is at 8.</i></p>
<div class="box trap"><b>Cuidado</b> «La gente es amable» → <i>People are kind</i>, no <i>The people is kind</i>.</div>'''),
    ],
    reel='i1-t5-compare', sim=('compare', 'Comparison builder', 'Elige un adjetivo y el grado: el simulador forma el comparativo o el superlativo y lo usa en una frase sobre la Región de Murcia.'),
    ejemplos=[
        dict(t='Comparar', enun='Write sentences: «La Manga / Calblanque (crowded)» and «Revolcadores / mountain / high / in the Region of Murcia» (superlative).',
             sol=r'''<p class="sol-ok">La Manga is more crowded than Calblanque. · Revolcadores is the highest mountain in the Region of Murcia.</p>'''),
        dict(t='Few o a few', enun='Complete: «I have ___ friends here, so I’m not lonely» / «There’s ___ water left: we need more.»',
             sol=r'''<p class="sol-ok">a few (algunos) · little (casi nada).</p>'''),
        dict(t='Artículos', enun='Correct: «The life in the Murcia is very relaxed.»',
             sol=r'''<p class="sol-ok">Life in Murcia is very relaxed.</p>'''),
    ],
    test=[
        dict(q='«This exam was ___ than the last one.»', o=[('easier', True, '-y → -ier.'), ('more easy', False, 'No.'), ('easyer', False, 'Ortografía.'), ('the easiest', False, 'Superlativo.')]),
        dict(q='«It’s the ___ day of my life.»', o=[('best', True, 'Superlativo de good.'), ('better', False, 'Comparativo.'), ('goodest', False, 'No.'), ('most good', False, 'No.')]),
        dict(q='«Can you give me some ___?»', o=[('advice', True, 'Incontable.'), ('advices', False, 'No lleva -s.'), ('an advice', False, 'No.'), ('advise', False, 'Es el verbo.')]),
        dict(q='«How ___ money do you need?»', o=[('much', True, 'Incontable.'), ('many', False, 'Contables.'), ('few', False, 'No.'), ('a lot', False, 'No.')]),
    ],
    trucos=['Than con comparativo; the con superlativo.', 'Incontables: sin a/an y sin -s.', 'Habla en general sin artículo.'],
    errores=['«More bigger».', '«The people are…» para hablar en general.', '«An information».'],
    videos=[('j-ihO5w2Jik', 'Comparativos y superlativos en inglés', 'Mr. Javier English Academy')],
    mas=r'''<p>Escribe un párrafo comparando dos lugares de la Región (por ejemplo, Cartagena y Caravaca) con al menos cinco comparativos y un superlativo.</p>''',
)
