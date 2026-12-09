from svgs import *


def figs():
    # 1. distancia punto-plano
    g = Iso(380, 300, 140, 200, 40)
    g.poly([(0, -0.6, 0.8), (0, 3.4, 0.8), (2.8, 3.4, 0.8), (2.8, -0.6, 0.8)], AC, .14, AC)
    g.dot((1.2, 1.4, 3.2), C4, 'P').dot((1.2, 1.4, 0.8), C6, 'M (proyección)', 8, 18)
    g.seg((1.2, 1.4, 3.2), (1.2, 1.4, 0.8), C4, 2.4, '6 5').vec((2.2, 2.9, 0.8), (2.2, 2.9, 2.2), C3, 'n')
    g.label((1.2, 1.5, 2.1), 'd(P, π)', C4, 15)
    g.label((0, 3.3, 0.9), 'π', AC, 20)
    f1 = g.render('La distancia de un punto a un plano se mide por la perpendicular, en la dirección del vector normal')
    # 2. perpendicular común
    b = arrow_defs()
    b += line(20, 150, 360, 60, AC, 3) + txt(352, 50, 'r', AC, 17, bold=True)
    b += line(40, 40, 360, 200, C4, 3, '7 5') + txt(352, 222, 's', C4, 17, bold=True)
    b += line(170, 110, 192, 136, C6, 3)
    b += f'<circle cx="170" cy="110" r="5" fill="{C6}"/><circle cx="192" cy="136" r="5" fill="{C6}"/>'
    b += txt(240, 150, 'perpendicular común', C6, 14, bold=True)
    b += txt(190, 246, 'd(r, s) = |[u, v, PQ]| / |u × v|', FG, 16, bold=True)
    f2 = svg(390, 260, b, 'Dos rectas que se cruzan y su perpendicular común, cuya longitud es la distancia entre ellas')
    return [('Distancia de un punto a un plano', f1, 'El camino más corto va en la dirección del normal. El pie de esa perpendicular es la proyección ortogonal.'),
            ('Distancia entre rectas que se cruzan', f2, 'Es la longitud de la perpendicular común: volumen del paralelepípedo dividido entre el área de la base.')]


