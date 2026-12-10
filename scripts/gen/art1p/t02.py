from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Recta', 'como el horizonte', AC), ('Curva', 'como una ola', C3), ('Zigzag', 'como un rayo', C4), ('Espiral', 'como un caracol', C6)], w=360, x2=100, size=16, label='Líneas')
    f2 = tabla([('Círculo', 'sol, rueda', AC), ('Cuadrado', 'ventana, baldosa', C3), ('Triángulo', 'tejado, montaña', C4), ('Textura', 'suave, rugosa', C6)], w=360, x2=116, size=16, label='Formas')
    return [('Líneas', f1, 'Con líneas dibujamos todo.'),
            ('Formas', f2, 'La textura es cómo se siente al tocar.')]


T = dict(
    n=2, id='lineas', titulo='Punto, línea y forma', bloque='Crear con imágenes', saberes=['B2'],
    objetivo='Usar puntos, líneas y formas para dibujar, distinguir tipos de líneas y descubrir texturas.',
    flash=[
        'Un punto es lo más pequeño.',
        'Muchos puntos hacen una línea.',
        'Rectas, curvas, zigzag y espirales.',
        'Círculo, cuadrado, triángulo.',
        'Textura: suave, rugosa, lisa.',
    ],
    cero=[
        'Las olas del mar se dibujan con líneas curvas.',
        'Las montañas, con zigzag.',
        'La corteza de un pino es rugosa.',
    ],
    fondo=[
        ('El punto y la línea', '<p>El <b>punto</b> es la marca más pequeña. Si ponemos muchos puntos seguidos, hacemos una <b>línea</b>. Las líneas pueden ser <b>rectas</b>, <b>curvas</b>, en <b>zigzag</b> o en <b>espiral</b>.</p>'),
        ('Las formas', '<p>Cuando una línea se cierra, hace una <b>forma</b>: <b>círculo</b>, <b>cuadrado</b>, <b>triángulo</b>, <b>rectángulo</b>… Con formas sencillas dibujamos casas, personas y animales.</p>'),
        ('La textura', '<p>La <b>textura</b> es cómo se siente una cosa al tocarla: <b>suave</b> (algodón), <b>rugosa</b> (corteza), <b>lisa</b> (cristal). Podemos dibujar texturas con puntos y rayitas.</p>\n<div class="box tip"><b>Técnica</b> Pon un papel sobre una hoja de árbol y frota con una cera: aparece su textura.</div>'),
    ],
    reel='a1p-t2-lineas', sim=('formas', 'Juega con las líneas', 'Elige el tipo de línea, el color y el grosor.'),
    ejemplos=[
        dict(t='Línea', enun='¿Qué línea usarías para dibujar el mar?',
             sol='<p>Las olas suben y bajan.</p><p class="sol-ok">Curva.</p>'),
        dict(t='Forma', enun='¿Con qué forma dibujas el sol?',
             sol='<p>Redondo.</p><p class="sol-ok">Un círculo.</p>'),
        dict(t='Textura', enun='¿Cómo es la textura de una piedra de río?',
             sol='<p>Tócala.</p><p class="sol-ok">Lisa y dura.</p>'),
    ],
    test=[
        dict(q='Muchos puntos seguidos forman…', o=[
            ('una línea', True, 'Uno detrás de otro.'),
            ('un color', False, 'No.'),
            ('un sonido', False, 'No.'),
            ('nada', False, 'No.')]),
        dict(q='Un rayo se dibuja con línea…', o=[
            ('en zigzag', True, 'Picos.'),
            ('recta', False, 'No.'),
            ('en espiral', False, 'No.'),
            ('curva', False, 'No.')]),
        dict(q='Un tejado tiene forma de…', o=[
            ('triángulo', True, 'Tres lados.'),
            ('círculo', False, 'No.'),
            ('espiral', False, 'No.'),
            ('punto', False, 'No.')]),
        dict(q='La textura es…', o=[
            ('cómo se siente al tocar', True, 'Suave, rugosa…'),
            ('el color', False, 'No.'),
            ('el tamaño', False, 'No.'),
            ('el sonido', False, 'No.')]),
    ],
    trucos=['Recta, curva, zigzag, espiral.', 'Textura: se toca.'],
    errores=['Apretar tanto el lápiz que se rompe el papel.', 'Confundir forma y color.', 'Hacer todas las líneas iguales.'],
    videos=[('N4DRW1pUSNs', 'Punto, línea y plano (para niños y no tan niños)', 'Artes Plásticas E Cuauhtemoc')],
    mas='<p>Haz un dibujo solo con líneas curvas y otro solo con rectas. ¿Cuál parece más tranquilo?</p>',
)
