from svgs import *
from ._fig import tabla


def figs():
    A, B, C = (40, 220), (380, 220), (250, 50)
    b = f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="{AC}" fill-opacity=".1" stroke="{AC}" stroke-width="2.5"/>'
    b += txt(28, 238, 'A', FG, 16, bold=True) + txt(392, 238, 'B', FG, 16, bold=True) + txt(250, 40, 'C', FG, 16, bold=True)
    b += txt(210, 242, 'c', C4, 16, bold=True, italic=True) + txt(328, 132, 'a', C4, 16, bold=True, italic=True) + txt(132, 128, 'b', C4, 16, bold=True, italic=True)
    b += txt(76, 212, 'α', C2, 15) + txt(352, 212, 'β', C2, 15) + txt(250, 78, 'γ', C2, 15)
    b += txt(210, 280, 'a/sen α = b/sen β = c/sen γ', C6, 14, bold=True)
    b += txt(210, 302, 'a² = b² + c² − 2bc·cos α', C3, 14, bold=True)
    f1 = svg(420, 316, b, 'Triángulo con lados a, b, c opuestos a los ángulos α, β, γ')
    rows = [('Dos ángulos y un lado', 'teorema del seno', AC), ('Dos lados y su ángulo', 'teorema del coseno', C2),
            ('Tres lados', 'coseno para cada ángulo', C3), ('Dos lados y un opuesto', 'seno: puede haber 0, 1 o 2 triángulos', C4),
            ('Área', 'S = ½·b·c·sen α', C6)]
    f2 = tabla(rows, x2=200, size=12.5, label='Qué teorema usar')
    return [('Seno y coseno', f1, 'Cada lado se nombra con la letra minúscula del vértice opuesto.'),
            ('Qué teorema usar', f2, 'Mira qué datos tienes: el tipo de datos decide el teorema.')]


