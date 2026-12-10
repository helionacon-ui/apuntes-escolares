from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Pulso', 'latido de la música', AC), ('Lento', 'como andar despacio', C2), ('Rápido', 'como correr', C4)], w=360, x2=100, size=16, label='El pulso')
    f2 = tabla([('Palmas', '👏', AC), ('Pies', 'pisotones', C3), ('Muslos', 'palmaditas', C4), ('Pitos', 'chasquidos', C6)], w=360, x2=100, size=16, label='El ritmo')
    return [('El pulso', f1, 'Siempre igual, como un reloj: tic, tac.'),
            ('El ritmo', f2, 'Tu cuerpo es un instrumento.')]


T = dict(
    n=8, id='pulso', titulo='Pulso y ritmo', bloque='Música', saberes=['B5', 'B6'],
    objetivo='Sentir y seguir el pulso de la música con el cuerpo, distinguir lento y rápido y hacer ritmos sencillos con palmas y pies.',
    flash=[
        'El pulso es el latido de la música.',
        'Siempre igual.',
        'Lento o rápido.',
        'Ritmo con palmas y pies.',
        'Percusión corporal.',
    ],
    cero=[
        'Al andar, tus pasos llevan un pulso.',
        'Las bandas de música marcan el paso en los desfiles.',
        'Tu corazón también late con pulso.',
    ],
    fondo=[
        ('El pulso', '<p>El <b>pulso</b> es como el <b>latido</b> de la música: va siempre igual, como un reloj. Lo seguimos dando <b>palmas</b> o <b>andando</b>.</p>'),
        ('Lento y rápido', '<p>Algunas músicas van <b>lentas</b>, como una nana, y otras <b>rápidas</b>, como una música de fiesta. La velocidad se llama <b>tempo</b>.</p>'),
        ('El ritmo', '<p>Con el cuerpo podemos hacer <b>ritmos</b>: palmas, pisotones, palmaditas en los muslos y chasquidos de dedos. Es la <b>percusión corporal</b>.</p>\n<div class="box tip"><b>Juego</b> Uno marca el pulso con los pies y otro inventa un ritmo con las palmas.</div>'),
    ],
    reel='a2p-t8-pulso', sim=('pulso', 'Sigue el pulso', 'Elige la velocidad, pulsa ▶ y da una palmada en cada pulso.'),
    ejemplos=[
        dict(t='Pulso', enun='¿Cómo es el pulso de una canción?',
             sol='<p>Como un reloj.</p><p class="sol-ok">Siempre igual.</p>'),
        dict(t='Tempo', enun='Una nana, ¿va lenta o rápida?',
             sol='<p>Para dormir.</p><p class="sol-ok">Lenta.</p>'),
        dict(t='Cuerpo', enun='Di tres formas de hacer ritmo con el cuerpo.',
             sol='<p>Percusión corporal.</p><p class="sol-ok">Palmas, pisotones y chasquidos.</p>'),
    ],
    test=[
        dict(q='El pulso es…', o=[
            ('el latido de la música', True, 'Regular.'),
            ('una nota', False, 'No.'),
            ('un instrumento', False, 'No.'),
            ('el silencio', False, 'No.')]),
        dict(q='El pulso va…', o=[
            ('siempre igual', True, 'Regular.'),
            ('a saltos', False, 'No.'),
            ('cada vez más lento', False, 'No.'),
            ('sin orden', False, 'No.')]),
        dict(q='Una música de fiesta suele ser…', o=[
            ('rápida', True, 'Alegre.'),
            ('muy lenta', False, 'No.'),
            ('silenciosa', False, 'No.'),
            ('sin pulso', False, 'No.')]),
        dict(q='Hacer música con palmas y pies es…', o=[
            ('percusión corporal', True, 'El cuerpo suena.'),
            ('pintura', False, 'No.'),
            ('teatro', False, 'No.'),
            ('modelado', False, 'No.')]),
    ],
    trucos=['Pulso = latido.', 'Palmas, pies, muslos, pitos.'],
    errores=['Acelerar sin darse cuenta.', 'Dar palmas fuera del pulso.', 'Confundir lento con suave.'],
    videos=[('U6UmUzU3qHw', 'Jugamos con el pulso, el acento y el ritmo', 'Lovemusic')],
    mas='<p>Pon una canción en casa y seguid el pulso en familia con palmas.</p>',
)
