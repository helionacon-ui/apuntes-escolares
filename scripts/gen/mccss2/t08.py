from svgs import *
import math


def figs():
    n, p_ = 8, .25
    pr = [math.comb(n, k) * p_ ** k * (1 - p_) ** (n - k) for k in range(n + 1)]
    P = Plot(400, 270, (-0.8, 8.8), (-0.02, 0.36), 32).axes(list(range(0, 9, 2)), [0.1, 0.2, 0.3], 'k', 'P(X = k)')
    for k in range(n + 1):
        P.rect(k - 0.35, 0, 0.7, pr[k], C4 if k == 2 else AC, .55 if k == 2 else .35, AC)
    P.label(2, pr[2] + 0.02, '0,3115', C4, 13, bold=True).label(6.5, 0.3, 'B(8; 0,25)', FG, 14, bold=True)
    f1 = P.render('Diagrama de barras de una binomial de parámetros 8 y 0,25')
    phi = lambda x: math.exp(-((x - 120) / 30) ** 2 / 2) / (30 * math.sqrt(2 * math.pi))
    P = Plot(400, 270, (20, 220), (-0.001, 0.016), 30).axes([60, 90, 120, 150, 180], [], 'gasto (€)', '')
    P.shade(phi, lambda x: 0, 100, 150, AC, .3).curve(phi, 20, 220)
    P.label(125, 0.0055, '0,5899', FG, 15, bold=True)
    f2 = P.render('Normal de media 120 y desviación 30 con el área entre 100 y 150 sombreada')
    return [('Binomial', f1, 'Cada barra es la probabilidad de exactamente \\(k\\) éxitos.'),
            ('Normal', f2, 'La probabilidad es el área bajo la campana. Para calcularla se tipifica.')]


