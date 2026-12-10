import math
from svgs import *
from ._fig import tabla


def figs():
    cols = [('amarillo', '#facc15'), ('naranja', '#f97316'), ('rojo', '#db2777'), ('violeta', '#7c3aed'), ('azul', '#0ea5e9'), ('verde', '#22a046')]
    b = ''
    cx, cy, R = 150, 115, 85
    for i, (n, c) in enumerate(cols):
        a0, a1 = math.radians(-90 + i * 60 - 30), math.radians(-90 + i * 60 + 30)
        x0, y0, x1, y1 = cx + R * math.cos(a0), cy + R * math.sin(a0), cx + R * math.cos(a1), cy + R * math.sin(a1)
        b += f'<path d="M{cx} {cy} L{x0:.1f} {y0:.1f} A{R} {R} 0 0 1 {x1:.1f} {y1:.1f} Z" fill="{c}" stroke="#fff" stroke-width="2"/>'
        am = math.radians(-90 + i * 60)
        b += txt(cx + (R + 22) * math.cos(am), cy + (R + 22) * math.sin(am) + 5, n, FG, 13, 'middle', i % 2 == 0)
    b += f'<circle cx="{cx}" cy="{cy}" r="26" fill="#fff"/>'
    b += txt(340, 70, 'negrita = primario', FG, 13, 'middle', True) + txt(340, 92, 'normal = secundario', FG, 13)
    b += txt(340, 135, 'Opuestos en el círculo:', MU, 12) + txt(340, 153, 'complementarios', AC, 13, 'middle', True)
    f1 = svg(430, 235, b, 'Círculo cromático')
    rows = [('Cálidos', 'amarillo, naranja, rojo: alegría, calor', C4), ('Fríos', 'azul, verde, violeta: calma, frescor', C2), ('Neutros', 'blanco, negro y grises', MU),
            ('Aclarar', 'añadir blanco', C3), ('Oscurecer', 'añadir negro (poco)', C5)]
    f2 = tabla(rows, x2=130, size=15, label='Gamas de color')
    return [('Primarios y secundarios', f1, 'Con los tres primarios y el blanco puedes conseguir casi todos los colores.'),
            ('Cálidos y fríos', f2, 'Un atardecer en Calblanque usa una gama cálida; el fondo del mar, una fría.')]


T = dict(
    n=3, id='color', titulo='El color', bloque='Creación e interpretación', saberes=['B2'],
    objetivo='Conocer los colores primarios y secundarios, mezclarlos, distinguir colores cálidos y fríos y usar el blanco y el negro para aclarar y oscurecer.',
    flash=[
        'Primarios: amarillo, magenta (rojo) y cian (azul).',
        'Secundarios: naranja, verde y violeta.',
        'Cálidos: amarillo, naranja, rojo.',
        'Fríos: azul, verde, violeta.',
        'Blanco aclara; negro oscurece.',
    ],
    cero=[
        'Amarillo + azul = verde, como los campos de la huerta.',
        'Un atardecer en el Mar Menor tiene colores cálidos.',
        'Con poco negro basta para oscurecer mucho.',
    ],
    fondo=[
        ('Primarios y secundarios', r'''<p>Los colores <b>primarios</b> no salen de ninguna mezcla: <b>amarillo</b>, <b>magenta</b> (un rojo rosado) y <b>cian</b> (un azul claro). Mezclando dos primarios salen los <b>secundarios</b>: amarillo + magenta = <b>naranja</b>; amarillo + cian = <b>verde</b>; magenta + cian = <b>violeta</b>.</p>'''),
        ('Cálidos y fríos', r'''<p>Los colores <b>cálidos</b> (amarillo, naranja, rojo) recuerdan al sol y al fuego. Los <b>fríos</b> (azul, verde, violeta) recuerdan al agua y al hielo. El blanco, el negro y los grises son <b>neutros</b>.</p>'''),
        ('Aclarar y oscurecer', r'''<p>Si añades <b>blanco</b> a un color, se aclara; si añades <b>negro</b>, se oscurece. Empieza siempre con poca cantidad y ve añadiendo.</p>
<div class="box tip"><b>Experimento</b> Con témperas amarilla, magenta y cian, pinta tu propio círculo de colores.</div>'''),
    ],
    reel='a4p-t3-color', sim=('paleta', 'Mezcla colores', 'Elige dos pinturas y mira qué color sale, si es cálido o frío y qué pasa con el blanco y el negro.'),
    ejemplos=[
        dict(t='Mezcla', enun='¿Qué colores mezclas para conseguir naranja?',
             sol='<p>Dos primarios.</p><p class="sol-ok">Amarillo y magenta (rojo).</p>'),
        dict(t='Gama', enun='Vas a pintar un paisaje de invierno. ¿Qué gama usas?',
             sol='<p>Frío.</p><p class="sol-ok">Colores fríos: azules, violetas y blancos.</p>'),
        dict(t='Aclarar', enun='Tienes azul y quieres azul cielo. ¿Qué añades?',
             sol='<p>Más claro.</p><p class="sol-ok">Blanco, poco a poco.</p>'),
    ],
    test=[
        dict(q='Amarillo + azul (cian) =', o=[
            ('verde', True, 'Secundario.'),
            ('naranja', False, 'Amarillo + rojo.'),
            ('violeta', False, 'Rojo + azul.'),
            ('marrón', False, 'No.')]),
        dict(q='¿Cuál es un color cálido?', o=[
            ('naranja', True, 'Como el fuego.'),
            ('azul', False, 'Frío.'),
            ('verde', False, 'Frío.'),
            ('violeta', False, 'Frío.')]),
        dict(q='Para oscurecer un color se añade…', o=[
            ('negro', True, 'Poco a poco.'),
            ('blanco', False, 'Aclara.'),
            ('agua', False, 'Lo hace más transparente.'),
            ('amarillo', False, 'Cambia el color.')]),
        dict(q='¿Cuál NO es primario?', o=[
            ('verde', True, 'Es secundario.'),
            ('amarillo', False, 'Primario.'),
            ('magenta', False, 'Primario.'),
            ('cian', False, 'Primario.')]),
    ],
    trucos=['Tres primarios + blanco = casi todos los colores.', 'Negro, siempre poquito.'],
    errores=['Echar mucho negro de golpe.', 'Mezclar todos los colores: sale marrón.', 'No limpiar el pincel entre colores.'],
    videos=[('HV33Wrfh7f8', 'Los colores primarios y secundarios', 'Happy Learning Español')],
    mas=r'''<p>Busca en tu casa objetos de los seis colores del círculo cromático y fotografíalos juntos.</p>''',
)
