from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Raíz', 'bebe agua y sujeta', C4), ('Tallo', 'sostiene la planta', C6), ('Hojas', 'fabrican el alimento', AC), ('Flor', 'se convierte en fruto', C3)], w=360, x2=100, size=16, label='Partes de la planta')
    f2 = tabla([('Agua', 'para beber', C2), ('Luz', 'del sol', C3), ('Tierra', 'con alimento', C4), ('Aire', 'para respirar', C6)], w=360, x2=100, size=16, label='¿Qué necesita?')
    return [('Partes de la planta', f1, 'Dentro del fruto están las semillas.'),
            ('¿Qué necesita?', f2, 'Sin luz o sin agua, la planta se pone mustia.')]


T = dict(
    n=4, id='plantas', titulo='Las plantas', bloque='Cultura científica', saberes=['A2', 'C4'],
    objetivo='Conocer las partes de una planta, lo que necesita para vivir, cómo nace de una semilla y la diferencia entre árboles, arbustos y hierbas.',
    flash=[
        'Raíz, tallo, hojas, flor y fruto.',
        'Necesitan agua, luz, tierra y aire.',
        'Nacen de una semilla.',
        'Árbol, arbusto y hierba.',
        'Las plantas nos dan oxígeno y alimentos.',
    ],
    cero=[
        'En la huerta de Murcia crecen limoneros y lechugas.',
        'Un pino es un árbol.',
        'El romero del monte huele muy bien.',
    ],
    fondo=[
        ('Partes de la planta', '<p>La <b>raíz</b> está bajo tierra y bebe agua. El <b>tallo</b> sostiene la planta. Las <b>hojas</b> fabrican el alimento con la luz del sol. La <b>flor</b> se convierte en <b>fruto</b>, y dentro del fruto están las <b>semillas</b>.</p>'),
        ('Qué necesita', '<p>Las plantas necesitan <b>agua</b>, <b>luz</b>, <b>tierra</b> y <b>aire</b>. Si les falta algo, se secan. De una semilla, con agua y calor, nace una planta nueva.</p>'),
        ('Árboles, arbustos y hierbas', '<p>El <b>árbol</b> tiene un tronco alto y duro (pino, limonero). El <b>arbusto</b> tiene varios tallos duros y es más bajo (romero). La <b>hierba</b> tiene el tallo blando (césped, perejil).</p>\n<div class="box tip"><b>Experimento</b> Pon una legumbre en un vaso con algodón mojado y mira cómo germina.</div>'),
    ],
    reel='c2p-t4-plantas', sim=('planta2', '¿Qué necesita la planta?', 'Quita o pon agua, luz y tierra y mira qué le pasa a la planta.'),
    ejemplos=[
        dict(t='Partes', enun='¿Qué parte de la planta bebe el agua?',
             sol='<p>Está bajo tierra.</p><p class="sol-ok">La raíz.</p>'),
        dict(t='Necesita', enun='Dejas una planta en un armario oscuro. ¿Qué le pasa?',
             sol='<p>Le falta luz.</p><p class="sol-ok">Se pone mustia y amarilla.</p>'),
        dict(t='Tipo', enun='El limonero, ¿es árbol, arbusto o hierba?',
             sol='<p>Tiene un tronco alto.</p><p class="sol-ok">Es un árbol.</p>'),
    ],
    test=[
        dict(q='Las semillas están en…', o=[
            ('el fruto', True, 'Dentro.'),
            ('la raíz', False, 'No.'),
            ('el tallo', False, 'No.'),
            ('las hojas', False, 'No.')]),
        dict(q='Las plantas necesitan…', o=[
            ('agua, luz, tierra y aire', True, 'Todo eso.'),
            ('solo agua', False, 'Falta más.'),
            ('oscuridad', False, 'No.'),
            ('chucherías', False, 'No.')]),
        dict(q='El tallo blando es de…', o=[
            ('una hierba', True, 'Como el césped.'),
            ('un árbol', False, 'Es duro.'),
            ('un arbusto', False, 'Es duro.'),
            ('un pino', False, 'Es árbol.')]),
        dict(q='Las hojas fabrican…', o=[
            ('el alimento de la planta', True, 'Con la luz.'),
            ('las raíces', False, 'No.'),
            ('piedras', False, 'No.'),
            ('agua salada', False, 'No.')]),
    ],
    trucos=['Raíz, tallo, hojas, flor, fruto.', 'Agua, luz, tierra y aire.'],
    errores=['Pensar que las plantas no necesitan luz.', 'Arrancar flores en el campo.', 'Regar demasiado: también se estropean.'],
    videos=[('wBjaQuyMr18', 'La planta y sus partes', 'Smile and Learn - Español')],
    mas='<p>Plantad en familia unas semillas de lenteja o de judía y medid cuánto crecen.</p>',
)
