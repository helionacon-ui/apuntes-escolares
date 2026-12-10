from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Idea', ['de qué', 'trata'], AC), ('Guion', ['qué pasa', 'y quién habla'], C2), ('Storyboard', ['dibujo de', 'cada plano'], C3), ('Rodaje', ['grabar', 'las escenas'], C4), ('Montaje', ['ordenar', 'y sonido'], C6)],
               label='Hacer una película', bw=104, gap=18, h=78, size=13.5)
    rows = [('Taumatropo', 'disco que gira: dos dibujos en uno', C4), ('Flipbook', 'libreta de dibujos que se pasan', C3), ('Dibujos animados', 'un dibujo por fotograma', AC),
            ('Stop motion', 'fotos de muñecos que se mueven', C2), ('Animación digital', 'hecha con ordenador', C5)]
    f2 = tabla(rows, x2=170, size=15, label='Formas de animar')
    return [('De la idea a la pantalla', f1, 'El storyboard es como un cómic de la película: ahorra mucho tiempo al rodar.'),
            ('Imágenes que se mueven', f2, 'En el cine se ven unas 24 imágenes por segundo: el ojo las une y vemos movimiento.')]


T = dict(
    n=6, id='animacion', titulo='Imágenes en movimiento', bloque='Creación e interpretación', saberes=['B4', 'A1'],
    objetivo='Entender cómo se crea la ilusión de movimiento con imágenes seguidas, conocer juguetes ópticos, los dibujos animados y el stop motion, y los pasos para hacer una película corta.',
    flash=[
        'Muchas imágenes seguidas parecen moverse.',
        'Taumatropo y flipbook: juguetes ópticos.',
        'Stop motion: fotos de muñecos que se mueven poco a poco.',
        'Idea, guion, storyboard, grabar y montar.',
        'El cine muestra unas 24 imágenes por segundo.',
    ],
    cero=[
        'En una libreta, dibuja una pelota en cada hoja y pásalas rápido.',
        'Las películas de plastilina se hacen foto a foto.',
        'El storyboard es como un cómic de la película.',
    ],
    fondo=[
        ('La ilusión del movimiento', r'''<p>Si vemos muchas imágenes casi iguales, una detrás de otra y muy rápido, nuestro cerebro las une y parece que se mueven. Así funcionan el <b>taumatropo</b> (un disco con dos dibujos que gira), el <b>flipbook</b> (una libreta de dibujos) y el <b>cine</b>.</p>'''),
        ('Formas de animar', r'''<p>En los <b>dibujos animados</b> se dibuja cada imagen. En el <b>stop motion</b> se mueven un poco muñecos o plastilina y se hace una foto cada vez. Hoy muchas películas se hacen con <b>ordenador</b>.</p>'''),
        ('Hacer una película', r'''<p>1. Una <b>idea</b>. 2. Un <b>guion</b> (qué pasa). 3. Un <b>storyboard</b> (dibujos de cada escena). 4. <b>Grabar</b>. 5. <b>Montar</b> (ordenar y añadir sonido). ¡Y estrenarla!</p>
<div class="box tip"><b>Haz un taumatropo</b> Dibuja un pájaro en un lado de un círculo de cartulina y una jaula en el otro; hazlo girar con dos gomas.</div>'''),
    ],
    reel='a3p-t6-animacion', sim=('animacion', 'Anima una pelota', 'Cambia los fotogramas por segundo y los dibujos del ciclo. Pulsa animar y mira cómo se mueve.'),
    ejemplos=[
        dict(t='Flipbook', enun='¿Qué tienen que tener los dibujos de un flipbook para que el movimiento sea suave?',
             sol='<p>Cambios pequeños.</p><p class="sol-ok">Cada dibujo debe cambiar muy poco respecto al anterior.</p>'),
        dict(t='Stop motion', enun='¿Cuántas fotos necesitas para 2 segundos si haces 12 por segundo?',
             sol='<p>12 × 2.</p><p class="sol-ok">24 fotos.</p>'),
        dict(t='Orden', enun='Ordena: grabar, guion, idea, montar, storyboard.',
             sol='<p>De la idea al final.</p><p class="sol-ok">idea, guion, storyboard, grabar, montar.</p>'),
    ],
    test=[
        dict(q='El stop motion se hace con…', o=[
            ('fotos de muñecos que se mueven poco a poco', True, 'Foto a foto.'),
            ('un solo dibujo', False, 'No.'),
            ('música', False, 'No.'),
            ('una escultura quieta', False, 'No.')]),
        dict(q='El storyboard es…', o=[
            ('un dibujo de cada escena antes de grabar', True, 'Planifica.'),
            ('el final de la película', False, 'No.'),
            ('la música', False, 'No.'),
            ('el cine', False, 'No.')]),
        dict(q='¿Por qué vemos movimiento?', o=[
            ('el cerebro une imágenes seguidas', True, 'Muy rápidas.'),
            ('los dibujos se mueven solos', False, 'No.'),
            ('por la música', False, 'No.'),
            ('por la luz azul', False, 'No.')]),
        dict(q='Un flipbook es…', o=[
            ('una libreta de dibujos que se pasan rápido', True, 'Juguete óptico.'),
            ('una cámara', False, 'No.'),
            ('una escultura', False, 'No.'),
            ('un instrumento', False, 'No.')]),
    ],
    trucos=['Cambios pequeños = movimiento suave.', 'Idea, guion, storyboard, grabar, montar.'],
    errores=['Mover mucho el muñeco entre fotos.', 'Mover la cámara durante el stop motion.', 'Empezar a grabar sin plan.'],
    videos=[('uWA4ZBaVZyA', 'Cómo construir un taumatropo paso a paso', 'Kids & Teens online')],
    mas=r'''<p>Haz un flipbook en la esquina de una libreta vieja: una pelota que bota.</p>''',
)
