from svgs import *
from ._fig import tabla


def figs():
    P = Plot(400, 320, (-1, 9), (-1, 8), pad=34)
    P.axes(xt=[1, 2, 3, 4, 5, 6, 7, 8], yt=[1, 2, 3, 4, 5, 6, 7], xl='x', yl='y')
    pts = [(0, 0), (6, 0), (4, 3), (0, 5)]
    P.raw('<polygon points="' + ' '.join(f'{P.X(x)},{P.Y(y)}' for x, y in pts) + f'" fill="{C6}" fill-opacity=".25" stroke="none"/>')
    P.curve(lambda x: (10 - x) / 2, -0.5, 8.5, c=AC)
    P.curve(lambda x: (18 - 3 * x) / 2, 2.3, 6.4, c=C4)
    for x, y in pts:
        P.dot(x, y, C6, 4)
    P.label(8.4, 1.4, 'x + 2y ≤ 10', AC, 12.5, 'end'); P.label(5.2, 6.4, '3x + 2y ≤ 18', C4, 12.5, 'start')
    f1 = P.render('Región del plano solución de un sistema de inecuaciones con x ≥ 0, y ≥ 0')
    rows = [('Paso 1', 'dibuja la recta (cambia ≤ por =)', AC), ('Paso 2', 'prueba un punto, por ejemplo (0, 0)', C2), ('Paso 3', 'si cumple, ese lado es solución', C3),
            ('Paso 4', 'intersecta todas las regiones', C4), ('Vértices', 'cortes de las rectas dos a dos', C6)]
    f2 = tabla(rows, x2=96, size=13, label='Cómo resolver inecuaciones con dos incógnitas')
    return [('Región factible', f1, 'La solución de un sistema de inecuaciones lineales es un polígono (o una región sin límite).'),
            ('Método gráfico', f2, 'Un punto de prueba decide qué semiplano es la solución.')]


