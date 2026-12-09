from svgs import *


def figs():
    b = arrow_defs()
    b += matriz_svg([[1, 2, 1, '|', 8], [2, '−1', 1, '|', 3], [1, 1, '−1', '|', 0]], 10, 30, 30, 34)
    b += line(170, 80, 205, 80, AC, 2.5, arrow=True) + txt(188, 68, 'Gauss', AC, 12, bold=True)
    b += matriz_svg([[1, 2, 1, '|', 8], [0, '−5', '−1', '|', '−13'], [0, 0, '−9', '|', '−27']], 212, 30, 36, 34, {(1, 0): C6, (2, 0): C6, (2, 1): C6})
    b += txt(205, 160, 'Ceros bajo la diagonal → despeja de abajo arriba: z = 3, y = 2, x = 1', FG, 13, bold=True)
    f1 = svg(410, 175, b, 'El método de Gauss transforma el sistema en uno escalonado')
    b = ''
    rows = [('rg A = rg A* = n.º de incógnitas', 'Compatible determinado', 'una solución', C6),
            ('rg A = rg A* < n.º de incógnitas', 'Compatible indeterminado', 'infinitas', C3),
            ('rg A < rg A*', 'Incompatible', 'ninguna', C4)]
    for i, (a, t, s, c) in enumerate(rows):
        y = 20 + i * 62
        b += f'<rect x="10" y="{y}" width="390" height="52" rx="12" fill="{c}" opacity=".12" stroke="{c}"/>'
        b += txt(20, y + 22, a, FG, 14, 'start', True) + txt(20, y + 42, f'{t}: {s}', c, 14, 'start', True)
    f2 = svg(410, 210, b, 'Clasificación de sistemas según los rangos')
    return [('Gauss en una imagen', f1, 'Cada paso combina filas para hacer un cero. Al final, la última ecuación tiene una sola incógnita.'),
            ('Tipos de sistemas', f2, 'Tras escalonar, una fila \\(0=k\\) con \\(k\\neq0\\) significa incompatible; una fila \\(0=0\\) quita una ecuación.')]


