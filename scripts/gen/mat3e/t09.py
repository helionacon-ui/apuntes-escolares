from svgs import *
from ._fig import tabla


def figs():
    b = ''
    A, B, C = (40, 170), (240, 170), (40, 40)
    b += f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="{AC}" opacity=".12" stroke="{AC}" stroke-width="2"/>'
    b += f'<rect x="40" y="156" width="14" height="14" fill="none" stroke="{FG}"/>'
    b += txt(140, 190, 'cateto b = 4', FG, 13) + txt(30, 110, 'a = 3', FG, 13, 'end') + txt(160, 96, 'hipotenusa c = 5', C4, 13, 'start', True)
    b += txt(300, 80, 'a² + b² = c²', AC, 16, 'start', True) + txt(300, 106, '9 + 16 = 25', FG, 14, 'start')
    f1 = svg(440, 204, b, 'Teorema de Pitágoras')
    rows = [('Triángulo', 'A = b · h / 2', AC), ('Rectángulo', 'A = b · h', C2), ('Rombo', 'A = D · d / 2', C3), ('Trapecio', 'A = (B + b) · h / 2', C4),
            ('Polígono regular', 'A = perímetro · apotema / 2', C5), ('Círculo', 'A = π r² · L = 2π r', C6), ('Tales', 'rectas paralelas → segmentos proporcionales', MU)]
    f2 = tabla(rows, x2=150, size=13, label='Áreas de figuras planas')
    return [('Pitágoras', f1, 'Solo vale en triángulos rectángulos: el cuadrado de la hipotenusa es la suma de los cuadrados de los catetos.'),
            ('Áreas y Tales', f2, 'Muchas figuras se descomponen en triángulos y rectángulos.')]


