from svgs import *
from ._fig import circ, pt, recta, lt, tabla, math


def figs():
    y = 130
    b = lt(20, 400, y)
    pts = [(80, 60, 50, 'A', '1.er cuadrante'), (190, 0, 60, 'B', 'en el PH'), (290, 70, -40, 'C', '2.º cuadrante'), (360, 50, 0, 'D', 'en el PV')]
    for x, cota, alej, n, t in pts:
        a2, a1 = (x, y - cota), (x, y + alej)
        b += line(x, min(a2[1], a1[1]) - 2, x, max(a2[1], a1[1]) + 2, MU, 1, '3 3')
        b += pt(*a2, n + '₂', AC, 6, -4) + pt(*a1, n + '₁', C4, 6, 14)
        b += txt(x, 250, t, FG, 11, 'middle')
    b += txt(400, y - 8, 'LT', FG, 11, 'end', True)
    f1 = svg(420, 265, b, 'Proyecciones de puntos en el sistema diédrico')
    rows = [('Cota', 'distancia al plano horizontal (PH)', AC), ('Alejamiento', 'distancia al plano vertical (PV)', C4), ('Proyección horizontal', 'subíndice 1, bajo la LT si alejamiento +', C3),
            ('Proyección vertical', 'subíndice 2, sobre la LT si cota +', C2), ('Recta', 'se define por dos puntos o por sus trazas', C5)]
    f2 = tabla(rows, x2=180, size=13, label='Elementos del sistema diédrico')
    return [('Puntos', f1, 'Las dos proyecciones de un punto están siempre en la misma perpendicular a la LT.'),
            ('Conceptos', f2, 'Cota y alejamiento sitúan un punto en el espacio.')]


T = dict(
    n=7, id='diedrico-punto', titulo='Sistemas de representación y diédrico: punto y recta', bloque='Sistemas de representación', saberes=['B1'],
    objetivo='Conocer los tipos de proyección y los sistemas de representación, y representar en el sistema diédrico puntos y rectas, sus trazas y posiciones particulares.',
    flash=[
        'Proyección cilíndrica ortogonal, cilíndrica oblicua y cónica (central).',
        'Diédrico: dos planos (PH y PV) que se cortan en la línea de tierra (LT).',
        'Punto: proyección horizontal (cota 0, alejamiento) y vertical (cota).',
        'Trazas de una recta: puntos donde corta a los planos de proyección.',
        'Rectas notables: horizontal, frontal, de punta, vertical, de perfil.',
    ],
    cero=[
        'Representar un objeto 3D en un papel 2D exige reglas: los sistemas de representación.',
        'El diédrico dibuja el objeto visto desde arriba y de frente.',
        'Cada punto del espacio tiene dos «sombras»: una en cada plano.',
    ],
    fondo=[
        ('Sistemas de representación', r'''<p>Según el tipo de proyección: <b>cilíndrica ortogonal</b> (rayos paralelos y perpendiculares al plano: diédrico, axonometría ortogonal, planos acotados), <b>cilíndrica oblicua</b> (perspectiva caballera) y <b>cónica</b> (rayos desde un punto, como el ojo). El diédrico es <b>reversible</b>: permite reconstruir el objeto; las perspectivas son más intuitivas.</p>'''),
        ('El punto en diédrico', r'''<p>Se usan el plano horizontal (PH) y el vertical (PV), que se cortan en la <b>línea de tierra</b> (LT). Al abatir el PH sobre el PV, el punto A queda representado por A₁ (proyección horizontal) y A₂ (vertical), en una misma perpendicular a la LT. La distancia de A₂ a la LT es la <b>cota</b>; la de A₁, el <b>alejamiento</b>. En el primer cuadrante, A₂ está sobre la LT y A₁ debajo.</p>'''),
        ('La recta', r'''<p>Una recta queda definida por dos puntos; sus proyecciones son r₁ y r₂. Sus <b>trazas</b> son los puntos donde corta al PH (traza horizontal, cota 0) y al PV (traza vertical, alejamiento 0). Rectas particulares: <b>horizontal</b> (r₂ paralela a la LT), <b>frontal</b> (r₁ paralela a la LT), <b>de punta</b> (perpendicular al PV: su r₂ es un punto), <b>vertical</b> (su r₁ es un punto), <b>paralela a la LT</b> y <b>de perfil</b>.</p>'''),
        ('Pertenencia', r'''<p>Un punto pertenece a una recta si sus proyecciones están sobre las proyecciones de la recta. Dos rectas se cortan si el punto de corte de sus proyecciones está en la misma perpendicular a la LT; si no, se cruzan. Son paralelas si sus proyecciones homónimas son paralelas.</p>
<div class="box trap"><b>Cuidado</b> Las dos proyecciones de un punto deben estar siempre alineadas en perpendicular a la LT.</div>'''),
    ],
    reel='dt1-t7-diedrico', sim=('punto', 'Coloca el punto', 'Ajusta la cota y el alejamiento de un punto: verás sus proyecciones y en qué cuadrante o plano se encuentra.'),
    ejemplos=[
        dict(t='Cuadrante', enun='Un punto tiene cota 30 mm y alejamiento −20 mm. ¿En qué cuadrante está y dónde quedan sus proyecciones?',
             sol=r'''<p class="sol-ok">Segundo cuadrante: A₂ 30 mm sobre la LT y A₁ 20 mm también sobre la LT.</p>'''),
        dict(t='Recta horizontal', enun='¿Cómo se reconoce una recta horizontal en diédrico?',
             sol=r'''<p class="sol-ok">Su proyección vertical es paralela a la LT (todos sus puntos tienen la misma cota); no tiene traza horizontal.</p>'''),
        dict(t='Trazas', enun='¿Qué cota tiene la traza horizontal de una recta?',
             sol=r'''<p class="sol-ok">Cota cero: está en el plano horizontal, así que su proyección vertical está en la LT.</p>'''),
    ],
    test=[
        dict(q='La cota es la distancia…', o=[('al plano horizontal', True, 'Altura.'), ('al plano vertical', False, 'Alejamiento.'), ('a la LT', False, 'No exactamente.'), ('al observador', False, 'No.')]),
        dict(q='Si A₁ y A₂ están por encima de la LT, el punto está en el…', o=[('2.º cuadrante', True, 'Alejamiento negativo.'), ('1.er cuadrante', False, 'A₁ abajo.'), ('3.er cuadrante', False, 'No.'), ('4.º cuadrante', False, 'No.')]),
        dict(q='Una recta de punta es perpendicular…', o=[('al plano vertical', True, 'Su r₂ es un punto.'), ('al horizontal', False, 'Vertical.'), ('a la LT', False, 'De perfil.'), ('a nada', False, 'No.')]),
        dict(q='La perspectiva caballera es una proyección…', o=[('cilíndrica oblicua', True, 'Rayos paralelos oblicuos.'), ('cónica', False, 'No.'), ('ortogonal', False, 'No.'), ('esférica', False, 'No.')]),
    ],
    trucos=['Subíndice 1: planta (abajo). Subíndice 2: alzado (arriba).', 'Siempre perpendicular a la LT entre proyecciones.', 'Traza horizontal: cota cero.'],
    errores=['Desalinear las proyecciones.', 'Confundir cota y alejamiento.', 'Olvidar el signo del alejamiento.'],
    videos=[('7k5O3LvJ6Dg','Sistema diédrico: fundamentos','Valerio Domenech')],
    mas=r'''<p>Toma una caja de zapatos y dibuja sus vértices en diédrico midiendo su cota y alejamiento respecto a dos paredes de tu cuarto.</p>''',
)
