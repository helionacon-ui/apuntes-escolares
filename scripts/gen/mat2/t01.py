from svgs import *

def figs():
    # 1. dimensiones compatibles
    b = arrow_defs()
    b += matriz_svg([['a₁₁', 'a₁₂', 'a₁₃'], ['a₂₁', 'a₂₂', 'a₂₃']], 20, 40, 44, 34)
    b += txt(86, 28, 'A: 2 × 3', AC, 15, bold=True)
    b += txt(166, 80, '·', FG, 30)
    b += matriz_svg([['b₁₁', 'b₁₂'], ['b₂₁', 'b₂₂'], ['b₃₁', 'b₃₂']], 186, 23, 44, 34)
    b += txt(230, 14, 'B: 3 × 2', C4, 15, bold=True)
    b += txt(296, 80, '=', FG, 26)
    b += matriz_svg([['c₁₁', 'c₁₂'], ['c₂₁', 'c₂₂']], 318, 40, 44, 34)
    b += txt(362, 28, 'C: 2 × 2', C6, 15, bold=True)
    b += f'<rect x="58" y="138" width="40" height="30" rx="8" fill="none" stroke="{AC}" stroke-width="2.5"/>'
    b += f'<rect x="216" y="138" width="40" height="30" rx="8" fill="none" stroke="{C4}" stroke-width="2.5"/>'
    b += txt(78, 158, '3', AC, 17, bold=True) + txt(236, 158, '3', C4, 17, bold=True)
    b += txt(157, 158, 'deben coincidir', FG, 14)
    b += line(100, 153, 120, 153, MU, 1.5) + line(194, 153, 214, 153, MU, 1.5)
    b += txt(205, 196, 'El resultado tiene las filas de A y las columnas de B', MU, 14)
    f1 = svg(410, 210, b, 'Para multiplicar A por B, las columnas de A deben ser tantas como las filas de B')
    # 2. fila por columna
    b = arrow_defs()
    hlA = {(1, 0): C4, (1, 1): C4}
    hlB = {(0, 0): C3, (1, 0): C3}
    b += matriz_svg([[2, 1], [1, 3]], 20, 50, 48, 38, hlA)
    b += txt(68, 38, 'A', MU, 16, bold=True)
    b += matriz_svg([[1, 0], [2, 1]], 140, 50, 48, 38, hlB)
    b += txt(188, 38, 'B', MU, 16, bold=True)
    b += txt(124, 96, '·', FG, 28) + txt(252, 96, '=', FG, 24)
    b += matriz_svg([[4, 1], ['7', 3]], 270, 50, 48, 38, {(1, 0): C6})
    b += txt(318, 38, 'AB', MU, 16, bold=True)
    b += line(70, 145, 170, 160, C4, 2.4, arrow=True)
    b += txt(200, 182, 'c₂₁ = 1·1 + 3·2 = 7', FG, 17, bold=True)
    b += txt(200, 206, 'fila 2 de A  ×  columna 1 de B', MU, 14)
    f2 = svg(400, 220, b, 'La casilla c21 de AB se obtiene multiplicando la fila 2 de A por la columna 1 de B')
    return [('¿Se pueden multiplicar?', f1, 'Lo primero es mirar las dimensiones: «columnas de la primera = filas de la segunda». El tamaño del resultado lo dan los números de fuera.'),
            ('Fila por columna', f2, 'Cada casilla del producto es una suma de productos: fila de la izquierda por columna de la derecha, término a término.')]


