from svgs import *
from ._fig import tabla


def figs():
    b = ''
    for i in range(3):
        for j in range(5):
            b += f'<rect x="{30 + j * 30}" y="{25 + i * 30}" width="30" height="30" fill="{C2}" fill-opacity=".25" stroke="{MU}"/>'
    b += f'<rect x="30" y="25" width="150" height="90" fill="none" stroke="{C4}" stroke-width="3"/>'
    b += txt(105, 18, '5 cm', C4, 13, 'middle', True) + txt(196, 75, '3 cm', C4, 13, 'start', True)
    b += txt(330, 55, 'Perímetro = 5 + 3 + 5 + 3', C4, 13, 'middle', True) + txt(330, 75, '= 16 cm', C4, 14, 'middle', True)
    b += txt(330, 105, 'Área = 15 cuadraditos', C2, 13, 'middle', True) + txt(330, 125, '= 15 cm²', C2, 14, 'middle', True)
    f1 = svg(440, 140, b, 'Perímetro y área de un rectángulo')
    rows = [('Cubo', '6 caras cuadradas', AC), ('Prisma', '2 bases iguales y caras laterales', C2), ('Pirámide', '1 base y caras triangulares', C3), ('Cilindro', '2 círculos y una superficie curva', C4), ('Esfera', 'toda curva, como un balón', C5), ('Cono', '1 círculo y una punta', C6)]
    f2 = tabla(rows, x2=110, size=15, label='Cuerpos geométricos')
    return [('Borde y superficie', f1, 'El perímetro es la suma de los lados; el área es lo que ocupa por dentro.'),
            ('Figuras con volumen', f2, 'Los poliedros tienen caras planas; los cuerpos redondos tienen alguna superficie curva.')]


T = dict(
    n=11, id='perimetro-cuerpos', titulo='Perímetro, área y cuerpos geométricos', bloque='Geometría', saberes=['C1', 'C2'],
    objetivo='Calcular el perímetro de polígonos, medir áreas contando cuadrados, reconocer cuerpos geométricos y sus elementos y localizar puntos en una cuadrícula.',
    flash=[
        'Perímetro: suma de todos los lados.',
        'Área: superficie que ocupa; se puede contar en cuadraditos.',
        'Poliedros: cubo, prisma, pirámide (caras planas).',
        'Cuerpos redondos: cilindro, cono, esfera.',
        'Elementos de un poliedro: caras, aristas y vértices.',
    ],
    cero=[
        'Para poner una valla alrededor de un huerto necesitas su perímetro.',
        'Para saber cuántas baldosas caben en el suelo, necesitas su área.',
        'Una lata de refresco es un cilindro.',
    ],
    fondo=[
        ('Perímetro', r'''<p>El <b>perímetro</b> es la longitud del borde de una figura: se suman todos sus lados. Un rectángulo de 5 cm por 3 cm tiene un perímetro de 5 + 3 + 5 + 3 = <b>16 cm</b>. En un cuadrado basta con multiplicar un lado por 4.</p>'''),
        ('Área', r'''<p>El <b>área</b> es la superficie que ocupa una figura. Se puede medir contando <b>cuadraditos</b> de 1 cm de lado (cm²): el rectángulo de 5 × 3 tiene <b>15 cm²</b>. En 5.º y 6.º aprenderás fórmulas para más figuras.</p>'''),
        ('Cuerpos geométricos', r'''<p>Los <b>poliedros</b> tienen todas sus caras planas: <b>cubo</b>, <b>prisma</b> y <b>pirámide</b>. Sus elementos son <b>caras</b>, <b>aristas</b> (donde se unen dos caras) y <b>vértices</b> (puntas). Los <b>cuerpos redondos</b> tienen superficies curvas: <b>cilindro</b>, <b>cono</b> y <b>esfera</b>.</p>
<div class="box tip"><b>Idea</b> Un cubo tiene 6 caras, 12 aristas y 8 vértices: compruébalo con un dado.</div>'''),
    ],
    reel='m3p-t11-perimetro', sim=('area', 'Cuenta cuadraditos', 'Elige una figura y cambia sus medidas. La cuadrícula te deja contar los cuadrados del área.'),
    ejemplos=[
        dict(t='Perímetro', enun='Un huerto cuadrado de Lorca mide 12 m de lado. ¿Cuántos metros de valla necesitas?',
             sol='<p>Cuadrado: 4 lados iguales. 4 × 12.</p><p class="sol-ok">48 m de valla.</p>'),
        dict(t='Área', enun='Un rectángulo tiene 6 filas de 4 cuadraditos de 1 cm². ¿Cuál es su área?',
             sol='<p>6 × 4 = 24.</p><p class="sol-ok">24 cm².</p>'),
        dict(t='Cuerpo', enun='¿Qué cuerpo geométrico es un dado? ¿Cuántas caras tiene?',
             sol='<p>Seis caras cuadradas iguales.</p><p class="sol-ok">Un cubo, con 6 caras.</p>'),
    ],
    test=[
        dict(q='El perímetro de un rectángulo de 7 cm y 2 cm es…', o=[
            ('18 cm', True, '7 + 2 + 7 + 2.'),
            ('14 cm', False, 'Eso es el área.'),
            ('9 cm', False, 'Solo dos lados.'),
            ('16 cm', False, 'No.')]),
        dict(q='Una pelota tiene forma de…', o=[
            ('esfera', True, 'Toda curva.'),
            ('cubo', False, 'No.'),
            ('cilindro', False, 'No.'),
            ('pirámide', False, 'No.')]),
        dict(q='Las líneas donde se juntan dos caras de un poliedro son…', o=[
            ('aristas', True, 'Como los bordes de un dado.'),
            ('vértices', False, 'Son las puntas.'),
            ('bases', False, 'No.'),
            ('radios', False, 'No.')]),
        dict(q='El área mide…', o=[
            ('la superficie de dentro', True, 'En cm², m²…'),
            ('el borde', False, 'Eso es el perímetro.'),
            ('el peso', False, 'No.'),
            ('la altura', False, 'No.')]),
    ],
    trucos=['Perímetro = vuelta al borde. Área = relleno.', 'Cuadrado: perímetro = 4 × lado.'],
    errores=['Confundir perímetro y área.', 'Olvidar un lado al sumar el perímetro.', 'Llamar círculo a la esfera.'],
    videos=[('IOgS7r_2QQg', 'Área y perímetro explicados para niños', 'Qué hace Samuel?')],
    mas=r'''<p>Mide el perímetro de tu habitación con una cinta métrica. Busca en casa objetos con forma de cilindro, cubo y esfera.</p>''',
)
