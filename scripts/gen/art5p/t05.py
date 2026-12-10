from svgs import *
from ._fig import tabla


def figs():
    b = ''
    b += f'<rect x="10" y="10" width="200" height="150" rx="4" fill="none" stroke="{FG}" stroke-width="2.5"/>'
    b += f'<rect x="10" y="10" width="120" height="26" fill="{C3}" opacity=".25"/>' + txt(70, 28, 'Al día siguiente…', FG, 12)
    b += f'<ellipse cx="140" cy="62" rx="56" ry="20" fill="#fff" stroke="{FG}" stroke-width="1.5"/><polygon points="120,78 112,96 132,80" fill="#fff" stroke="{FG}" stroke-width="1.5"/>' + txt(140, 67, '¡Mira el mar!', FG, 12)
    b += f'<circle cx="95" cy="120" r="16" fill="{C4}" opacity=".5"/><rect x="83" y="136" width="24" height="22" fill="{C4}" opacity=".5"/>'
    b += txt(175, 135, '¡PLAF!', C5, 16, 'middle', True)
    for x, y, t in ((300, 28, 'cartela (narrador)'), (300, 66, 'bocadillo (diálogo)'), (300, 136, 'onomatopeya (sonido)'), (300, 170, 'viñeta (cada recuadro)')):
        b += txt(x, y, t, AC, 13, 'middle', True)
    b += line(130, 24, 236, 24, MU, 1) + line(196, 62, 236, 62, MU, 1) + line(200, 132, 236, 132, MU, 1) + line(210, 160, 236, 166, MU, 1)
    f1 = svg(380, 180, b, 'Partes de un cómic')
    rows = [('Plano general', 'todo el lugar: dónde estamos', AC), ('Plano medio', 'de cintura para arriba', C2), ('Primer plano', 'la cara: emociones', C4), ('Plano detalle', 'un objeto pequeño', C5),
            ('Picado', 'desde arriba: parece pequeño', C3), ('Contrapicado', 'desde abajo: parece grande', C6)]
    f2 = tabla(rows, x2=150, size=15, label='Planos y ángulos')
    return [('El cómic', f1, 'El orden de lectura en un cómic es como en un libro: de izquierda a derecha y de arriba abajo.'),
            ('Encuadrar', f2, 'Lo mismo sirve para la fotografía, el cómic y el cine.')]


T = dict(
    n=5, id='imagen', titulo='Fotografía y cómic', bloque='Creación e interpretación', saberes=['B4', 'A4'],
    objetivo='Reconocer los elementos del cómic, elegir el plano y el ángulo de una foto según lo que se quiere contar, y respetar la autoría y la privacidad de las imágenes.',
    flash=[
        'Cómic: viñetas, bocadillos, cartelas y onomatopeyas.',
        'Planos: general, medio, primer plano y detalle.',
        'Picado (desde arriba) y contrapicado (desde abajo).',
        'Cada imagen tiene un autor: hay que citarlo.',
        'No se publican fotos de otras personas sin su permiso.',
    ],
    cero=[
        'Si haces una foto de toda la playa, es un plano general.',
        'Si fotografías una mariquita muy de cerca, es un plano detalle.',
        'En un cómic, «¡PLAF!» es una onomatopeya: imita un sonido.',
    ],
    fondo=[
        ('El cómic', r'''<p>Un <b>cómic</b> cuenta una historia con dibujos ordenados en <b>viñetas</b>. Los personajes hablan en <b>bocadillos</b> (si piensan, el bocadillo tiene forma de nube), el narrador escribe en <b>cartelas</b> y los sonidos se escriben con <b>onomatopeyas</b>. Las líneas cinéticas indican movimiento.</p>'''),
        ('Fotografiar', r'''<p>Al hacer una foto decides el <b>encuadre</b>: qué entra y qué queda fuera. El <b>plano</b> indica lo cerca que estás: general, medio, primer plano o detalle. El <b>ángulo</b> indica desde dónde miras: normal, picado o contrapicado.</p>
<p>La luz es la «tinta» de la fotografía: con el sol detrás de ti, lo que fotografías se ve bien iluminado.</p>'''),
        ('Imágenes con respeto', r'''<p>Toda imagen tiene un <b>autor</b>. Si usas una foto o un dibujo ajeno en un trabajo, di de quién es. Busca imágenes con licencias libres con ayuda de tu profesor.</p>
<div class="box trap"><b>Cuidado</b> No hagas ni compartas fotos de otras personas sin su permiso, sobre todo de otros niños y niñas.</div>'''),
    ],
    reel='a5p-t5-imagen', sim=('planos', '¿Qué plano es?', 'Lee la descripción y elige el plano o el ángulo de cámara.'),
    ejemplos=[
        dict(t='Plano', enun='Quieres que se note lo contenta que está tu abuela al soplar las velas. ¿Qué plano usas?',
             sol='<p>Las emociones se ven en la cara.</p><p class="sol-ok">Primer plano.</p>'),
        dict(t='Ángulo', enun='Fotografías un castillo desde abajo. ¿Qué ángulo es y qué transmite?',
             sol='<p>La cámara mira hacia arriba.</p><p class="sol-ok">Contrapicado: el castillo parece enorme y poderoso.</p>'),
        dict(t='Cómic', enun='Un personaje piensa en secreto que tiene hambre. ¿Cómo lo dibujas?',
             sol='<p>Lo que se piensa no se dice.</p><p class="sol-ok">En un bocadillo con forma de nube, unido con burbujas.</p>'),
    ],
    test=[
        dict(q='Cada recuadro de un cómic es una…', o=[
            ('viñeta', True, 'Se leen en orden.'),
            ('cartela', False, 'Es el texto del narrador.'),
            ('onomatopeya', False, 'Es un sonido.'),
            ('fotografía', False, 'No.')]),
        dict(q='Un plano de la cara de una persona es…', o=[
            ('un primer plano', True, 'Muestra emociones.'),
            ('un plano general', False, 'Ese es de todo el lugar.'),
            ('un plano detalle', False, 'Ese es de un objeto.'),
            ('un picado', False, 'Es un ángulo.')]),
        dict(q='Antes de publicar la foto de un amigo…', o=[
            ('le pido permiso', True, 'Es su imagen.'),
            ('no hace falta nada', False, 'Sí hace falta.'),
            ('la retoco', False, 'Sigue haciendo falta permiso.'),
            ('la subo de noche', False, 'No.')]),
        dict(q='«¡Ring, ring!» en un cómic es…', o=[
            ('una onomatopeya', True, 'Imita un sonido.'),
            ('una cartela', False, 'No.'),
            ('un plano', False, 'No.'),
            ('una viñeta', False, 'No.')]),
    ],
    trucos=['Cuanto más cerca, más emoción; cuanto más lejos, más información del lugar.', 'Planifica el cómic en un boceto: cuántas viñetas y qué pasa en cada una.'],
    errores=['Cortar la cabeza o los pies sin querer al encuadrar.', 'Usar imágenes de internet sin decir de quién son.', 'Llenar los bocadillos de texto: mejor frases cortas.'],
    videos=[('4OPL-omz8bY', 'El cómic y sus elementos', 'Clases Particulares en Ávila')],
    mas=r'''<p>Crea una tira cómica de cuatro viñetas sobre una excursión de clase. En ESO aprenderás a editar fotos y a diseñar carteles.</p>''',
)
