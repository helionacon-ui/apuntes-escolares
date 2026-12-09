from svgs import *
from ._fig import tabla
import math


def figs():
    P = Plot(430, 290, (146, 194), (0, 0.055), pad=40)
    P.axes(xt=[154, 162, 170, 178, 186], yt=[], xl='cm', yl='')
    f = lambda x: math.exp(-(x - 170) ** 2 / 128) / (8 * math.sqrt(2 * math.pi))
    P.shade(f, lambda x: 0, 146, 180, C6, .3)
    P.curve(f, 146, 194, c=AC)
    P.seg(170, 0, 170, f(170), MU, 1.5, '5 4'); P.seg(180, 0, 180, f(180), C4, 2)
    P.label(170, 0.0525, 'μ = 170', MU, 12.5); P.label(181, 0.012, '180', C4, 12.5, 'start')
    P.label(147, 0.04, 'P(X < 180) ≈ 0,894', C6, 13, 'start')
    f1 = P.render('Normal de media 170 y desviación 8: área a la izquierda de 180')
    rows = [('Binomial B(n, p)', 'P(X = k) = C(n,k)·pᵏ·(1 − p)ⁿ⁻ᵏ', AC), ('Media y σ binomial', 'μ = np ; σ = √(np(1 − p))', C2), ('Normal N(μ, σ)', 'tipificar: Z = (X − μ)/σ', C3),
            ('Tabla N(0, 1)', 'da P(Z ≤ z)', C4), ('Simetría', 'P(Z ≤ −z) = 1 − P(Z ≤ z)', C5), ('Regla 68-95-99,7', 'μ ± σ, μ ± 2σ, μ ± 3σ', C6)]
    f2 = tabla(rows, x2=160, size=13, label='Binomial y normal')
    return [('La campana de Gauss', f1, 'La probabilidad es un área bajo la curva; se calcula tipificando y usando la tabla.'),
            ('Binomial y normal', f2, 'Binomial para contar éxitos; normal para medidas continuas.')]


