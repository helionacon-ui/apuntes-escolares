from svgs import *
from ._fig import tabla


def figs():
    P = Plot(400, 300, (-1, 7), (-1, 6), pad=30)
    P.axes(xt=[1, 2, 3, 4, 5, 6], yt=[1, 2, 3, 4, 5])
    P.seg(1, 1, 5, 4, AC, 3, arrow=True)
    P.seg(1, 1, 5, 1, MU, 1.5, '4 4'); P.seg(5, 1, 5, 4, MU, 1.5, '4 4')
    P.dot(1, 1, C2, 5, label='A(1, 1)', dx=-8, dy=18, anchor='middle')
    P.dot(5, 4, C4, 5, label='B(5, 4)', dx=8, dy=-8)
    P.label(3, 0.55, '4', MU, 13); P.label(5.35, 2.5, '3', MU, 13)
    P.label(2.2, 3.7, 'AB = (4, 3)', AC, 13, 'middle', True)
    P.label(2.2, 3.2, '|AB| = 5', AC, 13, 'middle')
    f1 = P.render('Vector de A(1, 1) a B(5, 4) con sus componentes')
    rows = [('Vector', 'AB = (x₂ − x₁, y₂ − y₁)', AC), ('Módulo', '|v| = √(v₁² + v₂²)', C2), ('Punto medio', '((x₁ + x₂)/2, (y₁ + y₂)/2)', C3),
            ('Explícita', 'y = mx + n', C4), ('Punto-pendiente', 'y − y₀ = m(x − x₀)', C5), ('General', 'Ax + By + C = 0', C6)]
    f2 = tabla(rows, x2=150, size=12.5, label='Vectores y ecuaciones de la recta')
    return [('Vectores', f1, 'Las componentes son lo que se avanza en horizontal y en vertical; el módulo, la longitud.'),
            ('Fórmulas', f2, 'Con un punto y una dirección (o una pendiente) queda fijada una recta.')]


