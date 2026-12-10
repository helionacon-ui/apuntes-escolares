from svgs import *
from ._fig import poly, pt, tabla, math


def figs():
    yh, yt, px = 70, 230, 210
    P = (px, yh)
    A, B = (120, yt), (220, yt)
    k = .32
    A2 = (A[0] + (P[0] - A[0]) * k, A[1] + (P[1] - A[1]) * k)
    B2 = (B[0] + (P[0] - B[0]) * k, B[1] + (P[1] - B[1]) * k)
    A3, B3 = (A[0], yt - 100), (B[0], yt - 100)
    A4 = (A3[0] + (P[0] - A3[0]) * k, A3[1] + (P[1] - A3[1]) * k)
    B4 = (B3[0] + (P[0] - B3[0]) * k, B3[1] + (P[1] - B3[1]) * k)
    b = line(10, yh, 410, yh, C6, 1.4) + txt(405, yh - 6, 'LH', C6, 12, 'end', True) + line(10, yt, 410, yt, FG, 1.4) + txt(405, yt - 6, 'LT', FG, 12, 'end', True)
    for p in (A, B, A3, B3):
        b += line(*p, *P, MU, .8, '3 4')
    b += poly([A, B, B2, A2], AC, 1.6, AC, .08) + poly([A, B, B3, A3], AC, 2.2, AC, .2) + poly([B, B2, B4, B3], AC, 1.6, AC, .08) + poly([A3, B3, B4, A4], AC, 1.6, AC, .14)
    b += pt(*P, 'P', C6, 6, -8)
    f1 = svg(420, 250, b, 'Cubo en perspectiva cónica frontal')
    rows = [('Punto de vista (V)', 'ojo del observador', AC), ('Plano del cuadro', 'donde se dibuja', C2), ('Línea de horizonte (LH)', 'a la altura de los ojos', C6),
            ('Punto principal (P)', 'fuga de las perpendiculares al cuadro', C4), ('Puntos de distancia (D)', 'fuga de las rectas a 45°', C5)]
    f2 = tabla(rows, x2=190, size=13, label='Elementos de la perspectiva cónica')
    return [('Perspectiva frontal', f1, 'Las aristas perpendiculares al cuadro fugan a P; las demás se ven paralelas.'),
            ('Elementos', f2, 'La distancia del observador al cuadro se lleva sobre la LH a ambos lados de P.')]


