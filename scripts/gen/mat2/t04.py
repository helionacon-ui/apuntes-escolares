from svgs import *


def figs():
    # 1. producto vectorial: perpendicular a los dos, módulo = área
    g = Iso(380, 300, 150, 210, 42).axes(3.4)
    u, v = (2.2, 0.6, 0), (0, 2.6, 0)
    g.poly([(0, 0, 0), u, (u[0] + v[0], u[1] + v[1], 0), v], AC, .16, AC)
    g.vec((0, 0, 0), u, C4, 'u').vec((0, 0, 0), v, C6, 'v').vec((0, 0, 0), (0, 0, 2.6), C3, 'u × v')
    g.label((1.6, 2.4, 0), 'área = |u × v|', FG, 14)
    f1 = g.render('El producto vectorial es perpendicular a los dos vectores y su módulo es el área del paralelogramo')
    # 2. producto escalar: proyección
    p = Plot(380, 260, (-0.3, 5.2), (-0.4, 3.4), 28)
    p.seg(0, 0, 5, 0, C6, 3, arrow=True).seg(0, 0, 3, 2.6, C4, 3, arrow=True).seg(3, 2.6, 3, 0, MU, 1.6, '5 5')
    p.rect(0, -0.12, 3, 0.24, AC, .35)
    p.label(4.7, 0.35, 'v', C6, 17, bold=True).label(1.2, 1.6, 'u', C4, 17, bold=True)
    p.label(1.5, -0.35, 'proyección de u sobre v = u·v / |v|', FG, 14)
    p.raw(f'<path d="M{p.X(0.8)},{p.Y(0)} A 40 40 0 0 0 {p.X(0.62)},{p.Y(0.53)}" fill="none" stroke="{FG}" stroke-width="1.6"/>')
    p.label(1.0, 0.3, 'α', FG, 16)
    f2 = p.render('El producto escalar es el módulo de v por la proyección de u sobre v')
    return [('Producto vectorial', f1, 'Regla de la mano derecha: de \\(u\\) hacia \\(v\\), el pulgar marca \\(u\\times v\\). Su módulo es el área del paralelogramo.'),
            ('Producto escalar y proyección', f2, '\\(u\\cdot v=|u||v|\\cos\\alpha\\): mide «cuánto de \\(u\\) va en la dirección de \\(v\\)». Si es 0, son perpendiculares.')]


