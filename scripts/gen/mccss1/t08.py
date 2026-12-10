from svgs import *
from ._fig import tabla


def figs():
    P = Plot(430, 300, (0, 55), (-200, 700), pad=40)
    P.axes(xt=[10, 20, 30, 40, 50], yt=[-200, 200, 400, 600], xl='x', yl='€')
    B = lambda x: -0.5 * x * x + 40 * x - 200
    P.curve(B, 0, 52, c=AC)
    P.dot(40, B(40), C4, 6, label='máximo (40, 600)', dx=-40, dy=-12)
    P.seg(28, B(40), 52, B(40), C4, 2, '5 4')
    P.label(30, -120, 'B′(40) = 0 : tangente horizontal', C4, 12.5)
    f1 = P.render('Beneficio B(x) = −0,5x² + 40x − 200 con máximo en x = 40')
    rows = [('Constante', '0', AC), ('xⁿ', 'n·xⁿ⁻¹', C2), ('k·f', 'k·f′', C3), ('f ± g', 'f′ ± g′', C4), ('eˣ ; ln x', 'eˣ ; 1/x', C5),
            ('f·g', 'f′g + fg′', C6), ('f/g', '(f′g − fg′)/g²', AC)]
    f2 = tabla(rows, x2=110, size=13, label='Reglas de derivación')
    return [('Beneficio máximo', f1, 'En el máximo la tangente es horizontal: la derivada vale 0.'),
            ('Reglas de derivación', f2, 'Con estas reglas se derivan las funciones de coste, ingreso y beneficio.')]


