from svgs import *
from ._fig import tabla


def figs():
    w, b = 440, ''
    x0, x1, y = 30, 410, 50
    b += line(x0, y, x1, y, FG, 1.5)
    for k in range(-8, 9):
        x = 220 + k * 22
        b += line(x, y - 5, x, y + 5, FG, 1.2) + txt(x, y + 20, str(k).replace('-', '−'), MU if k else FG, 11)
    b += f'<path d="M220 {y-12} q {-33} {-30} {-66} 0" fill="none" stroke="{C4}" stroke-width="2"/>' + txt(187, y - 34, '−3', C4, 12, bold=True)
    b += f'<path d="M154 {y-12} q {55} {-44} {110} 0" fill="none" stroke="{C6}" stroke-width="2"/>' + txt(209, y - 44, '+5', C6, 12, bold=True)
    b += txt(220, 104, '0 − 3 + 5 = +2: sumar es avanzar; restar, retroceder', FG, 13)
    b += txt(220, 126, 'Valor absoluto: distancia al 0 · |−6| = 6', MU, 12)
    f1 = svg(w, 140, b, 'Enteros en la recta')
    rows = [('Divisible entre 2', 'acaba en 0, 2, 4, 6, 8', AC), ('Entre 3', 'la suma de sus cifras es múltiplo de 3', C2), ('Entre 5', 'acaba en 0 o 5', C3),
            ('Primo', 'solo divisible entre 1 y él mismo: 2, 3, 5, 7, 11…', C4), ('m.c.m.(12, 18)', '2²·3² = 36: factores comunes y no comunes al mayor exponente', C5),
            ('m.c.d.(12, 18)', '2·3 = 6: solo factores comunes al menor exponente', C6)]
    f2 = tabla(rows, x2=130, size=12.5, label='Divisibilidad')
    return [('La recta de los enteros', f1, 'En la recta, los números aumentan hacia la derecha: −5 < −2.'),
            ('Criterios y factorización', f2, 'Factorizar en primos es la llave del m.c.m. y del m.c.d.')]


