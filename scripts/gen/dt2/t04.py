from svgs import *
from ._fig import circ, pt, poly, math


def _inter(p1, p2, p3, p4):
    """Intersección de las rectas p1p2 y p3p4."""
    x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    a = x1 * y2 - y1 * x2
    b = x3 * y4 - y3 * x4
    return ((a * (x3 - x4) - (x1 - x2) * b) / d, (a * (y3 - y4) - (y1 - y2) * b) / d)


def figs():
    O, ye = (60, 40), 230
    A, A2 = (190, 120), (242, 152)
    B, C = (150, 175), (230, 195)
    def hom(P):
        M = _inter(A, P, (0, ye), (1, ye))
        return _inter(O, P, M, A2)
    B2, C2 = hom(B), hom(C)
    b = line(10, ye, 430, ye, FG, 2) + txt(424, ye - 6, 'eje', FG, 12, 'end', True)
    for P, P2 in ((A, A2), (B, B2), (C, C2)):
        b += line(O[0], O[1], P2[0], P2[1], MU, 1, '3 3')
    for P, Q in ((A, B), (B, C), (A, C)):
        M = _inter(P, Q, (0, ye), (1, ye))
        H = {A: A2, B: B2, C: C2}
        b += line(P[0], P[1], M[0], M[1], C6, .9, '2 3') + line(H[P][0], H[P][1], M[0], M[1], C6, .9, '2 3') + pt(*M, '', C6, r=2.5)
    b += poly([A, B, C], AC, 2, AC, .12) + poly([A2, B2, C2], C4, 2, C4, .12)
    b += pt(*O, 'O (centro)', FG, 8, 4)
    for P, l, c in ((A, 'A', AC), (B, 'B', AC), (C, 'C', AC), (A2, "A′", C4), (B2, "B′", C4), (C2, "C′", C4)):
        b += pt(*P, l, c, 5, -5)
    f1 = svg(440, 250, b, 'Homología de centro O y eje dado que transforma el triángulo ABC en A′B′C′')

    ye2, k = 150, .5
    b = line(10, ye2, 430, ye2, FG, 2) + txt(424, ye2 - 6, 'eje de afinidad', FG, 12, 'end', True)
    cx, cy, r = 215, 150, 90
    b += circ(cx, cy, r, AC, 2) + f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*k}" fill="none" stroke="{C4}" stroke-width="2.4"/>'
    for ang in (60, 120, 35):
        a = math.radians(ang)
        P = (cx + r * math.cos(a), cy - r * math.sin(a))
        P2 = (P[0], ye2 - k * (ye2 - P[1]))
        b += line(P[0], P[1], P[0], ye2, MU, 1, '3 3') + pt(*P, '', AC) + pt(*P2, '', C4)
    b += txt(cx, cy - r - 8, 'circunferencia', AC, 11.5, 'middle', True) + txt(cx + r + 6, cy - r * k - 4, 'elipse afín', C4, 11.5, 'start', True)
    b += txt(215, 268, 'Afinidad ortogonal de razón 1/2: cada punto se acerca al eje a la mitad', FG, 11.5, 'middle')
    f2 = svg(440, 280, b, 'Una circunferencia se transforma por afinidad en una elipse')
    return [('Homología', f1, 'Rectas homólogas se cortan en el eje (puntos verdes); puntos homólogos están alineados con el centro O.'),
            ('Afinidad: de circunferencia a elipse', f2, 'La afinidad es una homología con el centro en el infinito: las rectas que unen puntos afines son paralelas.')]


