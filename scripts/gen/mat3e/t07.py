from svgs import *
from ._fig import tabla


def figs():
    P = Plot(420, 300, (-4, 4), (-3, 6), pad=30)
    P.axes(xt=[-3, -2, -1, 1, 2, 3], yt=[-2, 2, 4])
    P.curve(lambda x: 0.5 * x + 1, c=C6)
    P.curve(lambda x: x * x - 2, a=-2.9, b=2.9, c=AC)
    P.curve(lambda x: 2 ** x, a=-4, b=2.55, c=C5)
    P.curve(lambda x: 1 / x, a=0.17, b=4, c=C2)
    P.curve(lambda x: 1 / x, a=-4, b=-0.17, c=C2)
    P.label(3.9, 3.0, 'lineal', C6, 12, 'end', True)
    P.label(-3.0, 4.6, 'cuadrática', AC, 12, 'end', True)
    P.label(2.75, 5.6, 'exponencial', C5, 12, 'end', True)
    P.label(3.7, -0.8, 'inversa', C2, 12, 'end', True)
    f1 = P.render('Gráficas de una función lineal, cuadrática, exponencial y de proporcionalidad inversa')
    rows = [('Dominio', 'valores de x en los que existe f(x)', AC), ('Recorrido', 'valores que toma f(x)', C2), ('Monotonía', 'intervalos donde crece o decrece', C3),
            ('Extremos', 'máximos y mínimos', C4), ('Continuidad', 'se dibuja sin levantar el lápiz', C5), ('TVM', '[f(b) − f(a)] / (b − a)', C6)]
    f2 = tabla(rows, x2=130, size=12.5, label='Características de una función')
    return [('Familias de funciones', f1, 'Cada familia tiene una forma reconocible: recta, parábola, hipérbola o curva exponencial.'),
            ('Qué mirar en una gráfica', f2, 'Estas características describen cualquier función, venga de una fórmula, una tabla o un sensor.')]


