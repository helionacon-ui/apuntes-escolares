from svgs import *
from ._fig import tabla


def figs():
    b = ''
    rows = [['', '1', '−6', '11', '−6'], ['1', '', '1', '−5', '6'], ['', '1', '−5', '6', '0']]
    for r, fila in enumerate(rows):
        for c, v in enumerate(fila):
            col = C4 if (r == 1 and c == 0) else (C6 if (r == 2 and c == 4) else FG)
            b += txt(60 + c * 70, 50 + r * 46, v, col, 18, bold=(r == 2))
    b += line(90, 20, 90, 140, MU, 2) + line(40, 110, 380, 110, MU, 2)
    b += txt(210, 180, 'x³ − 6x² + 11x − 6 = (x − 1)(x² − 5x + 6)', AC, 14, bold=True)
    b += txt(210, 204, '= (x − 1)(x − 2)(x − 3)', AC, 14, bold=True)
    f1 = svg(420, 220, b, 'Regla de Ruffini dividiendo entre x − 1 con resto 0')
    rows2 = [('Sacar factor común', 'x³ − 4x = x(x² − 4)', AC), ('Identidades notables', 'x² − 4 = (x − 2)(x + 2)', C2), ('Segundo grado', 'ax² + bx + c = a(x − x₁)(x − x₂)', C3),
             ('Ruffini', 'prueba divisores del término independiente', C4), ('Teorema del resto', 'P(a) = resto de dividir entre x − a', C6)]
    f2 = tabla(rows2, x2=164, size=13, label='Herramientas para factorizar')
    return [('La regla de Ruffini', f1, 'Si el resto es 0, el número probado es una raíz y x − a es un factor.'),
            ('Factorizar', f2, 'En este orden: factor común, identidades, segundo grado y Ruffini.')]


