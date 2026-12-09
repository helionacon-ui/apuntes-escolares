from svgs import *
import math


def figs():
    # 1. familia de primitivas
    p = Plot(400, 290, (-2.2, 2.2), (-3, 5), 30).axes([-2, -1, 1, 2], [-2, 2, 4])
    for C, c in ((-2, C3), (0, AC), (2, C4)):
        p.curve(lambda x, C=C: x * x + C, -2.1, 2.1, c, 2.6)
        p.label(2.05, 4.1 + C * 0.25 if C > 0 else (2.4 if C == 0 else 0.6), f'x² {"+" if C >= 0 else "−"} {abs(C)}', c, 13, 'end', True)
    p.seg(0.6, -2.4, 1.6, -0.4, MU, 1.3, '4 3').seg(0.6, -0.4, 1.6, 1.6, MU, 1.3, '4 3').seg(0.6, 1.6, 1.6, 3.6, MU, 1.3, '4 3')
    p.label(-1.2, -2.6, 'misma pendiente 2x en cada x', MU, 13)
    f1 = p.render('Las primitivas de 2x son x al cuadrado más una constante: curvas paralelas desplazadas en vertical')
    # 2. ALPES
    b = ''
    letras = [('A', 'Arcos', 'arctan x, arcsen x'), ('L', 'Logaritmos', 'ln x'), ('P', 'Polinomios', 'x, x², …'), ('E', 'Exponenciales', 'eˣ, 2ˣ'), ('S', 'Senos y cosenos', 'sen x, cos x')]
    for i, (l, nom, ej) in enumerate(letras):
        y = 14 + i * 46
        b += f'<rect x="14" y="{y}" width="40" height="38" rx="9" fill="{AC}"/>' + txt(34, y + 27, l, '#fff', 21, bold=True)
        b += txt(66, y + 18, nom, FG, 15, 'start', True) + txt(66, y + 34, ej, MU, 13, 'start')
    b += arrow_defs() + line(290, 30, 290, 230, C4, 3, arrow=True)
    b += txt(300, 60, 'antes en la', C4, 14, 'start') + txt(300, 78, 'lista → u', C4, 14, 'start', True)
    b += txt(300, 200, 'después → dv', C3, 14, 'start', True)
    f2 = svg(420, 250, b, 'Regla ALPES para elegir u en la integración por partes')
    return [('Infinitas primitivas', f1, 'Si \\(F\'=f\\), también \\((F+C)\'=f\\). Todas las primitivas son la misma curva desplazada en vertical: por eso se escribe \\(+C\\).'),
            ('ALPES: quién es u', f2, 'En \\(\\int u\\,dv=uv-\\int v\\,du\\), elige como \\(u\\) la función que aparece antes en la lista: Arcos, Logaritmos, Polinomios, Exponenciales, Senos.')]


