from svgs import *


def figs():
    f = lambda x: x * x
    g = lambda x: x + 2
    P = Plot(400, 290, (-2, 3), (-1, 6), 32).axes([-1, 1, 2], [2, 4])
    P.shade(g, f, -1, 2, AC, .22).curve(f, -2, 3).curve(g, -2, 3, C4)
    P.dot(-1, 1, FG, 4, '(−1, 1)', -8, -8, 'end').dot(2, 4, FG, 4, '(2, 4)', 8, 0)
    P.label(0.5, 1.6, 'A = 9/2', FG, 15, bold=True)
    f1 = P.render('Recinto entre la parábola y igual a x cuadrado y la recta y igual a x más 2')
    h = lambda x: x * x - 4
    P = Plot(400, 270, (-3, 3), (-5, 3), 32).axes([-2, -1, 1, 2], [-4, -2, 2])
    P.shade(lambda x: 0, h, -2, 2, C4, .22).curve(h, -3, 3)
    P.label(0, -2.2, '∫ = −32/3', C4, 14, bold=True).label(0, 1.8, 'área = 32/3', FG, 14, bold=True)
    f2 = P.render('Recinto bajo el eje: la integral es negativa y el área es su valor absoluto')
    return [('Área entre dos curvas', f1, 'Se integra «la de arriba menos la de abajo» entre los puntos de corte.'),
            ('Si la función está bajo el eje', f2, 'La integral sale negativa; el área es su valor absoluto.')]


