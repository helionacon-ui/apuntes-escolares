from svgs import *
import math


def figs():
    # 1. binomial B(10, 0.3)
    n, p_ = 10, 0.3
    pr = [math.comb(n, k) * p_ ** k * (1 - p_) ** (n - k) for k in range(n + 1)]
    P = Plot(400, 280, (-0.8, 10.8), (-0.02, 0.3), 32).axes(list(range(0, 11, 2)), [0.1, 0.2], 'k', 'P(X = k)')
    for k in range(n + 1):
        P.rect(k - 0.35, 0, 0.7, pr[k], C4 if k == 2 else AC, .55 if k == 2 else .35, AC)
    P.label(2, pr[2] + 0.015, '0,2335', C4, 13, bold=True)
    P.label(7.5, 0.25, 'B(10; 0,3)  μ = 3', FG, 14, bold=True)
    f1 = P.render('Diagrama de barras de la binomial de parámetros 10 y 0,3')
    # 2. normal
    phi = lambda z: math.exp(-z * z / 2) / math.sqrt(2 * math.pi)
    P = Plot(400, 280, (-3.4, 3.4), (-0.02, 0.45), 30).axes([-3, -2, -1, 1, 2, 3], [], 'z', '')
    P.shade(phi, lambda z: 0, -3.4, 1.25, AC, .25)
    P.curve(phi, -3.4, 3.4, AC).seg(1.25, 0, 1.25, phi(1.25), C4, 2)
    P.label(1.3, phi(1.25) + 0.03, 'z = 1,25', C4, 13, 'start', True)
    P.label(-0.4, 0.15, 'P(Z ≤ 1,25) = 0,8944', FG, 14, bold=True)
    f2 = P.render('Campana de Gauss tipificada con el área a la izquierda de z igual a 1,25')
    return [('Binomial', f1, 'Cada barra es \\(P(X=k)\\). La más alta está cerca de la media \\(np=3\\).'),
            ('Normal tipificada', f2, 'La probabilidad es un área bajo la campana. La tabla da \\(P(Z\\le z)\\): el área a la izquierda.')]


