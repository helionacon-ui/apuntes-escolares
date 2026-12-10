from svgs import *
from ._fig import tabla


def figs():
    b = ''
    planos = [('Gran plano general', 1.0), ('Plano general', .8), ('Plano americano', .6), ('Plano medio', .45), ('Primer plano', .3), ('Plano detalle', .15)]
    for i, (n, k) in enumerate(planos):
        x = 12 + i * 68
        b += f'<rect x="{x}" y="20" width="60" height="80" rx="4" fill="#e0f2fe" stroke="{MU}"/>'
        s = 1 / k
        hh = 18 * s
        cx, cy = x + 30, 60 + hh * 1.2
        b += f'<g clip-path="url(#c{i})"><circle cx="{cx}" cy="{cy - hh * 2.2:.1f}" r="{hh * .5:.1f}" fill="{C4}"/><rect x="{cx - hh * .55:.1f}" y="{cy - hh * 1.7:.1f}" width="{hh * 1.1:.1f}" height="{hh * 2.2:.1f}" rx="{hh * .3:.1f}" fill="{AC}"/></g>'
        b += f'<defs><clipPath id="c{i}"><rect x="{x}" y="20" width="60" height="80" rx="4"/></clipPath></defs>'
        for j, w in enumerate(n.split(' ', 1)):
            b += txt(x + 30, 116 + j * 13, w, FG, 10, 'middle', True)
    f1 = svg(420, 150, b, 'Escala de planos')
    rows = [('Ángulos', 'picado, contrapicado, cenital', AC), ('Movimientos', 'panorámica, travelling, zoom', C2), ('Montaje', 'ordenar y unir planos', C3),
            ('Guion gráfico', 'un dibujo por plano', C4), ('Raccord', 'continuidad entre planos', C5), ('Sonido', 'diálogos, música, efectos', C6)]
    f2 = tabla(rows, x2=120, size=12.5, label='Lenguaje audiovisual')
    return [('Planos', f1, 'El plano se nombra por la parte de la figura humana que se ve.'),
            ('Recursos', f2, 'El montaje da sentido a los planos: el mismo material puede contar historias distintas.')]


T = dict(
    n=10, id='audiovisual', titulo='Lenguaje audiovisual y cine', bloque='Imagen, fotografía y audiovisual', saberes=['D3'],
    objetivo='Reconocer los tipos de plano, ángulo y movimiento de cámara, planificar un corto con guion y guion gráfico, y comprender cómo el montaje construye el significado.',
    flash=[
        'Planos: gran plano general, general, americano, medio, primer plano, detalle.',
        'Ángulos: picado empequeñece; contrapicado engrandece.',
        'Movimientos: panorámica, travelling, zoom.',
        'Guion gráfico (storyboard): dibujos de cada plano antes de rodar.',
        'Montaje y raccord: unir planos con continuidad.',
    ],
    cero=[
        'Una película es una sucesión de planos.',
        'Cada plano está pensado para contar algo.',
        'Con un móvil ya se puede hacer un corto.',
    ],
    fondo=[
        ('Planos y ángulos', r'''<p>Los <b>planos</b> se nombran por lo que se ve de la persona: el <b>gran plano general</b> describe un lugar; el <b>plano general</b> muestra a la persona entera en su entorno; el <b>americano</b>, hasta las rodillas; el <b>medio</b>, hasta la cintura; el <b>primer plano</b>, el rostro; el <b>plano detalle</b>, un objeto o gesto. El <b>ángulo</b> también cuenta: el <b>picado</b> hace parecer débil al personaje y el <b>contrapicado</b>, poderoso.</p>'''),
        ('Movimientos y montaje', r'''<p>La <b>panorámica</b> gira la cámara sobre su eje; el <b>travelling</b> la desplaza; el <b>zoom</b> cambia la distancia focal. El <b>montaje</b> ordena los planos: un corte seco da ritmo; un fundido marca paso del tiempo. El <b>raccord</b> cuida la continuidad: si un personaje lleva la mochila en el hombro derecho, en el plano siguiente debe seguir así.</p>'''),
        ('Hacer un corto', r'''<p>Fases: <b>idea</b> y sinopsis, <b>guion</b> literario (acciones y diálogos), <b>guion gráfico</b> (un dibujo por plano con indicaciones), <b>rodaje</b> (con permiso de las personas que aparecen y de los lugares) y <b>posproducción</b> (montaje, sonido, títulos). Usa música propia o con licencia que lo permita.</p>
<div class="box trap"><b>Cuidado</b> Graba el móvil en horizontal si el vídeo se verá en pantallas horizontales.</div>'''),
    ],
    reel='pl1-t10-audiovisual', sim=('planos', '¿Qué plano o recurso es?', 'Lee la descripción de un plano, un ángulo o un movimiento de cámara y elige su nombre.'),
    ejemplos=[
        dict(t='Planificar', enun='Escribe la secuencia de planos para «una alumna llega tarde a clase».',
             sol='<p>1) Plano general del pasillo vacío. 2) Plano detalle del reloj. 3) Plano medio de la alumna corriendo (travelling). 4) Primer plano de su cara al abrir la puerta. 5) Contraplano: la clase la mira.</p><p class="sol-ok">Del general al detalle.</p>'),
        dict(t='Ángulo', enun='¿Con qué ángulo grabarías a un villano para que impresione?',
             sol='<p>Contrapicado: desde abajo parece más grande y amenazante.</p><p class="sol-ok">Contrapicado.</p>'),
        dict(t='Raccord', enun='En un plano el vaso está lleno y en el siguiente vacío sin que nadie beba. ¿Qué error es?',
             sol='<p>Un fallo de raccord (continuidad).</p><p class="sol-ok">Raccord.</p>'),
    ],
    test=[
        dict(q='El plano que muestra solo el rostro es…', o=[
            ('primer plano', True, 'Expresa emociones.'),
            ('plano medio', False, 'Hasta la cintura.'),
            ('plano general', False, 'Cuerpo entero.'),
            ('plano americano', False, 'Hasta las rodillas.')]),
        dict(q='El picado hace que el personaje parezca…', o=[
            ('pequeño o vulnerable', True, 'Cámara desde arriba.'),
            ('poderoso', False, 'Eso contrapicado.'),
            ('más rápido', False, 'No.'),
            ('más lejano', False, 'No necesariamente.')]),
        dict(q='El storyboard es…', o=[
            ('el guion dibujado plano a plano', True, 'Planifica el rodaje.'),
            ('la música', False, 'No.'),
            ('el montaje final', False, 'No.'),
            ('un tipo de cámara', False, 'No.')]),
        dict(q='La cámara se desplaza siguiendo al personaje en un…', o=[
            ('travelling', True, 'Movimiento físico.'),
            ('zoom', False, 'Óptico.'),
            ('picado', False, 'Ángulo.'),
            ('plano fijo', False, 'No se mueve.')]),
    ],
    trucos=['Plano = cuánto se ve de la persona.', 'Picado baja, contrapicado sube.', 'Storyboard antes de grabar.'],
    errores=['Grabar todo en el mismo plano.', 'Olvidar el raccord.', 'Usar música sin licencia.'],
    videos=[('ix7z3RcsjqA', 'Los planos cinematográficos más usados', 'El atardecer de Charly -')],
    mas=r'''<p>Rueda en grupo un corto de un minuto sin diálogos sobre un objeto perdido en el instituto, con al menos seis planos distintos.</p>''',
)
