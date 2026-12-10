from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('Delante / detrás', 'en la fila', AC), ('Encima / debajo', 'la mesa y el balón', C2), ('Dentro / fuera', 'la caja', C3), ('Derecha / izquierda', 'tus manos', C4)]
    f1 = tabla(rows, w=380, x2=170, size=15, label='¿Dónde está?')
    b = line(20, 40, 120, 40, AC, 4) + txt(70, 70, 'recta', AC, 14, 'middle', True)
    b += f'<path d="M140 50 Q170 10 200 50 T260 50" fill="none" stroke="{C4}" stroke-width="4"/>' + txt(200, 80, 'curva', C4, 14, 'middle', True)
    b += f'<polyline points="280,55 300,25 320,55 340,25 360,55" fill="none" stroke="{C6}" stroke-width="4"/>' + txt(320, 80, 'quebrada', C6, 14, 'middle', True)
    f2 = svg(380, 95, b, 'Tipos de líneas')
    return [('Posiciones', f1, 'Para saber cuál es tu derecha, piensa en la mano con la que haces algo.'),
            ('Líneas', f2, 'Si una línea se cierra, encierra un espacio: es una línea cerrada.')]


T = dict(
    n=10, id='posicion', titulo='Posición y líneas', bloque='Geometría', saberes=['C1'],
    objetivo='Describir dónde están las cosas con delante, detrás, encima, debajo, dentro, fuera, derecha e izquierda, seguir recorridos y reconocer líneas rectas, curvas, quebradas, abiertas y cerradas.',
    flash=[
        'Delante / detrás.',
        'Encima / debajo.',
        'Dentro / fuera.',
        'Derecha / izquierda.',
        'Líneas rectas, curvas y quebradas; abiertas y cerradas.',
    ],
    cero=[
        'El libro está encima de la mesa.',
        'Al entrar en clase, la puerta queda detrás de ti.',
        'Un círculo es una línea curva cerrada.',
    ],
    fondo=[
        ('¿Dónde está?', '<p>Para decir dónde están las cosas usamos palabras como <b>delante</b>, <b>detrás</b>, <b>encima</b>, <b>debajo</b>, <b>dentro</b>, <b>fuera</b>, <b>cerca</b> y <b>lejos</b>. Depende de desde dónde miramos.</p>'),
        ('Derecha e izquierda', '<p>Tenemos un lado <b>derecho</b> y otro <b>izquierdo</b>. Si te das la vuelta, lo que estaba a tu derecha queda a tu izquierda. Para dar un recorrido: «avanza tres pasos y gira a la derecha».</p>'),
        ('Las líneas', '<p>Una línea puede ser <b>recta</b> (como el borde de la regla), <b>curva</b> (como una ola) o <b>quebrada</b> (en zigzag). Si empieza y acaba en el mismo punto es <b>cerrada</b>; si no, es <b>abierta</b>.</p>\n<div class="box tip"><b>Juego</b> Esconde un objeto en casa y da pistas: «está debajo de algo que está a la derecha de la puerta».</div>'),
    ],
    reel='m2p-t10-posicion', sim=('posicion', '¿Dónde está?', 'Responde sobre posiciones, derecha e izquierda y tipos de líneas.'),
    ejemplos=[
        dict(t='Posición', enun='El gato está debajo de la silla. ¿Dónde está la silla respecto al gato?',
             sol='<p>Al revés.</p><p class="sol-ok">Encima del gato.</p>'),
        dict(t='Recorrido', enun='Desde la puerta: tres pasos rectos y giro a la izquierda. ¿Hacia dónde mira ahora?',
             sol='<p>Gira el cuerpo.</p><p class="sol-ok">Hacia su izquierda.</p>'),
        dict(t='Línea', enun='Dibujas una montaña en zigzag. ¿Qué línea es?',
             sol='<p>Trozos rectos.</p><p class="sol-ok">Una línea quebrada.</p>'),
    ],
    test=[
        dict(q='Lo contrario de «dentro» es…', o=[
            ('fuera', True, 'Contrarios.'),
            ('encima', False, 'Es contrario de debajo.'),
            ('detrás', False, 'Es contrario de delante.'),
            ('cerca', False, 'Es contrario de lejos.')]),
        dict(q='Si Ana va delante de Pablo, Pablo va…', o=[
            ('detrás de Ana', True, 'Contrario.'),
            ('delante de Ana', False, 'No.'),
            ('encima de Ana', False, 'No.'),
            ('dentro de Ana', False, 'No.')]),
        dict(q='Una línea que encierra un espacio es…', o=[
            ('cerrada', True, 'Empieza y acaba en el mismo punto.'),
            ('abierta', False, 'No.'),
            ('recta', False, 'No.'),
            ('quebrada siempre', False, 'No siempre.')]),
        dict(q='El borde de una regla es una línea…', o=[
            ('recta', True, 'No se tuerce.'),
            ('curva', False, 'No.'),
            ('quebrada', False, 'No.'),
            ('cerrada', False, 'No.')]),
    ],
    trucos=['Encima/debajo, delante/detrás, dentro/fuera: parejas contrarias.', 'Derecha e izquierda cambian si te das la vuelta.'],
    errores=['Confundir derecha e izquierda.', 'Olvidar desde dónde se mira.', 'Pensar que todas las líneas curvas son cerradas.'],
    videos=[('JQ9Ovm1X4oE', 'Nociones espaciales: arriba-abajo, dentro-fuera, delante-detrás', 'APRENDO A TODO COLOR')],
    mas='<p>Dibuja un mapa sencillo de tu habitación y marca dónde está cada mueble.</p>',
)
