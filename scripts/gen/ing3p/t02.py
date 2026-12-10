from svgs import *
from ._fig import tabla


def figs():
    rows = [('13 · 30', 'thirteen · thirty', AC), ('14 · 40', 'fourteen · forty', C2), ('15 · 50', 'fifteen · fifty', C3), ('21', 'twenty-one', C4), ('100', 'one hundred', C5)]
    f1 = tabla(rows, x2=110, size=15, label='Numbers')
    rows2 = [('red', 'rojo', '#dc2626'), ('blue', 'azul', '#2563eb'), ('green', 'verde', '#16a34a'), ('yellow', 'amarillo', '#ca8a04'), ('purple', 'morado', '#7c3aed'), ('pink', 'rosa', '#db2777')]
    f2 = tabla(rows2, x2=110, size=15, label='Colours')
    return [('Count to 100', f1, '-teen suena largo y fuerte al final; -ty, al principio.'),
            ('Colours', f2, 'También: black, white, brown, orange, grey.')]


T = dict(
    n=2, id='numbers-colours', titulo='Numbers, colours and the alphabet', bloque='Me and my world', saberes=['A5', 'A6', 'B2'],
    objetivo='Contar hasta 100, decir los colores, deletrear con el alfabeto inglés y preguntar cuántos hay.',
    flash=[
        '1–12: one, two, three… eleven, twelve.',
        '13–19 en -teen · 20, 30… en -ty.',
        '21 = twenty-one (con guion).',
        'How many…? · How do you spell it?',
        'El color va delante: a red car.',
    ],
    cero=[
        'Thirteen (13) y thirty (30) suenan parecido: escucha el final.',
        'En inglés el color va antes del nombre: a blue sea.',
        'Para deletrear tu nombre necesitas el alfabeto.',
    ],
    fondo=[
        ('Numbers', r'''<p>Del 13 al 19 terminan en <b>-teen</b> (thirteen, fourteen…). Las decenas terminan en <b>-ty</b> (twenty, thirty, forty…). Los números compuestos llevan guion: <i>forty-five</i> (45). <i>One hundred</i> = 100.</p>'''),
        ('Colours', r'''<p><i>red, blue, green, yellow, orange, purple, pink, brown, black, white, grey</i>. El adjetivo de color va <b>delante</b> del nombre y no cambia en plural: <i>two red cars</i>.</p>'''),
        ('The alphabet', r'''<p>Para deletrear: <i>How do you spell your name? — M-A-R-I-O.</i> Ojo con las vocales: A (ei), E (i), I (ai).</p>
<div class="box tip"><b>Idea</b> Canta el alfabeto con una canción: así se recuerda mejor.</div>'''),
    ],
    reel='i3p-t2-numbers', sim=('numeros', 'Listen and write', 'Pulsa para escuchar un número en inglés y escríbelo con cifras.'),
    ejemplos=[
        dict(t='Numbers', enun='Write in words: 16, 60, 34.',
             sol='<p>-teen / -ty.</p><p class="sol-ok">sixteen, sixty, thirty-four</p>'),
        dict(t='Colours', enun='Translate: «un gato negro».',
             sol='<p>Color delante.</p><p class="sol-ok">a black cat</p>'),
        dict(t='How many?', enun='Answer: How many legs has a spider got?',
             sol='<p>Cuenta.</p><p class="sol-ok">It’s got eight legs.</p>'),
    ],
    test=[
        dict(q='40 is…', o=[
            ('forty', True, 'Decena: -ty.'),
            ('fourteen', False, 'Eso es 14.'),
            ('four', False, 'Eso es 4.'),
            ('fourty', False, 'Se escribe sin u.')]),
        dict(q='«Una flor amarilla» is…', o=[
            ('a yellow flower', True, 'El color va delante.'),
            ('a flower yellow', False, 'Orden incorrecto.'),
            ('a yellows flower', False, 'Sin -s.'),
            ('yellow a flower', False, 'No.')]),
        dict(q='25 is…', o=[
            ('twenty-five', True, 'Con guion.'),
            ('twelve-five', False, 'No.'),
            ('two-five', False, 'No.'),
            ('fifty-two', False, 'Es 52.')]),
        dict(q='To ask for a number of things, we say…', o=[
            ('How many…?', True, 'Cuántos.'),
            ('How old…?', False, 'Es la edad.'),
            ('What colour…?', False, 'Es el color.'),
            ('Where…?', False, 'Es el lugar.')]),
    ],
    trucos=['-teen largo al final, -ty fuerte al principio.', 'El color, siempre delante.'],
    errores=['Escribir *fourty.', 'Decir *a car red.', 'Poner -s al color: *reds cars.'],
    videos=[('Ra5Xxrlb-kw', "Let's learn colors by singing", 'Smile and Learn - English')],
    mas=r'''<p>Juega en casa a «I spy with my little eye something… red!» buscando cosas de colores.</p>''',
)
