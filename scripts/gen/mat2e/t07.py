from svgs import *
from ._fig import tabla


def figs():
    P = Plot(400, 300, (-1, 7), (-1, 7), pad=30)
    P.axes(xt=[1, 2, 3, 4, 5, 6], yt=[1, 2, 3, 4, 5, 6])
    P.curve(lambda x: 6 - x, a=-0.5, b=6.8, c=AC)
    P.curve(lambda x: 2 * x - 3, a=1.2, b=4.8, c=C2)
    P.dot(3, 3, C4, 6, label='(3, 3)', dx=10, dy=-6)
    P.label(0.9, 5.9, 'x + y = 6', AC, 13, 'start', True)
    P.label(4.4, 6.6, '2x − y = 3', C2, 13, 'end', True)
    f1 = P.render('Dos rectas que se cortan en el punto (3, 3)')
    rows = [('Compatible determinado', 'rectas secantes: una solución', C6), ('Compatible indeterminado', 'rectas coincidentes: infinitas', C3),
            ('Incompatible', 'rectas paralelas: ninguna', C4)]
    f2 = tabla(rows, x2=200, size=12.5, label='Tipos de sistemas lineales')
    return [('Solución gráfica', f1, 'La solución del sistema es el punto donde se cortan las dos rectas.'),
            ('Tipos de sistemas', f2, 'La posición de las rectas dice cuántas soluciones hay.')]


