from svgs import *
from ._fig import tabla


def figs():
    w, b = 440, ''
    a, c = 120, 70
    x0, y0 = 40, 20
    b += f'<rect x="{x0}" y="{y0}" width="{a}" height="{a}" fill="{AC}" opacity=".3" stroke="{FG}"/>' + txt(x0 + a / 2, y0 + a / 2 + 5, 'a²', FG, 15, bold=True)
    b += f'<rect x="{x0+a}" y="{y0}" width="{c}" height="{a}" fill="{C2}" opacity=".3" stroke="{FG}"/>' + txt(x0 + a + c / 2, y0 + a / 2 + 5, 'ab', FG, 14, bold=True)
    b += f'<rect x="{x0}" y="{y0+a}" width="{a}" height="{c}" fill="{C2}" opacity=".3" stroke="{FG}"/>' + txt(x0 + a / 2, y0 + a + c / 2 + 5, 'ab', FG, 14, bold=True)
    b += f'<rect x="{x0+a}" y="{y0+a}" width="{c}" height="{c}" fill="{C5}" opacity=".3" stroke="{FG}"/>' + txt(x0 + a + c / 2, y0 + a + c / 2 + 5, 'b²', FG, 14, bold=True)
    b += txt(x0 + a / 2, y0 - 5, 'a', MU, 12) + txt(x0 + a + c / 2, y0 - 5, 'b', MU, 12)
    b += txt(330, 90, '(a + b)² =', FG, 15, bold=True) + txt(330, 115, 'a² + 2ab + b²', AC, 15, bold=True) + txt(330, 150, 'no es a² + b²:', MU, 12) + txt(330, 168, 'faltan los dos rectángulos', MU, 12)
    f1 = svg(w, 220, b, 'Cuadrado de una suma')
    rows = [('Monomio', '−5x²y: coeficiente −5, parte literal x²y, grado 3', AC), ('Semejantes', '3x² y −7x²: misma parte literal; se suman', C2), ('Polinomio', 'suma de monomios: 2x³ − x + 4 (grado 3)', C3),
            ('Valor numérico', 'sustituir: P(2) = 16 − 2 + 4 = 18', C4), ('Sacar factor común', '6x² + 9x = 3x(2x + 3)', C5), ('Suma por diferencia', '(a + b)(a − b) = a² − b²', C6)]
    f2 = tabla(rows, x2=140, size=12.5, label='Vocabulario del álgebra')
    return [('Identidades notables con áreas', f1, 'El área del cuadrado grande se puede calcular de dos formas: así se demuestra la identidad.'),
            ('Monomios y polinomios', f2, 'Solo se pueden sumar los monomios semejantes.')]


