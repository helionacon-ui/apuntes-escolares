from svgs import *
from ._fig import tabla


def figs():
    P = Plot(400, 300, (-1, 7), (-1, 7), pad=34)
    P.axes(xt=[1, 2, 3, 4, 5, 6], yt=[1, 2, 3, 4, 5, 6], xl='x', yl='y')
    P.curve(lambda x: 6 - x, -0.5, 6.8, c=AC); P.curve(lambda x: (x + 3) / 2, -0.8, 6.8, c=C4)
    P.dot(3, 3, C6, 6, label='(3, 3)', dx=8, dy=-8)
    P.label(0.6, 6.3, 'x + y = 6', AC, 13, 'start'); P.label(6.8, 5.2, 'x − 2y = −3', C4, 13, 'end')
    f1 = P.render('Dos rectas que se cortan en (3, 3): sistema compatible determinado')
    rows = [('Compatible determinado', 'una solución: rectas secantes', C6), ('Compatible indeterminado', 'infinitas: rectas coincidentes', C3), ('Incompatible', 'ninguna: rectas paralelas', C4)]
    f2 = tabla(rows, x2=200, size=13, label='Tipos de sistemas lineales')
    return [('Interpretación gráfica', f1, 'Cada ecuación lineal con dos incógnitas es una recta; la solución es el punto de corte.'),
            ('Tipos de sistemas', f2, 'El método de Gauss lo detecta: una fila 0 = 0 o una fila 0 = k.')]