T = dict(
    n=6, id='metrica', titulo='Ángulos, distancias, proyecciones y simétricos', bloque='Geometría', saberes=['B1', 'C2', 'C5', 'C6', 'F2'],
    objetivo='Calcular ángulos y distancias entre puntos, rectas y planos, hallar proyecciones ortogonales, puntos simétricos y la perpendicular común a dos rectas que se cruzan.',
    flash=[
        'Ángulo entre rectas: \\(\\cos\\alpha=\\frac{|u\\cdot v|}{|u||v|}\\). Recta–plano: \\(\\sin\\alpha=\\frac{|u\\cdot n|}{|u||n|}\\). Planos: con los normales.',
        '\\(d(P,\\pi)=\\dfrac{|Ap_1+Bp_2+Cp_3+D|}{\\sqrt{A^2+B^2+C^2}}\\).',
        '\\(d(P,r)=\\dfrac{|\\overrightarrow{QP}\\times u|}{|u|}\\) con \\(Q\\in r\\).',
        'Rectas que se cruzan: \\(d=\\dfrac{|[u,v,\\overrightarrow{PQ}]|}{|u\\times v|}\\).',
        'Proyección: recta perpendicular por \\(P\\) ∩ plano. Simétrico: \\(P\'=2M-P\\), con \\(M\\) la proyección.',
    ],
    cero=[
        'Medir en el espacio tiene una regla de oro: la distancia de un objeto a otro es la del camino más corto, y ese camino siempre es perpendicular. Si quieres saber a qué altura vuela un helicóptero sobre la ladera de Calblanque, no mides en diagonal, mides en la dirección perpendicular a la ladera.',
        'Por eso los vectores normales y el producto escalar son tan útiles aquí. Las fórmulas de este tema son atajos de esa idea, pero conviene saber también el método «de construcción»: trazar la perpendicular, cortar y medir. Con él se hacen las proyecciones y los simétricos, que la PAU pide a menudo.',
        'Los ángulos funcionan igual: se calculan con los vectores que mandan en cada caso (directores para rectas, normales para planos) y siempre se da el ángulo agudo.',
    ],
    fondo=[
        ('Ángulos', r'''<div class="eqd">\[\widehat{r,s}:\ \cos\alpha=\frac{|u\cdot v|}{|u||v|}\qquad\widehat{r,\pi}:\ \sin\alpha=\frac{|u\cdot n|}{|u||n|}\qquad\widehat{\pi_1,\pi_2}:\ \cos\alpha=\frac{|n_1\cdot n_2|}{|n_1||n_2|}\]</div>
<p>El valor absoluto hace que el ángulo esté entre 0° y 90°. Entre recta y plano se usa el <b>seno</b> porque el ángulo con el normal es el complementario.</p>'''),
        ('Distancias desde un punto', r'''<div class="eqd">\[d(P,\pi)=\frac{|Ap_1+Bp_2+Cp_3+D|}{\sqrt{A^2+B^2+C^2}}\qquad d(P,r)=\frac{|\overrightarrow{QP}\times u|}{|u|}\]</div>
<p>La segunda sale de «área del paralelogramo entre la base»: el paralelogramo de lados \(\overrightarrow{QP}\) y \(u\) tiene altura \(d(P,r)\).</p>
<p>Distancias entre objetos paralelos se reducen a la de un punto: \(d(r,\pi)=d(P,\pi)\) con \(P\in r\) si \(r\parallel\pi\); \(d(\pi_1,\pi_2)=\frac{|D_1-D_2|}{|n|}\) si tienen la misma normal.</p>'''),
        ('Proyecciones y simétricos', r'''<ol class="pasos"><li><b>Proyección de \(P\) sobre \(\pi\)</b>: recta \(P+\lambda n\), sustitúyela en \(\pi\), despeja \(\lambda\) y obtén el punto \(M\).</li>
<li><b>Proyección de \(P\) sobre \(r\)</b>: plano perpendicular a \(r\) por \(P\) (normal = \(u\)), y córtalo con \(r\).</li>
<li><b>Simétrico</b> de \(P\) respecto a \(\pi\) o \(r\): \(M\) es el punto medio de \(P\) y \(P'\), luego \(P'=2M-P\).</li></ol>
<div class="box key"><b>Idea clave</b> Con \(M=P+\lambda_0 n\), el simétrico es \(P'=P+2\lambda_0 n\) y la distancia \(|\lambda_0|\,|n|\): tres resultados con una sola cuenta.</div>'''),
        ('Perpendicular común a dos rectas que se cruzan', r'''<p>Su director es \(w=u\times v\). Un método: escribe un punto genérico de cada recta, \(X=P+\lambda u\) e \(Y=Q+\mu v\), e impón \(\overrightarrow{XY}\cdot u=0\) y \(\overrightarrow{XY}\cdot v=0\). Resolviendo el sistema en \(\lambda,\mu\) obtienes los pies \(X\), \(Y\); la perpendicular es la recta \(XY\) y la distancia es \(|\overrightarrow{XY}|\).</p>
<div class="eqd">\[d(r,s)=\frac{|[u,v,\overrightarrow{PQ}]|}{|u\times v|}\]</div>
<div class="box trap"><b>Cuidado</b> Esa fórmula solo vale si las rectas se cruzan (o se cortan, y entonces da 0). Si son paralelas, \(u\times v=0\): usa \(d(P,s)\).</div>'''),
    ],
    reel='m2-t6-proyeccion', sim=('distancia', 'Punto, plano, proyección y simétrico', 'Mueve el punto P o cambia el plano: verás la recta perpendicular, el pie M, el simétrico P′ y la distancia calculada de dos formas.'),
    ejemplos=[
        dict(t='Proyección, simétrico y distancia', enun=r'Dados \(P(2,-1,3)\) y \(\pi\equiv2x-2y+z=3\), halla la distancia de \(P\) a \(\pi\), su proyección y su simétrico.',
             sol=r'''<p>Distancia: \(\dfrac{|4+2+3-3|}{\sqrt{4+4+1}}=\dfrac{6}{3}=2\).</p>
<p>Recta perpendicular: \((2+2\lambda,\,-1-2\lambda,\,3+\lambda)\). En \(\pi\): \(2(2+2\lambda)-2(-1-2\lambda)+(3+\lambda)=3\Rightarrow 9+9\lambda=3\Rightarrow\lambda=-\frac23\).</p>
<p>\(M=\left(\frac23,\frac13,\frac73\right)\). Simétrico: \(P'=2M-P=\left(-\frac23,\frac53,\frac53\right)\).</p>
<p class="sol-ok">\(d=2\) (y también \(|\lambda||n|=\frac23\cdot3=2\) ✓); \(M=(\frac23,\frac13,\frac73)\); \(P'=(-\frac23,\frac53,\frac53)\).</p>'''),
        dict(t='Distancia entre rectas que se cruzan', enun=r'Calcula la distancia entre \(r\equiv(1,0,-1)+\lambda(2,1,-1)\) y \(s\equiv(0,1,2)+\mu(1,-1,1)\) (del tema 5 sabemos que se cruzan).',
             sol=r'''<p>\([u,v,\overrightarrow{PQ}]=-12\) (calculado en el tema 5). \(u\times v=(1\cdot1-(-1)(-1),\ (-1)\cdot1-2\cdot1,\ 2\cdot(-1)-1\cdot1)=(0,-3,-3)\), de módulo \(3\sqrt2\).</p>
<p class="sol-ok">\(d(r,s)=\dfrac{12}{3\sqrt2}=2\sqrt2\approx2{,}83\) u.</p>'''),
        dict(t='Ángulo entre recta y plano', enun=r'Halla el ángulo entre la recta de director \(u=(2,1,-1)\) y el plano \(2x-2y+z=3\).',
             sol=r'''<p>\(u\cdot n=4-2-1=1\); \(|u|=\sqrt6\), \(|n|=3\).</p><p>\(\sin\alpha=\dfrac{1}{3\sqrt6}\approx0{,}1361\Rightarrow\alpha\approx7{,}82^\circ\).</p>
<p class="sol-ok">\(\alpha\approx7{,}82^\circ\): la recta es casi paralela al plano.</p>'''),
    ],
    test=[
        dict(q='Para el ángulo entre una recta y un plano se usa…', o=[
            ('El seno, con el director y el normal', True, 'El ángulo con el normal es el complementario; por eso el coseno de ese ángulo es el seno del buscado.'),
            ('El coseno, con el director y el normal', False, 'Eso da el ángulo entre la recta y la normal, no con el plano.'),
            ('El producto vectorial de dos normales', False, 'La recta no tiene normal; tiene director.'),
            ('La tangente', False, 'No hace falta: el producto escalar ya da seno o coseno.')]),
        dict(q='Si \\(M\\) es la proyección de \\(P\\) sobre \\(\\pi\\), el simétrico es…', o=[
            ('\\(2M-P\\)', True, 'Porque \\(M\\) es el punto medio de \\(P\\) y P′.'),
            ('\\(M-P\\)', False, 'Eso es el vector de \\(P\\) a \\(M\\), no un punto.'),
            ('\\(2P-M\\)', False, 'Ese sería el simétrico de \\(M\\) respecto de \\(P\\).'),
            ('\\(\\tfrac{M+P}{2}\\)', False, 'Eso es un punto medio entre los dos, todavía más cerca de \\(P\\).')]),
        dict(q='La distancia entre dos planos paralelos \\(x+y+z=1\\) y \\(x+y+z=4\\) es…', o=[
            ('\\(\\sqrt3\\)', True, '\\(|4-1|/\\sqrt{3}=3/\\sqrt3=\\sqrt3\\).'),
            ('3', False, 'Falta dividir entre el módulo del normal, \\(\\sqrt3\\).'),
            ('\\(3/\\sqrt3\\cdot 3\\)', False, 'Sobra un factor 3.'),
            ('0', False, 'Son paralelos y distintos: no se tocan.')]),
        dict(q='La fórmula \\(|[u,v,\\overrightarrow{PQ}]|/|u\\times v|\\) no sirve cuando las rectas son…', o=[
            ('Paralelas', True, 'Entonces \\(u\\times v=0\\) y se dividiría entre cero.'),
            ('Secantes', False, 'Sirve: da 0, que es la distancia correcta.'),
            ('Que se cruzan', False, 'Es justo el caso para el que está pensada.'),
            ('Perpendiculares', False, 'Perpendiculares que se cruzan o se cortan: la fórmula funciona.')]),
    ],
    trucos=['En la PAU de Murcia es muy habitual «el punto del plano más cercano»: es la proyección ortogonal.',
            'Haz la proyección con el parámetro \\(\\lambda_0\\): te da a la vez el pie, el simétrico y la distancia.',
            'Reto en grupo: dad un plano y un punto; que cada persona calcule la distancia con un método distinto y comparad.'],
    errores=['Olvidar el valor absoluto del numerador en \\(d(P,\\pi)\\).', 'Usar el coseno en el ángulo recta–plano.', 'Aplicar la fórmula de rectas que se cruzan a rectas paralelas.'],
    videos=[('voJbbBCBOU4', 'Distancia entre dos rectas y perpendicular común', 'Manuel Romero'),
            ('JnhU-YaYmR4', 'Distancia de una recta a un plano', 'Mates con Andrés')],
    mas=r'''<p>«Proyectar» es una de las ideas más potentes de la universidad: el método de <b>mínimos cuadrados</b>, que ajusta una recta a unos datos experimentales, consiste en proyectar un vector sobre un plano. También el GPS calcula tu posición resolviendo distancias a varios satélites. Y en Física, la descomposición de una fuerza en componentes normal y tangente a una superficie es exactamente una proyección.</p>''',
)
