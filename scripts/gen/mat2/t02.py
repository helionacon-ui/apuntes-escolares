from svgs import *


def figs():
    # 1. det 2x2 = área del paralelogramo
    p = Plot(380, 300, (-0.5, 5), (-0.5, 4), 30).axes([1, 2, 3, 4], [1, 2, 3])
    p.raw(f'<polygon points="{p.X(0)},{p.Y(0)} {p.X(3)},{p.Y(1)} {p.X(4)},{p.Y(3)} {p.X(1)},{p.Y(2)}" fill="{AC}" opacity=".18" stroke="{AC}" stroke-width="1.5"/>')
    p.seg(0, 0, 3, 1, C4, 3, arrow=True).seg(0, 0, 1, 2, C6, 3, arrow=True)
    p.label(2.1, 0.35, 'u = (3, 1)', C4, 15, bold=True).label(0.05, 2.25, 'v = (1, 2)', C6, 15, 'start', True)
    p.label(2.5, 1.6, 'Área = |3·2 − 1·1| = 5', FG, 15, bold=True)
    f1 = p.render('El valor absoluto del determinante de dos vectores es el área del paralelogramo que forman')
    # 2. Sarrus
    b = arrow_defs()
    M = [['a', 'b', 'c'], ['d', 'e', 'f'], ['g', 'h', 'i']]
    for k, (x0, col, sg) in enumerate(((20, C6, '+'), (215, C4, '−'))):
        b += matriz_svg(M, x0, 40, 50, 42, None)
        b += txt(x0 + 75, 28, 'Sumando' if sg == '+' else 'Restando', col, 15, bold=True)
        if sg == '+':
            diags = [[(0, 0), (1, 1), (2, 2)], [(0, 1), (1, 2), (2, 0)], [(0, 2), (1, 0), (2, 1)]]
        else:
            diags = [[(0, 2), (1, 1), (2, 0)], [(0, 0), (1, 2), (2, 1)], [(0, 1), (1, 0), (2, 2)]]
        for d, dg in enumerate(diags):
            pts = ' '.join(f'{x0 + j * 50 + 25},{40 + i * 42 + 21 - 6}' for i, j in dg)
            b += f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.4" opacity="{1 - d * .25}" stroke-linejoin="round"/>'
    b += txt(205, 205, '|A| = aei + bfg + cdh − ceg − afh − bdi', FG, 16, bold=True)
    f2 = svg(410, 222, b, 'Regla de Sarrus: tres productos que suman y tres que restan')
    return [('El determinante mide áreas', f1, 'Con dos vectores del plano como filas, \\(|\\det|\\) es el área del paralelogramo. Si los vectores son paralelos el área es 0: por eso determinante nulo significa «dependientes».'),
            ('Regla de Sarrus (solo para 3 × 3)', f2, 'Las tres diagonales «hacia la derecha» suman; las tres «hacia la izquierda» restan.')]


