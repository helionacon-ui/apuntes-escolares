from svgs import *
from ._fig import tabla


def figs():
    b = line(10, 80, 410, 80, C4, 1.5, dash=True) + txt(400, 74, 'línea de horizonte', C4, 11, 'end', True)
    P = (210, 80)
    b += f'<circle cx="{P[0]}" cy="{P[1]}" r="4" fill="{C5}"/>' + txt(P[0], 70, 'punto de fuga', C5, 11, 'middle', True)
    # caja frontal
    x0, y0, w, h = 120, 130, 90, 70
    b += f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{AC}" fill-opacity=".25" stroke="{AC}" stroke-width="2"/>'
    k = .35
    pts = [(x0 + (P[0] - x0) * k, y0 + (P[1] - y0) * k), (x0 + w + (P[0] - x0 - w) * k, y0 + (P[1] - y0) * k)]
    b += f'<polygon points="{x0},{y0} {x0 + w},{y0} {pts[1][0]:.1f},{pts[1][1]:.1f} {pts[0][0]:.1f},{pts[0][1]:.1f}" fill="{AC}" fill-opacity=".12" stroke="{AC}"/>'
    for x, y in [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h)]:
        b += line(x, y, P[0], P[1], MU, .7, dash=True)
    yb = y0 + h + (P[1] - y0 - h) * k
    b += f'<polygon points="{x0 + w},{y0} {pts[1][0]:.1f},{pts[1][1]:.1f} {x0 + w + (P[0] - x0 - w) * k:.1f},{yb:.1f} {x0 + w},{y0 + h}" fill="{AC}" fill-opacity=".18" stroke="{AC}"/>'
    f1 = svg(420, 220, b, 'Perspectiva cónica frontal')
    rows = [('Cónica frontal', 'un punto de fuga; caras de frente sin deformar', AC), ('Cónica oblicua', 'dos puntos de fuga en el horizonte (esquinas)', C2), ('Horizonte', 'a la altura de los ojos del observador', C3),
            ('Aérea', 'lo lejano más claro, azulado y difuso', C4), ('Superposición', 'lo que tapa está delante', C5), ('Tamaño', 'lo lejano se ve más pequeño', C6)]
    f2 = tabla(rows, x2=120, size=12, label='Recursos para representar el espacio')
    return [('Perspectiva cónica', f1, 'Las líneas que se alejan convergen en el punto de fuga.'),
            ('Profundidad', f2, 'Además de la perspectiva lineal, hay otros recursos para sugerir distancia.')]


