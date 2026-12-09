from svgs import *
from ._fig import circ, pt, tabla, math


def figs():
    cx, cy, a, bb = 210, 120, 150, 90
    c = math.sqrt(a * a - bb * bb)
    F1, F2 = (cx - c, cy), (cx + c, cy)
    t = math.radians(60)
    P = (cx + a * math.cos(t), cy - bb * math.sin(t))
    b = f'<ellipse cx="{cx}" cy="{cy}" rx="{a}" ry="{bb}" fill="none" stroke="{AC}" stroke-width="2.4"/>'
    b += line(cx - a - 10, cy, cx + a + 10, cy, MU, 1, '4 3') + line(cx, cy - bb - 10, cx, cy + bb + 10, MU, 1, '4 3')
    b += line(F1[0], F1[1], P[0], P[1], C4, 1.8) + line(F2[0], F2[1], P[0], P[1], C6, 1.8)
    # tangente en P: bisectriz exterior de los radios vectores
    u1 = ((P[0] - F1[0]), (P[1] - F1[1])); n1 = math.hypot(*u1)
    u2 = ((P[0] - F2[0]), (P[1] - F2[1])); n2 = math.hypot(*u2)
    d = (u1[0] / n1 - u2[0] / n2, u1[1] / n1 - u2[1] / n2); nd = math.hypot(*d)
    d = (d[0] / nd, d[1] / nd)
    b += line(P[0] - 90 * d[0], P[1] - 90 * d[1], P[0] + 90 * d[0], P[1] + 90 * d[1], C5, 2) + txt(P[0] + 92 * d[0], P[1] + 92 * d[1] - 6, 'tangente', C5, 11, 'middle', True)
    b += pt(*F1, 'F₁', C4, -6, 16) + pt(*F2, 'F₂', C6, -6, 16) + pt(*P, 'P', FG, 6, -8) + pt(cx, cy, 'O', MU, 4, 14)
    b += txt(cx - a, cy - 6, 'A', FG, 12, 'end', True) + txt(cx + a + 4, cy - 6, 'B', FG, 12, 'start', True)
    b += txt(cx, 238, 'PF₁ + PF₂ = AB = 2a    ·    a² = b² + c²', FG, 12.5, 'middle', True)
    f1 = svg(420, 248, b, 'Elipse: focos, radios vectores desde un punto P y tangente como bisectriz exterior')
    rows = [('Elipse', 'PF₁ + PF₂ = 2a · tangente: bisectriz exterior', AC),
            ('Hipérbola', '|PF₁ − PF₂| = 2a · tangente: bisectriz interior', C4),
            ('Parábola', 'PF = distancia a la directriz · tangente: bisectriz', C6),
            ('Circunf. focal', 'centro F, radio 2a: simétricos de F′ respecto a tangentes', C3),
            ('Circunf. principal', 'centro O, radio a: pies de perpendiculares desde F', C5)]
    f2 = tabla(rows, x2=150, size=11.5, label='Definiciones y propiedades de las cónicas')
    return [('La elipse por sus focos', f1, 'La suma de distancias a los focos es constante. La tangente forma ángulos iguales con los radios vectores.'),
            ('Las tres cónicas', f2, 'Circunferencias focal y principal: la clave para trazar tangentes desde un punto o paralelas a una dirección.')]


