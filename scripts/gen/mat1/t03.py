from svgs import *
from ._fig import tabla


def figs():
    P = Plot(420, 280, (-3, 5), (-5, 7), pad=34)
    P.axes(xt=[-2, -1, 1, 2, 3, 4], yt=[-4, -2, 2, 4, 6], xl='x', yl='y')
    P.curve(lambda x: x * x - 2 * x - 3, -2.4, 4.4, c=AC)
    P.raw(f'<rect x="{P.X(-1)}" y="{P.Y(0) - 5}" width="{P.X(3) - P.X(-1)}" height="10" fill="{C6}" opacity=".35"/>')
    P.dot(-1, 0, C4, 5, label='−1', dx=-22, dy=-8); P.dot(3, 0, C4, 5, label='3', dx=6, dy=-8)
    P.label(1, 6.4, 'x² − 2x − 3 < 0 en (−1, 3)', C6, 13)
    f1 = P.render('Parábola y = x² − 2x − 3, negativa entre −1 y 3')
    rows = [('Polinómica', 'factoriza (Ruffini) y estudia el signo', AC), ('Racional', 'mínimo común múltiplo; excluye ceros del denominador', C2),
            ('Irracional', 'aísla la raíz, eleva al cuadrado y COMPRUEBA', C3), ('Exponencial', 'iguala bases o toma logaritmos', C4),
            ('Logarítmica', 'agrupa en un log y quita logs; x > 0', C5), ('Sistema lineal', 'Gauss: escalonar y despejar de abajo arriba', C6)]
    f2 = tabla(rows, x2=128, size=12.5, label='Estrategias según el tipo de ecuación')
    return [('Inecuación de segundo grado', f1, 'El signo de un polinomio cambia en sus raíces: basta mirar entre ellas.'),
            ('Estrategias por tipo', f2, 'Cada tipo de ecuación tiene su truco; en irracionales y logarítmicas, comprueba siempre.')]


