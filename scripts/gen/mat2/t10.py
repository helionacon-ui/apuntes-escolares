from svgs import *


def figs():
    # 1. sumas de Riemann
    f = lambda x: 0.4 * x * x + 0.6
    p = Plot(400, 290, (-0.2, 4.4), (-0.3, 7.6), 30).axes([1, 2, 3, 4], [2, 4, 6])
    n, a, b = 8, 0, 4
    h = (b - a) / n
    for i in range(n):
        x0 = a + i * h
        p.rect(x0, 0, h, f(x0 + h / 2), AC, .22, AC)
    p.curve(f, 0, 4.2, C4, 3)
    p.label(2, 7.0, 'n = 8 rectángulos', FG, 14, bold=True)
    f1 = p.render('La integral definida como límite de sumas de áreas de rectángulos')
    # 2. área entre curvas
    p = Plot(400, 290, (-0.6, 2.6), (-0.6, 4.6), 30).axes([1, 2], [1, 2, 3, 4])
    p.shade(lambda x: 2 * x, lambda x: x * x, 0, 2, C6, .28)
    p.curve(lambda x: 2 * x, -0.4, 2.3, AC).curve(lambda x: x * x, -0.5, 2.1, C4)
    p.label(2.25, 4.35, 'y = 2x', AC, 14, 'end', True).label(1.55, 1.25, 'y = x²', C4, 14, 'start', True)
    p.label(1.0, 1.45, '4/3', FG, 17, bold=True)
    p.dot(0, 0, FG, 4).dot(2, 4, FG, 4)
    f2 = p.render('Área entre la recta y = 2x y la parábola y = x al cuadrado entre 0 y 2')
    return [('Área como suma de rectángulos', f1, 'Con más rectángulos, más finos, la suma se acerca al área exacta. Ese límite es \\(\\int_a^b f(x)\\,dx\\).'),
            ('Área entre dos curvas', f2, 'Se integra «la de arriba menos la de abajo» entre los puntos de corte: \\(\\int_0^2(2x-x^2)\\,dx=\\frac43\\).')]