T = dict(
    n=2, id='determinantes', titulo='Determinantes, inversa y rango', bloque='Álgebra', saberes=['A1', 'A2', 'D5'],
    objetivo='Calcular determinantes de orden 2 y 3, usar sus propiedades, hallar la inversa por adjuntos, estudiar el rango con parámetros y resolver ecuaciones matriciales.',
    flash=[
        '\\(\\begin{vmatrix}a&b\\\\c&d\\end{vmatrix}=ad-bc\\). En 3 × 3, Sarrus o desarrollo por una fila.',
        '\\(A\\) tiene inversa \\(\\iff |A|\\neq0\\). Entonces \\(A^{-1}=\\frac{1}{|A|}(\\operatorname{Adj}A)^t\\).',
        '\\(|AB|=|A||B|\\), \\(|A^t|=|A|\\), \\(|kA|=k^n|A|\\) (orden \\(n\\)), \\(|A^{-1}|=1/|A|\\).',
        'Rango = mayor orden de un menor no nulo = número de filas independientes.',
        'Ecuación matricial: despeja \\(X\\) multiplicando por la inversa <b>por el lado correcto</b>.',
    ],
    cero=[
        'Un determinante es un número que se asocia a cada matriz cuadrada y que resume algo muy concreto: si las filas de la matriz son «independientes» o si alguna se puede obtener a partir de las demás. Si el determinante es cero, alguna fila sobra; si no lo es, todas aportan información.',
        'Para entenderlo con un dibujo, piensa en dos vectores del plano. Si los pones como filas de una matriz 2 × 2, el determinante es (con signo) el área del paralelogramo que forman. Cuando los vectores apuntan en la misma dirección el paralelogramo se aplasta y el área es cero. En el espacio, con tres vectores, el determinante es el volumen del paralelepípedo.',
        'De ahí salen sus usos: saber si una matriz tiene inversa, calcularla, medir el rango de una matriz y, en el tema siguiente, decidir cuántas soluciones tiene un sistema. Todo con la misma idea: ¿se aplasta o no se aplasta?',
    ],
    fondo=[
        ('Cálculo de determinantes', r'''<div class="eqd">\[\begin{vmatrix}a&b\\c&d\end{vmatrix}=ad-bc\qquad \begin{vmatrix}a&b&c\\d&e&f\\g&h&i\end{vmatrix}=aei+bfg+cdh-ceg-afh-bdi\]</div>
<p>Para órdenes mayores (o para 3 × 3 con muchos ceros) se usa el <b>desarrollo por adjuntos</b> de una fila o columna: \(|A|=\sum_j a_{ij}A_{ij}\), donde el adjunto \(A_{ij}=(-1)^{i+j}\,\alpha_{ij}\) y \(\alpha_{ij}\) es el menor que queda al tachar la fila \(i\) y la columna \(j\).</p>
<div class="box key"><b>Idea clave</b> Elige siempre la fila o columna con más ceros: cada cero es un adjunto que no hay que calcular.</div>'''),
        ('Propiedades que ahorran cuentas', r'''<ol class="pasos"><li>\(|A^t|=|A|\): lo que vale para filas vale para columnas.</li>
<li>Si dos filas son iguales o proporcionales, o una es combinación de las otras, \(|A|=0\).</li>
<li>Si intercambias dos filas, el determinante cambia de signo.</li>
<li>Si a una fila le sumas un múltiplo de otra, el determinante <b>no cambia</b> (así se hacen ceros antes de desarrollar).</li>
<li>Si multiplicas <b>una</b> fila por \(k\), el determinante queda multiplicado por \(k\). Por eso \(|kA|=k^n|A|\) en orden \(n\).</li>
<li>\(|AB|=|A|\,|B|\) y, si existe la inversa, \(|A^{-1}|=1/|A|\).</li></ol>
<div class="box trap"><b>Cuidado</b> \(|A+B|\neq|A|+|B|\) en general. Y \(|2A|\) en una matriz 3 × 3 es \(8|A|\), no \(2|A|\).</div>'''),
        ('Matriz inversa', r'''<p>\(A^{-1}\) es la matriz que cumple \(AA^{-1}=A^{-1}A=I\). Existe si y solo si \(|A|\neq0\) (la matriz es <b>regular</b>).</p>
<div class="eqd">\[A^{-1}=\frac{1}{|A|}\,(\operatorname{Adj}A)^{t}\]</div>
<ol class="pasos"><li>Calcula \(|A|\). Si es 0, no hay inversa: para.</li><li>Sustituye cada elemento por su adjunto (cuidado con el signo \((-1)^{i+j}\): tablero de ajedrez \(+\,-\,+\)).</li><li>Traspón esa matriz de adjuntos.</li><li>Divide entre \(|A|\) y <b>comprueba</b> una casilla de \(AA^{-1}\).</li></ol>
<p>En 2 × 2 hay un atajo: \(\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\frac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}\).</p>'''),
        ('Rango de una matriz', r'''<p>El <b>rango</b> es el número máximo de filas (o columnas) linealmente independientes. Con determinantes: el mayor orden de un menor no nulo.</p>
<ol class="pasos"><li>Si hay algún elemento no nulo, el rango es al menos 1.</li><li>Busca un menor de orden 2 no nulo; luego <b>orlalo</b> (añádele una fila y una columna) para buscar uno de orden 3.</li><li>Con un parámetro: calcula el determinante grande en función del parámetro, iguala a 0 y estudia aparte cada valor que lo anula.</li></ol>
<p>También vale Gauss: el rango es el número de filas no nulas que quedan al escalonar.</p>'''),
        ('Ecuaciones matriciales', r'''<p>Se despeja como en una ecuación normal, pero sin dividir: se multiplica por la inversa <b>por el mismo lado</b> en los dos miembros.</p>
<div class="eqd">\[AX=B\Rightarrow X=A^{-1}B\qquad XA=B\Rightarrow X=BA^{-1}\qquad AX+B=C\Rightarrow X=A^{-1}(C-B)\]</div>
<div class="box trap"><b>Cuidado</b> \(A^{-1}B\) y \(BA^{-1}\) son distintas. Si \(X\) queda «emparedada», \(AXB=C\), entonces \(X=A^{-1}CB^{-1}\).</div>'''),
    ],
    reel='m2-t2-sarrus', sim=('det', 'Determinante, adjuntos e inversa 3 × 3', 'Edita la matriz: verás los seis productos de Sarrus, el determinante y, si no es cero, la inversa con su comprobación.'),
    ejemplos=[
        dict(t='Determinante 3 × 3 de dos formas', enun=r'Calcula \(\begin{vmatrix}1&2&0\\3&-1&2\\1&0&4\end{vmatrix}\) por Sarrus y por adjuntos de la primera fila.',
             sol=r'''<p><b>Sarrus.</b> Suman: \(1\cdot(-1)\cdot4+2\cdot2\cdot1+0\cdot3\cdot0=-4+4+0=0\). Restan: \(0\cdot(-1)\cdot1+1\cdot2\cdot0+2\cdot3\cdot4=24\). Resultado \(0-24=-24\).</p>
<p><b>Adjuntos.</b> \(1\cdot\begin{vmatrix}-1&2\\0&4\end{vmatrix}-2\cdot\begin{vmatrix}3&2\\1&4\end{vmatrix}+0=1\cdot(-4)-2\cdot10=-24\).</p><p class="sol-ok">\(|A|=-24\). Las dos formas coinciden.</p>'''),
        dict(t='Inversa 3 × 3 por adjuntos', enun=r'Halla la inversa de \(A=\begin{pmatrix}1&0&1\\0&1&1\\1&1&0\end{pmatrix}\).',
             sol=r'''<p>\(|A|=1\cdot(0-1)-0+1\cdot(0-1)=-2\neq0\): tiene inversa.</p>
<p>Adjuntos (con el signo de tablero): \(\operatorname{Adj}A=\begin{pmatrix}-1&1&-1\\1&-1&-1\\-1&-1&1\end{pmatrix}\). Es simétrica, así que su traspuesta es ella misma.</p>
<p>\(A^{-1}=\dfrac{1}{-2}\begin{pmatrix}-1&1&-1\\1&-1&-1\\-1&-1&1\end{pmatrix}=\dfrac12\begin{pmatrix}1&-1&1\\-1&1&1\\1&1&-1\end{pmatrix}\).</p>
<p>Comprobación de una casilla: fila 1 de \(A\) por columna 1 de \(A^{-1}\): \(\frac12(1\cdot1+0\cdot(-1)+1\cdot1)=1\) ✓.</p>'''),
        dict(t='Rango con parámetro', enun=r'Estudia el rango de \(M=\begin{pmatrix}1&1&1\\1&k&1\\1&1&k\end{pmatrix}\) según \(k\).',
             sol=r'''<p>Restando la fila 1 a las otras dos (no cambia el determinante): \(|M|=\begin{vmatrix}1&1&1\\0&k-1&0\\0&0&k-1\end{vmatrix}=(k-1)^2\).</p>
<p>Si \(k\neq1\): \(|M|\neq0\Rightarrow \operatorname{rg}M=3\).</p><p>Si \(k=1\): las tres filas son \((1,1,1)\), todas iguales \(\Rightarrow\operatorname{rg}M=1\).</p>
<p class="sol-ok">\(\operatorname{rg}M=3\) si \(k\neq1\); \(\operatorname{rg}M=1\) si \(k=1\).</p>'''),
    ],
    test=[
        dict(q='Si \\(A\\) es 3 × 3 y \\(|A|=2\\), ¿cuánto vale \\(|3A|\\)?', o=[
            ('54', True, 'Cada una de las 3 filas se multiplica por 3: \\(3^3\\cdot2=54\\).'),
            ('6', False, 'Así sería si solo se multiplicara una fila por 3.'),
            ('18', False, 'Sería \\(3^2\\cdot2\\): corresponde a una matriz 2 × 2.'),
            ('8', False, 'Eso es \\(|A|^3\\), que no tiene que ver con multiplicar la matriz por 3.')]),
        dict(q='¿Cuándo tiene inversa una matriz cuadrada?', o=[
            ('Cuando su determinante no es cero', True, 'Es la condición exacta: sin determinante no se puede dividir en la fórmula de la inversa.'),
            ('Cuando no tiene ceros', False, 'Una matriz con ceros puede tener inversa (la identidad, sin ir más lejos).'),
            ('Siempre que sea cuadrada', False, 'La matriz nula es cuadrada y no tiene inversa.'),
            ('Cuando es simétrica', False, 'La simetría no tiene nada que ver: hay simétricas con determinante cero.')]),
        dict(q='Si \\(AX=B\\) y \\(A\\) es regular, entonces…', o=[
            ('\\(X=A^{-1}B\\)', True, 'Multiplicando por \\(A^{-1}\\) por la izquierda en los dos miembros.'),
            ('\\(X=BA^{-1}\\)', False, 'Esa sería la solución de \\(XA=B\\): el lado importa.'),
            ('\\(X=B/A\\)', False, 'Entre matrices no se divide.'),
            ('\\(X=B-A\\)', False, 'Eso despejaría una suma, no un producto.')]),
        dict(q='Al sumar a una fila el doble de otra, el determinante…', o=[
            ('No cambia', True, 'Es la propiedad que permite hacer ceros antes de desarrollar.'),
            ('Se duplica', False, 'Se duplicaría si multiplicaras una fila por 2, no al sumarle un múltiplo de otra.'),
            ('Cambia de signo', False, 'El signo cambia al intercambiar dos filas.'),
            ('Pasa a ser cero', False, 'Solo sería cero si las filas quedaran dependientes, y esta operación no altera la dependencia.')]),
    ],
    trucos=['Antes de Sarrus, mira si dos filas son proporcionales: si lo son, el determinante es 0 sin cuentas.',
            'Con un parámetro, haz ceros con operaciones de fila y saca factor común: te queda factorizado, como \\((k-1)^2\\).',
            'Tras calcular una inversa, comprueba una casilla de \\(AA^{-1}\\): un signo mal puesto se detecta al momento.'],
    errores=['Olvidar trasponer la matriz de adjuntos.', 'Poner mal el signo del tablero \\((-1)^{i+j}\\).', 'Escribir \\(X=BA^{-1}\\) cuando la ecuación es \\(AX=B\\).', '\\(|kA|=k|A|\\): falta la potencia.'],
    videos=[('U6UC2kcsS00', 'Clase completa de determinantes desde cero · 2º Bachillerato', 'Mates con Andrés'),
            ('NDepYHNe8fA', 'Matriz inversa 3×3 por determinantes (adjunta y traspuesta)', 'Mates con Andrés'),
            ('TEL24AcugVw', 'Resolver ecuaciones matriciales', 'seletube')],
    mas=r'''<p>El determinante es el «factor de escala» de una transformación: cuánto agranda o encoge áreas y volúmenes. En la universidad aparece en los cambios de variable de las integrales dobles (el jacobiano) y en los <b>valores propios</b>, que dicen en qué direcciones una matriz solo estira. Curiosidad histórica: los determinantes se usaron antes que las matrices; los trabajaron Seki Takakazu en Japón y Leibniz en Europa a finales del siglo XVII.</p>''',
)
