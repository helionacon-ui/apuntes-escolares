from svgs import *
from ._fig import tabla


def figs():
    b = ''
    cols = [70, 130, 190, 250, 310]
    cells = [['', '1', '−2', '−5', '6'], ['3', '', '3', '3', '−6'], ['', '1', '1', '−2', '0']]
    for i, fila in enumerate(cells):
        for j, v in enumerate(fila):
            col = C4 if (i == 2 and j == 4) else (C2 if j == 0 else FG)
            b += txt(cols[j], 40 + i * 40, v, col, 17, 'middle', i == 2)
    b += line(100, 15, 100, 105, MU, 1.5) + line(40, 85, 340, 85, MU, 1.5)
    b += txt(190, 140, 'x³ − 2x² − 5x + 6 = (x − 3)(x² + x − 2)', AC, 14, 'middle', True)
    b += txt(190, 162, 'resto 0 → x = 3 es raíz', C4, 13)
    f1 = svg(380, 175, b, 'Regla de Ruffini dividiendo entre x − 3')
    rows = [('Cuadrado suma', '(a + b)² = a² + 2ab + b²', AC), ('Cuadrado resta', '(a − b)² = a² − 2ab + b²', C2),
            ('Suma por diferencia', '(a + b)(a − b) = a² − b²', C3), ('Factor común', 'ax + ay = a(x + y)', C6)]
    f2 = tabla(rows, x2=170, size=13, label='Identidades notables')
    return [('Regla de Ruffini', f1, 'Se baja el primer coeficiente, se multiplica por la raíz probada y se suma a la columna siguiente.'),
            ('Identidades notables', f2, 'Reconocerlas ahorra cálculos al desarrollar y, sobre todo, al factorizar.')]


