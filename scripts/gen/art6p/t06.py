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
    n=6, id='animacion', titulo='Cine y animación', bloque='Creación e interpretación', saberes=['B4', 'A1'],
    objetivo='Explicar cómo se crea la ilusión de movimiento, conocer las fases de una producción audiovisual y planificar un corto de animación sencillo en grupo.',
    flash=[
        'El cine son muchas imágenes fijas que pasan muy deprisa.',
        'Fotograma: cada una de esas imágenes (unas 24 por segundo).',
        'Fases: idea, guion, storyboard, rodaje y montaje.',
        'Stop motion: mover un poco el muñeco y hacer una foto, muchas veces.',
        'La banda sonora (música y efectos) cambia lo que sentimos.',
    ],
    cero=[
        'Si dibujas un muñeco en cada esquina de una libreta y pasas las hojas rápido, se mueve.',
        'Una película de plastilina necesita cientos de fotos para un solo minuto.',
        'La misma escena con música de miedo o con música alegre parece distinta.',
    ],
    fondo=[
        ('La ilusión del movimiento', r'''<p>Nuestros ojos y nuestro cerebro unen imágenes que pasan muy deprisa. Por eso, si vemos dibujos un poco distintos uno detrás de otro, parece que se mueven. Cada imagen es un <b>fotograma</b>; el cine usa unos <b>24 por segundo</b>.</p>
<p>Antes del cine existían juguetes ópticos como el <b>taumatropo</b> (un disco con un pájaro por un lado y una jaula por el otro: al girarlo, el pájaro aparece dentro).</p>'''),
        ('Hacer una película', r'''<p>Primero hay una <b>idea</b>; luego se escribe el <b>guion</b> (qué pasa y qué dicen) y se dibuja el <b>storyboard</b> (un dibujo por plano). Después se <b>rueda</b> y, en el <b>montaje</b>, se ordenan las escenas y se añaden la música y los efectos de sonido.</p>
<p>En un rodaje cada persona tiene una tarea: dirección, cámara, sonido, vestuario, actores…</p>'''),
        ('Animar en clase', r'''<p>Para un <b>stop motion</b> necesitas un muñeco de plastilina, un fondo, una tableta en un soporte fijo y paciencia: mueves un poquito el muñeco, haces una foto, y repites. Con 12 fotos por segundo, un corto de 10 segundos necesita 120 fotos.</p>
<div class="box tip"><b>Idea</b> Si usas música de otra persona, nombra al autor en los créditos o busca música libre con tu profesor.</div>'''),
    ],
    reel='a6p-t6-animacion', sim=('animacion', 'Anima una pelota', 'Cambia los fotogramas por segundo y los dibujos del ciclo. Pulsa animar y mira cómo cambia el movimiento.'),
    ejemplos=[
        dict(t='Cálculo', enun='Haces un stop motion a 10 fotos por segundo y quieres que dure 15 segundos. ¿Cuántas fotos necesitas?',
             sol='<p>10 fotos cada segundo durante 15 segundos: 10 × 15.</p><p class="sol-ok">150 fotos.</p>'),
        dict(t='Fases', enun='Vuestro grupo ya tiene el guion. ¿Qué hacéis antes de grabar?',
             sol='<p>Hay que planificar cada plano.</p><p class="sol-ok">El storyboard: un dibujo de cada plano con notas.</p>'),
        dict(t='Sonido', enun='Queréis que una escena dé suspense. ¿Qué música elegís?',
             sol='<p>La música cambia la emoción.</p><p class="sol-ok">Lenta, grave y con silencios; nada de música alegre.</p>'),
    ],
    test=[
        dict(q='Cada imagen fija de una película es un…', o=[
            ('fotograma', True, 'Unos 24 por segundo.'),
            ('guion', False, 'Es el texto.'),
            ('montaje', False, 'Es una fase.'),
            ('plano general', False, 'Es un tipo de plano.')]),
        dict(q='El storyboard es…', o=[
            ('un dibujo de cada plano', True, 'Como un cómic de la película.'),
            ('la música', False, 'No.'),
            ('el título', False, 'No.'),
            ('el cine donde se estrena', False, 'No.')]),
        dict(q='En el stop motion…', o=[
            ('se hacen fotos moviendo poco a poco los muñecos', True, 'Foto a foto.'),
            ('se graba de un tirón', False, 'No.'),
            ('no hay imágenes', False, 'No.'),
            ('solo se usa la voz', False, 'No.')]),
        dict(q='En el montaje…', o=[
            ('se ordenan las escenas y se añade el sonido', True, 'Es la última fase.'),
            ('se escribe la idea', False, 'Eso es al principio.'),
            ('se hacen los muñecos', False, 'No.'),
            ('se apagan las luces', False, 'No.')]),
    ],
    trucos=['Fotos necesarias = fotos por segundo × segundos.', 'Fija bien la cámara: si se mueve, la animación tiembla.'],
    errores=['Empezar a grabar sin storyboard.', 'Mover mucho el muñeco entre foto y foto: va a saltos.', 'Usar música sin decir de quién es.'],
    videos=[('uWA4ZBaVZyA', 'Cómo construir un taumatropo paso a paso', 'Kids & Teens online')],
    mas=r'''<p>Construye un taumatropo con un círculo de cartulina, dos dibujos y una cuerda. Con tu familia, mira los créditos de una película: ¡cuánta gente trabaja en ella!</p>''',
)
