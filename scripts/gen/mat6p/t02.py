from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('1.º', ['paréntesis'], AC), ('2.º', ['potencias'], C2), ('3.º', ['× y ÷', 'de izquierda', 'a derecha'], C3), ('4.º', ['+ y −', 'de izquierda', 'a derecha'], C4)],
               label='Orden de las operaciones', bw=92, gap=22, h=84, size=15)
    f2 = tabla([('Cuadrados', '1, 4, 9, 16, 25, 36, 49, 64, 81, 100', AC), ('Cubos', '1, 8, 27, 64, 125, 216', C4), ('Potencias de 10', '10² = 100 · 10³ = 1 000', C6)],
               w=330, x2=150, size=14.5, label='Cuadrados y cubos')
    return [('Primero lo de dentro', f1, '18 − 2 × (3 + 4) = 18 − 2 × 7 = 18 − 14 = 4.'),
            ('Cuadrados y cubos', f2, '5² = 5 × 5 = 25 y 5³ = 5 × 5 × 5 = 125.')]


T = dict(
    n=2, id='operaciones', titulo='Operaciones y cálculo mental', bloque='Números', saberes=['A2', 'D1', 'F1'],
    objetivo='Calcular con las cuatro operaciones respetando el orden correcto, usar sus propiedades para el cálculo mental, estimar resultados, calcular cuadrados y cubos y encontrar el número que falta en una igualdad.',
    flash=[
        'Orden: paréntesis, potencias, multiplicaciones y divisiones, sumas y restas.',
        'Conmutativa: 4 × 7 = 7 × 4.',
        'Distributiva: 6 × 13 = 6 × 10 + 6 × 3.',
        'Cuadrado: 7² = 7 × 7 = 49. Cubo: 2³ = 2 × 2 × 2 = 8.',
        'En 9 + □ = 15, el número que falta es 6, porque 15 − 9 = 6.',
    ],
    cero=[
        'Una calculadora sencilla y una científica pueden dar resultados distintos para 2 + 3 × 4. La correcta es 14.',
        'Para comprar rápido en el mercado, redondea y calcula de cabeza.',
        'Equivocarse es parte de aprender: comprueba y vuelve a intentarlo.',
    ],
    fondo=[
        ('El orden de las operaciones', r'''<p>Cuando hay varias operaciones, se hacen en este orden:</p>
<ol><li>Lo que está entre <b>paréntesis</b>.</li><li>Las <b>potencias</b>.</li><li>Las <b>multiplicaciones y divisiones</b>, de izquierda a derecha.</li><li>Las <b>sumas y restas</b>, de izquierda a derecha.</li></ol>
<p>Ejemplo: 20 − 3 × 4 = 20 − 12 = 8. Pero (20 − 3) × 4 = 17 × 4 = 68.</p>
<div class="box trap"><b>Cuidado</b> No hagas las operaciones solo de izquierda a derecha: primero van las multiplicaciones.</div>'''),
        ('Propiedades y cálculo mental', r'''<ul><li><b>Conmutativa</b>: el orden de los sumandos o factores no cambia el resultado. 25 × 7 × 4 = 25 × 4 × 7 = 100 × 7 = 700.</li>
<li><b>Asociativa</b>: puedes agrupar como quieras. 38 + 17 + 3 = 38 + (17 + 3) = 58.</li>
<li><b>Distributiva</b>: 8 × 12 = 8 × 10 + 8 × 2 = 80 + 16 = 96.</li></ul>
<p>Trucos: multiplicar por 5 es multiplicar por 10 y dividir entre 2. Multiplicar por 9 es multiplicar por 10 y restar el número.</p>'''),
        ('Potencias', r'''<p>Una <b>potencia</b> es una multiplicación de factores iguales. En 3⁴ el 3 es la <b>base</b> y el 4 el <b>exponente</b>: 3⁴ = 3 × 3 × 3 × 3 = 81.</p>
<p>Las potencias de 10 son fáciles: 10² = 100, 10³ = 1 000, 10⁶ = 1 000 000 (tantos ceros como dice el exponente).</p>'''),
        ('Estimar y buscar el número que falta', r'''<p><b>Estimar</b> es calcular de forma aproximada. 398 × 5 es más o menos 400 × 5 = 2 000.</p>
<p>En una <b>igualdad</b> los dos lados valen lo mismo. Para encontrar el número que falta, usa la operación contraria: si □ × 6 = 42, entonces □ = 42 : 6 = 7.</p>'''),
    ],
    reel='m6p-t2-operaciones', sim=('jerarquia', 'Reto de operaciones', 'Resuelve operaciones combinadas. Si te equivocas, verás los pasos en el orden correcto.'),
    ejemplos=[
        dict(t='Orden', enun='Calcula 30 − (4 + 2) × 3.',
             sol='<p>Paréntesis: 4 + 2 = 6. Multiplicación: 6 × 3 = 18. Resta: 30 − 18.</p><p class="sol-ok">12.</p>'),
        dict(t='Problema', enun='Una familia compra 3 entradas para el Museo del Teatro Romano a 6 € y 2 a 3 €. ¿Cuánto paga?',
             sol='<p>3 × 6 + 2 × 3 = 18 + 6.</p><p class="sol-ok">24 €.</p>'),
        dict(t='Número que falta', enun='¿Qué número falta? □ × 8 = 56.',
             sol='<p>Operación contraria: 56 : 8.</p><p class="sol-ok">□ = 7.</p>'),
    ],
    test=[
        dict(q='¿Cuánto es 2 + 3 × 4?', o=[
            ('14', True, 'Primero 3 × 4 = 12; luego 2 + 12.'),
            ('20', False, 'Has sumado primero.'),
            ('24', False, 'No.'),
            ('9', False, 'Has sumado todo.')]),
        dict(q='4³ es igual a…', o=[
            ('64', True, '4 × 4 × 4.'),
            ('12', False, 'Eso es 4 × 3.'),
            ('16', False, 'Eso es 4².'),
            ('7', False, 'Eso es 4 + 3.')]),
        dict(q='7 × 12 = 7 × 10 + 7 × 2 usa la propiedad…', o=[
            ('distributiva', True, 'Repartes el 7 entre 10 y 2.'),
            ('conmutativa', False, 'Esa cambia el orden.'),
            ('asociativa', False, 'Esa cambia la agrupación.'),
            ('ninguna', False, 'Sí hay una.')]),
        dict(q='En 45 − □ = 18, ¿qué número falta?', o=[
            ('27', True, '45 − 18 = 27.'),
            ('63', False, 'Has sumado.'),
            ('17', False, 'Revisa la resta.'),
            ('37', False, 'Revisa la resta.')]),
    ],
    trucos=['Subraya primero las multiplicaciones y divisiones.', 'Comprueba con la operación contraria.', 'Estima antes de calcular: así detectas errores grandes.'],
    errores=['Calcular de izquierda a derecha sin respetar el orden.', 'Confundir 5² (25) con 5 × 2 (10).', 'Olvidar los paréntesis al escribir un problema.'],
    videos=[('w1QjcBfzAZ8', 'Trucos de cálculo mental para niños', 'Smile and Learn - Español')],
    mas=r'''<p>Inventa una operación combinada que dé tu edad usando los números 2, 3, 4 y 5 una sola vez. En ESO aprenderás a escribir el número desconocido con una letra: es el comienzo del álgebra.</p>''',
)
