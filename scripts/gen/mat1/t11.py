from svgs import *
from ._fig import tabla


def figs():
    P = Plot(420, 300, (-0.5, 4), (-1, 9), pad=34)
    P.axes(xt=[1, 2, 3], yt=[2, 4, 6, 8], xl='x', yl='y')
    f = lambda x: x * x / 2 + 0.5
    P.curve(f, -0.3, 3.9, c=AC)
    P.curve(lambda x: 2 * (x - 2) + f(2), 0.6, 3.6, c=C4, w=2.2)
    P.curve(lambda x: f(1) + (f(3.2) - f(1)) / 2.2 * (x - 1), 0.4, 3.7, c=C2, w=1.8, dash='6 5')
    P.dot(2, f(2), C4, 5, label='a', dx=-16, dy=-6); P.dot(1, f(1), C2, 4); P.dot(3.2, f(3.2), C2, 4)
    P.label(3.7, 8.6, 'tangente: pendiente f′(a)', C4, 12.5, 'end'); P.label(3.95, 4.0, 'secante: TVM', C2, 12.5, 'end')
    f1 = P.render('Recta secante y recta tangente a una curva')
    rows = [('xⁿ', 'n·xⁿ⁻¹', AC), ('eˣ ; aˣ', 'eˣ ; aˣ·ln a', C2), ('ln x', '1/x', C3), ('sen x ; cos x', 'cos x ; −sen x', C4),
            ('u·v', "u′v + uv′", C5), ('u/v', "(u′v − uv′)/v²", C6), ('f(g(x))', "f′(g(x))·g′(x)", AC)]
    f2 = tabla(rows, x2=120, size=13, label='Tabla de derivadas y reglas')
    return [('De la secante a la tangente', f1, 'Al acercar los dos puntos, la secante se convierte en la tangente y su pendiente en la derivada.'),
            ('Tabla de derivadas', f2, 'Con estas reglas y la de la cadena se deriva cualquier función elemental.')]


