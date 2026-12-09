from svgs import *
from ._fig import circ, pt, tabla, math


def figs():
    O, k = (90, 130), 90 ** 2
    rk = math.sqrt(k)
    b = circ(*O, rk, C6, 1.4, '5 4') + txt(14, O[1] + rk + 16, 'circunferencia de puntos dobles (r = √k)', C6, 10.5, 'start')
    for ang, d, lab, c in ((20, 55, 'P', AC), (-25, 140, 'Q', C4)):
        a = math.radians(ang)
        P = (O[0] + d * math.cos(a), O[1] - d * math.sin(a))
        d2 = k / d
        P2 = (O[0] + d2 * math.cos(a), O[1] - d2 * math.sin(a))
        far = max(d, d2) + 20
        b += line(O[0], O[1], O[0] + far * math.cos(a), O[1] - far * math.sin(a), MU, 1, '3 3')
        b += pt(*P, lab, c, 4, -8) + pt(*P2, lab + '′', c, 4, 14)
    # recta x = O.x + 150 que no pasa por O → circunferencia por O
    xr = O[0] + 150
    b += line(xr, 15, xr, 245, AC, 2) + txt(xr + 6, 26, 'r', AC, 13, 'start', True)
    rc = k / 150 / 2
    b += circ(O[0] + rc, O[1], rc, AC, 2, '6 3') + txt(O[0] + rc, O[1] + rc + 14, "r′", AC, 12, 'middle', True)
    b += pt(*O, 'O', FG, -16, 4)
    b += txt(220, 268, 'OP · OP′ = k   (P y P′ alineados con O)', FG, 12, 'middle', True)
    f1 = svg(420, 278, b, 'Inversión de centro O y potencia k: pares de puntos inversos y una recta que se transforma en circunferencia')
    rows = [('Recta por O', 'se transforma en sí misma', AC), ('Recta que no pasa por O', 'circunferencia que pasa por O', C4),
            ('Circunf. por O', 'recta (perpendicular a la línea OC)', C6), ('Circunf. que no pasa por O', 'otra circunferencia', C3),
            ('Ángulos', 'se conservan (conforme)', C5), ('Tangencia', 'se conserva', MU)]
    f2 = tabla(rows, x2=190, size=12, label='Propiedades de la inversión')
    return [('Inversión de centro O', f1, 'Los puntos interiores a la circunferencia de puntos dobles pasan fuera y viceversa. La recta r se convierte en la circunferencia r′ que pasa por O.'),
            ('Qué se transforma en qué', f2, 'La inversión conserva ángulos y tangencias: por eso simplifica los problemas de Apolonio con circunferencias.')]


