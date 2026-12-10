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
    objetivo='Mezclar colores primarios para obtener secundarios, distinguir gamas cálidas, frías y neutras, reconocer colores complementarios y usar el color para expresar emociones.',
    flash=[
        'Primarios: amarillo, rojo (magenta) y azul (cian).',
        'Secundarios: naranja, verde y violeta.',
        'Complementarios: opuestos en el círculo, como el azul y el naranja.',
        'Cálidos (rojo, naranja, amarillo) y fríos (azul, verde, violeta).',
        'Blanco aclara y negro oscurece.',
    ],
    cero=[
        'Amarillo + azul = verde, como el de la huerta.',
        'El naranja del atardecer es un color cálido.',
        'Una camiseta naranja destaca mucho sobre el mar azul: son complementarios.',
    ],
    fondo=[
        ('Mezclar pinturas', r'''<p>Los <b>colores primarios</b> no se pueden conseguir mezclando otros: amarillo, rojo y azul. Las impresoras usan sus versiones más puras: amarillo, <b>magenta</b> y <b>cian</b>.</p>
<p>Al mezclar dos primarios a partes iguales salen los <b>secundarios</b>: amarillo + rojo = <b>naranja</b>; amarillo + azul = <b>verde</b>; rojo + azul = <b>violeta</b>. Si cambias la cantidad, cambia el tono: más amarillo da un verde más claro y alegre.</p>'''),
        ('Gamas y emociones', r'''<p>Los colores <b>cálidos</b> recuerdan al sol y al fuego y transmiten alegría o energía. Los <b>fríos</b> recuerdan al agua y a la noche y transmiten calma o tristeza. Los <b>neutros</b> son el blanco, el negro y los grises.</p>
<p>Los <b>complementarios</b> están enfrentados en el círculo cromático (amarillo y violeta, rojo y verde, azul y naranja). Juntos producen mucho contraste: por eso se usan en carteles.</p>'''),
        ('Luz y pantallas', r'''<p>La luz se mezcla de otra forma que las pinturas: en una pantalla, rojo, verde y azul juntos dan <b>blanco</b>. Lo estudiarás en ESO.</p>
<div class="box tip"><b>Idea</b> Mezcla en la paleta poco a poco: añade el color oscuro al claro, y no al revés.</div>'''),
    ],
    reel='a5p-t3-color', sim=('paleta', 'Mezcla colores', 'Elige dos pinturas y mira qué color sale, si es cálido o frío y qué pasa con el blanco y el negro.'),
    ejemplos=[
        dict(t='Mezcla', enun='Solo tienes amarillo, rojo y azul. ¿Cómo consigues un verde para pintar un limonero?',
             sol='<p>El verde es secundario.</p><p class="sol-ok">Mezclando amarillo y azul; con más amarillo, un verde más claro.</p>'),
        dict(t='Contraste', enun='Diseñas un cartel con fondo azul. ¿De qué color pones el título para que destaque?',
             sol='<p>El complementario del azul está enfrente en el círculo.</p><p class="sol-ok">Naranja.</p>'),
        dict(t='Emoción', enun='Quieres pintar un paisaje tranquilo de noche. ¿Qué gama usas?',
             sol='<p>La noche y la calma se asocian al frío.</p><p class="sol-ok">Una gama fría: azules, violetas y verdes oscuros.</p>'),
    ],
    test=[
        dict(q='Amarillo + rojo =', o=[
            ('naranja', True, 'Secundario.'),
            ('verde', False, 'Eso es amarillo + azul.'),
            ('violeta', False, 'Eso es rojo + azul.'),
            ('marrón', False, 'No.')]),
        dict(q='¿Cuál es un color frío?', o=[
            ('el azul', True, 'Recuerda al agua.'),
            ('el rojo', False, 'Es cálido.'),
            ('el naranja', False, 'Es cálido.'),
            ('el amarillo', False, 'Es cálido.')]),
        dict(q='El complementario del rojo es el…', o=[
            ('verde', True, 'Están enfrentados.'),
            ('naranja', False, 'Está al lado.'),
            ('violeta', False, 'Está al lado.'),
            ('rosa', False, 'No.')]),
        dict(q='Para aclarar un color se añade…', o=[
            ('blanco', True, 'Da tonos pastel.'),
            ('negro', False, 'Oscurece.'),
            ('agua sucia', False, 'No.'),
            ('su complementario', False, 'Lo apaga.')]),
    ],
    trucos=['Primarios: «amarillo, rojo y azul, los demás los haces tú».', 'Para recordar los complementarios, busca el color de enfrente en el círculo.'],
    errores=['Echar mucho negro de golpe: oscurece demasiado.', 'Pensar que la luz y la pintura se mezclan igual.', 'Usar complementarios en todo: cansa la vista.'],
    videos=[('HV33Wrfh7f8', 'Los colores primarios y secundarios', 'Happy Learning Español')],
    mas=r'''<p>Fabrica tu propio círculo cromático con témperas y guárdalo en el cuaderno. Observa los colores de una fiesta de tu pueblo: ¿predominan los cálidos o los fríos?</p>''',
)