T = dict(
    n=7, id='funciones', titulo='Funciones', bloque='Funciones', saberes=['D3', 'B2'],
    objetivo='Describir las características de una función a partir de su gráfica y reconocer, representar e interpretar funciones lineales, cuadráticas, de proporcionalidad inversa y exponenciales.',
    flash=[
        r'Lineal \(y=mx+n\): \(m\) es la pendiente, \(n\) la ordenada en el origen.',
        r'Cuadrática \(y=ax^2+bx+c\): parábola con vértice en \(x_v=-\frac{b}{2a}\).',
        r'Proporcionalidad inversa \(y=\frac kx\): hipérbola con asíntotas en los ejes.',
        r'Exponencial \(y=a^x\): crece si \(a>1\), decrece si \(0<a<1\); pasa por \((0,1)\).',
        r'Tasa de variación media en \([a,b]\): \(\frac{f(b)-f(a)}{b-a}\).',
    ],
    cero=[
        'Una función asigna a cada x un único valor y.',
        'Su gráfica muestra cómo cambia una magnitud cuando cambia otra.',
        'Leerla es contar su historia: cuándo sube, cuándo baja y hasta dónde llega.',
    ],
    fondo=[
        ('Características', r'''<p>El <b>dominio</b> son los x permitidos (en \(\frac1x\) se excluye el 0; en \(\sqrt{x-2}\), \(x\ge2\)). El <b>recorrido</b>, los valores de y que se alcanzan. Una función <b>crece</b> en un intervalo si al aumentar x aumenta y. Los <b>máximos</b> y <b>mínimos</b> relativos son los picos y valles. La <b>tasa de variación media</b> mide el cambio medio: si la temperatura en Murcia pasa de 14 °C a las 8:00 a 26 °C a las 14:00, la TVM es \(\frac{26-14}{6}=2\) °C por hora.</p>'''),
        ('Lineales y cuadráticas', r'''<p>La gráfica de \(y=mx+n\) es una recta; la pendiente \(m\) dice cuánto sube \(y\) por cada unidad de \(x\). Para la parábola \(y=ax^2+bx+c\): si \(a>0\) abre hacia arriba; el vértice está en \(x_v=-\frac b{2a}\); los cortes con el eje X son las soluciones de \(ax^2+bx+c=0\) y el corte con el eje Y es \(c\). Con eso y un par de puntos más se dibuja.</p>'''),
        ('Inversa y exponencial', r'''<p>\(y=\frac kx\) describe magnitudes inversamente proporcionales: si 4 personas tardan 6 h en vendimiar una parcela, 8 tardan 3 h (\(k=24\)). Su gráfica es una hipérbola que se acerca a los ejes sin tocarlos.</p><p>\(y=a^x\) describe crecimientos por un factor constante: una población que crece un 3 % anual se multiplica por \(1,03\) cada año. Siempre es positiva y pasa por \((0,1)\).</p>
<div class="box trap"><b>Cuidado</b> Una exponencial no es una potencia: en \(2^x\) la x está en el exponente; en \(x^2\), en la base.</div>'''),
    ],
    reel='m3-t7-funciones', sim=('transforma', 'Transforma una función', 'Elige una función base y desplázala, estírala o dale la vuelta con a, h y k.'),
    ejemplos=[
        dict(t='Parábola', enun=r'Halla el vértice y los cortes con los ejes de \(y=x^2-4x+3\).',
             sol=r'''<p>\(x_v=\frac{4}{2}=2\), \(y_v=4-8+3=-1\). Eje X: \(x^2-4x+3=0\Rightarrow x=1,\ 3\). Eje Y: \((0,3)\).</p><p class="sol-ok">Vértice \((2,-1)\); cortes \((1,0)\), \((3,0)\), \((0,3)\).</p>'''),
        dict(t='Recta por dos puntos', enun=r'Halla la función lineal que pasa por \((1,5)\) y \((3,9)\).',
             sol=r'''<p>\(m=\frac{9-5}{3-1}=2\). \(5=2\cdot1+n\Rightarrow n=3\).</p><p class="sol-ok">\(y=2x+3\).</p>'''),
        dict(t='Exponencial', enun=r'Un cultivo de bacterias duplica su número cada hora. Si empieza con 500, ¿cuántas hay a las 6 h?',
             sol=r'''<p>\(N(t)=500\cdot2^t\); \(N(6)=500\cdot64\).</p><p class="sol-ok">32 000 bacterias.</p>'''),
    ],
    test=[
        dict(q=r'La pendiente de \(y=-3x+2\) es…', o=[
            ('−3', True, 'Coeficiente de x.'),
            ('2', False, 'Es la ordenada en el origen.'),
            ('3', False, 'Ojo con el signo.'),
            (r'\(\frac23\)', False, 'No.')]),
        dict(q=r'El vértice de \(y=x^2+6x\) está en x = …', o=[
            ('−3', True, r'\(-\frac{6}{2}\).'),
            ('3', False, 'Falta el signo menos.'),
            ('6', False, 'No.'),
            ('0', False, 'Ese es un corte con el eje X.')]),
        dict(q=r'El dominio de \(f(x)=\frac{1}{x-2}\) es…', o=[
            (r'\(\mathbb R-\{2\}\)', True, 'El denominador no puede ser 0.'),
            (r'\(\mathbb R\)', False, 'En x = 2 no existe.'),
            (r'\(x>2\)', False, 'También existe para x < 2.'),
            (r'\(\mathbb R-\{0\}\)', False, 'Se anula en x = 2.')]),
        dict(q=r'\(y=0,5^x\) es…', o=[
            ('decreciente', True, 'La base está entre 0 y 1.'),
            ('creciente', False, 'Solo si la base es mayor que 1.'),
            ('constante', False, 'No.'),
            ('negativa para x grande', False, 'Siempre es positiva.')]),
    ],
    trucos=['Para dibujar una parábola: vértice, corte con Y y su simétrico.', 'La pendiente se lee: avanza 1 a la derecha y mira cuánto sube.', 'Haz una tabla de valores si dudas.'],
    errores=['Confundir pendiente y ordenada en el origen.', r'Olvidar el signo menos en \(x_v=-b/2a\).', 'Unir con una recta los dos trozos de una hipérbola.'],
    videos=[('gXWNIX9zsow', 'Funciones: la función afín (2.º y 3.º ESO)', 'Aprueba mates con Encarna')],
    mas=r'''<p>Con una calculadora gráfica en línea puedes dibujar \(y=a(x-h)^2+k\) con deslizadores y descubrir qué hace cada parámetro. Prueba a ajustar una parábola a la forma de un chorro de agua de una fuente.</p>''',
)
