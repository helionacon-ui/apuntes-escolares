from svgs import *
from ._fig import tabla


def figs():
    rows = [('dog', 'perro', AC), ('cat', 'gato', C3), ('bird', 'pájaro', C4), ('fish', 'pez', C6)]
    f1 = tabla([(a, b, c) for a, b, c in rows], w=360, x2=100, size=16, label='Pets')
    rows2 = [('cow', 'vaca', AC), ('horse', 'caballo', C3), ('turtle', 'tortuga', C4), ('dolphin', 'delfín', C6)]
    f2 = tabla([(a, b, c) for a, b, c in rows2], w=360, x2=100, size=16, label='Farm and sea')
    return [('Pets', f1, 'Pet = mascota.'),
            ('Farm and sea', f2, 'En el mar de Cartagena a veces se ven delfines.')]


T = dict(
    n=7, id='animals', titulo='Animals', bloque='Nature', saberes=['A5', 'A3', 'C2'],
    objetivo='Nombrar animales de casa, de la granja y del mar en inglés y decir cómo son con un color o un tamaño.',
    flash=[
        'dog, cat, bird, fish',
        'cow, horse, sheep, duck',
        'turtle, dolphin',
        'It’s a big dog.',
        'I like cats.',
    ],
    cero=[
        'Una mascota es un pet.',
        'Big = grande. Small = pequeño.',
        'En el Mar Menor hay caballitos de mar: seahorses.',
    ],
    fondo=[
        ('Pets', '<p>Las mascotas (<i>pets</i>): <i>dog, cat, bird, fish, rabbit, hamster</i>.</p>'),
        ('Farm and sea', '<p>En la granja (<i>farm</i>): <i>cow, horse, sheep, pig, duck, hen</i>. En el mar (<i>sea</i>): <i>fish, dolphin, turtle, octopus, seahorse</i>.</p>'),
        ('Big and small', '<p>Para describir: <i>It’s a <b>big</b> horse.</i> <i>It’s a <b>small</b> fish.</i> <i>It’s a <b>brown</b> dog.</i> Recuerda: la palabra que describe va antes del animal.</p>\n<div class="box tip"><b>Juego</b> Imita un animal y tu familia lo adivina en inglés.</div>'),
    ],
    reel='i2p-t7-animals', sim=('animals', 'Animals', 'Mira el dibujo, escucha y elige el animal.'),
    ejemplos=[
        dict(t='Animal', enun='What’s this? 🐮',
             sol='<p>Es de la granja.</p><p class="sol-ok">It’s a cow.</p>'),
        dict(t='Describe', enun='Di «un perro pequeño».',
             sol='<p>Small antes.</p><p class="sol-ok">a small dog</p>'),
        dict(t='Pets', enun='Di dos mascotas en inglés.',
             sol='<p>Pets.</p><p class="sol-ok">dog, cat</p>'),
    ],
    test=[
        dict(q='«Cat» es…', o=[
            ('gato', True, 'Miau.'),
            ('perro', False, 'Es dog.'),
            ('pez', False, 'Es fish.'),
            ('vaca', False, 'Es cow.')]),
        dict(q='Caballo es…', o=[
            ('horse', True, 'Granja.'),
            ('house', False, 'Es casa.'),
            ('cow', False, 'Vaca.'),
            ('bird', False, 'Pájaro.')]),
        dict(q='«Dolphin» vive en…', o=[
            ('el mar', True, 'Delfín.'),
            ('la granja', False, 'No.'),
            ('la casa', False, 'No.'),
            ('el árbol', False, 'No.')]),
        dict(q='«A big dog» es…', o=[
            ('un perro grande', True, 'Big = grande.'),
            ('un perro pequeño', False, 'Es small.'),
            ('un perro marrón', False, 'Es brown.'),
            ('dos perros', False, 'No.')]),
    ],
    trucos=['Pets, farm, sea.', 'Big y small antes del animal.'],
    errores=['Confundir horse (caballo) y house (casa).', 'Decir «a dog big».', 'Decir «fishes» para varios peces: se dice fish.'],
    videos=[('AFhHgz6_888', 'Wild animals song: zoo animals', 'WordSong ESL')],
    mas='<p>Haz un álbum de animales con dibujos y su nombre en inglés.</p>',
)
