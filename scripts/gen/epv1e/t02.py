from svgs import *
from ._fig import tabla
import math


def figs():
    cols = ['#eab308', '#a3c614', '#16a34a', '#0d9488', '#2563eb', '#4f46e5', '#7c3aed', '#a21caf', '#dc2626', '#ea580c', '#f97316', '#f59e0b']
    b = ''
    cx, cy = 130, 120
    for i, c in enumerate(cols):
        a0, a1 = math.radians(i * 30 - 105), math.radians(i * 30 - 75)
        p = f'M{cx + 50 * math.cos(a0):.1f},{cy + 50 * math.sin(a0):.1f} L{cx + 100 * math.cos(a0):.1f},{cy + 100 * math.sin(a0):.1f} A100,100 0 0 1 {cx + 100 * math.cos(a1):.1f},{cy + 100 * math.sin(a1):.1f} L{cx + 50 * math.cos(a1):.1f},{cy + 50 * math.sin(a1):.1f} A50,50 0 0 0 {cx + 50 * math.cos(a0):.1f},{cy + 50 * math.sin(a0):.1f} Z'
        b += f'<path d="{p}" fill="{c}" stroke="#fff" stroke-width="2"/>'
    b += txt(cx, cy + 4, 'Círculo', FG, 12, 'middle', True) + txt(cx, cy + 18, 'cromático', FG, 12, 'middle', True)
    b += txt(260, 60, 'Primarios (pigmento):', FG, 12, 'start', True) + txt(260, 78, 'cian, magenta, amarillo', MU, 11.5, 'start')
    b += txt(260, 110, 'Complementarios:', FG, 12, 'start', True) + txt(260, 128, 'opuestos en el círculo', MU, 11.5, 'start')
    b += txt(260, 160, 'Cálidos: rojos, naranjas', C4, 11.5, 'start') + txt(260, 178, 'Fríos: azules, verdes', C2, 11.5, 'start')
    f1 = svg(440, 240, b, 'Círculo cromático')
    rows = [('Síntesis aditiva', 'luz: rojo + verde + azul (RGB) = blanco · pantallas', AC), ('Síntesis sustractiva', 'pigmento: cian + magenta + amarillo (CMY) → negro · imprenta', C2),
            ('Tono', 'el color en sí: rojo, azul…', C3), ('Saturación', 'pureza o intensidad del color', C4), ('Luminosidad', 'claridad u oscuridad', C5), ('Armonía', 'colores vecinos en el círculo; contraste: opuestos', C6)]
    f2 = tabla(rows, x2=140, size=12, label='Teoría del color')
    return [('Círculo cromático', f1, 'Los colores opuestos se refuerzan entre sí cuando se colocan juntos.'),
            ('Teoría del color', f2, 'La pantalla mezcla luz; la impresora, pigmentos.')]


