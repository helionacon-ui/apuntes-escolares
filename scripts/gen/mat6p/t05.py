from svgs import *
from ._fig import tabla, rejilla


def figs():
    rows = [('1', 'decena → 10', AC), ('2', 'unidades → 2', C2), ('3', 'décimas → 0,3', C3), ('4', 'centésimas → 0,04', C4), ('5', 'milésimas → 0,005', C5)]
    f1 = tabla(rows, w=300, x2=50, size=15, label='Valor posicional de 12,345')
    rows = [('× 10', 'la coma va 1 lugar a la derecha: 3,45 → 34,5', AC), ('× 100', '2 lugares: 3,45 → 345', C2), (': 10', '1 lugar a la izquierda: 3,45 → 0,345', C4),
            ('Sumar', 'coma debajo de coma: 2,5 + 1,25 = 3,75', C3), ('Multiplicar', 'como si no hubiera coma y luego cuenta decimales', C5)]
    f2 = tabla(rows, x2=110, size=13, label='Operar con decimales')
    return [('Décimas, centésimas y milésimas', f1, '12,345: doce unidades, tres décimas, cuatro centésimas y cinco milésimas.'),
            ('Mover la coma', f2, 'Multiplicar o dividir por 10, 100 o 1 000 es solo mover la coma.')]


T = dict(
    n=5, id='decimales', titulo='Los números decimales', bloque='Números', saberes=['A4', 'A5'],
    objetivo='Leer, escribir, comparar y redondear números decimales hasta las milésimas, operar con ellos y usarlos con el dinero en compras y presupuestos.',
    flash=[
        '1 unidad = 10 décimas = 100 centésimas = 1 000 milésimas.',
        'Para comparar, mira primero la parte entera y luego cifra a cifra.',
        'Para sumar y restar, coma debajo de coma.',
        'Multiplicar por 10, 100 o 1 000: la coma va a la derecha.',
        'Un céntimo es una centésima de euro: 0,01 €.',
    ],
    cero=[
        'Los precios tienen decimales: 2,35 € son 2 euros y 35 céntimos.',
        'Un atleta corre 100 metros en 11,52 segundos.',
        'En el termómetro de casa puedes leer 36,8 °C.',
    ],
    fondo=[
        ('Leer y comparar decimales', r'''<p>A la derecha de la coma están las <b>décimas</b>, las <b>centésimas</b> y las <b>milésimas</b>. El número 4,07 se lee «cuatro unidades y siete centésimas».</p>
<p>Para comparar 3,5 y 3,48, iguala las cifras con ceros: 3,50 y 3,48. Como 50 es mayor que 48, <b>3,5 es mayor</b>.</p>
<div class="box trap"><b>Cuidado</b> 3,48 no es mayor que 3,5 aunque tenga más cifras.</div>'''),
        ('Sumar, restar y multiplicar', r'''<p>Para <b>sumar y restar</b>, coloca coma debajo de coma y completa con ceros: 12,5 − 3,75 = 12,50 − 3,75 = 8,75.</p>
<p>Para <b>multiplicar</b>, multiplica sin coma y pon en el resultado tantos decimales como tengan entre los dos factores: 2,4 × 1,5 → 24 × 15 = 360 → 3,60.</p>'''),
        ('Dividir', r'''<p>Para dividir un decimal entre un número natural, divide normal y pon la coma en el cociente al bajar la primera cifra decimal: 7,5 : 3 = 2,5.</p>
<p>Si el divisor tiene decimales, multiplica dividendo y divisor por 10, 100… hasta quitarlos: 6 : 0,5 = 60 : 5 = 12.</p>'''),
        ('Dinero y presupuestos', r'''<p>Un <b>presupuesto</b> es un plan de lo que vas a gastar. Antes de comprar, suma los precios y compáralo con el dinero que tienes. Si pagas con un billete, el <b>cambio</b> es lo que pagas menos lo que cuesta.</p>
<p>Comprar de forma responsable es pensar si de verdad lo necesitas y comparar precios.</p>'''),
    ],
    reel='m6p-t5-decimales', sim=('compra', 'Al mercado', 'Elige cuántas unidades de cada producto compras. Verás el total, si te llega con tu presupuesto y el cambio.'),
    ejemplos=[
        dict(t='Comparar', enun='Ordena de menor a mayor: 0,7; 0,65; 0,705.',
             sol='<p>Con tres decimales: 0,700; 0,650; 0,705.</p><p class="sol-ok">0,65 &lt; 0,7 &lt; 0,705.</p>'),
        dict(t='Compra', enun='Compras 2 kg de tomates a 1,85 €/kg y una barra de pan de 0,90 €. Pagas con 5 €. ¿Cuánto te devuelven?',
             sol='<p>2 × 1,85 = 3,70; 3,70 + 0,90 = 4,60; 5 − 4,60.</p><p class="sol-ok">0,40 €.</p>'),
        dict(t='Dividir', enun='Cinco amigos pagan a partes iguales una pizza de 12,50 €. ¿Cuánto paga cada uno?',
             sol='<p>12,50 : 5.</p><p class="sol-ok">2,50 €.</p>'),
    ],
    test=[
        dict(q='¿Qué número es mayor?', o=[
            ('2,4', True, '2,40 es mayor que 2,35 y que 2,09.'),
            ('2,35', False, '2,35 = 2,35 y 2,4 = 2,40.'),
            ('2,09', False, 'Solo tiene 0 décimas.'),
            ('2,399', False, '2,399 es menor que 2,400.')]),
        dict(q='3,6 × 100 =', o=[
            ('360', True, 'La coma va dos lugares a la derecha.'),
            ('36', False, 'Eso es × 10.'),
            ('0,036', False, 'Eso es dividir.'),
            ('3,600', False, 'Has añadido ceros sin mover la coma.')]),
        dict(q='5,2 − 1,75 =', o=[
            ('3,45', True, '5,20 − 1,75.'),
            ('4,55', False, 'Revisa la resta.'),
            ('3,55', False, 'Coloca coma debajo de coma.'),
            ('4,23', False, 'No.')]),
        dict(q='Siete centésimas se escribe…', o=[
            ('0,07', True, 'La centésima es el segundo lugar tras la coma.'),
            ('0,7', False, 'Eso son siete décimas.'),
            ('0,007', False, 'Eso son siete milésimas.'),
            ('7,00', False, 'Eso son siete unidades.')]),
    ],
    trucos=['Completa con ceros para que todos tengan los mismos decimales.', 'Estima primero: 1,85 × 2 es casi 4.'],
    errores=['Pensar que 0,65 es mayor que 0,7 porque 65 es mayor que 7.', 'No alinear las comas al sumar.', 'Olvidar poner la coma en el resultado de la multiplicación.'],
    videos=[('K5gBz7WflAM', 'Números decimales: qué son y cómo se leen', 'Smile and Learn - Español')],
    mas=r'''<p>Mira un tique de la compra de casa y comprueba que la suma está bien. En 1.º de ESO verás decimales periódicos, como 1/3 = 0,333…</p>''',
)