T = dict(
    n=6, id='integrales', titulo='Integrales y cálculo de áreas', bloque='Análisis', saberes=['B1', 'D5'],
    objetivo='Calcular primitivas inmediatas, aplicar la regla de Barrow y calcular áreas bajo una curva y entre dos curvas, interpretándolas en contextos económicos.',
    flash=[
        '\\(\\int x^n\\,dx=\\frac{x^{n+1}}{n+1}+C\\) (\\(n\\neq-1\\)); \\(\\int\\frac1x\\,dx=\\ln|x|+C\\); \\(\\int e^{kx}dx=\\frac{e^{kx}}k+C\\).',
        'Barrow: \\(\\int_a^bf(x)\\,dx=F(b)-F(a)\\).',
        'Linealidad: \\(\\int(f+g)=\\int f+\\int g\\), \\(\\int kf=k\\int f\\); y \\(\\int_a^b+\\int_b^c=\\int_a^c\\).',
        'Área: halla los cortes con el eje y suma el valor absoluto de cada trozo.',
        'Entre dos curvas: \\(\\int_a^b(\\text{arriba}-\\text{abajo})\\,dx\\) entre los cortes.',
    ],
    cero=[
        'Integrar es lo contrario de derivar: si conoces el ritmo al que cambia algo (por ejemplo, el ingreso marginal), la integral te devuelve la cantidad total (el ingreso).',
        'La integral definida tiene además un significado geométrico muy útil: el área bajo una curva. Si una gráfica muestra los litros por hora que entran en un embalse, el área bajo ella son los litros totales.',
        'Para calcularla no hace falta sumar rectángulos: basta encontrar una primitiva y restar sus valores en los extremos (regla de Barrow).',
    ],
    fondo=[
        ('Primitivas inmediatas', r'''<div class="eqd">\[\int k\,dx=kx+C\quad\int x^n\,dx=\frac{x^{n+1}}{n+1}+C\quad\int\frac1x\,dx=\ln|x|+C\quad\int e^{x}dx=e^x+C\]</div>
<p>Con una función «de dentro» lineal: \(\int e^{2x}dx=\frac{e^{2x}}{2}+C\), \(\int\frac{1}{x+3}dx=\ln|x+3|+C\), \(\int(2x+1)^3dx=\frac{(2x+1)^4}{8}+C\).</p>
<div class="box key"><b>Idea clave</b> Comprueba derivando: la derivada de tu resultado debe ser el integrando.</div>'''),
        ('Integral definida y Barrow', r'''<div class="eqd">\[\int_a^bf(x)\,dx=\big[F(x)\big]_a^b=F(b)-F(a)\]</div>
<p>Propiedades: \(\int_a^a f=0\), \(\int_b^a f=-\int_a^b f\), \(\int_a^bf+\int_b^cf=\int_a^cf\), \(\int_a^b(f+k)=\int_a^bf+k(b-a)\).</p>'''),
        ('Área bajo una curva', r'''<ol class="pasos"><li>Cortes de \(f\) con el eje \(X\) dentro del intervalo.</li><li>Integra en cada trozo.</li><li>Suma los valores absolutos.</li></ol>
<div class="box trap"><b>Cuidado</b> Si la función cambia de signo y no partes el intervalo, las partes positiva y negativa se restan y el «área» sale demasiado pequeña.</div>'''),
        ('Área entre dos curvas', r'''<p>Iguala \(f(x)=g(x)\) para obtener los cortes \(a\) y \(b\). Mira cuál está arriba con un punto intermedio y calcula</p>
<div class="eqd">\[A=\int_a^b\big(f(x)-g(x)\big)\,dx\qquad (f\ \text{arriba})\]</div>
<p>Si se cortan más de dos veces, parte el intervalo en cada corte.</p>'''),
    ],
    reel='mc-t6-areas', sim=('riemann', 'Sumas de Riemann y área exacta', 'Aumenta el número de rectángulos: la suma se acerca al valor que da Barrow.'),
    ejemplos=[
        dict(t='Primitivas', enun=r'Calcula \(\int(3x^2-4x+5)\,dx\) y \(\int\left(e^{2x}+\frac{2}{x}\right)dx\).',
             sol=r'''<p>\(\int(3x^2-4x+5)\,dx=x^3-2x^2+5x+C\).</p><p>\(\int\left(e^{2x}+\frac2x\right)dx=\frac{e^{2x}}{2}+2\ln|x|+C\).</p><p class="sol-ok">Comprobación derivando: sale el integrando ✓.</p>'''),
        dict(t='Área bajo el eje', enun=r'Calcula el área entre \(f(x)=x^2-4\) y el eje \(X\).',
             sol=r'''<p>Cortes: \(x=\pm2\). En \([-2,2]\), \(f\le0\).</p><p>\(\int_{-2}^{2}(x^2-4)\,dx=\left[\frac{x^3}{3}-4x\right]_{-2}^{2}=\left(\frac83-8\right)-\left(-\frac83+8\right)=-\frac{32}{3}\).</p>
<p class="sol-ok">Área \(=\frac{32}{3}\approx10{,}67\) u².</p>'''),
        dict(t='Área entre dos curvas', enun=r'Calcula el área encerrada entre \(f(x)=x^2\) y \(g(x)=x+2\).',
             sol=r'''<p>Cortes: \(x^2=x+2\iff x=-1,\ x=2\). En \(x=0\): \(g=2&gt;f=0\), la recta está arriba.</p>
<p>\(A=\int_{-1}^{2}(x+2-x^2)\,dx=\left[\frac{x^2}{2}+2x-\frac{x^3}{3}\right]_{-1}^{2}=\frac{10}{3}-\left(-\frac76\right)=\frac92\).</p><p class="sol-ok">\(A=\frac92=4{,}5\) u².</p>'''),
    ],
    test=[
        dict(q='\\(\\int\\frac{1}{x}\\,dx\\) es…', o=[
            ('\\(\\ln|x|+C\\)', True, 'Es la excepción de la regla de las potencias.'),
            ('\\(\\frac{x^0}{0}+C\\)', False, 'La regla de las potencias no vale para \\(n=-1\\).'),
            ('\\(-\\frac1{x^2}+C\\)', False, 'Eso es la derivada de \\(\\frac1x\\).'),
            ('\\(x+C\\)', False, 'Su derivada es 1.')]),
        dict(q='Si \\(\\int_0^2f(x)\\,dx=4\\), entonces \\(\\int_0^2(f(x)+3)\\,dx\\) es…', o=[
            ('10', True, '\\(4+3\\cdot2=10\\).'),
            ('7', False, 'La constante 3 se integra en un intervalo de longitud 2.'),
            ('12', False, 'No se multiplica la integral por 3.'),
            ('4', False, 'La constante suma.')]),
        dict(q='\\(\\int_{-1}^{1}x\\,dx=0\\). El área entre \\(y=x\\) y el eje en \\([-1,1]\\) es…', o=[
            ('1', True, 'Dos triángulos de área ½: la integral se anula pero el área no.'),
            ('0', False, 'El área nunca es negativa ni se compensa.'),
            ('½', False, 'Es solo uno de los dos triángulos.'),
            ('2', False, 'Cada triángulo mide ½.')]),
        dict(q='Para el área entre \\(f\\) y \\(g\\) que se cortan en \\(a\\) y \\(b\\)…', o=[
            ('Integras (la de arriba − la de abajo) entre a y b', True, 'Así el integrando es positivo.'),
            ('Integras f y g por separado entre 0 y b', False, 'Los límites son los cortes.'),
            ('Multiplicas las integrales', False, 'Se restan.'),
            ('Basta con integrar la de arriba', False, 'Falta restar la de abajo.')]),
    ],
    trucos=['Dibuja aproximadamente las funciones antes de integrar.', 'Escribe los corchetes de Barrow con cuidado: casi todos los errores están en los signos.', 'Da el área con unidades (u²) y, si se puede, también en forma decimal.'],
    errores=['Olvidar la constante \\(C\\) en las indefinidas.', 'No partir el intervalo cuando la función cambia de signo.', 'Restar al revés en el área entre curvas.'],
    videos=[('nRWHVUsnjpM', 'Área entre una función y el eje X', 'Mates con Andrés'),
            ('uKjS9M1YQTE', 'Área comprendida entre varias curvas', 'Mates con Andrés')],
    mas=r'''<p>En economía, el área entre la curva de demanda y el precio de mercado es el <b>excedente del consumidor</b>: lo que los compradores se «ahorran» respecto a lo que estarían dispuestos a pagar. También se integran tasas de crecimiento para obtener poblaciones o ingresos acumulados.</p>''',
)
