from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Viñeta', 'cada cuadro', AC), ('Bocadillo', 'lo que dicen', C3), ('Nube', 'lo que piensan', C4), ('Onomatopeya', '¡BOOM! ¡PLAF!', C6)], w=360, x2=135, size=16, label='Partes del cómic')
    f2 = tabla([('Foto', 'recuerda un momento', AC), ('Cartel', 'anuncia algo', C3), ('Cuento', 'tiene ilustraciones', C4), ('Señal', 'nos avisa', C6)], w=360, x2=100, size=16, label='Imágenes a nuestro alrededor')
    return [('Partes del cómic', f1, 'Las viñetas se leen como un libro.'),
            ('Imágenes a nuestro alrededor', f2, 'Las imágenes nos cuentan cosas sin palabras.')]


T = dict(
    n=5, id='comic', titulo='Imágenes y cómic', bloque='Imagen y movimiento', saberes=['B4', 'A4'],
    objetivo='Leer y crear cómics sencillos con viñetas, bocadillos y onomatopeyas, y fijarnos en las imágenes que nos rodean: fotos, carteles e ilustraciones.',
    flash=[
        'Viñeta: cada cuadro.',
        'Bocadillo: lo que dicen.',
        'Nube: lo que piensan.',
        'Onomatopeya: sonidos escritos.',
        'Las imágenes cuentan cosas.',
    ],
    cero=[
        'En los tebeos los personajes hablan en bocadillos.',
        'Los carteles de las fiestas anuncian la programación.',
        'Las señales de tráfico son imágenes que avisan.',
    ],
    fondo=[
        ('El cómic', '<p>Un <b>cómic</b> cuenta una historia con dibujos en <b>viñetas</b>. Lo que dicen los personajes va en <b>bocadillos</b>, y lo que piensan, en una <b>nube</b>. Los sonidos se escriben con <b>onomatopeyas</b>: ¡PLAF!, ¡RING!, ZZZ.</p>'),
        ('Leer un cómic', '<p>Se lee de <b>izquierda a derecha</b> y de <b>arriba abajo</b>. Las caras y los gestos de los personajes nos dicen si están contentos, tristes o enfadados.</p>'),
        ('Imágenes de cada día', '<p>Vemos imágenes en todas partes: <b>fotos</b>, <b>carteles</b>, <b>ilustraciones</b> de cuentos y <b>señales</b>. Todas nos cuentan algo.</p>\n<div class="box tip"><b>Crea</b> Dibuja un cómic de tres viñetas sobre tu fin de semana.</div>'),
    ],
    reel='a1p-t5-comic', sim=('comic', 'Partes del cómic', 'Responde sobre viñetas, bocadillos y onomatopeyas.'),
    ejemplos=[
        dict(t='Bocadillo', enun='¿Dónde escribes lo que dice un personaje?',
             sol='<p>Con rabito.</p><p class="sol-ok">En un bocadillo.</p>'),
        dict(t='Onomatopeya', enun='¿Cómo escribes el sonido de un perro?',
             sol='<p>Imita el sonido.</p><p class="sol-ok">¡GUAU!</p>'),
        dict(t='Orden', enun='¿Cómo se leen las viñetas?',
             sol='<p>Como un libro.</p><p class="sol-ok">De izquierda a derecha y de arriba abajo.</p>'),
    ],
    test=[
        dict(q='Cada cuadro de un cómic es…', o=[
            ('una viñeta', True, 'Cuadro.'),
            ('un bocadillo', False, 'No.'),
            ('un título', False, 'No.'),
            ('una nube', False, 'No.')]),
        dict(q='Lo que piensa un personaje va en…', o=[
            ('una nube', True, 'Pensamiento.'),
            ('un bocadillo normal', False, 'Es lo que dice.'),
            ('el título', False, 'No.'),
            ('la portada', False, 'No.')]),
        dict(q='«¡RING!» es…', o=[
            ('una onomatopeya', True, 'Sonido.'),
            ('un bocadillo', False, 'No.'),
            ('una viñeta', False, 'No.'),
            ('un nombre', False, 'No.')]),
        dict(q='Un cartel sirve para…', o=[
            ('anunciar algo', True, 'Informa.'),
            ('comer', False, 'No.'),
            ('dormir', False, 'No.'),
            ('nada', False, 'No.')]),
    ],
    trucos=['Viñeta, bocadillo, nube, onomatopeya.', 'Se lee como un libro.'],
    errores=['Escribir tanto que no cabe en el bocadillo.', 'Olvidar el rabito del bocadillo.', 'Desordenar las viñetas.'],
    videos=[('4OPL-omz8bY', 'El cómic y sus elementos', 'Clases Particulares en Ávila')],
    mas='<p>Recorta un cómic del periódico, desordena las viñetas y pide a tu familia que las ordene.</p>',
)