T = dict(
    n=3, id='polinomios', titulo='Polinomios y fracciones algebraicas', bloque='Álgebra', saberes=['D1', 'D4'],
    objetivo='Operar con polinomios, dividir con la regla de Ruffini, usar el teorema del resto, factorizar y simplificar fracciones algebraicas sencillas.',
    flash=[
        'Grado: el mayor exponente. Raíz: valor que anula el polinomio.',
        r'Teorema del resto: el resto de dividir \(P(x)\) entre \(x-a\) es \(P(a)\).',
        r'Si \(P(a)=0\), entonces \(x-a\) es factor de \(P(x)\).',
        'Las raíces enteras se buscan entre los divisores del término independiente.',
        'Fracción algebraica: se simplifica factorizando numerador y denominador.',
    ],
    cero=[
        'Un polinomio es una suma de términos como 3x² − 5x + 2.',
        'Factorizar es escribirlo como producto, como un número: 12 = 2·2·3.',
        'Las raíces son los valores de x que hacen que el polinomio valga 0.',
    ],
    fondo=[
        ('Operaciones', r'''<p>Para <b>sumar</b> se juntan términos semejantes; para <b>multiplicar</b>, cada término por cada término: \((2x-1)(x+3)=2x^2+6x-x-3=2x^2+5x-3\). Las identidades notables son productos frecuentes: \((x-4)^2=x^2-8x+16\), \((x+5)(x-5)=x^2-25\).</p>'''),
        ('Ruffini y teorema del resto', r'''<p>Para dividir entre \(x-a\) se usa la regla de Ruffini con los coeficientes (¡sin olvidar ceros de los términos que falten!). El <b>teorema del resto</b> dice que el resto es \(P(a)\): para saber si \(x=2\) es raíz de \(x^3-8\), basta calcular \(2^3-8=0\). Las raíces enteras de un polinomio con coeficientes enteros son divisores del término independiente: para \(x^3-2x^2-5x+6\) se prueban \(\pm1,\pm2,\pm3,\pm6\).</p>'''),
        ('Factorizar', r'''<p>Pasos: 1) sacar factor común; 2) buscar identidades notables; 3) si es de segundo grado, resolver la ecuación; 4) si es de grado mayor, Ruffini con los divisores. Ejemplo: \(x^3-2x^2-5x+6=(x-1)(x-3)(x+2)\). Una vez factorizado, las raíces se leen directamente: 1, 3 y −2.</p>'''),
        ('Fracciones algebraicas', r'''<p>Son cocientes de polinomios. Se <b>simplifican</b> factorizando y tachando factores comunes (¡nunca sumandos!): \(\frac{x^2-9}{x^2+3x}=\frac{(x-3)(x+3)}{x(x+3)}=\frac{x-3}{x}\). Para sumarlas se busca un denominador común, como con fracciones numéricas.</p>
<div class="box trap"><b>Cuidado</b> En \(\frac{x+3}{x}\) no se puede tachar la x: no es un factor del numerador.</div>'''),
    ],
    reel='m4-t3-polinomios', sim=('ruffini', 'Regla de Ruffini', 'Cambia los coeficientes y el valor de a: el simulador divide paso a paso y te dice si a es raíz.'),
    ejemplos=[
        dict(t='Teorema del resto', enun=r'Halla \(k\) para que \(x^3+kx-6\) sea divisible entre \(x-2\).',
             sol=r'''<p>Divisible significa resto 0: \(P(2)=8+2k-6=0\Rightarrow 2k=-2\).</p><p class="sol-ok">\(k=-1\).</p>'''),
        dict(t='Factorizar', enun=r'Factoriza \(2x^3-8x\).',
             sol=r'''<p>Factor común \(2x\): \(2x(x^2-4)\). Suma por diferencia: \(x^2-4=(x-2)(x+2)\).</p><p class="sol-ok">\(2x(x-2)(x+2)\).</p>'''),
        dict(t='Simplificar', enun=r'Simplifica \(\dfrac{x^2-6x+9}{x^2-9}\).',
             sol=r'''<p>Numerador \((x-3)^2\); denominador \((x-3)(x+3)\).</p><p class="sol-ok">\(\frac{x-3}{x+3}\) (para \(x\ne3\)).</p>'''),
    ],
    test=[
        dict(q=r'El resto de dividir \(x^4-3x+1\) entre \(x+1\) es…', o=[
            ('5', True, r'\(P(-1)=1+3+1\).'),
            ('−1', False, 'Sustituye x = −1, no x = 1.'),
            ('0', False, 'Calcula P(−1).'),
            ('3', False, 'Revisa los signos.')]),
        dict(q=r'\((x-3)^2\) es…', o=[
            (r'\(x^2-6x+9\)', True, 'Cuadrado de una resta.'),
            (r'\(x^2-9\)', False, 'Falta el doble producto.'),
            (r'\(x^2+9\)', False, 'No.'),
            (r'\(x^2-3x+9\)', False, 'El doble producto es 6x.')]),
        dict(q=r'Posibles raíces enteras de \(x^3+x^2-4x-4\):', o=[
            (r'\(\pm1,\pm2,\pm4\)', True, 'Divisores de −4.'),
            (r'\(\pm1,\pm4\)', False, 'Falta el 2.'),
            ('solo 4', False, 'Hay más divisores.'),
            (r'\(\pm1\)', False, 'Faltan divisores.')]),
        dict(q=r'\(\frac{x^2+x}{x}\) simplificada es…', o=[
            (r'\(x+1\)', True, r'\(\frac{x(x+1)}{x}\).'),
            (r'\(x^2\)', False, 'No se tacha un sumando.'),
            (r'\(x+x\)', False, 'No.'),
            ('2x', False, 'No.')]),
    ],
    trucos=['Antes de Ruffini, saca factor común.', 'Comprueba la factorización multiplicando de nuevo.', 'Ordena el polinomio y pon ceros en los huecos.'],
    errores=['Olvidar los coeficientes nulos en Ruffini.', 'Tachar sumandos en una fracción algebraica.', r'Escribir \((a+b)^2=a^2+b^2\).'],
    videos=[('m0xjdJbVvUk', 'Cómo hacer la regla de Ruffini (4.º ESO)', 'El Profe de Mates'), ('Fgq6vHn41ec', 'Método de Ruffini al completo', 'Las Matemáticas a tu alcance')],
    mas=r'''<p>Una hoja de cálculo puede hacer Ruffini: pon los coeficientes en una fila, la raíz en una celda y construye las fórmulas «multiplica y suma». Pruébalo con \(x^4-5x^2+4\).</p>''',
)
