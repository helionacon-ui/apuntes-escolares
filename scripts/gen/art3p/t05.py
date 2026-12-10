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
    objetivo='Reconocer las partes del cómic, distinguir planos sencillos en fotos y viñetas y crear una historieta corta, respetando la autoría de las imágenes.',
    flash=[
        'Cómic: viñetas, bocadillos, cartelas y onomatopeyas.',
        'Plano general: todo el lugar.',
        'Plano medio: de cintura para arriba.',
        'Primer plano: la cara.',
        'Las fotos de otros tienen autor: pide permiso.',
    ],
    cero=[
        'En un cómic, «¡PLAF!» es una onomatopeya.',
        'Para que se vea la emoción de alguien, usa un primer plano.',
        'Una foto de la bahía de Cartagena entera es un plano general.',
    ],
    fondo=[
        ('El cómic', r'''<p>Un <b>cómic</b> cuenta una historia en <b>viñetas</b>. Lo que dicen los personajes va en <b>bocadillos</b>; lo que cuenta el narrador, en <b>cartelas</b>; y los ruidos, en <b>onomatopeyas</b> (¡boom!, ¡crash!). Se lee de izquierda a derecha y de arriba abajo.</p>'''),
        ('Los planos', r'''<p>Al hacer una foto o dibujar una viñeta elegimos un <b>plano</b>: <b>general</b> (todo el lugar), <b>medio</b> (de cintura para arriba), <b>primer plano</b> (la cara) o <b>detalle</b> (algo pequeño). Desde arriba (<b>picado</b>) algo parece pequeño; desde abajo (<b>contrapicado</b>), grande.</p>'''),
        ('Imágenes con respeto', r'''<p>Antes de hacer una foto a una persona, pídele permiso. Las imágenes que encuentras en internet tienen <b>autor</b>: no son tuyas. Lo mejor es usar tus propios dibujos y fotos.</p>
<div class="box tip"><b>Idea</b> Dibuja una historieta de cuatro viñetas sobre algo que te pasó en el recreo.</div>'''),
    ],
    reel='a3p-t5-imagen', sim=('planos', '¿Qué plano es?', 'Lee la descripción y elige el plano o el ángulo de cámara.'),
    ejemplos=[
        dict(t='Cómic', enun='¿Dónde escribes lo que piensa un personaje?',
             sol='<p>Un globo especial.</p><p class="sol-ok">En un bocadillo de pensamiento, con forma de nube y burbujas.</p>'),
        dict(t='Plano', enun='Quieres que se vea lo contenta que está tu abuela. ¿Qué plano usas?',
             sol='<p>La cara.</p><p class="sol-ok">Un primer plano.</p>'),
        dict(t='Onomatopeya', enun='Escribe la onomatopeya de un timbre.',
             sol='<p>Cómo suena.</p><p class="sol-ok">¡Riiing!</p>'),
    ],
    test=[
        dict(q='Cada recuadro de un cómic es…', o=[
            ('una viñeta', True, 'Un momento de la historia.'),
            ('un bocadillo', False, 'Es para hablar.'),
            ('una cartela', False, 'Es del narrador.'),
            ('una onomatopeya', False, 'Es un sonido.')]),
        dict(q='Una foto de la cara es…', o=[
            ('un primer plano', True, 'Muestra emociones.'),
            ('un plano general', False, 'Muestra el lugar.'),
            ('un plano medio', False, 'De cintura arriba.'),
            ('un plano detalle', False, 'Un objeto pequeño.')]),
        dict(q='«¡Pum!» es…', o=[
            ('una onomatopeya', True, 'Imita un sonido.'),
            ('un bocadillo', False, 'No.'),
            ('una viñeta', False, 'No.'),
            ('un plano', False, 'No.')]),
        dict(q='Antes de fotografiar a alguien…', o=[
            ('le pides permiso', True, 'Siempre.'),
            ('no le dices nada', False, 'No.'),
            ('la subes a internet', False, 'Nunca sin permiso.'),
            ('usas flash', False, 'No es lo importante.')]),
    ],
    trucos=['Lejos = general. Cerca = primer plano.', 'Bocadillo habla, cartela narra.'],
    errores=['Leer las viñetas sin orden.', 'Usar imágenes de internet como si fueran tuyas.', 'Fotografiar a personas sin permiso.'],
    videos=[('4OPL-omz8bY', 'El cómic y sus elementos', 'Clases Particulares en Ávila')],
    mas=r'''<p>Con permiso de tu familia, haz tres fotos de un mismo objeto: plano general, medio y detalle.</p>''',
)
