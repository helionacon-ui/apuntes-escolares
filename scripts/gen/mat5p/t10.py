from svgs import *
from ._fig import tabla


def figs():
    b = ''
    s = 26
    for i in range(6):
        for j in range(4):
            b += f'<rect x="{10 + i * s}" y="{10 + j * s}" width="{s}" height="{s}" fill="{AC}" fill-opacity=".15" stroke="{AC}" stroke-width="1"/>'
    b += txt(88, 130, 'rectángulo 6 × 4 = 24', AC, 13, 'middle', True)
    ox = 200
    for i in range(6):
        for j in range(4):
            b += f'<rect x="{ox + i * s}" y="{10 + j * s}" width="{s}" height="{s}" fill="none" stroke="{LN}" stroke-width="1"/>'
    b += f'<polygon points="{ox},{10 + 4 * s} {ox + 6 * s},{10 + 4 * s} {ox + 2 * s},10" fill="{C4}" fill-opacity=".3" stroke="{C4}" stroke-width="2.5"/>'
    b += txt(ox + 78, 130, 'triángulo 6 × 4 : 2 = 12', C4, 13, 'middle', True)
    f1 = svg(370, 140, b, 'Área contando cuadrados')
    rows = [('Cuadrado', 'lado × lado', AC), ('Rectángulo', 'base × altura', C2), ('Romboide', 'base × altura', C3), ('Triángulo', 'base × altura : 2', C4),
            ('Rombo', 'diagonal mayor × diagonal menor : 2', C5), ('Círculo', '3,14 × radio × radio', C6)]
    f2 = tabla(rows, x2=120, size=14, label='Fórmulas de áreas')
    return [('El triángulo es medio rectángulo', f1, 'Con la misma base y la misma altura, el triángulo ocupa la mitad que el rectángulo.'),
            ('Las fórmulas', f2, 'El área se da siempre en unidades cuadradas: cm², m², km².')]


T = dict(
    n=10, id='areas', titulo='Áreas de figuras planas', bloque='Geometría', saberes=['C1', 'B1'],
    objetivo='Calcular el área de cuadrados, rectángulos, romboides, triángulos, rombos y círculos, y de figuras formadas por varias de ellas, eligiendo la unidad adecuada.',
    flash=[
        'Área: cuántos cuadrados de unidad caben dentro.',
        'Rectángulo y romboide: base × altura.',
        'Triángulo: base × altura : 2.',
        'Círculo: 3,14 × radio × radio.',
        'Figuras compuestas: divídelas en trozos conocidos y suma.',
    ],
    cero=[
        'Para comprar césped para un jardín necesitas saber su área.',
        'Un folio mide unos 21 cm × 30 cm: su área es de unos 630 cm².',
        'Perímetro es la valla; área es el césped.',
    ],
    fondo=[
        ('Qué es el área', r'''<p>El <b>área</b> mide la superficie de una figura. Se cuenta cuántos cuadrados de 1 cm de lado (1 cm²) o de 1 m de lado (1 m²) caben dentro.</p>
<p>Un rectángulo de 6 cm por 4 cm tiene 6 filas de 4 cuadrados: <b>24 cm²</b>.</p>
<div class="box trap"><b>Cuidado</b> No confundas área y perímetro: ese rectángulo tiene un perímetro de 20 cm.</div>'''),
        ('Paralelogramos y triángulos', r'''<p>En el <b>romboide</b>, si cortas un triángulo de un lado y lo pegas en el otro, sale un rectángulo. Por eso su área también es <b>base × altura</b>.</p>
<p>Dos triángulos iguales forman un romboide. Por eso el área del <b>triángulo</b> es <b>base × altura : 2</b>.</p>
<p>La <b>altura</b> siempre es perpendicular a la base: forma un ángulo recto con ella.</p>'''),
        ('Rombo y círculo', r'''<p>El <b>rombo</b> es la mitad del rectángulo formado por sus diagonales: <b>D × d : 2</b>.</p>
<p>El <b>círculo</b>: 3,14 × radio × radio. Una pizza de 30 cm de diámetro tiene 15 cm de radio: 3,14 × 15 × 15 = <b>706,5 cm²</b>.</p>'''),
        ('Figuras compuestas', r'''<ol><li>Divide la figura en rectángulos, triángulos o círculos.</li><li>Calcula el área de cada parte.</li><li>Suma (o resta, si hay un hueco).</li></ol>
<p>Una casa dibujada con un cuadrado de 4 m de lado y un tejado triangular de 4 m de base y 2 m de altura: 16 + 4 = <b>20 m²</b>.</p>'''),
    ],
    reel='m5p-t10-areas', sim=('area', 'Calcula áreas', 'Elige una figura y cambia sus medidas. La cuadrícula te deja contar los cuadrados.'),
    ejemplos=[
        dict(t='Rectángulo', enun='Un aula mide 8 m por 6 m. ¿Cuántos m² de suelo tiene?',
             sol='<p>8 × 6.</p><p class="sol-ok">48 m².</p>'),
        dict(t='Triángulo', enun='Una vela de barco triangular tiene 3 m de base y 5 m de altura. ¿Cuál es su área?',
             sol='<p>3 × 5 : 2.</p><p class="sol-ok">7,5 m².</p>'),
        dict(t='Círculo', enun='Una fuente circular tiene 2 m de radio. ¿Qué área ocupa?',
             sol='<p>3,14 × 2 × 2.</p><p class="sol-ok">12,56 m².</p>'),
    ],
    test=[
        dict(q='El área de un triángulo de base 10 cm y altura 6 cm es…', o=[
            ('30 cm²', True, '10 × 6 : 2.'),
            ('60 cm²', False, 'Falta dividir entre 2.'),
            ('16 cm²', False, 'Has sumado.'),
            ('32 cm', False, 'Eso parece un perímetro.')]),
        dict(q='Un cuadrado de 9 m de lado tiene un área de…', o=[
            ('81 m²', True, '9 × 9.'),
            ('36 m²', False, 'Eso es el perímetro (36 m).'),
            ('18 m²', False, 'No.'),
            ('81 m', False, 'El área va en m².')]),
        dict(q='Un rombo con diagonales de 8 y 6 cm tiene un área de…', o=[
            ('24 cm²', True, '8 × 6 : 2.'),
            ('48 cm²', False, 'Falta dividir entre 2.'),
            ('14 cm²', False, 'No.'),
            ('28 cm²', False, 'No.')]),
        dict(q='El área se mide en…', o=[
            ('unidades cuadradas, como m²', True, 'Cuadrados de unidad.'),
            ('metros', False, 'Eso es longitud.'),
            ('litros', False, 'Eso es capacidad.'),
            ('grados', False, 'Eso es para ángulos.')]),
    ],
    trucos=['Haz un dibujo y escribe las medidas encima.', 'Si sale un área más pequeña que un lado, sospecha.'],
    errores=['Olvidar dividir entre 2 en el triángulo.', 'Usar un lado inclinado como altura.', 'Escribir el área en m en lugar de m².'],
    videos=[('IOgS7r_2QQg', 'Área y perímetro explicados para niños', 'Qué hace Samuel?')],
    mas=r'''<p>Calcula el área de tu habitación y cuántas baldosas de 30 cm × 30 cm harían falta para cubrirla. En ESO calcularás áreas de cuerpos geométricos y volúmenes de cilindros y conos.</p>''',
)