T = dict(
    n=4, id='homologia', titulo='Homología y afinidad', bloque='Fundamentos geométricos', saberes=['A3'],
    objetivo='Definir homología y afinidad, determinar sus elementos (centro, eje, dirección, rectas límite), construir figuras homólogas y afines y aplicarlas a secciones y a la elipse.',
    flash=[
        'Homología: transformación plana con un centro O y un eje e. Puntos homólogos alineados con O; rectas homólogas se cortan en el eje.',
        'Se define con centro, eje y un par de puntos homólogos (A, A′).',
        'Rectas límite: paralelas al eje; sus puntos se transforman en puntos del infinito.',
        'Afinidad: homología de centro impropio. Las rectas AA′ son paralelas a una dirección; razón k = distancia de A′ al eje / distancia de A.',
        'Aplicaciones: sección de una pirámide (homología) o de un prisma (afinidad) en verdadera magnitud; trazado de la elipse.',
    ],
    cero=[
        'La homología es lo que ocurre con la sombra de un objeto iluminado por una bombilla sobre un plano inclinado: la figura se deforma, pero mantiene ciertos alineamientos.',
        'Si la luz viene del sol (rayos paralelos), la deformación es una afinidad.',
        'En examen te darán el centro, el eje y un par de puntos, y tendrás que transformar un polígono punto a punto.',
    ],
    fondo=[
        ('Homología plana', r'''<p>Una <b>homología</b> es una transformación del plano que cumple: 1) cada punto y su homólogo están alineados con un punto fijo, el <b>centro O</b>; 2) cada recta y su homóloga se cortan en una recta fija, el <b>eje e</b>; los puntos del eje son dobles. Queda determinada por el centro, el eje y un par de puntos homólogos A y A′ (que deben estar alineados con O). Para hallar B′: se une A con B hasta cortar al eje en M; la recta MA′ es la homóloga de AB, y su corte con OB es <b>B′</b>. Si AB es paralela al eje, A′B′ también lo es. Las <b>rectas límite</b> (RL y RL′) son paralelas al eje: los puntos de RL se transforman en puntos del infinito. Cumplen que la distancia de RL al eje es igual a la de O a RL′ (y viceversa). Con ellas se clasifica la imagen de una circunferencia: si no corta a la recta límite, su homóloga es una <b>elipse</b>; si es tangente, una <b>parábola</b>; si la corta, una <b>hipérbola</b>.</p>'''),
        ('Afinidad', r'''<p>Si el centro es un punto del infinito, las rectas que unen puntos homólogos son <b>paralelas</b> a una <b>dirección de afinidad</b>, y la transformación se llama <b>afinidad</b>. Se define con el eje, la dirección y un par de puntos, o con el eje y la <b>razón</b> k (cociente de distancias de A′ y de A al eje medidas en la dirección de afinidad). Si la dirección es perpendicular al eje, la afinidad es <b>ortogonal</b>. La afinidad conserva el paralelismo y la razón entre segmentos paralelos, y transforma una circunferencia en una <b>elipse</b>; los diámetros perpendiculares de la circunferencia se transforman en <b>diámetros conjugados</b> de la elipse.</p>'''),
        ('Aplicación a sistemas de representación', r'''<p>Al seccionar una <b>pirámide</b> por un plano, la base y la sección son figuras homólogas: centro en el vértice de la pirámide y eje en la intersección del plano secante con el plano de la base. En un <b>prisma</b> la relación es una afinidad con dirección la de las aristas laterales. Además, al <b>abatir</b> un plano en diédrico, la proyección horizontal de una figura y su abatimiento son afines (eje: la traza horizontal; dirección: perpendicular a ella). Esto permite obtener la verdadera magnitud de una sección sin construcciones repetidas.</p>
<div class="box trap"><b>Cuidado</b> Antes de transformar, comprueba que A y A′ están alineados con O: si no, la homología está mal definida.</div>'''),
    ],
    reel='d-t4-homologia', sim=('afinidad', 'Taller de afinidad', 'Cambia la razón y la dirección de la afinidad: el simulador transforma un cuadrado y una circunferencia y muestra que el paralelismo se conserva.'),
    ejemplos=[
        dict(t='Construye', enun=r'''<p>Dados O, el eje e y el par A–A′, halla el homólogo de un punto B.</p>''',
             sol=r'''<p>1) Prolonga AB hasta cortar al eje en M (punto doble). 2) Une M con A′: esa recta es la homóloga de AB. 3) Traza la recta OB. 4) <b>B′ = OB ∩ MA′</b>. Si AB es paralela al eje, traza por A′ la paralela al eje y córtala con OB.</p>'''),
        dict(t='Calcula', enun=r'''<p>En una afinidad ortogonal de razón k = −2, un punto A está a 15 mm del eje. ¿Dónde está A′?</p>''',
             sol=r'''<p>En la perpendicular al eje por A, a 2 · 15 = <b>30 mm</b> del eje y al <b>otro lado</b> (razón negativa).</p>'''),
        dict(t='Razona', enun=r'''<p>Una circunferencia corta a la recta límite RL. ¿Qué curva es su homóloga?</p>''',
             sol=r'''<p>Los dos puntos de corte con RL se transforman en puntos del infinito: la curva tiene dos ramas que se van al infinito, es una <b>hipérbola</b>. Las tangentes a la circunferencia en esos puntos se transforman en las asíntotas.</p>'''),
    ],
    test=[
        dict(q='En una homología, las rectas homólogas se cortan en…', o=[('El eje', True, 'Sus puntos son dobles.'), ('El centro', False, 'Por el centro pasan las rectas que unen puntos homólogos.'), ('La recta límite', False, 'No.'), ('El infinito', False, 'No.')]),
        dict(q='Una afinidad es una homología con…', o=[('El centro en el infinito', True, 'Rectas AA′ paralelas.'), ('El eje en el infinito', False, 'Eso sería una homotecia.'), ('Razón 1', False, 'Sería la identidad.'), ('Centro en el eje', False, 'Homología especial.')]),
        dict(q='La afinidad transforma una circunferencia en…', o=[('Una elipse', True, 'O en otra circunferencia si k = 1.'), ('Una hipérbola', False, 'No.'), ('Una parábola', False, 'No.'), ('Una recta', False, 'No.')]),
        dict(q='La sección de un prisma por un plano y su base son…', o=[('Afines', True, 'Dirección: aristas laterales.'), ('Homólogas con centro en el vértice', False, 'Eso es la pirámide.'), ('Iguales siempre', False, 'No.'), ('Inversas', False, 'No.')]),
    ],
    trucos=['Siempre que unas un punto con otro, prolonga hasta el eje: ese punto doble es la clave.', 'Pirámide → homología (centro = vértice). Prisma → afinidad (dirección = aristas).', 'Comprueba el resultado con un tercer punto: tres puntos alineados deben seguir alineados.'],
    errores=['Unir A′ con B en vez de con el punto doble M.', 'Olvidar que el centro de una homología no es doble salvo en homologías especiales.', 'Confundir la recta límite con el eje.'],
    videos=[('exzCwQv5C0Q', 'Ejercicio de homología resuelto', 'Di.Técnico')],
    mas=r'''<p>Fíjate en las sombras de las farolas sobre los toldos del puerto de Cartagena: un foco puntual produce figuras homólogas. El sol, en cambio, produce figuras afines.</p>''',
)
