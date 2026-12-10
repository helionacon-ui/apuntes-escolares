from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Cabeza', 'y cuello', AC), ('Tronco', 'pecho, tripa, espalda', C3), ('Brazos', 'hombro, codo, mano', C4), ('Piernas', 'rodilla, tobillo, pie', C6)], w=360, x2=100, size=16, label='Mi cuerpo')
    f2 = tabla([('Derecha', 'un lado del cuerpo', AC), ('Izquierda', 'el otro lado', C4), ('Delante · detrás', 'cara · espalda', C3)], w=531, x2=183, size=16, label='Derecha e izquierda')
    return [('Mi cuerpo', f1, 'Conocer el cuerpo nos ayuda a moverlo mejor.'),
            ('Derecha e izquierda', f2, 'Si te das la vuelta, cambian de lado las cosas.')]


T = dict(
    n=1, id='cuerpo', titulo='Conozco mi cuerpo', bloque='Mi cuerpo', saberes=['A2', 'C1'],
    objetivo='Conocer las partes del cuerpo, distinguir la derecha y la izquierda, cuidar la postura y aprender a respirar.',
    flash=[
        'Cabeza, tronco, brazos y piernas.',
        'Articulaciones: hombro, codo, rodilla, tobillo.',
        'Derecha e izquierda.',
        'Espalda recta.',
        'Respiro por la nariz.',
    ],
    cero=[
        'En el juego de «Simón dice» tocas partes del cuerpo.',
        'Saludas con la mano derecha.',
        'Al soplar una vela sacas el aire por la boca.',
    ],
    fondo=[
        ('Las partes del cuerpo', '<p>Nuestro cuerpo tiene <b>cabeza</b>, <b>tronco</b>, <b>brazos</b> y <b>piernas</b>. Se dobla por las <b>articulaciones</b>: cuello, hombro, codo, muñeca, cadera, rodilla y tobillo.</p>'),
        ('Derecha e izquierda', '<p>Tenemos un lado <b>derecho</b> y otro <b>izquierdo</b>. Muchos juegos usan los lados: «toca la oreja izquierda», «salta con el pie derecho».</p>'),
        ('Postura y respiración', '<p>Al estar sentados o de pie, ponemos la <b>espalda recta</b>. Para respirar bien, cogemos el aire por la <b>nariz</b> despacio y lo soltamos por la <b>boca</b>.</p>\n<div class="box tip"><b>Juego</b> Juega a «Simón dice» con tu familia.</div>'),
    ],
    reel='e1p-t1-cuerpo', sim=('simon', 'Simón dice', 'Lee la orden: hazla solo si empieza con «Simón dice».'),
    ejemplos=[
        dict(t='Partes', enun='¿Por dónde se dobla la pierna?',
             sol='<p>Articulación.</p><p class="sol-ok">Por la rodilla (y el tobillo y la cadera).</p>'),
        dict(t='Lados', enun='Levanta la mano con la que saludas. ¿Cuál es?',
             sol='<p>Lado.</p><p class="sol-ok">Normalmente, la derecha.</p>'),
        dict(t='Respirar', enun='¿Por dónde cogemos el aire?',
             sol='<p>Despacio.</p><p class="sol-ok">Por la nariz.</p>'),
    ],
    test=[
        dict(q='El codo está en…', o=[
            ('el brazo', True, 'Articulación.'),
            ('la pierna', False, 'No.'),
            ('la cabeza', False, 'No.'),
            ('el pie', False, 'No.')]),
        dict(q='La rodilla está en…', o=[
            ('la pierna', True, 'Articulación.'),
            ('el brazo', False, 'No.'),
            ('el tronco', False, 'No.'),
            ('la mano', False, 'No.')]),
        dict(q='Al sentarnos, la espalda…', o=[
            ('recta', True, 'Buena postura.'),
            ('doblada', False, 'No.'),
            ('torcida', False, 'No.'),
            ('tumbada', False, 'No.')]),
        dict(q='El aire lo cogemos por…', o=[
            ('la nariz', True, 'Despacio.'),
            ('las orejas', False, 'No.'),
            ('los ojos', False, 'No.'),
            ('los pies', False, 'No.')]),
    ],
    trucos=['Cabeza, tronco, brazos, piernas.', 'Nariz para coger aire.'],
    errores=['Confundir derecha e izquierda.', 'Sentarse encorvado.', 'Respirar muy deprisa.'],
    videos=[('4DFiVskpl9A', 'Aprende las partes del cuerpo', 'Educatoon Espanol')],
    mas='<p>Dibuja tu silueta en un papel grande y escribe el nombre de cada parte.</p>',
)
