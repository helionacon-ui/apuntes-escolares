from svgs import *
from ._fig import pt, poly, tabla, math


def figs():
    V, yb, rb = (210, 25), 235, 120
    L, R = (V[0] - rb, yb), (V[0] + rb, yb)
    b = poly([V, L, R], FG, 2, AC, .06)
    b += line(V[0], V[1], V[0], yb + 8, MU, 1, '6 3 2 3')
    # elipse: plano que corta a todas las generatrices
    e1, e2 = (V[0] - 60, 110), (V[0] + 90, 175)
    b += line(e1[0] - 25, e1[1] - 11, e2[0] + 25, e2[1] + 11, AC, 2.4) + txt(e2[0] + 30, e2[1] + 18, 'elipse', AC, 12, 'start', True)
    # parábola: paralelo a la generatriz izquierda
    p0 = (V[0] + 20, 70)
    p1 = (p0[0] + (L[0] - V[0]) / (L[1] - V[1]) * (yb - p0[1]), yb)
    b += line(p0[0], p0[1], p1[0], p1[1], C4, 2.4)
    b += txt(p0[0] - 6, p0[1] - 4, 'parábola', C4, 12, 'end', True)
    # hipérbola: plano paralelo al eje
    b += line(V[0] + 55, 60, V[0] + 55, yb + 10, C6, 2.4) + txt(V[0] + 60, 56, 'hipérbola', C6, 12, 'start', True)
    b += pt(*V, 'V', FG, 8, 4)
    b += txt(210, 258, 'Alzado de un cono de revolución y tres planos de corte proyectantes', MU, 11, 'middle')
    f1 = svg(430, 266, b, 'Secciones de un cono: elipse, parábola e hipérbola según la inclinación del plano')
    rows = [('Cilindro', 'sección oblicua = elipse; eje menor = diámetro', AC),
            ('Cono', 'elipse, parábola o hipérbola (tema 5)', C4),
            ('Esfera', 'cualquier sección es una circunferencia', C6),
            ('Punto en la superficie', 'por una generatriz o un paralelo', C3),
            ('Desarrollo del cono', 'sector de radio g y ángulo 360°·r/g', C5)]
    f2 = tabla(rows, x2=170, size=11.5, label='Superficies de revolución: secciones y desarrollos')
    return [('Tres cortes de un cono', f1, 'Si el plano corta a todas las generatrices, elipse; paralelo a una, parábola; paralelo a dos (por ejemplo, al eje), hipérbola.'),
            ('Superficies de revolución', f2, 'Para situar puntos sobre conos y cilindros se usan generatrices; sobre la esfera, paralelos.')]