T = dict(
    n=8, id='binomial-normal', titulo='Distribuciones binomial y normal', bloque='Estadística y probabilidad', saberes=['E2', 'B4'],
    objetivo='Reconocer situaciones que siguen una binomial o una normal, calcular probabilidades con ellas, usar la tabla de la normal tipificada y resolver el problema inverso (hallar el valor que deja una probabilidad dada).',
    flash=[
        'Binomial \\(B(n,p)\\): \\(P(X=k)=\\binom nk p^k(1-p)^{n-k}\\); \\(\\mu=np\\), \\(\\sigma=\\sqrt{np(1-p)}\\).',
        '«Al menos uno»: \\(1-P(X=0)\\).',
        'Normal \\(N(\\mu,\\sigma)\\): tipifica \\(Z=\\frac{X-\\mu}{\\sigma}\\) y busca en la tabla \\(P(Z\\le z)\\).',
        '\\(P(Z\\ge a)=1-P(Z\\le a)\\); \\(P(Z\\le-a)=1-P(Z\\le a)\\).',
        'Problema inverso: busca dentro de la tabla la probabilidad y despeja \\(x=\\mu+z\\sigma\\).',
    ],
    cero=[
        'Hay situaciones que se repiten tanto que tienen nombre propio. Si lanzas 8 veces un dardo con una probabilidad de acierto del 25 %, el número de aciertos sigue una distribución binomial.',
        'Otras magnitudes, como el gasto mensual en ocio de los jóvenes o las notas de un examen numeroso, se agrupan alrededor de un valor medio con forma de campana: la distribución normal.',
        'Para la normal hay una única tabla, la de la normal estándar \\(N(0,1)\\). Cualquier otra normal se «traduce» a ella tipificando: restar la media y dividir entre la desviación típica.',
    ],
    fondo=[
        ('Distribución binomial', r'''<p>Se repite \(n\) veces una prueba con dos resultados, de forma independiente y con la misma probabilidad de éxito \(p\). \(X\) = n.º de éxitos.</p>
<div class="eqd">\[P(X=k)=\binom nk p^k(1-p)^{n-k}\qquad \mu=np\qquad\sigma=\sqrt{np(1-p)}\]</div>'''),
        ('Distribución normal y tipificación', r'''<div class="eqd">\[Z=\frac{X-\mu}{\sigma}\sim N(0,1)\qquad P(a\le X\le b)=P\left(\frac{a-\mu}\sigma\le Z\le\frac{b-\mu}\sigma\right)\]</div>
<p>La tabla da \(P(Z\le z)\) para \(z\ge0\). Usa la simetría para los negativos y el complementario para «mayor que». En una continua, \(P(X=a)=0\), así que \(\le\) y \(&lt;\) dan lo mismo.</p>'''),
        ('Problema inverso', r'''<p>Si te piden el valor \(k\) tal que \(P(X\le k)=0{,}95\): busca 0,95 <b>dentro</b> de la tabla (\(z\approx1{,}645\)) y despeja \(k=\mu+z\sigma\).</p>
<div class="box key"><b>Idea clave</b> Valores de \(z\) que conviene saber: 1,645 (95 % a un lado), 1,96 (95 % en el centro), 2,575 (99 % en el centro).</div>'''),
        ('Aproximación de la binomial por la normal', r'''<p>Si \(np\ge5\) y \(n(1-p)\ge5\): \(B(n,p)\approx N(np,\sqrt{np(1-p)})\), con corrección por continuidad \(\pm0{,}5\).</p>'''),
    ],
    reel='mc-t8-normal', sim=('binormal', 'Binomial, normal y aproximación', 'Mueve n y p para ver las barras de la binomial y la campana normal con la misma media y desviación.'),
    ejemplos=[
        dict(t='Binomial', enun=r'Un jugador acierta el 25 % de sus tiros a canasta desde lejos. Lanza 8 tiros. Calcula \(P(X=2)\), \(P(X\ge1)\) y el número medio de aciertos.',
             sol=r'''<p>\(X\sim B(8;\,0{,}25)\). \(P(X=2)=\binom82\,0{,}25^2\,0{,}75^6=28\cdot0{,}0625\cdot0{,}17798\approx0{,}3115\).</p>
<p>\(P(X\ge1)=1-0{,}75^8\approx1-0{,}1001=0{,}8999\). \(\mu=8\cdot0{,}25=2\).</p><p class="sol-ok">0,3115 · 0,8999 · 2 aciertos de media.</p>'''),
        dict(t='Gasto en ocio', enun=r'El gasto mensual en ocio de los jóvenes de la Región sigue una \(N(120,\,30)\) en euros. Calcula \(P(X&lt;90)\) y \(P(100&lt;X&lt;150)\).',
             sol=r'''<p>\(P(X&lt;90)=P(Z&lt;-1)=1-0{,}8413=0{,}1587\).</p>
<p>\(P(100&lt;X&lt;150)=P(-0{,}67&lt;Z&lt;1)=0{,}8413-(1-0{,}7486)=0{,}5899\).</p><p class="sol-ok">0,1587 y 0,5899.</p>'''),
        dict(t='Problema inverso', enun=r'Con la misma normal, ¿qué gasto solo supera el 5 % de los jóvenes?',
             sol=r'''<p>\(P(X\le k)=0{,}95\Rightarrow z=1{,}645\). \(k=120+1{,}645\cdot30=169{,}35\).</p><p class="sol-ok">Unos 169,35 € al mes.</p>'''),
    ],
    test=[
        dict(q='\\(P(Z>1{,}2)\\) con la tabla \\(P(Z\\le1{,}2)=0{,}8849\\) es…', o=[
            ('0,1151', True, '1 − 0,8849.'),
            ('0,8849', False, 'Esa es la cola izquierda.'),
            ('−0,8849', False, 'Una probabilidad no es negativa.'),
            ('0,3849', False, 'Es \\(P(0\\le Z\\le1{,}2)\\).')]),
        dict(q='¿Cuál NO es binomial?', o=[
            ('Sacar 5 cartas de una baraja sin devolverlas y contar oros', True, 'Sin reemplazamiento la probabilidad cambia en cada extracción.'),
            ('Lanzar 10 veces un dado y contar los seises', False, 'Sí es binomial: B(10, 1/6).'),
            ('Preguntar a 20 personas al azar de una ciudad grande si leen prensa', False, 'Con población grande es aproximadamente binomial.'),
            ('Contar caras en 6 lanzamientos de una moneda', False, 'Es B(6, 0,5).')]),
        dict(q='En \\(N(50,\\,4)\\), \\(x=58\\) se tipifica como…', o=[
            ('\\(z=2\\)', True, '(58 − 50)/4.'),
            ('\\(z=8\\)', False, 'Falta dividir entre σ.'),
            ('\\(z=0{,}5\\)', False, 'Es 4/8, al revés.'),
            ('\\(z=14{,}5\\)', False, 'Es 58/4.')]),
        dict(q='El valor de z que deja un 95 % en el centro es…', o=[
            ('1,96', True, 'Deja 2,5 % en cada cola.'),
            ('1,645', False, 'Ese deja un 95 % a su izquierda.'),
            ('2,575', False, 'Es para el 99 %.'),
            ('0,95', False, 'Es la probabilidad, no el valor de z.')]),
    ],
    trucos=['Dibuja siempre la campana y sombrea lo que te piden.', 'Escribe el modelo: «X ~ B(8; 0,25)» o «X ~ N(120, 30)».', 'En la tabla, si la probabilidad exacta no aparece, toma la más cercana o interpola.'],
    errores=['Confundir varianza y desviación típica.', 'Olvidar restar de 1 en «mayor que».', 'Buscar z negativos en la tabla (solo trae positivos).'],
    videos=[('-XxZGvNClkg', 'Distribución binomial: ejercicios resueltos', 'Matemóvil'),
            ('sQx1SXxW64A', 'Aproximación de la binomial a la normal: ejercicio resuelto', 'profesor10demates')],
    mas=r'''<p>Adolphe Quetelet, un astrónomo belga del siglo XIX, descubrió que medidas sociales como la estatura de los soldados seguían la campana de Gauss, y fundó la estadística social. Hoy los institutos de estadística (como el CREM en la Región de Murcia) usan estos modelos en sus encuestas.</p>''',
)
