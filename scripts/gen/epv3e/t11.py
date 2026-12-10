from svgs import *
from ._fig import tabla


def figs():
    b = ''
    for i in range(8):
        t = i / 8
        import math
        y = 110 - 80 * abs(math.sin(math.pi * t))
        sq = 1.3 if i == 0 else 1
        x = 20 + i * 48
        b += f'<rect x="{x}" y="10" width="44" height="130" rx="4" fill="none" stroke="{MU}"/>' + line(x + 4, 130, x + 40, 130, MU, 1)
        b += f'<ellipse cx="{x + 22}" cy="{y + 10 + (8 if sq > 1 else 0)}" rx="{9 * sq:.1f}" ry="{9 / sq:.1f}" fill="{AC}"/>' + txt(x + 22, 154, str(i + 1), MU, 10, 'middle')
    f1 = svg(420, 162, b, 'Ciclo de una pelota que bota (8 fotogramas)')
    rows = [('Fotograma', 'cada imagen fija de la animación', AC), ('fps', 'fotogramas por segundo: cine 24, animación a menudo 12', C2), ('Stop motion', 'fotografiar objetos moviéndolos poco a poco', C3),
            ('Estirar y encoger', 'la forma se deforma al moverse y chocar', C4), ('Anticipación', 'pequeño gesto previo a la acción', C5), ('Fotogramas clave', 'posiciones principales; luego se intercalan', C6)]
    f2 = tabla(rows, x2=130, size=12, label='Conceptos de animación')
    return [('Ciclo de animación', f1, 'La pelota se aplasta al tocar el suelo: da sensación de peso y elasticidad.'),
            ('Conceptos', f2, 'Animar es crear la ilusión de movimiento a partir de imágenes fijas.')]


T = dict(
    n=11, id='animacion', titulo='Animación', bloque='Imagen, fotografía y audiovisual', saberes=['D4'],
    objetivo='Explicar cómo se produce la ilusión de movimiento, calcular fotogramas para una animación, aplicar principios básicos como estirar y encoger o la anticipación, y realizar un stop motion sencillo.',
    flash=[
        'Ilusión de movimiento: imágenes fijas mostradas rápido.',
        'Cine: 24 fps. Animación tradicional: a menudo 12 dibujos por segundo.',
        'Técnicas: dibujo, recortes, stop motion, animación 3D por ordenador.',
        'Principios: estirar y encoger, anticipación, exageración, arcos.',
        'Fotogramas clave e intercalados.',
    ],
    cero=[
        'Un folioscopio (libro de esquinas dibujadas) ya es animación.',
        'Cada imagen es un fotograma.',
        'Con plastilina y un móvil puedes hacer un stop motion.',
    ],
    fondo=[
        ('La ilusión de movimiento', r'''<p>Si vemos imágenes fijas ligeramente distintas muy rápido, el cerebro las percibe como movimiento continuo. El cine proyecta <b>24 fotogramas por segundo</b>; en la animación tradicional se suele repetir cada dibujo dos veces (12 dibujos por segundo). Antes del cine ya existían juguetes ópticos como el <b>taumatropo</b>, el <b>zoótropo</b> o el folioscopio.</p>'''),
        ('Técnicas', r'''<p>Animación <b>dibujada</b> (fotograma a fotograma), de <b>recortes</b> (piezas de papel articuladas), <b>stop motion</b> (fotografiar plastilina, muñecos u objetos moviéndolos un poco cada vez), <b>pixilación</b> (stop motion con personas) y <b>3D</b> por ordenador. Primero se dibujan los <b>fotogramas clave</b> (posiciones principales) y luego los <b>intercalados</b>.</p>'''),
        ('Principios', r'''<p>Algunos principios clásicos de la animación: <b>estirar y encoger</b> (la pelota se aplasta al botar), <b>anticipación</b> (agacharse antes de saltar), <b>acelerar y frenar</b> (más dibujos al principio y al final del movimiento), <b>arcos</b> (los movimientos naturales siguen curvas) y <b>exageración</b>.</p>
<div class="box trap"><b>Cuidado</b> En stop motion, fija bien la cámara (trípode) y la luz: si se mueven, la animación parpadea.</div>'''),
    ],
    reel='pl3-t11-animacion', sim=('animacion', 'Animación de una pelota', 'Cambia los fotogramas por segundo y el número de dibujos del ciclo: calcula cuántos fotogramas necesitas y mira la animación.'),
    ejemplos=[
        dict(t='Calcular', enun='Un stop motion de 20 segundos a 12 fps. ¿Cuántas fotos necesitas?',
             sol='<p>20 × 12 = 240 fotos.</p><p class="sol-ok">240.</p>'),
        dict(t='Principio', enun='Un personaje va a saltar. ¿Qué dibujas antes del salto?',
             sol='<p>La anticipación: el personaje se agacha y flexiona las rodillas, para que el salto resulte creíble.</p><p class="sol-ok">Anticipación.</p>'),
        dict(t='Planificar', enun='Organiza un stop motion de plastilina sobre el Mar Menor.',
             sol='<p>Guion gráfico breve, escenario fijo, móvil en trípode, luz constante, mover las figuras pocos milímetros entre fotos, montar a 12 fps y añadir sonido.</p><p class="sol-ok">Cámara fija, pasos pequeños.</p>'),
    ],
    test=[
        dict(q='El cine se proyecta normalmente a…', o=[
            ('24 fotogramas por segundo', True, 'Estándar.'),
            ('1 fotograma por segundo', False, 'No.'),
            ('100 fps', False, 'No.'),
            ('5 fps', False, 'No.')]),
        dict(q='El stop motion consiste en…', o=[
            ('fotografiar objetos moviéndolos poco a poco', True, 'Fotograma a fotograma.'),
            ('grabar en vídeo normal', False, 'No.'),
            ('dibujar en 3D', False, 'No.'),
            ('acelerar un vídeo', False, 'Eso es timelapse.')]),
        dict(q='«Estirar y encoger» sirve para dar sensación de…', o=[
            ('peso y elasticidad', True, 'Pelota que bota.'),
            ('color', False, 'No.'),
            ('sonido', False, 'No.'),
            ('profundidad', False, 'No.')]),
        dict(q='Los fotogramas clave son…', o=[
            ('las posiciones principales del movimiento', True, 'Luego se intercalan.'),
            ('los últimos fotogramas', False, 'No.'),
            ('las fotos borrosas', False, 'No.'),
            ('el sonido', False, 'No.')]),
    ],
    trucos=['Segundos × fps = fotogramas.', 'Cámara fija y luz fija.', 'Anticipa antes de la acción.'],
    errores=['Mover mucho las figuras entre fotos.', 'Cambiar la luz durante el rodaje.', 'Olvidar el sonido.'],
    videos=[('qIUuokeBBb4', 'Cómo hacer una animación sencilla (stop motion)', 'Docente Dospuntocero')],
    mas=r'''<p>Construye un zoótropo con una caja redonda y una tira de 12 dibujos, o haz un folioscopio en la esquina de una libreta.</p>''',
)
