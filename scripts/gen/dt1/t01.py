from svgs import *
from ._fig import circ, pt, recta, arco, tabla, math


def figs():
    A, B = (90, 130), (290, 130)
    r = 130
    h = math.sqrt(r * r - 100 * 100)
    P, Q = (190, 130 - h), (190, 130 + h)
    b = line(*A, *B, FG, 2.2) + pt(*A, 'A', FG, -16, -6) + pt(*B, 'B', FG, 6, -6)
    b += arco(*A, r, -50, 50, MU, 1, '4 3') + arco(*B, r, 130, 230, MU, 1, '4 3')
    b += pt(*P, 'P', C4, 8, 4) + pt(*Q, 'Q', C4, 8, 4) + recta(P, Q, 8, AC, 2.2) + pt(190, 130, 'M', AC, 8, 16)
    f1 = svg(380, 260, b, 'Construcción de la mediatriz de un segmento')
    V0 = (70, 210)
    a1, a2 = 0, 50
    L = 260
    p1 = (V0[0] + L * math.cos(math.radians(a1)), V0[1] - L * math.sin(math.radians(a1)))
    p2 = (V0[0] + L * math.cos(math.radians(a2)), V0[1] - L * math.sin(math.radians(a2)))
    r1 = 110
    M1 = (V0[0] + r1, V0[1])
    M2 = (V0[0] + r1 * math.cos(math.radians(a2)), V0[1] - r1 * math.sin(math.radians(a2)))
    bis = (V0[0] + 250 * math.cos(math.radians(25)), V0[1] - 250 * math.sin(math.radians(25)))
    b = line(*V0, *p1, FG, 2.2) + line(*V0, *p2, FG, 2.2) + arco(*V0, r1, -5, 55, MU, 1, '4 3')
    b += pt(*M1, '1', C4, 4, 16) + pt(*M2, '2', C4, -14, -4)
    X = (V0[0] + 2 * r1 * math.cos(math.radians(25)) * math.cos(math.radians(25)), V0[1] - 2 * r1 * math.cos(math.radians(25)) * math.sin(math.radians(25)))
    b += arco(*M1, 80, 60, 120, MU, 1, '4 3') + arco(*M2, 80, -30, 30, MU, 1, '4 3') + line(*V0, *bis, AC, 2.2) + pt(*V0, 'V', FG, -14, 4)
    f2 = svg(360, 240, b, 'Construcción de la bisectriz de un ángulo')
    return [('Mediatriz', f1, 'Todos sus puntos equidistan de A y de B.'),
            ('Bisectriz', f2, 'Todos sus puntos equidistan de los dos lados del ángulo.')]