T = dict(
    n=7, id='perspectiva', titulo='Representar el espacio: la perspectiva', bloque='Representación del espacio y la figura', saberes=['C1'],
    objetivo='Utilizar recursos para sugerir profundidad, dibujar en perspectiva cónica frontal y oblicua, y distinguir la perspectiva cónica de las axonométricas.',
    flash=[
        'Línea de horizonte = altura de los ojos.',
        'Cónica frontal: 1 punto de fuga. Oblicua: 2 puntos de fuga.',
        'Las verticales siguen verticales; las que se alejan convergen.',
        'Perspectiva aérea: lo lejano, más claro y azulado.',
        'Isométrica y caballera: sin puntos de fuga, medidas comparables.',
    ],
    cero=[
        'Las vías del tren parecen juntarse a lo lejos.',
        'Ese efecto se puede dibujar con reglas sencillas.',
        'Así un papel plano parece tener profundidad.',
    ],
    fondo=[
        ('Recursos de profundidad', r'''<p>Antes de la perspectiva lineal ya se usaban la <b>superposición</b> (lo que tapa está delante), la <b>disminución de tamaño</b> y la <b>perspectiva aérea</b>: con la distancia, los objetos se ven más claros, azulados y con menos detalle, como la sierra de Carrascoy vista desde Murcia en un día de calima.</p>'''),
        ('Perspectiva cónica', r'''<p>Se desarrolló en el Renacimiento. La <b>línea de horizonte</b> está a la altura de los ojos. En la <b>cónica frontal</b> hay un solo <b>punto de fuga</b>: todas las líneas que se alejan van hacia él, y las caras de frente se ven sin deformar (una calle vista de frente). En la <b>oblicua</b> el objeto se ve de esquina y hay dos puntos de fuga en el horizonte.</p>'''),
        ('Perspectivas axonométricas', r'''<p>En la <b>isométrica</b> y la <b>caballera</b> no hay puntos de fuga: las líneas paralelas siguen paralelas. No imitan exactamente la visión, pero permiten medir, por eso se usan en diseño, videojuegos y planos técnicos.</p>
<div class="box trap"><b>Cuidado</b> Si dibujas el horizonte muy bajo, verás los objetos desde abajo; muy alto, desde arriba (vista de pájaro).</div>'''),
    ],
    reel='pl3-t7-perspectiva', sim=('perspectiva', 'Perspectiva de un suelo', 'Mueve el punto de fuga y la línea de horizonte, y cambia el número de filas de baldosas para ver cómo se construye la profundidad.'),
    ejemplos=[
        dict(t='Frontal', enun='Dibujas la calle Mayor de Cartagena mirando de frente hacia el fondo. ¿Qué perspectiva usas?',
             sol='<p>Cónica frontal con un punto de fuga al fondo de la calle, sobre la línea de horizonte.</p><p class="sol-ok">Un punto de fuga.</p>'),
        dict(t='Oblicua', enun='¿Cuántos puntos de fuga necesitas para una casa vista desde una esquina?',
             sol='<p>Dos, uno a cada lado sobre la línea de horizonte.</p><p class="sol-ok">Dos.</p>'),
        dict(t='Aérea', enun='¿Cómo pintarías unas montañas lejanas para que parezcan distantes?',
             sol='<p>Más claras, azuladas, con menos contraste y sin detalles.</p><p class="sol-ok">Perspectiva aérea.</p>'),
    ],
    test=[
        dict(q='La línea de horizonte está a la altura de…', o=[
            ('los ojos del observador', True, 'Siempre.'),
            ('el suelo', False, 'No.'),
            ('el centro del papel siempre', False, 'Puede estar en cualquier altura.'),
            ('el borde superior', False, 'No.')]),
        dict(q='La perspectiva cónica oblicua tiene…', o=[
            ('dos puntos de fuga', True, 'Vista de esquina.'),
            ('uno', False, 'Frontal.'),
            ('ninguno', False, 'Axonométricas.'),
            ('cuatro', False, 'No.')]),
        dict(q='En perspectiva aérea, lo lejano se pinta…', o=[
            ('más claro y azulado', True, 'Efecto del aire.'),
            ('más oscuro y nítido', False, 'Al revés.'),
            ('más grande', False, 'No.'),
            ('en rojo', False, 'No.')]),
        dict(q='La perspectiva isométrica…', o=[
            ('no tiene puntos de fuga', True, 'Las paralelas siguen paralelas.'),
            ('tiene un punto de fuga', False, 'Eso cónica frontal.'),
            ('solo sirve para paisajes', False, 'No.'),
            ('deforma las medidas al máximo', False, 'Permite medir.')]),
    ],
    trucos=['Horizonte = ojos.', 'Verticales, siempre verticales.', 'Lejos = claro y pequeño.'],
    errores=['Poner el punto de fuga fuera del horizonte.', 'Hacer converger también las verticales.', 'Mezclar varios horizontes.'],
    videos=[('_rXK-XZ9k5o', 'Perspectiva cónica frontal: introducción y elementos', 'AG Dibujo y Mates')],
    mas=r'''<p>Haz una foto de un pasillo del instituto, imprímela y traza encima las líneas que convergen en el punto de fuga.</p>''',
)
