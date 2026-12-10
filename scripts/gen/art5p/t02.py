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
    objetivo='Usar los elementos del lenguaje visual (punto, línea, forma, textura) con intención y organizar una imagen con una composición simétrica, asimétrica o con la regla de los tercios.',
    flash=[
        'El punto es el elemento más pequeño; muchos puntos forman manchas.',
        'Líneas rectas, curvas, quebradas y onduladas expresan cosas distintas.',
        'Formas geométricas (círculo, cuadrado) y orgánicas (hoja, nube).',
        'La textura puede ser visual o táctil.',
        'Composición: simétrica, asimétrica o con la regla de los tercios.',
    ],
    cero=[
        'Una línea recta horizontal transmite calma, como el horizonte del Mar Menor.',
        'Una línea quebrada transmite nervio, como un rayo.',
        'La corteza de un pino tiene una textura que se nota con los dedos.',
    ],
    fondo=[
        ('Punto y línea', r'''<p>El <b>punto</b> es la marca más pequeña. Si juntas muchos puntos de colores consigues manchas y sombras, como hacían los pintores puntillistas.</p>
<p>La <b>línea</b> es un punto en movimiento. Puede ser <b>recta</b>, <b>curva</b>, <b>quebrada</b> u <b>ondulada</b>, gruesa o fina. Las horizontales dan calma; las verticales, fuerza; las diagonales, movimiento.</p>'''),
        ('Forma y textura', r'''<p>Cuando una línea se cierra, aparece una <b>forma</b>. Las formas <b>geométricas</b> son regulares (círculo, cuadrado, triángulo) y las <b>orgánicas</b> son irregulares, como las de la naturaleza.</p>
<p>La <b>textura</b> es cómo es la superficie: rugosa, lisa, suave… La <b>táctil</b> se nota al tocar (lija, tela); la <b>visual</b> solo se ve (un dibujo de ladrillos).</p>'''),
        ('Componer', r'''<p><b>Componer</b> es repartir los elementos en el papel. Una composición <b>simétrica</b> transmite orden y calma; una <b>asimétrica</b>, movimiento. Con la <b>regla de los tercios</b> divides el papel en 3 × 3 partes y pones lo importante en uno de los cruces.</p>
<div class="box tip"><b>Idea</b> Antes del dibujo final, haz un boceto pequeño para probar dónde colocar cada cosa.</div>'''),
    ],
    reel='a5p-t2-lineas', sim=('tercios', 'Compón tu cuadro', 'Mueve el círculo y cambia su tamaño. Descubre los puntos fuertes de la regla de los tercios.'),
    ejemplos=[
        dict(t='Líneas', enun='Quieres dibujar una tormenta sobre el mar. ¿Qué líneas usas?',
             sol='<p>La tormenta transmite nervio y fuerza.</p><p class="sol-ok">Líneas quebradas para los rayos y onduladas para las olas.</p>'),
        dict(t='Textura', enun='Pega un trozo de lija y un trozo de papel de seda. ¿Qué texturas son?',
             sol='<p>Se notan al tocar.</p><p class="sol-ok">Táctiles: la lija es rugosa y el papel de seda, suave.</p>'),
        dict(t='Composición', enun='Haces una foto de la torre de la Catedral. ¿Dónde la colocas para seguir la regla de los tercios?',
             sol='<p>Divide la imagen en 3 × 3 partes.</p><p class="sol-ok">En una de las líneas verticales, no en el centro.</p>'),
    ],
    test=[
        dict(q='Una línea quebrada transmite…', o=[
            ('nervio y movimiento', True, 'Como un rayo.'),
            ('calma', False, 'Eso la horizontal.'),
            ('silencio', False, 'No.'),
            ('frío', False, 'No.')]),
        dict(q='Una hoja de árbol tiene forma…', o=[
            ('orgánica', True, 'Irregular, de la naturaleza.'),
            ('geométrica', False, 'No es regular.'),
            ('cuadrada', False, 'No.'),
            ('triangular exacta', False, 'No.')]),
        dict(q='La textura táctil…', o=[
            ('se nota al tocar', True, 'Como la lija.'),
            ('solo se ve', False, 'Esa es la visual.'),
            ('se escucha', False, 'No.'),
            ('no existe', False, 'Sí existe.')]),
        dict(q='En una composición simétrica…', o=[
            ('los dos lados son iguales', True, 'Como un espejo.'),
            ('todo está en una esquina', False, 'No.'),
            ('no hay nada', False, 'No.'),
            ('los colores son todos grises', False, 'No.')]),
    ],
    trucos=['Recta = calma, diagonal = movimiento, quebrada = nervio.', 'Para la textura visual, haz frottage: frota un lápiz sobre un papel encima de una moneda o una hoja.'],
    errores=['Poner siempre lo importante en el centro.', 'Confundir textura visual y táctil.', 'Hacer el dibujo final sin boceto.'],
    videos=[('N4DRW1pUSNs', 'Punto, línea y plano (para niños y no tan niños)', 'Artes Plásticas E Cuauhtemoc')],
    mas=r'''<p>Busca texturas en tu casa o en el patio y haz una colección de frottages. En ESO aprenderás más sobre composición en Educación Plástica, Visual y Audiovisual.</p>''',
)
