from svgs import *
from ._fig import tabla


def figs():
    P = Plot(420, 280, (-4, 5), (-8, 8), pad=30)
    P.axes(xt=[-3, -2, -1, 1, 2, 3, 4], yt=[-6, -4, -2, 2, 4, 6])
    P.curve(lambda x: x * x - x - 6, c=AC)
    P.curve(lambda x: x * x - 4 * x + 4 + 0.0, a=0.2, b=4.5, c=C6)
    P.curve(lambda x: x * x + 2 * x + 3, a=-3.8, b=1.6, c=C4)
    P.dot(-2, 0, AC, 5); P.dot(3, 0, AC, 5); P.dot(2, 0, C6, 5)
    P.label(3.9, 7.0, 'Δ > 0: 2 cortes', AC, 12, 'end')
    P.label(2, -1.1, 'Δ = 0: toca', C6, 12, 'middle')
    P.label(-3.9, 7.3, 'Δ < 0: no corta', C4, 12, 'start')
    f1 = P.render('Tres parábolas con discriminante positivo, nulo y negativo')
    rows = [('1.er grado', 'quitar paréntesis, denominadores y despejar', AC), ('Completa', 'ax² + bx + c = 0 → fórmula general', C2),
            ('Sin término en x', 'ax² + c = 0 → x = ±√(−c/a)', C3), ('Sin término indep.', 'ax² + bx = 0 → x(ax + b) = 0', C6),
            ('¡Comprueba!', 'sustituye la solución en la ecuación inicial', C4)]
    f2 = tabla(rows, x2=150, size=12.5, label='Tipos de ecuaciones')
    return [('El discriminante', f1, 'Las soluciones de ax² + bx + c = 0 son los cortes de la parábola con el eje X.'),
            ('Tipos', f2, 'Las incompletas se resuelven más rápido sin la fórmula.')]


