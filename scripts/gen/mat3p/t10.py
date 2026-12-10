from svgs import *
from ._fig import tabla


def figs():
    rows = [('Triángulo', '3 lados', AC), ('Cuadrilátero', '4 lados', C2), ('Pentágono', '5 lados', C3), ('Hexágono', '6 lados', C4), ('Octógono', '8 lados', C5)]
    f1 = tabla(rows, x2=140, size=15, label='Polígonos por sus lados')
    b = f'<circle cx="110" cy="90" r="70" fill="{C2}" fill-opacity=".2" stroke="{FG}" stroke-width="2.5"/>'
    b += f'<circle cx="110" cy="90" r="4" fill="{FG}"/>' + line(110, 90, 180, 90, C4, 2.5) + line(40, 90, 180, 90, AC, 1.5)
    b += txt(145, 82, 'radio', C4, 13, 'middle', True) + txt(75, 108, 'diámetro', AC, 13, 'middle', True) + txt(110, 78, 'centro', FG, 12)
    b += txt(290, 60, 'circunferencia: la línea', FG, 13) + txt(290, 85, 'círculo: la superficie', FG, 13) + txt(290, 120, 'diámetro = 2 × radio', AC, 14, 'middle', True)
    f2 = svg(400, 175, b, 'Circunferencia y círculo')
    return [('Figuras de lados rectos', f1, 'Un polígono es una figura plana cerrada con lados rectos.'),
            ('Figuras redondas', f2, 'Un compás dibuja circunferencias perfectas.')]


T = dict(
    n=10, id='poligonos', titulo='Polígonos, circunferencia y círculo', bloque='Geometría', saberes=['C1'],
    objetivo='Reconocer y clasificar polígonos por el número de lados, distinguir los elementos de un polígono, clasificar triángulos y cuadriláteros y diferenciar circunferencia y círculo.',
    flash=[
        'Polígono: figura plana cerrada de lados rectos.',
        'Elementos: lados, vértices y ángulos.',
        'Triángulos: equilátero, isósceles, escaleno.',
        'Cuadriláteros: cuadrado, rectángulo, rombo, romboide, trapecio.',
        'Circunferencia = línea; círculo = superficie.',
    ],
    cero=[
        'Una señal de STOP es un octógono.',
        'Las baldosas de muchos patios son cuadrados o hexágonos.',
        'Una rueda tiene forma de circunferencia.',
    ],
    fondo=[
        ('Polígonos', r'''<p>Un <b>polígono</b> es una figura plana y cerrada formada por <b>lados</b> rectos. Los puntos donde se unen los lados son los <b>vértices</b>. Se nombran por el número de lados: triángulo (3), cuadrilátero (4), pentágono (5), hexágono (6), octógono (8). Si todos los lados y ángulos son iguales, es <b>regular</b>.</p>'''),
        ('Triángulos y cuadriláteros', r'''<p>Por sus lados, un triángulo es <b>equilátero</b> (3 iguales), <b>isósceles</b> (2 iguales) o <b>escaleno</b> (ninguno igual). Entre los cuadriláteros están el <b>cuadrado</b> (4 lados iguales y 4 ángulos rectos), el <b>rectángulo</b> (4 ángulos rectos), el <b>rombo</b> (4 lados iguales), el <b>romboide</b> y el <b>trapecio</b> (solo dos lados paralelos).</p>'''),
        ('Circunferencia y círculo', r'''<p>La <b>circunferencia</b> es la línea curva cerrada cuyos puntos están a la misma distancia del <b>centro</b>. El <b>círculo</b> es la superficie que queda dentro. El <b>radio</b> va del centro a la circunferencia; el <b>diámetro</b> la cruza pasando por el centro y mide el doble del radio.</p>
<div class="box tip"><b>Idea</b> Dibuja circunferencias con un compás, con cuidado con la punta.</div>'''),
    ],
    reel='m3p-t10-poligonos', sim=('poligono', 'Polígonos regulares', 'Cambia el número de lados y mira cómo se llama el polígono.'),
    ejemplos=[
        dict(t='Nombrar', enun='Una figura tiene 6 lados iguales. ¿Cómo se llama?',
             sol='<p>6 lados: hexágono; iguales: regular.</p><p class="sol-ok">Hexágono regular.</p>'),
        dict(t='Triángulo', enun='Un triángulo mide 5 cm, 5 cm y 3 cm. ¿De qué tipo es?',
             sol='<p>Tiene dos lados iguales.</p><p class="sol-ok">Isósceles.</p>'),
        dict(t='Radio', enun='Una rueda tiene 30 cm de diámetro. ¿Cuánto mide su radio?',
             sol='<p>El radio es la mitad del diámetro.</p><p class="sol-ok">15 cm.</p>'),
    ],
    test=[
        dict(q='Un pentágono tiene…', o=[
            ('5 lados', True, 'Penta = cinco.'),
            ('6 lados', False, 'Es el hexágono.'),
            ('4 lados', False, 'Es el cuadrilátero.'),
            ('8 lados', False, 'Es el octógono.')]),
        dict(q='Un triángulo con los tres lados iguales es…', o=[
            ('equilátero', True, 'Lados iguales.'),
            ('isósceles', False, 'Tiene dos iguales.'),
            ('escaleno', False, 'Ninguno igual.'),
            ('rectángulo', False, 'Tiene un ángulo recto.')]),
        dict(q='El diámetro mide…', o=[
            ('el doble del radio', True, 'Cruza por el centro.'),
            ('la mitad del radio', False, 'Al revés.'),
            ('lo mismo que el radio', False, 'No.'),
            ('el triple del radio', False, 'No.')]),
        dict(q='El círculo es…', o=[
            ('la superficie de dentro', True, 'La circunferencia es la línea.'),
            ('la línea del borde', False, 'Esa es la circunferencia.'),
            ('un polígono', False, 'No tiene lados rectos.'),
            ('un cuerpo', False, 'Es plano.')]),
    ],
    trucos=['Tri 3, cuadri 4, penta 5, hexa 6, octo 8.', 'Diámetro = 2 radios.'],
    errores=['Llamar círculo a la línea.', 'Pensar que el cuadrado no es un rectángulo (¡lo es!).', 'Contar dos veces el mismo vértice.'],
    videos=[('E3i2ptq-G5w', 'Los polígonos', 'Smile and Learn - Español')],
    mas=r'''<p>Busca polígonos en las señales de tráfico de tu barrio y clasifícalos por sus lados.</p>''',
)
