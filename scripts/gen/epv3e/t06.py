from svgs import *
from ._fig import tabla


def figs():
    b = ''
    H, x0, top = 240, 60, 10
    hh = H / 8
    for k in range(9):
        y = top + k * hh
        b += line(30, y, 200, y, MU, .6, dash=True) + txt(22, y + 4, str(k), MU, 10, 'end')
    cx = 115
    b += f'<ellipse cx="{cx}" cy="{top + hh / 2}" rx="{hh * .36}" ry="{hh * .48}" fill="{C4}" fill-opacity=".35" stroke="{C4}"/>'
    b += f'<path d="M{cx - 30},{top + hh * 1.3} L{cx + 30},{top + hh * 1.3} L{cx + 20},{top + hh * 4} L{cx - 20},{top + hh * 4} Z" fill="{AC}" fill-opacity=".25" stroke="{AC}"/>'
    b += line(cx - 12, top + hh * 4, cx - 16, top + H, AC, 6) + line(cx + 12, top + hh * 4, cx + 16, top + H, AC, 6)
    b += line(cx - 30, top + hh * 1.3, cx - 36, top + hh * 4.2, AC, 5) + line(cx + 30, top + hh * 1.3, cx + 36, top + hh * 4.2, AC, 5)
    for t, k in [('barbilla', 1), ('pezones', 2), ('ombligo', 3), ('pubis: mitad', 4), ('rodillas', 6), ('pies', 8)]:
        b += txt(210, top + k * hh + 4, t, FG, 11, 'start')
    f1 = svg(320, 260, b, 'Canon de 8 cabezas')
    rows = [('Canon', 'medida que se repite para dar proporción (la cabeza)', AC), ('Adulto', 'unas 7,5-8 cabezas de alto', C2), ('Niño pequeño', 'unas 4-5 cabezas: cabeza grande', C3),
            ('Rostro', 'los ojos están a media altura de la cabeza', C4), ('Encaje', 'esquema de líneas y óvalos antes de los detalles', C5), ('Escorzo', 'parte del cuerpo vista en profundidad, se acorta', C6)]
    f2 = tabla(rows, x2=110, size=12, label='Proporción de la figura')
    return [('Canon', f1, 'Proporciones orientativas: cada persona es distinta.'),
            ('Proporción', f2, 'Medir con el lápiz a brazo extendido ayuda a comparar proporciones.')]


T = dict(
    n=6, id='figura', titulo='La figura humana y la proporción', bloque='Representación del espacio y la figura', saberes=['C1'],
    objetivo='Aplicar el concepto de canon para dibujar la figura humana proporcionada, encajar el rostro y la figura en movimiento, y reconocer cómo cambian los cánones en la historia del arte.',
    flash=[
        'Canon: una parte (la cabeza) como unidad de medida.',
        'Adulto ≈ 7,5-8 cabezas; la mitad del cuerpo está en la cadera.',
        'Ojos a la mitad de la cabeza; nariz y boca en la mitad inferior.',
        'Encajar primero con líneas y óvalos, detallar después.',
        'Cánones históricos: Policleto 7, Lisipo 8, manierismo más alargado.',
    ],
    cero=[
        'Dibujar personas se aprende midiendo.',
        'La cabeza sirve de regla para el resto del cuerpo.',
        'Primero la estructura, luego los detalles.',
    ],
    fondo=[
        ('El canon', r'''<p>Un <b>canon</b> es una regla de proporción. En el dibujo de la figura se usa la <b>altura de la cabeza</b>: un adulto mide unas 7,5 u 8 cabezas; un niño pequeño, unas 4 o 5. La mitad del cuerpo está a la altura de la cadera; los brazos caídos llegan a medio muslo. En la Grecia clásica, Policleto propuso 7 cabezas y Lisipo 8; los manieristas alargaron las figuras.</p>'''),
        ('El rostro', r'''<p>La cabeza se encaja con un óvalo. Los <b>ojos</b> quedan a la mitad de la altura; la <b>nariz</b>, a mitad entre los ojos y la barbilla; la <b>boca</b>, algo por encima de la mitad entre nariz y barbilla. Entre los ojos cabe otro ojo. Las orejas van entre la línea de las cejas y la de la nariz.</p>'''),
        ('Figura en movimiento', r'''<p>Para dibujar poses se traza una <b>línea de acción</b> que recoge el gesto y un esqueleto de líneas y círculos para las articulaciones. El <b>escorzo</b> acorta las partes que se dirigen hacia el espectador. Dibujar del natural (compañeros en el patio, deportistas, maniquíes articulados) es el mejor entrenamiento.</p>
<div class="box trap"><b>Cuidado</b> El error más habitual es dibujar los ojos demasiado arriba: van a mitad de la cabeza.</div>'''),
    ],
    reel='pl3-t6-figura', sim=('canon', 'Canon de la figura', 'Cambia la altura en cabezas y la altura real: verás la figura con su cuadrícula y a qué canon histórico se parece.'),
    ejemplos=[
        dict(t='Medir', enun='Una persona de 176 cm con canon de 8 cabezas. ¿Cuánto mide su cabeza?',
             sol='<p>176 / 8 = 22 cm.</p><p class="sol-ok">22 cm.</p>'),
        dict(t='Rostro', enun='Si dibujas una cabeza de 12 cm de alto, ¿a qué altura van los ojos?',
             sol='<p>A 6 cm, la mitad.</p><p class="sol-ok">Mitad de la cabeza.</p>'),
        dict(t='Historia', enun='¿Por qué las figuras de El Greco parecen tan alargadas?',
             sol='<p>Usa un canon manierista de unas 10 o más cabezas, que alarga las figuras para darles espiritualidad.</p><p class="sol-ok">Canon alargado.</p>'),
    ],
    test=[
        dict(q='Un adulto mide aproximadamente…', o=[
            ('7,5-8 cabezas', True, 'Canon habitual.'),
            ('4 cabezas', False, 'Niño pequeño.'),
            ('12 cabezas', False, 'Exagerado.'),
            ('3 cabezas', False, 'No.')]),
        dict(q='Los ojos se sitúan…', o=[
            ('a la mitad de la cabeza', True, 'Error frecuente: ponerlos arriba.'),
            ('en el tercio superior', False, 'No.'),
            ('junto a la barbilla', False, 'No.'),
            ('en la frente', False, 'No.')]),
        dict(q='El escorzo es…', o=[
            ('el acortamiento de una parte vista en profundidad', True, 'Perspectiva del cuerpo.'),
            ('un tipo de lápiz', False, 'No.'),
            ('un color', False, 'No.'),
            ('una escultura', False, 'No.')]),
        dict(q='El canon de Policleto es de…', o=[
            ('7 cabezas', True, 'Doríforo.'),
            ('8 cabezas', False, 'Lisipo.'),
            ('10 cabezas', False, 'Manierismo.'),
            ('5 cabezas', False, 'No.')]),
    ],
    trucos=['Cabeza = regla.', 'Ojos a la mitad.', 'Línea de acción primero.'],
    errores=['Ojos demasiado altos.', 'Empezar por los detalles.', 'Brazos demasiado cortos.'],
    videos=[('8DFaqbmYkBA', 'Estudio de proporción de la figura humana (Grecia clásica)', 'ROLY HUARI taller de dibujo')],
    mas=r'''<p>Dibuja durante una semana un apunte rápido diario de una persona en movimiento, en menos de dos minutos cada uno.</p>''',
)
