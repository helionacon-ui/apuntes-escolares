from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Ceras', 'colores sin agua', C3), ('Témperas', 'pintura con agua', C2), ('Collage', 'recortar y pegar', C4), ('Modelado', 'plastilina o barro', C6)], w=360, x2=106, size=16, label='Técnicas')
    f2 = tabla([('Pincel', 'para pintar', AC), ('Tijeras', 'con punta redonda', C4), ('Pegamento', 'para el collage', C3), ('Reciclaje', 'cajas, tapones, cartón', C6)], w=360, x2=116, size=16, label='Materiales')
    return [('Técnicas', f1, 'Cada técnica da un resultado distinto.'),
            ('Materiales', f2, 'Recoge y limpia al terminar.')]


T = dict(
    n=4, id='tecnicas', titulo='Dibujar, pintar, recortar y modelar', bloque='Crear con imágenes', saberes=['B3', 'B1'],
    objetivo='Probar técnicas sencillas (ceras, témperas, collage, estampado y modelado), usar los materiales con cuidado y crear con objetos reciclados.',
    flash=[
        'Ceras, rotuladores, témperas.',
        'Collage: recortar y pegar.',
        'Estampar con esponjas o patatas.',
        'Modelar con plastilina o barro.',
        'Reciclar para crear.',
    ],
    cero=[
        'Con una patata cortada puedes estampar estrellas.',
        'Con cajas y tapones puedes hacer un robot.',
        'Con barro se hacen vasijas, como en la Antigüedad.',
    ],
    fondo=[
        ('Pintar y dibujar', '<p>Dibujamos con <b>lápices</b>, <b>ceras</b> y <b>rotuladores</b>. Pintamos con <b>témperas</b> y <b>acuarelas</b> usando pinceles. Lavamos el pincel antes de cambiar de color.</p>'),
        ('Recortar, pegar y estampar', '<p>En el <b>collage</b> recortamos papeles, revistas o telas y los pegamos para hacer una imagen. Al <b>estampar</b>, mojamos una esponja, un tapón o media patata en pintura y la presionamos sobre el papel.</p>'),
        ('Modelar y reciclar', '<p>Con <b>plastilina</b> o <b>barro</b> hacemos figuras con volumen. Con <b>materiales reciclados</b> (cajas, rollos de cartón, tapones) creamos esculturas y juguetes. ¡Arte y cuidado del planeta a la vez!</p>\n<div class="box tip"><b>Taller</b> Haz un animal con un rollo de papel higiénico, pinturas y papel de colores.</div>'),
    ],
    reel='a1p-t4-tecnicas', sim=('tecnicas', '¿Qué técnica es?', 'Lee la descripción y elige la técnica.'),
    ejemplos=[
        dict(t='Técnica', enun='Recortas fotos de revistas y las pegas. ¿Qué técnica es?',
             sol='<p>Recortar y pegar.</p><p class="sol-ok">Collage.</p>'),
        dict(t='Modelar', enun='¿Con qué materiales se modela?',
             sol='<p>Se aprietan con las manos.</p><p class="sol-ok">Plastilina o barro.</p>'),
        dict(t='Reciclar', enun='¿Qué puedes hacer con tapones de colores?',
             sol='<p>Imagina.</p><p class="sol-ok">Un mosaico, un collar o las ruedas de un coche.</p>'),
    ],
    test=[
        dict(q='Pegar trozos de papel para hacer una imagen es…', o=[
            ('collage', True, 'Recortar y pegar.'),
            ('modelado', False, 'No.'),
            ('acuarela', False, 'No.'),
            ('dibujo', False, 'No.')]),
        dict(q='Con plastilina…', o=[
            ('modelamos', True, 'Volumen.'),
            ('estampamos', False, 'No.'),
            ('recortamos', False, 'No.'),
            ('pintamos', False, 'No.')]),
        dict(q='Las tijeras del cole tienen…', o=[
            ('punta redonda', True, 'Seguridad.'),
            ('punta afilada', False, 'No.'),
            ('pilas', False, 'No.'),
            ('motor', False, 'No.')]),
        dict(q='Al terminar…', o=[
            ('recojo y limpio', True, 'Orden.'),
            ('lo dejo todo', False, 'No.'),
            ('tiro el pincel', False, 'No.'),
            ('me voy', False, 'No.')]),
    ],
    trucos=['Lava el pincel entre colores.', 'Recoge al terminar.'],
    errores=['Usar demasiada agua y romper el papel.', 'Poner pegamento por todas partes.', 'Tirar materiales que se pueden reciclar.'],
    videos=[],
    mas='<p>Guarda en una caja materiales para reciclar y haz con tu familia una escultura.</p>',
)
