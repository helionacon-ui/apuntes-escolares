from svgs import *
from ._fig import tabla


def figs():
    w, b = 440, ''
    for k in range(6):
        x = 30 + k * 68
        h1 = 12 * (1 + 2 * k)
        b += f'<rect x="{x}" y="{150 - h1}" width="24" height="{h1}" fill="{AC}" opacity=".6"/>'
        h2 = 3 * 2 ** k
        b += f'<rect x="{x + 28}" y="{150 - h2}" width="24" height="{h2}" fill="{C4}" opacity=".6"/>'
        b += txt(x + 26, 168, f'n={k + 1}', MU, 11)
    b += txt(30, 20, 'aritmética: 1, 3, 5, 7… (+2)', AC, 12.5, 'start') + txt(30, 38, 'geométrica: 1, 2, 4, 8… (×2)', C4, 12.5, 'start')
    f1 = svg(w, 178, b, 'Progresión aritmética y geométrica')
    rows = [('Aritmética', 'aₙ = a₁ + (n − 1)·d', AC), ('Suma aritmética', 'Sₙ = (a₁ + aₙ)·n / 2', C2), ('Geométrica', 'aₙ = a₁ · rⁿ⁻¹', C4),
            ('Suma geométrica', 'Sₙ = a₁(rⁿ − 1) / (r − 1)', C5), ('Recurrente', 'Fibonacci: aₙ = aₙ₋₁ + aₙ₋₂', MU)]
    f2 = tabla(rows, x2=150, size=13, label='Fórmulas de las progresiones')
    return [('Sumar o multiplicar', f1, 'La aritmética crece de forma lineal; la geométrica (r > 1) acaba dejándola muy atrás.'),
            ('Fórmulas', f2, 'Con el término general se calcula cualquier término sin escribir los anteriores.')]