T = dict(
    n=10, id='analitica', titulo='Geometría analítica', bloque='Geometría', saberes=['C1'],
    objetivo='Operar con vectores en el plano, calcular distancias y puntos medios, escribir la ecuación de una recta en sus distintas formas y estudiar la posición relativa de dos rectas.',
    flash=[
        r'\(\vec{AB}=B-A\); \(|\vec{AB}|\) es la distancia entre A y B.',
        r'Pendiente con dos puntos: \(m=\frac{y_2-y_1}{x_2-x_1}\).',
        'Rectas paralelas: misma pendiente. Perpendiculares: m · m\' = −1.',
        r'Vector director de \(y=mx+n\): \((1,m)\).',
        'Dos rectas se cortan, son paralelas o coinciden.',
    ],
    cero=[
        'Con coordenadas, cada punto del plano es una pareja de números.',
        'Un vector es una flecha: dice cuánto y hacia dónde moverse.',
        'Así, las figuras se describen con ecuaciones y se estudian con álgebra.',
    ],
    fondo=[
        ('Vectores', r'''<p>El vector de \(A(x_1,y_1)\) a \(B(x_2,y_2)\) es \(\vec{AB}=(x_2-x_1,\ y_2-y_1)\). Se suman componente a componente y se multiplican por un número multiplicando cada componente. El <b>módulo</b> \(|\vec v|=\sqrt{v_1^2+v_2^2}\) es su longitud (Pitágoras). La distancia entre A(1, 1) y B(5, 4) es \(\sqrt{16+9}=5\). El <b>punto medio</b> es la media de las coordenadas: \((3;\ 2,5)\).</p>'''),
        ('Ecuaciones de la recta', r'''<p>Una recta queda determinada por un punto y una dirección. Formas: <b>vectorial/paramétrica</b> \((x,y)=(x_0,y_0)+t(v_1,v_2)\); <b>punto-pendiente</b> \(y-y_0=m(x-x_0)\); <b>explícita</b> \(y=mx+n\); <b>general</b> \(Ax+By+C=0\). La recta que pasa por (1, 1) y (5, 4) tiene \(m=\frac34\): \(y-1=\frac34(x-1)\), o sea \(3x-4y+1=0\).</p>'''),
        ('Posiciones relativas', r'''<p>Dos rectas con distinta pendiente se <b>cortan</b> (el punto se obtiene resolviendo el sistema). Con la misma pendiente son <b>paralelas</b> o <b>coincidentes</b> (si además tienen un punto común). Son <b>perpendiculares</b> si \(m\cdot m'=-1\): la perpendicular a \(y=2x\) tiene pendiente \(-\frac12\).</p>
<div class="box trap"><b>Cuidado</b> Una recta vertical (x = 3) no tiene pendiente: su ecuación no es de la forma y = mx + n.</div>'''),
    ],
    reel='m4-t10-analitica', sim=('recta', 'Dos rectas en el plano', 'Mueve las dos rectas: verás si se cortan, son paralelas o coinciden, y el punto de corte.'),
    ejemplos=[
        dict(t='Distancia', enun=r'En un plano de Cartagena con cuadrícula de 100 m, el Teatro Romano está en (2, 1) y el puerto en (5, −3). ¿Qué distancia hay en línea recta?',
             sol=r'''<p>\(\vec v=(3,-4)\); \(|\vec v|=\sqrt{9+16}=5\) cuadros.</p><p class="sol-ok">500 m.</p>'''),
        dict(t='Recta', enun=r'Halla la recta que pasa por \((2,-1)\) y es paralela a \(y=3x+5\).',
             sol=r'''<p>Misma pendiente, 3: \(y+1=3(x-2)\).</p><p class="sol-ok">\(y=3x-7\).</p>'''),
        dict(t='Perpendicular', enun=r'Halla la perpendicular a \(2x-y+4=0\) que pasa por el origen.',
             sol=r'''<p>Pendiente de la recta: 2. Perpendicular: \(-\frac12\).</p><p class="sol-ok">\(y=-\frac12x\), es decir \(x+2y=0\).</p>'''),
    ],
    test=[
        dict(q=r'El módulo de \(\vec v=(-6,8)\) es…', o=[
            ('10', True, r'\(\sqrt{36+64}\).'),
            ('2', False, 'No se suman las componentes.'),
            ('14', False, 'No.'),
            (r'\(\sqrt{28}\)', False, 'Los cuadrados son positivos.')]),
        dict(q='La pendiente de la recta que pasa por (0, 2) y (4, 0) es…', o=[
            ('−1/2', True, r'\(\frac{0-2}{4-0}\).'),
            ('2', False, 'Es la ordenada en el origen.'),
            ('−2', False, 'Está invertida.'),
            ('1/2', False, 'Ojo con el signo.')]),
        dict(q=r'Las rectas \(y=2x+1\) e \(y=2x-3\) son…', o=[
            ('paralelas', True, 'Misma pendiente, distinta ordenada.'),
            ('perpendiculares', False, 'Haría falta m·m\' = −1.'),
            ('coincidentes', False, 'Tienen distinta ordenada en el origen.'),
            ('secantes', False, 'No se cortan.')]),
        dict(q='El punto medio de A(2, 6) y B(8, −2) es…', o=[
            ('(5, 2)', True, 'Media de las coordenadas.'),
            ('(6, −8)', False, 'Eso es el vector AB.'),
            ('(10, 4)', False, 'Falta dividir entre 2.'),
            ('(3, 4)', False, 'No.')]),
    ],
    trucos=['Dibuja siempre los puntos: la pendiente debe tener el signo que se ve.', 'Para la perpendicular, da la vuelta a la pendiente y cámbiale el signo.', 'Comprueba que los puntos cumplen la ecuación.'],
    errores=['Restar las coordenadas en orden distinto arriba y abajo.', 'Olvidar la raíz al calcular el módulo.', 'Usar m\' = 1/m para la perpendicular sin cambiar el signo.'],
    videos=[('gY_n-MJU_xY', 'Ecuaciones de la recta: vectorial, paramétricas, continua y general (4.º ESO)', 'Ana Romero Girón')],
    mas=r'''<p>Los mapas digitales usan coordenadas y vectores para calcular rutas. Abre un mapa de tu barrio con cuadrícula y estima distancias en línea recta con la fórmula; compáralas con la distancia por calle.</p>''',
)
