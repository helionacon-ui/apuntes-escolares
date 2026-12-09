from svgs import *
from ._fig import tabla


def figs():
    P = Plot(420, 300, (-3, 6), (-5, 7), pad=34)
    P.axes(xt=[-2, -1, 1, 2, 3, 4, 5], yt=[-4, -2, 2, 4, 6], xl='x', yl='y')
    f = lambda x: (x + 1) / (x - 2) + 1
    P.curve(f, -3, 1.72, c=AC); P.curve(f, 2.3, 6, c=AC)
    P.seg(2, -5, 2, 7, C4, 1.8, '6 5'); P.seg(-3, 1, 6, 1, C2, 1.8, '6 5')
    P.label(2.15, -4.4, 'x = 2', C4, 13, 'start'); P.label(5.8, 0.4, 'y = 1', C2, 13, 'end')
    f1 = P.render('Función con asíntota vertical x = 2 y horizontal y = 1')
    rows = [('k/0', '±∞: estudia los límites laterales', AC), ('0/0', 'factoriza y simplifica (o conjugado si hay raíces)', C2),
            ('∞/∞', 'compara grados: divide por la mayor potencia', C3), ('∞ − ∞', 'opera (común denominador o conjugado)', C4),
            ('1^∞', 'lím f^g = e^(lím g·(f − 1))', C6)]
    f2 = tabla(rows, x2=88, size=13, label='Indeterminaciones y cómo resolverlas')
    return [('Asíntotas', f1, 'Vertical donde la función se dispara; horizontal donde se estabiliza al alejarse.'),
            ('Indeterminaciones', f2, 'Indeterminado no significa que no exista: hay que operar para saberlo.')]


