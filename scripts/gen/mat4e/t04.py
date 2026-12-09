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
    rows = [('Bicuadrada', 'x⁴ − 5x² + 4 = 0 → cambio t = x²', AC), ('Racional', 'quitar denominadores con el m.c.m.', C2),
            ('Irracional', 'aislar la raíz y elevar al cuadrado', C3), ('Producto = 0', '(x − 1)(x + 4) = 0 → x = 1 o x = −4', C6),
            ('¡Comprueba!', 'al elevar o multiplicar pueden salir soluciones falsas', C4)]
    f2 = tabla(rows, x2=135, size=12.5, label='Otros tipos de ecuaciones')
    return [('El discriminante', f1, 'Las soluciones de ax² + bx + c = 0 son los cortes de la parábola con el eje X.'),
            ('Otras ecuaciones', f2, 'Casi todas se reducen a una de primer o segundo grado con el truco adecuado.')]


T = dict(
    n=4, id='ecuaciones', titulo='Ecuaciones', bloque='Álgebra', saberes=['D2', 'F1'],
    objetivo='Resolver ecuaciones de primer y segundo grado, bicuadradas, racionales e irracionales sencillas, comprobar las soluciones y plantear problemas con ellas.',
    flash=[
        r'\(ax^2+bx+c=0\Rightarrow x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}\).',
        r'\(\Delta=b^2-4ac\): positivo, dos soluciones; cero, una doble; negativo, ninguna real.',
        r'Incompletas: \(ax^2+bx=0\Rightarrow x(ax+b)=0\); \(ax^2+c=0\Rightarrow x=\pm\sqrt{-c/a}\).',
        r'Bicuadrada: cambio \(t=x^2\) y deshacer con \(x=\pm\sqrt t\).',
        'En racionales e irracionales, comprobar siempre las soluciones.',
    ],
    cero=[
        'Una ecuación es una igualdad con una incógnita que solo se cumple para ciertos valores.',
        'Resolver es encontrar esos valores, haciendo lo mismo a ambos lados.',
        'Las de segundo grado tienen x² y pueden tener 0, 1 o 2 soluciones.',
    ],
    fondo=[
        ('Segundo grado', r'''<p>La fórmula general resuelve cualquier \(ax^2+bx+c=0\). Ejemplo: \(x^2-x-6=0\): \(\Delta=1+24=25\), \(x=\frac{1\pm5}{2}\), es decir \(x=3\) o \(x=-2\). Comprobación rápida: la suma de las soluciones es \(-b/a\) y el producto \(c/a\). Las <b>incompletas</b> se resuelven sin fórmula: \(3x^2-12=0\Rightarrow x^2=4\Rightarrow x=\pm2\); \(x^2-5x=0\Rightarrow x(x-5)=0\Rightarrow x=0\) o \(x=5\).</p>'''),
        ('Bicuadradas', r'''<p>\(ax^4+bx^2+c=0\). Con \(t=x^2\) queda \(at^2+bt+c=0\). Para \(x^4-5x^2+4=0\): \(t^2-5t+4=0\Rightarrow t=1\) o \(t=4\), luego \(x=\pm1\), \(x=\pm2\). Si alguna \(t\) es negativa, no da soluciones reales.</p>'''),
        ('Racionales e irracionales', r'''<p><b>Racionales</b> (con x en el denominador): se multiplica todo por el m.c.m. de los denominadores y se descartan las soluciones que los anulen. <b>Irracionales</b>: se aísla la raíz y se elevan al cuadrado los dos miembros. Elevar puede introducir soluciones falsas: en \(\sqrt{x+2}=x\) sale \(x^2-x-2=0\), con \(x=2\) y \(x=-1\); al comprobar, \(\sqrt1=1\ne-1\), así que solo vale \(x=2\).</p>'''),
        ('Plantear problemas', r'''<p>1) Elige la incógnita y escribe qué significa. 2) Traduce el enunciado a una ecuación. 3) Resuelve. 4) Comprueba que la solución tiene sentido: una longitud negativa o un número de personas decimal se descartan.</p>
<div class="box trap"><b>Cuidado</b> No dividas los dos miembros entre x: perderías la solución x = 0.</div>'''),
    ],
    reel='m4-t4-ecuaciones', sim=('segundo', 'Ecuación de segundo grado', 'Mueve a, b y c: verás la parábola, el discriminante y las soluciones.'),
    ejemplos=[
        dict(t='Fórmula', enun=r'Resuelve \(2x^2-3x-2=0\).',
             sol=r'''<p>\(\Delta=9+16=25\); \(x=\frac{3\pm5}{4}\).</p><p class="sol-ok">\(x=2\) o \(x=-\frac12\).</p>'''),
        dict(t='Bicuadrada', enun=r'Resuelve \(x^4-10x^2+9=0\).',
             sol=r'''<p>\(t=x^2\): \(t^2-10t+9=0\Rightarrow t=1\) o \(t=9\).</p><p class="sol-ok">\(x=\pm1,\ \pm3\).</p>'''),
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
        dict(q=r'En \(\sqrt{x}=x-2\), la solución válida es…', o=[
            ('x = 4', True, r'\(x=4\): \(\sqrt4=2=4-2\). La otra (x = 1) no cumple.'),
            ('x = 1', False, r'\(\sqrt1=1\ne-1\).'),
            ('x = 1 y x = 4', False, 'Comprueba las dos.'),
            ('ninguna', False, 'Una sí funciona.')]),
        dict(q='Si las soluciones son 2 y 5, la ecuación puede ser…', o=[
            (r'\(x^2-7x+10=0\)', True, 'Suma 7, producto 10.'),
            (r'\(x^2+7x+10=0\)', False, 'Daría −2 y −5.'),
            (r'\(x^2-10x+7=0\)', False, 'Están cambiados.'),
            (r'\(x^2-3x+10=0\)', False, 'No.')]),
    ],
    trucos=['Si a es negativo, multiplica todo por −1 antes de usar la fórmula.', 'Comprueba con la suma y el producto de soluciones.', 'Si b y c son pares, simplifica antes.'],
    errores=[r'Olvidar el \(\pm\).', 'No comprobar las soluciones de una irracional.', 'Dividir entre x y perder la solución 0.'],
    videos=[('x8nGAwdHpKg', 'Ecuaciones bicuadradas: introducción', 'Tus Apuntes de Matemáticas')],
    mas=r'''<p>La fórmula de segundo grado ya la usaban los matemáticos de Bagdad hace más de mil años con métodos geométricos («completar el cuadrado»). Intenta deducir la fórmula tú mismo completando el cuadrado en \(x^2+bx+c=0\).</p>''',
)
