from svgs import *


def figs():
    b = arrow_defs()
    b += txt(70, 24, 'Ventas (tienda × producto)', MU, 13, bold=True)
    b += matriz_svg([[20, 50, 10], [15, 40, 25]], 10, 36, 44, 34, {(0, 0): C4, (0, 1): C4, (0, 2): C4})
    b += txt(160, 78, '·', FG, 28)
    b += txt(205, 24, 'Precios', MU, 13, bold=True)
    b += matriz_svg([['2'], ['0,5'], ['3']], 180, 36, 52, 34, {(0, 0): C3, (1, 0): C3, (2, 0): C3})
    b += txt(256, 78, '=', FG, 24)
    b += txt(310, 24, 'Ingresos', MU, 13, bold=True)
    b += matriz_svg([['95'], ['125']], 280, 36, 60, 34, {(0, 0): C6})
    b += txt(205, 170, 'Tienda 1: 20·2 + 50·0,5 + 10·3 = 95 €', FG, 14, bold=True)
    f1 = svg(410, 190, b, 'La matriz de ventas por la de precios da lo que ingresa cada tienda')
    b = arrow_defs()
    b += matriz_svg([[2, 1, '|', 1, 0], [3, 2, '|', 0, 1]], 14, 30, 34, 34)
    b += line(190, 64, 226, 64, AC, 2.5, arrow=True) + txt(208, 52, 'Gauss', AC, 13, bold=True)
    b += matriz_svg([[1, 0, '|', 2, '−1'], [0, 1, '|', '−3', 2]], 232, 30, 34, 34, {(0, 3): C6, (0, 4): C6, (1, 3): C6, (1, 4): C6})
    b += txt(100, 120, '(A | I)', AC, 15, bold=True) + txt(318, 120, '(I | A⁻¹)', C6, 15, bold=True)
    b += txt(205, 150, 'Haz operaciones de fila hasta que a la izquierda quede I', MU, 13)
    f2 = svg(410, 165, b, 'Método de Gauss-Jordan: de la matriz ampliada con la identidad a la identidad con la inversa')
    return [('Una matriz ordena datos', f1, 'Multiplicar fila por columna hace a la vez todas las cuentas de «cantidad × precio».'),
            ('Inversa por Gauss-Jordan', f2, 'Se escribe \\((A\\,|\\,I)\\) y se hacen operaciones de fila hasta llegar a \\((I\\,|\\,A^{-1})\\).')]


