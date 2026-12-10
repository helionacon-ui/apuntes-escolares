from svgs import *
from ._fig import circ, pt, recta, lt, tabla, math


def figs():
    y = 140
    b = lt(20, 400, y)
    T = (180, y)
    b += line(*T, 320, 30, AC, 2.4) + line(*T, 330, 250, C4, 2.4)
    b += txt(326, 30, 'α₂', AC, 14, 'start', True) + txt(336, 252, 'α₁', C4, 14, 'start', True)
    hx = 260
    h2y = 75
    b += line(80, h2y, 400, h2y, MU, 1.2) + txt(84, h2y - 6, 'h₂', MU, 12, 'start', True)
    k = (h2y - y) / (30 - y)
    X2 = 180 + k * (320 - 180)
    b += pt(X2, h2y, '', AC) + line(X2, h2y, X2, y, MU, 1, '3 3') + pt(X2, y, '', MU)
    s1 = (250 - y) / (330 - 180)
    b += line(X2, y, 400, y + (400 - X2) * s1, MU, 1.2) + txt(398, y + (400 - X2) * s1 - 6, 'h₁', MU, 12, 'end', True)
    b += txt(400, y - 8, 'LT', FG, 11, 'end', True)
    f1 = svg(420, 265, b, 'Plano oblicuo dado por sus trazas y una recta horizontal del plano')
    rows = [('Oblicuo', 'trazas oblicuas a la LT', AC), ('Horizontal', 'paralelo al PH: solo traza vertical', C4), ('Frontal', 'paralelo al PV: solo traza horizontal', C3),
            ('Proyectante horizontal', 'perpendicular al PH', C2), ('Proyectante vertical', 'perpendicular al PV', C5), ('De perfil', 'perpendicular a la LT', C6)]
    f2 = tabla(rows, x2=180, size=13, label='Posiciones del plano')
    return [('Plano y recta', f1, 'h₁ es paralela a α₁ y h₂ paralela a la LT: la recta horizontal pertenece al plano.'),
            ('Tipos de plano', f2, 'Los planos proyectantes facilitan las intersecciones.')]