T = dict(
    n=5, id='inecuaciones', titulo='Inecuaciones y sistemas de inecuaciones', bloque='Álgebra', saberes=['C3', 'E2'],
    objetivo='Resolver inecuaciones de primer y segundo grado y racionales con una incógnita, y sistemas de inecuaciones lineales con dos incógnitas por el método gráfico, como base de la programación lineal.',
    flash=[
        'Al multiplicar o dividir por un número negativo, la desigualdad cambia de sentido.',
        'Segundo grado: raíces y signo de la parábola entre ellas.',
        'Racionales: tabla de signos; los ceros del denominador nunca entran.',
        'Con dos incógnitas: cada inecuación lineal es un semiplano.',
        'La solución de un sistema es la intersección de los semiplanos.',
    ],
    cero=[
        'Una inecuación compara con <, >, ≤ o ≥ en lugar de =.',
        'Sus soluciones no son un número sino muchos: un intervalo o una región del plano.',
        'Sirven para expresar límites: presupuesto máximo, horas disponibles, mínimos de producción.',
    ],
    fondo=[
        ('Una incógnita', r'''<p>Las de <b>primer grado</b> se resuelven como ecuaciones, cambiando el sentido si se multiplica por un negativo: \(-3x+6>0\Rightarrow x<2\). Las de <b>segundo grado</b>: se hallan las raíces y se estudia el signo, \(x^2-5x+4\le0\Rightarrow[1,4]\). Las <b>racionales</b> \(\frac{P}{Q}\ge0\): tabla de signos con las raíces de numerador y denominador. Los <b>sistemas</b> de inecuaciones con una incógnita se resuelven intersectando los intervalos.</p>'''),
        ('Dos incógnitas', r'''<p>La inecuación \(ax+by\le c\) tiene como solución un <b>semiplano</b>: se dibuja la recta \(ax+by=c\) y se prueba un punto que no esté en ella. Si lo cumple, la solución es su lado. Si la desigualdad es estricta, la recta no se incluye (se dibuja discontinua).</p>'''),
        ('Sistemas y región factible', r'''<p>Con varias inecuaciones, la solución es la intersección: la <b>región factible</b>. Suele ser un polígono cuyos <b>vértices</b> se obtienen resolviendo los sistemas de las rectas dos a dos. En 2.º de Bachillerato se usará para la <b>programación lineal</b>: buscar el máximo beneficio o el mínimo coste dentro de la región, que siempre se alcanza en un vértice.</p>'''),
        ('Un problema real', r'''<p>Un taller de Cartagena fabrica mesas (\(x\)) y sillas (\(y\)). Cada mesa usa 1 h de corte y 3 de montaje; cada silla, 2 h de corte y 2 de montaje. Hay 10 h de corte y 18 de montaje. Restricciones: \(x+2y\le10\), \(3x+2y\le18\), \(x\ge0\), \(y\ge0\). La región tiene vértices \((0,0)\), \((6,0)\), \((4,3)\) y \((0,5)\). Resolverlo en grupo, repartiendo quién dibuja cada recta, ayuda a no olvidar ninguna restricción.</p>
<div class="box trap"><b>Cuidado</b> Comprueba el semiplano con un punto: no te fíes de «≤ es abajo», porque depende del signo de y.</div>'''),
    ],
    reel='c1-t5-inecuaciones', sim=('region', 'Región factible', 'Mueve los coeficientes de dos restricciones del tipo ax + by ≤ c (con x ≥ 0, y ≥ 0): verás la región, sus vértices y si un punto la cumple.'),
    ejemplos=[
        dict(t='Segundo grado', enun=r'Resuelve \(x^2-x-6>0\).',
             sol=r'''<p>Raíces: \(x=-2\), \(x=3\). La parábola abre hacia arriba: positiva fuera de las raíces.</p><p class="sol-ok">\((-\infty,-2)\cup(3,\infty)\).</p>'''),
        dict(t='Racional', enun=r'Resuelve \(\frac{x+1}{x-3}\le0\).',
             sol=r'''<p>Ceros: \(-1\) (numerador, entra) y \(3\) (denominador, no entra). Signo: + en \((-\infty,-1)\), − en \((-1,3)\), + en \((3,\infty)\).</p><p class="sol-ok">\([-1,3)\).</p>'''),
        dict(t='Región', enun=r'Halla los vértices de la región \(x+2y\le10\), \(3x+2y\le18\), \(x\ge0\), \(y\ge0\).',
             sol=r'''<p>Cortes: con los ejes, \((0,0)\), \((6,0)\) y \((0,5)\). Entre las dos rectas: restando, \(2x=8\Rightarrow x=4\), \(y=3\).</p><p class="sol-ok">Vértices \((0,0)\), \((6,0)\), \((4,3)\), \((0,5)\).</p>'''),
    ],
    test=[
        dict(q=r'\(-2x\ge8\) equivale a…', o=[(r'\(x\le-4\)', True, 'Divides por −2 y cambia el sentido.'), (r'\(x\ge-4\)', False, 'Falta cambiar el sentido.'), (r'\(x\ge4\)', False, 'Signo.'), (r'\(x\le4\)', False, 'No.')]),
        dict(q=r'\(x^2+1<0\) tiene como solución…', o=[('ningún número real', True, 'x² + 1 siempre es positivo.'), ('todo ℝ', False, 'Al revés.'), ('x < −1', False, 'No.'), ('(−1, 1)', False, 'No.')]),
        dict(q='¿Cumple (0, 0) la inecuación 2x − y > 3?', o=[('No: 0 > 3 es falso', True, 'La solución es el otro semiplano.'), ('Sí', False, 'No.'), ('Está en la recta', False, 'No.'), ('Depende', False, 'Se comprueba.')]),
        dict(q='Los vértices de la región factible se hallan…', o=[('resolviendo los sistemas de las rectas dos a dos', True, 'Cada vértice es un corte.'), ('con la fórmula de segundo grado', False, 'No.'), ('derivando', False, 'No.'), ('tomando (0, 0)', False, 'Solo es uno a veces.')]),
    ],
    trucos=['Usa (0, 0) como punto de prueba si no está en la recta.', 'Sombrea solo la región final para no liarte.', 'Comprueba que cada vértice cumple todas las restricciones.'],
    errores=['No cambiar el sentido al dividir por un negativo.', 'Incluir los ceros del denominador.', 'Olvidar x ≥ 0 e y ≥ 0 en problemas reales.'],
    videos=[('_kstAUrbwkU', 'Inecuaciones de segundo grado: casos especiales', 'Javier Valdés Gómez')],
    mas=r'''<p>GeoGebra dibuja regiones escribiendo directamente las inecuaciones, por ejemplo «x + 2y ≤ 10 ∧ 3x + 2y ≤ 18». La programación lineal nació en la Segunda Guerra Mundial para organizar suministros y hoy planifica rutas de transporte y producción.</p>''',
)