T = dict(
    n=12, id='binomial-normal', titulo='Distribuciones binomial y normal', bloque='Estadística y probabilidad', saberes=['E3', 'E4'],
    objetivo='Reconocer y usar variables aleatorias discretas y continuas, calcular probabilidades, media y desviación típica con la binomial y la normal, y aproximar una binomial por una normal.',
    flash=[
        'Binomial \\(B(n,p)\\): \\(n\\) pruebas independientes, éxito con prob. \\(p\\). \\(P(X=k)=\\binom nk p^k(1-p)^{n-k}\\).',
        'Binomial: \\(\\mu=np\\), \\(\\sigma=\\sqrt{np(1-p)}\\).',
        'Normal \\(N(\\mu,\\sigma)\\): tipifica \\(Z=\\frac{X-\\mu}{\\sigma}\\) y usa la tabla de \\(N(0,1)\\).',
        '\\(P(Z\\le-a)=1-P(Z\\le a)\\); \\(P(a\\le Z\\le b)=P(Z\\le b)-P(Z\\le a)\\).',
        'Aproximación: si \\(np\\ge5\\) y \\(n(1-p)\\ge5\\), \\(B(n,p)\\approx N(np,\\sqrt{np(1-p)})\\) con corrección ±0,5.',
    ],
    cero=[
        'Una variable aleatoria asigna un número a cada resultado de un experimento: cuántas piezas defectuosas hay en un lote, cuánto mide una persona elegida al azar. Si solo puede tomar valores sueltos (0, 1, 2…) es discreta; si puede tomar cualquier valor de un intervalo, continua.',
        'Hay dos modelos que aparecen una y otra vez. La binomial cuenta éxitos al repetir lo mismo muchas veces: cuántos de 10 pasajeros de un barco a Tabarca se marean, sabiendo la probabilidad de que se maree uno. La normal, la famosa campana, describe medidas que se agrupan alrededor de un valor central: estaturas, errores de medida, notas.',
        'La clave práctica de la normal es tipificar: pasar cualquier normal a la estándar \\(N(0,1)\\), cuya tabla está en el examen. Y cuando una binomial tiene muchas pruebas, se parece tanto a una normal que podemos usarla para calcular más rápido.',
    ],
    fondo=[
        ('Variables aleatorias', r'''<p>Una variable discreta se describe con su función de probabilidad \(P(X=x_i)=p_i\), con \(\sum p_i=1\). Su media y desviación:</p>
<div class="eqd">\[\mu=\sum x_ip_i\qquad\sigma^2=\sum x_i^2p_i-\mu^2\]</div>
<p>Una continua se describe con su función de densidad \(f(x)\ge0\), de área total 1, y \(P(a\le X\le b)=\int_a^bf(x)\,dx\). Por eso, en una continua, \(P(X=a)=0\).</p>'''),
        ('Distribución binomial', r'''<p>Condiciones: \(n\) pruebas iguales e independientes, cada una con dos resultados (éxito con probabilidad \(p\)). \(X\) = número de éxitos.</p>
<div class="eqd">\[P(X=k)=\binom nk p^k(1-p)^{n-k}\qquad\mu=np\qquad\sigma=\sqrt{np(1-p)}\]</div>
<div class="box key"><b>Idea clave</b> Para «al menos uno», usa el contrario: \(P(X\ge1)=1-P(X=0)=1-(1-p)^n\).</div>'''),
        ('Distribución normal y tipificación', r'''<p>\(N(\mu,\sigma)\) tiene forma de campana simétrica alrededor de \(\mu\). Para calcular probabilidades:</p>
<div class="eqd">\[Z=\frac{X-\mu}{\sigma}\sim N(0,1)\qquad P(X\le a)=P\!\left(Z\le\frac{a-\mu}{\sigma}\right)\]</div>
<ol class="pasos"><li>Tipifica los valores.</li><li>Escribe la probabilidad en términos de \(P(Z\le z)\) usando simetría y complementario.</li><li>Busca en la tabla y opera.</li></ol>
<p>Referencias útiles: el 68,3 % de los datos está en \(\mu\pm\sigma\); el 95,4 %, en \(\mu\pm2\sigma\); el 99,7 %, en \(\mu\pm3\sigma\).</p>'''),
        ('Aproximación de la binomial por la normal', r'''<p>Si \(np\ge5\) y \(n(1-p)\ge5\), \(B(n,p)\approx N\big(np,\sqrt{np(1-p)}\big)\). Como pasamos de discreta a continua, se usa la <b>corrección por continuidad</b>: cada valor entero \(k\) ocupa el intervalo \([k-0{,}5,\ k+0{,}5]\).</p>
<div class="eqd">\[P(X\le k)\approx P(X'\le k+0{,}5)\qquad P(X&lt;k)=P(X\le k-1)\approx P(X'\le k-0{,}5)\]</div>
<div class="box trap"><b>Cuidado</b> «Menos de 50» es \(X\le49\), que se aproxima con \(X'\le49{,}5\). Leer bien las desigualdades vale puntos.</div>'''),
    ],
    reel='m2-t12-normal', sim=('binormal', 'Binomial, normal y aproximación', 'Mueve n y p: verás las barras de la binomial y, encima, la campana normal con la misma media y desviación. Elige k para comparar la probabilidad exacta con la aproximada.'),
    ejemplos=[
        dict(t='Binomial', enun=r'Un 30 % de los pasajeros de la barca a la isla de Tabarca se marea. En una barca con 10 pasajeros, calcula \(P(X=2)\), \(P(X\ge1)\), la media y la desviación típica del número de mareados.',
             sol=r'''<p>\(X\sim B(10;\,0{,}3)\). \(P(X=2)=\binom{10}{2}0{,}3^2\,0{,}7^8=45\cdot0{,}09\cdot0{,}0576\approx0{,}2335\).</p>
<p>\(P(X\ge1)=1-0{,}7^{10}\approx1-0{,}0282=0{,}9718\).</p><p class="sol-ok">\(\mu=3\); \(\sigma=\sqrt{2{,}1}\approx1{,}449\).</p>'''),
        dict(t='Normal', enun=r'La estatura de los alumnos de 2.º de Bachillerato de un instituto sigue una \(N(170,\,8)\) en cm. Halla la probabilidad de que un alumno mida más de 180 cm y de que mida entre 160 y 180 cm.',
             sol=r'''<p>\(P(X&gt;180)=P\left(Z&gt;\frac{180-170}{8}\right)=P(Z&gt;1{,}25)=1-0{,}8944=0{,}1056\).</p>
<p>\(P(160&lt;X&lt;180)=P(-1{,}25&lt;Z&lt;1{,}25)=2\cdot0{,}8944-1=0{,}7888\).</p><p class="sol-ok">0,1056 y 0,7888.</p>'''),
        dict(t='Aproximación por la normal', enun=r'Si \(X\sim B(100;\,0{,}4)\), calcula de forma aproximada \(P(X\le45)\).',
             sol=r'''<p>\(np=40\ge5\), \(n(1-p)=60\ge5\): \(X\approx X'\sim N(40,\sqrt{24})\), con \(\sqrt{24}\approx4{,}899\).</p>
<p>\(P(X\le45)\approx P(X'\le45{,}5)=P\left(Z\le\frac{5{,}5}{4{,}899}\right)=P(Z\le1{,}12)\approx0{,}8686\).</p>
<p class="sol-ok">≈ 0,869. (El valor exacto de la binomial es 0,8689: la aproximación es muy buena.)</p>'''),
    ],
    test=[
        dict(q='En \\(B(20;\\,0{,}5)\\), la media y la desviación típica son…', o=[
            ('\\(\\mu=10\\), \\(\\sigma=\\sqrt5\\approx2{,}24\\)', True, '\\(np=10\\) y \\(\\sqrt{np(1-p)}=\\sqrt5\\).'),
            ('\\(\\mu=10\\), \\(\\sigma=5\\)', False, '5 es la varianza, no la desviación típica.'),
            ('\\(\\mu=0{,}5\\), \\(\\sigma=0{,}25\\)', False, 'Eso son \\(p\\) y \\(p(1-p)\\), los de una sola prueba.'),
            ('\\(\\mu=20\\), \\(\\sigma=10\\)', False, 'La media es \\(np\\), no \\(n\\).')]),
        dict(q='\\(P(Z\\le-1)\\) es igual a…', o=[
            ('\\(1-P(Z\\le1)\\)', True, 'Por simetría de la campana.'),
            ('\\(-P(Z\\le1)\\)', False, 'Una probabilidad nunca es negativa.'),
            ('\\(P(Z\\le1)\\)', False, 'Eso sería el área de la izquierda de +1, mucho mayor.'),
            ('0', False, 'Hay área a la izquierda de −1 (unos 0,16).')]),
        dict(q='En una variable continua, \\(P(X=3)\\) vale…', o=[
            ('0', True, 'Un punto no tiene área bajo la densidad.'),
            ('La altura de la densidad en 3', False, 'La altura no es una probabilidad.'),
            ('\\(P(X\\le3)\\)', False, 'Esa es la acumulada, no la de un punto.'),
            ('No se puede saber', False, 'Siempre es 0 en una continua.')]),
        dict(q='Al aproximar \\(P(X<30)\\) de una binomial por la normal se usa…', o=[
            ('\\(P(X\'\\le29{,}5)\\)', True, '\\(X<30\\) es \\(X\\le29\\), y su intervalo acaba en 29,5.'),
            ('\\(P(X\'\\le30{,}5)\\)', False, 'Eso incluiría el 30.'),
            ('\\(P(X\'\\le30)\\)', False, 'Falta la corrección por continuidad.'),
            ('\\(P(X\'\\ge29{,}5)\\)', False, 'Es la cola contraria.')]),
    ],
    trucos=['Escribe siempre «X ~ B(n, p)» o «X ~ N(μ, σ)» al principio: identificar el modelo puntúa.',
            'Antes de buscar en la tabla, dibuja la campana y sombrea lo que te piden.',
            'Comprueba \\(np\\ge5\\) y \\(n(1-p)\\ge5\\) por escrito antes de aproximar.'],
    errores=['Confundir varianza y desviación típica.', 'Olvidar la corrección por continuidad.', 'Buscar en la tabla un \\(z\\) negativo (la tabla solo trae positivos).', 'Usar la binomial con extracciones sin reemplazamiento de una población pequeña.'],
    videos=[('-XxZGvNClkg', 'Distribución binomial: ejercicios resueltos (introducción)', 'Matemóvil'),
            ('sQx1SXxW64A', 'Aproximación de la binomial a la normal: ejercicio resuelto', 'profesor10demates')],
    mas=r'''<p>¿Por qué aparece la campana por todas partes? Por el <b>teorema central del límite</b>: la suma de muchos efectos pequeños e independientes tiende a ser normal, sea cual sea el origen de esos efectos. En la universidad este teorema es la base de los intervalos de confianza y los contrastes de hipótesis, con los que se decide, por ejemplo, si un medicamento funciona o si una máquina está desajustada.</p>''',
)
