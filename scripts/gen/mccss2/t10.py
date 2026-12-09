from svgs import *
import math


def figs():
    ph = lambda z: math.exp(-z * z / 2) / math.sqrt(2 * math.pi)
    P = Plot(400, 260, (-3.4, 3.4), (-0.02, 0.45), 30).axes([-1.96, 0, 1.96], [], 'z', '')
    P.shade(ph, lambda z: 0, -1.96, 1.96, AC, .25).curve(ph, -3.4, 3.4)
    P.label(0, 0.15, '95 %', FG, 18, bold=True).label(-2.6, 0.06, '2,5 %', C4, 13, bold=True).label(2.6, 0.06, '2,5 %', C4, 13, bold=True)
    f1 = P.render('El 95 por ciento central de la normal estándar queda entre menos 1,96 y 1,96')
    b = ''
    import random
    random.seed(2)
    for i in range(14):
        c = 100 + random.gauss(0, 2.5)
        y = 20 + i * 14
        miss = abs(c - 100) > 4.9
        col = C4 if miss else AC
        x1, x2 = 205 + (c - 4.9 - 100) * 14, 205 + (c + 4.9 - 100) * 14
        b += line(x1, y, x2, y, col, 3) + f'<circle cx="{205 + (c - 100) * 14:.1f}" cy="{y}" r="3.5" fill="{col}"/>'
    b += line(205, 10, 205, 222, C6, 2, '5 4') + txt(205, 240, 'μ real', C6, 14, bold=True)
    f2 = svg(410, 250, b, 'Varios intervalos de confianza de distintas muestras; casi todos contienen la media real')
    return [('El 95 % central', f1, 'Con una confianza del 95 %, el valor crítico es \\(z_{\\alpha/2}=1{,}96\\).'),
            ('Qué significa «95 % de confianza»', f2, 'Si repitiéramos el muestreo muchas veces, unos 95 de cada 100 intervalos contendrían la media real (en naranja, los que fallan).')]


