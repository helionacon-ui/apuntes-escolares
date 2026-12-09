from svgs import *
from ._fig import pt, lt, tabla, math


def _inter(p1, p2, p3, p4):
    x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    a = x1 * y2 - y1 * x2
    b = x3 * y4 - y3 * x4
    return ((a * (x3 - x4) - (x1 - x2) * b) / d, (a * (y3 - y4) - (y1 - y2) * b) / d)


def figs():
    y0 = 130
    Pa, Pb = (70, y0), (330, y0)
    a1, a2 = (Pa, (260, 240)), (Pa, (250, 15))
    b1, b2 = (Pb, (130, 245)), (Pb, (150, 20))
    H1 = _inter(*a1, *b1)
    V2 = _inter(*a2, *b2)
    H2, V1 = (H1[0], y0), (V2[0], y0)
    b = lt(20, 400, y0)
    b += line(*a1[0], *a1[1], AC, 1.8) + line(*a2[0], *a2[1], AC, 1.8) + txt(a1[1][0] + 4, a1[1][1], 'α₁', AC, 13, 'start', True) + txt(a2[1][0] + 4, a2[1][1] + 4, 'α₂', AC, 13, 'start', True)
    b += line(*b1[0], *b1[1], C4, 1.8) + line(*b2[0], *b2[1], C4, 1.8) + txt(b1[1][0] - 6, b1[1][1], 'β₁', C4, 13, 'end', True) + txt(b2[1][0] - 6, b2[1][1] + 4, 'β₂', C4, 13, 'end', True)
    b += line(*H1, *H2, MU, .9, '2 3') + line(*V2, *V1, MU, .9, '2 3')
    b += line(*H1, *V1, C5, 2.6) + line(*H2, *V2, C5, 2.6)
    b += pt(*H1, "H′", C5, 6, 14) + pt(*H2, "H″", C5, 4, -6) + pt(*V2, "V″", C5, 6, -4) + pt(*V1, "V′", C5, 4, 16)
    b += txt(*(((H1[0] + V1[0]) / 2 + 14, (H1[1] + V1[1]) / 2)), "r′", C5, 13, 'start', True) + txt(*(((H2[0] + V2[0]) / 2 + 12, (H2[1] + V2[1]) / 2)), "r″", C5, 13, 'start', True)
    f1 = svg(420, 255, b, 'Intersección de dos planos α y β en diédrico: la recta r se obtiene uniendo los cortes de sus trazas')
    rows = [('Recta ⊥ plano', 'r′ ⊥ α₁ y r″ ⊥ α₂', AC), ('Plano ⊥ recta', 'trazas perpendiculares a las proyecciones', C4),
            ('Rectas paralelas', 'proyecciones paralelas del mismo nombre', C6), ('Planos paralelos', 'trazas del mismo nombre paralelas', C3),
            ('Distancia punto-plano', 'recta ⊥, intersección y verdadera magnitud', C5), ('Distancia punto-recta', 'plano ⊥ por el punto e intersección', MU)]
    f2 = tabla(rows, x2=170, size=11.5, label='Paralelismo, perpendicularidad y distancias en sistema diédrico')
    return [('Intersección de planos', f1, 'H = α₁ ∩ β₁ es un punto de r en el PH; V = α₂ ∩ β₂, en el PV. Uniendo sus proyecciones se obtiene la recta r.'),
            ('Reglas básicas', f2, 'El teorema de las tres perpendiculares permite ver la perpendicularidad recta-plano directamente en las trazas.')]


