from svgs import *
from ._fig import tabla
import math


def figs():
    P = Plot(420, 300, (-4, 5), (-2, 6), pad=34)
    P.axes(xt=[-3, -2, -1, 1, 2, 3, 4], yt=[-1, 1, 2, 3, 4, 5], xl='x', yl='y')
    P.curve(lambda x: x * x, -2.4, 2.4, c=MU, w=2, dash='5 4')
    P.curve(lambda x: (x - 2) ** 2 + 1, -0.3, 4.3, c=AC)
    P.seg(0, 0, 2, 1, C4, 2.5, arrow=True)
    P.label(-2.6, 5.6, 'y = x²', MU, 13, 'end'); P.label(4.9, 0.4, 'y = (x − 2)² + 1', AC, 13, 'end')
    f1 = P.render('Traslación de la parábola y = x² dos unidades a la derecha y una hacia arriba')
    rows = [('f(x) + k', 'sube k (baja si k < 0)', AC), ('f(x − h)', 'se desplaza h a la derecha', C2), ('−f(x)', 'simetría respecto al eje X', C3),
            ('f(−x)', 'simetría respecto al eje Y', C4), ('k·f(x)', 'estira verticalmente', C5), ('f(k·x)', 'comprime horizontalmente (k > 1)', C6)]
    f2 = tabla(rows, x2=104, size=13, label='Transformaciones de funciones')
    return [('Trasladar una gráfica', f1, 'Conocida la gráfica de x², se dibujan todas sus traslaciones sin hacer tabla.'),
            ('Transformaciones', f2, 'Lo que pasa dentro del paréntesis afecta al eje X, y al revés de lo que parece.')]


