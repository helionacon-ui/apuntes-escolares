from svgs import *
from ._fig import tabla


def figs():
    b = ''
    T3 = [('equilátero', [(10, 90), (90, 90), (50, 21)], '3 lados iguales', AC), ('isósceles', [(130, 90), (200, 90), (165, 10)], '2 lados iguales', C2), ('escaleno', [(240, 90), (340, 90), (270, 35)], '3 lados distintos', C4)]
    for nom, p, d, c in T3:
        b += '<polygon points="' + ' '.join(f'{x},{y}' for x, y in p) + f'" fill="{c}" fill-opacity=".15" stroke="{c}" stroke-width="2.5"/>'
        cx = sum(x for x, _ in p) / 3
        b += txt(cx, 112, nom, c, 14, 'middle', True) + txt(cx, 130, d, MU, 12)
    f1 = svg(360, 140, b, 'Triángulos según sus lados')
    b = arrow_defs()
    cx, cy, r = 110, 105, 80
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{C3}" fill-opacity=".1" stroke="{C3}" stroke-width="2.5"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="3" fill="{FG}"/>' + txt(cx - 4, cy + 18, 'centro', FG, 12)
    b += line(cx, cy, cx + r, cy, C4, 2.5) + txt(cx + 40, cy - 6, 'radio', C4, 13, 'middle', True)
    b += line(cx - 56.6, cy - 56.6, cx + 56.6, cy + 56.6, AC, 2.5) + txt(cx - 40, cy - 52, 'diámetro', AC, 13, 'end', True)
    b += line(cx - 70, cy + 38.7, cx + 20, cy + 77.5, C6, 2.5) + txt(cx - 30, cy + 98, 'cuerda', C6, 13, 'middle', True)
    b += txt(240, 50, 'diámetro = 2 × radio', FG, 14, 'start') + txt(240, 80, 'longitud de la', FG, 14, 'start') + txt(240, 100, 'circunferencia', FG, 14, 'start') + txt(240, 125, '≈ 3,14 × diámetro', C3, 15, 'start', True)
    f2 = svg(410, 215, b, 'Elementos de la circunferencia')
    return [('Triángulos por sus lados', f1, 'Según sus ángulos, un triángulo puede ser acutángulo, rectángulo u obtusángulo.'),
            ('Circunferencia y círculo', f2, 'La circunferencia es la línea; el círculo es la superficie de dentro.')]