T = dict(
    n=10, id='intervalos-confianza', titulo='Intervalos de confianza', bloque='Inferencia estadística', saberes=['E5', 'E6', 'F1'],
    objetivo='Construir e interpretar intervalos de confianza para la media (con σ conocida) y para la proporción, y calcular el tamaño de muestra necesario para un error dado.',
    flash=[
        'Media: \\(\\bar x\\pm z_{\\alpha/2}\\frac{\\sigma}{\\sqrt n}\\). Proporción: \\(\\hat p\\pm z_{\\alpha/2}\\sqrt{\\frac{\\hat p(1-\\hat p)}{n}}\\).',
        'Valores críticos: 90 % → 1,645; 95 % → 1,96; 99 % → 2,575.',
        'Error máximo \\(E=z_{\\alpha/2}\\frac{\\sigma}{\\sqrt n}\\); tamaño \\(n\\ge\\left(\\frac{z_{\\alpha/2}\\sigma}{E}\\right)^2\\) (redondea hacia arriba).',
        'Más confianza → intervalo más ancho; más muestra → más estrecho.',
        'El centro del intervalo es \\(\\bar x\\) y la mitad de su amplitud es el error.',
    ],
    cero=[
        'Con una muestra no podemos conocer la media exacta de la población, pero sí dar un intervalo en el que probablemente esté. «El gasto medio está entre 95,1 y 104,9 € con un 95 % de confianza» es un intervalo de confianza.',
        'La confianza dice lo fiable que es el método: si lo repitiéramos con muchas muestras, el 95 % de los intervalos acertaría. A cambio de más confianza, el intervalo se ensancha; a cambio de una muestra mayor, se estrecha.',
        'Las encuestas de los periódicos dan un «margen de error de ±3 puntos»: es exactamente la mitad de la amplitud de un intervalo de confianza para una proporción.',
    ],
    fondo=[
        ('Valor crítico', r'''<p>Para una confianza \(1-\alpha\), \(z_{\alpha/2}\) deja un área \(1-\alpha\) en el centro, es decir, \(P(Z\le z_{\alpha/2})=1-\frac\alpha2\).</p>
<p>95 %: \(1-\alpha/2=0{,}975\Rightarrow z=1{,}96\). 99 %: \(0{,}995\Rightarrow z\approx2{,}575\). 98 %: \(0{,}99\Rightarrow z\approx2{,}33\). 90 %: \(0{,}95\Rightarrow z=1{,}645\).</p>'''),
        ('Intervalo para la media', r'''<div class="eqd">\[\left(\bar x-z_{\alpha/2}\frac{\sigma}{\sqrt n},\ \bar x+z_{\alpha/2}\frac{\sigma}{\sqrt n}\right)\]</div><p>Requiere población normal o \(n\ge30\), y \(\sigma\) conocida (si no, con \(n\) grande se usa la desviación de la muestra).</p>'''),
        ('Intervalo para la proporción', r'''<div class="eqd">\[\left(\hat p-z_{\alpha/2}\sqrt{\frac{\hat p(1-\hat p)}{n}},\ \hat p+z_{\alpha/2}\sqrt{\frac{\hat p(1-\hat p)}{n}}\right)\]</div>'''),
        ('Error y tamaño de la muestra', r'''<div class="eqd">\[E=z_{\alpha/2}\frac{\sigma}{\sqrt n}\ \Rightarrow\ n\ge\left(\frac{z_{\alpha/2}\,\sigma}{E}\right)^2\qquad E=z_{\alpha/2}\sqrt{\frac{p(1-p)}{n}}\ \Rightarrow\ n\ge\frac{z_{\alpha/2}^2\,p(1-p)}{E^2}\]</div>
<p>Si en la proporción no se conoce \(p\), se toma \(p=0{,}5\) (el caso más desfavorable).</p>
<div class="box key"><b>Idea clave</b> El tamaño se redondea <b>siempre hacia arriba</b>: 106,09 → 107.</div>
<div class="box trap"><b>Cuidado</b> Si te dan el intervalo \((a,b)\): \(\bar x=\frac{a+b}2\) y \(E=\frac{b-a}2\).</div>'''),
    ],
    reel='mc-t10-intervalo', sim=('intervalo', 'Construye tu intervalo de confianza', 'Cambia la media muestral, σ, n y la confianza: verás cómo se ensancha o se estrecha el intervalo y el tamaño necesario para un error dado.'),
    ejemplos=[
        dict(t='Intervalo para la media', enun=r'El gasto en una app de comida a domicilio sigue una normal con \(\sigma=15\) €. Una muestra de 36 usuarios da \(\bar x=100\) €. Halla el intervalo de confianza del 95 % para la media.',
             sol=r'''<p>\(E=1{,}96\cdot\frac{15}{\sqrt{36}}=1{,}96\cdot2{,}5=4{,}9\).</p><p class="sol-ok">\((95{,}1;\ 104{,}9)\) €.</p>'''),
        dict(t='Intervalo para la proporción', enun=r'En una encuesta a 400 jóvenes de Murcia, 120 dicen que usan el transporte público a diario. Halla el intervalo de confianza del 95 % para la proporción.',
             sol=r'''<p>\(\hat p=0{,}3\). \(E=1{,}96\sqrt{\frac{0{,}3\cdot0{,}7}{400}}=1{,}96\cdot0{,}02291\approx0{,}0449\).</p><p class="sol-ok">\((0{,}2551;\ 0{,}3449)\): entre el 25,5 % y el 34,5 %.</p>'''),
        dict(t='Tamaño de la muestra', enun=r'Con \(\sigma=8\), ¿qué tamaño de muestra hace falta para que el error sea menor que 2 con un 99 % de confianza?',
             sol=r'''<p>\(n\ge\left(\frac{2{,}575\cdot8}{2}\right)^2=10{,}3^2=106{,}09\).</p><p class="sol-ok">Al menos 107 personas.</p>'''),
    ],
    test=[
        dict(q='Si pasamos del 95 % al 99 % de confianza con la misma muestra, el intervalo…', o=[
            ('Se ensancha', True, 'z crece de 1,96 a 2,575.'),
            ('Se estrecha', False, 'Más seguridad exige más margen.'),
            ('No cambia', False, 'Cambia el valor crítico.'),
            ('Se desplaza', False, 'El centro sigue siendo \\(\\bar x\\).')]),
        dict(q='El intervalo es (48, 56). La media muestral y el error son…', o=[
            ('52 y 4', True, 'Centro y mitad de la amplitud.'),
            ('48 y 8', False, '8 es la amplitud entera.'),
            ('56 y 4', False, '56 es el extremo superior.'),
            ('52 y 8', False, 'El error es la mitad de la amplitud.')]),
        dict(q='Con n ≥ 48,2 el tamaño mínimo es…', o=[
            ('49', True, 'Siempre hacia arriba.'),
            ('48', False, 'Con 48 el error superaría el pedido.'),
            ('50', False, 'Vale, pero no es el mínimo.'),
            ('48,2', False, 'No hay personas decimales.')]),
        dict(q='«95 % de confianza» significa que…', o=[
            ('El método acierta en el 95 % de las muestras posibles', True, 'Es una propiedad del procedimiento.'),
            ('La media está en el intervalo con probabilidad 0,95 una vez calculado', False, 'Una vez calculado, la media está dentro o no.'),
            ('El 95 % de los datos está en el intervalo', False, 'El intervalo es para la media, no para los datos.'),
            ('El error es del 5 %', False, 'El error se da en las unidades de la variable.')]),
    ],
    trucos=['Escribe primero el valor crítico con su confianza: «95 % → 1,96».', 'Comprueba que \\(\\bar x\\) está en el centro de tu intervalo.', 'Los problemas de inferencia se repiten mucho: si fallas uno, rehazlo al día siguiente sin mirar. La constancia da puntos seguros.'],
    errores=['Usar 1,645 para el 95 % bilateral.', 'Olvidar la raíz de n.', 'Redondear el tamaño hacia abajo.'],
    videos=[('UJHNN6IApt4', 'Intervalos de confianza para la media: ejercicios clásicos de examen', 'profesor10demates'),
            ('eddSwD8cRRw', 'Intervalo de confianza para la proporción: ejercicios resueltos', 'profesor10demates')],
    mas=r'''<p>Jerzy Neyman introdujo los intervalos de confianza en 1937. En la universidad los completarás con los <b>contrastes de hipótesis</b>, con los que se decide, por ejemplo, si una campaña ha cambiado de verdad la opinión de la gente o si un nuevo método de estudio mejora las notas.</p>''',
)