T = dict(
    n=9, id='funciones', titulo='Funciones elementales', bloque='Análisis', saberes=['D2', 'B2'],
    objetivo='Calcular dominios y recorridos, reconocer y dibujar las funciones elementales (polinómicas, racionales, irracionales, exponenciales, logarítmicas, trigonométricas y a trozos), aplicar transformaciones y componer e invertir funciones.',
    flash=[
        'Dominio: racionales → denominador ≠ 0; raíz de índice par → radicando ≥ 0; logaritmo → argumento > 0.',
        r'\(f(x-h)+k\): trasladar \(h\) a la derecha y \(k\) arriba.',
        r'Composición \((g\circ f)(x)=g(f(x))\): primero \(f\), luego \(g\).',
        r'Inversa: \(f^{-1}(f(x))=x\); su gráfica es simétrica respecto de \(y=x\).',
        r'\(a^x\) y \(\log_a x\) son inversas: crecen si \(a>1\), decrecen si \(0<a<1\).',
    ],
    cero=[
        'Una función asocia a cada número x un único número y = f(x).',
        'El dominio son los x que se pueden usar; el recorrido, los y que salen.',
        'Cada familia de funciones tiene una forma de gráfica característica: rectas, parábolas, hipérbolas, exponenciales…',
    ],
    fondo=[
        ('Dominio, recorrido y propiedades', r'''<p>El <b>dominio</b> se calcula quitando los valores problemáticos: \(f(x)=\frac{\sqrt{x+2}}{x-3}\) exige \(x\ge-2\) y \(x\neq3\): \([-2,3)\cup(3,\infty)\). Una función es <b>par</b> si \(f(-x)=f(x)\) (simétrica respecto al eje Y, como \(x^2\)) e <b>impar</b> si \(f(-x)=-f(x)\) (simétrica respecto al origen, como \(x^3\)). Es <b>periódica</b> si se repite: \(\mathrm{sen}\,x\) tiene periodo \(2\pi\). También se estudian cortes con los ejes, monotonía y extremos a simple vista.</p>'''),
        ('Familias de funciones', r'''<p><b>Lineales y cuadráticas</b>: rectas y parábolas (vértice en \(x=-\frac b{2a}\)). <b>Proporcionalidad inversa</b> \(y=\frac kx\) y sus traslaciones \(y=\frac{k}{x-a}+b\): hipérbolas con asíntotas \(x=a\), \(y=b\). <b>Raíz</b> \(y=\sqrt x\). <b>Exponencial</b> \(y=a^x\): siempre positiva, crece muy deprisa si \(a>1\) (población, interés compuesto) o decae si \(0<a<1\) (desintegración). <b>Logarítmica</b> \(y=\log_a x\): solo para \(x>0\), crece lentamente. <b>Trigonométricas</b>: \(\mathrm{sen}\,x\), \(\cos x\) (periodo \(2\pi\), entre −1 y 1) y \(\tan x\). <b>A trozos</b>: distinta fórmula en cada intervalo, como las tarifas de agua por tramos de consumo.</p>'''),
        ('Transformaciones', r'''<p>A partir de la gráfica de \(f\) se obtienen otras: \(f(x)+k\) la sube \(k\) unidades; \(f(x-h)\) la desplaza \(h\) a la derecha; \(-f(x)\) la refleja en el eje X; \(f(-x)\), en el eje Y; \(k\,f(x)\) la estira verticalmente; \(|f(x)|\) refleja hacia arriba las partes negativas.</p>'''),
        ('Composición e inversa', r'''<p>La <b>composición</b> \(g\circ f\) aplica primero \(f\) y luego \(g\): si \(f(x)=x^2\) y \(g(x)=x+1\), \((g\circ f)(x)=x^2+1\) pero \((f\circ g)(x)=(x+1)^2\): el orden importa. La <b>inversa</b> deshace lo que hace \(f\): se despeja \(x\) en \(y=f(x)\) y se intercambian las letras. Para \(f(x)=2x+3\): \(x=\frac{y-3}2\Rightarrow f^{-1}(x)=\frac{x-3}2\). Solo tienen inversa las funciones inyectivas (cada \(y\) viene de un solo \(x\)).</p>
<div class="box trap"><b>Cuidado</b> \(f(x-2)\) se desplaza a la <b>derecha</b>, no a la izquierda.</div>'''),
    ],
    reel='m1-t9-funciones', sim=('transforma', 'Transforma una función', 'Elige una función base y mueve los parámetros a, h y k de y = a·f(x − h) + k: verás cómo se traslada, estira o refleja la gráfica.'),
    ejemplos=[
        dict(t='Dominio', enun=r'Calcula el dominio de \(f(x)=\ln(4-x^2)\).',
             sol=r'''<p>\(4-x^2>0\Rightarrow x^2<4\Rightarrow-2<x<2\).</p><p class="sol-ok">\(\mathrm{Dom}\,f=(-2,2)\).</p>'''),
        dict(t='Inversa', enun=r'Halla la inversa de \(f(x)=\frac{x+1}{x-2}\).',
             sol=r'''<p>\(y(x-2)=x+1\Rightarrow yx-x=2y+1\Rightarrow x=\frac{2y+1}{y-1}\).</p><p class="sol-ok">\(f^{-1}(x)=\frac{2x+1}{x-1}\).</p>'''),
        dict(t='A trozos', enun=r'Una tarifa de agua cobra 0,8 €/m³ hasta 10 m³ y 1,5 €/m³ el exceso. Escribe la función del coste y calcula el de 16 m³.',
             sol=r'''<p>\(C(x)=\begin{cases}0{,}8x & 0\le x\le10\\ 8+1{,}5(x-10) & x>10\end{cases}\)</p><p class="sol-ok">\(C(16)=8+1{,}5\cdot6=17\) €.</p>'''),
    ],
    test=[
        dict(q=r'El dominio de \(\frac{1}{x^2-1}\) es…', o=[(r'\(\mathbb R\setminus\{-1,1\}\)', True, r'\(x^2-1\neq0\).'), (r'\(\mathbb R\setminus\{1\}\)', False, 'Falta −1.'), (r'\((-1,1)\)', False, 'No.'), (r'\(\mathbb R\)', False, 'Hay ceros en el denominador.')]),
        dict(q=r'\(y=2^{x}\) e \(y=\log_2x\) son…', o=[('inversas', True, 'Simétricas respecto de y = x.'), ('iguales', False, 'No.'), ('pares', False, 'No.'), ('opuestas', False, 'No.')]),
        dict(q=r'La gráfica de \(f(x+3)\) se obtiene desplazando \(f\)…', o=[('3 a la izquierda', True, r'\(x+3=x-(-3)\).'), ('3 a la derecha', False, 'Al revés.'), ('3 arriba', False, 'Eso es f(x) + 3.'), ('3 abajo', False, 'No.')]),
        dict(q=r'\(f(x)=x^3-x\) es…', o=[('impar', True, r'\(f(-x)=-f(x)\).'), ('par', False, 'No.'), ('periódica', False, 'No.'), ('ni par ni impar', False, 'Comprueba f(−x).')]),
    ],
    trucos=['Para el dominio, apunta todas las condiciones y luego intersecta.', 'Comprueba la inversa: f(f⁻¹(2)) debe dar 2.', 'Usa las transformaciones para dibujar sin tabla.'],
    errores=['Olvidar el igual en raíces (≥ 0) o ponerlo en logaritmos (> 0).', 'Componer en el orden equivocado.', 'Desplazar al revés.'],
    videos=[('Sz-D2UGqz1w', 'Funciones elementales de 1.º de Bachillerato', 'Profe Mates en Pijama')],
    mas=r'''<p>Las funciones exponenciales describen fenómenos como el crecimiento de bacterias, la carga de un condensador o el enfriamiento de un café. Investiga con una hoja de cálculo qué función se ajusta mejor a la población de la Región de Murcia en los últimos 50 años.</p>''',
)
