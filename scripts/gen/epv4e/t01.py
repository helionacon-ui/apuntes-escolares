from svgs import *
from ._fig import tabla


def figs():
    b = f'<rect x="10" y="10" width="300" height="200" fill="#e0f2fe" stroke="{MU}"/><rect x="10" y="143" width="300" height="67" fill="#fde68a"/>'
    for k in (1, 2):
        b += line(10 + 100 * k, 10, 10 + 100 * k, 210, C4, 1, dash=True) + line(10, 10 + 66.7 * k, 310, 10 + 66.7 * k, C4, 1, dash=True)
    for x, y in [(110, 76.7), (210, 76.7), (110, 143.3), (210, 143.3)]:
        b += f'<circle cx="{x}" cy="{y}" r="5" fill="{C4}"/>'
    b += f'<rect x="206" y="110" width="8" height="34" fill="#92400e"/><circle cx="210" cy="96" r="22" fill="{C6}"/>' + txt(330, 60, 'Puntos', FG, 12, 'start', True) + txt(330, 76, 'fuertes', FG, 12, 'start', True) + txt(330, 110, 'Horizonte', MU, 11.5, 'start') + txt(330, 126, 'en un tercio', MU, 11.5, 'start')
    f1 = svg(420, 220, b, 'Regla de los tercios')
    rows = [('Punto', 'atrae la mirada; agrupado crea texturas y formas', AC), ('Línea', 'horizontal = calma; vertical = estabilidad; diagonal = movimiento', C2), ('Plano', 'superficie que delimita formas y crea profundidad', C3),
            ('Textura', 'visual (dibujada) o táctil (se puede tocar)', C4), ('Equilibrio', 'simétrico (estático) o asimétrico (dinámico)', C5), ('Ritmo', 'repetición de elementos con un orden', C6)]
    f2 = tabla(rows, x2=110, size=12, label='Elementos y principios del lenguaje visual')
    return [('Composición', f1, 'Colocar el motivo principal en un punto fuerte da dinamismo a la imagen.'),
            ('Lenguaje visual', f2, 'Con pocos elementos se construye cualquier imagen.')]


T = dict(
    n=1, id='lenguaje', titulo='Lenguaje visual y composición', bloque='Lenguaje visual', saberes=['A1'],
    objetivo='Reconocer los elementos básicos del lenguaje visual, analizar cómo se organizan en una imagen y aplicar principios de composición como el equilibrio, el ritmo y la regla de los tercios.',
    flash=[
        'Elementos: punto, línea, plano, color, textura y forma.',
        'Línea horizontal: calma. Vertical: fuerza. Diagonal: movimiento.',
        'Equilibrio simétrico (estable) o asimétrico (dinámico).',
        'Regla de los tercios: el motivo en los cruces de la cuadrícula.',
        'Peso visual: tamaño, color intenso y posición atraen la mirada.',
    ],
    cero=[
        'Toda imagen está hecha de puntos, líneas, manchas y colores.',
        'La forma de colocarlos cambia lo que transmite.',
        'Componer es decidir dónde va cada cosa.',
    ],
    fondo=[
        ('Los elementos', r'''<p>El <b>punto</b> es el elemento mínimo y atrae la atención; muchos puntos crean texturas, como en el puntillismo. La <b>línea</b> marca dirección: las horizontales transmiten calma, las verticales estabilidad y las diagonales movimiento. El <b>plano</b> es una superficie que define formas y, superpuesto, sugiere profundidad. La <b>textura</b> puede ser visual (dibujada) o táctil (se puede tocar, como en un collage).</p>'''),
        ('Composición', r'''<p>Componer es organizar los elementos en el formato. El <b>equilibrio</b> puede ser simétrico, estable y solemne, o asimétrico, más dinámico. El <b>ritmo</b> aparece al repetir elementos con un orden. La <b>regla de los tercios</b> divide el formato en nueve partes iguales; los cuatro cruces son <b>puntos fuertes</b>. Las <b>líneas de fuerza</b> guían la mirada.</p>'''),
        ('Peso visual', r'''<p>Un elemento pesa más visualmente si es grande, de color intenso, contrastado, aislado o situado arriba y a la derecha. Para equilibrar una imagen, un objeto pequeño muy rojo puede compensar uno grande y gris. Observa cómo los carteles de las fiestas de tu localidad colocan el título y la imagen.</p>
<div class="box trap"><b>Cuidado</b> Centrar siempre el motivo no es un error, pero suele dar imágenes estáticas: úsalo cuando busques calma o solemnidad.</div>'''),
    ],
    reel='pl4-t1-lenguaje', sim=('tercios', 'Compón con la regla de los tercios', 'Mueve el motivo por el encuadre y cambia su tamaño: comprueba si está en un punto fuerte y cómo cambia el peso visual.'),
    ejemplos=[
        dict(t='Analizar', enun='Una foto del puerto de Cartagena tiene el horizonte justo en el centro y un barco en el centro. ¿Cómo la mejorarías?',
             sol='<p>Bajar o subir el horizonte a un tercio (según interese más el cielo o el mar) y colocar el barco en un punto fuerte.</p><p class="sol-ok">Tercios.</p>'),
        dict(t='Líneas', enun='¿Qué transmite un cartel lleno de diagonales?',
             sol='<p>Movimiento, energía e inestabilidad: es típico de carteles de deporte o de conciertos.</p><p class="sol-ok">Dinamismo.</p>'),
        dict(t='Equilibrio', enun='En una composición asimétrica hay una gran mancha gris a la izquierda. ¿Cómo la equilibras a la derecha?',
             sol='<p>Con un elemento más pequeño pero con más peso visual: un color intenso o contrastado.</p><p class="sol-ok">Compensar con color.</p>'),
    ],
    test=[
        dict(q='La línea diagonal transmite…', o=[
            ('movimiento', True, 'Inestabilidad y dinamismo.'),
            ('calma', False, 'Horizontal.'),
            ('estabilidad', False, 'Vertical.'),
            ('silencio', False, 'No.')]),
        dict(q='En la regla de los tercios, los puntos fuertes son…', o=[
            ('los cruces de las líneas', True, 'Cuatro puntos.'),
            ('el centro', False, 'No.'),
            ('las esquinas', False, 'No.'),
            ('los bordes', False, 'No.')]),
        dict(q='Una textura que se puede tocar es…', o=[
            ('táctil', True, 'Relieve real.'),
            ('visual', False, 'Solo dibujada.'),
            ('cromática', False, 'No.'),
            ('lineal', False, 'No.')]),
        dict(q='El equilibrio simétrico transmite…', o=[
            ('estabilidad y solemnidad', True, 'Como una fachada clásica.'),
            ('caos', False, 'No.'),
            ('velocidad', False, 'No.'),
            ('humor', False, 'No necesariamente.')]),
    ],
    trucos=['Divide en 3 × 3 antes de colocar.', 'Diagonal = acción.', 'Color intenso pesa más.'],
    errores=['Poner siempre el horizonte en el centro.', 'Llenar todo el formato sin dejar aire.', 'Confundir textura visual y táctil.'],
    videos=[('MLYVEp5sDp0', 'La composición en el arte', 'Ernesto Engel')],
    mas=r'''<p>Haz tres fotos del mismo objeto con el motivo en el centro, en un punto fuerte y en el borde, y compara qué transmite cada una.</p>''',
)
