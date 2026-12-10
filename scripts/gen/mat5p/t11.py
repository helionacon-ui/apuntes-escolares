from svgs import *
from ._fig import rejilla


def figs():
    f1 = rejilla(['caras', 'aristas', 'vértices'], [('cubo', ['6', '12', '8']), ('prisma triangular', ['5', '9', '6']), ('pirámide cuadrada', ['5', '8', '5']),
                                                    ('cilindro', ['2 + curva', '—', '—']), ('cono', ['1 + curva', '—', '1 (cúspide)']), ('esfera', ['curva', '—', '—'])],
                 w0=150, cw=92, rh=30, size=15, label='Cuerpos geométricos')
    P = Plot(300, 240, (0, 8), (0, 6), 30)
    P.axes([1, 2, 3, 4, 5, 6, 7, 8], [1, 2, 3, 4, 5, 6])
    b = P.render('Coordenadas')
    pts = [(2, 3, 'A', AC), (6, 1, 'B', C4), (5, 5, 'C', C6)]
    extra = ''
    for x, y, n, c in pts:
        extra += f'<circle cx="{P.X(x):.1f}" cy="{P.Y(y):.1f}" r="5" fill="{c}"/>' + txt(P.X(x) + 8, P.Y(y) - 8, f'{n}({x}, {y})', c, 13, 'start', True)
    f2 = b.replace('</svg>', extra + '</svg>')
    return [('Caras, aristas y vértices', f1, 'En los poliedros se cumple: caras + vértices = aristas + 2. En el cubo, 6 + 8 = 12 + 2.'),
            ('Primero la x, luego la y', f2, 'A(2, 3): dos pasos a la derecha y tres hacia arriba.')]


