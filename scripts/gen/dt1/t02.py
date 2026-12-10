from svgs import *
from ._fig import circ, pt, recta, arco, tabla, math


def figs():
    A, B = (40, 200), (330, 200)
    n = 5
    u = (math.cos(math.radians(35)), -math.sin(math.radians(35)))
    s = 45
    b = line(*A, *B, FG, 2.2) + pt(*A, 'A', FG, -6, 18) + pt(*B, 'B', FG, -4, 18)
    Pn = [(A[0] + k * s * u[0], A[1] + k * s * u[1]) for k in range(n + 1)]
    b += line(*A, Pn[-1][0] + 20 * u[0], Pn[-1][1] + 20 * u[1], MU, 1.3)
    b += line(*Pn[-1], *B, C4, 1.6)
    for k in range(1, n + 1):
        b += pt(*Pn[k], str(k), MU, -12, -4, 10.5, 2.5)
        t = k / n
        X = (A[0] + t * (B[0] - A[0]), A[1])
        if k < n:
            b += line(*Pn[k], *X, C4, 1, '4 3') + pt(*X, '', AC, r=3.5)
    f1 = svg(370, 230, b, 'División de un segmento en cinco partes iguales por el teorema de Tales')
    a, c = 160, 90
    O = (40 + (a + c) / 2, 190)
    R = (a + c) / 2
    H = (40 + a, 190)
    h = math.sqrt(a * c)
    b = line(40, 190, 40 + a + c, 190, FG, 2) + arco(*O, R, 0, 180, MU, 1.3)
    b += line(*H, H[0], 190 - h, AC, 2.4) + pt(*H, '', FG) + pt(H[0], 190 - h, 'x', AC, 8, 0)
    b += txt(40 + a / 2, 210, 'a', FG, 13, 'middle', True) + txt(40 + a + c / 2, 210, 'b', FG, 13, 'middle', True)
    b += txt(H[0] + 14, 190 - h / 2, 'x = √(a·b)', AC, 12, 'start', True)
    f2 = svg(340, 225, b, 'Media proporcional de dos segmentos con una semicircunferencia')
    return [('Teorema de Tales', f1, 'Paralelas a la última unión dividen AB en partes iguales.'),
            ('Media proporcional', f2, 'La altura sobre el diámetro cumple x² = a·b.')]


T = dict(
    n=2, id='proporcionalidad', titulo='Proporcionalidad, semejanza y escalas', bloque='Fundamentos geométricos', saberes=['A2'],
    objetivo='Aplicar el teorema de Tales para dividir segmentos, construir cuarta, tercera y media proporcional, reconocer figuras semejantes y trabajar con escalas.',
    flash=[
        'Teorema de Tales: rectas paralelas cortan segmentos proporcionales.',
        'División de un segmento en n partes iguales sin medir.',
        'Cuarta proporcional: a/b = c/x. Media proporcional: x² = a·b.',
        'Figuras semejantes: mismos ángulos y lados proporcionales.',
        'Escala = medida del dibujo / medida real.',
    ],
    cero=[
        'Una foto ampliada es semejante al original: misma forma, distinto tamaño.',
        'Tales permite dividir sin regla graduada.',
        'Los planos y mapas usan escalas.',
    ],
    fondo=[
        ('Teorema de Tales', r'''<p>Si dos rectas son cortadas por varias paralelas, los segmentos determinados en una son proporcionales a los de la otra. Aplicación: para dividir AB en 5 partes iguales se traza por A una semirrecta auxiliar, se llevan 5 segmentos iguales cualesquiera, se une el último punto con B y se trazan paralelas por los demás.</p>'''),
        ('Proporcionales', r'''<p><b>Cuarta proporcional</b> de a, b, c: el segmento x tal que \(a/b = c/x\); se construye con Tales. <b>Tercera proporcional</b>: \(a/b = b/x\). <b>Media proporcional</b>: \(x^2 = a \cdot b\); se obtiene levantando la perpendicular en el punto de unión de a y b hasta la semicircunferencia de diámetro a + b (teorema de la altura).</p>'''),
        ('Semejanza', r'''<p>Dos figuras son <b>semejantes</b> si tienen los ángulos iguales y los lados proporcionales; la razón es la <b>razón de semejanza</b> k. Las áreas están en razón \(k^2\). Dos triángulos son semejantes si tienen dos ángulos iguales. La <b>igualdad</b> es el caso k = 1; se construye por triangulación, por coordenadas o con giros y traslaciones.</p>'''),
        ('Escalas', r'''<p>Escala = dibujo / realidad. De <b>reducción</b> (1:50, 1:100, 1:200 en arquitectura; 1:25 000 en mapas), <b>natural</b> (1:1) y de <b>ampliación</b> (2:1, 5:1 para piezas pequeñas). La escala gráfica es un segmento dividido que permite medir directamente y no se altera si el plano se fotocopia ampliado.</p>
<div class="box trap"><b>Cuidado</b> En 1:50, 1 cm del plano son 50 cm reales; no 50 m.</div>'''),
    ],
    reel='dt1-t2-tales', sim=('thales', 'Divide con Tales', 'Elige en cuántas partes dividir el segmento y el ángulo de la semirrecta auxiliar: el simulador traza las paralelas.'),
    ejemplos=[
        dict(t='Escala', enun='Un edificio del puerto de Cartagena tiene una fachada de 40 m de ancho. ¿Cuánto mide en un plano a 1:200?',
             sol=r'''<p>\(4000 \text{ cm} / 200 = 20\) cm.</p><p class="sol-ok">20 cm.</p>'''),
        dict(t='Media proporcional', enun='Halla gráficamente y comprueba numéricamente la media proporcional de 4 cm y 9 cm.',
             sol=r'''<p>\(x = \sqrt{4 \cdot 9} = 6\) cm.</p><p class="sol-ok">6 cm (altura sobre el diámetro de 13 cm).</p>'''),
        dict(t='Semejanza', enun='Si duplicas los lados de un cuadrado, ¿qué le pasa al área?',
             sol=r'''<p class="sol-ok">Se multiplica por \(2^2 = 4\).</p>'''),
    ],
    test=[
        dict(q='Una escala 2:1 es…', o=[('de ampliación', True, 'El dibujo es el doble.'), ('de reducción', False, 'No.'), ('natural', False, '1:1.'), ('imposible', False, 'No.')]),
        dict(q='La media proporcional de a y b cumple…', o=[('x² = a·b', True, 'Teorema de la altura.'), ('x = a + b', False, 'No.'), ('a/b = c/x', False, 'Cuarta proporcional.'), ('x = a/b', False, 'No.')]),
        dict(q='Si la razón de semejanza es 3, las áreas están en razón…', o=[('9', True, 'k².'), ('3', False, 'Lados.'), ('6', False, 'No.'), ('27', False, 'Volúmenes.')]),
        dict(q='En un plano 1:100, 3 cm equivalen a…', o=[('3 m', True, '300 cm.'), ('30 cm', False, 'No.'), ('30 m', False, 'No.'), ('0,3 m', False, 'No.')]),
    ],
    trucos=['Tales: une el último y traza paralelas.', 'Áreas k², volúmenes k³.', 'Pasa todo a las mismas unidades antes de aplicar la escala.'],
    errores=['Confundir ampliación y reducción.', 'Olvidar elevar al cuadrado para las áreas.', 'Medir en vez de construir.'],
    videos=[('zU4Fd1zwbtc', 'Introducción a las escalas en dibujo técnico', 'Luciapm618')],
    mas=r'''<p>Mide tu habitación y dibuja su planta a escala 1:50 con las puertas y ventanas.</p>''',
)
