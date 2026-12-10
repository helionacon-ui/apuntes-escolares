from svgs import *
from ._fig import tabla


def figs():
    P = Plot(400, 300, (-1, 6), (-1, 5), pad=34)
    P.axes(xt=[1, 2, 3, 4, 5], yt=[1, 2, 3, 4], xl='x', yl='y')
    P.seg(0, 0, 4, 1, AC, 3, arrow=True); P.seg(0, 0, 1, 3, C4, 3, arrow=True)
    P.seg(4, 1, 5, 4, C4, 1.6, '5 4'); P.seg(1, 3, 5, 4, AC, 1.6, '5 4')
    P.seg(0, 0, 5, 4, C6, 3, arrow=True)
    P.label(2.2, 0.2, 'u = (4, 1)', AC, 13); P.label(-0.1, 2.2, 'v = (1, 3)', C4, 13, 'end'); P.label(3.4, 3.4, 'u + v = (5, 4)', C6, 13, 'end')
    f1 = P.render('Suma de vectores por la regla del paralelogramo')
    rows = [('Módulo', '|u| = √(u₁² + u₂²)', AC), ('Producto escalar', 'u·v = u₁v₁ + u₂v₂ = |u||v|cos α', C2),
            ('Ángulo', 'cos α = u·v / (|u||v|)', C3), ('Perpendiculares', 'u·v = 0', C4), ('Proyección de u sobre v', '(u·v)/|v|', C5),
            ('Unitario', 'u / |u|', C6)]
    f2 = tabla(rows, x2=180, size=13, label='Producto escalar y sus usos')
    return [('Suma de vectores', f1, 'Se suman coordenada a coordenada; geométricamente, la diagonal del paralelogramo.'),
            ('Producto escalar', f2, 'Con él se calculan módulos, ángulos y perpendicularidad.')]