T = dict(
    n=3, id='polinomios', titulo='Polinomios y fracciones algebraicas', bloque='Álgebra', saberes=['C1'],
    objetivo='Operar con polinomios, dividir con Ruffini, factorizar usando raíces e identidades notables, y simplificar y operar fracciones algebraicas.',
    flash=[
        'Teorema del resto: el resto de P(x) : (x − a) es P(a).',
        'Las raíces enteras de un polinomio con coeficientes enteros dividen al término independiente.',
        r'\((a\pm b)^2=a^2\pm2ab+b^2\); \((a+b)(a-b)=a^2-b^2\).',
        'Para simplificar una fracción algebraica, factoriza numerador y denominador.',
        'Para sumar fracciones algebraicas, usa el mínimo común múltiplo de los denominadores.',
    ],
    cero=[
        'Un polinomio es una suma de términos con x elevada a exponentes naturales: 3x² − 5x + 2.',
        'Factorizar es escribirlo como producto, igual que 12 = 2·2·3.',
        'Las raíces son los valores de x que hacen 0 el polinomio.',
    ],
    fondo=[
        ('Operaciones con polinomios', r'''<p>Se suman y restan agrupando términos semejantes y se multiplican aplicando la propiedad distributiva. Para dividir se usa el algoritmo de la división o, si el divisor es \(x-a\), la <b>regla de Ruffini</b>. El <b>teorema del resto</b> dice que el resto de dividir \(P(x)\) entre \(x-a\) es \(P(a)\); por eso, si \(P(a)=0\), \(x-a\) es un factor de \(P\).</p>'''),
        ('Factorización', r'''<p>Pasos: 1) sacar factor común; 2) reconocer identidades notables; 3) si es de segundo grado, hallar las raíces con la fórmula; 4) si es de grado mayor, probar con Ruffini los divisores del término independiente. Ejemplo: \(x^3-6x^2+11x-6\): los candidatos son ±1, ±2, ±3, ±6; \(P(1)=0\), y queda \((x-1)(x^2-5x+6)=(x-1)(x-2)(x-3)\).</p>'''),
        ('Fracciones algebraicas', r'''<p>Son cocientes de polinomios. Se <b>simplifican</b> factorizando y tachando factores comunes (nunca sumandos): \(\frac{x^2-4}{x^2+2x}=\frac{(x-2)(x+2)}{x(x+2)}=\frac{x-2}{x}\). Se <b>suman</b> con el mínimo común múltiplo: \(\frac1{x}+\frac{2}{x+1}=\frac{x+1+2x}{x(x+1)}=\frac{3x+1}{x(x+1)}\). Se multiplican y dividen como fracciones numéricas.</p>'''),
        ('Para qué sirven', r'''<p>Los polinomios modelizan ingresos, costes y beneficios: si una empresa vende \(x\) unidades a \(50-x\) euros cada una, sus ingresos son \(I(x)=x(50-x)=50x-x^2\). Factorizar permite saber cuándo un beneficio es cero (punto muerto) y simplificar fórmulas como el coste medio \(\frac{C(x)}{x}\).</p>
<div class="box trap"><b>Cuidado</b> En \(\frac{x+3}{x}\) no se puede tachar la x: solo se tachan <b>factores</b>, no sumandos.</div>'''),
    ],
    reel='c1-t3-polinomios', sim=('ruffini', 'Ruffini paso a paso', 'Escribe los coeficientes de un polinomio de grado 3 y el número a: el simulador hace la división, da el resto y comprueba el teorema del resto.'),
    ejemplos=[
        dict(t='Factorizar', enun=r'Factoriza \(P(x)=2x^3-2x^2-12x\).',
             sol=r'''<p>Factor común: \(2x(x^2-x-6)\). Raíces de \(x^2-x-6\): \(x=3\), \(x=-2\).</p><p class="sol-ok">\(P(x)=2x(x-3)(x+2)\).</p>'''),
        dict(t='Simplificar', enun=r'Simplifica \(\dfrac{x^2-9}{x^2-6x+9}\).',
             sol=r'''<p>\(\frac{(x-3)(x+3)}{(x-3)^2}=\frac{x+3}{x-3}\).</p><p class="sol-ok">\(\frac{x+3}{x-3}\) (para \(x\neq3\)).</p>'''),
        dict(t='Resto', enun=r'Halla \(k\) para que \(x^3+kx^2-4\) sea divisible entre \(x-2\).',
             sol=r'''<p>\(P(2)=8+4k-4=0\Rightarrow k=-1\).</p><p class="sol-ok">\(k=-1\).</p>'''),
    ],
    test=[
        dict(q=r'El resto de dividir \(x^3-2x+5\) entre \(x+1\) es…', o=[('6', True, r'\(P(-1)=-1+2+5\).'), ('4', False, 'Revisa P(−1).'), ('2', False, 'No.'), ('0', False, 'No es raíz.')]),
        dict(q=r'\(x^2-10x+25\) es…', o=[(r'\((x-5)^2\)', True, 'Cuadrado de una diferencia.'), (r'\((x-5)(x+5)\)', False, 'Eso es x² − 25.'), (r'\((x+5)^2\)', False, 'Signo.'), ('irreducible', False, 'No.')]),
        dict(q='Posibles raíces enteras de x³ − 2x² − 5x + 6:', o=[('±1, ±2, ±3, ±6', True, 'Divisores de 6.'), ('solo 1 y 6', False, 'Faltan.'), ('±1, ±5', False, 'No.'), ('cualquier entero', False, 'Solo divisores de 6.')]),
        dict(q=r'\(\frac{x+4}{x}\) simplificada es…', o=[('no se simplifica', True, 'x no es factor del numerador.'), ('4', False, 'No se tachan sumandos.'), ('1 + 4', False, 'No.'), ('x + 4', False, 'No.')]),
    ],
    trucos=['Prueba primero x = 1 y x = −1 en Ruffini: suman o alternan los coeficientes.', 'Escribe los ceros de los términos que faltan en Ruffini.', 'Antes de simplificar, factoriza todo.'],
    errores=['Olvidar los coeficientes nulos en Ruffini.', 'Tachar sumandos en una fracción.', 'Equivocar el signo: la raíz 3 da el factor (x − 3).'],
    videos=[('wZcL-6H8GvY', 'Factorización de polinomios: regla de Ruffini', 'Matemática Posible')],
    mas=r'''<p>Ruffini fue un matemático italiano de finales del siglo XVIII que también demostró (casi del todo) que las ecuaciones de grado 5 no tienen fórmula general. Con una hoja de cálculo puedes programar la regla de Ruffini en una fila de celdas.</p>''',
)
