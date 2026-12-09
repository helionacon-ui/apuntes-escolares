from svgs import *


def figs():
    # 1. ecuaciones de la recta y del plano
    g = Iso(380, 300, 140, 215, 40).axes(3.6)
    g.poly([(0, -0.5, 1.2), (0, 3.2, 1.2), (2.4, 3.2, 1.2), (2.4, -0.5, 1.2)], AC, .14, AC)
    g.dot((1.2, 0.6, 1.2), C4, 'P').vec((1.2, 0.6, 1.2), (1.2, 0.6, 2.9), C3, 'n')
    g.vec((1.2, 0.6, 1.2), (1.2, 2.4, 1.2), C6, 'u')
    g.label((0, 3.3, 1.3), 'π', AC, 20)
    f1 = g.render('Un plano queda fijado por un punto y su vector normal, o por un punto y dos vectores directores')
    # 2. posiciones de dos rectas
    b = arrow_defs()
    cases = [('Coincidentes', [(10, 90, 150, 40), (10, 92, 150, 42)], C6), ('Paralelas', [(10, 80, 150, 30), (10, 115, 150, 65)], AC),
             ('Secantes', [(10, 100, 150, 40), (10, 40, 150, 110)], C4), ('Se cruzan', [(10, 100, 150, 40), (40, 30, 120, 125)], C3)]
    for k, (nom, ls, c) in enumerate(cases):
        ox = (k % 2) * 200 + 20
        oy = (k // 2) * 150 + 10
        b += f'<rect x="{ox}" y="{oy}" width="170" height="135" rx="12" fill="{c}" fill-opacity=".06" stroke="{c}" stroke-opacity=".4"/>'
        for i, (x1, y1, x2, y2) in enumerate(ls):
            dash = '6 5' if (nom == 'Se cruzan' and i == 1) else None
            b += line(ox + x1, oy + y1, ox + x2, oy + y2, c, 3, dash)
        if nom == 'Secantes':
            b += f'<circle cx="{ox + 80}" cy="{oy + 70}" r="5" fill="{FG}"/>'
        if nom == 'Se cruzan':
            b += f'<rect x="{ox + 70}" y="{oy + 60}" width="18" height="18" fill="var(--surface,#fff)"/>' + line(ox + 76, oy + 63, ox + 84, oy + 75, c, 3)
        b += txt(ox + 85, oy + 128, nom, FG, 14, bold=True)
    f2 = svg(400, 300, b, 'Las cuatro posiciones relativas de dos rectas en el espacio')
    return [('Plano: punto y vector normal', f1, 'El vector normal \\(n=(A,B,C)\\) es perpendicular a todo el plano y da directamente la ecuación \\(Ax+By+Cz+D=0\\).'),
            ('Dos rectas en el espacio', f2, 'Novedad respecto al plano: dos rectas pueden no cortarse sin ser paralelas. Se dice que <b>se cruzan</b>.')]


T = dict(
    n=5, id='rectas-planos', titulo='Rectas y planos en el espacio', bloque='Geometría', saberes=['C2', 'C3', 'C4'],
    objetivo='Escribir rectas y planos en todas sus formas, pasar de una a otra y estudiar la posición relativa de rectas y planos, también con parámetros.',
    flash=[
        'Recta: un punto \\(P\\) y un vector director \\(u\\). Formas: vectorial, paramétricas, continua e implícita (dos planos).',
        'Plano: un punto y dos vectores, o un punto y el normal \\(n=(A,B,C)\\): \\(Ax+By+Cz+D=0\\).',
        'Dos rectas: coincidentes, paralelas, secantes o se cruzan. Mira \\(\\operatorname{rg}(u,v)\\) y \\(\\operatorname{rg}(u,v,\\overrightarrow{PQ})\\).',
        'Recta y plano: \\(u\\cdot n\\neq0\\Rightarrow\\) secantes; si \\(u\\cdot n=0\\), paralela o contenida.',
        'Dos planos: normales proporcionales → paralelos o coincidentes; si no, se cortan en una recta.',
    ],
    cero=[
        'Para fijar una recta en el espacio basta un punto por el que pasa y una dirección, como un rayo láser que sale desde la torre del faro de Cabo de Palos en una dirección concreta. Todos sus puntos se obtienen saliendo del punto y avanzando cualquier cantidad en esa dirección.',
        'Un plano es como el suelo de una habitación inclinada: queda fijado por un punto y por la dirección que es perpendicular a él, su vector normal. Esa idea, «perpendicular a todo el plano», es la que hace que su ecuación sea tan sencilla: una sola ecuación lineal \\(Ax+By+Cz+D=0\\).',
        'Después viene lo interesante: ¿cómo se colocan dos rectas, una recta y un plano, o dos planos? Para responder no hace falta dibujar: basta comparar vectores y, como en los sistemas, calcular algún rango.',
    ],
    fondo=[
        ('Ecuaciones de la recta', r'''<p>Con \(P(p_1,p_2,p_3)\) y \(u=(u_1,u_2,u_3)\):</p>
<div class="eqd">\[(x,y,z)=P+\lambda u\qquad\begin{cases}x=p_1+\lambda u_1\\y=p_2+\lambda u_2\\z=p_3+\lambda u_3\end{cases}\qquad\frac{x-p_1}{u_1}=\frac{y-p_2}{u_2}=\frac{z-p_3}{u_3}\]</div>
<p>La forma <b>implícita</b> son dos ecuaciones de planos que se cortan en la recta. Para pasar de implícita a paramétricas: resuelve el sistema con un parámetro. El director también es \(n_1\times n_2\).</p>'''),
        ('Ecuaciones del plano', r'''<p>Con un punto \(P\) y dos vectores directores \(u,v\) no paralelos: \((x,y,z)=P+\lambda u+\mu v\). La ecuación general sale de</p>
<div class="eqd">\[\begin{vmatrix}x-p_1&y-p_2&z-p_3\\u_1&u_2&u_3\\v_1&v_2&v_3\end{vmatrix}=0\quad\Longleftrightarrow\quad Ax+By+Cz+D=0,\ \ n=(A,B,C)=u\times v\]</div>
<p>Plano por tres puntos \(A,B,C\): punto \(A\) y vectores \(\overrightarrow{AB}\), \(\overrightarrow{AC}\).</p>'''),
        ('Posición de dos rectas', r'''<p>Con \(r\equiv(P,u)\), \(s\equiv(Q,v)\) y \(w=\overrightarrow{PQ}\):</p>
<div class="tw"><table><tr><th>\(\operatorname{rg}(u,v)\)</th><th>\(\operatorname{rg}(u,v,w)\)</th><th>Posición</th></tr>
<tr><td>1</td><td>1</td><td>Coincidentes</td></tr><tr><td>1</td><td>2</td><td>Paralelas</td></tr><tr><td>2</td><td>2</td><td>Secantes (se cortan)</td></tr><tr><td>2</td><td>3</td><td>Se cruzan</td></tr></table></div>
<div class="box key"><b>Idea clave</b> El atajo de la PAU: si \(u\) y \(v\) no son paralelos, calcula \(\det(u,v,w)\). Si es 0 se cortan; si no, se cruzan.</div>'''),
        ('Recta y plano; dos y tres planos', r'''<p><b>Recta–plano.</b> Si \(u\cdot n\neq0\), se cortan en un punto (sustituye las paramétricas en el plano y despeja \(\lambda\)). Si \(u\cdot n=0\): la recta está contenida si su punto \(P\) cumple la ecuación del plano; si no, es paralela.</p>
<p><b>Dos planos.</b> Si \(n_1\) y \(n_2\) son proporcionales, son paralelos (o coincidentes si también lo es \(D\)); si no, se cortan en una recta.</p>
<p><b>Tres planos.</b> Se estudia el sistema que forman con Rouché (tema 3): un punto común (SCD), una recta común o coinciden (SCI), o ningún punto común (SI).</p>
<div class="box trap"><b>Cuidado</b> En el plano dos rectas no paralelas siempre se cortan. En el espacio, no: pueden cruzarse.</div>'''),
    ],
    reel='m2-t5-posiciones', sim=('rectas', 'Posición relativa de dos rectas', 'Cambia los puntos y los vectores directores: el simulador calcula los dos rangos y te dice si son coincidentes, paralelas, secantes o se cruzan.'),
    ejemplos=[
        dict(t='Plano por tres puntos', enun=r'Halla la ecuación general del plano que pasa por \(A(1,0,0)\), \(B(0,2,0)\) y \(C(0,0,3)\).',
             sol=r'''<p>\(\overrightarrow{AB}=(-1,2,0)\), \(\overrightarrow{AC}=(-1,0,3)\), \(n=\overrightarrow{AB}\times\overrightarrow{AC}=(6,3,2)\).</p>
<p>\(6x+3y+2z+D=0\) y, con \(A\): \(6+D=0\Rightarrow D=-6\).</p><p class="sol-ok">\(\pi\equiv6x+3y+2z=6\) (o \(\frac x1+\frac y2+\frac z3=1\)). Comprueba con \(B\): \(0+6+0=6\) ✓.</p>'''),
        dict(t='¿Se cortan o se cruzan?', enun=r'Estudia la posición de \(r\equiv(1,0,-1)+\lambda(2,1,-1)\) y \(s\equiv(0,1,2)+\mu(1,-1,1)\).',
             sol=r'''<p>\(u=(2,1,-1)\) y \(v=(1,-1,1)\) no son proporcionales: \(\operatorname{rg}(u,v)=2\).</p>
<p>\(w=\overrightarrow{PQ}=(-1,1,3)\). \(\det(u,v,w)=\begin{vmatrix}2&1&-1\\1&-1&1\\-1&1&3\end{vmatrix}=2(-3-1)-1(3+1)-1(1-1)=-12\neq0\).</p><p class="sol-ok">\(\operatorname{rg}(u,v,w)=3\): las rectas se cruzan.</p>'''),
        dict(t='Recta y plano con parámetro', enun=r'Estudia según \(a\) la posición de \(r\equiv\begin{cases}x=1+t\\y=2t\\z=3-t\end{cases}\) y \(\pi\equiv2x-y+az=4\).',
             sol=r'''<p>Sustituyendo: \(2(1+t)-2t+a(3-t)=4\Rightarrow 2+3a-at=4\Rightarrow at=3a-2\).</p>
<p>Si \(a\neq0\): \(t=\dfrac{3a-2}{a}\), un único punto: <b>secantes</b>. Si \(a=0\): queda \(0=-2\), imposible: <b>paralelos</b>.</p>
<p class="sol-ok">Secantes si \(a\neq0\); recta paralela al plano si \(a=0\). (Con vectores: \(u\cdot n=2-2-a=-a\), que solo se anula en \(a=0\).)</p>'''),
    ],
    test=[
        dict(q='Dos rectas con directores no paralelos y \\(\\det(u,v,\\overrightarrow{PQ})\\neq0\\)…', o=[
            ('Se cruzan', True, 'No son paralelas y no están en un mismo plano.'),
            ('Se cortan', False, 'Para cortarse, los tres vectores tendrían que ser coplanarios (determinante 0).'),
            ('Son paralelas', False, 'Los directores no son paralelos, así que las rectas tampoco.'),
            ('Son coincidentes', False, 'Harían falta directores paralelos y un punto común.')]),
        dict(q='El vector normal del plano \\(2x-y+3z=5\\) es…', o=[
            ('\\((2,-1,3)\\)', True, 'Los coeficientes de \\(x,y,z\\) en la ecuación general.'),
            ('\\((2,-1,3,5)\\)', False, 'Un vector del espacio tiene tres componentes; el 5 es el término independiente.'),
            ('\\((5,0,0)\\)', False, 'Eso sería un punto… y además no está en el plano.'),
            ('\\((-2,1,3)\\)', False, 'Cambia el signo de dos componentes: no es proporcional al normal.')]),
        dict(q='Si \\(u\\cdot n=0\\) (director de la recta y normal del plano), la recta…', o=[
            ('Es paralela al plano o está contenida en él', True, 'El director es perpendicular al normal: va «a lo largo» del plano. Se decide con un punto.'),
            ('Es perpendicular al plano', False, 'Perpendicular sería \\(u\\parallel n\\).'),
            ('Corta al plano en un punto', False, 'Para cortarlo hace falta \\(u\\cdot n\\neq0\\).'),
            ('No existe', False, 'Es una situación perfectamente posible.')]),
        dict(q='Tres planos cuyo sistema es SCI con rango 2 tienen en común…', o=[
            ('Una recta', True, 'Rango 2 con 3 incógnitas: un parámetro, es decir, una recta.'),
            ('Un punto', False, 'Un punto sería SCD (rango 3).'),
            ('Nada', False, 'Si es compatible, hay puntos comunes.'),
            ('Todo el espacio', False, 'Eso pasaría con rango 0, imposible con planos de verdad.')]),
    ],
    trucos=['Antes de nada, compara los directores: si son proporcionales, ya solo dudas entre paralelas y coincidentes.',
            'Para ver si un punto está en una recta en continua, sustituye: todas las fracciones deben dar el mismo número.',
            'El director de una recta en implícita es \\(n_1\\times n_2\\): más rápido que resolver el sistema.'],
    errores=['Decir «se cortan» solo porque los directores no son paralelos.', 'Usar como normal un vector director del plano.', 'Tomar un punto que no es de la recta al escribir \\(\\overrightarrow{PQ}\\).'],
    videos=[('uGrlGI8RUjs', 'Posiciones relativas entre dos rectas: teoría y ejemplos', 'Carmela Oria Alonso'),
            ('OqvMd3FMz7Q', 'Posiciones relativas entre recta y plano', 'Carmela Oria Alonso')],
    mas=r'''<p>Rectas y planos son el lenguaje del dibujo técnico, del diseño por ordenador (CAD) y de la robótica. En la universidad se generalizan: un plano es un <b>subespacio afín</b> de dimensión 2, y en espacios de muchas dimensiones (análisis de datos, inteligencia artificial) los «hiperplanos» separan unos datos de otros, que es justo lo que hace un clasificador lineal.</p>''',
)
