from svgs import *


def figs():
    # 1. árbol de Rouché
    b = arrow_defs()
    def caja(x, y, w, h, s, c, s2=None):
        o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{c}" fill-opacity=".14" stroke="{c}" stroke-width="2"/>'
        o += txt(x + w / 2, y + (h / 2 + 5 if not s2 else h / 2 - 4), s, FG, 15, bold=True)
        if s2:
            o += txt(x + w / 2, y + h / 2 + 16, s2, MU, 13)
        return o
    b += caja(110, 10, 220, 44, '¿rg A = rg A*?', AC)
    b += line(170, 54, 90, 96, MU, 2, arrow=True) + line(270, 54, 350, 96, MU, 2, arrow=True)
    b += txt(112, 80, 'no', C4, 14, bold=True) + txt(330, 80, 'sí', C6, 14, bold=True)
    b += caja(10, 100, 170, 52, 'Incompatible', C4, 'sin solución')
    b += caja(260, 100, 170, 52, 'Compatible', C6, 'hay solución')
    b += line(310, 152, 250, 196, MU, 2, arrow=True) + line(380, 152, 420, 196, MU, 2, arrow=True)
    b += txt(250, 178, 'rg = n.º incógnitas', MU, 12.5, 'end') + txt(410, 178, 'rg < n.º incógn.', MU, 12.5, 'start')
    b += caja(160, 200, 170, 52, 'Determinado', C6, 'solución única')
    b += caja(340, 200, 150, 52, 'Indeterminado', C3, 'infinitas')
    f1 = svg(500, 262, b, 'Árbol de decisión del teorema de Rouché-Frobenius')
    # 2. tres planos
    b = ''
    def plano(pts, c, op=.25):
        return f'<polygon points="{pts}" fill="{c}" fill-opacity="{op}" stroke="{c}" stroke-width="1.6"/>'
    # SCD: tres planos por un punto
    b += plano('20,70 120,40 150,100 50,130', AC) + plano('60,20 100,30 110,150 70,140', C4) + plano('25,105 150,60 150,80 25,125', C6)
    b += '<circle cx="86" cy="86" r="5" fill="var(--fg)"/>' + txt(86, 178, 'SCD: un punto', FG, 14, bold=True)
    # SCI: haz de planos por una recta
    b += plano('190,40 300,40 300,90 190,90', AC) + plano('190,90 300,90 320,150 210,150', C4) + plano('190,90 300,90 280,30 170,30', C6)
    b += line(190, 90, 300, 90, FG, 3) + txt(245, 178, 'SCI: una recta', FG, 14, bold=True)
    # SI: prisma
    b += plano('350,120 410,30 470,120', 'none', 0)
    b += plano('350,120 380,75 400,150 370,190', AC) + plano('380,75 410,30 430,105 400,150', C4) + plano('350,120 470,120 490,165 370,190', C6)
    b += txt(420, 210, 'SI: se cortan dos a dos', FG, 14, bold=True)
    f2 = svg(510, 222, b, 'Interpretación geométrica: tres planos que se cortan en un punto, en una recta o que no tienen punto común')
    return [('Rouché-Frobenius de un vistazo', f1, 'Primero se compara el rango de la matriz de coeficientes con el de la ampliada; luego, con el número de incógnitas.'),
            ('Cada ecuación es un plano', f2, 'Con tres incógnitas, cada ecuación es un plano del espacio. Resolver el sistema es buscar los puntos comunes a los tres.')]