T = dict(
    n=7, id='sistemas', titulo='Sistemas de ecuaciones', bloque='Álgebra', saberes=['D2'],
    objetivo='Resolver sistemas lineales de dos ecuaciones por sustitución, igualación, reducción y gráficamente; clasificarlos y resolver sistemas no lineales sencillos y problemas.',
    flash=[
        'Sustitución: despejar una incógnita y sustituirla en la otra ecuación.',
        'Igualación: despejar la misma incógnita en las dos e igualar.',
        'Reducción: multiplicar para que una incógnita se cancele al sumar.',
        'Gráficamente: cada ecuación lineal es una recta; la solución es el corte.',
        'Sistemas no lineales: sustitución, y comprobar cada pareja.',
    ],
    cero=[
        'Un sistema son varias ecuaciones que se cumplen a la vez.',
        'Con dos incógnitas necesitamos, en general, dos ecuaciones.',
        'La solución es una pareja de valores (x, y) que cumple las dos.',
    ],
    fondo=[
        ('Métodos', r'''<p>Para \(\begin{cases}x+y=6\\2x-y=3\end{cases}\): por <b>reducción</b>, sumando, \(3x=9\Rightarrow x=3\) e \(y=3\). Por <b>sustitución</b>, \(y=6-x\) y \(2x-(6-x)=3\Rightarrow x=3\). Elige el método según el sistema: si una incógnita ya está despejada o tiene coeficiente 1, sustitución; si los coeficientes son opuestos o fáciles de igualar, reducción.</p>'''),
        ('Clasificación', r'''<p>Un sistema lineal 2×2 puede ser <b>compatible determinado</b> (una solución, rectas secantes), <b>compatible indeterminado</b> (infinitas, la misma recta) o <b>incompatible</b> (ninguna, rectas paralelas). Se reconoce al resolver: si se llega a \(0=0\), indeterminado; a \(0=5\), incompatible.</p>'''),
        ('No lineales', r'''<p>Si aparecen \(x^2\), \(xy\)…, se suele despejar en la ecuación lineal y sustituir. \(\begin{cases}x+y=7\\xy=12\end{cases}\): \(y=7-x\), \(x(7-x)=12\Rightarrow x^2-7x+12=0\Rightarrow x=3\) o \(x=4\). Soluciones: \((3,4)\) y \((4,3)\).</p>
<div class="box trap"><b>Cuidado</b> Cada valor de x lleva su propio valor de y: da las soluciones por parejas.</div>'''),
    ],
    reel='m2-t7-sistemas', sim=('sistema2', 'Sistema 2 × 2', 'Cambia los coeficientes de las dos ecuaciones: verás las rectas, la solución y el tipo de sistema.'),
    ejemplos=[
        dict(t='Reducción', enun=r'Resuelve \(\begin{cases}3x+2y=12\\5x-2y=4\end{cases}\).',
             sol=r'''<p>Sumando: \(8x=16\Rightarrow x=2\). Entonces \(6+2y=12\Rightarrow y=3\).</p><p class="sol-ok">\((2,3)\).</p>'''),
        dict(t='Problema', enun=r'En un puesto del mercado de Santa Florentina, 2 kg de naranjas y 3 kg de limones cuestan 8,10 €, y 1 kg de naranjas y 2 kg de limones, 4,90 €. ¿Cuánto cuesta el kilo de cada fruta?',
             sol=r'''<p>\(\begin{cases}2n+3l=8,1\\n+2l=4,9\end{cases}\). De la segunda, \(n=4,9-2l\). Sustituyendo: \(9,8-4l+3l=8,1\Rightarrow l=1,7\), \(n=1,5\).</p><p class="sol-ok">Naranjas 1,50 €/kg, limones 1,70 €/kg.</p>'''),
        dict(t='No lineal', enun=r'Resuelve \(\begin{cases}x-y=1\\x^2+y^2=25\end{cases}\).',
             sol=r'''<p>\(x=1+y\): \((1+y)^2+y^2=25\Rightarrow 2y^2+2y-24=0\Rightarrow y^2+y-12=0\Rightarrow y=3\) o \(y=-4\).</p><p class="sol-ok">\((4,3)\) y \((-3,-4)\).</p>'''),
    ],
    test=[
        dict(q=r'El sistema \(\begin{cases}x+y=2\\2x+2y=5\end{cases}\) es…', o=[
            ('incompatible', True, 'Rectas paralelas: 2(x + y) sería 4, no 5.'),
            ('compatible determinado', False, 'Las rectas no se cortan.'),
            ('compatible indeterminado', False, 'No son la misma recta.'),
            ('de segundo grado', False, 'Es lineal.')]),
        dict(q=r'La solución de \(\begin{cases}y=2x\\x+y=9\end{cases}\) es…', o=[
            ('(3, 6)', True, r'\(x+2x=9\).'),
            ('(6, 3)', False, 'Al revés.'),
            ('(2, 7)', False, 'No cumple y = 2x.'),
            ('(4, 5)', False, 'No.')]),
        dict(q='Si al resolver llegas a 0 = 0, el sistema…', o=[
            ('tiene infinitas soluciones', True, 'Las dos ecuaciones dicen lo mismo.'),
            ('no tiene solución', False, 'Eso sería 0 = número distinto de 0.'),
            ('tiene solución x = 0', False, 'No.'),
            ('está mal planteado', False, 'No necesariamente.')]),
        dict(q='Gráficamente, la solución de un sistema lineal compatible determinado es…', o=[
            ('el punto de corte de las rectas', True, 'Cumple las dos ecuaciones.'),
            ('la pendiente', False, 'No.'),
            ('el origen', False, 'Solo a veces.'),
            ('el corte con el eje Y', False, 'No.')]),
    ],
    trucos=['Comprueba la solución en las dos ecuaciones.', 'Con decimales, multiplica por 10 para trabajar con enteros.', 'Elige el método que menos fracciones genere.'],
    errores=['Comprobar solo en una ecuación.', 'Mezclar las parejas de soluciones en los no lineales.', 'Olvidar cambiar el signo al restar ecuaciones.'],
    videos=[('I1_EQSStB6U', 'Sistemas de ecuaciones: sustitución, reducción e igualación', 'Malditas mates')],
    mas=r'''<p>Los GPS calculan tu posición resolviendo sistemas de ecuaciones (no lineales) con las distancias a varios satélites. Busca cómo funciona la «trilateración».</p>''',
)