T = dict(
    n=9, id='superficies', titulo='Superficies radiadas y de revolución: cono, cilindro y esfera', bloque='Sistemas de representación', saberes=['B4'],
    objetivo='Representar en diédrico conos, cilindros y esferas, situar puntos en su superficie, hallar secciones planas con su verdadera magnitud y desarrollar conos y cilindros.',
    flash=[
        'Superficie radiada: generada por rectas que pasan por un punto (cono) o son paralelas a una dirección (cilindro).',
        'Puntos sobre cono y cilindro: por generatrices; sobre la esfera: por paralelos (circunferencias horizontales).',
        'Sección de un cilindro por un plano oblicuo: elipse (eje menor = diámetro del cilindro).',
        'Sección de la esfera: siempre una circunferencia; el centro es el pie de la perpendicular desde el centro de la esfera.',
        'Desarrollo del cono recto: sector circular de radio la generatriz g y ángulo θ = 360° · r / g.',
    ],
    cero=[
        'Un cucurucho, una lata y una pelota: tres superficies que aparecen en cualquier pieza técnica.',
        'Para dibujar un punto sobre ellas se usan líneas auxiliares que sí sabemos dibujar: rectas (generatrices) o circunferencias (paralelos).',
        'Cortarlas con un plano da curvas que ya conoces: elipses, parábolas, hipérbolas o circunferencias.',
    ],
    fondo=[
        ('Representación', r'''<p>Un <b>cono recto</b> con base en el PH se representa en planta con una circunferencia (y el vértice en el centro) y en alzado con un triángulo isósceles (contorno aparente). Un <b>cilindro recto</b>: circunferencia y rectángulo. Una <b>esfera</b>: dos circunferencias iguales de radio el de la esfera (ecuador en planta, meridiano principal en alzado). Para situar un punto P de la superficie conocida una proyección: en el cono, se traza la generatriz que pasa por P′ (desde V′) y se lleva al alzado, o el <b>paralelo</b> por P (circunferencia horizontal); en la esfera, el paralelo por P″ (una horizontal en el alzado) se dibuja en planta como circunferencia y P′ está sobre ella.</p>'''),
        ('Secciones planas', r'''<p><b>Cilindro</b>: un plano oblicuo al eje produce una <b>elipse</b>; su eje menor es el diámetro del cilindro y el mayor se ve en la proyección donde el plano es proyectante. <b>Cono</b>: según el ángulo del plano con el eje, <b>elipse</b>, <b>parábola</b> o <b>hipérbola</b>; se obtienen puntos cortando con planos auxiliares horizontales (cada uno da un paralelo y una recta del plano) o con generatrices. Los puntos notables (extremos de los ejes, puntos en los contornos aparentes) deben hallarse con precisión. <b>Esfera</b>: siempre una <b>circunferencia</b>, que en las proyecciones se ve como elipse si el plano es oblicuo. Su verdadera magnitud se obtiene por abatimiento; el radio es √(R² − d²), siendo d la distancia del centro al plano.</p>'''),
        ('Desarrollos', r'''<p>El <b>desarrollo</b> de un cilindro recto es un rectángulo de base 2πr y altura h; el de un cono recto, un <b>sector circular</b> de radio la generatriz g = √(r² + h²) y ángulo <b>θ = 360° · r / g</b>. Para llevar al desarrollo una línea de sección (la «transformada»), se divide la base en partes iguales y se mide la verdadera magnitud de cada tramo de generatriz entre la base y la sección (en el cono, girándola hasta el contorno aparente). Es la base de la calderería y de la fabricación de piezas en chapa.</p>
<div class="box trap"><b>Cuidado</b> En el cono, las longitudes sobre generatrices solo están en verdadera magnitud en las generatrices de contorno: gira las demás antes de medir.</div>'''),
    ],
    reel='d-t9-superficies', sim=('desarrollo', 'Desarrollo del cono', 'Ajusta el radio y la altura de un cono: el simulador calcula la generatriz y el ángulo del sector y dibuja el desarrollo junto al cono.'),
    ejemplos=[
        dict(t='Calcula', enun=r'''<p>Un cono recto tiene r = 30 mm y h = 40 mm. Calcula el ángulo de su desarrollo.</p>''',
             sol=r'''<p>g = √(30² + 40²) = 50 mm. θ = 360° · 30 / 50 = <b>216°</b>. El desarrollo es un sector de radio 50 mm y 216°.</p>'''),
        dict(t='Calcula', enun=r'''<p>Una esfera de radio 50 mm se corta con un plano a 30 mm del centro. ¿Qué radio tiene la sección?</p>''',
             sol=r'''<p>r = √(R² − d²) = √(2500 − 900) = √1600 = <b>40 mm</b>. El centro de la sección es el pie de la perpendicular desde el centro de la esfera al plano.</p>'''),
        dict(t='Construye', enun=r'''<p>Dada P″ sobre la superficie de una esfera, halla P′.</p>''',
             sol=r'''<p>Por P″ traza una horizontal: es el alzado del <b>paralelo</b> que pasa por P. Mide su radio (de P″ al eje vertical, hasta el contorno) y dibuja en planta la circunferencia de ese radio con centro en O′. Baja la línea de referencia desde P″: corta a esa circunferencia en <b>dos puntos</b>; P′ es el visible o el oculto según el enunciado (P delante o detrás).</p>'''),
    ],
    test=[
        dict(q='Un cilindro cortado por un plano oblicuo al eje da…', o=[('Una elipse', True, 'Eje menor = diámetro.'), ('Una hipérbola', False, 'No.'), ('Una parábola', False, 'No.'), ('Siempre una circunferencia', False, 'Solo si el plano es perpendicular al eje.')]),
        dict(q='Para situar puntos en una esfera se usan…', o=[('Paralelos', True, 'Circunferencias horizontales.'), ('Generatrices', False, 'La esfera no tiene.'), ('Asíntotas', False, 'No.'), ('Diagonales', False, 'No.')]),
        dict(q='El ángulo del desarrollo de un cono recto es…', o=[('360° · r / g', True, 'Arco = 2πr.'), ('360° · g / r', False, 'Mayor que 360°.'), ('360° · h / g', False, 'No.'), ('180°', False, 'Solo si g = 2r.')]),
        dict(q='Un plano paralelo al eje de un cono (sin pasar por el vértice) da…', o=[('Una hipérbola', True, 'Paralelo a dos generatrices.'), ('Una elipse', False, 'No.'), ('Una parábola', False, 'No.'), ('Dos rectas', False, 'Solo si pasa por el vértice.')]),
    ],
    trucos=['Primero los puntos notables (contornos, ejes), después los intermedios con planos auxiliares horizontales.', 'Comprueba el desarrollo: el arco debe medir 2πr.', 'En la esfera, un punto puede estar delante o detrás: dos soluciones en planta.'],
    errores=['Medir longitudes de generatrices oblicuas sin girarlas.', 'Dibujar la sección de la esfera como circunferencia en una proyección oblicua.', 'Olvidar la visibilidad de la curva de sección.'],
    videos=[('yBdc9ohvO88', 'Sección de una esfera por un plano oblicuo en diédrico', 'Dibujo Técnico por un Tubo')],
    mas=r'''<p>Los grandes depósitos cilíndricos que se ven en el valle de Escombreras están hechos de chapa curvada: su fabricación parte de desarrollos como los de este tema.</p>''',
)
