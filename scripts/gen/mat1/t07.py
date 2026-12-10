from svgs import *
from ._fig import tabla


def figs():
    P = Plot(400, 300, (-2, 6), (-2, 6), pad=34)
    P.axes(xt=[-1, 1, 2, 3, 4, 5], yt=[-1, 1, 2, 3, 4, 5], xl='x', yl='y')
    P.curve(lambda x: 2 * x - 1, -0.4, 3.4, c=AC)
    P.dot(1, 1, AC, 5, label='A(1, 1)', dx=8, dy=14); P.seg(1, 1, 2, 3, C4, 3, arrow=True)
    P.label(0.7, 2.9, 'v = (1, 2)', C4, 13, 'end')
    P.dot(4, 1, C6, 5, label='P(4, 1)', dx=8, dy=14)
    P.seg(4, 1, 1.6, 2.2, C6, 2, '5 4'); P.label(3.5, 2.1, 'd(P, r)', C6, 13, 'start')
    f1 = P.render('Recta por A con vector director (1, 2) y distancia de un punto a la recta')
    rows = [('Vectorial', '(x, y) = (a₁, a₂) + t·(v₁, v₂)', AC), ('Paramétricas', 'x = a₁ + t·v₁ ; y = a₂ + t·v₂', C2),
            ('Continua', '(x − a₁)/v₁ = (y − a₂)/v₂', C3), ('General', 'Ax + By + C = 0  (vector normal (A, B))', C4),
            ('Explícita', 'y = mx + n  (m = v₂/v₁)', C5), ('Punto-pendiente', 'y − a₂ = m(x − a₁)', C6)]
    f2 = tabla(rows, x2=150, size=13, label='Ecuaciones de la recta')
    return [('Recta y distancia', f1, 'Una recta queda fijada por un punto y una dirección.'),
            ('Ecuaciones de la recta', f2, 'Todas describen lo mismo: elige la que pida el problema.')]


