from svgs import *
from ._fig import tabla


def figs():
    b = ''
    for i in range(4):
        for j in range(6):
            b += f'<circle cx="{30 + j * 32}" cy="{30 + i * 32}" r="11" fill="{AC if i % 2 == 0 else C2}" opacity=".75"/>'
    b += txt(310, 60, '4 filas de 6', FG, 15, 'middle', True) + txt(310, 90, '4 × 6 = 24', AC, 18, 'middle', True) + txt(310, 120, '6 × 4 = 24', MU, 14)
    f1 = svg(400, 150, b, 'Multiplicar es sumar veces')
    rows = [('× 10', 'añadir un 0: 23 × 10 = 230', AC), ('× 100', 'añadir dos 0: 23 × 100 = 2 300', C2), ('Doble', '× 2', C3), ('Triple', '× 3', C4), ('Producto', 'resultado de multiplicar', C6)]
    f2 = tabla(rows, x2=110, size=15, label='Atajos útiles')
    return [('Una multiplicación en filas', f1, 'El orden de los factores no cambia el producto.'),
            ('Trucos de multiplicar', f2, 'Para multiplicar por 9: × 10 y quitas una vez el número.')]


T = dict(
    n=3, id='multiplicacion', titulo='La multiplicación', bloque='Números', saberes=['A3', 'D1'],
    objetivo='Dominar las tablas, multiplicar por números de una y dos cifras, multiplicar por 10 y 100 y resolver problemas de multiplicar.',
    flash=[
        'Multiplicar es sumar varias veces el mismo número.',
        'Factores × factores = producto.',
        'El orden no cambia el producto: 4 × 6 = 6 × 4.',
        'Por 10, añade un cero; por 100, dos ceros.',
        'Doble = × 2, triple = × 3.',
    ],
    cero=[
        'Una caja de huevos tiene 2 filas de 6: 2 × 6 = 12 huevos.',
        'Si un cuaderno cuesta 3 € y compras 5, pagas 5 × 3 = 15 €.',
        'Las tablas se aprenden mejor cantando y con juegos.',
    ],
    fondo=[
        ('Qué es multiplicar', r'''<p>Multiplicar es una forma rápida de sumar lo mismo muchas veces: 6 + 6 + 6 + 6 = 4 × 6 = 24. Los números que se multiplican son los <b>factores</b> y el resultado es el <b>producto</b>. Saber las <b>tablas</b> del 1 al 10 es la base de todo.</p>'''),
        ('Multiplicar en columna', r'''<p>Para multiplicar <b>234 × 3</b>: 3 × 4 = 12, escribes 2 y te llevas 1; 3 × 3 = 9 + 1 = 10, escribes 0 y te llevas 1; 3 × 2 = 6 + 1 = 7. Resultado: <b>702</b>.</p>
<p>Por dos cifras, <b>45 × 23</b>: multiplicas 45 × 3 = 135, después 45 × 2 = 90 y lo escribes corrido un lugar a la izquierda (es 900). Sumas: 135 + 900 = <b>1 035</b>.</p>'''),
        ('Atajos', r'''<p>Por <b>10</b> se añade un cero (35 × 10 = 350) y por <b>100</b>, dos (35 × 100 = 3 500). El <b>doble</b> es × 2 y el <b>triple</b>, × 3.</p>
<div class="box tip"><b>Truco</b> Tabla del 9: los dedos. Baja el dedo del número y cuenta los de la izquierda (decenas) y los de la derecha (unidades).</div>'''),
    ],
    reel='m4p-t3-multiplicar', sim=('tablas', 'Filas y tablas', 'Cambia las filas y las columnas y mira la multiplicación. Después practica con el reto de cálculo.'),
    ejemplos=[
        dict(t='Problema', enun='En un huerto de Totana hay 8 filas de 12 lechugas. ¿Cuántas lechugas hay?',
             sol='<p>8 veces 12: 8 × 12.</p><p class="sol-ok">96 lechugas.</p>'),
        dict(t='Columna', enun='Calcula 156 × 4.',
             sol='<p>4 × 6 = 24 (llevo 2); 4 × 5 = 20 + 2 = 22 (llevo 2); 4 × 1 = 4 + 2 = 6.</p><p class="sol-ok">624.</p>'),
        dict(t='Por 100', enun='Un autobús hace 100 viajes con 48 personas. ¿Cuántos viajeros?',
             sol='<p>48 × 100: añadimos dos ceros.</p><p class="sol-ok">4 800 viajeros.</p>'),
    ],
    test=[
        dict(q='7 × 8 =', o=[
            ('56', True, 'Tabla del 7.'),
            ('54', False, 'Eso es 6 × 9.'),
            ('48', False, 'Eso es 6 × 8.'),
            ('63', False, 'Eso es 7 × 9.')]),
        dict(q='El triple de 25 es…', o=[
            ('75', True, '25 × 3.'),
            ('50', False, 'Eso es el doble.'),
            ('28', False, 'No.'),
            ('100', False, 'Eso es × 4.')]),
        dict(q='64 × 10 =', o=[
            ('640', True, 'Añade un cero.'),
            ('6 400', False, 'Eso es × 100.'),
            ('74', False, 'No.'),
            ('604', False, 'No.')]),
        dict(q='El resultado de multiplicar se llama…', o=[
            ('producto', True, 'Factor × factor.'),
            ('suma', False, 'No.'),
            ('cociente', False, 'Es de la división.'),
            ('resto', False, 'Es de la división.')]),
    ],
    trucos=['Si no recuerdas 7 × 8, piensa 7 × 7 = 49 y suma 7.', 'Para multiplicar por 5: × 10 y la mitad.'],
    errores=['Olvidar la llevada.', 'No correr un lugar el segundo producto parcial.', 'Confundir 6 × 7 con 6 + 7.'],
    videos=[('WES-u3UPDRA', 'La multiplicación: aprende a multiplicar con el aprendiz de brujo', 'Smile and Learn - Español')],
    mas=r'''<p>Juega con tu familia a «tablas relámpago»: uno dice una multiplicación y el otro responde antes de contar hasta tres.</p>''',
)
