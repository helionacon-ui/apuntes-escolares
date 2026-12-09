from svgs import *
from ._fig import tabla
import math


def figs():
    b = ''
    A, B, C = (40, 200), (300, 200), (300, 50)
    b += f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="{AC}" fill-opacity=".08" stroke="{AC}" stroke-width="2.5"/>'
    b += f'<rect x="{B[0]-16}" y="{B[1]-16}" width="16" height="16" fill="none" stroke="{MU}"/>'
    b += f'<path d="M {A[0]+46} {A[1]} A 46 46 0 0 0 {A[0]+46*math.cos(math.atan2(150, 260))} {A[1]-46*math.sin(math.atan2(150, 260))}" fill="none" stroke="{C4}" stroke-width="2"/>'
    b += txt(A[0] + 62, A[1] - 10, 'α', C4, 16, 'middle', True)
    b += txt(170, 222, 'cateto contiguo', C2, 13) + txt(312, 130, 'cateto', C3, 13, 'start') + txt(312, 147, 'opuesto', C3, 13, 'start')
    b += txt(150, 112, 'hipotenusa', C5, 13, 'middle')
    b += txt(200, 252, 'sen α = op/hip   cos α = cont/hip   tg α = op/cont', FG, 13, 'middle', True)
    f1 = svg(420, 268, b, 'Triángulo rectángulo con catetos e hipotenusa')
    rows = [('30°', 'sen 1/2 · cos √3/2 · tg √3/3', AC), ('45°', 'sen √2/2 · cos √2/2 · tg 1', C2), ('60°', 'sen √3/2 · cos 1/2 · tg √3', C3),
            ('Fundamental', 'sen² α + cos² α = 1', C4), ('Tangente', 'tg α = sen α / cos α', C5)]
    f2 = tabla(rows, x2=130, size=12.5, label='Razones de ángulos notables y relaciones')
    return [('Las razones', f1, 'Seno, coseno y tangente comparan los lados de un triángulo rectángulo; solo dependen del ángulo.'),
            ('Valores y relaciones', f2, 'Con la relación fundamental, conocida una razón se calculan las otras.')]