T = dict(
    n=4, id='triangulos', titulo='Trigonometría y resolución de triángulos', bloque='Geometría', saberes=['B1'],
    objetivo='Usar las razones trigonométricas de cualquier ángulo, reducir al primer cuadrante y resolver triángulos cualesquiera con los teoremas del seno y del coseno, también en problemas de medida reales.',
    flash=[
        r'\(\mathrm{sen}\,\alpha=\frac{\text{opuesto}}{\text{hipotenusa}}\), \(\cos\alpha=\frac{\text{contiguo}}{\text{hipotenusa}}\), \(\tan\alpha=\frac{\mathrm{sen}\,\alpha}{\cos\alpha}\).',
        r'Fundamental: \(\mathrm{sen}^2\alpha+\cos^2\alpha=1\).',
        r'Radianes: \(180^\circ=\pi\) rad.',
        r'Seno: \(\frac{a}{\mathrm{sen}\,\alpha}=\frac{b}{\mathrm{sen}\,\beta}=\frac{c}{\mathrm{sen}\,\gamma}\). Coseno: \(a^2=b^2+c^2-2bc\cos\alpha\).',
        r'Área: \(S=\frac12 bc\,\mathrm{sen}\,\alpha\).',
    ],
    cero=[
        'La trigonometría relaciona los ángulos de un triángulo con la longitud de sus lados.',
        'En un triángulo rectángulo basta con seno, coseno y tangente; en uno cualquiera, con los teoremas del seno y del coseno.',
        'Con ella se miden distancias a las que no se puede llegar: la altura de un monte o la anchura de un puerto.',
    ],
    fondo=[
        ('Razones de cualquier ángulo', r'''<p>En la <b>circunferencia goniométrica</b> (radio 1), un ángulo \(\alpha\) determina un punto \((\cos\alpha,\mathrm{sen}\,\alpha)\). Así se definen las razones de cualquier ángulo y sus signos: en el 2.º cuadrante el seno es positivo y el coseno negativo; en el 3.º, los dos negativos; en el 4.º, coseno positivo. Ángulos notables: \(\mathrm{sen}\,30^\circ=\frac12\), \(\cos30^\circ=\frac{\sqrt3}{2}\), \(\mathrm{sen}\,45^\circ=\cos45^\circ=\frac{\sqrt2}{2}\). Los <b>radianes</b> miden el ángulo por el arco: \(180^\circ=\pi\), \(90^\circ=\frac\pi2\).</p>'''),
        ('Reducción al primer cuadrante', r'''<p>Las razones de cualquier ángulo se expresan con las de uno agudo: <b>suplementarios</b> \(\mathrm{sen}(180^\circ-\alpha)=\mathrm{sen}\,\alpha\), \(\cos(180^\circ-\alpha)=-\cos\alpha\); que difieren en 180°: \(\mathrm{sen}(180^\circ+\alpha)=-\mathrm{sen}\,\alpha\), \(\cos(180^\circ+\alpha)=-\cos\alpha\); <b>opuestos</b>: \(\mathrm{sen}(-\alpha)=-\mathrm{sen}\,\alpha\), \(\cos(-\alpha)=\cos\alpha\). Ejemplo: \(\cos 210^\circ=-\cos30^\circ=-\frac{\sqrt3}2\).</p>'''),
        ('Teoremas del seno y del coseno', r'''<p><b>Seno</b>: en todo triángulo, los lados son proporcionales a los senos de los ángulos opuestos. Se usa con dos ángulos y un lado, o con dos lados y el ángulo opuesto a uno de ellos (caso ambiguo: como \(\mathrm{sen}\,\beta=\mathrm{sen}(180^\circ-\beta)\), puede haber dos triángulos). <b>Coseno</b>: \(a^2=b^2+c^2-2bc\cos\alpha\), un Pitágoras generalizado; se usa con dos lados y el ángulo que forman, o con los tres lados. Recuerda que los tres ángulos suman 180°.</p>'''),
        ('Problemas de medida', r'''<p>Un clásico: para medir la anchura del puerto de Cartagena desde un muelle, se miden una base \(AB\) en tierra y los ángulos desde \(A\) y \(B\) a un punto \(C\) de la otra orilla; con el teorema del seno se calcula \(AC\). Con el <b>método de la doble observación</b> se calcula la altura de un monte (como el Roldán) midiendo el ángulo de elevación desde dos puntos alineados.</p>
<div class="box trap"><b>Cuidado</b> Pon la calculadora en grados (DEG) o en radianes (RAD) según los datos.</div>'''),
    ],
    reel='m1-t4-triangulos', sim=('triangulo', 'Resuelve un triángulo', 'Elige dos lados y el ángulo que forman: el simulador dibuja el triángulo y calcula el tercer lado, los otros ángulos y el área.'),
    ejemplos=[
        dict(t='Coseno', enun=r'En un triángulo, \(b=8\), \(c=5\) y \(\alpha=60^\circ\). Halla \(a\) y el área.',
             sol=r'''<p>\(a^2=64+25-2\cdot8\cdot5\cdot\frac12=49\Rightarrow a=7\).</p><p>\(S=\frac12\cdot8\cdot5\cdot\mathrm{sen}\,60^\circ=20\cdot\frac{\sqrt3}{2}\approx17{,}32\).</p><p class="sol-ok">\(a=7\), \(S=10\sqrt3\approx17{,}32\) u².</p>'''),
        dict(t='Seno', enun=r'Desde dos puntos \(A\) y \(B\) de un muelle, separados 120 m, se ve una boya \(C\) con ángulos \(\hat A=70^\circ\) y \(\hat B=60^\circ\). ¿A qué distancia de \(A\) está la boya?',
             sol=r'''<p>\(\hat C=180^\circ-70^\circ-60^\circ=50^\circ\). Por el teorema del seno, \(\frac{AC}{\mathrm{sen}\,60^\circ}=\frac{120}{\mathrm{sen}\,50^\circ}\).</p><p class="sol-ok">\(AC=\frac{120\cdot0{,}866}{0{,}766}\approx135{,}7\) m.</p>'''),
        dict(t='Reducción', enun=r'Sabiendo que \(\mathrm{sen}\,\alpha=\frac35\) y \(\alpha\) está en el 2.º cuadrante, calcula \(\cos\alpha\) y \(\tan\alpha\).',
             sol=r'''<p>\(\cos^2\alpha=1-\frac{9}{25}=\frac{16}{25}\). En el 2.º cuadrante el coseno es negativo: \(\cos\alpha=-\frac45\).</p><p class="sol-ok">\(\cos\alpha=-\frac45\), \(\tan\alpha=-\frac34\).</p>'''),
    ],
    test=[
        dict(q=r'\(\mathrm{sen}\,150^\circ\) vale…', o=[
            (r'\(\frac12\)', True, r'\(\mathrm{sen}(180^\circ-30^\circ)=\mathrm{sen}\,30^\circ\).'),
            (r'\(-\frac12\)', False, 'En el 2.º cuadrante el seno es positivo.'),
            (r'\(\frac{\sqrt3}{2}\)', False, 'Es cos 30°.'),
            (r'\(-\frac{\sqrt3}{2}\)', False, 'Es cos 150°.')]),
        dict(q='Conoces los tres lados de un triángulo. Para hallar un ángulo usas…', o=[
            ('el teorema del coseno', True, r'Despejas \(\cos\alpha\).'),
            ('el teorema del seno', False, 'Necesitarías un ángulo.'),
            ('Pitágoras', False, 'Solo si es rectángulo.'),
            ('la tangente', False, 'No directamente.')]),
        dict(q=r'\(\frac{3\pi}{4}\) rad son…', o=[
            ('135°', True, r'\(\frac34\cdot180\).'),
            ('270°', False, r'Es \(\frac{3\pi}{2}\).'),
            ('45°', False, r'Es \(\frac\pi4\).'),
            ('67,5°', False, 'No.')]),
        dict(q='Los ángulos de un triángulo son 40° y 75°. El tercero mide…', o=[
            ('65°', True, '180 − 115.'),
            ('55°', False, 'Revisa la resta.'),
            ('245°', False, 'Imposible.'),
            ('115°', False, 'Es la suma de los dos.')]),
    ],
    trucos=['Dibuja el triángulo con los datos antes de elegir teorema.', 'Para un ángulo, mejor el coseno: no tiene caso ambiguo.', 'Comprueba que el lado mayor está frente al ángulo mayor.'],
    errores=['Calculadora en radianes con datos en grados.', 'Olvidar el caso ambiguo del teorema del seno.', 'Equivocar el signo de las razones según el cuadrante.'],
    videos=[('Xa5bWAfu084', 'Resolver un triángulo con los teoremas del seno y del coseno', 'Sandra Cerdà Martínez')],
    mas=r'''<p>Con la trigonometría se midió la Tierra: en el siglo XVIII, expediciones como la de Jorge Juan (ingeniero vinculado a Cartagena) midieron arcos de meridiano por triangulación para conocer su forma.</p>''',
)