T = dict(
    n=9, id='geometria', titulo='Geometría plana: Pitágoras, Tales y áreas', bloque='Geometría', saberes=['B1'],
    objetivo='Aplicar el teorema de Pitágoras y el de Tales, reconocer figuras semejantes y calcular perímetros y áreas de figuras planas, también compuestas.',
    flash=[
        r'Pitágoras: \(c^2=a^2+b^2\) en un triángulo rectángulo (c, hipotenusa).',
        r'Cateto: \(a=\sqrt{c^2-b^2}\).',
        'Tales: rectas paralelas cortadas por dos secantes dan segmentos proporcionales.',
        'Semejanza de razón k: longitudes × k, áreas × k².',
        'Áreas: triángulo bh/2, trapecio (B+b)h/2, polígono regular P·a/2, círculo πr².',
    ],
    cero=[
        'La hipotenusa es el lado opuesto al ángulo recto y el más largo.',
        'Dos figuras son semejantes si tienen la misma forma aunque distinto tamaño.',
        'El área mide la superficie (cm², m²); el perímetro, el borde (cm, m).',
    ],
    fondo=[
        ('Teorema de Pitágoras', r'''<p>En un triángulo rectángulo, \(c^2=a^2+b^2\). Sirve para calcular distancias: una escalera de 5 m apoyada a 3 m de la pared llega a \(\sqrt{25-9}=4\) m de altura. También permite comprobar si un triángulo es rectángulo: 6, 8 y 10 cumplen \(36+64=100\). La diagonal de un rectángulo de lados 8 y 15 mide \(\sqrt{64+225}=17\).</p>'''),
        ('Tales y semejanza', r'''<p>Si dos rectas se cortan con paralelas, los segmentos son proporcionales: \(\frac{a}{a'}=\frac{b}{b'}\). Sirve para medir alturas con sombras: si un palo de 1 m da 0,8 m de sombra y una torre da 20 m al mismo tiempo, la torre mide \(\frac{20}{0,8}=25\) m. En los <b>mapas</b>, la escala es la razón de semejanza: 1 : 50 000 significa que 1 cm son 500 m.</p>'''),
        ('Áreas y perímetros', r'''<p>Figuras compuestas: se dividen en partes conocidas o se resta un hueco. Un hexágono regular de lado 6 cm tiene apotema \(\sqrt{36-9}\approx5,2\) cm (por Pitágoras) y área \(\frac{36\cdot5,2}{2}\approx93,5\) cm². Corona circular: \(\pi(R^2-r^2)\). Sector de \(\alpha\) grados: \(\pi r^2\cdot\frac{\alpha}{360}\).</p>
<div class="box trap"><b>Cuidado</b> Si duplicas los lados, el área no se duplica: se multiplica por 4.</div>'''),
    ],
    reel='m3-t9-geometria', sim=('pitagoras', 'Pitágoras en acción', 'Cambia los catetos: verás el triángulo, los cuadrados de cada lado y la hipotenusa calculada.'),
    ejemplos=[
        dict(t='Pitágoras', enun='Una rampa del puerto de Cartagena sube 1,5 m en una distancia horizontal de 8 m. ¿Cuánto mide la rampa?',
             sol=r'''<p>\(c=\sqrt{8^2+1,5^2}=\sqrt{64+2,25}\).</p><p class="sol-ok">\(\approx8,14\) m.</p>'''),
        dict(t='Tales', enun='A la misma hora, una persona de 1,60 m da una sombra de 2 m y un árbol da 9 m. ¿Qué altura tiene el árbol?',
             sol=r'''<p>\(\frac h9=\frac{1,6}{2}\Rightarrow h=9\cdot0,8\).</p><p class="sol-ok">7,2 m.</p>'''),
        dict(t='Área compuesta', enun='Un campo tiene forma de rectángulo de 40 × 20 m con un semicírculo de diámetro 20 m en uno de los lados cortos. Calcula su área.',
             sol=r'''<p>\(40\cdot20+\frac{\pi\cdot10^2}2\approx800+157\).</p><p class="sol-ok">\(\approx957\) m².</p>'''),
    ],
    test=[
        dict(q='Catetos 9 y 12. La hipotenusa mide…', o=[
            ('15', True, r'\(\sqrt{81+144}=\sqrt{225}\).'),
            ('21', False, 'No se suman los lados.'),
            ('10,5', False, 'No.'),
            ('225', False, 'Falta la raíz.')]),
        dict(q='¿Es rectángulo un triángulo de lados 5, 6 y 8?', o=[
            ('No', True, r'\(25+36=61\ne64\).'),
            ('Sí', False, 'Comprueba Pitágoras con el lado mayor.'),
            ('Solo si es isósceles', False, 'No.'),
            ('No se puede saber', False, 'Se puede comprobar con Pitágoras.')]),
        dict(q='Una foto se amplía al triple. Su área se multiplica por…', o=[
            ('9', True, 'Razón k = 3, áreas × k².'),
            ('3', False, 'Eso pasa con las longitudes.'),
            ('6', False, 'No.'),
            ('27', False, 'Eso sería para volúmenes.')]),
        dict(q='Área de un trapecio de bases 10 y 6 y altura 4:', o=[
            ('32', True, r'\(\frac{(10+6)\cdot4}{2}\).'),
            ('64', False, 'Falta dividir entre 2.'),
            ('240', False, 'No se multiplican las bases.'),
            ('20', False, 'No.')]),
    ],
    trucos=['Dibuja siempre la figura y marca el ángulo recto.', 'Triángulos rectángulos útiles: 3-4-5, 5-12-13, 8-15-17.', 'Escala: pasa todo a la misma unidad antes de calcular.'],
    errores=['Aplicar Pitágoras a triángulos no rectángulos.', 'Sumar los catetos en lugar de sus cuadrados.', 'Confundir unidades de longitud y de área.'],
    videos=[('clhnAeF6n-w', 'El teorema de Pitágoras: enunciado y aplicaciones (2.º ESO)', 'La Web del Profe de Mates')],
    mas=r'''<p>Mide con el método de las sombras la altura de un edificio o un árbol de tu barrio. Compara tu resultado con el de tus compañeros y analiza por qué salen diferencias.</p>''',
)
