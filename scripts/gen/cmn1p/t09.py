from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Avanza', 'un paso adelante', AC), ('Gira a la izquierda', 'da un cuarto de vuelta', C3), ('Gira a la derecha', 'da un cuarto de vuelta', C4)], w=431, x2=212, size=16, label='Órdenes para el robot')
    f2 = tabla([('Secuencia', 'órdenes en orden', AC), ('Error', 'el robot choca', C4), ('Depurar', 'buscar y arreglar', C6)], w=360, x2=116, size=16, label='Programar')
    return [('Órdenes para el robot', f1, 'El robot hace exactamente lo que le dices.'),
            ('Programar', f2, 'Equivocarse es parte de programar.')]


T = dict(
    n=9, id='robots', titulo='Programamos un robot', bloque='Tecnología y digitalización', saberes=['B2', 'B1'],
    objetivo='Dar órdenes en orden (secuencias) para que un robot llegue a una meta, encontrar los errores y arreglarlos.',
    flash=[
        'Un programa es una lista de órdenes.',
        'El orden importa.',
        'Avanza, gira a la izquierda, gira a la derecha.',
        'Si falla, busca el error.',
        'Prueba otra vez.',
    ],
    cero=[
        'Una receta también es una lista de pasos.',
        'Puedes jugar a ser robot: alguien te da órdenes.',
        'Los robots aspiradora siguen un programa.',
    ],
    fondo=[
        ('Órdenes en orden', '<p>Un <b>robot</b> no piensa solo: hace lo que le decimos. Le damos <b>órdenes</b> una detrás de otra: eso es un <b>programa</b>. Por ejemplo: avanza, avanza, gira a la derecha, avanza.</p>'),
        ('Girar', '<p>Cuando el robot <b>gira</b>, no se mueve de casilla: solo cambia hacia dónde mira. Después tiene que <b>avanzar</b>.</p>'),
        ('Encontrar errores', '<p>Si el robot choca o no llega, hay un <b>error</b>. Lo buscamos paso a paso y lo arreglamos: es <b>depurar</b>. ¡Los programadores lo hacen todo el rato!</p>\n<div class="box tip"><b>Juego</b> En el pasillo, guía a alguien con los ojos tapados solo con «avanza» y «gira».</div>'),
    ],
    reel='c1p-t9-robot', sim=('robot', 'Lleva el robot a la estrella', 'Pulsa las órdenes para hacer un programa y luego pulsa «Ejecutar».'),
    ejemplos=[
        dict(t='Secuencia', enun='El robot mira a la derecha y la meta está dos casillas a la derecha. ¿Qué órdenes?',
             sol='<p>Ya mira bien.</p><p class="sol-ok">Avanza, avanza.</p>'),
        dict(t='Girar', enun='El robot mira a la derecha y quieres que baje. ¿Qué haces primero?',
             sol='<p>Cambiar hacia dónde mira.</p><p class="sol-ok">Gira a la derecha.</p>'),
        dict(t='Depurar', enun='El robot choca con una roca en el paso 3. ¿Qué haces?',
             sol='<p>Busca el error.</p><p class="sol-ok">Cambio el paso 3 por otro camino y pruebo otra vez.</p>'),
    ],
    test=[
        dict(q='Un programa es…', o=[
            ('una lista de órdenes', True, 'En orden.'),
            ('un dibujo', False, 'No.'),
            ('un juguete roto', False, 'No.'),
            ('una canción', False, 'No.')]),
        dict(q='Al girar, el robot…', o=[
            ('cambia hacia dónde mira', True, 'No avanza.'),
            ('avanza dos', False, 'No.'),
            ('se apaga', False, 'No.'),
            ('salta', False, 'No.')]),
        dict(q='Buscar y arreglar errores es…', o=[
            ('depurar', True, 'Arreglar el programa.'),
            ('rendirse', False, 'No.'),
            ('borrar todo siempre', False, 'No.'),
            ('jugar', False, 'No.')]),
        dict(q='El orden de las órdenes…', o=[
            ('importa', True, 'Cambia el camino.'),
            ('da igual', False, 'No.'),
            ('no existe', False, 'No.'),
            ('es al azar', False, 'No.')]),
    ],
    trucos=['Gira no avanza.', 'Prueba, falla, arregla.'],
    errores=['Pensar que girar ya mueve al robot.', 'Cambiar muchas órdenes a la vez al depurar.', 'Rendirse al primer error.'],
    videos=[('9ImFVrOy-U4', '¿Qué es un algoritmo?', 'Smile and Learn - Español')],
    mas='<p>Escribe con tu familia el «programa» para lavarse los dientes, paso a paso.</p>',
)