T = dict(
    n=9, id='primitivas', titulo='Integral indefinida: cálculo de primitivas', bloque='Análisis', saberes=['B3'],
    objetivo='Calcular primitivas inmediatas y aplicar los métodos de cambio de variable, integración por partes y descomposición en fracciones simples.',
    flash=[
        '\\(F\\) es primitiva de \\(f\\) si \\(F\'=f\\). \\(\\int f(x)\\,dx=F(x)+C\\).',
        'Inmediatas «compuestas»: \\(\\int u\'u^n=\\frac{u^{n+1}}{n+1}\\), \\(\\int\\frac{u\'}{u}=\\ln|u|\\), \\(\\int u\'e^u=e^u\\).',
        'Partes: \\(\\int u\\,dv=uv-\\int v\\,du\\) (ALPES para elegir \\(u\\)).',
        'Cambio de variable: \\(t=g(x)\\), \\(dt=g\'(x)dx\\), y deshacer el cambio al final.',
        'Racionales: si grado arriba ≥ grado abajo, divide; luego fracciones simples.',
    ],
    cero=[
        'Integrar es deshacer una derivada. Si derivar es pasar de la posición de un barco a su velocidad, integrar es lo contrario: conocida la velocidad en cada instante, reconstruir por dónde ha ido.',
        'El problema es que la vuelta no es única: si sumas una constante a una función, su derivada no cambia. Por eso una integral indefinida no da una función, da una familia entera, y se escribe \\(+C\\) al final.',
        'Derivar es mecánico; integrar, no siempre. Hay que reconocer patrones, y cuando no se ven a la primera, transformar la integral con alguno de los tres métodos de este tema hasta que aparezca una que sí sabemos hacer.',
    ],
    fondo=[
        ('Tabla de integrales inmediatas', r'''<div class="tw"><table><tr><th>\(\int\)</th><th>Primitiva</th><th>\(\int\)</th><th>Primitiva</th></tr>
<tr><td>\(u'u^n\ (n\neq-1)\)</td><td>\(\frac{u^{n+1}}{n+1}\)</td><td>\(\frac{u'}{u}\)</td><td>\(\ln|u|\)</td></tr>
<tr><td>\(u'e^u\)</td><td>\(e^u\)</td><td>\(u'a^u\)</td><td>\(\frac{a^u}{\ln a}\)</td></tr>
<tr><td>\(u'\cos u\)</td><td>\(\sin u\)</td><td>\(u'\sin u\)</td><td>\(-\cos u\)</td></tr>
<tr><td>\(\frac{u'}{\cos^2u}\)</td><td>\(\tan u\)</td><td>\(\frac{u'}{1+u^2}\)</td><td>\(\arctan u\)</td></tr>
<tr><td>\(\frac{u'}{\sqrt{1-u^2}}\)</td><td>\(\arcsin u\)</td><td>\(\frac{u'}{2\sqrt u}\)</td><td>\(\sqrt u\)</td></tr></table></div>
<div class="box key"><b>Idea clave</b> Si «casi» está la derivada de dentro, ajusta la constante: \(\int x\,e^{x^2}dx=\frac12\int2x\,e^{x^2}dx=\frac12e^{x^2}+C\).</div>'''),
        ('Cambio de variable', r'''<ol class="pasos"><li>Elige \(t=g(x)\) (lo que está «dentro» de algo complicado).</li><li>Calcula \(dt=g'(x)\,dx\) y despeja \(dx\).</li><li>Sustituye: todo debe quedar en \(t\). Si queda alguna \(x\), el cambio no era el adecuado (o hay que despejarla).</li><li>Integra en \(t\) y <b>deshaz el cambio</b>.</li></ol>'''),
        ('Integración por partes', r'''<div class="eqd">\[\int u\,dv=u\,v-\int v\,du\]</div>
<p>Sale de derivar un producto: \((uv)'=u'v+uv'\). Se usa con productos de familias distintas (polinomio × exponencial, polinomio × seno, logaritmo, arcotangente…). A veces hay que aplicarla dos veces; con \(e^x\sin x\) se obtiene una ecuación con la integral inicial a los dos lados (integral «cíclica»).</p>
<div class="box trap"><b>Cuidado</b> El signo menos afecta a toda la integral que queda. Si la segunda integral es más difícil que la primera, cambia la elección de \(u\).</div>'''),
        ('Integrales racionales', r'''<p>Para \(\int\frac{P(x)}{Q(x)}dx\):</p>
<ol class="pasos"><li>Si \(\operatorname{grado}P\ge\operatorname{grado}Q\), divide: \(\frac PQ=C(x)+\frac{R(x)}{Q(x)}\).</li><li>Factoriza \(Q\) (raíces reales simples, múltiples o complejas).</li><li>Descompón: \(\frac{A}{x-a}\) por cada raíz simple; \(\frac{A}{x-a}+\frac{B}{(x-a)^2}\) si es doble; \(\frac{Mx+N}{x^2+px+q}\) si no tiene raíces reales.</li><li>Calcula los coeficientes dando a \(x\) el valor de cada raíz.</li></ol>'''),
    ],
    reel='m2-t9-partes', sim=('primitiva', 'Comprueba una primitiva derivándola', 'Elige una integral y mueve la constante C: la familia de primitivas se desplaza, pero su pendiente en cada punto sigue siendo f(x).'),
    ejemplos=[
        dict(t='Por partes', enun=r'Calcula \(\int x\,e^{x}\,dx\).',
             sol=r'''<p>ALPES: \(u=x\) (polinomio), \(dv=e^xdx\). Entonces \(du=dx\), \(v=e^x\).</p><p>\(\int xe^xdx=xe^x-\int e^xdx=xe^x-e^x+C\).</p>
<p class="sol-ok">\(e^x(x-1)+C\). Comprobación: \((e^x(x-1))'=e^x(x-1)+e^x=xe^x\) ✓.</p>'''),
        dict(t='Racional con raíces simples', enun=r'Calcula \(\displaystyle\int\frac{x+5}{x^2-x-2}\,dx\).',
             sol=r'''<p>\(x^2-x-2=(x-2)(x+1)\). \(\frac{x+5}{(x-2)(x+1)}=\frac{A}{x-2}+\frac{B}{x+1}\Rightarrow x+5=A(x+1)+B(x-2)\).</p>
<p>\(x=2\): \(7=3A\Rightarrow A=\frac73\). \(x=-1\): \(4=-3B\Rightarrow B=-\frac43\).</p>
<p class="sol-ok">\(\frac73\ln|x-2|-\frac43\ln|x+1|+C\).</p>'''),
        dict(t='Cambio de variable', enun=r'Calcula \(\int\sin x\cos^3x\,dx\).',
             sol=r'''<p>\(t=\cos x\), \(dt=-\sin x\,dx\). La integral queda \(\int t^3(-dt)=-\frac{t^4}{4}+C\).</p><p class="sol-ok">\(-\dfrac{\cos^4x}{4}+C\).</p>'''),
    ],
    test=[
        dict(q='\\(\\int\\frac{2x}{x^2+1}dx\\) es…', o=[
            ('\\(\\ln(x^2+1)+C\\)', True, 'Es \\(\\frac{u\'}{u}\\) con \\(u=x^2+1\\) (siempre positivo, no hace falta valor absoluto).'),
            ('\\(\\arctan x+C\\)', False, 'Sería la de \\(\\frac{1}{x^2+1}\\), sin la \\(2x\\) arriba.'),
            ('\\(\\frac{x^2}{x^3/3+x}+C\\)', False, 'No se integra numerador y denominador por separado.'),
            ('\\(2x\\ln(x^2+1)+C\\)', False, 'Al derivarla no sale el integrando.')]),
        dict(q='En \\(\\int x^2\\ln x\\,dx\\) por partes, \\(u\\) debe ser…', o=[
            ('\\(\\ln x\\)', True, 'ALPES: el logaritmo va antes que el polinomio. Además \\(\\ln x\\) no tiene primitiva inmediata.'),
            ('\\(x^2\\)', False, 'Entonces \\(dv=\\ln x\\,dx\\) y necesitarías integrar el logaritmo: peor.'),
            ('\\(x^2\\ln x\\)', False, 'Entonces \\(dv=dx\\) y la nueva integral es más complicada.'),
            ('Da igual', False, 'Una elección lleva a una integral más fácil y la otra no.')]),
        dict(q='¿Por qué se escribe \\(+C\\)?', o=[
            ('Porque la derivada de una constante es 0 y hay infinitas primitivas', True, 'Todas difieren en una constante.'),
            ('Por costumbre, no tiene importancia', False, 'Sin \\(+C\\) solo das una de las infinitas primitivas.'),
            ('Porque C es el área bajo la curva', False, 'El área es la integral definida, que no lleva constante.'),
            ('Para que la integral sea positiva', False, 'La constante puede ser cualquier número.')]),
        dict(q='En una integral racional con grado del numerador mayor o igual que el del denominador, primero…', o=[
            ('Se divide', True, 'Así queda un polinomio más una fracción propia.'),
            ('Se hacen fracciones simples', False, 'Las fracciones simples solo funcionan con fracciones propias.'),
            ('Se integra por partes', False, 'No es el método natural para cocientes de polinomios.'),
            ('Se deriva', False, 'Derivar no ayuda a integrar.')]),
    ],
    trucos=['Comprueba siempre tu primitiva derivándola: es la forma más rápida de no perder puntos.',
            'Busca la derivada de algo dentro del integrando antes de pensar en partes o cambios.',
            'En fracciones simples con raíces reales, sustituye cada raíz: sale cada coeficiente sin sistema.'],
    errores=['Olvidar el \\(+C\\).', 'No deshacer el cambio de variable.', 'Perder el signo menos de \\(\\int u\\,dv=uv-\\int v\\,du\\).', 'Hacer fracciones simples sin dividir antes.'],
    videos=[('woFIz6wPbIU', 'Integrales por partes: ∫x·eˣ dx y ∫x³ ln x dx', 'Mates con Andrés'),
            ('2t6ZspRx4QI', 'Integrales por partes: trucos y ejercicios resueltos', 'profesor10demates')],
    mas=r'''<p>No todas las funciones tienen primitiva expresable con funciones conocidas: \(\int e^{-x^2}dx\), la de la campana de Gauss (tema 12), no la tiene. Por eso las tablas de la normal se calculan numéricamente. En la universidad aprenderás más métodos (cambios trigonométricos, integrales de funciones de varias variables) y, sobre todo, que integrar es la herramienta para resolver ecuaciones diferenciales.</p>''',
)