T = dict(
    n=5, id='algebra', titulo='Lenguaje algebraico y polinomios', bloque='Álgebra', saberes=['D1', 'D4'],
    objetivo='Traducir enunciados al lenguaje algebraico, operar con monomios y polinomios, calcular valores numéricos, sacar factor común y aplicar las identidades notables.',
    flash=[
        'Expresión algebraica: números y letras unidos por operaciones.',
        'Monomio: coeficiente · parte literal; grado = suma de exponentes.',
        'Solo se suman y restan monomios semejantes.',
        r'\((a+b)^2=a^2+2ab+b^2\), \((a-b)^2=a^2-2ab+b^2\), \((a+b)(a-b)=a^2-b^2\).',
        'Factor común: lo que se repite en todos los términos.',
    ],
    cero=[
        'Una letra representa un número que no conocemos o que puede cambiar.',
        '«El doble de un número más tres» se escribe 2x + 3.',
        'El álgebra es la aritmética con letras.',
    ],
    fondo=[
        ('Traducir al álgebra', r'''<p>Ejemplos: el triple de un número, \(3x\); un número par, \(2n\); dos números consecutivos, \(x\) y \(x+1\); la mitad de un número menos cinco, \(\frac x2-5\); el precio de \(k\) kilos de pimientos a 1,80 €/kg, \(1,8k\). El <b>valor numérico</b> se obtiene sustituyendo la letra por un número: si \(P(x)=x^2-3x+1\), entonces \(P(-2)=4+6+1=11\).</p>'''),
        ('Operaciones con polinomios', r'''<p><b>Sumar</b>: se agrupan los semejantes: \((3x^2-x+2)+(x^2+4x-5)=4x^2+3x-3\). <b>Multiplicar</b> un monomio por un polinomio: propiedad distributiva, \(2x(x^2-3)=2x^3-6x\). Dos polinomios: cada término por cada término, \((x+2)(x-5)=x^2-5x+2x-10=x^2-3x-10\). <b>Sacar factor común</b> es el proceso inverso: \(4x^3-8x^2=4x^2(x-2)\).</p>'''),
        ('Identidades notables', r'''<p>Son productos que conviene memorizar: \((x+3)^2=x^2+6x+9\); \((2x-1)^2=4x^2-4x+1\); \((x+5)(x-5)=x^2-25\). Sirven también al revés para factorizar: \(x^2-49=(x+7)(x-7)\).</p>
<div class="box trap"><b>Cuidado</b> \((a+b)^2\neq a^2+b^2\): falta el doble producto \(2ab\).</div>'''),
    ],
    reel='m2-t5-algebra', sim=('polinomio', 'Valor numérico', 'Elige los coeficientes de un polinomio de grado 2 y el valor de x: verás la sustitución paso a paso y la tabla de valores.'),
    ejemplos=[
        dict(t='Traducir', enun='Escribe la expresión: «la suma de tres números consecutivos».',
             sol=r'<p>\(x+(x+1)+(x+2)\).</p><p class="sol-ok">\(3x+3\), que siempre es múltiplo de 3.</p>'),
        dict(t='Operar', enun=r'Calcula \((x+4)(2x-1)-x(x+3)\).',
             sol=r'<p>\(2x^2-x+8x-4-x^2-3x\).</p><p class="sol-ok">\(x^2+4x-4\).</p>'),
        dict(t='Identidad', enun=r'Desarrolla \((3x-2)^2\) y factoriza \(9x^2-16\).',
             sol=r'<p>Cuadrado de una diferencia y suma por diferencia.</p><p class="sol-ok">\(9x^2-12x+4\); \((3x+4)(3x-4)\).</p>'),
    ],
    test=[
        dict(q=r'El grado de \(-4x^3y^2\) es…', o=[
            ('5', True, '3 + 2.'),
            ('3', False, 'Suma también el de y.'),
            ('−4', False, 'Es el coeficiente.'),
            ('6', False, 'No.')]),
        dict(q=r'\(3x^2+5x^2=\)', o=[
            (r'\(8x^2\)', True, 'Se suman los coeficientes.'),
            (r'\(8x^4\)', False, 'Los exponentes no se suman al sumar.'),
            (r'\(15x^2\)', False, 'No se multiplica.'),
            (r'\(8x\)', False, 'No.')]),
        dict(q=r'\((x+5)^2=\)', o=[
            (r'\(x^2+10x+25\)', True, 'Con el doble producto.'),
            (r'\(x^2+25\)', False, 'Falta 10x.'),
            (r'\(x^2+5x+25\)', False, 'El doble producto es 10x.'),
            (r'\(2x+10\)', False, 'No.')]),
        dict(q=r'Si \(P(x)=2x^2-x\), \(P(3)=\)', o=[
            ('15', True, '18 − 3.'),
            ('33', False, 'Revisa el cuadrado.'),
            ('9', False, 'No.'),
            ('21', False, 'No.')]),
    ],
    trucos=['Semejantes = misma letra con el mismo exponente.', 'Cuadrado de un binomio: primero², doble del primero por el segundo, segundo².', 'Comprueba con un número: x = 1.'],
    errores=[r'Escribir \((a+b)^2=a^2+b^2\).', 'Sumar monomios no semejantes.', 'Olvidar el signo al multiplicar por un negativo.'],
    videos=[('QxB8Vse0_dY', 'Lenguaje algebraico y expresiones algebraicas (1.º y 2.º ESO)', 'matesencasa')],
    mas=r'''<p>Piensa un número, súmale 3, multiplícalo por 2, réstale 4, divídelo entre 2 y réstale el número pensado. Siempre sale 1. Demuéstralo con álgebra e inventa tu propio truco de magia.</p>''',
)
