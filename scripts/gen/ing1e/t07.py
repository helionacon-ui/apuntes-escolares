from svgs import *
from ._fig import tabla


def figs():
    rows = [('Corto (1 sílaba)', 'old → older → the oldest', AC), ('-e', 'nice → nicer → the nicest', C2), ('CVC', 'big → bigger → the biggest', C3),
            ('-y', 'happy → happier → the happiest', C4), ('Largo', 'expensive → more expensive → the most expensive', C5), ('Irregular', 'good → better → the best; bad → worse → the worst', C6)]
    f1 = tabla(rows, x2=135, size=12.5, label='Comparatives and superlatives')
    rows2 = [('Superioridad', 'Murcia is bigger than Lorca.', AC), ('Igualdad', 'My bike is as fast as yours.', C2), ('Inferioridad', 'The bus isn’t as fast as the train.', C4),
             ('Superlativo', 'It’s the tallest building in the city.', C5)]
    f2 = tabla(rows2, x2=120, size=12.5, label='Comparing')
    return [('Formar', f1, 'Than va con el comparativo; the e in/of con el superlativo.'),
            ('Comparar', f2, 'As … as: igual. Not as … as: menos.')]


T = dict(
    n=7, id='comparatives', titulo='Comparatives and superlatives', bloque='Grammar', saberes=['A4', 'A3'],
    objetivo='Formar comparativos y superlativos regulares e irregulares, comparar personas, lugares y cosas con than, as … as y the … in, y describir con adjetivos variados.',
    flash=[
        'Cortos: -er / the -est. Largos: more / the most.',
        'Irregulares: good-better-best, bad-worse-worst, far-further-furthest.',
        'Comparativo + than.',
        'Igualdad: as + adjetivo + as.',
        'Superlativo: the … in (lugares) / of (grupos).',
    ],
    cero=[
        'Comparar es muy útil: ciudades, equipos, comidas…',
        'Los adjetivos en inglés no cambian con el plural: big houses.',
        'El adjetivo va delante del nombre: a big house.',
    ],
    fondo=[
        ('Formación', r'''<p>Adjetivos de <b>una sílaba</b>: + <b>-er</b> / <b>the -est</b> (<i>tall, taller, the tallest</i>). Si terminan en <b>-e</b>, solo -r/-st (<i>nicer</i>); si son <b>CVC</b>, doblan la consonante (<i>hotter</i>). De dos sílabas en <b>-y</b>: <i>-ier / -iest</i> (<i>funnier</i>). <b>Largos</b>: <i>more / the most</i> (<i>more interesting</i>). Irregulares: <i>good, better, the best; bad, worse, the worst; far, further, the furthest</i>.</p>'''),
        ('Comparar', r'''<p>Superioridad: <i>Cartagena is older than Murcia.</i> Igualdad: <i>Lorca is as beautiful as Caravaca.</i> Inferioridad: <i>My phone isn’t as new as yours.</i> Superlativo: <i>The Mar Menor is the biggest saltwater lagoon in Spain. She is the funniest of my friends.</i></p>'''),
        ('Describir con adjetivos', r'''<p>Para describir personas: <i>tall, short, slim, friendly, shy, funny, clever, kind</i>. Lugares: <i>busy, quiet, crowded, modern, old, beautiful, noisy</i>. Comida: <i>delicious, spicy, sweet, salty</i>. Intensifica con <i>much / a lot</i>: <i>much bigger</i>.</p>
<div class="box trap"><b>Cuidado</b> No mezcles las dos formas: *more bigger es incorrecto.</div>'''),
    ],
    reel='i1e-t7-compare', sim=('compare', 'Compare the Region', 'Elige un adjetivo y un grado: verás la forma correcta y un ejemplo con lugares de la Región.'),
    ejemplos=[
        dict(t='Formar', enun='Write the comparative and superlative: hot, easy, dangerous, good.',
             sol='<p>Aplica las reglas.</p><p class="sol-ok">hotter/the hottest; easier/the easiest; more dangerous/the most dangerous; better/the best.</p>'),
        dict(t='Comparar', enun='Compare: a train (300 km/h) and a car (120 km/h). Use «fast».',
             sol='<p>Superioridad o inferioridad.</p><p class="sol-ok">The train is faster than the car. The car isn’t as fast as the train.</p>'),
        dict(t='Superlativo', enun='Complete: «August is ___ (hot) month of the year in Murcia.»',
             sol='<p>the + -est (doble t).</p><p class="sol-ok">the hottest.</p>'),
    ],
    test=[
        dict(q='My brother is ___ than me.', o=[
            ('taller', True, 'Corto: -er.'),
            ('more tall', False, 'Corto: -er.'),
            ('tallest', False, 'Superlativo.'),
            ('as tall', False, 'Falta as.')]),
        dict(q='This is the ___ film I’ve ever seen.', o=[
            ('worst', True, 'Superlativo de bad.'),
            ('baddest', False, 'Irregular.'),
            ('worse', False, 'Comparativo.'),
            ('most bad', False, 'No.')]),
        dict(q='Maths is ___ interesting ___ History for me.', o=[
            ('as … as', True, 'Igualdad.'),
            ('more … as', False, 'No.'),
            ('as … than', False, 'No.'),
            ('so … that', False, 'No.')]),
        dict(q='Comparative of «happy»:', o=[
            ('happier', True, '-y → -ier.'),
            ('more happy', False, 'Se prefiere -ier.'),
            ('happyer', False, 'No.'),
            ('happiest', False, 'Superlativo.')]),
    ],
    trucos=['Corto: -er/-est; largo: more/most.', 'Than = que; as … as = tan … como.', 'Good-better-best, bad-worse-worst.'],
    errores=['*more bigger.', '*She is taller that me.', '*the most good.'],
    videos=[('j-ihO5w2Jik', 'Comparativos y superlativos en inglés', 'Mr. Javier English Academy')],
    mas=r'''<p>Compara tres playas o pueblos de la Región que conozcas en un texto de 60 palabras usando al menos cuatro comparativos y dos superlativos.</p>''',
)
