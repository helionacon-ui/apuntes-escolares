from svgs import *


def figs():
    f = lambda x: x ** 3 - 3 * x
    p = Plot(400, 300, (-2.4, 2.4), (-3.2, 3.2), 30).axes([-2, -1, 1, 2], [-2, 2])
    p.curve(f, -2.2, 2.2, AC)
    p.dot(-1, 2, C6, 5, 'máximo (−1, 2)', 8, -10).dot(1, -2, C4, 5, 'mínimo (1, −2)', 8, 20).dot(0, 0, C3, 5, 'inflexión', 8, -8)
    p.seg(-1.8, 2, -0.2, 2, C6, 1.6, '5 4').seg(0.2, -2, 1.8, -2, C4, 1.6, '5 4')
    f1 = p.render('Función x al cubo menos 3x con su máximo, su mínimo y su punto de inflexión')
    # 2. optimización huerto
    A = lambda x: x * (60 - 2 * x)
    p = Plot(400, 300, (-1, 31), (-40, 500), 34).axes([5, 10, 15, 20, 25, 30], [100, 200, 300, 400], 'x (m)', 'Área (m²)')
    p.curve(A, 0, 30, AC).dot(15, 450, C6, 6, 'x = 15 → 450 m²', 8, -10)
    p.seg(15, 0, 15, 450, MU, 1.4, '4 4')
    f2 = p.render('Área del huerto en función del ancho x: el máximo está en x = 15 metros')
    return [('Derivada y forma de la gráfica', f1, 'Donde \\(f\'=0\\) la tangente es horizontal: candidatos a máximo o mínimo. El signo de \\(f\'\\) decide si crece o decrece, y el de \\(f\'\'\\), la curvatura.'),
            ('Optimizar es buscar el pico', f2, 'En el problema del huerto, el área depende del ancho \\(x\\). La derivada se anula justo en la cima de la parábola.')]