T = dict(
    n=3, id='ecuaciones', titulo='Ecuaciones, inecuaciones y sistemas', bloque='Álgebra', saberes=['D1', 'D5'],
    objetivo='Resolver ecuaciones polinómicas, racionales, irracionales, exponenciales y logarítmicas, inecuaciones de una variable y sistemas lineales con el método de Gauss, comprobando siempre las soluciones.',
    flash=[
        r'Segundo grado: \(x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}\). Bicuadrada: cambio \(t=x^2\).',
        'Irracionales: aislar la raíz, elevar al cuadrado y comprobar (pueden aparecer soluciones falsas).',
        r'Exponenciales: \(a^{f(x)}=a^{g(x)}\Rightarrow f(x)=g(x)\); si no, logaritmos.',
        'Inecuaciones: raíces + tabla de signos. Al multiplicar por un negativo, la desigualdad cambia de sentido.',
        'Gauss: hacer ceros por debajo de la diagonal; una fila 0 = k ≠ 0 indica sistema incompatible.',
    ],
    cero=[
        'Resolver una ecuación es encontrar los números que la hacen verdadera.',
        'Una inecuación tiene como solución un trozo de recta (intervalo), no un número suelto.',
        'Un sistema son varias ecuaciones que deben cumplirse a la vez.',
    ],
    fondo=[
        ('Polinómicas, racionales e irracionales', r'''<p>Las <b>polinómicas</b> de grado mayor que 2 se factorizan con <b>Ruffini</b> probando divisores del término independiente: \(x^3-6x^2+11x-6=(x-1)(x-2)(x-3)\). Las <b>bicuadradas</b> \(ax^4+bx^2+c=0\) se resuelven con \(t=x^2\). En las <b>racionales</b> se multiplica por el mínimo común múltiplo y se descartan las soluciones que anulan algún denominador. En las <b>irracionales</b> se aísla la raíz y se eleva al cuadrado: \(\sqrt{x+7}=x+1\Rightarrow x+7=x^2+2x+1\Rightarrow x^2+x-6=0\Rightarrow x=2\) o \(x=-3\); comprobando, \(x=-3\) da \(2=-2\), falso. Solo vale \(x=2\).</p>'''),
        ('Exponenciales y logarítmicas', r'''<p>Si se pueden poner las dos partes con la misma base, se igualan exponentes: \(4^{x}=8\Rightarrow2^{2x}=2^3\Rightarrow x=\frac32\). Si aparecen \(a^x\) y \(a^{2x}\), cambio \(t=a^x\): \(4^x-3\cdot2^x-4=0\Rightarrow t^2-3t-4=0\Rightarrow t=4\) (la raíz \(t=-1\) no vale porque \(2^x>0\)) \(\Rightarrow x=2\). En las <b>logarítmicas</b> se agrupa con las propiedades hasta tener \(\log A=\log B\) y entonces \(A=B\). Hay que comprobar que los argumentos quedan positivos.</p>'''),
        ('Inecuaciones', r'''<p>Para \(P(x)>0\) o \(\frac{P(x)}{Q(x)}\le0\): se hallan raíces del numerador y del denominador, se ordenan en la recta y se estudia el signo en cada trozo. Los ceros del denominador nunca se incluyen. Ejemplo: \(\frac{x-2}{x+1}\ge0\): signo + en \((-\infty,-1)\), − en \((-1,2)\), + en \((2,\infty)\); solución \((-\infty,-1)\cup[2,\infty)\). Los <b>sistemas de inecuaciones</b> con dos incógnitas se resuelven dibujando: cada inecuación lineal es un semiplano y la solución es la región común.</p>'''),
        ('Sistemas y método de Gauss', r'''<p>Un sistema lineal puede ser <b>compatible determinado</b> (una solución), <b>indeterminado</b> (infinitas) o <b>incompatible</b> (ninguna). El método de <b>Gauss</b> transforma el sistema en otro escalonado con operaciones entre filas (sumar a una fila un múltiplo de otra) y luego despeja de abajo arriba. Una fila \(0=0\) indica infinitas soluciones; \(0=5\), ninguna. También hay sistemas no lineales (una recta y una parábola) que se resuelven por sustitución.</p>
<div class="box trap"><b>Cuidado</b> Elevar al cuadrado puede crear soluciones falsas. Comprueba siempre en la ecuación original.</div>'''),
    ],
    reel='m1-t3-ecuaciones', sim=('inecuacion', 'Signo de un polinomio de segundo grado', 'Mueve los coeficientes a, b y c: verás las raíces, la parábola y el intervalo donde se cumple la inecuación.'),
    ejemplos=[
        dict(t='Irracional', enun=r'Resuelve \(\sqrt{2x+3}-x=0\).',
             sol=r'''<p>\(\sqrt{2x+3}=x\Rightarrow2x+3=x^2\Rightarrow x^2-2x-3=0\Rightarrow x=3\) o \(x=-1\).</p><p>Comprobación: \(x=3\): \(\sqrt9=3\) ✓; \(x=-1\): \(\sqrt1=1\neq-1\) ✗.</p><p class="sol-ok">\(x=3\).</p>'''),
        dict(t='Logarítmica', enun=r'Resuelve \(\log(x+6)+\log x=\log 16\).',
             sol=r'''<p>\(\log[x(x+6)]=\log16\Rightarrow x^2+6x-16=0\Rightarrow x=2\) o \(x=-8\). Con \(x=-8\), \(\log(-8)\) no existe.</p><p class="sol-ok">\(x=2\).</p>'''),
        dict(t='Gauss', enun=r'Resuelve \(\begin{cases}x+y+z=6\\2x-y+z=3\\x+2y-z=2\end{cases}\)',
             sol=r'''<p>\(F_2-2F_1\): \(-3y-z=-9\). \(F_3-F_1\): \(y-2z=-4\). Sistema escalonado en dos pasos: de la última, \(y=2z-4\); sustituyendo en \(-3y-z=-9\): \(-6z+12-z=-9\Rightarrow z=3\), \(y=2\), \(x=1\).</p><p class="sol-ok">\((x,y,z)=(1,2,3)\). Comprobación: \(2-2+3=3\) ✓, \(1+4-3=2\) ✓.</p>'''),
    ],
    test=[
        dict(q=r'La solución de \(2^{x+1}=32\) es…', o=[
            ('4', True, r'\(2^{x+1}=2^5\).'),
            ('5', False, 'Falta restar 1.'),
            ('16', False, 'No.'),
            ('3', False, r'\(2^4=16\neq32\).')]),
        dict(q=r'\(x^2-9<0\) se cumple en…', o=[
            (r'\((-3,3)\)', True, 'Entre las raíces la parábola es negativa.'),
            (r'\((-\infty,-3)\cup(3,\infty)\)', False, 'Ahí es positiva.'),
            (r'\([-3,3]\)', False, 'Desigualdad estricta: sin extremos.'),
            (r'\((3,\infty)\)', False, 'Falta una parte.')]),
        dict(q='En Gauss aparece la fila 0x + 0y + 0z = 4. El sistema es…', o=[
            ('incompatible', True, '0 = 4 es imposible.'),
            ('compatible determinado', False, 'No.'),
            ('compatible indeterminado', False, 'Sería 0 = 0.'),
            ('homogéneo', False, 'No tiene que ver.')]),
        dict(q=r'Si multiplicas \(-2x<6\) por \(-\frac12\) queda…', o=[
            (r'\(x>-3\)', True, 'Al multiplicar por un negativo cambia el sentido.'),
            (r'\(x<-3\)', False, 'Olvidas cambiar el sentido.'),
            (r'\(x>3\)', False, 'Revisa el signo.'),
            (r'\(x<3\)', False, 'No.')]),
    ],
    trucos=['Comprueba siempre las soluciones de irracionales y logarítmicas.', 'Para el signo de un producto o cociente, haz una tabla con una fila por factor.', 'En Gauss, elige como pivote una fila con coeficiente 1.'],
    errores=['Dividir por x en una ecuación y perder la solución x = 0.', 'Incluir en la solución los ceros del denominador.', 'No cambiar el sentido de la desigualdad al multiplicar por un negativo.'],
    videos=[('_kstAUrbwkU', 'Inecuaciones de segundo grado: casos especiales', 'Javier Valdés Gómez')],
    mas=r'''<p>Las hojas de cálculo tienen la herramienta «Buscar objetivo» o «Solver», que resuelve ecuaciones numéricamente. Prueba con \(x^3+x=10\), que no se resuelve fácil a mano, y compara con el método de bisección: partir el intervalo por la mitad una y otra vez.</p>''',
)