T = dict(
    n=10, id='integral-definida', titulo='Integral definida y cálculo de áreas', bloque='Análisis', saberes=['B1', 'B2', 'B3'],
    objetivo='Interpretar la integral definida como un área, calcularla con la regla de Barrow, usar el teorema fundamental del cálculo y hallar áreas de recintos limitados por una o dos curvas.',
    flash=[
        '\\(\\int_a^bf(x)\\,dx\\): área con signo bajo la curva (lo de debajo del eje cuenta negativo).',
        'Barrow: \\(\\int_a^bf=F(b)-F(a)\\), con \\(F\\) cualquier primitiva.',
        'TFC: si \\(G(x)=\\int_a^xf(t)\\,dt\\), entonces \\(G\'(x)=f(x)\\).',
        'Área con el eje: corta en los ceros de \\(f\\) y suma valores absolutos.',
        'Área entre curvas: \\(\\int|f-g|\\) entre los puntos de corte.',
    ],
    cero=[
        'Calcular el área de un rectángulo es fácil. Pero ¿y el área de una playa con forma curva, como la de la Cala Cortina vista desde arriba? La idea de Arquímedes, perfeccionada siglos después, es partirla en rectángulos muy finos, sumar sus áreas y ver a qué número se acerca esa suma cuando los rectángulos son cada vez más estrechos.',
        'Ese número es la integral definida. Lo sorprendente es que no hace falta sumar infinitos rectángulos: basta con una primitiva de la función, evaluada en los dos extremos y restada. Eso dice la regla de Barrow, y es lo que une las dos mitades del Análisis: derivar e integrar son operaciones inversas.',
        'Con esa herramienta, calcular áreas se convierte en una receta: buscar dónde se cortan las curvas, decidir cuál va por encima y restar.',
    ],
    fondo=[
        ('Definición y propiedades', r'''<p>\(\int_a^bf(x)\,dx\) es el límite de las sumas de Riemann \(\sum f(x_i)\Delta x\) al hacer los rectángulos infinitamente finos. Toda función continua en \([a,b]\) es integrable.</p>
<ul><li>\(\int_a^af=0\); \(\int_b^af=-\int_a^bf\).</li><li>\(\int_a^bf=\int_a^cf+\int_c^bf\).</li><li>Lineal: \(\int(\alpha f+\beta g)=\alpha\int f+\beta\int g\).</li></ul>'''),
        ('Teorema fundamental y regla de Barrow', r'''<p>Si \(f\) es continua, la función «área acumulada» \(G(x)=\int_a^xf(t)\,dt\) es derivable y \(G'(x)=f(x)\). Consecuencia:</p>
<div class="eqd">\[\int_a^bf(x)\,dx=\Big[F(x)\Big]_a^b=F(b)-F(a)\]</div>
<p>Con límites variables: \(\dfrac{d}{dx}\int_a^{h(x)}f(t)\,dt=f(h(x))\,h'(x)\).</p>
<p><b>Teorema del valor medio integral</b>: existe \(c\in[a,b]\) con \(\int_a^bf=f(c)(b-a)\).</p>'''),
        ('Área entre una curva y el eje OX', r'''<ol class="pasos"><li>Halla los ceros de \(f\) dentro de \([a,b]\).</li><li>Parte la integral en esos puntos.</li><li>Suma los valores absolutos de cada trozo.</li></ol>
<div class="box trap"><b>Cuidado</b> Si integras de golpe una función que cambia de signo, las partes de abajo restan y el resultado <b>no</b> es el área. \(\int_{-1}^1(x^3-x)\,dx=0\), pero el área es \(\frac12\).</div>'''),
        ('Área entre dos curvas', r'''<div class="eqd">\[A=\int_a^b|f(x)-g(x)|\,dx\]</div>
<ol class="pasos"><li>Resuelve \(f(x)=g(x)\) para hallar los cortes.</li><li>En cada tramo, decide qué función va por encima (sustituye un valor intermedio).</li><li>Integra «arriba menos abajo» en cada tramo y suma.</li></ol>
<div class="box key"><b>Idea clave</b> Haz siempre un esbozo del recinto: evita restar al revés y te dice si el resultado es razonable.</div>'''),
    ],
    reel='m2-t10-area', sim=('riemann', 'Sumas de Riemann y área exacta', 'Mueve el número de rectángulos y el intervalo: la suma se acerca al valor de Barrow. Cambia también la función.'),
    ejemplos=[
        dict(t='Área entre una recta y una parábola', enun=r'Calcula el área del recinto limitado por \(y=2x\) e \(y=x^2\).',
             sol=r'''<p>Cortes: \(x^2=2x\Rightarrow x=0,\ x=2\). En \(x=1\): \(2&gt;1\), la recta va por encima.</p>
<p>\(A=\int_0^2(2x-x^2)\,dx=\left[x^2-\frac{x^3}{3}\right]_0^2=4-\frac83=\frac43\).</p><p class="sol-ok">\(A=\frac43\approx1{,}33\) u².</p>'''),
        dict(t='Función que cambia de signo', enun=r'Halla el área entre \(f(x)=x^3-x\) y el eje OX en \([-1,1]\).',
             sol=r'''<p>Ceros: \(x(x^2-1)=0\Rightarrow x=-1,0,1\). En \((-1,0)\) es positiva y en \((0,1)\) negativa. Por simetría (función impar), las dos partes miden lo mismo:</p>
<p>\(\int_{-1}^0(x^3-x)\,dx=\left[\frac{x^4}{4}-\frac{x^2}{2}\right]_{-1}^0=0-\left(\frac14-\frac12\right)=\frac14\).</p><p class="sol-ok">\(A=2\cdot\frac14=\frac12\) u². (Integrando de golpe saldría 0: no es el área.)</p>'''),
        dict(t='Un límite de integración desconocido', enun=r'Halla \(a&gt;0\) para que \(\int_0^a(2x+1)\,dx=6\).',
             sol=r'''<p>\(\left[x^2+x\right]_0^a=a^2+a=6\Rightarrow a^2+a-6=0\Rightarrow a=2\) o \(a=-3\).</p><p class="sol-ok">Como \(a&gt;0\), \(a=2\).</p>'''),
    ],
    test=[
        dict(q='\\(\\int_{0}^{\\pi}\\sin x\\,dx\\) vale…', o=[
            ('2', True, '\\([-\\cos x]_0^{\\pi}=1-(-1)=2\\).'),
            ('0', False, 'Sería en \\([0,2\\pi]\\), donde la parte negativa compensa la positiva.'),
            ('\\(\\pi\\)', False, 'No es el área de un rectángulo de base \\(\\pi\\) y altura 1.'),
            ('−2', False, 'Error de signo al evaluar \\(-\\cos x\\).')]),
        dict(q='Si \\(G(x)=\\int_1^{x}e^{t^2}dt\\), \\(G\'(x)\\) es…', o=[
            ('\\(e^{x^2}\\)', True, 'Teorema fundamental: se sustituye la variable en el integrando.'),
            ('\\(2xe^{x^2}\\)', False, 'Ese factor \\(2x\\) aparecería si el límite superior fuera \\(x^2\\).'),
            ('No se puede calcular', False, 'No hace falta la primitiva para derivar: basta el teorema fundamental.'),
            ('\\(e^{x^2}-e\\)', False, 'Eso confunde derivar \\(G\\) con aplicar Barrow.')]),
        dict(q='Para el área entre dos curvas, lo primero es…', o=[
            ('Hallar sus puntos de corte', True, 'Son los límites de integración y separan los tramos.'),
            ('Derivar las dos funciones', False, 'Las derivadas no intervienen en el cálculo del área.'),
            ('Integrar cada una de 0 a 1', False, 'Los límites los dan los cortes, no un intervalo fijo.'),
            ('Multiplicar las funciones', False, 'El área se calcula con su diferencia.')]),
        dict(q='\\(\\int_{-2}^{2}x^3\\,dx=0\\). ¿Significa que el área es 0?', o=[
            ('No: las partes positiva y negativa se compensan', True, 'El área es \\(2\\int_0^2x^3dx=8\\).'),
            ('Sí, siempre que la integral sea 0', False, 'La integral cuenta con signo; el área no.'),
            ('Sí, porque \\(x^3\\) es impar', False, 'Que sea impar explica la compensación, no que no haya área.'),
            ('No se puede saber', False, 'Se puede: partiendo en el 0.')]),
    ],
    trucos=['Esboza el recinto aunque no lo pidan: 30 segundos que evitan restar al revés.',
            'Si la función es par o impar e integras en \\([-a,a]\\), aprovecha la simetría.',
            'Comprueba el orden de magnitud: un área nunca puede ser negativa.'],
    errores=['Integrar de golpe una función que cambia de signo.', 'Olvidar los paréntesis al restar \\(F(b)-F(a)\\).', 'Tomar límites de integración que no son los puntos de corte.'],
    videos=[('uKjS9M1YQTE', 'Área comprendida entre varias curvas', 'Mates con Andrés'),
            ('nRWHVUsnjpM', 'Área entre una función y el eje X', 'Mates con Andrés')],
    mas=r'''<p>Las integrales no solo miden áreas: dan volúmenes de sólidos de revolución, longitudes de curvas, el trabajo de una fuerza variable, la masa de una barra con densidad variable o la probabilidad en una distribución continua (tema 12). En la universidad se integra en dos y tres dimensiones, y el teorema fundamental se generaliza a los teoremas de Green, Stokes y Gauss, en los que se basa el electromagnetismo.</p>''',
)