T = dict(
    n=2, id='color', titulo='El color', bloque='Lenguaje visual', saberes=['A2'],
    objetivo='Explicar la síntesis aditiva y sustractiva, usar el círculo cromático para crear armonías y contrastes, describir un color por tono, saturación y luminosidad y analizar su significado.',
    flash=[
        'Luz (aditiva): RGB; los tres juntos dan blanco.',
        'Pigmento (sustractiva): CMY; juntos tienden al negro.',
        'Complementarios: opuestos en el círculo (rojo-verde, azul-naranja, amarillo-violeta).',
        'Cualidades: tono, saturación y luminosidad.',
        'Cálidos (avanzan, energía) y fríos (se alejan, calma).',
    ],
    cero=[
        'El color es luz que llega a nuestros ojos.',
        'En la pantalla se mezcla luz; con pinturas, pigmentos.',
        'Cada color provoca sensaciones distintas.',
    ],
    fondo=[
        ('Luz y pigmento', r'''<p>Vemos un objeto rojo porque refleja la luz roja y absorbe el resto. En la <b>síntesis aditiva</b> (luz: pantallas, proyectores) los primarios son <b>rojo, verde y azul</b> (RGB): sumados dan blanco. En la <b>síntesis sustractiva</b> (pigmentos, imprenta) los primarios son <b>cian, magenta y amarillo</b> (CMY): cada uno resta luz y juntos tienden al negro; por eso las impresoras añaden tinta negra (CMYK).</p>'''),
        ('Cualidades y armonías', r'''<p>Un color se describe por su <b>tono</b> (rojo, verde…), su <b>saturación</b> (más puro o más agrisado) y su <b>luminosidad</b> (más claro u oscuro). En el <b>círculo cromático</b>, los colores vecinos forman <b>armonías</b> tranquilas y los opuestos (<b>complementarios</b>) crean <b>contraste</b>: un naranja junto a un azul vibra más.</p>'''),
        ('Significado del color', r'''<p>Los colores <b>cálidos</b> (rojos, naranjas, amarillos) parecen acercarse y transmiten energía; los <b>fríos</b> (azules, verdes) se alejan y transmiten calma. El significado depende de la cultura: el blanco es luto en algunos países asiáticos. Observa el azul del Mediterráneo y el ocre de la tierra en la pintura de paisajes de la Región.</p>
<div class="box trap"><b>Cuidado</b> En pintura escolar se habla de «rojo, amarillo y azul» como primarios, pero los primarios exactos de pigmento son magenta, amarillo y cian.</div>'''),
    ],
    reel='pl1-t2-color', sim=('rgb', 'Mezclador de color luz', 'Mueve los deslizadores de rojo, verde y azul: verás el color, su código y su complementario.'),
    ejemplos=[
        dict(t='Aditiva', enun='¿Qué color sale en una pantalla con rojo y verde al máximo y azul a cero?',
             sol='<p>Amarillo: rgb(255, 255, 0).</p><p class="sol-ok">Amarillo.</p>'),
        dict(t='Complementarios', enun='Diseñas un cartel con fondo azul. ¿De qué color pondrías el título para que destaque?',
             sol='<p>Naranja, su complementario: máximo contraste.</p><p class="sol-ok">Naranja.</p>'),
        dict(t='Cualidades', enun='Describe la diferencia entre un rosa pálido y un rojo intenso.',
             sol='<p>Tono parecido (rojo), pero el rosa tiene más luminosidad y menos saturación.</p><p class="sol-ok">Saturación y luminosidad.</p>'),
    ],
    test=[
        dict(q='Los primarios de la luz son…', o=[
            ('rojo, verde y azul', True, 'RGB.'),
            ('cian, magenta y amarillo', False, 'Pigmento.'),
            ('blanco y negro', False, 'No.'),
            ('rojo, amarillo y azul', False, 'Aproximación escolar de pigmentos.')]),
        dict(q='El complementario del amarillo es…', o=[
            ('el violeta', True, 'Opuesto en el círculo.'),
            ('el verde', False, 'Vecino.'),
            ('el naranja', False, 'Vecino.'),
            ('el rojo', False, 'No.')]),
        dict(q='La saturación indica…', o=[
            ('la pureza del color', True, 'Intenso o agrisado.'),
            ('lo claro u oscuro', False, 'Luminosidad.'),
            ('el nombre del color', False, 'Tono.'),
            ('la temperatura', False, 'No.')]),
        dict(q='Los colores cálidos parecen…', o=[
            ('acercarse', True, 'Avanzan.'),
            ('alejarse', False, 'Eso los fríos.'),
            ('desaparecer', False, 'No.'),
            ('no tener luz', False, 'No.')]),
    ],
    trucos=['Pantalla: RGB. Papel: CMYK.', 'Opuestos = contraste.', 'Tono, saturación, luminosidad.'],
    errores=['Mezclar los sistemas de luz y pigmento.', 'Pensar que el significado del color es universal.', 'Abusar de colores saturados.'],
    videos=[('y5E4JkGczv0', 'Círculo cromático: colores terciarios y complementarios', 'Ideas para Decorar')],
    mas=r'''<p>Crea una paleta de cinco colores inspirada en un paisaje de la Región (Calblanque, la huerta, el Altiplano) y anota sus códigos.</p>''',
)
