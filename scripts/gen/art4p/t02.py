from svgs import *
from ._fig import tabla


def figs():
    b = ''
    b += txt(55, 24, 'Punto', AC, 14, 'middle', True)
    for x, y, r in ((30, 50, 4), (55, 70, 7), (80, 48, 3), (42, 92, 5), (72, 100, 9)):
        b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{AC}"/>'
    b += txt(190, 24, 'Líneas', C4, 14, 'middle', True)
    b += line(130, 45, 250, 45, C4, 3)
    b += f'<path d="M130 70 Q160 50 190 70 T250 70" fill="none" stroke="{C4}" stroke-width="3"/>'
    b += f'<polyline points="130,105 150,85 170,105 190,85 210,105 230,85 250,105" fill="none" stroke="{C4}" stroke-width="3"/>'
    b += txt(330, 24, 'Formas', C2, 14, 'middle', True)
    b += f'<circle cx="300" cy="62" r="22" fill="{C2}" opacity=".7"/><rect x="335" y="42" width="40" height="40" fill="{C3}" opacity=".7"/>'
    b += f'<polygon points="318,120 340,88 362,120" fill="{C5}" opacity=".7"/>'
    b += txt(190, 132, 'recta · curva · quebrada', MU, 12)
    f1 = svg(400, 145, b, 'Punto, línea y forma')
    rows = [('Simétrica', 'igual a los dos lados: calma', AC), ('Asimétrica', 'distinta: movimiento', C4), ('Tercios', 'lo importante en un cruce', C2), ('Textura visual', 'se ve, pero no se toca', C3), ('Textura táctil', 'se nota al tocar', C5)]
    f2 = tabla(rows, x2=150, size=15, label='Composición y textura')
    return [('Los elementos básicos', f1, 'Con puntos, líneas y formas se puede dibujar todo.'),
            ('Ordenar la imagen', f2, 'Componer es decidir dónde colocar cada cosa en el papel.')]


T = dict(
    n=2, id='lenguaje', titulo='Punto, línea, forma y textura', bloque='Creación e interpretación', saberes=['B2'],
    objetivo='Usar el punto, la línea, la forma y la textura para dibujar y componer imágenes, distinguiendo líneas rectas, curvas y quebradas y formas geométricas y libres.',
    flash=[
        'El punto es la marca más pequeña.',
        'Líneas rectas, curvas, quebradas y onduladas.',
        'Formas geométricas: círculo, cuadrado, triángulo.',
        'Textura: cómo es una superficie al tocarla o al verla.',
        'Componer: decidir dónde va cada cosa.',
    ],
    cero=[
        'Las olas del mar se dibujan con líneas onduladas.',
        'Una ventana es un rectángulo.',
        'La corteza de un pino tiene una textura rugosa.',
    ],
    fondo=[
        ('Punto y línea', r'''<p>El <b>punto</b> es la marca más pequeña. Muchos puntos juntos forman manchas y sombras. Las <b>líneas</b> pueden ser <b>rectas</b>, <b>curvas</b>, <b>quebradas</b> (en zigzag) u <b>onduladas</b>. Las líneas rectas transmiten calma; las quebradas, movimiento.</p>'''),
        ('Formas y texturas', r'''<p>Las <b>formas</b> pueden ser <b>geométricas</b> (círculo, cuadrado, triángulo, rectángulo) u <b>orgánicas</b> o libres (una hoja, una nube). La <b>textura</b> es cómo es una superficie: <b>lisa</b> o <b>rugosa</b>, suave o áspera.</p>'''),
        ('Componer', r'''<p>Componer es colocar los elementos en el papel. Una composición <b>simétrica</b> es igual a los dos lados y da calma; una <b>asimétrica</b> da movimiento. Un truco: pon lo más importante un poco a un lado, no siempre en el centro.</p>
<div class="box tip"><b>Experimento</b> Pon un papel sobre una moneda o una hoja y frota con una cera: aparece su textura.</div>'''),
    ],
    reel='a4p-t2-lineas', sim=('tercios', 'Compón tu cuadro', 'Mueve el círculo y cambia su tamaño. Descubre dónde queda mejor lo importante.'),
    ejemplos=[
        dict(t='Líneas', enun='¿Con qué líneas dibujarías un rayo?',
             sol='<p>Cambia de dirección de golpe.</p><p class="sol-ok">Con líneas quebradas.</p>'),
        dict(t='Formas', enun='¿Qué formas geométricas ves en una casa dibujada?',
             sol='<p>Tejado y paredes.</p><p class="sol-ok">Un triángulo (tejado) y cuadrados o rectángulos (paredes y ventanas).</p>'),
        dict(t='Textura', enun='Di un objeto liso y otro rugoso.',
             sol='<p>Al tocarlo.</p><p class="sol-ok">Liso: un cristal. Rugoso: una piedra o una lija.</p>'),
    ],
    test=[
        dict(q='Una línea en zigzag es…', o=[
            ('quebrada', True, 'Cambia de dirección.'),
            ('recta', False, 'No.'),
            ('curva', False, 'No.'),
            ('un punto', False, 'No.')]),
        dict(q='Una hoja de árbol es una forma…', o=[
            ('orgánica', True, 'De la naturaleza.'),
            ('geométrica', False, 'No es un polígono exacto.'),
            ('cuadrada', False, 'No.'),
            ('recta', False, 'No.')]),
        dict(q='La corteza de un árbol tiene textura…', o=[
            ('rugosa', True, 'Áspera.'),
            ('lisa', False, 'No.'),
            ('transparente', False, 'No es una textura.'),
            ('líquida', False, 'No.')]),
        dict(q='Una composición igual a los dos lados es…', o=[
            ('simétrica', True, 'Como un espejo.'),
            ('asimétrica', False, 'Es distinta a cada lado.'),
            ('quebrada', False, 'No.'),
            ('rugosa', False, 'No.')]),
    ],
    trucos=['Recta calma, quebrada movimiento.', 'Lo importante, un poco a un lado.'],
    errores=['Dibujar siempre todo en el centro y pequeño.', 'Apretar tanto el lápiz que no se puede borrar.', 'Olvidar el fondo.'],
    videos=[('N4DRW1pUSNs', 'Punto, línea y plano (para niños y no tan niños)', 'Artes Plásticas E Cuauhtemoc')],
    mas=r'''<p>Haz una colección de texturas con frotados de cera de objetos de tu casa y ponles nombre.</p>''',
)