T = dict(
    n=1, id='matrices', titulo='Matrices', bloque='Álgebra', saberes=['A1', 'A2', 'D1', 'D7'],
    objetivo='Operar con matrices (suma, producto por un número, producto, traspuesta y potencias), reconocer los tipos de matrices y usarlas para ordenar datos de un problema real.',
    flash=[
        'Una matriz \\(m\\times n\\) es una tabla de números con \\(m\\) filas y \\(n\\) columnas; \\(a_{ij}\\) está en la fila \\(i\\), columna \\(j\\).',
        'Sumar: casilla a casilla, solo con el mismo tamaño. Por un número: se multiplica cada casilla.',
        'Producto \\(AB\\): fila de \\(A\\) por columna de \\(B\\). Solo si «columnas de \\(A\\) = filas de \\(B\\)».',
        'El producto <b>no es conmutativo</b>: en general \\(AB\\neq BA\\).',
        'Traspuesta \\(A^t\\): las filas pasan a ser columnas; \\((AB)^t=B^tA^t\\).',
    ],
    cero=[
        'Imagina la cartelera de un fin de semana en el Teatro Romano de Cartagena: cuántas entradas se venden de cada tipo cada día. Si lo apuntas en una tabla, con los días en filas y los tipos de entrada en columnas, ya tienes una matriz. Una matriz no es más que eso: números ordenados en filas y columnas, de forma que la posición de cada número dice qué significa.',
        'Lo interesante empieza cuando operamos con esas tablas. Sumar dos matrices es sumar las tablas casilla a casilla, como juntar las ventas de dos semanas. Multiplicar es más curioso: para saber cuánto se ha recaudado cada día, multiplicas las entradas de ese día por sus precios y lo sumas. Esa cuenta, «fila por columna», es justo el producto de matrices.',
        'Por eso el producto exige que encajen las dimensiones: cada entrada vendida necesita su precio. Y por eso tampoco da igual el orden: multiplicar ventas por precios tiene sentido, pero precios por ventas, en general, ni siquiera se puede hacer.',
    ],
    fondo=[
        ('Tipos de matrices que debes reconocer', r'''<p>Una matriz es <b>cuadrada</b> si tiene tantas filas como columnas (orden \(n\)). Su <b>diagonal principal</b> son las casillas \(a_{11},a_{22},\dots,a_{nn}\).</p>
<ul><li><b>Identidad</b> \(I\): unos en la diagonal y ceros fuera. Es el «1» de las matrices: \(AI=IA=A\).</li>
<li><b>Nula</b> \(O\): todo ceros.</li>
<li><b>Diagonal</b>: solo puede haber números distintos de cero en la diagonal.</li>
<li><b>Triangular superior</b> (inferior): ceros por debajo (por encima) de la diagonal.</li>
<li><b>Simétrica</b>: \(A^t=A\). <b>Antisimétrica</b>: \(A^t=-A\) (obliga a tener ceros en la diagonal).</li></ul>'''),
        ('Suma y producto por un número', r'''<p>Si \(A\) y \(B\) tienen el mismo tamaño, \((A+B)_{ij}=a_{ij}+b_{ij}\) y \((kA)_{ij}=k\,a_{ij}\). Estas operaciones cumplen las propiedades de siempre: conmutativa, asociativa, elemento neutro (\(O\)) y opuesto (\(-A\)).</p>
<div class="box key"><b>Idea clave</b> Con la suma y el producto por números, las matrices de un mismo tamaño se comportan como vectores: por eso se dice que forman un <b>espacio vectorial</b>.</div>'''),
        ('Producto de matrices', r'''<p>Si \(A\) es \(m\times n\) y \(B\) es \(n\times p\), el producto \(C=AB\) es \(m\times p\) y</p>
<div class="eqd">\[c_{ij}=a_{i1}b_{1j}+a_{i2}b_{2j}+\cdots+a_{in}b_{nj}=\sum_{k=1}^{n}a_{ik}\,b_{kj}\]</div>
<ol class="pasos"><li>Comprueba que «columnas de \(A\) = filas de \(B\)».</li><li>Escribe el tamaño del resultado: filas de \(A\) × columnas de \(B\).</li><li>Para cada casilla \((i,j)\): fila \(i\) de \(A\) por columna \(j\) de \(B\), término a término, y suma.</li></ol>
<p>El producto es asociativo, \((AB)C=A(BC)\), y distributivo, \(A(B+C)=AB+AC\). Pero <b>no es conmutativo</b>, y además puede ocurrir \(AB=O\) con \(A\neq O\) y \(B\neq O\).</p>
<div class="box trap"><b>Cuidado</b> Como \(AB\neq BA\), las identidades notables cambian: \((A+B)^2=A^2+AB+BA+B^2\), que solo es \(A^2+2AB+B^2\) si \(A\) y \(B\) conmutan.</div>'''),
        ('Traspuesta y sus propiedades', r'''<p>La traspuesta \(A^t\) se obtiene cambiando filas por columnas: \((A^t)_{ij}=a_{ji}\). Si \(A\) es \(m\times n\), \(A^t\) es \(n\times m\).</p>
<div class="eqd">\[(A^t)^t=A,\qquad (A+B)^t=A^t+B^t,\qquad (kA)^t=kA^t,\qquad (AB)^t=B^tA^t\]</div>
<p>La última es la que más se usa en la PAU: <b>al trasponer un producto, el orden se invierte</b>.</p>'''),
        ('Potencias y patrones', r'''<p>Para una matriz cuadrada, \(A^2=AA\), \(A^3=A^2A\)… Para calcular \(A^n\) se calculan las primeras potencias, se <b>busca el patrón</b> y se comprueba (por inducción) que se mantiene.</p>
<p>Ejemplo: si \(A=\begin{pmatrix}1&1\\0&1\end{pmatrix}\), entonces \(A^2=\begin{pmatrix}1&2\\0&1\end{pmatrix}\), \(A^3=\begin{pmatrix}1&3\\0&1\end{pmatrix}\) y se intuye \(A^n=\begin{pmatrix}1&n\\0&1\end{pmatrix}\). Si es cierto para \(n\), al multiplicar por \(A\) sale \(\begin{pmatrix}1&n+1\\0&1\end{pmatrix}\): también es cierto para \(n+1\).</p>
<div class="box key"><b>Idea clave</b> Si una potencia da la identidad (\(A^k=I\)) las potencias se repiten cada \(k\): \(A^{n}=A^{\,n\bmod k}\). Si da la nula (\(A^k=O\)), todas las siguientes son nulas.</div>'''),
    ],
    reel='m2-t1-producto', sim=('matmul', 'Multiplica dos matrices casilla a casilla', 'Cambia los números y toca una casilla del resultado: verás qué fila y qué columna se multiplican y la cuenta completa.'),
    ejemplos=[
        dict(t='Producto en los dos órdenes', enun=r'Dadas \(A=\begin{pmatrix}2&1\\1&3\end{pmatrix}\) y \(B=\begin{pmatrix}1&0\\2&1\end{pmatrix}\), calcula \(AB\) y \(BA\). ¿Conmutan?',
             sol=r'''<p>\(AB=\begin{pmatrix}2\cdot1+1\cdot2 & 2\cdot0+1\cdot1\\ 1\cdot1+3\cdot2 & 1\cdot0+3\cdot1\end{pmatrix}=\begin{pmatrix}4&1\\7&3\end{pmatrix}\).</p>
<p>\(BA=\begin{pmatrix}1\cdot2+0\cdot1 & 1\cdot1+0\cdot3\\ 2\cdot2+1\cdot1 & 2\cdot1+1\cdot3\end{pmatrix}=\begin{pmatrix}2&1\\5&5\end{pmatrix}\).</p>
<p class="sol-ok">\(AB\neq BA\): no conmutan. El orden importa.</p>'''),
        dict(t='Una heladería de Cabo de Palos', enun=r'Una heladería vende tarrinas pequeñas, medianas y grandes a 1,50 €, 2,50 € y 3,50 €. El sábado vende 30, 45 y 20, y el domingo 50, 60 y 35. Organiza los datos en matrices y calcula con un producto lo recaudado cada día.',
             sol=r'''<p>Ventas (días × tamaños): \(V=\begin{pmatrix}30&45&20\\50&60&35\end{pmatrix}\), de tamaño \(2\times3\). Precios (tamaños × 1): \(P=\begin{pmatrix}1{,}5\\2{,}5\\3{,}5\end{pmatrix}\), de tamaño \(3\times1\).</p>
<p>Como \(3=3\), se puede hacer \(VP\), que será \(2\times1\):</p>
<p>\(VP=\begin{pmatrix}30\cdot1{,}5+45\cdot2{,}5+20\cdot3{,}5\\50\cdot1{,}5+60\cdot2{,}5+35\cdot3{,}5\end{pmatrix}=\begin{pmatrix}45+112{,}5+70\\75+150+122{,}5\end{pmatrix}=\begin{pmatrix}227{,}5\\347{,}5\end{pmatrix}\).</p>
<p class="sol-ok">Sábado: 227,50 €. Domingo: 347,50 €.</p>'''),
        dict(t='Potencia con patrón (tipo PAU)', enun=r'Sea \(A\) una matriz cuadrada de orden 3 con \(A^2=O\). Demuestra que \((A+I)^2=2A+I\) y deduce \((A+I)^n\).',
             sol=r'''<p>Como \(A\) e \(I\) conmutan, se puede usar la identidad notable: \((A+I)^2=A^2+AI+IA+I^2=O+2A+I=2A+I\).</p>
<p>\((A+I)^3=(A+I)^2(A+I)=(2A+I)(A+I)=2A^2+2A+A+I=3A+I\).</p>
<p>Patrón: \((A+I)^n=nA+I\). Si vale para \(n\), entonces \((A+I)^{n+1}=(nA+I)(A+I)=nA^2+nA+A+I=(n+1)A+I\). ✓</p>
<p class="sol-ok">\((A+I)^n=nA+I\) para todo \(n\ge1\).</p>'''),
    ],
    test=[
        dict(q='Si \\(A\\) es \\(2\\times3\\) y \\(B\\) es \\(3\\times4\\), ¿qué tamaño tiene \\(AB\\)?', o=[
            ('\\(2\\times4\\)', True, 'Correcto: filas de A (2) por columnas de B (4).'),
            ('\\(3\\times3\\)', False, 'Esos son los números «de dentro», los que deben coincidir; no son el tamaño del resultado.'),
            ('\\(4\\times2\\)', False, 'Sería el tamaño de \\(BA\\)… si se pudiera hacer, y no se puede (4 ≠ 2).'),
            ('No se puede multiplicar', False, 'Sí se puede: las columnas de A (3) coinciden con las filas de B (3).')]),
        dict(q='¿Cuál es siempre cierta para matrices cuadradas del mismo orden?', o=[
            ('\\((AB)^t=B^tA^t\\)', True, 'Es la propiedad de la traspuesta de un producto: se invierte el orden.'),
            ('\\(AB=BA\\)', False, 'El producto de matrices no es conmutativo en general.'),
            ('\\((A+B)^2=A^2+2AB+B^2\\)', False, 'Solo si \\(AB=BA\\). En general aparece \\(AB+BA\\).'),
            ('Si \\(AB=O\\), entonces \\(A=O\\) o \\(B=O\\)', False, 'Falso: hay matrices no nulas cuyo producto es la nula.')]),
        dict(q='Si \\(A=\\begin{pmatrix}0&1\\\\0&0\\end{pmatrix}\\), ¿cuánto vale \\(A^{2}\\)?', o=[
            ('La matriz nula', True, 'Fila 1 por columna 2 da 0·1 + 1·0 = 0, y lo mismo el resto: \\(A^2=O\\) aunque \\(A\\neq O\\).'),
            ('\\(A\\)', False, 'Eso pasaría si A fuera idempotente; aquí al multiplicar se pierde el 1.'),
            ('La identidad', False, 'La identidad tendría unos en la diagonal; aquí no aparece ninguno.'),
            ('\\(\\begin{pmatrix}0&1\\\\0&1\\end{pmatrix}\\)', False, 'Repasa la casilla (2,2): fila 2 por columna 2 es 0·1 + 0·0 = 0.')]),
        dict(q='Una matriz antisimétrica cumple \\(A^t=-A\\). ¿Qué pasa con su diagonal?', o=[
            ('Es toda de ceros', True, 'Porque \\(a_{ii}=-a_{ii}\\) obliga a \\(a_{ii}=0\\).'),
            ('Es toda de unos', False, 'Un 1 en la diagonal no cumpliría \\(a_{ii}=-a_{ii}\\).'),
            ('Puede ser cualquiera', False, 'La condición afecta también a la diagonal: el elemento es igual a su opuesto.'),
            ('Es igual a la de \\(A^t\\) cambiada de signo, sin más restricción', False, 'La diagonal de \\(A^t\\) es la misma que la de A, así que la condición obliga a que sea cero.')]),
    ],
    trucos=['Antes de multiplicar, escribe los tamaños debajo de cada matriz: si los de dentro no coinciden, para.',
            'Para comprobar un producto, calcula una sola casilla «al azar» de otra forma: si falla, hay error seguro.',
            'En potencias, calcula \\(A^2\\) y \\(A^3\\) antes de intuir nada: muchos patrones se ven en la tercera.'],
    errores=['Multiplicar casilla a casilla, como en la suma: eso no es el producto de matrices.',
             'Escribir \\((AB)^t=A^tB^t\\): el orden se invierte.',
             'Simplificar \\(AB=AC\\Rightarrow B=C\\) sin saber si \\(A\\) tiene inversa.'],
    videos=[('2ri8spMzIzI', 'Clase completa de matrices desde cero · 2º Bachillerato', 'Mates con Andrés'),
            ('i0OVzJGA1dM', 'Introducción a las matrices: suma, producto y propiedades', 'Enumera2')],
    mas=r'''<p>En la universidad, una matriz es sobre todo una <b>transformación</b>: multiplicar por una matriz gira, estira o proyecta vectores. Así se programan los gráficos de los videojuegos, los brazos de un robot o el buscador de Google (que ordena páginas con potencias de una matriz enorme). En ingenierías y ciencias, Álgebra lineal es asignatura de primer curso y empieza exactamente donde acaba este tema.</p>''',
)