T = dict(
    n=8, id='derivadas', titulo='Derivadas y sus aplicaciones', bloque='Análisis', saberes=['B5', 'B6', 'B7', 'D1', 'D2', 'D6', 'F1'],
    objetivo='Derivar con soltura, estudiar la derivabilidad, calcular rectas tangentes, monotonía, extremos y curvatura, resolver problemas de optimización y aplicar los teoremas de Rolle y del valor medio.',
    flash=[
        '\\(f\'(a)=\\lim_{h\\to0}\\frac{f(a+h)-f(a)}{h}\\): pendiente de la tangente. Tangente: \\(y-f(a)=f\'(a)(x-a)\\).',
        'Regla de la cadena: \\((f(g(x)))\'=f\'(g(x))\\,g\'(x)\\).',
        '\\(f\'>0\\) crece; \\(f\'<0\\) decrece; \\(f\'=0\\) y cambio de signo: extremo relativo.',
        '\\(f\'\'>0\\) convexa (∪), \\(f\'\'<0\\) cóncava (∩); cambio de curvatura: inflexión.',
        'Optimizar: función de una variable → derivar → igualar a 0 → comprobar que es máximo o mínimo.',
    ],
    cero=[
        'La derivada mide lo rápido que cambia algo. Si un barco sale del puerto de Cartagena y anotamos su posición cada minuto, la derivada es su velocidad en cada instante. Geométricamente, es la pendiente de la recta que «roza» la gráfica en un punto: la tangente.',
        'Saber la pendiente en cada punto dice muchísimo de una función. Si es positiva, la gráfica sube; si es negativa, baja; y donde se hace cero, la gráfica está en una cumbre o en un valle. Así se encuentran los máximos y mínimos sin dibujar.',
        'Y eso tiene una aplicación inmediata: optimizar. Gastar la menor cantidad de material, conseguir la mayor superficie, recorrer la distancia más corta. Todos esos problemas se reducen a escribir una función y buscar dónde su derivada vale cero.',
    ],
    fondo=[
        ('Derivada y derivabilidad', r'''<div class="eqd">\[f'(a)=\lim_{h\to0}\frac{f(a+h)-f(a)}{h}\]</div>
<p>Si \(f\) es derivable en \(a\), es continua en \(a\) (al revés no: \(|x|\) es continua y no derivable en 0, tiene un «pico»). En funciones a trozos se estudia primero la continuidad y luego se comparan las derivadas laterales.</p>'''),
        ('Reglas de derivación', r'''<div class="tw"><table><tr><th>Función</th><th>Derivada</th><th>Función</th><th>Derivada</th></tr>
<tr><td>\(x^n\)</td><td>\(nx^{n-1}\)</td><td>\(\ln u\)</td><td>\(\frac{u'}{u}\)</td></tr>
<tr><td>\(e^u\)</td><td>\(u'e^u\)</td><td>\(a^u\)</td><td>\(u'a^u\ln a\)</td></tr>
<tr><td>\(\sin u\)</td><td>\(u'\cos u\)</td><td>\(\cos u\)</td><td>\(-u'\sin u\)</td></tr>
<tr><td>\(\tan u\)</td><td>\(u'(1+\tan^2u)\)</td><td>\(\arctan u\)</td><td>\(\frac{u'}{1+u^2}\)</td></tr>
<tr><td>\(\sqrt u\)</td><td>\(\frac{u'}{2\sqrt u}\)</td><td>\(\arcsin u\)</td><td>\(\frac{u'}{\sqrt{1-u^2}}\)</td></tr></table></div>
<p>Producto \((uv)'=u'v+uv'\); cociente \(\left(\frac uv\right)'=\frac{u'v-uv'}{v^2}\).</p>'''),
        ('Monotonía, extremos y curvatura', r'''<ol class="pasos"><li>Dominio de \(f\).</li><li>Resuelve \(f'(x)=0\) (y mira dónde no existe \(f'\)).</li><li>Estudia el signo de \(f'\) en cada intervalo: crece donde \(f'&gt;0\), decrece donde \(f'&lt;0\).</li><li>Máximo si \(f'\) pasa de + a −; mínimo si pasa de − a +. (O con \(f''\): \(f''(a)&lt;0\) máximo, \(f''(a)&gt;0\) mínimo.)</li><li>Para la curvatura repite lo mismo con \(f''\).</li></ol>
<div class="box key"><b>Idea clave</b> Responde siempre con intervalos y con los puntos completos \((a,f(a))\), no solo con el valor de \(x\).</div>'''),
        ('Optimización', r'''<ol class="pasos"><li>Dibuja y nombra las variables.</li><li>Escribe la función a optimizar y la <b>condición</b> que liga las variables.</li><li>Usa la condición para dejar la función con <b>una sola variable</b> y fija su dominio.</li><li>Deriva, iguala a 0 y comprueba con \(f''\) o con el signo de \(f'\) que es el máximo o el mínimo pedido.</li><li>Contesta con unidades a lo que se pregunta.</li></ol>'''),
        ('Teoremas de Rolle y del valor medio', r'''<p><b>Rolle.</b> Si \(f\) es continua en \([a,b]\), derivable en \((a,b)\) y \(f(a)=f(b)\), existe \(c\in(a,b)\) con \(f'(c)=0\).</p>
<p><b>Valor medio (Lagrange).</b> Con continuidad y derivabilidad, existe \(c\in(a,b)\) con \(f'(c)=\dfrac{f(b)-f(a)}{b-a}\): en algún momento la velocidad instantánea iguala a la media.</p>
<div class="box trap"><b>Cuidado</b> Antes de aplicar un teorema, comprueba sus hipótesis por escrito. En la PAU de Murcia es habitual que pregunten por qué no se puede aplicar en un caso concreto.</div>'''),
    ],
    reel='m2-t8-optimizacion', sim=('tangente', 'Tangente, monotonía y extremos', 'Arrastra el punto por la curva: verás la recta tangente, su pendiente f′(x) y si la función crece o decrece. Debajo, el problema del huerto.'),
    ejemplos=[
        dict(t='Estudio completo de una cúbica', enun=r'Estudia la monotonía, los extremos y la curvatura de \(f(x)=x^3-3x\).',
             sol=r'''<p>\(f'(x)=3x^2-3=3(x-1)(x+1)=0\Rightarrow x=\pm1\).</p>
<p>Signo de \(f'\): \(+\) en \((-\infty,-1)\), \(-\) en \((-1,1)\), \(+\) en \((1,\infty)\). Crece en \((-\infty,-1)\cup(1,\infty)\) y decrece en \((-1,1)\).</p>
<p>Máximo relativo \((-1,2)\); mínimo relativo \((1,-2)\). \(f''(x)=6x\): cóncava en \((-\infty,0)\), convexa en \((0,\infty)\), inflexión en \((0,0)\).</p>'''),
        dict(t='El huerto junto al muro', enun=r'Con 60 m de valla se quiere cercar un huerto rectangular junto al muro de una casa de campo en el Campo de Cartagena (el lado del muro no lleva valla). ¿Qué dimensiones dan el área máxima?',
             sol=r'''<p>Lados perpendiculares al muro \(x\), lado paralelo \(y\). Condición: \(2x+y=60\Rightarrow y=60-2x\), con \(0&lt;x&lt;30\).</p>
<p>\(A(x)=x(60-2x)=60x-2x^2\); \(A'(x)=60-4x=0\Rightarrow x=15\); \(A''(x)=-4&lt;0\): máximo.</p>
<p class="sol-ok">\(x=15\) m, \(y=30\) m, área máxima 450 m².</p>'''),
        dict(t='Recta tangente', enun=r'Halla la recta tangente a \(f(x)=x\,e^{x}\) en \(x=0\).',
             sol=r'''<p>\(f(0)=0\). \(f'(x)=e^x+xe^x=e^x(1+x)\Rightarrow f'(0)=1\).</p><p class="sol-ok">\(y-0=1\cdot(x-0)\Rightarrow y=x\).</p>'''),
    ],
    test=[
        dict(q='Si \\(f\'(a)=0\\), entonces en \\(x=a\\)…', o=[
            ('Puede haber un máximo, un mínimo o ninguno de los dos', True, 'Hay que mirar el cambio de signo: \\(x^3\\) tiene \\(f\'(0)=0\\) y no tiene extremo.'),
            ('Hay seguro un máximo', False, 'Puede ser mínimo o un punto de inflexión con tangente horizontal.'),
            ('La función no es continua', False, 'Al contrario: si es derivable, es continua.'),
            ('La función vale 0', False, 'Es la derivada la que vale 0, no la función.')]),
        dict(q='La derivada de \\(\\ln(x^2+1)\\) es…', o=[
            ('\\(\\frac{2x}{x^2+1}\\)', True, '\\(\\frac{u\'}{u}\\) con \\(u=x^2+1\\).'),
            ('\\(\\frac{1}{x^2+1}\\)', False, 'Falta multiplicar por la derivada de dentro (regla de la cadena).'),
            ('\\(2x\\ln(x^2+1)\\)', False, 'Eso mezcla la derivada de dentro con la función original.'),
            ('\\(\\frac{1}{2x}\\)', False, 'No es la derivada del logaritmo.')]),
        dict(q='Si \\(f\'\'(a)<0\\) y \\(f\'(a)=0\\), en \\(a\\) hay…', o=[
            ('Un máximo relativo', True, 'Cóncava (∩) con tangente horizontal: cumbre.'),
            ('Un mínimo relativo', False, 'Sería con \\(f\'\'(a)>0\\).'),
            ('Un punto de inflexión', False, 'Para inflexión, \\(f\'\'\\) cambia de signo (normalmente \\(f\'\'(a)=0\\)).'),
            ('Nada que se pueda saber', False, 'El criterio de la segunda derivada lo decide.')]),
        dict(q='\\(f(x)=|x|\\) en \\(x=0\\) es…', o=[
            ('Continua pero no derivable', True, 'Las derivadas laterales son −1 y 1: hay un pico.'),
            ('Derivable pero no continua', False, 'Imposible: derivable implica continua.'),
            ('Continua y derivable', False, 'Las derivadas laterales no coinciden.'),
            ('Ni continua ni derivable', False, 'Se dibuja sin levantar el lápiz: es continua.')]),
    ],
    trucos=['Si un problema de optimización se atasca, no es un fracaso: vuelve al dibujo, nombra de nuevo las variables y revisa la relación entre ellas. Equivocarse y corregir es parte de aprender.',
            'En optimización, escribe el dominio de la variable: a veces el máximo está en un extremo del intervalo.',
            'Factoriza \\(f\'\\) antes de estudiar el signo: la tabla de signos sale sola.',
            'Para la tangente necesitas dos números: \\(f(a)\\) y \\(f\'(a)\\). Calcúlalos aparte antes de escribir la recta.'],
    errores=['Olvidar la regla de la cadena.', 'Dar el máximo como «x = 15» sin decir el área.', 'Concluir «máximo» con \\(f\'=0\\) sin comprobarlo.', 'Aplicar Rolle sin comprobar \\(f(a)=f(b)\\).'],
    videos=[('xPtfVBnvvkk', 'Optimización desde cero: el método en 7 pasos', 'Seletube'),
            ('MbM7Lsa61KY', 'El problema más típico de optimización', 'seletube')],
    mas=r'''<p>La derivada es el idioma de la Física (velocidad, aceleración, potencia), de la Economía (coste marginal) y de la Biología (crecimiento de poblaciones). En la universidad llegan las <b>derivadas parciales</b> (funciones de varias variables) y las <b>ecuaciones diferenciales</b>, que relacionan una función con su derivada: así se modelan el enfriamiento de un café, la carga de un condensador o la propagación de una epidemia. Y el entrenamiento de las redes neuronales es optimización pura: bajar por la pendiente (el gradiente) de una función de error.</p>''',
)
