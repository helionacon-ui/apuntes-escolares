from svgs import *
from ._fig import tabla


def figs():
    b = ''
    for i, d in enumerate((2, 4, 8)):
        y = 10 + i * 46
        w = 360 / d
        for k in range(d):
            lleno = k < d // 2
            b += f'<rect x="{20 + k * w:.1f}" y="{y}" width="{w:.1f}" height="34" fill="{AC if lleno else "none"}" fill-opacity=".35" stroke="{FG}" stroke-width="1.3"/>'
        b += txt(400, y + 23, f'{d // 2}/{d}', AC, 16, 'start', True)
    f1 = svg(450, 150, b, 'Fracciones equivalentes')
    rows = [('Igual denominador', '2/7 + 3/7 = 5/7', AC), ('Distinto', '1/2 + 1/4 = 2/4 + 1/4 = 3/4', C2), ('De una cantidad', '3/4 de 20 = 20 : 4 × 3 = 15', C3),
            ('A decimal', '3/4 = 3 : 4 = 0,75', C4), ('Comparar', '2/3 y 3/5 → 10/15 y 9/15', C5)]
    f2 = tabla(rows, x2=150, size=13.5, label='Operar con fracciones')
    return [('La misma cantidad, distinto nombre', f1, '1/2, 2/4 y 4/8 ocupan lo mismo: son fracciones equivalentes.'),
            ('Las cuentas con fracciones', f2, 'Para sumar o comparar, las fracciones tienen que tener el mismo denominador.')]


T = dict(
    n=4, id='fracciones', titulo='Las fracciones', bloque='Números', saberes=['A4'],
    objetivo='Entender qué representa una fracción, encontrar fracciones equivalentes, compararlas, sumarlas y restarlas, calcular la fracción de una cantidad y pasar de fracción a decimal.',
    flash=[
        'Numerador: partes que tomo. Denominador: partes iguales en que divido.',
        'Equivalentes: multiplica o divide arriba y abajo por el mismo número.',
        'Sumar con igual denominador: se suman los numeradores.',
        'Fracción de una cantidad: divide entre el denominador y multiplica por el numerador.',
        'Fracción a decimal: divide el numerador entre el denominador.',
    ],
    cero=[
        'Si una pizza se corta en 8 trozos y te comes 3, te has comido 3/8.',
        'Media hora es 1/2 de hora: 30 minutos.',
        'Un cuarto de kilo de queso son 250 gramos.',
    ],
    fondo=[
        ('Qué es una fracción', r'''<p>Una fracción tiene dos números. El de abajo, el <b>denominador</b>, dice en cuántas partes iguales se divide la unidad. El de arriba, el <b>numerador</b>, dice cuántas partes se toman.</p>
<p>Si el numerador es menor que el denominador, la fracción es <b>menor que 1</b> (3/5). Si es igual, vale 1 (5/5). Si es mayor, es <b>mayor que 1</b> (7/5 = 1 entero y 2/5).</p>'''),
        ('Fracciones equivalentes', r'''<p>Dos fracciones son <b>equivalentes</b> si representan la misma cantidad. Se obtienen multiplicando o dividiendo numerador y denominador por el mismo número:</p>
<p>2/3 = 4/6 = 6/9 (multiplicando por 2 y por 3).</p>
<p><b>Simplificar</b> es dividir arriba y abajo: 12/16 = 3/4 (dividiendo entre 4).</p>
<div class="box key"><b>Idea clave</b> Para comprobar si son equivalentes, multiplica en cruz: 2 × 6 = 3 × 4, así que 2/3 = 4/6.</div>'''),
        ('Comparar, sumar y restar', r'''<ul><li>Con el <b>mismo denominador</b>, es mayor la de mayor numerador, y se suman o restan los numeradores: 5/9 − 2/9 = 3/9.</li>
<li>Con <b>distinto denominador</b>, primero busca fracciones equivalentes con el mismo denominador: 1/3 + 1/2 = 2/6 + 3/6 = 5/6.</li></ul>
<div class="box trap"><b>Cuidado</b> Los denominadores no se suman: 1/2 + 1/2 = 2/2 = 1, no 2/4.</div>'''),
        ('Fracción de una cantidad y decimales', r'''<p>Para calcular 2/5 de 30 €: 30 : 5 = 6, y 6 × 2 = <b>12 €</b>.</p>
<p>Toda fracción es una división: 1/4 = 1 : 4 = 0,25 y 1/2 = 0,5.</p>'''),
    ],
    reel='m6p-t4-fracciones', sim=('compara', 'Compara dos fracciones', 'Mueve los deslizadores y mira qué fracción es mayor, en barras y con el mismo denominador.'),
    ejemplos=[
        dict(t='De una cantidad', enun='En una clase de 24 alumnos, 3/8 van al colegio andando. ¿Cuántos son?',
             sol='<p>24 : 8 = 3; 3 × 3 = 9.</p><p class="sol-ok">9 alumnos.</p>'),
        dict(t='Sumar', enun='Ana come 1/4 de un bizcocho y Luis 2/8. ¿Qué parte se han comido?',
             sol='<p>1/4 = 2/8; 2/8 + 2/8 = 4/8.</p><p class="sol-ok">4/8 = 1/2: la mitad.</p>'),
        dict(t='Comparar', enun='¿Qué es más: 3/4 o 5/8 de una botella?',
             sol='<p>3/4 = 6/8, y 6/8 es mayor que 5/8.</p><p class="sol-ok">3/4 de botella.</p>'),
    ],
    test=[
        dict(q='¿Qué fracción es equivalente a 2/5?', o=[
            ('6/15', True, 'Multiplicando por 3.'),
            ('4/7', False, 'Sumar 2 arriba y abajo no vale.'),
            ('5/2', False, 'Esa es la inversa.'),
            ('2/10', False, 'Solo has cambiado el denominador.')]),
        dict(q='3/4 de 40 es…', o=[
            ('30', True, '40 : 4 × 3.'),
            ('10', False, 'Eso es 1/4.'),
            ('12', False, 'No.'),
            ('160', False, 'No.')]),
        dict(q='1/2 + 1/4 es igual a…', o=[
            ('3/4', True, '2/4 + 1/4.'),
            ('2/6', False, 'No se suman los denominadores.'),
            ('2/4', False, 'Falta un cuarto.'),
            ('1/8', False, 'No.')]),
        dict(q='La fracción 1/5 en decimal es…', o=[
            ('0,2', True, '1 : 5.'),
            ('0,5', False, 'Eso es 1/2.'),
            ('1,5', False, 'No.'),
            ('0,15', False, 'No.')]),
    ],
    trucos=['Dibuja barras o pizzas: se ve enseguida qué fracción es mayor.', 'Antes de sumar, mira los denominadores.'],
    errores=['Sumar numeradores y denominadores.', 'Pensar que 1/8 es mayor que 1/4 porque 8 es mayor.', 'Dividir entre el numerador al calcular la fracción de una cantidad.'],
    videos=[('Y-gx7CReA4E', 'Las fracciones para niños', 'Smile and Learn - Español')],
    mas=r'''<p>En la cocina, las recetas usan fracciones: medio litro, un cuarto de kilo, tres cuartos de taza. En 1.º de ESO multiplicarás y dividirás fracciones.</p>''',
)
