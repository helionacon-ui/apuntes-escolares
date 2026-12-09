from svgs import *
from ._fig import tabla
import math


def figs():
    P = Plot(420, 280, (-6, 6), (-4, 4), pad=30)
    P.axes(xt=[-5, -4, -3, 3, 4, 5], yt=[-3, 3], xl='x', yl='y', grid=False)
    P.curve(lambda x: 3 * math.sqrt(max(0, 1 - x * x / 25)), -5, 5, c=AC); P.curve(lambda x: -3 * math.sqrt(max(0, 1 - x * x / 25)), -5, 5, c=AC)
    P.dot(-4, 0, C4, 5, label='F′', dx=-6, dy=-10); P.dot(4, 0, C4, 5, label='F', dx=-2, dy=-10)
    px, py = 3, 2.4
    P.dot(px, py, C6, 5, label='P', dx=6, dy=-6); P.seg(-4, 0, px, py, C6, 1.8, '5 4'); P.seg(4, 0, px, py, C6, 1.8, '5 4')
    P.label(0, -3.6, 'PF + PF′ = 2a = 10', C6, 13)
    f1 = P.render('Elipse x²/25 + y²/9 = 1 con focos en (±4, 0)')
    rows = [('Circunferencia', '(x − a)² + (y − b)² = r²', AC), ('Elipse', 'x²/a² + y²/b² = 1 ; a² = b² + c²', C2),
            ('Hipérbola', 'x²/a² − y²/b² = 1 ; c² = a² + b²', C3), ('Parábola', 'y² = 2px ; foco (p/2, 0), directriz x = −p/2', C4),
            ('Excentricidad', 'e = c/a : 0 círculo, <1 elipse, >1 hipérbola', C6)]
    f2 = tabla(rows, x2=136, size=12.5, label='Ecuaciones reducidas de las cónicas')
    return [('La elipse', f1, 'Suma de distancias a los focos constante: así se dibuja con una cuerda y dos chinchetas.'),
            ('Ecuaciones de las cónicas', f2, 'Centradas en el origen y con los ejes como ejes de simetría.')]


