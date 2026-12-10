from svgs import *
from ._fig import tabla


def figs():
    rows = [('1 €', '100 céntimos', AC), ('0,50 €', '50 céntimos: medio euro', C2), ('0,10 €', '10 céntimos: una décima de euro', C3), ('0,01 €', '1 céntimo: una centésima', C4)]
    f1 = tabla(rows, x2=100, size=15, label='El euro y los céntimos')
    rows2 = [('3', 'unidades', AC), (',', 'coma decimal', MU), ('4', 'décimas', C2), ('5', 'centésimas', C3)]
    f2 = tabla(rows2, w=260, x2=60, size=15, label='3,45')
    return [('Monedas y billetes', f1, 'Monedas de 1, 2, 5, 10, 20 y 50 céntimos y de 1 y 2 €; billetes de 5, 10, 20, 50…'),
            ('Partes de un decimal', f2, '3,45 € son 3 euros y 45 céntimos.')]


T = dict(
    n=6, id='decimales', titulo='Decimales y dinero', bloque='Números', saberes=['A4', 'A5'],
    objetivo='Leer y escribir números decimales con décimas y centésimas, usarlos con el euro, sumar y restar precios y calcular el cambio.',
    flash=[
        'La coma separa la parte entera de la decimal.',
        'Décima = 1/10; centésima = 1/100.',
        '1 € = 100 céntimos.',
        '3,45 € = 3 euros y 45 céntimos.',
        'Para sumar decimales, coloca las comas una debajo de otra.',
    ],
    cero=[
        'Una barra de pan a 0,90 € cuesta 90 céntimos.',
        'Si pagas con 5 € algo que cuesta 3,20 €, te devuelven 1,80 €.',
        'Una décima de segundo decide quién gana una carrera.',
    ],
    fondo=[
        ('Décimas y centésimas', r'''<p>Si partes la unidad en 10 partes, cada una es una <b>décima</b> (0,1). Si la partes en 100, cada una es una <b>centésima</b> (0,01). En <b>3,45</b> hay 3 unidades, 4 décimas y 5 centésimas. Se lee «tres coma cuarenta y cinco» o, con dinero, «tres euros con cuarenta y cinco céntimos».</p>'''),
        ('El euro', r'''<p>Un <b>euro</b> tiene <b>100 céntimos</b>. Por eso los precios se escriben con dos decimales: 2,05 € son 2 euros y 5 céntimos (¡no 50!). Para comparar precios, compara primero los euros y después los céntimos.</p>'''),
        ('Sumar, restar y el cambio', r'''<p>Coloca las <b>comas en columna</b> y opera como con números naturales. Para calcular el <b>cambio</b>, resta el precio del dinero que entregas, o cuenta hacia arriba: de 3,20 € a 4 € van 0,80 €, y de 4 € a 5 € otro euro: 1,80 €.</p>
<div class="box tip"><b>Truco</b> Si dudas, pasa todo a céntimos: 3,20 € = 320 céntimos.</div>'''),
    ],
    reel='m4p-t6-dinero', sim=('compra', 'Al mercado', 'Elige cuántas unidades compras de cada producto. Verás el total y el cambio.'),
    ejemplos=[
        dict(t='Leer', enun='¿Cuántos céntimos son 2,05 €?',
             sol='<p>2 € = 200 céntimos, más 5.</p><p class="sol-ok">205 céntimos.</p>'),
        dict(t='Sumar', enun='En el mercado de Verónicas compras tomates por 2,35 € y pimientos por 1,80 €. ¿Cuánto pagas?',
             sol='<p>Comas en columna: 2,35 + 1,80.</p><p class="sol-ok">4,15 €.</p>'),
        dict(t='Cambio', enun='Pagas 4,15 € con un billete de 10 €. ¿Cuánto te devuelven?',
             sol='<p>10,00 − 4,15.</p><p class="sol-ok">5,85 €.</p>'),
    ],
    test=[
        dict(q='En 7,38, la cifra de las décimas es…', o=[
            ('3', True, 'Justo después de la coma.'),
            ('7', False, 'Son las unidades.'),
            ('8', False, 'Son las centésimas.'),
            ('0', False, 'No.')]),
        dict(q='¿Cuántos céntimos tiene un euro?', o=[
            ('100', True, '1 € = 100 céntimos.'),
            ('10', False, 'No.'),
            ('1 000', False, 'No.'),
            ('50', False, 'Es medio euro.')]),
        dict(q='1,50 € + 2,75 € =', o=[
            ('4,25 €', True, 'Comas en columna.'),
            ('3,25 €', False, 'No.'),
            ('4,15 €', False, 'No.'),
            ('3,125 €', False, 'No.')]),
        dict(q='¿Qué precio es mayor?', o=[
            ('2,50 €', True, '250 céntimos.'),
            ('2,05 €', False, '205 céntimos.'),
            ('0,99 €', False, 'Menos de 1 €.'),
            ('2,09 €', False, '209 céntimos.')]),
    ],
    trucos=['Pasa a céntimos si te lías.', 'Comas en columna siempre.'],
    errores=['Leer 2,05 € como 2 euros y 50 céntimos.', 'Sumar sin alinear las comas.', 'Olvidar los ceros: 3,5 € son 3,50 €.'],
    videos=[('K5gBz7WflAM', 'Números decimales: qué son y cómo se leen', 'Smile and Learn - Español'), ('vJpl2v3_ST8', 'Monedas y billetes de euro: valor y suma de dinero', 'Aula chachi')],
    mas=r'''<p>Acompaña a tu familia a la compra y calcula el cambio antes que la cajera. En 5.º y 6.º trabajarás los porcentajes y los descuentos.</p>''',
)