T = dict(
    n=7, id='diedrico-relaciones', titulo='Sistema diédrico II: intersecciones, paralelismo, perpendicularidad y distancias', bloque='Sistemas de representación', saberes=['B2'],
    objetivo='Resolver en diédrico intersecciones de planos y de recta con plano, aplicar paralelismo y perpendicularidad y calcular distancias entre puntos, rectas y planos.',
    flash=[
        'Intersección de dos planos: une el punto α₁ ∩ β₁ (traza H) con α₂ ∩ β₂ (traza V).',
        'Intersección recta-plano: plano auxiliar proyectante que contenga a la recta; su intersección con el dado corta a la recta en el punto buscado.',
        'Paralelismo: rectas con proyecciones paralelas; planos con trazas paralelas.',
        'Recta perpendicular a un plano: r′ ⊥ α₁ y r″ ⊥ α₂.',
        'Distancias: siempre se reducen a hallar un segmento perpendicular y su verdadera magnitud.',
    ],
    cero=[
        'Dos paredes se cortan en una arista; una columna atraviesa el suelo en un punto. Esas intersecciones hay que dibujarlas en planta y alzado.',
        'En diédrico, los planos se representan por sus «huellas» en el suelo y en la pared del fondo: las trazas.',
        'Con unas pocas reglas (intersecciones, paralelismo y perpendicularidad) se resuelven casi todos los problemas métricos.',
    ],
    fondo=[
        ('Intersecciones', r'''<p><b>Plano con plano</b>: la recta común pasa por el punto donde se cortan las trazas horizontales (H, con H″ en la LT) y por el punto donde se cortan las verticales (V, con V′ en la LT). Si las trazas de un nombre no se cortan en el dibujo, se usa un plano auxiliar (horizontal o frontal) que corte a ambos. <b>Recta con plano</b>: se hace pasar por la recta un <b>plano proyectante</b> (por ejemplo, vertical: su traza horizontal coincide con r′); se halla la intersección i de ese plano con el dado; el punto común I es el corte de i con r. Hay que estudiar después la <b>visibilidad</b>: la parte de la recta oculta por el plano se dibuja discontinua.</p>'''),
        ('Paralelismo y perpendicularidad', r'''<p>Dos rectas paralelas tienen sus proyecciones del mismo nombre paralelas. Dos planos paralelos tienen sus trazas del mismo nombre paralelas. Una recta es paralela a un plano si es paralela a alguna recta de ese plano. Por el <b>teorema de las tres perpendiculares</b>, una recta es <b>perpendicular a un plano</b> si sus proyecciones son perpendiculares a las trazas del mismo nombre: <b>r′ ⊥ α₁</b> y <b>r″ ⊥ α₂</b>. Para trazar el plano perpendicular a una recta por un punto P, se usa una recta horizontal del plano (su proyección horizontal es perpendicular a r′) que pase por P; su traza vertical da un punto de α₂.</p>'''),
        ('Distancias', r'''<p><b>Entre dos puntos</b>: verdadera magnitud del segmento (triángulo, giro o cambio de plano). <b>De un punto a un plano</b>: recta perpendicular por el punto, intersección con el plano y verdadera magnitud del segmento. <b>De un punto a una recta</b>: plano perpendicular a la recta por el punto; su intersección con la recta es el pie de la perpendicular. <b>Entre planos paralelos</b>: una perpendicular común y sus dos puntos de corte. <b>Entre rectas que se cruzan</b>: con cambios de plano se pone una de ellas de punta; la distancia aparece en verdadera magnitud como perpendicular desde ese punto a la otra proyección.</p>
<div class="box trap"><b>Cuidado</b> La perpendicularidad recta-plano se ve en las trazas, pero dos rectas perpendiculares en el espacio en general no tienen proyecciones perpendiculares.</div>'''),
    ],
    reel='d-t7-intersecciones', sim=('planos', 'Cortador de planos', 'Mueve las trazas de dos planos: el simulador halla los puntos H y V y dibuja las proyecciones de la recta de intersección.'),
    ejemplos=[
        dict(t='Construye', enun=r'''<p>Halla la intersección de una recta r con un plano α.</p>''',
             sol=r'''<p>1) Por r traza el plano proyectante vertical β: β₁ coincide con r′ y β₂ es perpendicular a la LT. 2) Halla la recta i = α ∩ β uniendo los cortes de las trazas. 3) En el alzado, i″ corta a r″ en I″. 4) Baja la línea de referencia hasta r′: I′. 5) Estudia la visibilidad.</p>'''),
        dict(t='Construye', enun=r'''<p>Traza por un punto P la recta perpendicular a un plano α.</p>''',
             sol=r'''<p>Por P′ traza la perpendicular a α₁: es r′. Por P″ traza la perpendicular a α₂: es r″. Para la distancia de P a α: halla el pie I = r ∩ α (como en el ejemplo anterior) y la verdadera magnitud de PI.</p>'''),
        dict(t='Calcula', enun=r'''<p>Un plano horizontal tiene cota 40 mm y un punto P tiene cota 75 mm. ¿Cuál es su distancia?</p>''',
             sol=r'''<p>La perpendicular es vertical y se ve en verdadera magnitud en el alzado: 75 − 40 = <b>35 mm</b>. Los planos en posición particular simplifican mucho: por eso se buscan con cambios de plano.</p>'''),
    ],
    test=[
        dict(q='Si r es perpendicular a α, entonces…', o=[('r′ ⊥ α₁ y r″ ⊥ α₂', True, 'Tres perpendiculares.'), ('r′ ∥ α₁', False, 'No.'), ('r′ ⊥ α₂', False, 'Mezcla nombres.'), ('r pasa por la LT', False, 'No.')]),
        dict(q='Dos planos paralelos tienen…', o=[('Trazas del mismo nombre paralelas', True, 'Ambas.'), ('Trazas perpendiculares', False, 'No.'), ('La misma traza vertical', False, 'Entonces coincidirían.'), ('Trazas que se cortan en la LT', False, 'No necesariamente.')]),
        dict(q='Para cortar una recta con un plano se usa…', o=[('Un plano proyectante auxiliar que contenga la recta', True, 'Método general.'), ('Un abatimiento', False, 'No es necesario.'), ('Una inversión', False, 'No.'), ('La LT', False, 'No.')]),
        dict(q='H″ (proyección vertical de la traza horizontal) está…', o=[('En la LT', True, 'Su cota es 0.'), ('Sobre α₂', False, 'No.'), ('En el infinito', False, 'No.'), ('Por encima de la LT', False, 'No.')]),
    ],
    trucos=['Toda intersección se reduce a «planos auxiliares cómodos»: horizontales, frontales o proyectantes.', 'Escribe al lado de cada traza su nombre: evita mezclar α₁ con β₂.', 'Distancias: piensa primero en el espacio qué perpendicular necesitas, luego dibuja.'],
    errores=['Unir H′ con V″ (proyecciones de distinto nombre).', 'No estudiar la visibilidad.', 'Creer que rectas perpendiculares se proyectan siempre perpendiculares.'],
    videos=[('aTDJjkPgjm8', 'Intersección de recta y plano en sistema diédrico', 'EDUCALE . COM')],
    mas=r'''<p>Construye en <a href="https://www.geogebra.org/3d" rel="noopener" target="_blank">GeoGebra 3D</a> dos planos y su recta de intersección; después proyecta todo sobre los planos coordenados para comparar con el diédrico.</p>''',
)