T = dict(
    n=3, id='inversion', titulo='Inversión: definición, propiedades y aplicaciones', bloque='Fundamentos geométricos', saberes=['A3', 'A2'],
    objetivo='Definir la inversión, hallar inversos de puntos, rectas y circunferencias, y aplicarla para simplificar problemas de tangencias.',
    flash=[
        'Inversión de centro O y potencia k: a cada P le corresponde P′ en la recta OP con OP · OP′ = k.',
        'Si k > 0, P y P′ están del mismo lado de O; si k < 0, a lados opuestos.',
        'Circunferencia de puntos dobles (k > 0): radio √k; sus puntos son inversos de sí mismos.',
        'Recta por O → ella misma. Recta que no pasa por O ↔ circunferencia que pasa por O.',
        'Circunferencia que no pasa por O → otra circunferencia. Se conservan ángulos y tangencias.',
    ],
    cero=[
        'La inversión es como un espejo circular: lo que está cerca del centro se va lejos y lo lejano se acerca.',
        'Tiene una propiedad mágica: convierte algunas circunferencias en rectas, y las rectas son mucho más fáciles de manejar.',
        'Por eso se usa para resolver tangencias difíciles: se invierte, se resuelve el problema fácil y se deshace la inversión.',
    ],
    fondo=[
        ('Definición y construcción', r'''<p>La <b>inversión</b> de centro <b>O</b> y potencia <b>k</b> (k ≠ 0) es la transformación que asocia a cada punto P ≠ O el punto P′ de la recta OP tal que <b>OP · OP′ = k</b>. Es <b>involutiva</b>: el inverso de P′ es P. Si k &gt; 0 (inversión positiva) existe la <b>circunferencia de puntos dobles</b>, de centro O y radio √k. Construcción del inverso de un punto exterior P: se trazan las tangentes desde P a la circunferencia de puntos dobles; la cuerda que une los puntos de tangencia corta a OP en P′ (por el triángulo rectángulo, OT² = OP·OP′). Si P es interior, se traza la perpendicular a OP por P, y las tangentes en sus cortes con la circunferencia se encuentran en P′. Dos pares de puntos inversos P, P′, Q, Q′ (no alineados con O) son <b>concíclicos</b>: esta propiedad permite hallar inversos con una circunferencia auxiliar.</p>'''),
        ('Figuras inversas', r'''<p>Una <b>recta que pasa por O</b> es doble (se transforma en sí misma, aunque sus puntos se mueven). Una <b>recta que no pasa por O</b> se transforma en una <b>circunferencia que pasa por O</b>, cuyo centro está en la perpendicular desde O a la recta: basta invertir el pie A de esa perpendicular, y OA′ es el diámetro. Recíprocamente, una circunferencia que pasa por O se transforma en una recta perpendicular a su diámetro por O. Una <b>circunferencia que no pasa por O</b> se transforma en otra circunferencia; ojo: el centro de la imagen <b>no</b> es el inverso del centro. Las circunferencias ortogonales a la de puntos dobles son <b>dobles</b>. La inversión es <b>conforme</b>: conserva los ángulos entre curvas y, por tanto, las tangencias.</p>'''),
        ('Aplicación a tangencias', r'''<p>Para trazar las circunferencias que pasan por un punto P y son tangentes a dos circunferencias (PCC), se toma una inversión de centro P y potencia la de P respecto a una de ellas (que queda doble). La otra circunferencia se invierte. Las soluciones, que pasan por P, se convierten en <b>rectas</b> tangentes a las dos circunferencias transformadas: tangentes comunes, fáciles de trazar. Después se invierten esas rectas para obtener las circunferencias buscadas. Así se evitan tanteos y se obtienen todas las soluciones.</p>
<div class="box trap"><b>Cuidado</b> El centro de la circunferencia inversa no es el inverso del centro: invierte dos puntos diametralmente opuestos sobre la recta que pasa por O.</div>'''),
    ],
    reel='d-t3-inversion', sim=('inversion', 'Espejo circular', 'Ajusta la potencia de la inversión y mueve un punto o una recta: el simulador dibuja su inverso y comprueba OP · OP′ = k.'),
    ejemplos=[
        dict(t='Calcula', enun=r'''<p>Inversión de centro O y k = 1600 mm². Un punto P está a 25 mm de O. ¿Dónde está P′? ¿Y el radio de la circunferencia de puntos dobles?</p>''',
             sol=r'''<p>OP′ = k / OP = 1600 / 25 = <b>64 mm</b>, en la semirrecta OP. Radio de puntos dobles: √1600 = <b>40 mm</b>. P es interior (25 &lt; 40) y P′ exterior (64 &gt; 40).</p>'''),
        dict(t='Construye', enun=r'''<p>Halla la figura inversa de una recta r situada a 50 mm de O, con k = 2500 mm².</p>''',
             sol=r'''<p>Traza la perpendicular desde O a r; su pie es A, con OA = 50 mm. A′ está en OA con OA′ = 2500/50 = 50 mm: <b>A′ = A</b> (r es tangente a la circunferencia de puntos dobles). La imagen es la circunferencia de diámetro OA, es decir, de centro el punto medio de OA y radio 25 mm, que pasa por O y es tangente a r en A.</p>'''),
        dict(t='Razona', enun=r'''<p>¿Por qué la inversión ayuda en el caso PCC?</p>''',
             sol=r'''<p>Con centro en P, las circunferencias solución (que pasan por P) se convierten en <b>rectas</b>. Como se conservan las tangencias, esas rectas deben ser tangentes a las circunferencias transformadas. Trazar tangentes comunes a dos circunferencias es un problema conocido; después se deshace la inversión.</p>'''),
    ],
    test=[
        dict(q='Si OP = 20 y k = 400, OP′ vale…', o=[('20', True, '400/20 = 20: P es doble.'), ('40', False, 'No.'), ('10', False, 'No.'), ('400', False, 'No.')]),
        dict(q='Una recta que no pasa por el centro de inversión se transforma en…', o=[
            ('Una circunferencia que pasa por O', True, 'Propiedad básica.'),
            ('Otra recta', False, 'Solo si pasa por O.'),
            ('Una circunferencia que no pasa por O', False, 'No.'),
            ('Un punto', False, 'No.')]),
        dict(q='La inversión conserva…', o=[('Los ángulos y las tangencias', True, 'Es conforme.'), ('Las distancias', False, 'No.'), ('Las áreas', False, 'No.'), ('Los centros', False, 'No.')]),
        dict(q='Con k < 0, P y P′ están…', o=[('A lados opuestos de O', True, 'Inversión negativa.'), ('Del mismo lado', False, 'Eso es k > 0.'), ('En el mismo punto', False, 'No.'), ('En una perpendicular', False, 'No.')]),
    ],
    trucos=['Pares inversos son concíclicos: con un par conocido y una circunferencia auxiliar hallas cualquier otro.', 'Para invertir una recta, invierte solo el pie de la perpendicular desde O.', 'Elige el centro de inversión en un punto dato: las soluciones que pasan por él se vuelven rectas.'],
    errores=['Invertir el centro de una circunferencia para hallar el centro de la imagen.', 'Olvidar que el inverso está en la misma semirrecta (k > 0).', 'Confundir inversión con simetría central.'],
    videos=[('YRvqyQdDNbA', 'Ejercicio de inversión resuelto (EVAU Madrid 2023)', 'Di.Técnico')],
    mas=r'''<p>La inversión forma parte de las transformaciones de Möbius, en las que se basa la carta de Smith que se usa en ingeniería de telecomunicaciones (una titulación de la Universidad Politécnica de Cartagena). Explora la herramienta «Inversión» de <a href="https://www.geogebra.org/geometry" rel="noopener" target="_blank">GeoGebra</a>.</p>''',
)
