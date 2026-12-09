from svgs import *
from ._fig import circ, pt, recta, poly, tabla, math


def figs():
    A, B, C = (60, 220), (300, 220), (200, 60)
    def mid(p, q):
        return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    ax, ay = A; bx, by = B; cx, cy = C
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax ** 2 + ay ** 2) * (by - cy) + (bx ** 2 + by ** 2) * (cy - ay) + (cx ** 2 + cy ** 2) * (ay - by)) / d
    uy = ((ax ** 2 + ay ** 2) * (cx - bx) + (bx ** 2 + by ** 2) * (ax - cx) + (cx ** 2 + cy ** 2) * (bx - ax)) / d
    R = math.hypot(ax - ux, ay - uy)
    b = circ(ux, uy, R, MU, 1.2, '4 3') + poly([A, B, C], FG, 2.2, AC, .08)
    for p, q in [(A, B), (B, C), (C, A)]:
        m = mid(p, q)
        b += recta(m, (ux, uy), 30, C4, 1.2) + pt(*m, '', C4, r=2.5)
    b += pt(ux, uy, 'O', AC, 8, -6) + pt(*A, 'A', FG, -14, 14) + pt(*B, 'B', FG, 6, 14) + pt(*C, 'C', FG, 6, -6)
    f1 = svg(380, 300, b, 'Circuncentro: corte de las mediatrices y circunferencia circunscrita')
    O = (150, 140); r = 100
    P = [(O[0] + r * math.cos(math.radians(90 + 60 * k)), O[1] - r * math.sin(math.radians(90 + 60 * k))) for k in range(6)]
    b = circ(*O, r, MU, 1.2) + poly(P, AC, 2.4, AC, .1) + pt(*O, 'O', FG, 6, -6)
    for p in P:
        b += pt(*p, '', AC)
    b += txt(150, 270, 'el lado del hexágono = radio', FG, 12, 'middle', True)
    f2 = svg(300, 285, b, 'Hexágono regular inscrito')
    return [('Puntos notables', f1, 'El circuncentro equidista de los tres vértices.'),
            ('Polígonos regulares', f2, 'Llevando el radio seis veces sobre la circunferencia se obtiene el hexágono.')]


