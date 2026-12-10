from svgs import *
from ._fig import tabla


def figs():
    rows = [('1 one', '2 two · 3 three', AC), ('4 four', '5 five · 6 six', C3), ('7 seven', '8 eight · 9 nine', C4), ('10 ten', '11 eleven · 12 twelve', C6)]
    f1 = tabla([(a, b, c) for a, b, c in rows], w=360, x2=100, size=16, label='Numbers 1–12')
    rows2 = [('13 thirteen', '14 fourteen · 15 fifteen', AC), ('16 sixteen', '17 seventeen · 18 eighteen', C3), ('19 nineteen', '20 twenty', C4)]
    f2 = tabla([(a, b, c) for a, b, c in rows2], w=399, x2=135, size=16, label='Numbers 13–20')
    return [('Numbers 1–12', f1, 'Cuenta con los dedos en inglés.'),
            ('Numbers 13–20', f2, 'Del 13 al 19 terminan en -teen.')]


T = dict(
    n=2, id='numbers', titulo='Numbers 1 to 20', bloque='Numbers', saberes=['A5', 'A6', 'B2'],
    objetivo='Contar del 1 al 20 en inglés, reconocer los números al oírlos y decir cuántas cosas hay.',
    flash=[
        'one, two, three, four, five',
        'six, seven, eight, nine, ten',
        'eleven, twelve',
        '13–19: -teen',
        'twenty = 20',
    ],
    cero=[
        'Cuenta los escalones de tu casa en inglés.',
        'How many? = ¿cuántos?',
        'Los números aparecen en muchas canciones.',
    ],
    fondo=[
        ('1 to 10', '<p><i>one, two, three, four, five, six, seven, eight, nine, ten</i>. Cuenta con los dedos mientras los dices.</p>'),
        ('11 to 20', '<p><i>eleven, twelve</i> y luego los que acaban en <b>-teen</b>: <i>thirteen, fourteen, fifteen, sixteen, seventeen, eighteen, nineteen</i>. Y <i>twenty</i> es 20.</p>'),
        ('How many?', '<p>Para preguntar cuántos: <i>How many cats?</i> — <i>Three cats.</i> Si hay más de uno, añadimos <b>-s</b>: one cat, two cat<b>s</b>.</p>\n<div class="box tip"><b>Juego</b> Lanza un dado y di el número en inglés.</div>'),
    ],
    reel='i1p-t2-numbers', sim=('numeros', 'Listen and click', 'Escucha el número en inglés y pulsa el correcto.'),
    ejemplos=[
        dict(t='Count', enun='¿Cómo se dice 8?',
             sol='<p>Cuenta: …six, seven…</p><p class="sol-ok">eight</p>'),
        dict(t='How many?', enun='How many legs has a dog got?',
             sol='<p>Cuenta las patas.</p><p class="sol-ok">Four.</p>'),
        dict(t='-teen', enun='¿Qué número es fifteen?',
             sol='<p>-teen: del 13 al 19.</p><p class="sol-ok">15</p>'),
    ],
    test=[
        dict(q='«Three» es…', o=[
            ('3', True, 'one, two, three.'),
            ('2', False, 'Es two.'),
            ('13', False, 'Es thirteen.'),
            ('30', False, 'No.')]),
        dict(q='10 en inglés es…', o=[
            ('ten', True, '10.'),
            ('two', False, 'Es 2.'),
            ('twelve', False, 'Es 12.'),
            ('twenty', False, 'Es 20.')]),
        dict(q='«Twenty» es…', o=[
            ('20', True, '20.'),
            ('12', False, 'Es twelve.'),
            ('2', False, 'Es two.'),
            ('22', False, 'No.')]),
        dict(q='Two cat___', o=[
            ('-s', True, 'Plural.'),
            ('nada', False, 'Falta la -s.'),
            ('-es', False, 'No.'),
            ('-en', False, 'No.')]),
    ],
    trucos=['-teen del 13 al 19.', 'Más de uno: -s.'],
    errores=['Confundir thirteen (13) y thirty (30).', 'Decir «two cat».', 'Pronunciar «three» como «tri» sin la lengua entre los dientes.'],
    videos=[('Qm3ihZO5p8Q', "Let's count 1-20: number song", 'Fun Kids English')],
    mas='<p>Cuenta en inglés las cosas que ves en el camino al cole: coches, árboles, perros…</p>',
)
