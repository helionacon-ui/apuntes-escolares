from svgs import *


def figs():
    f = lambda x: x ** 3 - 6 * x ** 2 + 9 * x + 1
    P = Plot(400, 290, (-0.6, 4.6), (-2, 7), 32).axes([1, 2, 3, 4], [2, 4, 6])
    P.curve(f, -0.6, 4.6)
    P.dot(1, 5, C6, 6, 'máx. (1, 5)', 8, -10).dot(3, 1, C4, 6, 'mín. (3, 1)', 8, 20)
    P.label(0.2, 6.3, 'f′ > 0', C6, 13, bold=True).label(2, 6.3, 'f′ < 0', C4, 13, bold=True).label(4.1, 6.3, 'f′ > 0', C6, 13, bold=True)
    f1 = P.render('Función cúbica con un máximo en x igual a 1 y un mínimo en x igual a 3')
    B = lambda x: -2 * x * x + 120 * x - 1000
    P = Plot(400, 280, (0, 60), (-1200, 1000), 36).axes([10, 20, 30, 40, 50], [-1000, -500, 500], 'x (cientos)', 'B (€)')
    P.curve(B, 0, 60).dot(30, 800, C6, 6, 'B máx = 800 €', 8, -8)
    P.seg(30, -1200, 30, 800, C6, 1.4, '5 5')
    f2 = P.render('Parábola de beneficio con máximo en x igual a 30')
    return [('La derivada dice si sube o baja', f1, 'Donde \\(f\'>0\\) la función crece; donde \\(f\'<0\\) decrece. En los cambios de signo hay extremos.'),
            ('Beneficio máximo', f2, 'El máximo de una parábola de beneficio está donde la derivada (el beneficio marginal) vale cero.')]