T = dict(
    n=11, id='cuerpos', titulo='Cuerpos geométricos, volumen y coordenadas', bloque='Geometría', saberes=['C2'],
    objetivo='Reconocer poliedros y cuerpos redondos y sus elementos, calcular el volumen de un ortoedro, situar puntos con coordenadas y reconocer traslaciones, giros y simetrías.',
    flash=[
        'Poliedros: caras planas (prismas, pirámides). Cuerpos redondos: cilindro, cono, esfera.',
        'Volumen del ortoedro (caja) = largo × ancho × alto.',
        '1 dm³ = 1 litro.',
        'Coordenadas (x, y): primero horizontal, luego vertical.',
        'Simetría: una mitad es el reflejo de la otra en un espejo.',
    ],
    cero=[
        'Una lata de refresco es un cilindro; un dado, un cubo.',
        'Para saber cuántos cubitos caben en una caja, calcula su volumen.',
        'En el juego de hundir la flota usas coordenadas: B4, C7…',
    ],
    fondo=[
        ('Poliedros y cuerpos redondos', r'''<p>Un <b>poliedro</b> tiene todas sus caras planas. Sus elementos son <b>caras</b>, <b>aristas</b> (donde se juntan dos caras) y <b>vértices</b> (las esquinas).</p>
<ul><li><b>Prisma</b>: dos bases iguales y caras laterales rectangulares.</li><li><b>Pirámide</b>: una base y caras triangulares que se unen en un vértice.</li></ul>
<p>Los <b>cuerpos redondos</b> tienen alguna superficie curva: cilindro, cono y esfera.</p>'''),
        ('Volumen', r'''<p>El <b>volumen</b> es el espacio que ocupa un cuerpo. Se mide en unidades cúbicas: cm³, dm³, m³.</p>
<p>En una caja de 5 cm × 3 cm × 2 cm caben 5 × 3 × 2 = <b>30 cubitos</b> de 1 cm³.</p>
<div class="box key"><b>Idea clave</b> 1 dm³ = 1 L. Un brik de leche de 1 L ocupa más o menos un cubo de 10 cm de lado.</div>'''),
        ('Coordenadas', r'''<p>Dos rectas numeradas, una horizontal (eje <b>x</b>) y otra vertical (eje <b>y</b>), permiten situar cualquier punto con dos números: sus <b>coordenadas</b>.</p>
<p>El punto (4, 2) está 4 unidades a la derecha y 2 hacia arriba del origen (0, 0).</p>
<div class="box trap"><b>Cuidado</b> (4, 2) y (2, 4) son puntos distintos: el orden importa.</div>'''),
        ('Movimientos en el plano', r'''<ul><li><b>Traslación</b>: la figura se desliza sin girar.</li><li><b>Giro</b>: la figura da vueltas alrededor de un punto.</li><li><b>Simetría</b>: la figura se refleja como en un espejo respecto a una recta, el <b>eje de simetría</b>.</li></ul>
<p>Muchas fachadas, como la del Palacio Consistorial de Cartagena, son casi simétricas.</p>'''),
    ],
    reel='m5p-t11-cuerpos', sim=('tesoro', 'Busca el tesoro', 'Escribe las coordenadas donde crees que está el tesoro. Las pistas te dicen hacia dónde moverte.'),
    ejemplos=[
        dict(t='Volumen', enun='Una pecera mide 50 cm de largo, 30 cm de ancho y 40 cm de alto. ¿Cuántos litros caben?',
             sol='<p>50 × 30 × 40 = 60 000 cm³ = 60 dm³.</p><p class="sol-ok">60 litros.</p>'),
        dict(t='Elementos', enun='¿Cuántas caras, aristas y vértices tiene una pirámide de base pentagonal?',
             sol='<p>Base (1) + 5 triángulos = 6 caras. 5 aristas de la base + 5 laterales. 5 vértices de la base + la cúspide.</p><p class="sol-ok">6 caras, 10 aristas y 6 vértices.</p>'),
        dict(t='Coordenadas', enun='Desde el punto (1, 2) avanzas 3 a la derecha y 4 hacia arriba. ¿Dónde llegas?',
             sol='<p>x: 1 + 3; y: 2 + 4.</p><p class="sol-ok">(4, 6).</p>'),
    ],
    test=[
        dict(q='¿Cuál es un cuerpo redondo?', o=[
            ('el cono', True, 'Tiene una superficie curva.'),
            ('el cubo', False, 'Es un poliedro.'),
            ('la pirámide', False, 'Es un poliedro.'),
            ('el prisma', False, 'Es un poliedro.')]),
        dict(q='El volumen de una caja de 4 × 3 × 2 cm es…', o=[
            ('24 cm³', True, '4 × 3 × 2.'),
            ('9 cm³', False, 'Has sumado.'),
            ('12 cm³', False, 'Falta la altura.'),
            ('24 cm²', False, 'El volumen va en cm³.')]),
        dict(q='¿Cuántas aristas tiene un cubo?', o=[
            ('12', True, '4 arriba, 4 abajo y 4 verticales.'),
            ('6', False, 'Esas son las caras.'),
            ('8', False, 'Esos son los vértices.'),
            ('4', False, 'No.')]),
        dict(q='En el punto (5, 2), el 5 indica…', o=[
            ('los pasos hacia la derecha', True, 'La x va primero.'),
            ('los pasos hacia arriba', False, 'Esa es la y.'),
            ('la distancia al origen', False, 'No.'),
            ('el número de puntos', False, 'No.')]),
    ],
    trucos=['Para las coordenadas: «primero ando por el pasillo, luego subo la escalera».', 'Construye cuerpos con plastilina y palillos para contar aristas.'],
    errores=['Cambiar el orden de las coordenadas.', 'Confundir área (cm²) y volumen (cm³).', 'Contar dos veces la misma arista.'],
    videos=[('efCbGeADlb4', 'Figuras planas, líneas y cuerpos geométricos', 'Smile and Learn - Español')],
    mas=r'''<p>Dibuja en papel cuadriculado el desarrollo de un cubo, recórtalo y móntalo. En ESO calcularás el volumen de cilindros, conos y esferas.</p>''',
)