T = dict(
    n=1, id='enteros', titulo='Números enteros y divisibilidad', bloque='Números', saberes=['A1', 'F1'],
    objetivo='Operar con números enteros respetando la regla de los signos y la jerarquía, aplicar los criterios de divisibilidad, descomponer en factores primos y calcular el m.c.m. y el m.c.d. para resolver problemas.',
    flash=[
        r'Regla de los signos: \((+)(+)=+\), \((-)(-)=+\), \((+)(-)=-\).',
        'Jerarquía: paréntesis, potencias, multiplicaciones y divisiones, sumas y restas.',
        'Criterios: entre 2 (par), entre 3 (suma de cifras), entre 5 (0 o 5), entre 10 (0).',
        'm.c.m.: factores comunes y no comunes al mayor exponente.',
        'm.c.d.: solo factores comunes al menor exponente.',
    ],
    cero=[
        'Los negativos aparecen en temperaturas bajo cero, deudas o plantas de un garaje.',
        'Un número primo solo se puede dividir de forma exacta entre 1 y entre él mismo.',
        '¿Cuándo vuelven a coincidir dos autobuses? Eso es un m.c.m.',
    ],
    fondo=[
        ('Números enteros', r'''<p>Los enteros \(\mathbb Z\) son los naturales, sus opuestos y el cero: \(\dots,-2,-1,0,1,2,\dots\). Para <b>sumar</b> dos de igual signo, se suman y se deja el signo; de distinto signo, se restan y se pone el signo del de mayor valor absoluto. <b>Restar</b> es sumar el opuesto: \(4-(-3)=4+3=7\). Al <b>multiplicar o dividir</b> se aplica la regla de los signos. Ejemplo con jerarquía: \(-2\cdot(3-5)^2+8:(-4)=-2\cdot4-2=-10\).</p>'''),
        ('Divisibilidad', r'''<p>\(a\) es <b>múltiplo</b> de \(b\) si \(a=b\cdot k\); entonces \(b\) es <b>divisor</b> de \(a\). Un número es <b>primo</b> si solo tiene dos divisores (el 1 no es primo) y <b>compuesto</b> si tiene más. Todo número compuesto se descompone de forma única en factores primos: \(360=2^3\cdot3^2\cdot5\). Para hacerlo, divide entre 2, 3, 5, 7… mientras se pueda.</p>'''),
        ('m.c.m. y m.c.d.', r'''<p>Con \(12=2^2\cdot3\) y \(18=2\cdot3^2\): \(\text{m.c.m.}=2^2\cdot3^2=36\) y \(\text{m.c.d.}=2\cdot3=6\). Se cumple \(\text{m.c.m.}\cdot\text{m.c.d.}=12\cdot18\). Usa el <b>m.c.m.</b> cuando algo se <b>repite y coincide</b> (autobuses, faros, turnos) y el <b>m.c.d.</b> cuando hay que <b>repartir en partes iguales lo más grandes posible</b> (cortar cintas, hacer lotes).</p>
<div class="box trap"><b>Cuidado</b> \(-3^2=-9\), pero \((-3)^2=9\): el paréntesis cambia el resultado.</div>'''),
    ],
    reel='m1-t1-enteros', sim=('mcd', 'm.c.m. y m.c.d.', 'Elige dos números: verás su descomposición en factores primos, el m.c.m. y el m.c.d.'),
    ejemplos=[
        dict(t='Jerarquía', enun=r'Calcula \(5-3\cdot(-2)+(-12):4\).',
             sol=r'<p>\(5-3\cdot(-2)+(-12):4=5+6-3\).</p><p class="sol-ok">\(=8\).</p>'),
        dict(t='m.c.m.', enun='En la parada de la Alameda de Cartagena, la línea 1 pasa cada 12 minutos y la línea 3 cada 18. Si coinciden a las 9:00, ¿cuándo vuelven a coincidir?',
             sol=r'<p>Se repiten y coinciden: m.c.m.(12, 18) = 36.</p><p class="sol-ok">A las 9:36.</p>'),
        dict(t='m.c.d.', enun='Tenemos 48 naranjas y 60 limones de la huerta y queremos hacer lotes iguales, con el mayor número posible de piezas de una sola fruta por lote y sin que sobre nada. ¿Cuántas piezas lleva cada lote?',
             sol=r'<p>\(48=2^4\cdot3\), \(60=2^2\cdot3\cdot5\); m.c.d. = \(2^2\cdot3=12\).</p><p class="sol-ok">Lotes de 12 piezas: 4 de naranjas y 5 de limones.</p>'),
    ],
    test=[
        dict(q=r'\((-4)\cdot(-5)\) es…', o=[
            ('20', True, 'Menos por menos, más.'),
            ('−20', False, 'Revisa la regla de los signos.'),
            ('−9', False, 'Eso sería una suma.'),
            ('9', False, 'No.')]),
        dict(q='¿Cuál es primo?', o=[
            ('29', True, 'Solo divisible entre 1 y 29.'),
            ('27', False, '27 = 3³.'),
            ('51', False, '51 = 3·17.'),
            ('1', False, 'El 1 no es primo.')]),
        dict(q='m.c.d.(24, 36) =', o=[
            ('12', True, '2²·3.'),
            ('72', False, 'Es el m.c.m.'),
            ('6', False, 'Es divisor común, pero no el mayor.'),
            ('4', False, 'No.')]),
        dict(q='El número 4 734 es divisible entre…', o=[
            ('2 y 3', True, 'Es par y 4+7+3+4 = 18.'),
            ('solo 2', False, 'Suma las cifras.'),
            ('5', False, 'No acaba en 0 ni 5.'),
            ('10', False, 'No acaba en 0.')]),
    ],
    trucos=['Restar un negativo = sumar.', 'Coinciden → m.c.m.; repartir → m.c.d.', 'm.c.m. · m.c.d. = a · b (para dos números).'],
    errores=[r'Confundir \(-3^2\) con \((-3)^2\).', 'Decir que el 1 es primo.', 'Tomar los factores al exponente equivocado.'],
    videos=[('nXXkaZpCz20', 'Multiplicaciones y divisiones con números enteros (1.º ESO)', 'La Noguera Matemática')],
    mas=r'''<p>Investiga la criba de Eratóstenes y úsala para encontrar todos los primos menores que 100. ¿Cuántos hay? ¿Hay alguna pareja de primos que se diferencie en 2 (primos gemelos)?</p>''',
)