T = dict(
    n=8, id='derivadas', titulo='Derivadas y aplicaciones', bloque='Funciones', saberes=['B2'],
    objetivo='Entender la derivada como tasa de variación instantánea, calcular derivadas de funciones sencillas y usarlas para hallar tangentes, intervalos de crecimiento y máximos y mínimos en problemas económicos (coste e ingreso marginal, beneficio máximo).',
    flash=[
        r"TVM \(=\frac{f(b)-f(a)}{b-a}\); \(f'(a)\) = tasa instantánea = pendiente de la tangente.",
        r"\((x^n)'=nx^{n-1}\); \((e^x)'=e^x\); \((\ln x)'=\frac1x\).",
        r"Tangente: \(y-f(a)=f'(a)(x-a)\).",
        r"\(f'>0\): crece; \(f'<0\): decrece; \(f'=0\) con cambio de signo: máximo o mínimo.",
        'Coste marginal = C′(x): coste aproximado de producir una unidad más.',
    ],
    cero=[
        'La derivada mide la rapidez con la que cambia algo en un instante.',
        'En economía, la derivada del coste dice cuánto cuesta producir una unidad más.',
        'El máximo beneficio está donde la derivada del beneficio vale 0.',
    ],
    fondo=[
        ('Tasa de variación', r'''<p>La <b>tasa de variación media</b> entre \(a\) y \(b\) es \(\frac{f(b)-f(a)}{b-a}\): si una empresa ingresaba 20 000 € en 2022 y 26 000 € en 2024, sus ingresos crecieron a 3000 €/año de media. La <b>tasa instantánea</b>, la derivada \(f'(a)\), es el límite de la media cuando el intervalo se hace muy pequeño; geométricamente, la pendiente de la recta tangente.</p>'''),
        ('Cálculo de derivadas', r'''<p>Reglas básicas: \((k)'=0\), \((x^n)'=nx^{n-1}\), \((kf)'=kf'\), \((f\pm g)'=f'\pm g'\), \((fg)'=f'g+fg'\), \(\left(\frac fg\right)'=\frac{f'g-fg'}{g^2}\), \((e^x)'=e^x\), \((\ln x)'=\frac1x\). Ejemplo: \(B(x)=-0{,}5x^2+40x-200\Rightarrow B'(x)=-x+40\).</p>'''),
        ('Crecimiento y extremos', r'''<p>Donde \(f'>0\) la función crece y donde \(f'<0\) decrece. Los máximos y mínimos relativos están donde \(f'=0\) y cambia de signo. Con \(B'(x)=-x+40\): \(B\) crece hasta \(x=40\) y decrece después; el <b>beneficio máximo</b> es \(B(40)=600\) €.</p>'''),
        ('Derivadas en economía', r'''<p>El <b>coste marginal</b> \(C'(x)\) aproxima lo que cuesta producir la unidad \(x+1\); el <b>ingreso marginal</b> \(I'(x)\), lo que aporta venderla. El beneficio \(B=I-C\) es máximo cuando \(I'(x)=C'(x)\): mientras vender una unidad más aporte más de lo que cuesta, conviene producirla.</p>
<div class="box trap"><b>Cuidado</b> \(f'(a)=0\) no basta: comprueba que la derivada cambia de signo.</div>'''),
    ],
    reel='c1-t8-derivadas', sim=('tangente', 'Tangente, monotonía y extremos', 'Arrastra el punto por la curva: verás la tangente, su pendiente y dónde crece o decrece la función. Debajo, el huerto de área máxima.'),
    ejemplos=[
        dict(t='Tangente', enun=r'Halla la tangente a \(f(x)=x^2-3x\) en \(x=1\).',
             sol=r'''<p>\(f(1)=-2\); \(f'(x)=2x-3\Rightarrow f'(1)=-1\).</p><p class="sol-ok">\(y+2=-(x-1)\), es decir, \(y=-x-1\).</p>'''),
        dict(t='Beneficio máximo', enun=r'El beneficio de vender \(x\) unidades es \(B(x)=-0{,}5x^2+40x-200\) €. ¿Cuántas unidades maximizan el beneficio y cuál es?',
             sol=r'''<p>\(B'(x)=-x+40=0\Rightarrow x=40\). \(B'>0\) antes y \(<0\) después: máximo.</p><p class="sol-ok">40 unidades; \(B(40)=-800+1600-200=600\) €.</p>'''),
        dict(t='Marginal', enun=r'Con \(C(x)=0{,}01x^2+5x+1000\), calcula el coste marginal en \(x=100\) y compáralo con \(C(101)-C(100)\).',
             sol=r'''<p>\(C'(x)=0{,}02x+5\Rightarrow C'(100)=7\) €. \(C(101)-C(100)=(102{,}01+505+1000)-(100+500+1000)=7{,}01\) €.</p><p class="sol-ok">La unidad 101 cuesta unos 7 €; la derivada lo aproxima muy bien.</p>'''),
    ],
    test=[
        dict(q=r'La derivada de \(3x^4-2x\) es…', o=[(r'\(12x^3-2\)', True, r'\(3\cdot4x^3-2\).'), (r'\(12x^3\)', False, 'Falta −2.'), (r'\(3x^3-2\)', False, 'Multiplica por 4.'), (r'\(12x^4-2\)', False, 'Baja el exponente.')]),
        dict(q='Si B′(x) > 0 en un intervalo, el beneficio…', o=[('crece', True, 'Derivada positiva.'), ('decrece', False, 'No.'), ('es máximo', False, 'No.'), ('es negativo', False, 'No tiene que ver.')]),
        dict(q='El coste marginal aproxima…', o=[('el coste de producir una unidad más', True, 'C′(x).'), ('el coste total', False, 'No.'), ('el coste fijo', False, 'No.'), ('el beneficio', False, 'No.')]),
        dict(q=r'La TVM de \(f(x)=x^2\) en \([1,3]\) es…', o=[('4', True, '(9 − 1)/2.'), ('8', False, 'Divide entre 2.'), ('2', False, 'No.'), ('6', False, 'No.')]),
    ],
    trucos=['Deriva término a término.', 'Haz la tabla de signos de la derivada.', 'Da la respuesta con unidades y en el contexto.'],
    errores=['Olvidar que la derivada de una constante es 0.', 'Dar el x del máximo sin el valor del beneficio.', 'No comprobar el cambio de signo.'],
    videos=[('MbM7Lsa61KY', 'El problema más típico de optimización', 'seletube')],
    mas=r'''<p>Los economistas marginalistas del siglo XIX (Jevons, Walras, Menger) usaron las derivadas para explicar precios y decisiones. En 2.º de Bachillerato aplicarás las derivadas a la optimización con más funciones.</p>''',
)
