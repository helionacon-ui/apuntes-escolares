from svgs import *
from ._fig import tabla


def figs():
    rows = [('tall', 'taller · the tallest', AC), ('big', 'bigger · the biggest', C2), ('happy', 'happier · the happiest', C3), ('beautiful', 'more beautiful · the most beautiful', C4), ('good / bad', 'better, the best · worse, the worst', C5)]
    f1 = tabla(rows, x2=110, size=14.5, label='Comparatives and superlatives')
    b = ''
    H = [('Revolcadores', 2000, AC), ('Sierra Espuña', 1580, C2), ('Monte Arabí', 1065, C4)]
    for i, (n, h, c) in enumerate(H):
        x = 30 + i * 130
        hh = h / 2000 * 130
        b += f'<polygon points="{x},{160} {x + 50},{160 - hh:.0f} {x + 100},{160}" fill="{c}" fill-opacity=".35" stroke="{c}" stroke-width="2"/>' + txt(x + 50, 180, n, c, 13, 'middle', True) + txt(x + 50, 152 - hh, f'≈{h} m', MU, 12)
    b += txt(205, 205, 'Revolcadores is the highest.', FG, 14, 'middle', True)
    f2 = svg(420, 215, b, 'Mountains of the Region')
    return [('-er, -est or more, most?', f1, 'Palabras cortas: -er / -est. Largas: more / the most.'),
            ('The highest mountain', f2, 'Sierra Espuña is higher than Monte Arabí.')]


T = dict(
    n=11, id='comparing', titulo='Comparing things', bloque='The world around us', saberes=['A4', 'A3', 'C1'],
    objetivo='Comparar personas, animales y lugares con comparativos (-er than, more… than) y superlativos (the -est, the most…).',
    flash=[
        'Comparativo: taller than, more expensive than.',
        'Superlativo: the tallest, the most expensive.',
        'big → bigger (dobla la g).',
        'happy → happier (y → i).',
        'good → better → the best · bad → worse → the worst.',
    ],
    cero=[
        'Than = que (en las comparaciones).',
        'The Thames is longer than the Segura.',
        'London is the biggest city in the United Kingdom.',
    ],
    fondo=[
        ('Comparatives', r'''<p>Adjetivos cortos: <b>-er + than</b>: <i>A cheetah is faster than a horse.</i></p>
<p>Adjetivos largos: <b>more + adjetivo + than</b>: <i>Maths is more difficult than Art (for me!).</i></p>
<p>Ortografía: <i>big → bigger, hot → hotter</i> (doblan); <i>easy → easier</i> (y → i); <i>nice → nicer</i> (solo -r).</p>'''),
        ('Superlatives', r'''<p>Cortos: <b>the + -est</b>: <i>Revolcadores is the highest mountain in the Region of Murcia.</i></p>
<p>Largos: <b>the most + adjetivo</b>: <i>This is the most beautiful beach.</i></p>
<div class="box trap"><b>Cuidado</b> *more taller o *the most tallest: no se mezclan las dos formas.</div>'''),
        ('Comparing countries', r'''<p>El inglés se habla en muchos países: el Reino Unido, Irlanda, Estados Unidos, Canadá, Australia, Nueva Zelanda, India o Sudáfrica. <i>Australia is bigger than Spain. The UK is smaller than Spain.</i></p>'''),
    ],
    reel='i5p-t11-compare', sim=('compare', 'Compare!', 'Elige un adjetivo y dos lugares para formar el comparativo y el superlativo.'),
    ejemplos=[
        dict(t='Comparativo', enun='Compare: an elephant / a mouse (big).',
             sol='<p>big → bigger + than.</p><p class="sol-ok">An elephant is bigger than a mouse.</p>'),
        dict(t='Superlativo', enun='Complete: «It’s ___ day of the year» (hot).',
             sol='<p>the + hottest (dobla la t).</p><p class="sol-ok">the hottest.</p>'),
        dict(t='Largo', enun='Compare: this book / that book (interesting).',
             sol='<p>more + adjetivo + than.</p><p class="sol-ok">This book is more interesting than that book.</p>'),
    ],
    test=[
        dict(q='A car is ___ than a bike.', o=[
            ('faster', True, 'fast → faster.'),
            ('more fast', False, 'Es corto: -er.'),
            ('fastest', False, 'Eso es superlativo.'),
            ('fast', False, 'Falta -er.')]),
        dict(q='She is ___ student in the class.', o=[
            ('the best', True, 'good → the best.'),
            ('the goodest', False, 'Es irregular.'),
            ('better', False, 'Falta the y es comparativo.'),
            ('the most good', False, 'No.')]),
        dict(q='happy → ___', o=[
            ('happier', True, 'y → i + er.'),
            ('happyer', False, 'Cambia la y por i.'),
            ('more happy', False, 'Es corto: -er.'),
            ('happiest', False, 'Es superlativo.')]),
        dict(q='Which sentence is correct?', o=[
            ('Murcia is bigger than Lorca.', True, 'Comparativo + than.'),
            ('Murcia is more big than Lorca.', False, 'Big es corto.'),
            ('Murcia is biger that Lorca.', False, 'Dos errores: bigger y than.'),
            ('Murcia is the bigger than Lorca.', False, 'Sobra the.')]),
    ],
    trucos=['Cuenta las sílabas: una o dos (con -y) → -er; más → more.', 'Good, better, best: apréndelos como una canción.'],
    errores=['*more bigger.', 'Escribir «that» en vez de «than».', '*gooder.'],
    videos=[('j-ihO5w2Jik', 'Comparativos y superlativos en inglés', 'Mr. Javier English Academy')],
    mas=r'''<p>Compara tres ciudades de la Región (tamaño, playas, monumentos) y presenta tus frases. En ESO usarás as… as para decir que dos cosas son iguales.</p>''',
)