T = dict(
    n=7, id='rectas', titulo='Geometría analítica: rectas', bloque='Geometría', saberes=['C1'],
    objetivo='Escribir la ecuación de una recta en todas sus formas, estudiar posiciones relativas y calcular ángulos y distancias entre puntos y rectas.',
    flash=[
        r'Pendiente \(m=\frac{v_2}{v_1}=\tan\alpha\). En \(Ax+By+C=0\), \(\vec n=(A,B)\) es perpendicular y \(\vec v=(-B,A)\) es director.',
        r"Paralelas: misma pendiente. Perpendiculares: \(m\cdot m'=-1\).",
        r'Distancia entre puntos: \(d(A,B)=|\vec{AB}|\).',
        r'Distancia de \(P(x_0,y_0)\) a \(Ax+By+C=0\): \(d=\frac{|Ax_0+By_0+C|}{\sqrt{A^2+B^2}}\).',
        r'Ángulo entre rectas: \(\cos\alpha=\frac{|\vec v\cdot\vec w|}{|\vec v||\vec w|}\).',
    ],
    cero=[
        'Una recta queda determinada por dos puntos, o por un punto y su inclinación.',
        'La pendiente dice cuánto sube la recta por cada unidad que avanza.',
        'La geometría analítica traduce dibujos en ecuaciones y al revés.',
    ],
    fondo=[
        ('Ecuaciones de la recta', r'''<p>Con un punto \(A(a_1,a_2)\) y un vector director \(\vec v=(v_1,v_2)\): <b>vectorial</b> \((x,y)=A+t\vec v\); <b>paramétricas</b> \(x=a_1+tv_1,\ y=a_2+tv_2\); <b>continua</b> \(\frac{x-a_1}{v_1}=\frac{y-a_2}{v_2}\); quitando denominadores, la <b>general</b> \(Ax+By+C=0\); despejando \(y\), la <b>explícita</b> \(y=mx+n\), con pendiente \(m\) y ordenada en el origen \(n\). Por \(A(1,1)\) con \(\vec v=(1,2)\): \(\frac{x-1}1=\frac{y-1}2\Rightarrow2x-y-1=0\Rightarrow y=2x-1\).</p>'''),
        ('Posiciones relativas', r'''<p>Dos rectas \(Ax+By+C=0\) y \(A'x+B'y+C'=0\) son <b>secantes</b> si \(\frac{A}{A'}\neq\frac{B}{B'}\) (se cortan en un punto, que se halla resolviendo el sistema), <b>paralelas</b> si \(\frac A{A'}=\frac B{B'}\neq\frac C{C'}\) y <b>coincidentes</b> si las tres razones son iguales. Son perpendiculares si sus vectores directores lo son: \(m\cdot m'=-1\).</p>'''),
        ('Distancias y ángulos', r'''<p>La distancia de un punto a una recta es la del punto al pie de la perpendicular: \(d(P,r)=\frac{|Ax_0+By_0+C|}{\sqrt{A^2+B^2}}\). La distancia entre dos paralelas es la de un punto de una a la otra. El ángulo entre dos rectas es el agudo que forman sus vectores directores. La <b>mediatriz</b> de un segmento (puntos a igual distancia de los extremos) y la <b>bisectriz</b> de un ángulo son ejemplos de lugares geométricos que llevan al tema siguiente.</p>'''),
        ('Aplicaciones', r'''<p>Si en un plano de Cartagena el Arsenal está en \((0,0)\) y el castillo de la Concepción en \((3,4)\) (en cientos de metros), la recta que los une es \(4x-3y=0\) y la distancia es 500 m. Con estas herramientas se calculan áreas de triángulos: base por altura, con la altura como distancia de un vértice a la recta del lado opuesto.</p>
<div class="box trap"><b>Cuidado</b> En la fórmula de la distancia, la recta debe estar en forma general (todo igualado a 0).</div>'''),
    ],
    reel='m1-t7-rectas', sim=('recta', 'Dos rectas en el plano', 'Mueve los coeficientes de dos rectas: verás si son secantes, paralelas o coincidentes, el punto de corte, el ángulo y la distancia a un punto.'),
    ejemplos=[
        dict(t='Recta por dos puntos', enun=r'Halla la ecuación general de la recta que pasa por \(A(2,-1)\) y \(B(5,3)\).',
             sol=r'''<p>\(\vec v=(3,4)\). \(\frac{x-2}{3}=\frac{y+1}{4}\Rightarrow4x-8=3y+3\).</p><p class="sol-ok">\(4x-3y-11=0\).</p>'''),
        dict(t='Perpendicular', enun=r'Halla la recta perpendicular a \(3x+2y-5=0\) que pasa por \(P(1,4)\).',
             sol=r'''<p>El vector normal \((3,2)\) es director de la perpendicular: \(\frac{x-1}{3}=\frac{y-4}{2}\Rightarrow2x-2=3y-12\).</p><p class="sol-ok">\(2x-3y+10=0\).</p>'''),
        dict(t='Distancia y área', enun=r'Calcula el área del triángulo de vértices \(A(0,0)\), \(B(4,0)\) y \(C(1,3)\) usando la distancia de \(C\) a la recta \(AB\).',
             sol=r'''<p>Recta \(AB\): \(y=0\). \(d(C,AB)=3\); base \(|AB|=4\).</p><p class="sol-ok">Área \(=\frac{4\cdot3}{2}=6\) u².</p>'''),
    ],
    test=[
        dict(q=r'La pendiente de \(2x-4y+1=0\) es…', o=[(r'\(\frac12\)', True, r'\(y=\frac12x+\frac14\).'), ('2', False, 'Despeja y.'), ('−2', False, 'No.'), (r'\(-\frac12\)', False, 'Revisa el signo.')]),
        dict(q=r'\(y=3x+1\) e \(y=-\frac13x\) son…', o=[('perpendiculares', True, r'\(3\cdot(-\frac13)=-1\).'), ('paralelas', False, 'Pendientes distintas.'), ('coincidentes', False, 'No.'), ('secantes no perpendiculares', False, 'El producto es −1.')]),
        dict(q=r'Distancia de \((0,0)\) a \(3x+4y-10=0\):', o=[('2', True, r'\(\frac{10}{5}\).'), ('10', False, 'Divide entre 5.'), ('5', False, 'Es el denominador.'), (r'\(\frac{10}{7}\)', False, 'Es una raíz, no una suma.')]),
        dict(q=r'Un vector director de \(5x-2y+3=0\) es…', o=[('(2, 5)', True, r'\((-B,A)=(2,5)\).'), ('(5, −2)', False, 'Es el normal.'), ('(5, 2)', False, 'No.'), ('(2, −5)', False, 'Su producto con el normal (5, −2) no es 0.')]),
    ],
    trucos=['Para paralelas, copia A y B y cambia solo C.', 'Para perpendiculares, intercambia A y B y cambia un signo.', 'Comprueba que el punto dado cumple la ecuación final.'],
    errores=['Confundir vector normal y director.', 'Olvidar el valor absoluto en la distancia.', 'Usar la fórmula de la distancia con la recta en forma explícita.'],
    videos=[('gY_n-MJU_xY', 'Ecuaciones de la recta: vectorial, paramétricas, continua y general', 'Ana Romero Girón')],
    mas=r'''<p>Descartes unió en el siglo XVII el álgebra y la geometría, y por eso hablamos de coordenadas «cartesianas». Con GeoGebra puedes escribir una ecuación y ver la recta, o dibujar la recta y leer su ecuación.</p>''',
)
