from svgs import *
from ._fig import tabla


def figs():
    P = Plot(420, 260, (-3, 5), (-5, 6), pad=30)
    P.axes(xt=[-2, -1, 1, 2, 3, 4], yt=[-4, -2, 2, 4])
    P.curve(lambda x: x * x - 2 * x - 3, a=-2.4, b=4.4, c=AC)
    P.seg(-3, 0, -1, 0, C6, 6); P.seg(3, 0, 5, 0, C6, 6)
    P.dot(-1, 0, C4, 5); P.dot(3, 0, C4, 5)
    P.label(-2.2, 1.0, '+', C6, 18, bold=True); P.label(1, -1.2, '−', C4, 18, bold=True); P.label(4.2, 1.0, '+', C6, 18, bold=True)
    P.label(1, 4.6, 'x² − 2x − 3 > 0', AC, 13, bold=True)
    f1 = P.render('Inecuación de segundo grado: solución fuera de las raíces')
    rows = [('Sumar o restar', 'el sentido se mantiene', C6), ('Multiplicar por positivo', 'se mantiene', C3),
            ('Multiplicar por negativo', '¡el sentido se invierte!', C4), ('Solución', 'un intervalo o unión de intervalos', AC)]
    f2 = tabla(rows, x2=200, size=12.5, label='Reglas de las inecuaciones')
    return [('Por signos', f1, 'Se buscan las raíces y se estudia el signo en cada trozo de la recta.'),
            ('Reglas', f2, 'Como las ecuaciones, salvo al multiplicar o dividir por un negativo.')]


T = dict(
    n=6, id='inecuaciones', titulo='Inecuaciones', bloque='Álgebra', saberes=['D2'],
    objetivo='Resolver inecuaciones de primer y segundo grado con una incógnita y sistemas de inecuaciones lineales, expresar la solución con intervalos e interpretarla.',
    flash=[
        'Al multiplicar o dividir por un número negativo, el sentido de la desigualdad cambia.',
        'Primer grado: se despeja como una ecuación y se da un intervalo.',
        'Segundo grado: raíces → tramos → signo en cada tramo.',
        r'\(<\) o \(>\): extremos abiertos; \(\le\) o \(\ge\): extremos cerrados.',
        'Sistema de inecuaciones: la solución es la intersección.',
    ],
    cero=[
        'Una inecuación compara con <, >, ≤ o ≥ en vez de =.',
        'Su solución no es un número, sino muchos: un intervalo.',
        'Por ejemplo, x + 2 > 5 se cumple para todos los x mayores que 3.',
    ],
    fondo=[
        ('Primer grado', r'''<p>Se opera igual que en una ecuación: \(3x-4\le 2x+1\Rightarrow x\le5\), solución \((-\infty,5]\). Si al final queda \(-2x>6\), al dividir entre −2 hay que <b>girar</b> el signo: \(x<-3\). Para comprobar, toma un número del intervalo y sustituye.</p>'''),
        ('Segundo grado', r'''<p>Para \(x^2-2x-3>0\): las raíces son −1 y 3. Dividen la recta en tres tramos. Probando un valor en cada uno (−2, 0, 4) se obtienen signos +, −, +. Como buscamos \(>0\): \((-\infty,-1)\cup(3,+\infty)\). Atajo: si \(a>0\), la parábola es positiva fuera de las raíces y negativa entre ellas.</p>'''),
        ('Sistemas de inecuaciones', r'''<p>Se resuelve cada una y se toma la parte común. \(\begin{cases}2x-1>3\\x+4\le 10\end{cases}\Rightarrow\begin{cases}x>2\\x\le6\end{cases}\Rightarrow(2,6]\). Si no hay parte común, el sistema no tiene solución.</p>
<div class="box trap"><b>Cuidado</b> Si la parábola no corta el eje, la solución es todo ℝ o ninguna.</div>'''),
    ],
    reel='m4-t6-inecuaciones', sim=('inecuacion', 'Inecuación de segundo grado', 'Mueve los coeficientes y elige el signo: verás en verde los tramos que son solución.'),
    ejemplos=[
        dict(t='Primer grado', enun=r'Resuelve \(5-2x\ge x-7\).',
             sol=r'''<p>\(-3x\ge-12\). Dividiendo entre −3 se invierte: \(x\le4\).</p><p class="sol-ok">\((-\infty,4]\).</p>'''),
        dict(t='Segundo grado', enun=r'Resuelve \(x^2-9\le0\).',
             sol=r'''<p>Raíces ±3; la parábola abre hacia arriba y es negativa entre ellas.</p><p class="sol-ok">\([-3,3]\).</p>'''),
        dict(t='Problema', enun=r'Una academia de Murcia cobra 40 € de matrícula y 25 € al mes; otra, 10 € de matrícula y 31 € al mes. ¿Desde cuántos meses es más barata la primera?',
             sol=r'''<p>\(40+25m<10+31m\Rightarrow 30<6m\Rightarrow m>5\).</p><p class="sol-ok">A partir del sexto mes.</p>'''),
    ],
    test=[
        dict(q=r'La solución de \(-4x<12\) es…', o=[
            (r'\(x>-3\)', True, 'Se divide entre −4 y se invierte el signo.'),
            (r'\(x<-3\)', False, 'Falta invertir el signo.'),
            (r'\(x>3\)', False, 'Revisa el signo de 12 : (−4).'),
            (r'\(x<3\)', False, 'No.')]),
        dict(q=r'La solución de \(x^2-4>0\) es…', o=[
            (r'\((-\infty,-2)\cup(2,+\infty)\)', True, 'Positiva fuera de las raíces.'),
            (r'\((-2,2)\)', False, 'Ahí es negativa.'),
            (r'\(x>2\)', False, 'Falta el otro tramo.'),
            (r'\([-2,2]\)', False, 'No.')]),
        dict(q=r'\(x^2+1<0\) tiene por solución…', o=[
            ('ninguna', True, r'\(x^2+1\) siempre es positivo.'),
            ('todo ℝ', False, 'Sería con > 0.'),
            (r'\((-1,1)\)', False, 'No.'),
            ('x = 0', False, 'En 0 vale 1.')]),
        dict(q=r'La intersección de \(x>1\) y \(x<4\) es…', o=[
            (r'\((1,4)\)', True, 'Parte común.'),
            (r'\([1,4]\)', False, 'Los extremos no entran.'),
            ('ℝ', False, 'No.'),
            ('vacía', False, 'Sí hay parte común.')]),
    ],
    trucos=['Dibuja la parábola a mano alzada: el signo se ve.', 'Comprueba con un número de cada tramo.', 'Evita dividir por negativos pasando términos al otro lado.'],
    errores=['No invertir el sentido al dividir entre un negativo.', 'Cerrar el intervalo con < o >.', 'Dar solo un tramo cuando son dos.'],
    videos=[('_kstAUrbwkU', 'Inecuaciones de 2.º grado: casos especiales', 'Javier Valdés Gómez')],
    mas=r'''<p>Las inecuaciones con dos incógnitas definen regiones del plano. En 1.º de Bachillerato de CC. SS. verás cómo se usan para buscar el máximo beneficio (programación lineal).</p>''',
)
