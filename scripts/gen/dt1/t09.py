from svgs import *
from ._fig import poly, tabla, math


def _iso(x, y, z, ox, oy, s=1):
    c = math.cos(math.radians(30))
    return (ox + (x - y) * c * s, oy + (x + y) * .5 * s - z * s)


def _cab(x, y, z, ox, oy, k=.5, s=1):
    a = math.radians(45)
    return (ox + x * s + y * k * math.cos(a) * s, oy - z * s - y * k * math.sin(a) * s)


def figs():
    X, Y, Z = 90, 60, 70
    P = lambda x, y, z: _iso(x, y, z, 190, 110)
    top = [P(0, 0, Z), P(X, 0, Z), P(X, Y, Z), P(0, Y, Z)]
    f_a = [P(X, 0, 0), P(X, Y, 0), P(X, Y, Z), P(X, 0, Z)]
    f_b = [P(0, Y, 0), P(X, Y, 0), P(X, Y, Z), P(0, Y, Z)]
    b = poly(top, AC, 2, AC, .25) + poly(f_a, AC, 2, AC, .12) + poly(f_b, AC, 2, AC, .06)
    o = P(0, 0, 0)
    b += line(*P(0, 0, 0), *P(130, 0, 0), MU, 1, '4 3') + line(*P(0, 0, 0), *P(0, 110, 0), MU, 1, '4 3') + line(*o, o[0], o[1] - 140, MU, 1, '4 3')
    b += txt(*P(140, 0, 0), 'x', MU, 12, 'middle', True) + txt(*P(0, 120, 0), 'y', MU, 12, 'middle', True)
    b += txt(190, 290, 'ejes a 120° · coeficiente 1 en los tres (dibujo isométrico)', FG, 11, 'middle')
    f1 = svg(380, 300, b, 'Prisma en dibujo isométrico')
    P = lambda x, y, z: _cab(x, y, z, 60, 210)
    front = [P(0, 0, 0), P(X, 0, 0), P(X, 0, Z), P(0, 0, Z)]
    top = [P(0, 0, Z), P(X, 0, Z), P(X, Y, Z), P(0, Y, Z)]
    side = [P(X, 0, 0), P(X, Y, 0), P(X, Y, Z), P(X, 0, Z)]
    b = poly(front, C4, 2, C4, .2) + poly(top, C4, 2, C4, .1) + poly(side, C4, 2, C4, .06)
    b += txt(190, 245, 'cara frontal en verdadera magnitud · fondo a 45° reducido a ½', FG, 11, 'middle')
    f2 = svg(380, 260, b, 'El mismo prisma en perspectiva caballera')
    return [('Isometría', f1, 'Los tres ejes forman 120°; las medidas se llevan sin reducir en el dibujo isométrico.'),
            ('Caballera', f2, 'La cara frontal no se deforma; solo el eje de profundidad se inclina y se reduce.')]


