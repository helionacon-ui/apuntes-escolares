from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('Doble', '× 2 · el doble de 4 es 8', AC), ('Mitad', 'repartir entre 2 · la mitad de 8 es 4', C4), ('Repartir', 'dar a todos lo mismo', C6)]
    f1 = tabla(rows, w=420, x2=100, size=16, label='Doble, mitad y repartir')
    f2 = flujo([('12', ['caramelos'], AC), ('entre 3', ['niños'], C3), ('4 cada uno', ['y no sobra'], C6)], label='Un reparto', bw=120, gap=30, h=64, size=15)
    return [('Palabras importantes', f1, 'El doble y la mitad son contrarios.'),
            ('Repartir a partes iguales', f2, 'A veces sobra algo: eso es el resto.')]


T = dict(
    n=6, id='repartir', titulo='Doble, mitad y repartir', bloque='Números', saberes=['A3', 'F2'],
    objetivo='Calcular el doble y la mitad de números sencillos y repartir cantidades en partes iguales, viendo si sobra algo.',
    flash=[
        'Doble: multiplicar por 2.',
        'Mitad: repartir entre 2.',
        'Repartir: dar a todos lo mismo.',
        'Lo que sobra es el resto.',
        'Se reparte de uno en uno hasta que no se pueda.',
    ],
    cero=[
        'Si tienes 5 € y tu hermana el doble, ella tiene 10 €.',
        'Media pizza es la mitad.',
        'Repartir 10 cartas entre 2 jugadores: 5 para cada uno.',
    ],
    fondo=[
        ('Doble y mitad', '<p>El <b>doble</b> de un número es ese número sumado dos veces: el doble de 6 es 6 + 6 = 12. La <b>mitad</b> es repartir entre 2: la mitad de 12 es 6.</p>'),
        ('Repartir', '<p><b>Repartir</b> es dar a cada uno la <b>misma cantidad</b>. Para repartir 12 caramelos entre 3 niños, damos uno a cada uno, una y otra vez, hasta que no queden. A cada niño le tocan 4.</p>'),
        ('Lo que sobra', '<p>A veces no se puede repartir todo: 7 caramelos entre 2 niños → 3 para cada uno y <b>sobra 1</b>. Lo que sobra es el <b>resto</b>.</p>\n<div class="box tip"><b>Juego</b> Reparte una baraja entre la familia y mira si sobran cartas.</div>'),
    ],
    reel='m2p-t6-repartir', sim=('reparto', 'Reparte caramelos', 'Elige cuántos caramelos y cuántos niños. Mira cuántos le tocan a cada uno y cuántos sobran.'),
    ejemplos=[
        dict(t='Doble', enun='¿Cuál es el doble de 15?',
             sol='<p>15 + 15.</p><p class="sol-ok">30</p>'),
        dict(t='Mitad', enun='¿Cuál es la mitad de 20?',
             sol='<p>Repartir entre 2.</p><p class="sol-ok">10</p>'),
        dict(t='Repartir', enun='Reparte 9 galletas entre 4 amigos.',
             sol='<p>Uno a uno: 2 para cada uno son 8.</p><p class="sol-ok">2 galletas cada uno y sobra 1.</p>'),
    ],
    test=[
        dict(q='El doble de 7 es…', o=[
            ('14', True, '7 + 7.'),
            ('9', False, 'Eso es 7 + 2.'),
            ('3', False, 'No.'),
            ('17', False, 'No.')]),
        dict(q='La mitad de 10 es…', o=[
            ('5', True, '10 entre 2.'),
            ('20', False, 'Es el doble.'),
            ('8', False, 'No.'),
            ('2', False, 'No.')]),
        dict(q='Repartir 15 entre 3 da…', o=[
            ('5 a cada uno', True, '3 × 5 = 15.'),
            ('3 a cada uno', False, 'Sobrarían 6.'),
            ('12 a cada uno', False, 'No.'),
            ('18', False, 'No.')]),
        dict(q='Si repartes 7 entre 2, sobra…', o=[
            ('1', True, '3 + 3 = 6 y queda 1.'),
            ('0', False, 'No.'),
            ('2', False, 'Aún se podría repartir.'),
            ('3', False, 'No.')]),
    ],
    trucos=['Doble = × 2. Mitad = entre 2.', 'Reparte de uno en uno.'],
    errores=['Confundir doble y mitad.', 'Dar más a uno que a otro.', 'Olvidar decir lo que sobra.'],
    videos=[('8QL-Rws-VXM', 'Aprender a dividir: problemas de la división', 'Smile and Learn - Español')],
    mas='<p>Al merendar en familia, repartid la fruta a partes iguales y comprobad si sobra algo.</p>',
)