T = dict(
    n=10, id='limites', titulo='Límites y continuidad', bloque='Análisis', saberes=['B2', 'D3'],
    objetivo='Calcular límites en un punto y en el infinito resolviendo indeterminaciones, hallar asíntotas y estudiar la continuidad de una función, también a trozos.',
    flash=[
        r'\(\lim_{x\to a}f(x)=L\) si los límites laterales existen y valen \(L\).',
        r'Continua en \(a\): existe \(f(a)\), existe el límite y coinciden.',
        r'Asíntota vertical \(x=a\) si \(\lim_{x\to a}f=\pm\infty\); horizontal \(y=L\) si \(\lim_{x\to\pm\infty}f=L\).',
        r'Cociente de polinomios en \(\infty\): grado mayor arriba → \(\infty\); igual → cociente de coeficientes; mayor abajo → 0.',
        r'\(\lim_{x\to\infty}\left(1+\frac1x\right)^x=e\).',
    ],
    cero=[
        'El límite dice a qué valor se acerca una función cuando x se acerca a un número, aunque la función no esté definida justo ahí.',
        'Una función es continua si su gráfica se dibuja sin levantar el lápiz.',
        'Las asíntotas son rectas a las que la gráfica se pega sin llegar a tocarlas.',
    ],
    fondo=[
        ('Límite en un punto', r'''<p>\(\lim_{x\to a}f(x)=L\) significa que \(f(x)\) se acerca a \(L\) tanto como queramos al tomar \(x\) suficientemente cerca de \(a\). Los <b>límites laterales</b> se toman por la izquierda (\(a^-\)) y por la derecha (\(a^+\)); el límite existe si coinciden. En funciones elementales basta sustituir si el resultado tiene sentido: \(\lim_{x\to1}(x^2+3)=4\). Si sale \(\frac k0\), el límite es infinito y hay que mirar el signo a cada lado.</p>'''),
        ('Indeterminaciones', r'''<p>\(\frac00\): se factoriza y simplifica, \(\lim_{x\to2}\frac{x^2-4}{x-2}=\lim_{x\to2}(x+2)=4\); con raíces, se multiplica por el conjugado. \(\frac\infty\infty\) en cocientes de polinomios: se comparan grados, \(\lim_{x\to\infty}\frac{3x^2+1}{2x^2-x}=\frac32\). \(\infty-\infty\): se opera; con raíces, conjugado: \(\lim_{x\to\infty}(\sqrt{x^2+x}-x)=\lim\frac{x}{\sqrt{x^2+x}+x}=\frac12\). \(1^\infty\): \(\lim f^g=e^{\lim g\,(f-1)}\).</p>'''),
        ('Asíntotas', r'''<p><b>Verticales</b>: en los puntos que anulan el denominador y no el numerador. <b>Horizontales</b>: \(y=L\) si \(\lim_{x\to\pm\infty}f(x)=L\). <b>Oblicuas</b> \(y=mx+n\): en cocientes donde el grado de arriba supera en uno al de abajo; \(m=\lim\frac{f(x)}x\), \(n=\lim(f(x)-mx)\). Una función no puede tener horizontal y oblicua por el mismo lado.</p>'''),
        ('Continuidad', r'''<p>\(f\) es continua en \(a\) si \(\lim_{x\to a}f(x)=f(a)\). Tipos de discontinuidad: <b>evitable</b> (existe el límite pero no coincide con \(f(a)\) o \(f(a)\) no existe), <b>de salto</b> (laterales finitos distintos) y <b>de salto infinito</b> (algún lateral infinito: asíntota vertical). En funciones a trozos se estudian los puntos de unión. El <b>teorema de Bolzano</b>: si \(f\) es continua en \([a,b]\) y \(f(a)\), \(f(b)\) tienen signos opuestos, hay una raíz entre \(a\) y \(b\).</p>
<div class="box trap"><b>Cuidado</b> \(\frac00\) no es 0 ni 1: es una indeterminación que hay que resolver.</div>'''),
    ],
    reel='m1-t10-limites', sim=('limite', 'Acércate al punto y mira el límite', 'Elige una función y acerca x al punto: los valores a ambos lados se acercan al límite. Debajo, Bolzano parte un intervalo para encontrar una raíz.'),
    ejemplos=[
        dict(t='0/0', enun=r'Calcula \(\displaystyle\lim_{x\to3}\frac{x^2-9}{x^2-2x-3}\).',
             sol=r'''<p>\(\frac{(x-3)(x+3)}{(x-3)(x+1)}=\frac{x+3}{x+1}\to\frac64\).</p><p class="sol-ok">\(\frac32\).</p>'''),
        dict(t='Asíntotas', enun=r'Halla las asíntotas de \(f(x)=\frac{2x^2}{x-1}\).',
             sol=r'''<p>Vertical: \(x=1\). No hay horizontal (grado 2 sobre grado 1). Oblicua: \(m=\lim\frac{2x^2}{x(x-1)}=2\); \(n=\lim\left(\frac{2x^2}{x-1}-2x\right)=\lim\frac{2x}{x-1}=2\).</p><p class="sol-ok">\(x=1\) e \(y=2x+2\).</p>'''),
        dict(t='Continuidad a trozos', enun=r'Halla \(k\) para que \(f(x)=\begin{cases}x^2+k & x<1\\ 3x-1 & x\ge1\end{cases}\) sea continua.',
             sol=r'''<p>Por la izquierda: \(1+k\); por la derecha y \(f(1)\): 2. Igualando, \(1+k=2\).</p><p class="sol-ok">\(k=1\).</p>'''),
    ],
    test=[
        dict(q=r'\(\displaystyle\lim_{x\to\infty}\frac{5x^3-2}{x^3+4x}\) es…', o=[('5', True, 'Mismo grado: 5/1.'), ('∞', False, 'Mismo grado.'), ('0', False, 'No.'), (r'\(-\frac12\)', False, 'Eso sería en x → 0.')]),
        dict(q=r'Si \(\lim_{x\to2^-}f=1\) y \(\lim_{x\to2^+}f=3\), en \(x=2\) hay…', o=[('una discontinuidad de salto', True, 'Laterales finitos distintos.'), ('una evitable', False, 'Los laterales no coinciden.'), ('una asíntota vertical', False, 'Son finitos.'), ('continuidad', False, 'No.')]),
        dict(q=r'\(f(x)=\frac{1}{x+4}\) tiene asíntota vertical en…', o=[(r'\(x=-4\)', True, 'Anula el denominador.'), (r'\(x=4\)', False, 'Signo.'), (r'\(y=0\)', False, 'Es la horizontal.'), ('no tiene', False, 'Sí tiene.')]),
        dict(q=r'\(\displaystyle\lim_{x\to\infty}\left(1+\frac2x\right)^{x}\) vale…', o=[(r'\(e^2\)', True, r'\(e^{\lim x\cdot\frac2x}\).'), ('1', False, 'Es 1^∞, indeterminado.'), ('e', False, 'Falta el 2.'), ('∞', False, 'No.')]),
    ],
    trucos=['Sustituye primero: muchas veces no hay indeterminación.', 'Ante k/0, estudia los dos laterales con un número cercano.', 'En funciones a trozos, mira siempre los puntos de corte.'],
    errores=['Escribir 0/0 = 0.', 'Olvidar estudiar los laterales.', 'Buscar asíntotas verticales donde también se anula el numerador sin simplificar.'],
    videos=[('6NHot-6oThY', 'Límites de funciones: indeterminaciones 0/0 y k/0', 'profesor10demates')],
    mas=r'''<p>El concepto riguroso de límite (con épsilon y delta) llegó en el siglo XIX, casi dos siglos después de que Newton y Leibniz usaran el cálculo. Usa el simulador para ver cómo \(\frac{\mathrm{sen}\,x}{x}\) se acerca a 1 aunque en 0 no esté definida.</p>''',
)