T = dict(
    n=9, id='figuras-planas', titulo='Polígonos y circunferencia', bloque='Geometría', saberes=['C1'],
    objetivo='Reconocer y clasificar polígonos, triángulos y cuadriláteros, identificar los elementos de la circunferencia y calcular perímetros, incluida la longitud de la circunferencia.',
    flash=[
        'Polígono: figura plana cerrada con lados rectos.',
        'Triángulos: equilátero, isósceles, escaleno (por lados); acutángulo, rectángulo, obtusángulo (por ángulos).',
        'Cuadriláteros: cuadrado, rectángulo, rombo, romboide, trapecio y trapezoide.',
        'Perímetro: suma de todos los lados.',
        'Longitud de la circunferencia ≈ 3,14 × diámetro.',
    ],
    cero=[
        'Las baldosas de muchas calles son cuadrados o hexágonos.',
        'La rueda de una bici es una circunferencia; la pizza, un círculo.',
        'Una señal de stop es un octógono: tiene 8 lados.',
    ],
    fondo=[
        ('Polígonos', r'''<p>Un <b>polígono</b> tiene lados, vértices, ángulos y diagonales. Se nombra por sus lados: triángulo (3), cuadrilátero (4), pentágono (5), hexágono (6), heptágono (7), octógono (8)…</p>
<p>Es <b>regular</b> si todos sus lados y ángulos son iguales.</p>'''),
        ('Triángulos y cuadriláteros', r'''<p>Un triángulo es <b>rectángulo</b> si tiene un ángulo recto, <b>obtusángulo</b> si tiene uno obtuso y <b>acutángulo</b> si los tres son agudos.</p>
<p>Los cuadriláteros con dos pares de lados paralelos son <b>paralelogramos</b>: cuadrado, rectángulo, rombo y romboide. El <b>trapecio</b> solo tiene un par de lados paralelos y el <b>trapezoide</b>, ninguno.</p>'''),
        ('La circunferencia', r'''<p>Todos los puntos de una <b>circunferencia</b> están a la misma distancia del <b>centro</b>: esa distancia es el <b>radio</b>. El <b>diámetro</b> la cruza pasando por el centro y mide el doble del radio.</p>
<p>Si mides el contorno de cualquier circunferencia y lo divides entre su diámetro, siempre sale algo más de 3: el número <b>π ≈ 3,14</b>.</p>'''),
        ('Perímetros', r'''<p>El <b>perímetro</b> es la longitud del borde. En un rectángulo de 8 m por 5 m: 8 + 5 + 8 + 5 = <b>26 m</b>.</p>
<p>Una rueda de 60 cm de diámetro recorre en una vuelta 3,14 × 60 = <b>188,4 cm</b>.</p>
<div class="box trap"><b>Cuidado</b> Si te dan el radio, multiplícalo por 2 antes de usar la fórmula del diámetro.</div>'''),
    ],
    reel='m6p-t9-poligonos', sim=('poligono', 'Polígonos regulares', 'Cambia el número de lados y mira cómo se llama el polígono y cuánto suman sus ángulos.'),
    ejemplos=[
        dict(t='Perímetro', enun='Una parcela con forma de trapecio tiene lados de 20 m, 12 m, 15 m y 13 m. ¿Cuántos metros de valla hacen falta?',
             sol='<p>20 + 12 + 15 + 13.</p><p class="sol-ok">60 m.</p>'),
        dict(t='Circunferencia', enun='Una mesa redonda tiene 1 m de diámetro. ¿Cuánto mide su borde?',
             sol='<p>3,14 × 1.</p><p class="sol-ok">Unos 3,14 m.</p>'),
        dict(t='Clasificar', enun='Un triángulo tiene lados de 5, 5 y 7 cm y un ángulo de 90°. ¿Cómo es?',
             sol='<p>Dos lados iguales y un ángulo recto.</p><p class="sol-ok">Isósceles y rectángulo.</p>'),
    ],
    test=[
        dict(q='Un polígono de 6 lados es un…', o=[
            ('hexágono', True, 'Hexa = seis.'),
            ('pentágono', False, 'Tiene 5.'),
            ('octógono', False, 'Tiene 8.'),
            ('heptágono', False, 'Tiene 7.')]),
        dict(q='Si el radio mide 4 cm, el diámetro mide…', o=[
            ('8 cm', True, 'El doble del radio.'),
            ('2 cm', False, 'Esa sería la mitad.'),
            ('4 cm', False, 'No.'),
            ('12,56 cm', False, 'No.')]),
        dict(q='Un cuadrilátero con un solo par de lados paralelos es un…', o=[
            ('trapecio', True, 'Exacto.'),
            ('rombo', False, 'Tiene dos pares.'),
            ('rectángulo', False, 'Tiene dos pares.'),
            ('trapezoide', False, 'No tiene ninguno.')]),
        dict(q='El perímetro de un cuadrado de 7 cm de lado es…', o=[
            ('28 cm', True, '4 × 7.'),
            ('49 cm', False, 'Eso es el área en cm².'),
            ('14 cm', False, 'Faltan dos lados.'),
            ('21 cm', False, 'Falta un lado.')]),
    ],
    trucos=['Cuenta los lados con el dedo para no saltarte ninguno.', 'π ≈ 3,14 es «un poco más que 3».'],
    errores=['Confundir circunferencia (la línea) con círculo (la superficie).', 'Usar el radio en lugar del diámetro.', 'Olvidar algún lado al calcular el perímetro.'],
    videos=[('E3i2ptq-G5w', 'Los polígonos', 'Smile and Learn - Español')],
    mas=r'''<p>Busca polígonos en los mosaicos romanos del Museo del Teatro Romano de Cartagena o en las baldosas de tu calle. En ESO usarás el teorema de Pitágoras en los triángulos rectángulos.</p>''',
)