T = dict(
    n=4, id='vectores', titulo='Vectores en el espacio', bloque='Geometría', saberes=['A1', 'B1', 'C1', 'C7'],
    objetivo='Operar con vectores del espacio y usar los productos escalar, vectorial y mixto para calcular ángulos, áreas y volúmenes, y para decidir si hay perpendicularidad o vectores coplanarios.',
    flash=[
        'Vector \\(\\overrightarrow{AB}=B-A\\). Módulo \\(|u|=\\sqrt{u_1^2+u_2^2+u_3^2}\\).',
        'Escalar: \\(u\\cdot v=u_1v_1+u_2v_2+u_3v_3=|u||v|\\cos\\alpha\\). Perpendiculares \\(\\iff u\\cdot v=0\\).',
        'Vectorial \\(u\\times v\\): perpendicular a ambos; \\(|u\\times v|\\) = área del paralelogramo.',
        'Mixto \\([u,v,w]=u\\cdot(v\\times w)=\\det(u,v,w)\\): \\(|[u,v,w]|\\) = volumen del paralelepípedo.',
        'Triángulo = la mitad del paralelogramo; tetraedro = la sexta parte del paralelepípedo.',
    ],
    cero=[
        'Un vector es una flecha: tiene longitud, dirección y sentido. En el espacio se describe con tres números, cuánto avanza en cada eje. Si un dron despega del puerto de Cartagena, se desplaza 3 km al este, 2 km al norte y sube 1 km, su desplazamiento es el vector \\((3,2,1)\\).',
        'Con vectores se puede hacer geometría sin dibujar: medir distancias, ángulos, áreas y volúmenes con fórmulas. Para eso hay tres «productos». El escalar da un número que mide cuánto se parecen dos direcciones. El vectorial da un vector nuevo, perpendicular a los dos, cuyo tamaño es un área. Y el mixto da un número que es un volumen.',
        'Estos tres productos son las herramientas de los dos temas siguientes: con ellos se escriben rectas y planos, se estudia cómo se cortan y se calculan distancias.',
    ],
    fondo=[
        ('Operaciones y dependencia lineal', r'''<p>Con \(u=(u_1,u_2,u_3)\) y \(v=(v_1,v_2,v_3)\): \(u+v\) y \(ku\) se hacen componente a componente. Un vector es <b>combinación lineal</b> de otros si se obtiene sumándolos multiplicados por números.</p>
<p>Dos vectores son <b>paralelos</b> si son proporcionales. Tres vectores son <b>coplanarios</b> (dependientes) si \(\det(u,v,w)=0\).</p>'''),
        ('Producto escalar', r'''<div class="eqd">\[u\cdot v=u_1v_1+u_2v_2+u_3v_3=|u|\,|v|\cos\alpha\qquad\cos\alpha=\frac{u\cdot v}{|u|\,|v|}\]</div>
<ul><li>\(u\cdot u=|u|^2\).</li><li>\(u\perp v\iff u\cdot v=0\).</li><li>Proyección de \(u\) sobre \(v\): \(\dfrac{u\cdot v}{|v|}\).</li></ul>'''),
        ('Producto vectorial', r'''<div class="eqd">\[u\times v=\begin{vmatrix}\vec i&\vec j&\vec k\\u_1&u_2&u_3\\v_1&v_2&v_3\end{vmatrix}=(u_2v_3-u_3v_2,\ u_3v_1-u_1v_3,\ u_1v_2-u_2v_1)\]</div>
<ul><li>Es perpendicular a \(u\) y a \(v\) (sirve para obtener el <b>vector normal</b> de un plano).</li><li>\(|u\times v|=|u||v|\sin\alpha\) = área del paralelogramo.</li><li>\(v\times u=-(u\times v)\): no es conmutativo. Y \(u\times v=0\iff u\parallel v\).</li></ul>
<div class="box trap"><b>Cuidado</b> La segunda componente lleva el signo cambiado al desarrollar por la primera fila: es la causa del error más frecuente.</div>'''),
        ('Producto mixto', r'''<div class="eqd">\[[u,v,w]=u\cdot(v\times w)=\begin{vmatrix}u_1&u_2&u_3\\v_1&v_2&v_3\\w_1&w_2&w_3\end{vmatrix}\]</div>
<p>\(|[u,v,w]|\) es el volumen del paralelepípedo; el del tetraedro es \(\frac16|[u,v,w]|\). Si vale 0, los vectores son coplanarios (y cuatro puntos \(A,B,C,D\) están en un mismo plano si \([\overrightarrow{AB},\overrightarrow{AC},\overrightarrow{AD}]=0\)).</p>
<div class="box key"><b>Idea clave</b> Escalar → ángulos y perpendicularidad. Vectorial → áreas y normales. Mixto → volúmenes y coplanariedad.</div>'''),
    ],
    reel='m2-t4-vectorial', sim=('vec3', 'Tres productos con dos vectores', 'Cambia las coordenadas de u y v: el simulador da u·v, el ángulo, u × v y el área, y comprueba que u × v es perpendicular a los dos.'),
    ejemplos=[
        dict(t='Área de un triángulo', enun=r'Halla el área del triángulo de vértices \(A(1,0,0)\), \(B(0,2,0)\) y \(C(0,0,3)\).',
             sol=r'''<p>\(\overrightarrow{AB}=(-1,2,0)\), \(\overrightarrow{AC}=(-1,0,3)\).</p>
<p>\(\overrightarrow{AB}\times\overrightarrow{AC}=(2\cdot3-0\cdot0,\ 0\cdot(-1)-(-1)\cdot3,\ (-1)\cdot0-2\cdot(-1))=(6,3,2)\), de módulo \(\sqrt{36+9+4}=7\).</p>
<p class="sol-ok">Área \(=\frac72=3{,}5\) u².</p>'''),
        dict(t='Ángulo y proyección', enun=r'Con \(u=(1,2,-1)\) y \(v=(2,0,1)\), calcula el ángulo que forman y la proyección de \(u\) sobre \(v\).',
             sol=r'''<p>\(u\cdot v=2+0-1=1\); \(|u|=\sqrt6\), \(|v|=\sqrt5\).</p><p>\(\cos\alpha=\dfrac{1}{\sqrt{30}}\approx0{,}1826\Rightarrow\alpha\approx79{,}48^\circ\).</p>
<p class="sol-ok">Ángulo ≈ 79,48°. Proyección de \(u\) sobre \(v\): \(\frac{1}{\sqrt5}\approx0{,}447\).</p>'''),
        dict(t='Volumen de un tetraedro', enun=r'¿Están en el mismo plano \(A(1,0,2)\), \(B(2,1,3)\), \(C(0,2,1)\) y \(D(3,3,6)\)? Si no, halla el volumen del tetraedro.',
             sol=r'''<p>\(\overrightarrow{AB}=(1,1,1)\), \(\overrightarrow{AC}=(-1,2,-1)\), \(\overrightarrow{AD}=(2,3,4)\).</p>
<p>\([\overrightarrow{AB},\overrightarrow{AC},\overrightarrow{AD}]=\begin{vmatrix}1&1&1\\-1&2&-1\\2&3&4\end{vmatrix}=1(8+3)-1(-4+2)+1(-3-4)=6\neq0\).</p>
<p class="sol-ok">No son coplanarios. Volumen \(=\frac{6}{6}=1\) u³.</p>'''),
    ],
    test=[
        dict(q='Si \\(u\\cdot v=0\\) con \\(u,v\\) no nulos, entonces…', o=[
            ('Son perpendiculares', True, 'Porque \\(\\cos\\alpha=0\\Rightarrow\\alpha=90^\\circ\\).'),
            ('Son paralelos', False, 'Paralelos es \\(u\\times v=0\\), no \\(u\\cdot v=0\\).'),
            ('Uno de los dos es nulo', False, 'El enunciado dice que no lo son; el producto se anula por el ángulo.'),
            ('Tienen el mismo módulo', False, 'El producto escalar nulo no dice nada del tamaño.')]),
        dict(q='¿Qué mide \\(|u\\times v|\\)?', o=[
            ('El área del paralelogramo formado por \\(u\\) y \\(v\\)', True, 'Es \\(|u||v|\\sin\\alpha\\): base por altura.'),
            ('El volumen del paralelepípedo', False, 'Eso lo da el producto mixto de tres vectores.'),
            ('El ángulo entre ellos', False, 'El ángulo se saca más fácil con el producto escalar.'),
            ('El área del triángulo', False, 'El triángulo es la mitad: \\(\\tfrac12|u\\times v|\\).')]),
        dict(q='Tres vectores con producto mixto 0 son…', o=[
            ('Coplanarios', True, 'El paralelepípedo se aplasta: volumen 0.'),
            ('Perpendiculares dos a dos', False, 'Tres vectores perpendiculares dos a dos dan el volumen máximo, nunca 0 (si no son nulos).'),
            ('Paralelos los tres', False, 'Pueden serlo, pero basta con que estén en un plano.'),
            ('Unitarios', False, 'El módulo no influye en que el volumen sea 0.')]),
        dict(q='\\((1,0,0)\\times(0,1,0)\\) es…', o=[
            ('\\((0,0,1)\\)', True, '\\(\\vec i\\times\\vec j=\\vec k\\): regla de la mano derecha.'),
            ('\\((0,0,-1)\\)', False, 'Ese es \\(\\vec j\\times\\vec i\\): el orden cambia el signo.'),
            ('0', False, 'El resultado del producto vectorial es un vector, y aquí no es nulo.'),
            ('\\((1,1,0)\\)', False, 'Eso es la suma, no el producto vectorial.')]),
    ],
    trucos=['Para calcular \\(u\\times v\\), escribe \\(u\\) y \\(v\\) dos veces seguidas y haz «aspas» saltando la columna de la componente que buscas.',
            'Comprueba tu \\(u\\times v\\) haciendo el producto escalar con \\(u\\): tiene que dar 0.',
            'Área de triángulo y volumen de tetraedro: no olvides el \\(\\tfrac12\\) y el \\(\\tfrac16\\).'],
    errores=['Signo de la segunda componente del producto vectorial.', 'Dar el área del triángulo sin dividir entre 2.', 'Confundir «producto escalar 0» (perpendiculares) con «producto vectorial 0» (paralelos).'],
    videos=[('6ABR37--Yr4', 'Producto escalar y vectorial de dos vectores', 'unicoos'),
            ('4Vkh09tk3rs', 'Producto mixto: fórmula, propiedades y volumen del tetraedro', 'profesor10demates')],
    mas=r'''<p>En Física de 2.º y en la universidad, el producto vectorial está en todas partes: el momento de una fuerza \(\vec M=\vec r\times\vec F\), la fuerza de Lorentz sobre una carga \(\vec F=q\,\vec v\times\vec B\) o el momento angular. El producto escalar aparece en el trabajo \(W=\vec F\cdot\Delta\vec r\). Y en informática gráfica se usa el vectorial para saber hacia dónde mira cada triángulo de un modelo 3D.</p>''',
)
