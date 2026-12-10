from svgs import *
from ._fig import tabla


def figs():
    rows = [('1 sílaba', 'cheap → cheaper → the cheapest', AC), ('Acaba en -y', 'easy → easier → the easiest', C2), ('2+ sílabas', 'modern → more modern → the most modern', C3),
            ('Irregulares', 'good → better → best; bad → worse → worst; far → further', C4), ('Igualdad', 'as tall as / not as tall as', C5)]
    f1 = tabla(rows, x2=120, size=12.5, label='Comparativos y superlativos')
    rows2 = [('Contables', 'many, a few, few: many tourists', AC), ('Incontables', 'much, a little, little: much water', C2), ('Ambos', 'a lot of, some, any, enough', C3),
             ('too / enough', 'too hot / not warm enough', C4)]
    f2 = tabla(rows2, x2=125, size=12.5, label='Cuantificadores')
    return [('Comparar', f1, 'Las palabras cortas añaden -er/-est; las largas usan more/most.'),
            ('Cantidades', f2, 'La elección depende de si el sustantivo se puede contar.')]


T = dict(
    n=5, id='compare', titulo='Comparatives, superlatives and quantifiers', bloque='Grammar', saberes=['A4', 'A5'],
    objetivo='Comparar personas, lugares y cosas con comparativos, superlativos y estructuras de igualdad, y expresar cantidad con cuantificadores, too y enough.',
    flash=[
        'Cortos: -er / the -est. Largos: more / the most. than tras el comparativo.',
        'Irregulares: good-better-best, bad-worse-worst, far-further-furthest.',
        'as … as (igual), not as … as (menos).',
        'many (contables), much (incontables), a lot of (ambos).',
        'too + adjetivo (demasiado); adjetivo + enough (suficiente).',
    ],
    cero=[
        'Para comparar dos cosas, comparativo; para destacar una entre muchas, superlativo.',
        'La regla depende de la longitud del adjetivo.',
        'Y para cantidades, hay que saber si el sustantivo es contable.',
    ],
    fondo=[
        ('Comparativos y superlativos', r'''<p><i>Cartagena is <b>older than</b> Murcia</i> (fundada como Qart Hadasht hacia el 227 a. C.). <i>The Mar Menor is <b>the largest</b> saltwater lagoon in Europe</i>. Ortografía: <i>big → bigger, hot → hottest, happy → happier</i>. Para matizar: <i>much / a bit / far + comparativo</i>: <i>It’s much hotter in August</i>.</p>'''),
        ('Igualdad y progresión', r'''<p><i>My bike is <b>as fast as</b> yours</i>. <i>This film isn’t <b>as good as</b> the book</i>. Progresión: <i>It’s getting <b>hotter and hotter</b></i>. Paralela: <i><b>The more</b> you practise, <b>the better</b> you get</i>.</p>'''),
        ('Cuantificadores', r'''<p>Contables (<i>people, apples</i>): <b>many, a few, few</b>. Incontables (<i>water, money, information, advice</i>): <b>much, a little, little</b>. <b>a lot of / lots of</b> con ambos. <b>some</b> en afirmativas y ofrecimientos, <b>any</b> en negativas y preguntas. <b>too</b>: <i>This coffee is too hot</i>. <b>enough</b>: <i>I’m not old enough to drive</i>; <i>We have enough time</i>.</p>
<div class="box trap"><b>Cuidado</b> «information», «advice», «furniture» y «homework» son incontables: no llevan -s.</div>'''),
    ],
    reel='i3-t5-compare', sim=('compare', 'Comparison builder', 'Elige un adjetivo y el grado: el simulador forma el comparativo o el superlativo y lo usa en una frase sobre la Región de Murcia.'),
    ejemplos=[
        dict(t='Comparativo', enun='Complete: «Summer in Murcia is ___ (hot) than in London.»',
             sol='<p>Adjetivo corto que dobla consonante.</p><p class="sol-ok">hotter.</p>'),
        dict(t='Superlativo', enun='Complete: «It was ___ (bad) day of my life.»',
             sol='<p>Irregular.</p><p class="sol-ok">the worst.</p>'),
        dict(t='Cuantificador', enun='Correct: «I need some informations and many advices.»',
             sol='<p>Ambos incontables.</p><p class="sol-ok">I need some information and a lot of advice.</p>'),
    ],
    test=[
        dict(q='This is ___ beach in the region.', o=[
            ('the most beautiful', True, 'Adjetivo largo.'),
            ('the beautifulest', False, 'Es largo: most.'),
            ('more beautiful', False, 'Es superlativo.'),
            ('most beautiful than', False, 'No.')]),
        dict(q='How ___ money have you got?', o=[
            ('much', True, 'money es incontable.'),
            ('many', False, 'Es para contables.'),
            ('few', False, 'No.'),
            ('a few', False, 'No.')]),
        dict(q='My brother is ___ than me.', o=[
            ('taller', True, 'Comparativo de un adjetivo corto.'),
            ('more tall', False, 'tall es corto.'),
            ('tallest', False, 'Es superlativo.'),
            ('as tall', False, 'Falta as… as.')]),
        dict(q='She isn’t ___ to watch that film.', o=[
            ('old enough', True, 'Adjetivo + enough.'),
            ('enough old', False, 'enough va detrás del adjetivo.'),
            ('too old', False, 'Cambia el sentido.'),
            ('as old', False, 'Falta el segundo as.')]),
    ],
    trucos=['Cuenta sílabas para elegir -er o more.', 'Si puedes poner un número delante, es contable.', 'than siempre después del comparativo.'],
    errores=['*more better.', '*the most big.', '*informations.'],
    videos=[('j-ihO5w2Jik', 'Comparativos y superlativos en inglés', 'Mr. Javier English Academy')],
    mas=r'''<p>Prepara una presentación «Top 5 places in the Region of Murcia» comparando lugares con comparativos y superlativos.</p>''',
)
