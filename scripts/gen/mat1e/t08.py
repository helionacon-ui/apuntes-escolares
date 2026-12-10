from svgs import *
from ._fig import tabla
import math


def figs():
    b = ''
    for k, (n, c) in enumerate([(3, AC), (4, C2), (5, C3), (6, C4)]):
        cx, cy, r = 70 + k * 130, 80, 48
        pts = ' '.join(f'{cx + r * math.cos(2 * math.pi * i / n - math.pi / 2):.1f},{cy + r * math.sin(2 * math.pi * i / n - math.pi / 2):.1f}' for i in range(n))
        b += f'<polygon points="{pts}" fill="{c}" opacity=".15" stroke="{c}" stroke-width="2"/>'
        b += txt(cx, 150, f'{n} lados', c, 13, 'middle', True) + txt(cx, 170, f'suma {(n - 2) * 180}°', FG, 12.5, 'middle')
    f1 = svg(540, 182, b, 'Suma de los ángulos de un polígono')
    rows = [('Agudo', 'menos de 90°', AC), ('Recto', '90°', C2), ('Obtuso', 'entre 90° y 180°', C3), ('Llano', '180°', C4),
            ('Complementarios', 'suman 90°', C5), ('Suplementarios', 'suman 180°', C6), ('Mediatriz', 'perpendicular por el punto medio de un segmento', MU), ('Bisectriz', 'divide un ángulo en dos iguales', MU)]
    f2 = tabla(rows, x2=150, size=12.5, label='Ángulos y rectas notables')
    return [('Polígonos', f1, 'Cada lado más añade 180°: suma = (n − 2) · 180°.'),
            ('Ángulos', f2, 'En un triángulo los tres ángulos suman siempre 180°.')]


T = dict(
    n=8, id='angulos-poligonos', titulo='Ángulos, rectas y polígonos', bloque='Geometría', saberes=['B1', 'D4'],
    objetivo='Medir y clasificar ángulos, operar con medidas sexagesimales sencillas, trazar mediatriz y bisectriz, clasificar triángulos, cuadriláteros y polígonos y calcular la suma de sus ángulos.',
    flash=[
        'Ángulos: agudo, recto (90°), obtuso, llano (180°).',
        'Complementarios suman 90°; suplementarios, 180°.',
        'Triángulo: los ángulos suman 180°.',
        r'Polígono de \(n\) lados: suma \((n-2)\cdot180^\circ\).',
        'Mediatriz y bisectriz: rectas notables.',
    ],
    cero=[
        'Un ángulo mide cuánto gira una recta respecto a otra.',
        'El transportador mide ángulos en grados.',
        'Los polígonos se nombran por su número de lados.',
    ],
    fondo=[
        ('Ángulos', r'''<p>Un <b>ángulo</b> es la región entre dos semirrectas con el mismo origen (vértice). Se mide en grados (°), minutos (′) y segundos (″): 1° = 60′ y 1′ = 60″. Tipos: <b>agudo</b> (&lt; 90°), <b>recto</b> (90°), <b>obtuso</b> (entre 90° y 180°), <b>llano</b> (180°). Dos ángulos son <b>complementarios</b> si suman 90° y <b>suplementarios</b> si suman 180°. Cuando dos rectas se cortan, los ángulos <b>opuestos por el vértice</b> son iguales.</p>'''),
        ('Rectas notables', r'''<p>La <b>mediatriz</b> de un segmento es la recta perpendicular que pasa por su punto medio: cada punto de la mediatriz está a la misma distancia de los dos extremos. La <b>bisectriz</b> de un ángulo lo divide en dos ángulos iguales. Se trazan con regla y compás (o con GeoGebra, que se puede usar sin cuenta).</p>'''),
        ('Polígonos', r'''<p><b>Triángulos</b>: por los lados (equilátero, isósceles, escaleno) y por los ángulos (acutángulo, rectángulo, obtusángulo); sus ángulos suman 180°. <b>Cuadriláteros</b>: paralelogramos (cuadrado, rectángulo, rombo, romboide), trapecios y trapezoides; sus ángulos suman 360°. Un polígono de \(n\) lados se divide desde un vértice en \(n-2\) triángulos, así que sus ángulos suman \((n-2)\cdot180^\circ\). Si es <b>regular</b>, cada ángulo mide \((n-2)\cdot180^\circ/n\).</p>
<div class="box"><b>Ejemplo</b> Las baldosas hexagonales encajan sin huecos porque cada ángulo del hexágono regular mide 120° y tres juntos suman 360°.</div>'''),
    ],
    reel='m1-t8-angulos', sim=('poligono', 'Polígonos regulares', 'Elige el número de lados: verás el polígono, la suma de sus ángulos y lo que mide cada uno.'),
    ejemplos=[
        dict(t='Complementario', enun='Halla el complementario y el suplementario de 35°.',
             sol=r'<p>\(90-35\) y \(180-35\).</p><p class="sol-ok">Complementario 55°; suplementario 145°.</p>'),
        dict(t='Triángulo', enun='Un triángulo tiene ángulos de 50° y 70°. ¿Cuánto mide el tercero? ¿Qué tipo es?',
             sol=r'<p>\(180-50-70=60\).</p><p class="sol-ok">60°; los tres son agudos: acutángulo (y escaleno, porque los tres ángulos son distintos).</p>'),
        dict(t='Polígono regular', enun='¿Cuánto mide cada ángulo de un octógono regular?',
             sol=r'<p>\((8-2)\cdot180=1080\); \(1080/8\).</p><p class="sol-ok">135°.</p>'),
    ],
    test=[
        dict(q='Un ángulo de 120° es…', o=[
            ('obtuso', True, 'Entre 90° y 180°.'),
            ('agudo', False, 'Menos de 90°.'),
            ('recto', False, '90°.'),
            ('llano', False, '180°.')]),
        dict(q='Los ángulos de un pentágono suman…', o=[
            ('540°', True, '(5 − 2) · 180.'),
            ('360°', False, 'Es el cuadrilátero.'),
            ('900°', False, 'No.'),
            ('180°', False, 'Es el triángulo.')]),
        dict(q='El suplementario de 70° es…', o=[
            ('110°', True, '180 − 70.'),
            ('20°', False, 'Es el complementario.'),
            ('290°', False, 'No.'),
            ('70°', False, 'No.')]),
        dict(q='La recta que divide un ángulo en dos iguales es la…', o=[
            ('bisectriz', True, 'Bi-sección.'),
            ('mediatriz', False, 'Es de un segmento.'),
            ('altura', False, 'No.'),
            ('mediana', False, 'No.')]),
    ],
    trucos=['Complementario → 90; suplementario → 180.', 'Triángulo 180°, cuadrilátero 360°.', '(n − 2) · 180 para cualquier polígono.'],
    errores=['Confundir complementario y suplementario.', 'Dividir entre n la suma de un polígono no regular.', 'Leer el transportador por la escala equivocada.'],
    videos=[('Khvtvlqm6vc', 'Los ángulos', 'Aprende con Tía Viviana'), ('E3i2ptq-G5w', 'Los polígonos', 'Smile and Learn - Español')],
    mas=r'''<p>Busca en tu casa o en tu calle baldosas, señales o ventanas con forma de polígono. Fotografía tres, clasifícalas y calcula la suma de sus ángulos.</p>''',
)