T = dict(
    n=12, id='distribuciones', titulo='Distribuciones binomial y normal', bloque='Probabilidad', saberes=['D4'],
    objetivo='Reconocer y usar la distribución binomial para contar éxitos y la normal para variables continuas, tipificando y usando la tabla N(0, 1), e interpretar los resultados en contextos reales.',
    flash=[
        r'Binomial: \(n\) pruebas independientes, éxito con probabilidad \(p\): \(P(X=k)=\binom nk p^k(1-p)^{n-k}\).',
        r'Media \(np\), desviación \(\sqrt{np(1-p)}\).',
        r'Normal \(N(\mu,\sigma)\): tipificar \(Z=\frac{X-\mu}{\sigma}\) y usar la tabla.',
        r'\(P(Z\ge z)=1-P(Z\le z)\); \(P(Z\le-z)=1-P(Z\le z)\).',
        'Aproximadamente el 68 %, 95 % y 99,7 % de los datos están a 1, 2 y 3 desviaciones de la media.',
    ],
    cero=[
        'Muchos fenómenos se repiten igual muchas veces: lanzar una moneda, atender a clientes. Contar éxitos lleva a la binomial.',
        'Las medidas como la estatura forman una campana: la mayoría cerca de la media y pocos en los extremos.',
        'La probabilidad en una variable continua es un área bajo la curva.',
    ],
    fondo=[
        ('Variables aleatorias', r'''<p>Una variable aleatoria asigna un número a cada resultado de un experimento. Es <b>discreta</b> si toma valores aislados (número de caras) y <b>continua</b> si toma cualquier valor de un intervalo (tiempo de espera). Una discreta se describe con su tabla de probabilidades, su media \(\mu=\sum x_ip_i\) y su desviación típica.</p>'''),
        ('Distribución binomial', r'''<p>Si un experimento con dos resultados (éxito con probabilidad \(p\)) se repite \(n\) veces de forma independiente, el número de éxitos sigue una \(B(n,p)\). Ejemplo: si el 20 % de los clientes de una tienda compra un producto, de 10 clientes, \(P(X=3)=\binom{10}3\,0{,}2^3\,0{,}8^7\approx0{,}201\) y \(P(X\ge1)=1-0{,}8^{10}\approx0{,}893\). La media es \(np=2\) clientes.</p>'''),
        ('Distribución normal', r'''<p>La \(N(\mu,\sigma)\) tiene forma de campana simétrica centrada en \(\mu\). Para calcular probabilidades se <b>tipifica</b>: \(Z=\frac{X-\mu}{\sigma}\) sigue una \(N(0,1)\), cuya tabla da \(P(Z\le z)\). Si la estatura de los chicos de 1.º de Bachillerato sigue \(N(170,8)\): \(P(X<180)=P(Z<1{,}25)=0{,}8944\); \(P(160<X<180)=0{,}8944-(1-0{,}8944)=0{,}7888\).</p>'''),
        ('Aproximación de la binomial', r'''<p>Si \(n\) es grande y \(np\ge5\), \(n(1-p)\ge5\), la binomial se parece a una normal de media \(np\) y desviación \(\sqrt{np(1-p)}\). Al pasar de discreta a continua se usa la corrección de medio punto: \(P(X\le20)\approx P(X'\le20{,}5)\). Muchas encuestas electorales se basan en esta aproximación.</p>
<div class="box trap"><b>Cuidado</b> La tabla da áreas a la izquierda. Para «mayor que», resta de 1; para valores negativos, usa la simetría.</div>'''),
    ],
    reel='c1-t12-normal', sim=('binormal', 'Binomial, normal y aproximación', 'Mueve n y p: verás las barras de la binomial y, encima, la campana normal que la aproxima.'),
    ejemplos=[
        dict(t='Binomial', enun='El 20 % de los clientes compra un producto. De 10 clientes, ¿probabilidad de que compren exactamente 3? ¿Y al menos uno?',
             sol=r'''<p>\(X\sim B(10;\,0{,}2)\). \(P(X=3)=120\cdot0{,}008\cdot0{,}2097\approx0{,}201\).</p><p>\(P(X\ge1)=1-0{,}8^{10}\approx1-0{,}107=0{,}893\).</p><p class="sol-ok">0,201 y 0,893.</p>'''),
        dict(t='Normal', enun='La estatura sigue N(170, 8). ¿Qué porcentaje mide entre 160 y 180 cm?',
             sol=r'''<p>\(z_1=\frac{160-170}8=-1{,}25\), \(z_2=1{,}25\). \(P=0{,}8944-(1-0{,}8944)=0{,}7888\).</p><p class="sol-ok">Alrededor del 78,9 %.</p>'''),
        dict(t='Percentil', enun='En N(170, 8), ¿qué estatura deja por debajo al 95 % de los chicos?',
             sol=r'''<p>En la tabla, \(P(Z\le1{,}645)\approx0{,}95\). \(x=170+1{,}645\cdot8\approx183{,}2\).</p><p class="sol-ok">Unos 183 cm.</p>'''),
    ],
    test=[
        dict(q='Lanzar una moneda 8 veces y contar caras sigue…', o=[('B(8; 0,5)', True, 'n = 8, p = 0,5.'), ('N(8; 0,5)', False, 'Es discreta.'), ('B(0,5; 8)', False, 'Orden de parámetros.'), ('N(4, 2)', False, 'No.')]),
        dict(q='La media de B(50; 0,1) es…', o=[('5', True, 'np.'), ('0,1', False, 'Es p.'), ('50', False, 'Es n.'), ('4,5', False, 'Es np(1 − p).')]),
        dict(q=r'\(P(Z\ge1)\) si \(P(Z\le1)=0{,}8413\):', o=[('0,1587', True, '1 − 0,8413.'), ('0,8413', False, 'Es el otro lado.'), ('0,3413', False, 'Es entre 0 y 1.'), ('0,5', False, 'No.')]),
        dict(q='Aproximadamente qué porcentaje de una normal está en μ ± 2σ:', o=[('95 %', True, 'Regla 68-95-99,7.'), ('68 %', False, 'Es μ ± σ.'), ('99,7 %', False, 'Es μ ± 3σ.'), ('50 %', False, 'No.')]),
    ],
    trucos=['Identifica n y p antes de usar la binomial.', 'Dibuja la campana y sombrea el área antes de usar la tabla.', '«Al menos uno»: usa el contrario.'],
    errores=['Olvidar tipificar.', 'Leer en la tabla el área de la derecha.', 'Usar la normal con n pequeño.'],
    videos=[('ZF4RY89Wkmk', 'Distribución normal: cómo tipificar para pasar a una N(0, 1)', 'Olga Murillo Fernández')],
    mas=r'''<p>Galton construyó un tablero de clavos por el que caen bolitas que forman una campana de Gauss: cada bola hace un recorrido binomial. Busca simulaciones del tablero de Galton (por ejemplo en PhET, «Probabilidad de Plinko»).</p>''',
)