T = dict(
    n=3, id='poligonos', titulo='Triángulos, cuadriláteros y polígonos regulares', bloque='Fundamentos geométricos', saberes=['A2', 'A1'],
    objetivo='Construir triángulos y cuadriláteros a partir de sus datos, hallar los puntos notables del triángulo y trazar polígonos regulares inscritos o dado el lado.',
    flash=[
        'Circuncentro (mediatrices), incentro (bisectrices), baricentro (medianas), ortocentro (alturas).',
        'Recta de Euler: ortocentro, baricentro y circuncentro alineados.',
        'Baricentro: a 2/3 de cada vértice sobre la mediana.',
        'Hexágono inscrito: lado = radio. Triángulo y dodecágono derivan de él.',
        'Pentágono inscrito: construcción con la sección áurea.',
    ],
    cero=[
        'El triángulo es el polígono más sencillo y rígido: por eso se usa en estructuras.',
        'Cada triángulo tiene cuatro puntos notables.',
        'Muchos rosetones y baldosas son polígonos regulares.',
    ],
    fondo=[
        ('Construcción de triángulos', r'''<p>Un triángulo queda determinado con tres datos independientes (no tres ángulos): tres lados (con compás), dos lados y el ángulo comprendido, un lado y dos ángulos… A veces se usan alturas, medianas o el arco capaz. La suma de los ángulos es 180° y cada lado es menor que la suma de los otros dos.</p>'''),
        ('Puntos notables', r'''<p><b>Circuncentro</b>: corte de las mediatrices; centro de la circunferencia circunscrita. <b>Incentro</b>: corte de las bisectrices; centro de la circunferencia inscrita. <b>Baricentro</b>: corte de las medianas; centro de gravedad, a 2/3 de cada vértice. <b>Ortocentro</b>: corte de las alturas. Los tres primeros salvo el incentro están en la <b>recta de Euler</b>. En un triángulo rectángulo, el circuncentro es el punto medio de la hipotenusa.</p>'''),
        ('Cuadriláteros', r'''<p>Paralelogramos (cuadrado, rectángulo, rombo, romboide), trapecios (rectángulo, isósceles, escaleno) y trapezoides. Se construyen descomponiéndolos en triángulos o con sus diagonales (en el rombo, perpendiculares y se cortan en su punto medio).</p>'''),
        ('Polígonos regulares', r'''<p><b>Inscritos en una circunferencia</b>: hexágono (el lado es el radio), triángulo (vértices alternos del hexágono), cuadrado y octógono (diámetros perpendiculares y bisectrices), pentágono y decágono (con la sección áurea del radio), y un método general aproximado para cualquier número de lados. <b>Dado el lado</b>: también hay construcciones exactas para el pentágono y el hexágono. Los rosetones de iglesias y las celosías de origen andalusí usan estas formas.</p>
<div class="box trap"><b>Cuidado</b> El ortocentro de un triángulo obtusángulo queda fuera del triángulo.</div>'''),
    ],
    reel='dt1-t3-poligonos', sim=('notables', 'Puntos notables', 'Mueve los vértices del triángulo y elige qué punto notable ver: circuncentro, incentro, baricentro u ortocentro, con la recta de Euler.'),
    ejemplos=[
        dict(t='Incentro', enun='Un jardín triangular necesita un aspersor circular que llegue a los tres lados sin salirse. ¿Dónde lo pones?',
             sol=r'''<p class="sol-ok">En el incentro (corte de bisectrices), centro de la circunferencia inscrita.</p>'''),
        dict(t='Rectángulo', enun='¿Dónde está el circuncentro de un triángulo rectángulo?',
             sol=r'''<p class="sol-ok">En el punto medio de la hipotenusa: la hipotenusa es diámetro de la circunferencia circunscrita.</p>'''),
        dict(t='Hexágono', enun='Inscribe un triángulo equilátero en una circunferencia de 4 cm de radio.',
             sol=r'''<p>Se lleva el radio 6 veces sobre la circunferencia y se unen los puntos de forma alterna. El lado mide \(4\sqrt3 \approx 6{,}93\) cm.</p><p class="sol-ok">Vértices alternos del hexágono inscrito.</p>'''),
    ],
    test=[
        dict(q='El incentro es el corte de…', o=[('las bisectrices', True, 'Circunferencia inscrita.'), ('las mediatrices', False, 'Circuncentro.'), ('las medianas', False, 'Baricentro.'), ('las alturas', False, 'Ortocentro.')]),
        dict(q='El baricentro divide cada mediana en razón…', o=[('2:1 desde el vértice', True, '2/3 y 1/3.'), ('1:1', False, 'No.'), ('3:1', False, 'No.'), ('1:2 desde el vértice', False, 'Al revés.')]),
        dict(q='El lado del hexágono inscrito es igual…', o=[('al radio', True, 'Seis triángulos equiláteros.'), ('al diámetro', False, 'No.'), ('a la mitad del radio', False, 'No.'), ('a π·r', False, 'No.')]),
        dict(q='El punto notable que NO está en la recta de Euler es…', o=[('el incentro', True, 'Salvo en el equilátero.'), ('el baricentro', False, 'Sí está.'), ('el ortocentro', False, 'Sí está.'), ('el circuncentro', False, 'Sí está.')]),
    ],
    trucos=['Circun-mediatrices; in-bisectrices; bari-medianas; orto-alturas.', 'Hexágono: radio seis veces.', 'Comprueba que los tres trazos se cortan en un punto.'],
    errores=['Confundir mediatriz con mediana.', 'Construir triángulos con tres ángulos (infinitas soluciones).', 'No prolongar las alturas en obtusángulos.'],
    videos=[('Nyb1YYJZaRI','Ortocentro, baricentro, circuncentro, incentro y recta de Euler','Profesor Sergio Llanos')],
    mas=r'''<p>Busca rosetones o celosías en edificios de la Región (catedral de Murcia, iglesias) e identifica qué polígono regular usan.</p>''',
)