T = dict(
    n=3, id='sistemas', titulo='Sistemas de ecuaciones lineales', bloque='Álgebra', saberes=['D3', 'D4', 'D5', 'D7', 'F2'],
    objetivo='Plantear sistemas a partir de un enunciado, discutirlos con el teorema de Rouché-Frobenius (también con parámetros) y resolverlos por Gauss o por Cramer.',
    flash=[
        'Matriz de coeficientes \\(A\\) y ampliada \\(A^*\\) (con la columna de términos independientes).',
        'Rouché: compatible \\(\\iff \\operatorname{rg}A=\\operatorname{rg}A^*\\). Determinado si además ese rango = n.º de incógnitas.',
        'Gauss: hacer ceros por debajo de la diagonal con operaciones de fila y resolver «de abajo arriba».',
        'Cramer (solo si \\(|A|\\neq0\\)): \\(x_i=|A_i|/|A|\\), cambiando la columna \\(i\\) por los términos independientes.',
        'Con parámetro: \\(|A|=0\\) da los valores «especiales»; para el resto, SCD.',
    ],
    cero=[
        'Un sistema de ecuaciones es un conjunto de condiciones que tienen que cumplirse a la vez. Por ejemplo: tres amigos de Cartagena pagan juntos una cena, sabemos lo que suman sus partes y alguna relación entre ellas, y queremos averiguar lo que puso cada uno.',
        'Puede pasar que haya una única respuesta, que haya infinitas (porque una condición repite lo que ya decían las otras) o que no haya ninguna (porque dos condiciones se contradicen). Discutir un sistema es averiguar en cuál de los tres casos estamos antes de ponernos a resolver.',
        'La herramienta para discutir es el rango que vimos en el tema anterior: cuenta cuántas ecuaciones aportan información de verdad. Y para resolver, el método de Gauss convierte el sistema en una escalera que se baja peldaño a peldaño.',
    ],
    fondo=[
        ('Forma matricial', r'''<p>Un sistema de \(m\) ecuaciones y \(n\) incógnitas se escribe \(AX=B\), con \(A\) la matriz de coeficientes (\(m\times n\)), \(X\) la columna de incógnitas y \(B\) la de términos independientes. La <b>matriz ampliada</b> es \(A^*=(A\,|\,B)\).</p>
<p>Si \(B=0\) el sistema es <b>homogéneo</b>: siempre tiene al menos la solución \(x=y=z=0\).</p>'''),
        ('Teorema de Rouché-Frobenius', r'''<div class="eqd">\[\text{compatible}\iff\operatorname{rg}A=\operatorname{rg}A^*\]</div>
<ul><li>\(\operatorname{rg}A=\operatorname{rg}A^*=n\) (incógnitas): <b>compatible determinado</b> (SCD), solución única.</li>
<li>\(\operatorname{rg}A=\operatorname{rg}A^*&lt;n\): <b>compatible indeterminado</b> (SCI), infinitas soluciones con \(n-\operatorname{rg}A\) parámetros.</li>
<li>\(\operatorname{rg}A\neq\operatorname{rg}A^*\): <b>incompatible</b> (SI), sin solución.</li></ul>
<div class="box key"><b>Idea clave</b> El rango de \(A^*\) solo puede ser igual al de \(A\) o una unidad mayor. Si sale mayor, hay una ecuación que contradice a las demás.</div>'''),
        ('Discusión con un parámetro (receta PAU)', r'''<ol class="pasos"><li>Si \(A\) es cuadrada, calcula \(|A|\) en función del parámetro y busca los valores que lo anulan.</li>
<li>Para el resto de valores: \(\operatorname{rg}A=\operatorname{rg}A^*=n\Rightarrow\) SCD.</li>
<li>Para cada valor que anula \(|A|\): sustituye y calcula \(\operatorname{rg}A\) y \(\operatorname{rg}A^*\) (orlando un menor no nulo de \(A\) con la columna \(B\)).</li>
<li>Escribe la conclusión en una frase por caso.</li></ol>'''),
        ('Método de Gauss', r'''<p>Se escalona la matriz ampliada con tres operaciones que no cambian las soluciones: intercambiar filas, multiplicar una fila por un número no nulo y sumar a una fila un múltiplo de otra.</p>
<ol class="pasos"><li>Usa la fila 1 para hacer ceros en la primera columna de las demás.</li><li>Usa la fila 2 para hacer cero en la segunda columna de la fila 3.</li><li>Lee el resultado: una fila \((0\ 0\ 0\,|\,c)\) con \(c\neq0\) es una contradicción (SI); una fila de ceros sobra (SCI).</li><li>Si es SCD, despeja desde la última ecuación hacia arriba.</li></ol>'''),
        ('Regla de Cramer y sistemas con infinitas soluciones', r'''<p>Si \(A\) es cuadrada y \(|A|\neq0\):</p><div class="eqd">\[x=\frac{|A_x|}{|A|},\quad y=\frac{|A_y|}{|A|},\quad z=\frac{|A_z|}{|A|}\]</div>
<p>donde \(A_x\) es \(A\) con la columna de la \(x\) cambiada por \(B\). En un SCI se eliminan las ecuaciones que sobran, se pasan al otro lado las incógnitas que no están en el menor no nulo, y se llaman parámetro (\(\lambda\)).</p>
<div class="box trap"><b>Cuidado</b> Cramer exige \(|A|\neq0\). Si te piden resolver «cuando sea compatible indeterminado», usa Gauss o pasa un parámetro al segundo miembro.</div>'''),
    ],
    reel='m2-t3-gauss', sim=('rouche', 'Discute un sistema con parámetro', 'Mueve el parámetro k y mira cómo cambian los rangos, el tipo de sistema y la solución. Prueba con los valores especiales k = 1 y k = −2.'),
    ejemplos=[
        dict(t='Gauss paso a paso', enun=r'Resuelve \(\begin{cases}x+y+z=6\\2x-y+z=3\\x+2y-z=2\end{cases}\)',
             sol=r'''<p>Ampliada: \(\left(\begin{array}{ccc|c}1&1&1&6\\2&-1&1&3\\1&2&-1&2\end{array}\right)\). \(F_2\to F_2-2F_1\), \(F_3\to F_3-F_1\):</p>
<p>\(\left(\begin{array}{ccc|c}1&1&1&6\\0&-3&-1&-9\\0&1&-2&-4\end{array}\right)\). \(F_3\to 3F_3+F_2\): \(\left(\begin{array}{ccc|c}1&1&1&6\\0&-3&-1&-9\\0&0&-7&-21\end{array}\right)\).</p>
<p>De abajo arriba: \(z=3\); \(-3y-3=-9\Rightarrow y=2\); \(x+2+3=6\Rightarrow x=1\).</p><p class="sol-ok">\((x,y,z)=(1,2,3)\). Comprueba en la 3.ª: \(1+4-3=2\) ✓.</p>'''),
        dict(t='Plantear el sistema (Cartagena)', enun=r'En un puesto del mercado de Santa Florentina, 2 kg de naranjas, 1 de limones y 1 de manzanas cuestan 7 €; 1 kg de naranjas y 2 de manzanas, 6 €; y 1 kg de cada, 5 €. ¿Cuánto cuesta el kilo de cada fruta?',
             sol=r'''<p>Con \(x,y,z\) los precios de naranjas, limones y manzanas: \(\begin{cases}2x+y+z=7\\x+2z=6\\x+y+z=5\end{cases}\)</p>
<p>Restando la 3.ª a la 1.ª: \(x=2\). En la 2.ª: \(2+2z=6\Rightarrow z=2\). En la 3.ª: \(2+y+2=5\Rightarrow y=1\).</p>
<p class="sol-ok">Naranjas 2 €/kg, limones 1 €/kg, manzanas 2 €/kg. Comprobación en la 1.ª: \(4+1+2=7\) ✓.</p>'''),
        dict(t='Discusión con parámetro', enun=r'Discute y resuelve según \(k\): \(\begin{cases}x+y+kz=1\\x+ky+z=1\\kx+y+z=1\end{cases}\)',
             sol=r'''<p>\(|A|=\begin{vmatrix}1&1&k\\1&k&1\\k&1&1\end{vmatrix}=-(k-1)^2(k+2)\). Se anula en \(k=1\) y \(k=-2\).</p>
<p><b>\(k\neq1,-2\)</b>: \(\operatorname{rg}A=\operatorname{rg}A^*=3\): SCD. Por simetría \(x=y=z\), y \(x+x+kx=1\Rightarrow x=y=z=\dfrac{1}{k+2}\).</p>
<p><b>\(k=1\)</b>: las tres ecuaciones son \(x+y+z=1\): \(\operatorname{rg}A=\operatorname{rg}A^*=1&lt;3\): SCI con dos parámetros, \((1-\lambda-\mu,\lambda,\mu)\).</p>
<p><b>\(k=-2\)</b>: \(\operatorname{rg}A=2\), pero el menor de \(A^*\) formado por las columnas 1, 2 y \(B\) vale \(\begin{vmatrix}1&1&1\\1&-2&1\\-2&1&1\end{vmatrix}=-9\neq0\): \(\operatorname{rg}A^*=3\). SI.</p>
<p class="sol-ok">SCD si \(k\neq1,-2\); SCI si \(k=1\); SI si \(k=-2\).</p>'''),
    ],
    test=[
        dict(q='Si \\(\\operatorname{rg}A=2\\) y \\(\\operatorname{rg}A^*=3\\), el sistema es…', o=[
            ('Incompatible', True, 'Los rangos son distintos: hay una ecuación que contradice a las demás.'),
            ('Compatible indeterminado', False, 'Para ser compatible, los dos rangos deben coincidir.'),
            ('Compatible determinado', False, 'Además de ser compatible, haría falta que el rango fuera igual al número de incógnitas.'),
            ('Depende del número de incógnitas', False, 'Con rangos distintos ya no hay solución, sean cuantas sean las incógnitas.')]),
        dict(q='Un sistema homogéneo (todos los términos independientes 0)…', o=[
            ('Siempre es compatible', True, 'La solución trivial (todo ceros) siempre lo cumple, y \\(\\operatorname{rg}A=\\operatorname{rg}A^*\\).'),
            ('Siempre es determinado', False, 'Si \\(|A|=0\\) tiene infinitas soluciones.'),
            ('Puede ser incompatible', False, 'Añadir una columna de ceros no aumenta el rango.'),
            ('Nunca tiene solución única', False, 'Si \\(|A|\\neq0\\), la única solución es la trivial.')]),
        dict(q='Al escalonar aparece la fila \\((0\\ 0\\ 0\\,|\\,0)\\). Significa que…', o=[
            ('Esa ecuación sobraba: era combinación de las otras', True, 'Una fila de ceros se elimina; si quedan menos ecuaciones que incógnitas, será SCI.'),
            ('El sistema es incompatible', False, 'Incompatible sería \\((0\\ 0\\ 0\\,|\\,c)\\) con \\(c\\neq0\\).'),
            ('La solución es 0', False, 'No dice nada del valor de las incógnitas.'),
            ('Hay que empezar de nuevo', False, 'Es un resultado válido de Gauss, no un error.')]),
        dict(q='¿Cuándo se puede usar la regla de Cramer?', o=[
            ('Cuando la matriz de coeficientes es cuadrada con determinante no nulo', True, 'Es la condición para dividir entre \\(|A|\\).'),
            ('Siempre', False, 'Si \\(|A|=0\\) la fórmula divide entre cero.'),
            ('Solo en sistemas 2 × 2', False, 'Vale para cualquier tamaño cuadrado; en 3 × 3 es lo habitual en la PAU.'),
            ('Solo si el sistema es homogéneo', False, 'Un homogéneo con \\(|A|\\neq0\\) solo tiene la solución trivial; Cramer no aporta nada ahí.')]),
    ],
    trucos=['En la PAU, escribe la discusión como una tabla de casos: valores de \\(k\\), \\(\\operatorname{rg}A\\), \\(\\operatorname{rg}A^*\\) y tipo.',
            'Comprueba siempre la solución en la ecuación que no usaste para despejar.',
            'Reto en grupo: que cada persona invente un sistema SCD, SCI o SI y el resto lo clasifique sin resolverlo.'],
    errores=['Concluir «SCI» al ver \\(|A|=0\\) sin mirar el rango de \\(A^*\\).', 'Usar Cramer con \\(|A|=0\\).', 'En Gauss, operar solo en la matriz de coeficientes y olvidar la columna de términos independientes.'],
    videos=[('0QuWZN_v1H0', 'Discutir y resolver un sistema 3×3 con parámetro por determinantes (Rouché)', 'Mates con Andrés'),
            ('xnRasQjUEf4', 'Discutir un sistema con Rouché-Frobenius', 'unicoos')],
    mas=r'''<p>Los ordenadores resuelven sistemas con millones de incógnitas (para simular puentes, el tiempo o el tráfico) usando versiones refinadas de Gauss. En la universidad verás la <b>factorización LU</b> (Gauss guardado para reutilizarlo) y los métodos iterativos. Un detalle importante: el ordenador nunca calcula la inversa para resolver \(AX=B\); escalona, porque es más rápido y más preciso.</p>''',
)