T = dict(
    n=1, id='trazados', titulo='Trazados fundamentales en el plano', bloque='Fundamentos geométricos', saberes=['A1'],
    objetivo='Trazar con regla y compás paralelas, perpendiculares, mediatrices, bisectrices y ángulos, y entender los lugares geométricos que los definen.',
    flash=[
        'Mediatriz: lugar de los puntos que equidistan de los extremos de un segmento.',
        'Bisectriz: lugar de los puntos que equidistan de los lados de un ángulo.',
        'Circunferencia: lugar de los puntos a igual distancia de un centro.',
        'Perpendicular por un punto: arco que corta la recta y mediatriz de esa cuerda.',
        'Ángulos de 60°, 30°, 90°, 45° con compás, sin transportador.',
    ],
    cero=[
        'Dibujo técnico es dibujar con precisión: regla, escuadra, cartabón y compás.',
        'Casi todos los trazados se basan en arcos de igual radio.',
        'Un lugar geométrico es el conjunto de puntos que cumplen una condición.',
    ],
    fondo=[
        ('Instrumentos y precisión', r'''<p>Se usan escuadra (45°) y cartabón (30° y 60°) para paralelas y perpendiculares, compás para arcos y transportador solo para medir. Las líneas auxiliares se trazan finas; el resultado, más grueso. Combinando escuadra y cartabón se obtienen ángulos de 15°, 75°, 105°…</p>'''),
        ('Mediatriz y perpendiculares', r'''<p><b>Mediatriz</b> de AB: con centro en A y en B y el mismo radio (mayor que la mitad de AB) se trazan dos arcos que se cortan en P y Q; la recta PQ es la mediatriz y pasa por el punto medio M. Para la <b>perpendicular</b> a una recta por un punto, se traza un arco con centro en el punto que corte la recta en dos puntos y se halla la mediatriz de ellos.</p>'''),
        ('Bisectriz y ángulos', r'''<p><b>Bisectriz</b>: con centro en el vértice se traza un arco que corta los lados en 1 y 2; desde 1 y 2, con el mismo radio, dos arcos que se cortan en un punto X; VX es la bisectriz. Con compás: 60° (arco de radio igual al lado), 30° (bisectriz de 60°), 90° (perpendicular), 45° (bisectriz de 90°). Si el vértice queda fuera del papel, se usan paralelas a igual distancia de los lados.</p>'''),
        ('Lugares geométricos', r'''<p>La mediatriz, la bisectriz y la circunferencia son lugares geométricos. Otro importante es el <b>arco capaz</b>: el lugar de los puntos desde los que un segmento se ve con el mismo ángulo. Sirven para resolver problemas: por ejemplo, encontrar un punto que esté a igual distancia de dos pueblos (mediatriz) y a 5 km de un tercero (circunferencia).</p>
<div class="box trap"><b>Cuidado</b> En la mediatriz los dos arcos deben tener el mismo radio; si no, los puntos no equidistan.</div>'''),
    ],
    reel='dt1-t1-trazados', sim=('mediatriz', 'Mediatriz y bisectriz', 'Mueve los puntos y el radio de los arcos: verás cómo se construye la mediatriz y comprobarás que cualquier punto suyo equidista de A y B.'),
    ejemplos=[
        dict(t='Lugar geométrico', enun='Se quiere poner una farola a igual distancia de dos portales A y B. ¿Dónde puede ir?',
             sol=r'''<p class="sol-ok">En cualquier punto de la mediatriz del segmento AB.</p>'''),
        dict(t='Ángulos', enun='¿Cómo trazarías un ángulo de 75° con escuadra y cartabón?',
             sol=r'''<p class="sol-ok">Sumando 45° (escuadra) y 30° (cartabón).</p>'''),
        dict(t='Circunferencia por tres puntos', enun='¿Cómo hallas el centro de la circunferencia que pasa por tres puntos no alineados?',
             sol=r'''<p class="sol-ok">Es el corte de las mediatrices de dos de los segmentos que los unen (equidista de los tres).</p>'''),
    ],
    test=[
        dict(q='La bisectriz equidista de…', o=[('los lados del ángulo', True, 'Lugar geométrico.'), ('los extremos de un segmento', False, 'Mediatriz.'), ('un centro', False, 'Circunferencia.'), ('nada', False, 'No.')]),
        dict(q='Con escuadra y cartabón NO se obtiene directamente…', o=[('20°', True, 'No es combinación de 30, 45, 60, 90.'), ('15°', False, '45 − 30.'), ('75°', False, '45 + 30.'), ('105°', False, '60 + 45.')]),
        dict(q='En la mediatriz, el radio de los arcos debe ser…', o=[('mayor que la mitad del segmento', True, 'Para que se corten.'), ('menor que la mitad', False, 'No se cortarían.'), ('cualquiera', False, 'No.'), ('cero', False, 'No.')]),
        dict(q='El ángulo de 60° con compás se obtiene…', o=[('con un arco de radio igual al lado desde ambos extremos', True, 'Triángulo equilátero.'), ('con la bisectriz de 90°', False, '45°.'), ('con una mediatriz', False, '90°.'), ('no se puede', False, 'Sí.')]),
    ],
    trucos=['Arcos auxiliares finos; resultado grueso.', 'Mismo radio desde los dos extremos.', 'Piensa en lugares geométricos para cada condición.'],
    errores=['Usar radios distintos en la mediatriz.', 'Medir ángulos con transportador cuando se pide construirlos.', 'Borrar las construcciones auxiliares (se valoran).'],
    videos=[('1yWlp91s_tk', 'Mediatriz y bisectriz', 'Raúl Menéndez')],
    mas=r'''<p>Mira un plano de Cartagena: ¿dónde colocarías un punto equidistante del Teatro Romano, el puerto y la Muralla del Mar? Resuélvelo con mediatrices.</p>''',
)
