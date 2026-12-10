from svgs import *
from ._fig import tabla


def figs():
    rows = [('mum', 'mamá', AC), ('dad', 'papá', C3), ('brother', 'hermano', C4), ('sister', 'hermana', C6)]
    f1 = tabla([(a, b, c) for a, b, c in rows], w=360, x2=100, size=16, label='Family')
    rows2 = [('grandma', 'abuela', AC), ('grandpa', 'abuelo', C3), ('baby', 'bebé', C4), ('This is my…', 'este es mi…', C6)]
    f2 = tabla([(a, b, c) for a, b, c in rows2], w=360, x2=135, size=16, label='More family')
    return [('Family', f1, 'Hay familias de muchas formas, y todas son familias.'),
            ('More family', f2, 'Grandma y grandpa: los abuelos.')]


T = dict(
    n=5, id='family', titulo='My family', bloque='Me', saberes=['A5', 'A3', 'A4'],
    objetivo='Nombrar a los miembros de la familia en inglés y presentarlos con «This is my…».',
    flash=[
        'mum, dad',
        'brother, sister',
        'grandma, grandpa',
        'baby',
        'This is my mum.',
    ],
    cero=[
        'Muchas familias de Cartagena se reúnen los domingos.',
        'Puedes tener primos: cousins.',
        'I love my family = quiero a mi familia.',
    ],
    fondo=[
        ('Family words', '<p><i>mum</i> (mamá), <i>dad</i> (papá), <i>brother</i> (hermano), <i>sister</i> (hermana), <i>grandma</i> (abuela), <i>grandpa</i> (abuelo), <i>baby</i> (bebé), <i>cousin</i> (primo o prima).</p>'),
        ('This is my…', '<p>Para presentar a alguien: <i>This is my dad.</i> (Este es mi papá). <i>This is my sister. Her name is Sara.</i></p>'),
        ('All families', '<p>Hay familias grandes y pequeñas, con abuelos, con un papá o una mamá, con dos… ¡Todas son familias! En inglés: <i>I love my family.</i></p>\n<div class="box tip"><b>Proyecto</b> Dibuja tu familia y escribe debajo «This is my…».</div>'),
    ],
    reel='i1p-t5-family', sim=('family', 'Who is it?', 'Mira el dibujo, escucha y elige quién es.'),
    ejemplos=[
        dict(t='Present', enun='Presenta a tu abuela.',
             sol='<p>This is my…</p><p class="sol-ok">This is my grandma.</p>'),
        dict(t='Word', enun='¿Cómo se dice «hermano»?',
             sol='<p>Family words.</p><p class="sol-ok">brother</p>'),
        dict(t='Name', enun='Di: «Esta es mi hermana. Se llama Ana.»',
             sol='<p>Her name is…</p><p class="sol-ok">This is my sister. Her name is Ana.</p>'),
    ],
    test=[
        dict(q='«Dad» es…', o=[
            ('papá', True, 'Padre.'),
            ('mamá', False, 'Es mum.'),
            ('abuelo', False, 'Es grandpa.'),
            ('bebé', False, 'Es baby.')]),
        dict(q='Abuela es…', o=[
            ('grandma', True, 'Grand + ma.'),
            ('grandpa', False, 'Abuelo.'),
            ('sister', False, 'Hermana.'),
            ('mum', False, 'Mamá.')]),
        dict(q='«This is my brother» significa…', o=[
            ('Este es mi hermano.', True, 'Presentar.'),
            ('Esta es mi hermana.', False, 'Es sister.'),
            ('Mi hermano es alto.', False, 'No.'),
            ('Tengo un hermano.', False, 'No.')]),
        dict(q='«Baby» es…', o=[
            ('bebé', True, 'Muy pequeño.'),
            ('abuelo', False, 'No.'),
            ('primo', False, 'Es cousin.'),
            ('papá', False, 'No.')]),
    ],
    trucos=['This is my + persona.', 'Grandma y grandpa.'],
    errores=['Confundir brother y sister.', 'Decir «This is my mother» con «mum» y «mother» mezclados: ¡ambas valen!', 'Olvidar «my».'],
    videos=[('2TM6I4G0Hkg', 'This is my family: family members song', 'Maria Muttoni Edu')],
    mas='<p>Haz un árbol de familia con fotos o dibujos y los nombres en inglés.</p>',
)