T = dict(
    n=10, id='conica', titulo='Perspectiva cónica frontal', bloque='Sistemas de representación', saberes=['B3'],
    objetivo='Identificar los elementos de la perspectiva cónica y dibujar en perspectiva frontal figuras y sólidos sencillos usando el punto principal y los puntos de distancia.',
    flash=[
        'Proyección cónica: rayos que parten del ojo del observador.',
        'Línea de horizonte (LH) a la altura de los ojos.',
        'Perspectiva frontal: un punto de fuga principal P.',
        'Puntos de distancia D: fuga de las diagonales a 45° (miden profundidades).',
        'Las líneas paralelas al cuadro no fugan.',
    ],
    cero=[
        'Las vías del tren parecen juntarse en el horizonte: eso es la perspectiva cónica.',
        'Es como vemos de verdad: lo lejano parece más pequeño.',
        'Los pintores del Renacimiento la sistematizaron.',
    ],
    fondo=[
        ('Elementos', r'''<p>El <b>punto de vista</b> (V) es el ojo del observador. El <b>plano del cuadro</b> (PC), vertical, es donde se proyecta. El <b>plano geometral</b> (PG) es el suelo; corta al cuadro en la <b>línea de tierra</b> (LT). La <b>línea de horizonte</b> (LH) está a la altura de los ojos. El <b>punto principal</b> (P) es el pie de la perpendicular desde V al cuadro. Los <b>puntos de distancia</b> (D) están en la LH a una distancia de P igual a la del observador al cuadro.</p>'''),
        ('Perspectiva frontal', r'''<p>Una cara del objeto es paralela al cuadro. Las rectas <b>perpendiculares al cuadro fugan a P</b>; las paralelas al cuadro conservan su dirección (horizontales siguen horizontales y verticales siguen verticales). Para medir la profundidad se usan los <b>puntos de distancia</b>: una recta a 45° desde la LT fuga a D, y donde corta a la fugante a P marca la profundidad real llevada sobre la LT.</p>'''),
        ('Perspectiva oblicua', r'''<p>Si ninguna cara es paralela al cuadro, las aristas horizontales fugan a <b>dos puntos de fuga</b> en la LH (perspectiva oblicua o de dos puntos). Es la habitual en fotografía de arquitectura y en bocetos de edificios.</p>'''),
        ('Altura del horizonte', r'''<p>Si la LH está alta, vemos los objetos desde arriba (vista de pájaro); si está baja, desde abajo (vista de rana). Un observador demasiado cerca del cuadro produce deformaciones exageradas.</p>
<div class="box trap"><b>Cuidado</b> En la frontal, solo fugan a P las rectas perpendiculares al cuadro; las horizontales paralelas al cuadro no fugan.</div>'''),
    ],
    reel='dt1-t10-conica', sim=('fuga', 'Juega con el horizonte', 'Mueve la línea de horizonte, el punto principal y la distancia del observador: verás cómo cambia la perspectiva de un cubo.'),
    ejemplos=[
        dict(t='Vista', enun='Dibujas una calle con la LH muy baja, casi a ras de suelo. ¿Qué efecto produce?',
             sol=r'''<p class="sol-ok">Vista de rana: los edificios parecen más altos e imponentes y no vemos el suelo de la calle.</p>'''),
        dict(t='Fugas', enun='En una perspectiva frontal de una habitación, ¿adónde fugan las líneas del suelo que van hacia el fondo?',
             sol=r'''<p class="sol-ok">Al punto principal P.</p>'''),
        dict(t='Distancia', enun='¿Para qué sirven los puntos de distancia?',
             sol=r'''<p class="sol-ok">Para llevar profundidades reales: las diagonales a 45° fugan a D y trasladan medidas de la LT a la perspectiva.</p>'''),
    ],
    test=[
        dict(q='La línea de horizonte está a la altura…', o=[('de los ojos del observador', True, 'Siempre.'), ('del suelo', False, 'LT.'), ('del objeto', False, 'No.'), ('del cielo', False, 'No.')]),
        dict(q='En perspectiva frontal hay…', o=[('un punto de fuga principal', True, 'P.'), ('dos puntos de fuga', False, 'Oblicua.'), ('tres', False, 'Aérea.'), ('ninguno', False, 'No.')]),
        dict(q='Las rectas a 45° respecto al cuadro fugan a…', o=[('los puntos de distancia', True, 'D.'), ('P', False, 'No.'), ('el infinito', False, 'No.'), ('la LT', False, 'No.')]),
        dict(q='La perspectiva cónica es una proyección…', o=[('central', True, 'Rayos desde un punto.'), ('cilíndrica ortogonal', False, 'No.'), ('cilíndrica oblicua', False, 'Caballera.'), ('paralela', False, 'No.')]),
    ],
    trucos=['Frontal: todo lo que va al fondo, a P.', 'Profundidades con D.', 'Verticales siempre verticales.'],
    errores=['Hacer fugar las líneas horizontales frontales.', 'Poner el observador demasiado cerca.', 'Olvidar que la LH es la altura de los ojos.'],
    videos=[('_rXK-XZ9k5o', 'Perspectiva cónica frontal: introducción y elementos', 'AG Dibujo y Mates')],
    mas=r'''<p>Haz una foto de una calle recta de tu ciudad (por ejemplo, la calle Mayor de Cartagena) y traza sobre ella las líneas de fuga hasta encontrar P.</p>''',
)