T = dict(
    n=4, id='ecuaciones', titulo='Ecuaciones y sistemas', bloque='Álgebra', saberes=['C2'],
    objetivo='Plantear y resolver ecuaciones de distintos tipos y sistemas lineales de hasta tres incógnitas con el método de Gauss, interpretando la solución en el contexto del problema.',
    flash=[
        r'Segundo grado: \(x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}\); \(\Delta<0\): sin soluciones reales.',
        'Irracionales y logarítmicas: comprobar siempre las soluciones.',
        'Exponenciales: igualar bases o tomar logaritmos.',
        'Gauss: escalonar haciendo ceros y despejar de abajo arriba.',
        'Plantear: elige incógnitas, traduce cada frase a una ecuación, resuelve y comprueba.',
    ],
    cero=[
        'Una ecuación es una igualdad con una incógnita que hay que descubrir.',
        'Un sistema son varias ecuaciones que se cumplen a la vez.',
        'Muchos problemas de dinero, mezclas o repartos se resuelven planteando un sistema.',
    ],
    fondo=[
        ('Ecuaciones de una incógnita', r'''<p>Las de <b>segundo grado</b> se resuelven con la fórmula; las <b>bicuadradas</b>, con el cambio \(t=x^2\); las de grado mayor, factorizando con Ruffini. Las <b>racionales</b> se multiplican por el mínimo común múltiplo (descartando soluciones que anulen denominadores) y las <b>irracionales</b> se resuelven aislando la raíz y elevando al cuadrado, comprobando al final. Las <b>exponenciales</b> aparecen en problemas de crecimiento: una población de 5000 habitantes que crece un 2 % anual tarda \(\frac{\ln 2}{\ln1{,}02}\approx35\) años en duplicarse.</p>'''),
        ('Sistemas lineales', r'''<p>Con dos incógnitas se usan sustitución, igualación o reducción. Gráficamente, cada ecuación es una recta y la solución es su punto de corte. Con tres incógnitas, el <b>método de Gauss</b>: se ordenan las ecuaciones, se hacen ceros debajo de la primera incógnita y luego de la segunda, y se despeja de abajo arriba. Si aparece \(0=0\), el sistema es indeterminado (infinitas soluciones, que se expresan con un parámetro); si aparece \(0=k\neq0\), es incompatible.</p>'''),
        ('Plantear problemas', r'''<p>Ejemplo: en una tienda de Murcia, 2 camisetas y 3 gorras cuestan 54 €, y 3 camisetas y 1 gorra, 46 €. Con \(c\) y \(g\): \(2c+3g=54\), \(3c+g=46\). De la segunda, \(g=46-3c\); sustituyendo, \(2c+138-9c=54\Rightarrow c=12\), \(g=10\). Siempre hay que comprobar que la solución tiene sentido (precios positivos, personas enteras…).</p>'''),
        ('Sistemas no lineales', r'''<p>Si alguna ecuación no es lineal (por ejemplo \(xy=12\) y \(x+y=7\)), se despeja una incógnita en la más sencilla y se sustituye: \(x(7-x)=12\Rightarrow x^2-7x+12=0\Rightarrow x=3\) o \(x=4\). Gráficamente son cortes entre curvas.</p>
<div class="box trap"><b>Cuidado</b> En Gauss, cuando hagas una operación con una fila, aplícala a toda la fila, incluido el término independiente.</div>'''),
    ],
    reel='c1-t4-sistemas', sim=('sistema2', 'Sistema de dos ecuaciones', 'Mueve los coeficientes de dos rectas: verás si se cortan, son paralelas o coinciden, y la solución del sistema.'),
    ejemplos=[
        dict(t='Problema', enun='Dos camisetas y tres gorras cuestan 54 €; tres camisetas y una gorra, 46 €. ¿Cuánto cuesta cada cosa?',
             sol=r'''<p>\(2c+3g=54\), \(3c+g=46\Rightarrow g=46-3c\Rightarrow2c+3(46-3c)=54\Rightarrow-7c=-84\).</p><p class="sol-ok">Camiseta 12 €, gorra 10 €.</p>'''),
        dict(t='Gauss', enun=r'Resuelve \(\begin{cases}x+y+z=10\\x-y+2z=9\\2x+y-z=2\end{cases}\)',
             sol=r'''<p>\(F_2-F_1\): \(-2y+z=-1\). \(F_3-2F_1\): \(-y-3z=-18\).</p><p>Para eliminar \(y\): \(2\cdot(-y-3z)-(-2y+z)\Rightarrow-7z=-36+1=-35\Rightarrow z=5\). Luego \(-2y+5=-1\Rightarrow y=3\), y \(x=10-3-5=2\).</p><p class="sol-ok">\((x,y,z)=(2,3,5)\). Comprobación: \(2-3+10=9\) ✓, \(4+3-5=2\) ✓.</p>'''),
        dict(t='Exponencial', enun='Una población de 5000 habitantes crece un 2 % anual. ¿Cuándo llegará a 8000?',
             sol=r'''<p>\(5000\cdot1{,}02^t=8000\Rightarrow1{,}02^t=1{,}6\Rightarrow t=\frac{\ln1{,}6}{\ln1{,}02}\approx23{,}7\).</p><p class="sol-ok">A los 24 años, aproximadamente.</p>'''),
    ],
    test=[
        dict(q=r'\(x^4-5x^2+4=0\) tiene…', o=[('4 soluciones: ±1, ±2', True, 't = 1 o t = 4.'), ('2 soluciones', False, 'Cada t positivo da dos x.'), ('ninguna', False, 'No.'), ('solo 1 y 4', False, 'Son valores de t.')]),
        dict(q='En Gauss aparece 0 = 0 en la última fila (3 incógnitas). El sistema…', o=[('es compatible indeterminado', True, 'Queda una incógnita libre.'), ('es incompatible', False, 'Sería 0 = k.'), ('tiene una solución', False, 'No.'), ('no se puede saber', False, 'Sí se puede.')]),
        dict(q='Dos rectas paralelas distintas representan un sistema…', o=[('incompatible', True, 'No se cortan.'), ('determinado', False, 'No.'), ('indeterminado', False, 'Eso son coincidentes.'), ('homogéneo', False, 'No.')]),
        dict(q=r'\(3^{x}=81\) tiene solución…', o=[('4', True, r'\(3^4=81\).'), ('27', False, 'No.'), ('3', False, r'\(3^3=27\).'), (r'\(\frac{81}{3}\)', False, 'No.')]),
    ],
    trucos=['Comprueba la solución en todas las ecuaciones originales.', 'En Gauss, pon primero la ecuación con coeficiente 1 en x.', 'En problemas, define con palabras cada incógnita.'],
    errores=['No aplicar la operación al término independiente.', 'Olvidar soluciones negativas en las bicuadradas.', 'Dar soluciones sin sentido en el contexto (personas negativas).'],
    videos=[('x8nGAwdHpKg', 'Ecuaciones bicuadradas', 'Tus Apuntes de Matemáticas')],
    mas=r'''<p>Las hojas de cálculo resuelven sistemas grandes con la función de matrices (MINVERSA y MMULT). En 2.º de Bachillerato verás las matrices y el teorema de Rouché, que clasifica los sistemas sin resolverlos.</p>''',
)
