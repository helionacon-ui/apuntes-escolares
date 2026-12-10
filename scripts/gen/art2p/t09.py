from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Respiro', 'aire por la nariz', AC), ('Postura', 'espalda recta', C3), ('Escucho', 'a los demás', C4), ('Canto', 'sin gritar', C6)], w=360, x2=100, size=16, label='Cantar bien')
    f2 = tabla([('Nanas', 'para dormir', C2), ('Villancicos', 'en Navidad', C4), ('De corro', 'para jugar', C3), ('Infantiles', 'para aprender', C6)], w=360, x2=135, size=16, label='Canciones')
    return [('Cantar bien', f1, 'La voz es nuestro primer instrumento.'),
            ('Canciones', f2, 'Pregunta en casa qué canciones sabían de pequeños.')]


T = dict(
    n=9, id='voz', titulo='La voz y las canciones', bloque='Música', saberes=['B6', 'A2'],
    objetivo='Cantar canciones en grupo cuidando la voz, la respiración y la postura, y conocer canciones tradicionales y de la Región.',
    flash=[
        'La voz es un instrumento.',
        'Respira antes de cantar.',
        'Espalda recta.',
        'Canta sin gritar.',
        'Escucha a los demás.',
    ],
    cero=[
        'Las cuadrillas cantan aguilandos en Navidad.',
        'Los coros cantan todos juntos.',
        'Las nanas se cantan bajito.',
    ],
    fondo=[
        ('La voz', '<p>La <b>voz</b> es nuestro primer instrumento. Sale al pasar el aire por la garganta. Por eso, antes de cantar, <b>respiramos</b> hondo por la nariz y nos ponemos con la <b>espalda recta</b>.</p>'),
        ('Cantar en grupo', '<p>Cuando cantamos juntos somos un <b>coro</b>. Escuchamos a los demás para cantar a la vez y sin gritar. Cuidamos la voz bebiendo agua y sin chillar en el recreo.</p>'),
        ('Canciones tradicionales', '<p>Hay <b>nanas</b>, <b>villancicos</b>, <b>canciones de corro</b> y de <b>comba</b>. En la Región, en Navidad, las <b>cuadrillas</b> cantan <b>aguilandos</b> con guitarras, laúdes y castañuelas.</p>\n<div class="box tip"><b>Familia</b> Aprende una canción de corro de tus abuelos y enséñala en clase.</div>'),
    ],
    reel='a2p-t9-voz', sim=('voz', 'La voz', 'Responde sobre cómo cantar bien y tipos de canciones.'),
    ejemplos=[
        dict(t='Respirar', enun='¿Qué haces antes de cantar?',
             sol='<p>El aire es la gasolina de la voz.</p><p class="sol-ok">Respiro hondo por la nariz.</p>'),
        dict(t='Cuidar', enun='¿Cómo cuidas tu voz?',
             sol='<p>Sin forzar.</p><p class="sol-ok">No grito y bebo agua.</p>'),
        dict(t='Canción', enun='¿Qué canciones se cantan en Navidad?',
             sol='<p>Época.</p><p class="sol-ok">Villancicos (y aguilandos en la Región).</p>'),
    ],
    test=[
        dict(q='Un grupo que canta es…', o=[
            ('un coro', True, 'Cantan juntos.'),
            ('una orquesta', False, 'Toca instrumentos.'),
            ('un equipo', False, 'No.'),
            ('un cuadro', False, 'No.')]),
        dict(q='Antes de cantar…', o=[
            ('respiro', True, 'Aire.'),
            ('grito', False, 'No.'),
            ('como', False, 'No.'),
            ('corro', False, 'No.')]),
        dict(q='Una nana sirve para…', o=[
            ('dormir a un bebé', True, 'Suave.'),
            ('bailar rápido', False, 'No.'),
            ('animar un partido', False, 'No.'),
            ('despertarse', False, 'No.')]),
        dict(q='Para cuidar la voz…', o=[
            ('no grito', True, 'Cuerdas vocales.'),
            ('grito mucho', False, 'No.'),
            ('canto sin respirar', False, 'No.'),
            ('hablo sin parar', False, 'No.')]),
    ],
    trucos=['Respira, espalda recta, sin gritar.', 'Escucha al coro.'],
    errores=['Cantar gritando.', 'Cantar encorvado.', 'No escuchar a los demás.'],
    videos=[],
    mas='<p>Graba con permiso a tu familia cantando una canción tradicional.</p>',
)