T = dict(
    n=6, id='progresiones', titulo='Sucesiones y progresiones', bloque='Álgebra', saberes=['D1', 'D4'],
    objetivo='Reconocer regularidades en sucesiones, obtener su término general y trabajar con progresiones aritméticas y geométricas: término general, suma de términos y problemas.',
    flash=[
        'Sucesión: lista ordenada de números a₁, a₂, a₃…; aₙ es el término general.',
        'Aritmética: cada término es el anterior más d (diferencia).',
        'Geométrica: cada término es el anterior por r (razón).',
        r'\(a_n=a_1+(n-1)d\); \(S_n=\frac{(a_1+a_n)\,n}2\).',
        r'\(a_n=a_1r^{n-1}\); \(S_n=\frac{a_1(r^n-1)}{r-1}\).',
    ],
    cero=[
        'Busca qué se hace para pasar de un término al siguiente: ¿se suma o se multiplica siempre lo mismo?',
        'Escribe los primeros términos en una tabla con n = 1, 2, 3…',
        'Comprueba la fórmula con un término que ya conozcas.',
    ],
    fondo=[
        ('Sucesiones', r'''<p>Una sucesión puede darse por su <b>término general</b> (\(a_n=n^2+1\): 2, 5, 10, 17…) o de forma <b>recurrente</b>, a partir de los anteriores (Fibonacci: 1, 1, 2, 3, 5, 8…). Ejemplos de regularidades: números cuadrados, triangulares (1, 3, 6, 10…), impares.</p>'''),
        ('Progresiones aritméticas', r'''<p>Diferencia constante \(d\). Ejemplo: las filas de un graderío con 20, 23, 26… asientos: \(a_n=20+3(n-1)\); la fila 15 tiene \(20+42=62\). Total de 15 filas: \(S_{15}=\frac{(20+62)\cdot15}2=615\) asientos. La fórmula de la suma sale de emparejar el primero con el último, el segundo con el penúltimo…</p>'''),
        ('Progresiones geométricas', r'''<p>Razón constante \(r\). Un vídeo que cada persona reenvía a 3: 1, 3, 9, 27… \(a_n=3^{n-1}\); en el paso 10 ya son \(3^9=19\,683\). Si \(0<r<1\), los términos disminuyen: un balón que rebota al 60 % de la altura anterior. Interés compuesto, crecimiento de bacterias y desintegración radiactiva siguen progresiones geométricas.</p>
<div class="box trap"><b>Cuidado</b> El exponente es n − 1, no n: el primer término no está multiplicado por r.</div>'''),
    ],
    reel='m3-t6-progresiones', sim=('progresion', 'Progresiones', 'Elige aritmética o geométrica, el primer término y la diferencia o razón: verás los términos, su gráfica y la suma.'),
    ejemplos=[
        dict(t='Término general', enun='Halla el término general de 7, 11, 15, 19… y el término 50.',
             sol=r'''<p>Aritmética con \(d=4\): \(a_n=7+4(n-1)=4n+3\).</p><p class="sol-ok">\(a_n=4n+3\); \(a_{50}=203\).</p>'''),
        dict(t='Suma', enun='Un corredor de Murcia prepara una carrera: el primer día corre 2 km y cada día 0,5 km más. ¿Cuántos km lleva tras 20 días?',
             sol=r'''<p>\(a_{20}=2+19\cdot0,5=11,5\). \(S_{20}=\frac{(2+11,5)\cdot20}2\).</p><p class="sol-ok">135 km.</p>'''),
        dict(t='Geométrica', enun='Un cultivo tiene 500 bacterias y se duplica cada hora. ¿Cuántas habrá al cabo de 6 horas?',
             sol=r'''<p>\(a_1=500\) (hora 0), \(r=2\): tras 6 horas, \(500\cdot2^6\).</p><p class="sol-ok">32 000 bacterias.</p>'''),
    ],
    test=[
        dict(q='En 3, 6, 12, 24… el siguiente término es…', o=[
            ('48', True, 'Geométrica de razón 2.'),
            ('27', False, 'No se suma 3.'),
            ('36', False, 'No se suma 12.'),
            ('30', False, 'No.')]),
        dict(q='Diferencia de 10, 7, 4, 1…', o=[
            ('−3', True, 'Cada término es 3 menos.'),
            ('3', False, 'Decrece: d es negativa.'),
            (r'\(\frac{7}{10}\)', False, 'No es geométrica.'),
            ('−4', False, 'No.')]),
        dict(q=r'Si \(a_1=5\) y \(d=2\), \(a_{10}\) es…', o=[
            ('23', True, r'\(5+9\cdot2\).'),
            ('25', False, 'Se suman 9 diferencias, no 10.'),
            ('20', False, 'No.'),
            ('15', False, 'No.')]),
        dict(q='1 + 2 + 3 + … + 100 =', o=[
            ('5050', True, r'\(\frac{(1+100)\cdot100}{2}\).'),
            ('10 100', False, 'Falta dividir entre 2.'),
            ('5000', False, 'Revisa: 101 · 50.'),
            ('4950', False, 'Esa es la suma hasta 99.')]),
    ],
    trucos=['Resta términos consecutivos: si la diferencia es fija, es aritmética.', 'Divide términos consecutivos: si el cociente es fijo, es geométrica.', 'Comprueba la fórmula con n = 1.'],
    errores=['Usar n en vez de n − 1 en el término general.', 'Aplicar la suma aritmética a una geométrica.', 'Olvidar el signo de una diferencia negativa.'],
    videos=[('X6VnD8VGa2A', 'Sucesiones y progresiones aritméticas (3.º ESO)', 'Omega Formación')],
    mas=r'''<p>Cuenta la leyenda que el inventor del ajedrez pidió un grano de trigo por la primera casilla, dos por la segunda, cuatro por la tercera… Calcula con la suma geométrica cuántos granos son en total en las 64 casillas y exprésalo en notación científica.</p>''',
)