T = dict(
    n=11, id='derivadas', titulo='Derivadas y aplicaciones', bloque='Análisis', saberes=['B3', 'F3'],
    objetivo='Entender la derivada como tasa de variación instantánea y como pendiente de la tangente, derivar funciones elementales con las reglas y la regla de la cadena, y aplicarla a tangentes, monotonía, extremos y problemas de optimización sencillos.',
    flash=[
        r"TVM en \([a,b]\): \(\frac{f(b)-f(a)}{b-a}\). Derivada: \(f'(a)=\lim_{h\to0}\frac{f(a+h)-f(a)}h\).",
        r"Tangente en \(a\): \(y-f(a)=f'(a)(x-a)\).",
        r"\(f'>0\) crece; \(f'<0\) decrece; \(f'(a)=0\) con cambio de signo: extremo.",
        r"Cadena: \((f(g(x)))'=f'(g(x))\cdot g'(x)\).",
        r'Derivable implica continua (pero no al revés: \(|x|\) en 0).',
    ],
    cero=[
        'La derivada mide lo rápido que cambia algo: la velocidad es la derivada de la posición.',
        'Geométricamente, es la pendiente de la recta que toca la curva en un punto (la tangente).',
        'Donde una función pasa de subir a bajar, la derivada vale 0: ahí hay un máximo.',
    ],
    fondo=[
        ('Tasa de variación y derivada', r'''<p>La <b>tasa de variación media</b> \(\frac{f(b)-f(a)}{b-a}\) es la pendiente de la secante: si un coche recorre los 50 km de Cartagena a Murcia en 40 minutos, su velocidad media es 75 km/h. La <b>derivada</b> es el límite cuando el intervalo se hace muy pequeño: la velocidad instantánea, la que marca el velocímetro. Por definición, para \(f(x)=x^2\): \(f'(a)=\lim_{h\to0}\frac{(a+h)^2-a^2}{h}=\lim_{h\to0}(2a+h)=2a\).</p>'''),
        ('Reglas de derivación', r'''<p>Derivada de una constante: 0. De \(x^n\): \(nx^{n-1}\) (vale para raíces: \(\sqrt x=x^{1/2}\to\frac1{2\sqrt x}\)). Suma: se derivan los sumandos. <b>Producto</b>: \((uv)'=u'v+uv'\). <b>Cociente</b>: \(\left(\frac uv\right)'=\frac{u'v-uv'}{v^2}\). <b>Cadena</b>: se deriva «de fuera hacia dentro»: \((\mathrm{sen}(3x^2))'=\cos(3x^2)\cdot6x\); \((e^{2x+1})'=2e^{2x+1}\); \((\ln(x^2+1))'=\frac{2x}{x^2+1}\).</p>'''),
        ('Monotonía y extremos', r'''<p>Si \(f'>0\) en un intervalo, \(f\) crece; si \(f'<0\), decrece. Los candidatos a extremo son los puntos con \(f'=0\) (y los puntos donde \(f\) no es derivable). Se estudia el signo de \(f'\) a cada lado: de + a − hay un <b>máximo relativo</b>; de − a +, un <b>mínimo</b>. Para \(f(x)=x^3-3x\): \(f'=3(x-1)(x+1)\); máximo en \((-1,2)\) y mínimo en \((1,-2)\).</p>'''),
        ('Optimización', r'''<p>Se escribe la magnitud a optimizar en función de una variable usando los datos, se deriva, se iguala a 0 y se comprueba que es máximo o mínimo. Con 60 m de valla junto a un muro, el área \(A(x)=x(60-2x)\) es máxima en \(x=15\). Muchos matemáticos, de Fermat a Émilie du Châtelet (que tradujo y comentó a Newton), contribuyeron a estas ideas.</p>
<div class="box trap"><b>Cuidado</b> \(f'(a)=0\) no garantiza un extremo: \(x^3\) tiene derivada 0 en 0 y sigue creciendo.</div>'''),
    ],
    reel='m1-t11-derivadas', sim=('tangente', 'Tangente, monotonía y extremos', 'Arrastra el punto por la curva: verás la recta tangente, su pendiente y dónde la función crece o decrece. Debajo, el huerto de área máxima.'),
    ejemplos=[
        dict(t='Por definición', enun=r'Calcula por la definición la derivada de \(f(x)=3x^2-x\) en \(x=1\).',
             sol=r'''<p>\(\frac{f(1+h)-f(1)}{h}=\frac{3(1+2h+h^2)-(1+h)-2}{h}=\frac{5h+3h^2}{h}=5+3h\to5\).</p><p class="sol-ok">\(f'(1)=5\).</p>'''),
        dict(t='Tangente', enun=r'Halla la tangente a \(f(x)=\frac{x}{x+1}\) en \(x=1\).',
             sol=r'''<p>\(f(1)=\frac12\). \(f'(x)=\frac{(x+1)-x}{(x+1)^2}=\frac1{(x+1)^2}\Rightarrow f'(1)=\frac14\).</p><p class="sol-ok">\(y-\frac12=\frac14(x-1)\), es decir, \(y=\frac14x+\frac14\).</p>'''),
        dict(t='Extremos', enun=r'Estudia monotonía y extremos de \(f(x)=x^3-6x^2+9x\).',
             sol=r'''<p>\(f'(x)=3x^2-12x+9=3(x-1)(x-3)\). Signo: + en \((-\infty,1)\), − en \((1,3)\), + en \((3,\infty)\).</p><p class="sol-ok">Crece en \((-\infty,1)\cup(3,\infty)\), decrece en \((1,3)\). Máximo \((1,4)\), mínimo \((3,0)\).</p>'''),
    ],
    test=[
        dict(q=r'La derivada de \(e^{x^2}\) es…', o=[(r'\(2x\,e^{x^2}\)', True, 'Regla de la cadena.'), (r'\(e^{x^2}\)', False, 'Falta la derivada de dentro.'), (r'\(x^2e^{x^2-1}\)', False, 'No es una potencia.'), (r'\(2e^{x}\)', False, 'No.')]),
        dict(q=r"Si \(f'(x)<0\) en \((2,5)\), en ese intervalo \(f\)…", o=[('decrece', True, 'Pendiente negativa.'), ('crece', False, 'Al revés.'), ('es constante', False, 'Sería f′ = 0.'), ('tiene un máximo', False, 'No necesariamente.')]),
        dict(q=r'La pendiente de la tangente a \(y=x^2\) en \(x=3\) es…', o=[('6', True, "f′(x) = 2x."), ('9', False, 'Es f(3).'), ('3', False, 'No.'), ('2', False, 'No.')]),
        dict(q=r"\((x\,\ln x)'\) es…", o=[(r'\(\ln x+1\)', True, r'\(1\cdot\ln x+x\cdot\frac1x\).'), (r'\(\frac1x\)', False, 'Regla del producto.'), (r'\(\ln x\)', False, 'Falta un término.'), (r'\(x+\ln x\)', False, 'No.')]),
    ],
    trucos=['Simplifica antes de derivar cuando puedas.', 'En la cadena, deriva de fuera hacia dentro y multiplica.', 'Para extremos, haz siempre la tabla de signos de f′.'],
    errores=['Derivar un producto como producto de derivadas.', 'Olvidar la derivada de dentro.', "Dar el extremo sin la coordenada y."],
    videos=[('xPtfVBnvvkk', 'Aplicación de la derivada: optimización en 7 pasos', 'Seletube')],
    mas=r'''<p>Newton llamaba «fluxiones» a las derivadas y Leibniz inventó la notación \(\frac{dy}{dx}\), que aún usamos. Prueba con el simulador a mover el punto y observa dónde la tangente es horizontal.</p>''',
)