T = dict(
    n=6, id='ecuaciones', titulo='Ecuaciones', bloque='Álgebra', saberes=['D2', 'F1'],
    objetivo='Resolver ecuaciones de primer grado con paréntesis y denominadores y ecuaciones de segundo grado completas e incompletas, comprobar las soluciones y plantear problemas con ellas.',
    flash=[
        r'\(ax^2+bx+c=0\Rightarrow x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}\).',
        r'\(\Delta=b^2-4ac\): positivo, dos soluciones; cero, una doble; negativo, ninguna real.',
        r'Incompletas: \(ax^2+bx=0\Rightarrow x(ax+b)=0\); \(ax^2+c=0\Rightarrow x=\pm\sqrt{-c/a}\).',
        'Primer grado: quitar paréntesis, quitar denominadores con el m.c.m., agrupar y despejar.',
        'Comprueba siempre sustituyendo en la ecuación de partida.',
    ],
    cero=[
        'Una ecuación es una igualdad con una incógnita que solo se cumple para ciertos valores.',
        'Resolver es encontrar esos valores, haciendo lo mismo a ambos lados.',
        'Las de segundo grado tienen x² y pueden tener 0, 1 o 2 soluciones.',
    ],
    fondo=[
        ('Primer grado', r'''<p>Orden de trabajo: 1) quitar paréntesis; 2) quitar denominadores multiplicando todo por el m.c.m.; 3) pasar las x a un lado y los números al otro; 4) despejar. Ejemplo: \(\frac{x}{2}-\frac{x-1}{3}=2\). Con m.c.m. 6: \(3x-2(x-1)=12\Rightarrow 3x-2x+2=12\Rightarrow x=10\).</p>'''),
        ('Segundo grado', r'''<p>La fórmula general resuelve cualquier \(ax^2+bx+c=0\). Ejemplo: \(x^2-x-6=0\): \(\Delta=1+24=25\), \(x=\frac{1\pm5}{2}\), es decir \(x=3\) o \(x=-2\). Comprobación rápida: la suma de las soluciones es \(-b/a\) y el producto \(c/a\). Las <b>incompletas</b> se resuelven sin fórmula: \(3x^2-12=0\Rightarrow x^2=4\Rightarrow x=\pm2\); \(x^2-5x=0\Rightarrow x(x-5)=0\Rightarrow x=0\) o \(x=5\).</p>'''),
        ('Plantear problemas', r'''<p>1) Elige la incógnita y escribe qué significa. 2) Traduce el enunciado a una ecuación. 3) Resuelve. 4) Comprueba que la solución tiene sentido: una longitud negativa o un número de personas decimal se descartan.</p>
<div class="box trap"><b>Cuidado</b> No dividas los dos miembros entre x: perderías la solución x = 0.</div>'''),
    ],
    reel='m2-t6-ecuaciones', sim=('segundo', 'Ecuación de segundo grado', 'Mueve a, b y c: verás la parábola, el discriminante y las soluciones.'),
    ejemplos=[
        dict(t='Fórmula', enun=r'Resuelve \(2x^2-3x-2=0\).',
             sol=r'''<p>\(\Delta=9+16=25\); \(x=\frac{3\pm5}{4}\).</p><p class="sol-ok">\(x=2\) o \(x=-\frac12\).</p>'''),
        dict(t='Denominadores', enun=r'Resuelve \(\frac{x+1}{4}-\frac{x-2}{6}=1\).',
             sol=r'''<p>m.c.m. 12: \(3(x+1)-2(x-2)=12\Rightarrow 3x+3-2x+4=12\Rightarrow x=5\).</p><p class="sol-ok">\(x=5\). Comprobación: \(\frac64-\frac36=1{,}5-0{,}5=1\).</p>'''),
        dict(t='Problema', enun=r'Un huerto rectangular en el Campo de Cartagena tiene 4 m más de largo que de ancho y 96 m² de área. ¿Cuáles son sus dimensiones?',
             sol=r'''<p>Ancho \(x\): \(x(x+4)=96\Rightarrow x^2+4x-96=0\Rightarrow x=\frac{-4\pm20}{2}\): \(x=8\) o \(x=-12\) (no vale).</p><p class="sol-ok">8 m × 12 m.</p>'''),
    ],
    test=[
        dict(q=r'¿Cuántas soluciones reales tiene \(x^2+x+1=0\)?', o=[
            ('Ninguna', True, r'\(\Delta=1-4=-3<0\).'),
            ('Una', False, 'Calcula el discriminante.'),
            ('Dos', False, 'El discriminante es negativo.'),
            ('Infinitas', False, 'No.')]),
        dict(q=r'Las soluciones de \(x^2-7x=0\) son…', o=[
            ('0 y 7', True, r'\(x(x-7)=0\).'),
            ('solo 7', False, 'Se pierde x = 0 si se divide entre x.'),
            (r'\(\pm\sqrt7\)', False, 'Eso sería x² = 7.'),
            ('0 y −7', False, 'Revisa el signo.')]),
        dict(q=r'La solución de \(3(x-2)=x+4\) es…', o=[
            ('x = 5', True, r'\(3x-6=x+4\Rightarrow 2x=10\).'),
            ('x = 1', False, 'Revisa el paréntesis: 3 multiplica también al 2.'),
            ('x = 3', False, 'Comprueba sustituyendo.'),
            ('x = −5', False, 'Revisa los signos al trasponer.')]),
        dict(q='Si las soluciones son 2 y 5, la ecuación puede ser…', o=[
            (r'\(x^2-7x+10=0\)', True, 'Suma 7, producto 10.'),
            (r'\(x^2+7x+10=0\)', False, 'Daría −2 y −5.'),
            (r'\(x^2-10x+7=0\)', False, 'Están cambiados.'),
            (r'\(x^2-3x+10=0\)', False, 'No.')]),
    ],
    trucos=['Si a es negativo, multiplica todo por −1 antes de usar la fórmula.', 'Comprueba con la suma y el producto de soluciones.', 'Si b y c son pares, simplifica antes.'],
    errores=[r'Olvidar el \(\pm\).', 'Olvidar multiplicar todos los términos por el m.c.m.', 'Dividir entre x y perder la solución 0.'],
    videos=[('II8ChOgDsoY', 'Resolución de ecuaciones de primer grado (1.º y 2.º ESO)', 'Mates con Tomate')],
    mas=r'''<p>La fórmula de segundo grado ya la usaban los matemáticos de Bagdad hace más de mil años con métodos geométricos («completar el cuadrado»). Intenta deducir la fórmula tú mismo completando el cuadrado en \(x^2+bx+c=0\).</p>''',
)