T = dict(
    n=6, id='vectores', titulo='Vectores en el plano', bloque='Geometría', saberes=['A3', 'C3'],
    objetivo='Operar con vectores en coordenadas, expresar un vector como combinación lineal de una base y usar el producto escalar para calcular módulos, ángulos, proyecciones y perpendicularidad.',
    flash=[
        r'\(\vec{AB}=B-A\). Punto medio de \(AB\): \(\left(\frac{a_1+b_1}2,\frac{a_2+b_2}2\right)\).',
        r'\(|\vec u|=\sqrt{u_1^2+u_2^2}\).',
        r'\(\vec u\cdot\vec v=u_1v_1+u_2v_2=|\vec u||\vec v|\cos\alpha\).',
        r'\(\vec u\perp\vec v\iff\vec u\cdot\vec v=0\). Un perpendicular a \((a,b)\) es \((-b,a)\).',
        r'Paralelos: coordenadas proporcionales, \(\frac{u_1}{v_1}=\frac{u_2}{v_2}\).',
    ],
    cero=[
        'Un vector es una flecha: tiene longitud (módulo), dirección y sentido.',
        'En coordenadas, un vector se escribe como (x, y): cuánto avanza a la derecha y cuánto sube.',
        'El producto escalar de dos vectores da un número que dice si son perpendiculares y qué ángulo forman.',
    ],
    fondo=[
        ('Vectores y operaciones', r'''<p>El vector \(\vec{AB}\) va de \(A\) a \(B\) y sus coordenadas son \(B-A\). Con \(A(1,2)\) y \(B(4,6)\), \(\vec{AB}=(3,4)\) y \(|\vec{AB}|=5\). La suma se hace coordenada a coordenada (regla del paralelogramo) y el producto por un número \(k\) estira el vector (\(|k|>1\)), lo encoge (\(|k|<1\)) o le cambia el sentido (\(k<0\)).</p>'''),
        ('Bases y combinación lineal', r'''<p>Dos vectores no paralelos forman una <b>base</b> del plano: cualquier vector se escribe como \(\vec w=a\vec u+b\vec v\) de una sola manera. Para hallar \(a\) y \(b\) se plantea un sistema. La base canónica es \(\vec i=(1,0)\), \(\vec j=(0,1)\): \((3,-2)=3\vec i-2\vec j\). Una base es <b>ortonormal</b> si sus vectores son perpendiculares y de módulo 1.</p>'''),
        ('Producto escalar', r'''<p>\(\vec u\cdot\vec v=|\vec u||\vec v|\cos\alpha\), y en base ortonormal \(\vec u\cdot\vec v=u_1v_1+u_2v_2\). Es positivo si el ángulo es agudo, cero si son perpendiculares y negativo si es obtuso. Sirve para: el <b>ángulo</b> \(\cos\alpha=\frac{\vec u\cdot\vec v}{|\vec u||\vec v|}\); el <b>módulo</b> \(|\vec u|=\sqrt{\vec u\cdot\vec u}\); la <b>proyección</b> de \(\vec u\) sobre \(\vec v\), \(\frac{\vec u\cdot\vec v}{|\vec v|}\). En Física, el trabajo de una fuerza es \(W=\vec F\cdot\vec d\).</p>'''),
        ('Aplicaciones geométricas', r'''<p>Con vectores se comprueba si un triángulo es rectángulo (un producto escalar nulo), se calcula el cuarto vértice de un paralelogramo (\(D=A+\vec{BC}\)) o se halla el baricentro \(G=\frac{A+B+C}{3}\). Las herramientas de geometría dinámica (GeoGebra) permiten comprobarlo arrastrando puntos.</p>
<div class="box trap"><b>Cuidado</b> El producto escalar es un <b>número</b>, no un vector.</div>'''),
    ],
    reel='m1-t6-vectores', sim=('vectores', 'Dos vectores y su producto escalar', 'Cambia las coordenadas de u y v: verás la suma, los módulos, el producto escalar, el ángulo y la proyección.'),
    ejemplos=[
        dict(t='Ángulo', enun=r'Halla el ángulo entre \(\vec u=(3,4)\) y \(\vec v=(5,-12)\).',
             sol=r'''<p>\(\vec u\cdot\vec v=15-48=-33\); \(|\vec u|=5\), \(|\vec v|=13\). \(\cos\alpha=\frac{-33}{65}\approx-0{,}508\).</p><p class="sol-ok">\(\alpha\approx120{,}5^\circ\).</p>'''),
        dict(t='Perpendicular', enun=r'Halla \(k\) para que \(\vec u=(2,k)\) y \(\vec v=(3,-6)\) sean perpendiculares, y un vector unitario perpendicular a \(\vec v\).',
             sol=r'''<p>\(6-6k=0\Rightarrow k=1\). Perpendicular a \((3,-6)\): \((6,3)\), de módulo \(\sqrt{45}=3\sqrt5\).</p><p class="sol-ok">\(k=1\); unitario \(\left(\frac{2}{\sqrt5},\frac{1}{\sqrt5}\right)\).</p>'''),
        dict(t='Combinación lineal', enun=r'Escribe \(\vec w=(7,0)\) como combinación de \(\vec u=(1,2)\) y \(\vec v=(3,-1)\).',
             sol=r'''<p>\(a(1,2)+b(3,-1)=(7,0)\Rightarrow a+3b=7,\ 2a-b=0\Rightarrow b=2a\Rightarrow7a=7\).</p><p class="sol-ok">\(a=1,\ b=2\): \(\vec w=\vec u+2\vec v\).</p>'''),
    ],
    test=[
        dict(q=r'\(|(-5,12)|\) es…', o=[('13', True, r'\(\sqrt{25+144}\).'), ('7', False, 'No se suman.'), ('17', False, 'No.'), (r'\(\sqrt{119}\)', False, 'Se suman los cuadrados.')]),
        dict(q=r'Si \(\vec u\cdot\vec v<0\), el ángulo es…', o=[('obtuso', True, 'Coseno negativo.'), ('agudo', False, 'Sería positivo.'), ('recto', False, 'Sería 0.'), ('nulo', False, 'No.')]),
        dict(q=r'\((2,4)\) y \((-3,-6)\) son…', o=[('paralelos', True, r'\(\frac{2}{-3}=\frac{4}{-6}\).'), ('perpendiculares', False, 'El producto es −30.'), ('una base', False, 'Son paralelos.'), ('iguales', False, 'No.')]),
        dict(q=r'Con \(A(1,1)\), \(B(4,5)\): \(\vec{AB}\) es…', o=[('(3, 4)', True, 'B − A.'), ('(5, 6)', False, 'Eso es la suma.'), ('(−3, −4)', False, 'Es BA.'), ('(4, 5)', False, 'Es B.')]),
    ],
    trucos=[r'Perpendicular a \((a,b)\): intercambia y cambia un signo, \((-b,a)\).', 'Antes del ángulo, calcula producto y módulos por separado.', 'Dibuja: el signo del producto escalar se ve.'],
    errores=['Restar al revés: el vector AB es B − A.', 'Dar el producto escalar como vector.', 'Olvidar la raíz en el módulo.'],
    videos=[('Ib6Lyqm1uE4', 'Vectores en el plano desde cero (1.º Bachillerato)', 'Mates con Andrés')],
    mas=r'''<p>Los videojuegos y los GPS usan vectores constantemente: la posición de un personaje se actualiza sumando su velocidad (un vector) en cada fotograma. Prueba GeoGebra para arrastrar dos vectores y ver cómo cambia su producto escalar.</p>''',
)