T = dict(
    n=8, id='conicas', titulo='Lugares geométricos y cónicas', bloque='Geometría', saberes=['C2', 'C3'],
    objetivo='Obtener la ecuación de un lugar geométrico, reconocer circunferencia, elipse, hipérbola y parábola, y calcular sus elementos (centro, radio, focos, semiejes, excentricidad, asíntotas).',
    flash=[
        r'Circunferencia: \((x-a)^2+(y-b)^2=r^2\).',
        r"Elipse: \(PF+PF'=2a\); \(\frac{x^2}{a^2}+\frac{y^2}{b^2}=1\), \(a^2=b^2+c^2\).",
        r"Hipérbola: \(|PF-PF'|=2a\); \(\frac{x^2}{a^2}-\frac{y^2}{b^2}=1\), \(c^2=a^2+b^2\), asíntotas \(y=\pm\frac bax\).",
        r'Parábola: \(PF=d(P,\text{directriz})\); \(y^2=2px\).',
        r'Excentricidad \(e=\frac ca\).',
    ],
    cero=[
        'Un lugar geométrico es el conjunto de puntos que cumplen una condición, por ejemplo estar a 3 cm de un punto (una circunferencia).',
        'Las cónicas salen al cortar un cono con un plano: circunferencia, elipse, parábola e hipérbola.',
        'Las órbitas de los planetas son elipses y la trayectoria de un balón es casi una parábola.',
    ],
    fondo=[
        ('Lugares geométricos', r'''<p>Para hallar la ecuación de un lugar se toma un punto genérico \(P(x,y)\), se escribe la condición con distancias y se simplifica. La <b>mediatriz</b> de \(A(1,0)\) y \(B(5,2)\): \(d(P,A)=d(P,B)\Rightarrow(x-1)^2+y^2=(x-5)^2+(y-2)^2\Rightarrow8x+4y-28=0\Rightarrow2x+y-7=0\).</p>'''),
        ('Circunferencia', r'''<p>Puntos a distancia \(r\) del centro \(C(a,b)\): \((x-a)^2+(y-b)^2=r^2\). Desarrollada: \(x^2+y^2+Dx+Ey+F=0\), con centro \(\left(-\frac D2,-\frac E2\right)\) y \(r=\sqrt{\frac{D^2}4+\frac{E^2}4-F}\). Una recta es tangente, secante o exterior según que su distancia al centro sea igual, menor o mayor que \(r\).</p>'''),
        ('Elipse e hipérbola', r'''<p>La <b>elipse</b> es el lugar de puntos cuya suma de distancias a dos focos \(F,F'\) es constante, \(2a\). Con centro en el origen y focos \((\pm c,0)\): \(\frac{x^2}{a^2}+\frac{y^2}{b^2}=1\), \(a^2=b^2+c^2\). Cuanto más cerca de 0 está \(e=c/a\), más redonda. La <b>hipérbola</b> es el lugar donde la <b>diferencia</b> de distancias es constante: \(\frac{x^2}{a^2}-\frac{y^2}{b^2}=1\), \(c^2=a^2+b^2\), con dos ramas que se acercan a las asíntotas \(y=\pm\frac bax\).</p>'''),
        ('Parábola', r'''<p>Puntos que equidistan de un foco y de una recta (directriz). Con vértice en el origen, foco \(\left(\frac p2,0\right)\) y directriz \(x=-\frac p2\): \(y^2=2px\). Las antenas parabólicas y los faros usan su propiedad: los rayos paralelos al eje se reflejan hacia el foco. La elipse también tiene propiedad reflectora: un sonido emitido en un foco se concentra en el otro (salas de los susurros).</p>
<div class="box trap"><b>Cuidado</b> En la elipse \(a^2=b^2+c^2\); en la hipérbola \(c^2=a^2+b^2\). No las mezcles.</div>'''),
    ],
    reel='m1-t8-conicas', sim=('conica', 'Explora las cónicas', 'Elige el tipo de cónica y mueve sus parámetros: verás la curva, los focos, la excentricidad y, en la hipérbola, las asíntotas.'),
    ejemplos=[
        dict(t='Circunferencia', enun=r'Halla el centro y el radio de \(x^2+y^2-6x+4y-12=0\).',
             sol=r'''<p>Completando cuadrados: \((x-3)^2-9+(y+2)^2-4-12=0\Rightarrow(x-3)^2+(y+2)^2=25\).</p><p class="sol-ok">Centro \((3,-2)\), radio 5.</p>'''),
        dict(t='Elipse', enun=r'Una elipse tiene focos \((\pm4,0)\) y eje mayor 10. Halla su ecuación y su excentricidad.',
             sol=r'''<p>\(2a=10\Rightarrow a=5\); \(c=4\); \(b^2=25-16=9\).</p><p class="sol-ok">\(\frac{x^2}{25}+\frac{y^2}{9}=1\); \(e=\frac45=0{,}8\).</p>'''),
        dict(t='Hipérbola', enun=r'Halla focos, excentricidad y asíntotas de \(\frac{x^2}{16}-\frac{y^2}{9}=1\).',
             sol=r'''<p>\(a=4\), \(b=3\), \(c=\sqrt{16+9}=5\).</p><p class="sol-ok">Focos \((\pm5,0)\), \(e=\frac54\), asíntotas \(y=\pm\frac34x\).</p>'''),
    ],
    test=[
        dict(q=r'\(\frac{x^2}{9}+\frac{y^2}{4}=1\) es…', o=[('una elipse', True, 'Suma de cuadrados con denominadores distintos.'), ('una circunferencia', False, 'Denominadores distintos.'), ('una hipérbola', False, 'Habría una resta.'), ('una parábola', False, 'Habría un término lineal.')]),
        dict(q='La excentricidad de una circunferencia es…', o=[('0', True, 'Focos en el centro: c = 0.'), ('1', False, 'Es la de la parábola.'), ('mayor que 1', False, 'Hipérbola.'), ('el radio', False, 'No.')]),
        dict(q=r'El radio de \(x^2+y^2=49\) es…', o=[('7', True, r'\(r^2=49\).'), ('49', False, 'Es r².'), ('24,5', False, 'No.'), (r'\(\sqrt7\)', False, 'No.')]),
        dict(q='Los rayos paralelos al eje de un espejo parabólico se reflejan…', o=[('hacia el foco', True, 'Propiedad reflectora.'), ('hacia el vértice', False, 'No.'), ('paralelos', False, 'No.'), ('hacia la directriz', False, 'No.')]),
    ],
    trucos=['Completa cuadrados para pasar de la ecuación desarrollada a la reducida.', 'Mira los signos: suma → elipse, resta → hipérbola, un solo cuadrado → parábola.', 'Dibuja siempre los semiejes antes de calcular focos.'],
    errores=['Confundir a² = b² + c² con c² = a² + b².', 'Dar r² como radio.', 'Olvidar las asíntotas de la hipérbola.'],
    videos=[('UZGZBMoGvvU', '¿Qué son las cónicas?', 'Matemáticas MOZ')],
    mas=r'''<p>Kepler descubrió que los planetas giran en elipses con el Sol en un foco. Comprueba con GeoGebra la construcción del jardinero: fija dos puntos, ata una cuerda más larga que su distancia y mueve un lápiz tensándola.</p>''',
)