T = dict(
    n=8, id='diedrico-plano', titulo='Sistema diédrico: el plano, pertenencia e intersecciones', bloque='Sistemas de representación', saberes=['B1'],
    objetivo='Representar planos por sus trazas, reconocer sus posiciones, aplicar las condiciones de pertenencia de rectas y puntos, y hallar intersecciones sencillas.',
    flash=[
        'Un plano se representa por sus trazas α₁ (con el PH) y α₂ (con el PV), que se cortan en la LT.',
        'Recta en un plano: sus trazas están sobre las trazas del plano.',
        'Horizontales de plano: h₂ paralela a la LT, h₁ paralela a α₁.',
        'Punto en un plano: está en una recta del plano.',
        'Intersección de planos: recta que une los cortes de sus trazas homónimas.',
    ],
    cero=[
        'Un plano es como una hoja infinita; en diédrico lo vemos por dónde corta a los planos de proyección.',
        'Para dibujar algo sobre un plano, usamos rectas que estén en él.',
        'Dos paredes se cortan en una arista: dos planos se cortan en una recta.',
    ],
    fondo=[
        ('Representación', r'''<p>Un plano se define por tres puntos no alineados, dos rectas que se cortan o son paralelas, o una recta y un punto. En diédrico se suele representar por sus <b>trazas</b>: α₁ (corte con el PH) y α₂ (corte con el PV), que se cortan en un punto de la LT (salvo si el plano es paralelo a ella).</p>'''),
        ('Posiciones', r'''<p><b>Oblicuo</b> (trazas oblicuas), <b>horizontal</b> (solo traza vertical, paralela a la LT), <b>frontal</b> (solo traza horizontal), <b>proyectante horizontal</b> o vertical (perpendicular a un plano de proyección: todo lo que contiene se proyecta sobre una de sus trazas), <b>paralelo a la LT</b> y <b>de perfil</b>.</p>'''),
        ('Pertenencia', r'''<p>Una recta está en un plano si sus trazas están en las trazas del mismo nombre del plano. Rectas notables del plano: <b>horizontales</b> (h₂ paralela a la LT y h₁ paralela a α₁), <b>frontales</b> (f₁ paralela a la LT y f₂ paralela a α₂) y de máxima pendiente. Un punto está en un plano si está en una recta del plano: para situarlo se usa una horizontal o una frontal que pase por él.</p>'''),
        ('Intersecciones', r'''<p><b>Dos planos</b>: la recta intersección pasa por el corte de α₁ con β₁ y por el de α₂ con β₂. <b>Recta y plano</b>: se hace pasar por la recta un plano proyectante, se halla su intersección con el plano dado y el punto común es el buscado. Así se resuelven secciones de cubiertas y encuentros de paredes.</p>
<div class="box trap"><b>Cuidado</b> Las trazas de un plano oblicuo se cortan en la LT; si no lo hacen, revisa el dibujo.</div>'''),
    ],
    reel='dt1-t8-plano', sim=('pertenencia', '¿Pertenece al plano?', 'Clasifica posiciones de planos y decide si una recta o un punto pertenecen al plano dado.'),
    ejemplos=[
        dict(t='Pertenencia', enun='¿Cómo compruebas si una recta pertenece a un plano en diédrico?',
             sol=r'''<p class="sol-ok">Hallando sus trazas: la horizontal debe estar en α₁ y la vertical en α₂.</p>'''),
        dict(t='Horizontal', enun='Dibuja una recta horizontal de cota 20 mm en un plano oblicuo α.',
             sol=r'''<p class="sol-ok">h₂ paralela a la LT a 20 mm, corta a α₂ en un punto; se baja a la LT y por ahí h₁ paralela a α₁.</p>'''),
        dict(t='Intersección', enun='Dos planos oblicuos α y β: ¿qué puntos necesitas para hallar su intersección?',
             sol=r'''<p class="sol-ok">El corte de α₁ con β₁ (traza horizontal de la recta) y el de α₂ con β₂ (traza vertical).</p>'''),
    ],
    test=[
        dict(q='Un plano horizontal tiene…', o=[('solo traza vertical, paralela a la LT', True, 'No corta al PH.'), ('dos trazas oblicuas', False, 'Oblicuo.'), ('solo traza horizontal', False, 'Frontal.'), ('ninguna traza', False, 'No.')]),
        dict(q='En una horizontal de plano, h₁ es paralela a…', o=[('α₁', True, 'Traza horizontal.'), ('α₂', False, 'No.'), ('la LT', False, 'Eso es h₂.'), ('la vertical', False, 'No.')]),
        dict(q='La intersección de dos planos es…', o=[('una recta', True, 'Siempre, si no son paralelos.'), ('un punto', False, 'No.'), ('un plano', False, 'No.'), ('una curva', False, 'No.')]),
        dict(q='Para hallar el corte de recta y plano se usa…', o=[('un plano auxiliar proyectante', True, 'Método general.'), ('una homotecia', False, 'No.'), ('el transportador', False, 'No.'), ('la mediatriz', False, 'No.')]),
    ],
    trucos=['Trazas homónimas: α₁ con β₁, α₂ con β₂.', 'Para situar puntos en un plano, usa horizontales.', 'Proyectantes: todo cae sobre su traza.'],
    errores=['Mezclar trazas horizontales y verticales.', 'Olvidar que h₂ es paralela a la LT.', 'Dar por buena una recta sin comprobar sus dos trazas.'],
    videos=[('jXOJMZ89tqo', 'Sistema diédrico: pertenencias punto-recta y recta-plano', 'Profe Pablo Dibujo Técnico')],
    mas=r'''<p>Dibuja en diédrico el tejado a dos aguas de una casa y halla la recta de cumbrera como intersección de dos planos.</p>''',
)