T = dict(
    n=5, id='conicas', titulo='Curvas cónicas: elipse, hipérbola y parábola', bloque='Fundamentos geométricos', saberes=['A4'],
    objetivo='Definir las cónicas como lugares geométricos y como secciones de un cono, identificar sus elementos, trazarlas y resolver tangentes con las circunferencias focal y principal.',
    flash=[
        'Elipse: PF₁ + PF₂ = 2a. Elementos: ejes 2a y 2b, distancia focal 2c, con a² = b² + c².',
        'Hipérbola: |PF₁ − PF₂| = 2a; c² = a² + b²; asíntotas.',
        'Parábola: PF = d(P, directriz); el vértice es el punto medio entre foco y directriz.',
        'Circunferencia focal (centro un foco, radio 2a) y principal (centro O, radio a; en la parábola, la tangente en el vértice).',
        'Tangente en un punto: bisectriz de los radios vectores (exterior en elipse, interior en hipérbola).',
    ],
    cero=[
        'Si cortas un cono de helado con un cuchillo, según el ángulo del corte obtienes una elipse, una parábola o una hipérbola.',
        'Las tres curvas se pueden definir con distancias a puntos fijos (focos), como hace el jardinero que dibuja una elipse con una cuerda y dos estacas.',
        'Aparecen en órbitas de planetas, antenas parabólicas y faros de coche.',
    ],
    fondo=[
        ('Secciones de un cono', r'''<p>Al cortar una superficie cónica de revolución por un plano que no pasa por el vértice: si el plano corta a todas las generatrices se obtiene una <b>elipse</b> (la circunferencia es el caso perpendicular al eje); si es paralelo a una sola generatriz, una <b>parábola</b>; si es paralelo a dos generatrices, una <b>hipérbola</b>. El <b>teorema de Dandelin</b> lo justifica: las esferas inscritas en el cono y tangentes al plano lo tocan precisamente en los focos.</p>'''),
        ('Definiciones y elementos', r'''<p><b>Elipse</b>: lugar de los puntos cuya suma de distancias a los focos F₁ y F₂ es constante e igual al eje mayor 2a. Eje menor 2b, distancia focal 2c, con <b>a² = b² + c²</b>; desde un extremo del eje menor, la distancia a cada foco es a. Excentricidad e = c/a &lt; 1. <b>Hipérbola</b>: diferencia de distancias constante = 2a (eje real); <b>c² = a² + b²</b>; asíntotas que pasan por el centro con pendiente ±b/a; e &gt; 1. <b>Parábola</b>: puntos que equidistan del foco F y de la directriz d; e = 1; el vértice V está en el punto medio de la perpendicular desde F a d; el parámetro p es la distancia de F a d. Trazados por puntos: la elipse por el método de los radios vectores (tomar segmentos r y 2a − r desde cada foco) o por afinidad de la circunferencia principal; la parábola con circunferencias de centro F y paralelas a d a la misma distancia.</p>'''),
        ('Tangentes', r'''<p>La tangente en un punto P de la <b>elipse</b> es la <b>bisectriz exterior</b> del ángulo de los radios vectores; en la <b>hipérbola</b>, la <b>bisectriz interior</b>; en la <b>parábola</b>, la bisectriz del ángulo formado por PF y la perpendicular a la directriz. Dos lugares ayudan para las tangentes desde un punto exterior o paralelas a una dirección: la <b>circunferencia focal</b> (centro en un foco y radio 2a), lugar de los simétricos del otro foco respecto de las tangentes; y la <b>circunferencia principal</b> (centro O y radio a), lugar de los pies de las perpendiculares desde los focos a las tangentes. En la parábola, la focal se convierte en la directriz y la principal en la tangente en el vértice. Ejemplo: tangentes desde P a una elipse: circunferencia de centro P y radio PF₂ corta a la focal de F₁ en dos puntos M; las mediatrices de F₂M son las tangentes y el punto de tangencia está en la recta F₁M.</p>
<div class="box trap"><b>Cuidado</b> En la elipse la distancia de un extremo del eje menor a un foco es a, no c: así se hallan los focos con compás.</div>'''),
    ],
    reel='d-t5-conicas', sim=('conicas', 'Generador de cónicas', 'Ajusta a y c y elige elipse o hipérbola; mueve un punto por la curva y comprueba la suma o la diferencia de sus distancias a los focos.'),
    ejemplos=[
        dict(t='Calcula', enun=r'''<p>Una elipse tiene ejes 2a = 100 mm y 2b = 60 mm. Halla la distancia focal y la excentricidad.</p>''',
             sol=r'''<p>c = √(a² − b²) = √(2500 − 900) = √1600 = 40 mm. Distancia focal 2c = <b>80 mm</b>. Excentricidad e = c/a = 40/50 = <b>0,8</b>. Para hallar los focos con compás: centro en un extremo del eje menor y radio a = 50 mm, corta al eje mayor.</p>'''),
        dict(t='Construye', enun=r'''<p>Traza la tangente a una parábola en un punto P.</p>''',
             sol=r'''<p>1) Une P con el foco F. 2) Traza por P la perpendicular a la directriz, con pie D. 3) La tangente es la <b>bisectriz</b> del ángulo FPD (equivale a la mediatriz de FD, porque PF = PD). La normal es su perpendicular por P.</p>'''),
        dict(t='Razona', enun=r'''<p>¿Por qué una antena parabólica concentra la señal en el foco?</p>''',
             sol=r'''<p>Por la propiedad de la tangente: los rayos paralelos al eje forman con la tangente el mismo ángulo que la recta que va al foco. Al reflejarse, todos pasan por <b>F</b>, donde se coloca el receptor.</p>'''),
    ],
    test=[
        dict(q='En una elipse, a² =…', o=[('b² + c²', True, 'a es la hipotenusa.'), ('b² − c²', False, 'No.'), ('c² − b²', False, 'Eso sería b² en la hipérbola.'), ('2bc', False, 'No.')]),
        dict(q='La tangente a la hipérbola en P es…', o=[('La bisectriz interior de los radios vectores', True, 'En la elipse es la exterior.'), ('La exterior', False, 'Eso es la elipse.'), ('Perpendicular al eje', False, 'Solo en el vértice.'), ('La asíntota', False, 'No.')]),
        dict(q='Un plano paralelo a una sola generatriz del cono produce…', o=[('Una parábola', True, 'e = 1.'), ('Una elipse', False, 'Corta a todas las generatrices.'), ('Una hipérbola', False, 'Paralelo a dos.'), ('Una circunferencia', False, 'Perpendicular al eje.')]),
        dict(q='La circunferencia principal de la elipse tiene…', o=[('Centro O y radio a', True, 'Pies de las perpendiculares desde los focos.'), ('Centro F y radio 2a', False, 'Esa es la focal.'), ('Centro O y radio c', False, 'No.'), ('Centro O y radio b', False, 'No.')]),
    ],
    trucos=['Focos de la elipse: compás en el extremo del eje menor con radio a.', 'Focal = simétricos de un foco; principal = pies de perpendiculares: memoriza la pareja.', 'En la parábola, la directriz hace de focal y la tangente en el vértice de principal.'],
    errores=['Usar la bisectriz interior en la elipse.', 'Confundir a² = b² + c² (elipse) con c² = a² + b² (hipérbola).', 'Dibujar la elipse a mano alzada sin suficientes puntos.'],
    videos=[('NlrlTqZs40w', 'Recta tangente a una elipse desde un punto exterior', 'Dibujo Técnico, Miguel Fernández')],
    mas=r'''<p>Las órbitas de los planetas son elipses con el Sol en un foco (primera ley de Kepler). Puedes verlo en la simulación «Gravedad y órbitas» de <a href="https://phet.colorado.edu/es/" rel="noopener" target="_blank">PhET</a>.</p>''',
)