T = dict(
    n=9, id='axonometria', titulo='Perspectiva isométrica y caballera', bloque='Sistemas de representación', saberes=['B2'],
    objetivo='Dibujar sólidos sencillos en isometría y en perspectiva caballera a partir de sus vistas, aplicando coeficientes de reducción y trazando circunferencias en perspectiva.',
    flash=[
        'Isometría: ejes a 120°, mismo coeficiente en los tres (0,816; o 1 en el dibujo isométrico).',
        'Caballera: plano frontal en verdadera magnitud; eje Y oblicuo con coeficiente (½, ⅔, ¾).',
        'Las aristas paralelas siguen paralelas en ambas perspectivas.',
        'Circunferencias: en isometría se dibujan como óvalos de cuatro centros.',
        'Del objeto a la perspectiva: encajar en un prisma y vaciar.',
    ],
    cero=[
        'Una perspectiva muestra tres caras de un objeto a la vez.',
        'Es la forma más intuitiva de enseñar una pieza.',
        'Las medidas se toman sobre los ejes, nunca en diagonal.',
    ],
    fondo=[
        ('Axonometría ortogonal', r'''<p>Se proyecta el objeto sobre un plano oblicuo a sus tres ejes. En la <b>isometría</b> los tres ejes forman 120° y se reducen igual (coeficiente 0,816). En la práctica se dibuja con coeficiente 1: es el <b>dibujo isométrico</b>, algo mayor pero de idénticas proporciones. Se traza con el cartabón (líneas a 30° respecto a la horizontal).</p>'''),
        ('Perspectiva caballera', r'''<p>Es una proyección <b>cilíndrica oblicua</b>: el plano frontal (XZ) se ve en verdadera magnitud y el eje Y forma un ángulo (normalmente 45° o 135°) con un <b>coeficiente de reducción</b> (½, ⅔, ¾). Es muy útil cuando la cara frontal tiene curvas, porque se dibujan sin deformar.</p>'''),
        ('Método de trabajo', r'''<p>1) Se estudian las vistas (alzado, planta, perfil). 2) Se dibuja el prisma envolvente con las medidas máximas. 3) Se llevan las medidas sobre ejes o paralelas a ellos. 4) Se eliminan las partes sobrantes (vaciado). 5) Se repasan las aristas vistas. Las líneas ocultas no suelen dibujarse en perspectiva.</p>'''),
        ('Circunferencias', r'''<p>En isometría, una circunferencia se convierte en una elipse; se aproxima con un <b>óvalo isométrico</b> de cuatro centros inscrito en el rombo que resulta del cuadrado circunscrito. En caballera, las circunferencias frontales se dibujan con compás; las de las otras caras, por puntos o con óvalos.</p>
<div class="box trap"><b>Cuidado</b> Nunca midas en direcciones que no sean paralelas a los ejes: las diagonales se deforman.</div>'''),
    ],
    reel='dt1-t9-axonometria', sim=('axono', 'Isometría y caballera', 'Elige el tipo de perspectiva y las medidas del prisma: el simulador lo dibuja con los coeficientes correctos.'),
    ejemplos=[
        dict(t='Coeficiente', enun='Una arista de 50 mm en el eje Y, ¿cuánto mide en caballera con coeficiente ½? ¿Y en dibujo isométrico?',
             sol=r'''<p class="sol-ok">25 mm en caballera; 50 mm en el dibujo isométrico.</p>'''),
        dict(t='Isometría real', enun='¿Cuánto mediría esa arista en perspectiva isométrica con el coeficiente exacto?',
             sol=r'''<p>\(50 \cdot 0{,}816 \approx 40{,}8\) mm.</p><p class="sol-ok">Unos 41 mm.</p>'''),
        dict(t='Elección', enun='Una pieza tiene muchos agujeros circulares en su cara frontal. ¿Qué perspectiva elegirías?',
             sol=r'''<p class="sol-ok">Caballera, con esa cara en el plano frontal: las circunferencias se dibujan con compás sin deformar.</p>'''),
    ],
    test=[
        dict(q='En isometría los ejes forman…', o=[('120°', True, 'Entre sí.'), ('90°', False, 'No.'), ('45°', False, 'No.'), ('135°', False, 'No.')]),
        dict(q='En caballera se ve en verdadera magnitud…', o=[('la cara frontal', True, 'Plano XZ.'), ('la planta', False, 'No.'), ('ninguna cara', False, 'No.'), ('todas', False, 'No.')]),
        dict(q='El coeficiente de reducción isométrico es…', o=[('0,816', True, '√(2/3).'), ('0,5', False, 'Caballera habitual.'), ('1', False, 'Dibujo isométrico.'), ('0,707', False, 'No.')]),
        dict(q='La caballera es una proyección…', o=[('cilíndrica oblicua', True, 'Rayos paralelos oblicuos.'), ('cilíndrica ortogonal', False, 'Isometría.'), ('cónica', False, 'No.'), ('central', False, 'No.')]),
    ],
    trucos=['Encaja en un prisma y vacía.', 'Mide solo en paralelo a los ejes.', 'Elige caballera si hay curvas en una cara.'],
    errores=['Olvidar el coeficiente en el eje Y de la caballera.', 'Medir diagonales.', 'Dibujar las circunferencias isométricas como círculos.'],
    videos=[('yim6wmwCsOQ','Qué es la perspectiva isométrica y cómo dibujarla','Dibujo Técnico-Arquitectónico Croquis-Maquetas')],
    mas=r'''<p>Dibuja en isometría una pieza de LEGO de 2 × 4 con sus tetones (usa óvalos isométricos).</p>''',
)