T = dict(
    n=9, id='trigonometria', titulo='Semejanza y trigonometría', bloque='Geometría', saberes=['B1'],
    objetivo='Aplicar la semejanza y el teorema de Tales, definir las razones trigonométricas, relacionarlas y resolver triángulos rectángulos para medir distancias y alturas inaccesibles.',
    flash=[
        'Figuras semejantes: ángulos iguales y lados proporcionales (razón k). Áreas en razón k², volúmenes k³.',
        r'\(\sin\alpha=\frac{op}{hip}\), \(\cos\alpha=\frac{cont}{hip}\), \(\tan\alpha=\frac{op}{cont}\).',
        r'\(\sin^2\alpha+\cos^2\alpha=1\) y \(\tan\alpha=\frac{\sin\alpha}{\cos\alpha}\).',
        'Radián: ángulo cuyo arco mide lo mismo que el radio; 180° = π rad.',
        'Doble observación: dos ángulos desde dos puntos para calcular una altura inaccesible.',
    ],
    cero=[
        'Dos triángulos con los mismos ángulos tienen la misma forma, aunque distinto tamaño.',
        'Por eso, en un triángulo rectángulo el cociente entre dos lados solo depende del ángulo.',
        'Esos cocientes se llaman seno, coseno y tangente, y sirven para medir sin llegar.',
    ],
    fondo=[
        ('Semejanza y Tales', r'''<p>Dos figuras son <b>semejantes</b> si una es una ampliación o reducción de la otra con razón \(k\). Las longitudes se multiplican por \(k\), las áreas por \(k^2\) y los volúmenes por \(k^3\). El <b>teorema de Tales</b>: rectas paralelas cortadas por dos secantes determinan segmentos proporcionales. Con él se mide la altura de un edificio con su sombra: si un palo de 1,5 m da 2 m de sombra y el edificio 24 m, la altura es \(24\cdot\frac{1,5}2=18\) m.</p>'''),
        ('Razones trigonométricas', r'''<p>En un triángulo rectángulo con ángulo agudo \(\alpha\): seno = opuesto/hipotenusa, coseno = contiguo/hipotenusa, tangente = opuesto/contiguo. Como los catetos son menores que la hipotenusa, \(0<\sin\alpha<1\) y \(0<\cos\alpha<1\). Por Pitágoras, \(\sin^2\alpha+\cos^2\alpha=1\). Si \(\sin\alpha=0,6\), entonces \(\cos\alpha=0,8\) y \(\tan\alpha=0,75\).</p><p>Las razones se extienden a cualquier ángulo con la <b>circunferencia goniométrica</b> (radio 1): el coseno es la coordenada x del punto y el seno la coordenada y. Así, \(\sin150^\circ=\sin30^\circ\) y \(\cos150^\circ=-\cos30^\circ\).</p>'''),
        ('Resolver triángulos rectángulos', r'''<p>Con dos datos (al menos un lado) se calcula todo. Desde la playa del Gorguel ves lo alto de una antena con un ángulo de 12° a 500 m de su base: altura \(=500\tan12^\circ\approx106\) m. Cuando no se puede llegar a la base se usa la <b>doble observación</b>: dos medidas de ángulo desde dos puntos alineados y un sistema de dos ecuaciones.</p>
<div class="box trap"><b>Cuidado</b> Comprueba que la calculadora está en grados (DEG) y no en radianes.</div>'''),
    ],
    reel='m4-t9-trigonometria', sim=('circulo', 'Circunferencia goniométrica', 'Gira el ángulo y observa el seno, el coseno y la tangente, y en qué cuadrante son positivos.'),
    ejemplos=[
        dict(t='Relaciones', enun=r'Si \(\cos\alpha=\frac{5}{13}\) y \(\alpha\) es agudo, calcula \(\sin\alpha\) y \(\tan\alpha\).',
             sol=r'''<p>\(\sin^2\alpha=1-\frac{25}{169}=\frac{144}{169}\Rightarrow\sin\alpha=\frac{12}{13}\). \(\tan\alpha=\frac{12}{5}\).</p><p class="sol-ok">\(\sin\alpha=\frac{12}{13}\), \(\tan\alpha=2,4\).</p>'''),
        dict(t='Altura', enun=r'Una escalera de 5 m apoyada en una pared forma 70° con el suelo. ¿A qué altura llega?',
             sol=r'''<p>Altura = hipotenusa · seno: \(5\sin70^\circ\approx5\cdot0,9397\).</p><p class="sol-ok">Unos 4,70 m.</p>'''),
        dict(t='Semejanza', enun=r'Un plano de una casa está a escala 1:50. Una habitación mide 8 cm² en el plano. ¿Cuál es su área real?',
             sol=r'''<p>Las áreas se multiplican por \(k^2=2500\): \(8\cdot2500=20\,000\) cm².</p><p class="sol-ok">2 m².</p>'''),
    ],
    test=[
        dict(q=r'En un triángulo rectángulo con catetos 3 y 4, el seno del ángulo opuesto al cateto 3 es…', o=[
            ('0,6', True, 'Hipotenusa 5; 3/5.'),
            ('0,75', False, 'Esa es la tangente.'),
            ('0,8', False, 'Ese es el coseno.'),
            ('1,33', False, 'No.')]),
        dict(q=r'\(\sin^2 40^\circ+\cos^2 40^\circ\) vale…', o=[
            ('1', True, 'Relación fundamental, para cualquier ángulo.'),
            ('0', False, 'No.'),
            ('2', False, 'No.'),
            ('depende del ángulo', False, 'Siempre vale 1.')]),
        dict(q='Si se duplican las medidas de una figura, su área…', o=[
            ('se multiplica por 4', True, 'k² = 4.'),
            ('se duplica', False, 'Eso pasa con las longitudes.'),
            ('se multiplica por 8', False, 'Eso es el volumen.'),
            ('no cambia', False, 'No.')]),
        dict(q='180° equivalen a…', o=[
            ('π rad', True, 'Media vuelta.'),
            ('2π rad', False, 'Eso es la vuelta entera.'),
            ('π/2 rad', False, 'Eso son 90°.'),
            ('1 rad', False, '1 rad ≈ 57,3°.')]),
    ],
    trucos=['SOH-CAH-TOA: Seno Opuesto Hipotenusa, Coseno Adyacente Hipotenusa, Tangente Opuesto Adyacente.', 'Dibuja el triángulo y marca el ángulo antes de elegir la razón.', 'Para ángulos de 30°, 45° y 60° usa los valores exactos.'],
    errores=['Calculadora en radianes.', 'Confundir cateto opuesto y contiguo.', 'Multiplicar áreas por k en vez de por k².'],
    videos=[('9SFE4brxiHI', 'Razones trigonométricas: seno, coseno y tangente', 'Victor Filippa')],
    mas=r'''<p>Eratóstenes midió la circunferencia de la Tierra con la sombra de un palo y semejanza de ángulos. Busca cómo lo hizo y repítelo con datos de dos ciudades de España.</p>''',
)