T = dict(
    n=1, id='matrices', titulo='Matrices y ecuaciones matriciales', bloque='Álgebra', saberes=['A1', 'A2', 'D1', 'D6'],
    objetivo='Organizar datos en matrices, operar con ellas (suma, producto, traspuesta, potencias), calcular la inversa y despejar ecuaciones matriciales.',
    flash=[
        'Una matriz \\(m\\times n\\) tiene \\(m\\) filas y \\(n\\) columnas.',
        'Producto \\(AB\\): fila de \\(A\\) por columna de \\(B\\). Solo si columnas de \\(A\\) = filas de \\(B\\). En general \\(AB\\neq BA\\).',
        'Inversa 2 × 2: \\(\\begin{pmatrix}a&b\\\\c&d\\end{pmatrix}^{-1}=\\frac1{ad-bc}\\begin{pmatrix}d&-b\\\\-c&a\\end{pmatrix}\\) si \\(ad-bc\\neq0\\).',
        '\\(AX=B\\Rightarrow X=A^{-1}B\\); \\(XA=B\\Rightarrow X=BA^{-1}\\). El lado importa.',
        '\\((A^t)^t=A\\), \\((AB)^t=B^tA^t\\), \\((AB)^{-1}=B^{-1}A^{-1}\\).',
    ],
    cero=[
        'Una matriz es una tabla de números con filas y columnas. Si una cadena de tiendas de Cartagena apunta cuántos cuadernos, bolígrafos y carpetas vende cada tienda, esa tabla ya es una matriz.',
        'Las matrices se suman casilla a casilla, pero se multiplican de una forma especial: fila por columna. Esa regla, que al principio parece rara, es justo la que calcula de golpe cantidades por precios, horas por salarios o personas por consumos.',
        'Como con los números, algunas matrices tienen «inversa», la que deshace lo que hace la original. Con ella se resuelven ecuaciones en las que la incógnita es una matriz entera.',
    ],
    fondo=[
        ('Tipos de matrices y operaciones', r'''<p>Cuadrada (\(n\times n\)), fila, columna, diagonal, identidad \(I\), nula \(O\), triangular, simétrica (\(A^t=A\)).</p>
<p><b>Suma</b>: casilla a casilla (mismas dimensiones). <b>Producto por un número</b>: cada casilla. <b>Traspuesta</b> \(A^t\): filas por columnas.</p>
<div class="eqd">\[(AB)_{ij}=\sum_k a_{ik}b_{kj}\qquad (m\times n)(n\times p)=(m\times p)\]</div>
<div class="box trap"><b>Cuidado</b> El producto no es conmutativo: \((A+B)^2=A^2+AB+BA+B^2\), no \(A^2+2AB+B^2\).</div>'''),
        ('Potencias de una matriz', r'''<p>\(A^n=A\cdot A\cdots A\). Calcula \(A^2\), \(A^3\) y busca un patrón; a veces aparece la identidad (\(A^2=I\Rightarrow A^{2k}=I\), \(A^{2k+1}=A\)) o la matriz nula.</p>'''),
        ('Matriz inversa', r'''<p>\(A^{-1}\) cumple \(AA^{-1}=A^{-1}A=I\). Solo la tienen algunas matrices cuadradas (las de determinante distinto de cero).</p>
<ol class="pasos"><li><b>Por la fórmula</b> (2 × 2): intercambia la diagonal, cambia el signo de la otra y divide entre \(ad-bc\).</li>
<li><b>Por Gauss-Jordan</b>: escribe \((A\,|\,I)\) y haz operaciones de fila (multiplicar una fila por un número distinto de 0, sumarle a una fila un múltiplo de otra, cambiar dos filas) hasta obtener \((I\,|\,A^{-1})\).</li>
<li><b>Por determinantes</b>: \(A^{-1}=\frac{1}{|A|}(\operatorname{Adj}A)^t\).</li></ol>
<div class="box key"><b>Idea clave</b> Comprueba siempre que \(A\cdot A^{-1}=I\): es una multiplicación rápida y te salva de muchos errores.</div>'''),
        ('Ecuaciones matriciales', r'''<p>Se despeja como con números, pero <b>sin dividir</b> y respetando el lado:</p>
<div class="eqd">\[AX+B=C\Rightarrow AX=C-B\Rightarrow X=A^{-1}(C-B)\]</div>
<div class="eqd">\[XA+B=C\Rightarrow X=(C-B)A^{-1}\qquad AX-BX=C\Rightarrow (A-B)X=C\]</div>
<p>Al sacar factor común \(X\) por la derecha queda \((A-B)X\); si \(X\) está a la izquierda, \(X(A-B)\). Nunca escribas \(AX-X=(A-1)X\): se escribe \((A-I)X\).</p>'''),
    ],
    reel='mc-t1-matrices', sim=('matmul', 'Multiplica dos matrices casilla a casilla', 'Cambia los números y toca una casilla del resultado: verás qué fila y qué columna se multiplican.'),
    ejemplos=[
        dict(t='Ventas de dos papelerías', enun=r'Dos papelerías de Cartagena venden en un día: la primera 20 cuadernos, 50 bolígrafos y 10 carpetas; la segunda 15, 40 y 25. Los precios son 2 €, 0,50 € y 3 €. Calcula con un producto de matrices lo que ingresa cada una.',
             sol=r'''<p>\(V=\begin{pmatrix}20&50&10\\15&40&25\end{pmatrix}\) (2 × 3) y \(P=\begin{pmatrix}2\\0{,}5\\3\end{pmatrix}\) (3 × 1). \(VP\) es 2 × 1:</p>
<p>\(VP=\begin{pmatrix}40+25+30\\30+20+75\end{pmatrix}\)</p><p class="sol-ok">La primera ingresa 95 € y la segunda 125 €.</p>'''),
        dict(t='Inversa de dos formas', enun=r'Calcula la inversa de \(A=\begin{pmatrix}2&1\\3&2\end{pmatrix}\) con la fórmula y por Gauss-Jordan.',
             sol=r'''<p><b>Fórmula:</b> \(ad-bc=4-3=1\). \(A^{-1}=\begin{pmatrix}2&-1\\-3&2\end{pmatrix}\).</p>
<p><b>Gauss-Jordan:</b> \(\left(\begin{array}{cc|cc}2&1&1&0\\3&2&0&1\end{array}\right)\xrightarrow{2F_2-3F_1}\left(\begin{array}{cc|cc}2&1&1&0\\0&1&-3&2\end{array}\right)\xrightarrow{F_1-F_2}\left(\begin{array}{cc|cc}2&0&4&-2\\0&1&-3&2\end{array}\right)\xrightarrow{F_1/2}\left(\begin{array}{cc|cc}1&0&2&-1\\0&1&-3&2\end{array}\right)\)</p>
<p class="sol-ok">\(A^{-1}=\begin{pmatrix}2&-1\\-3&2\end{pmatrix}\). Comprobación: \(AA^{-1}=I\) ✓.</p>'''),
        dict(t='Ecuación matricial', enun=r'Con \(A\) del ejemplo anterior, \(B=I\) y \(C=\begin{pmatrix}3&1\\4&3\end{pmatrix}\), resuelve \(XA+B=C\).',
             sol=r'''<p>\(XA=C-B=\begin{pmatrix}2&1\\4&2\end{pmatrix}\Rightarrow X=(C-B)A^{-1}\) (la inversa, por la <b>derecha</b>).</p>
<p>\(X=\begin{pmatrix}2&1\\4&2\end{pmatrix}\begin{pmatrix}2&-1\\-3&2\end{pmatrix}=\begin{pmatrix}1&0\\2&0\end{pmatrix}\).</p><p class="sol-ok">\(X=\begin{pmatrix}1&0\\2&0\end{pmatrix}\). Comprobación: \(XA+I=C\) ✓.</p>'''),
    ],
    test=[
        dict(q='Si \\(A\\) es 3 × 2 y \\(B\\) es 2 × 4, \\(AB\\) es…', o=[
            ('3 × 4', True, 'Los de en medio coinciden (2) y los de fuera dan la dimensión.'),
            ('2 × 2', False, 'Esos son los números que deben coincidir, no el resultado.'),
            ('4 × 3', False, 'Esa sería la dimensión de \\(B^tA^t\\).'),
            ('No se puede multiplicar', False, 'Sí se puede: columnas de A (2) = filas de B (2).')]),
        dict(q='En \\(AX=B\\), con \\(A\\) invertible, \\(X\\) vale…', o=[
            ('\\(A^{-1}B\\)', True, 'Multiplicamos por \\(A^{-1}\\) por la izquierda en los dos lados.'),
            ('\\(BA^{-1}\\)', False, 'Eso resuelve \\(XA=B\\).'),
            ('\\(B/A\\)', False, 'Las matrices no se dividen.'),
            ('\\(B-A\\)', False, 'No es una resta.')]),
        dict(q='\\((AB)^t\\) es igual a…', o=[
            ('\\(B^tA^t\\)', True, 'Al trasponer un producto se invierte el orden.'),
            ('\\(A^tB^t\\)', False, 'Falla en general, incluso puede no estar definido.'),
            ('\\(AB\\)', False, 'Solo si \\(AB\\) es simétrica.'),
            ('\\(BA\\)', False, 'No tiene que ver.')]),
        dict(q='\\(AX-X\\) se escribe…', o=[
            ('\\((A-I)X\\)', True, 'X es \\(IX\\); sacamos factor común por la derecha.'),
            ('\\((A-1)X\\)', False, 'No se resta un número a una matriz.'),
            ('\\(X(A-I)\\)', False, 'X está a la derecha de A, el factor común va a la derecha.'),
            ('\\(A\\)', False, 'No se simplifica así.')]),
    ],
    trucos=['Escribe las dimensiones debajo de cada matriz antes de multiplicar.', 'En una ecuación matricial, marca con una flecha de qué lado está la X.', 'Comprueba la inversa multiplicando: en un examen te ahorra puntos perdidos.'],
    errores=['Multiplicar casilla a casilla en lugar de fila por columna.', 'Poner \\(A^{-1}\\) en el lado equivocado.', 'Restar un número a una matriz en lugar de la identidad.', 'Olvidar dividir entre \\(ad-bc\\) en la inversa.'],
    videos=[('5KraIMIZUsM', 'Matriz inversa por el método de Gauss-Jordan paso a paso', 'María Dolores Estévez'),
            ('TEL24AcugVw', 'Resolver ecuaciones matriciales', 'seletube')],
    mas=r'''<p>Las matrices son la base de la <b>economía input-output</b> (Wassily Leontief, Nobel de Economía de 1973): una matriz describe cuánto necesita cada sector de los demás para producir. Hoy las hojas de cálculo, los buscadores y la inteligencia artificial hacen millones de productos de matrices por segundo.</p>''',
)
