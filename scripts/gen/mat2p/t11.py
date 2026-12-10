from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('Círculo', 'sin lados, curvo', AC), ('Triángulo', '3 lados', C2), ('Cuadrado', '4 lados iguales', C3), ('Rectángulo', '4 lados: 2 largos y 2 cortos', C4)]
    f1 = tabla(rows, w=400, x2=120, size=15, label='Figuras planas')
    rows2 = [('Cubo', 'como un dado', AC), ('Esfera', 'como una pelota', C2), ('Cilindro', 'como una lata', C3), ('Cono', 'como un cucurucho', C4), ('Prisma', 'como una caja de zapatos', C6)]
    f2 = tabla(rows2, w=400, x2=110, size=15, label='Cuerpos geométricos')
    return [('Formas planas', f1, 'Los lados de una figura se juntan en los vértices.'),
            ('Formas con volumen', f2, 'Los cuerpos que ruedan tienen alguna parte curva.')]


T = dict(
    n=11, id='figuras', titulo='Figuras planas y cuerpos', bloque='Geometría', saberes=['C2'],
    objetivo='Reconocer y nombrar círculos, triángulos, cuadrados y rectángulos, contar sus lados y vértices, y distinguir cubos, esferas, cilindros, conos y prismas en objetos cotidianos.',
    flash=[
        'Figuras planas: círculo, triángulo, cuadrado, rectángulo.',
        'Lados y vértices.',
        'Cuerpos: cubo, esfera, cilindro, cono, prisma.',
        'Los cuerpos redondos ruedan.',
        'Busca formas a tu alrededor.',
    ],
    cero=[
        'Una señal de «ceda el paso» es un triángulo.',
        'Un balón es una esfera.',
        'Una lata de refresco es un cilindro.',
    ],
    fondo=[
        ('Figuras planas', '<p>Las <b>figuras planas</b> se dibujan en el papel. El <b>triángulo</b> tiene 3 lados y 3 vértices; el <b>cuadrado</b>, 4 lados iguales; el <b>rectángulo</b>, 4 lados, dos largos y dos cortos; el <b>círculo</b> no tiene lados: su borde es curvo.</p>'),
        ('Cuerpos geométricos', '<p>Los <b>cuerpos</b> tienen volumen: se pueden coger. El <b>cubo</b> (dado), la <b>esfera</b> (pelota), el <b>cilindro</b> (lata), el <b>cono</b> (cucurucho) y el <b>prisma</b> (caja de zapatos).</p>'),
        ('Formas a nuestro alrededor', '<p>Las ventanas suelen ser rectángulos; las ruedas, círculos; los tejados, triángulos. La esfera, el cilindro y el cono <b>ruedan</b> porque tienen partes curvas.</p>\n<div class="box tip"><b>Busca</b> En la cocina, encuentra un cilindro, un prisma y una esfera.</div>'),
    ],
    reel='m2p-t11-figuras', sim=('poligono', 'Figuras planas', 'Elige una figura y cuenta sus lados y vértices.'),
    ejemplos=[
        dict(t='Lados', enun='¿Cuántos lados tiene un triángulo?',
             sol='<p>Tri = tres.</p><p class="sol-ok">3 lados.</p>'),
        dict(t='Cuerpo', enun='¿Qué cuerpo es un dado?',
             sol='<p>Todas sus caras son cuadrados.</p><p class="sol-ok">Un cubo.</p>'),
        dict(t='Diferencia', enun='¿En qué se diferencian el cuadrado y el rectángulo?',
             sol='<p>Mira los lados.</p><p class="sol-ok">El cuadrado tiene los 4 lados iguales; el rectángulo, 2 largos y 2 cortos.</p>'),
    ],
    test=[
        dict(q='¿Qué figura no tiene lados?', o=[
            ('el círculo', True, 'Es curvo.'),
            ('el triángulo', False, 'Tiene 3.'),
            ('el cuadrado', False, 'Tiene 4.'),
            ('el rectángulo', False, 'Tiene 4.')]),
        dict(q='Un balón es…', o=[
            ('una esfera', True, 'Redondo por todas partes.'),
            ('un cubo', False, 'No.'),
            ('un cono', False, 'No.'),
            ('un prisma', False, 'No.')]),
        dict(q='Un cuadrado tiene…', o=[
            ('4 lados iguales', True, 'Y 4 vértices.'),
            ('3 lados', False, 'Es el triángulo.'),
            ('2 lados', False, 'No existe.'),
            ('5 lados', False, 'Es el pentágono.')]),
        dict(q='¿Qué cuerpo rueda?', o=[
            ('el cilindro', True, 'Tiene una parte curva.'),
            ('el cubo', False, 'No rueda.'),
            ('el prisma', False, 'No rueda.'),
            ('ninguno', False, 'Algunos sí.')]),
    ],
    trucos=['Tri = 3, cuadri = 4.', 'Si rueda, tiene alguna parte curva.'],
    errores=['Llamar «cuadrado» a cualquier figura de 4 lados.', 'Confundir círculo (plano) y esfera (cuerpo).', 'Olvidar contar algún vértice.'],
    videos=[('efCbGeADlb4', 'Figuras planas, líneas y cuerpos geométricos', 'Smile and Learn - Español')],
    mas='<p>Haz un robot con cajas, latas y tapones y di qué cuerpo geométrico es cada pieza.</p>',
)