T = dict(
    n=5, id='derivadas', titulo='Derivadas y sus aplicaciones', bloque='Análisis', saberes=['B2', 'B3', 'D1', 'D5', 'F1'],
    objetivo='Calcular derivadas, interpretarlas como tasa de variación (coste o beneficio marginal) y usarlas para estudiar el crecimiento, los extremos, la recta tangente y problemas de optimización.',
    flash=[
        '\\(f\'(a)\\) = pendiente de la tangente en \\(a\\) = rapidez de cambio.',
        '\\((x^n)\'=nx^{n-1}\\), \\((e^{u})\'=u\'e^u\\), \\((\\ln u)\'=\\frac{u\'}{u}\\); producto \\(f\'g+fg\'\\); cociente \\(\\frac{f\'g-fg\'}{g^2}\\).',
        'Crece si \\(f\'>0\\), decrece si \\(f\'<0\\). Extremos: \\(f\'=0\\) y cambio de signo (o \\(f\'\'\\neq0\\)).',
        'Tangente: \\(y-f(a)=f\'(a)(x-a)\\).',
        'Optimizar: función de una variable, derivar, igualar a 0, comprobar que es máx./mín. y responder con el contexto.',
    ],
    cero=[
        'La derivada mide lo deprisa que cambia algo. Si \\(B(x)\\) es el beneficio de vender \\(x\\) unidades, \\(B\'(x)\\) dice cuánto más se gana (o se pierde) al vender una unidad más: los economistas lo llaman beneficio marginal.',
        'Cuando la derivada es positiva, la función sube; cuando es negativa, baja. Justo en la cima o en el fondo, la derivada vale cero: por eso igualar la derivada a cero sirve para encontrar máximos y mínimos.',
        'Con esa idea se responden preguntas muy prácticas: cuántas unidades producir para ganar lo máximo, a qué hora hay más público en un concierto o qué precio maximiza los ingresos.',
    ],
    fondo=[
        ('Reglas de derivación', r'''<div class="eqd">\[(k)'=0\quad (x^n)'=nx^{n-1}\quad (e^x)'=e^x\quad (\ln x)'=\tfrac1x\quad (\sqrt x)'=\tfrac{1}{2\sqrt x}\]</div>
<div class="eqd">\[(f\pm g)'=f'\pm g'\quad (fg)'=f'g+fg'\quad \left(\tfrac fg\right)'=\tfrac{f'g-fg'}{g^2}\quad (f(g(x)))'=f'(g(x))\,g'(x)\]</div>'''),
        ('Monotonía y extremos', r'''<ol class="pasos"><li>Dominio.</li><li>Calcula \(f'\) y resuelve \(f'(x)=0\) (y dónde no existe).</li><li>Haz una tabla de signos de \(f'\) en los intervalos.</li><li>Cambio de + a −: máximo; de − a +: mínimo. Calcula la \(y\) sustituyendo en \(f\) (no en \(f'\)).</li></ol>
<p>También: si \(f'(a)=0\) y \(f''(a)&lt;0\), máximo; si \(f''(a)&gt;0\), mínimo.</p>'''),
        ('Recta tangente y tasa de variación', r'''<div class="eqd">\[y-f(a)=f'(a)\,(x-a)\]</div><p>Tasa de variación media en \([a,b]\): \(\frac{f(b)-f(a)}{b-a}\). La derivada es la tasa instantánea. En un contexto, \(f'(a)\) se interpreta con unidades: «el número de asistentes baja a razón de 740 personas por hora».</p>'''),
        ('Optimización', r'''<ol class="pasos"><li>Identifica qué se maximiza o minimiza y escribe esa función.</li><li>Si depende de dos variables, usa la condición del enunciado para dejar una sola.</li><li>Dominio con sentido (unidades \(\ge0\), tiempo entre 0 y 10…).</li><li>Deriva, iguala a cero y comprueba con \(f''\) o con la tabla. Revisa también los extremos del intervalo.</li><li>Responde a la pregunta con unidades.</li></ol>
<div class="box key"><b>Idea clave</b> Si te atascas, vuelve al dibujo o a una tabla con valores: la función que hay que optimizar suele aparecer al probar números.</div>'''),
    ],
    reel='mc-t5-beneficio', sim=('beneficio', 'Beneficio, ingreso y coste marginal', 'Mueve las unidades vendidas: verás el beneficio y la pendiente de la tangente (beneficio marginal). Cambia el precio para ver cómo se desplaza el máximo.'),
    ejemplos=[
        dict(t='Crecimiento y extremos', enun=r'Estudia la monotonía y los extremos de \(f(x)=x^3-6x^2+9x+1\).',
             sol=r'''<p>\(f'(x)=3x^2-12x+9=3(x-1)(x-3)=0\iff x=1,\ x=3\).</p>
<p>Signo de \(f'\): \(+\) en \((-\infty,1)\), \(-\) en \((1,3)\), \(+\) en \((3,\infty)\).</p><p class="sol-ok">Crece en \((-\infty,1)\cup(3,\infty)\); decrece en \((1,3)\). Máximo \((1,5)\), mínimo \((3,1)\).</p>'''),
        dict(t='Churrería de La Manga', enun=r"El beneficio diario de una churrería es \(B(x)=-2x^2+120x-1000\) euros, con \(x\) los cientos de churros vendidos. ¿Cuántos churros maximizan el beneficio? ¿Cuál es ese beneficio? Interpreta \(B'(20)\).",
             sol=r'''<p>\(B'(x)=-4x+120=0\iff x=30\); \(B''=-4&lt;0\): máximo. \(B(30)=-1800+3600-1000=800\).</p>
<p>\(B'(20)=40\): con 2000 churros, vender cien más aumenta el beneficio en unos 40 €.</p><p class="sol-ok">3000 churros; beneficio máximo de 800 €.</p>'''),
        dict(t='Recta tangente', enun=r'Halla la recta tangente a \(f(x)=x^2-3x\) en \(x=2\).',
             sol=r'''<p>\(f(2)=-2\); \(f'(x)=2x-3\Rightarrow f'(2)=1\).</p><p class="sol-ok">\(y+2=1\cdot(x-2)\iff y=x-4\).</p>'''),
    ],
    test=[
        dict(q='La derivada de \\(f(x)=\\frac{x^2+1}{x}\\) es…', o=[
            ('\\(\\frac{x^2-1}{x^2}\\)', True, 'Cociente: \\(\\frac{2x\\cdot x-(x^2+1)}{x^2}\\).'),
            ('\\(2x\\)', False, 'No se deriva el numerador por separado.'),
            ('\\(\\frac{2x}{1}\\)', False, 'El cociente de derivadas no es la derivada del cociente.'),
            ('\\(\\frac{x^2+1}{x^2}\\)', False, 'Falla un signo en la regla del cociente.')]),
        dict(q='Si \\(f\'(4)=0\\) y \\(f\'\\) pasa de positiva a negativa en 4…', o=[
            ('Hay un máximo relativo en x = 4', True, 'Sube y luego baja.'),
            ('Hay un mínimo relativo', False, 'Sería al revés: baja y luego sube.'),
            ('Hay un punto de inflexión', False, 'Eso lo decide la segunda derivada cambiando de signo.'),
            ('La función vale 0 en x = 4', False, 'Lo que vale 0 es la derivada.')]),
        dict(q='\\(B\'(100)=-3\\) (euros por unidad) significa que…', o=[
            ('Al pasar de 100 unidades, cada unidad más reduce el beneficio en unos 3 €', True, 'Es el beneficio marginal.'),
            ('Con 100 unidades se pierden 3 €', False, 'Eso sería \\(B(100)=-3\\).'),
            ('El beneficio máximo es 3 €', False, 'No tiene relación.'),
            ('Hay que vender 3 unidades más', False, 'No es lo que mide.')]),
        dict(q='En optimización, después de igualar \\(f\'=0\\)…', o=[
            ('Compruebas que es máximo o mínimo y respondes con el contexto', True, 'Sin la comprobación y la respuesta el ejercicio está incompleto.'),
            ('Ya has terminado', False, 'Falta comprobar y contestar.'),
            ('Sustituyes en \\(f\'\\) para obtener el valor óptimo', False, 'El valor se obtiene sustituyendo en \\(f\\).'),
            ('Siempre es un máximo', False, 'Puede ser mínimo o ninguno.')]),
    ],
    trucos=['Factoriza \\(f\'\\): la tabla de signos sale sola.', 'Calcula la segunda coordenada de los extremos en \\(f\\), no en \\(f\'\\).', 'Si un problema se atasca, no es un fracaso: vuelve al enunciado, prueba con números y nombra de nuevo las variables.'],
    errores=['Derivar un cociente derivando arriba y abajo por separado.', 'Olvidar los extremos del intervalo en problemas con dominio acotado.', 'No interpretar el resultado con unidades.'],
    videos=[('MbM7Lsa61KY', 'El problema más típico de optimización', 'seletube'),
            ('xPtfVBnvvkk', 'Optimización desde cero: el método en 7 pasos', 'Seletube')],
    mas=r'''<p>En economía se trabaja «en el margen»: una empresa produce mientras el ingreso marginal supere al coste marginal. Esa idea, formalizada con derivadas por Alfred Marshall a finales del siglo XIX, sigue siendo la base de la microeconomía que se estudia en ADE y Economía.</p>''',
)