T = dict(
    n=2, id='sistemas', titulo='Sistemas de ecuaciones lineales', bloque='Álgebra', saberes=['D2', 'D3', 'D6', 'F2'],
    objetivo='Plantear sistemas a partir de enunciados, resolverlos por el método de Gauss y discutirlos (también con un parámetro).',
    flash=[
        'Plantear: define las incógnitas con unidades y traduce cada frase a una ecuación.',
        'Gauss: escalona la matriz ampliada \\((A|b)\\) con operaciones de fila y despeja de abajo arriba.',
        'Fila \\(0\\ 0\\ 0\\,|\\,k\\neq0\\): incompatible. Fila \\(0\\ 0\\ 0\\,|\\,0\\): sobra una ecuación.',
        'SCD: una solución; SCI: infinitas (con parámetros); SI: ninguna.',
        'Con parámetro: escalona y mira qué valores anulan los pivotes.',
    ],
    cero=[
        'Un sistema de ecuaciones es un conjunto de condiciones que tienen que cumplirse a la vez. En un cine de Cartagena, si sabes cuántas entradas se vendieron en total y cuánto se recaudó, puedes averiguar cuántas eran de cada tipo.',
        'El método de Gauss es una receta segura: ir eliminando incógnitas fila a fila hasta que la última ecuación tenga solo una. A partir de ahí, se despeja subiendo.',
        'No todos los sistemas tienen una única solución: algunos tienen infinitas (condiciones repetidas) y otros ninguna (condiciones que se contradicen). Saber distinguirlos es «discutir» el sistema.',
    ],
    fondo=[
        ('Plantear un sistema', r'''<ol class="pasos"><li>Lee el enunciado entero y decide qué se pregunta: esas son las incógnitas.</li><li>Escribe «\(x\) = n.º de …» con sus unidades.</li><li>Traduce cada dato a una ecuación. «El doble que» es \(2\cdot\); «tantos como» es \(=\).</li><li>Al terminar, comprueba la solución en el enunciado (no solo en las ecuaciones).</li></ol>'''),
        ('Método de Gauss', r'''<p>Operaciones que no cambian las soluciones: intercambiar filas, multiplicar una fila por un número distinto de 0 y sumar a una fila un múltiplo de otra.</p>
<div class="eqd">\[\left(\begin{array}{ccc|c}a_{11}&a_{12}&a_{13}&b_1\\0&a'_{22}&a'_{23}&b'_2\\0&0&a''_{33}&b''_3\end{array}\right)\]</div>
<p>Haz primero los ceros de la primera columna usando la fila 1, después el de la segunda columna usando la fila 2.</p>'''),
        ('Discusión: Rouché-Frobenius', r'''<p>Si \(A\) es la matriz de coeficientes, \(A^*\) la ampliada y \(n\) el número de incógnitas:</p>
<div class="eqd">\[\operatorname{rg}A=\operatorname{rg}A^*=n\ \text{(SCD)}\qquad \operatorname{rg}A=\operatorname{rg}A^*&lt;n\ \text{(SCI)}\qquad \operatorname{rg}A\neq\operatorname{rg}A^*\ \text{(SI)}\]</div>
<p>Con Gauss el rango se ve contando filas no nulas tras escalonar. También se puede usar el determinante: si \(|A|\neq0\), el sistema 3 × 3 es SCD.</p>'''),
        ('Sistemas con parámetro', r'''<p>Escalona dejando el parámetro en las casillas. El último pivote suele quedar como una expresión, por ejemplo \((a-1)z=1\):</p>
<ul><li>Si \(a\neq1\), se despeja \(z\): SCD.</li><li>Si \(a=1\), la fila queda \(0=1\): SI (o \(0=0\): SCI).</li></ul>
<div class="box key"><b>Idea clave</b> Divide entre una expresión con parámetro solo después de haber dicho que no vale cero.</div>'''),
    ],
    reel='mc-t2-gauss', sim=('gauss3', 'Resuelve un sistema 3 × 3 por Gauss', 'Escribe los coeficientes: el simulador muestra cada paso de Gauss, clasifica el sistema y da la solución.'),
    ejemplos=[
        dict(t='Gauss paso a paso', enun=r'Resuelve \(\begin{cases}x+2y+z=8\\2x-y+z=3\\x+y-z=0\end{cases}\)',
             sol=r'''<p>\(F_2-2F_1\): \(-5y-z=-13\). \(F_3-F_1\): \(-y-2z=-8\).</p>
<p>\(5F_3-F_2\): \(-9z=-27\Rightarrow z=3\). Entonces \(-5y-3=-13\Rightarrow y=2\) y \(x=8-4-3=1\).</p><p class="sol-ok">\((x,y,z)=(1,2,3)\). SCD.</p>'''),
        dict(t='Entradas de cine', enun=r'Un cine de Cartagena vende entradas de adulto (8 €), joven (6 €) e infantil (4 €). En una sesión vende 200 entradas, recauda 1240 € y vende tantas de adulto como de joven e infantil juntas. ¿Cuántas de cada tipo?',
             sol=r'''<p>\(a,j,n\) = entradas de cada tipo: \(a+j+n=200\), \(8a+6j+4n=1240\), \(a=j+n\).</p>
<p>De la 1.ª y la 3.ª: \(2a=200\Rightarrow a=100\) y \(j+n=100\). En la 2.ª: \(6j+4n=440\Rightarrow 6j+4(100-j)=440\Rightarrow j=20\).</p><p class="sol-ok">100 de adulto, 20 de joven y 80 infantiles. (Comprobación: 800 + 120 + 320 = 1240 € ✓.)</p>'''),
        dict(t='Discusión con parámetro', enun=r'Discute y resuelve según \(a\): \(\begin{cases}x+y+z=1\\x+2y+z=2\\x+y+az=2\end{cases}\)',
             sol=r'''<p>\(F_2-F_1\): \(y=1\). \(F_3-F_1\): \((a-1)z=1\).</p>
<ul><li>\(a\neq1\): SCD, \(z=\frac{1}{a-1}\), \(y=1\), \(x=1-y-z=\frac{-1}{a-1}\).</li><li>\(a=1\): queda \(0=1\): SI.</li></ul>
<p class="sol-ok">SCD si \(a\neq1\) con \(\left(\frac{-1}{a-1},1,\frac1{a-1}\right)\); SI si \(a=1\).</p>'''),
    ],
    test=[
        dict(q='Tras escalonar aparece la fila \\((0\\ 0\\ 0\\,|\\,5)\\). El sistema es…', o=[
            ('Incompatible', True, 'Dice \\(0=5\\): ninguna solución.'),
            ('Compatible indeterminado', False, 'Eso pasaría con \\(0=0\\).'),
            ('Compatible determinado', False, 'Una contradicción impide cualquier solución.'),
            ('Depende de las otras filas', False, 'Una sola contradicción basta.')]),
        dict(q='Un sistema 3 × 3 con rg A = rg A* = 2 tiene…', o=[
            ('Infinitas soluciones con un parámetro', True, '3 incógnitas − 2 ecuaciones útiles = 1 parámetro.'),
            ('Una solución', False, 'Haría falta rango 3.'),
            ('Ninguna solución', False, 'Los rangos son iguales.'),
            ('Dos soluciones', False, 'Un sistema lineal nunca tiene exactamente dos.')]),
        dict(q='¿Cuál NO es una operación válida en Gauss?', o=[
            ('Multiplicar una fila por 0', True, 'Perderías esa ecuación.'),
            ('Cambiar dos filas', False, 'Sí es válida.'),
            ('Sumar a una fila otra multiplicada por 3', False, 'Sí es válida.'),
            ('Multiplicar una fila por −2', False, 'Sí es válida.')]),
        dict(q='En \\((a-2)z=a-2\\), si \\(a=2\\)…', o=[
            ('Queda \\(0=0\\): hay que mirar las demás filas (posible SCI)', True, 'La ecuación desaparece.'),
            ('El sistema es incompatible', False, 'No hay contradicción.'),
            ('\\(z=1\\)', False, 'Eso es para \\(a\\neq2\\).'),
            ('\\(z=0\\)', False, 'No se puede dividir entre 0.')]),
    ],
    trucos=['Cuando tengas un 1 en la primera casilla, úsalo como pivote: evita fracciones.', 'Comprueba la solución en las tres ecuaciones originales.', 'Reto en grupo: inventad un problema de entradas y precios y pasadlo a otro grupo.'],
    errores=['Operar solo con los coeficientes y olvidar el término independiente.', 'Dividir entre una expresión con parámetro sin estudiar cuándo vale 0.', 'Confundir SCI con SI.'],
    videos=[('RGchECmeIFk', 'Discutir y resolver un sistema 3 × 3 con parámetro por Gauss', 'Mates con Andrés'),
            ('xnRasQjUEf4', 'Discutir un sistema con Rouché-Frobenius', 'unicoos')],
    mas=r'''<p>Carl Friedrich Gauss dio nombre al método, pero en China se usaba ya hace unos 2000 años en el libro <i>Los nueve capítulos sobre el arte matemático</i>. Hoy los ordenadores resuelven sistemas con millones de incógnitas para predecir el tiempo, calcular estructuras o planificar redes de transporte.</p>''',
)
