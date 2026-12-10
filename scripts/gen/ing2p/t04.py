from svgs import *
from ._fig import tabla


def figs():
    rows = [('pencil', 'lápiz', AC), ('rubber', 'goma', C3), ('ruler', 'regla', C4), ('book', 'libro', C6)]
    f1 = tabla([(a, b, c) for a, b, c in rows], w=360, x2=100, size=16, label='School things')
    rows2 = [('Sit down!', 'siéntate', AC), ('Stand up!', 'levántate', C3), ('Listen!', 'escucha', C4), ('Be quiet!', 'silencio', C6)]
    f2 = tabla([(a, b, c) for a, b, c in rows2], w=360, x2=116, size=16, label='Classroom words')
    return [('School things', f1, 'Schoolbag = mochila.'),
            ('Classroom words', f2, 'Son órdenes que oyes en clase de inglés.')]


T = dict(
    n=4, id='classroom', titulo='My classroom', bloque='School', saberes=['A5', 'A3', 'A1'],
    objetivo='Nombrar los objetos de clase y entender las órdenes sencillas de la clase de inglés.',
    flash=[
        'pencil, rubber, ruler, book',
        'schoolbag, crayon, scissors',
        'chair, table, door, window',
        'It’s a pencil.',
        'Sit down! Stand up! Listen!',
    ],
    cero=[
        'En tu mochila hay pencils y books.',
        'La maestra dice «Listen!» antes de una canción.',
        '«Open your book» = abre tu libro.',
    ],
    fondo=[
        ('School things', '<p><i>pencil, rubber, ruler, book, schoolbag, crayon, pen, scissors, glue</i>. En clase hay <i>chairs, tables, a door</i> y <i>windows</i>.</p>'),
        ('It’s a…', '<p>Para decir qué es: <i>What’s this?</i> — <i>It’s a pencil.</i> Delante de vocal decimos <b>an</b>: <i>an apple</i>.</p>'),
        ('Classroom instructions', '<p>Órdenes de clase: <i>Sit down</i> (siéntate), <i>Stand up</i> (levántate), <i>Listen</i> (escucha), <i>Look</i> (mira), <i>Open your book</i> (abre tu libro), <i>Close your book</i> (cierra tu libro).</p>\n<div class="box tip"><b>Juego</b> «Simon says»: haz la orden solo si dicen «Simon says» delante.</div>'),
    ],
    reel='i2p-t4-classroom', sim=('school', 'What is it?', 'Mira el dibujo, escucha y elige la palabra en inglés.'),
    ejemplos=[
        dict(t='What’s this?', enun='Señala un lápiz. What’s this?',
             sol='<p>It’s a…</p><p class="sol-ok">It’s a pencil.</p>'),
        dict(t='Order', enun='¿Qué haces si oyes «Stand up»?',
             sol='<p>Stand up = levántate.</p><p class="sol-ok">Me levanto.</p>'),
        dict(t='Colour + thing', enun='Di «una regla azul».',
             sol='<p>Color antes.</p><p class="sol-ok">a blue ruler</p>'),
    ],
    test=[
        dict(q='«Rubber» es…', o=[
            ('goma', True, 'De borrar.'),
            ('regla', False, 'Es ruler.'),
            ('libro', False, 'Es book.'),
            ('lápiz', False, 'Es pencil.')]),
        dict(q='Mochila es…', o=[
            ('schoolbag', True, 'School + bag.'),
            ('book', False, 'Libro.'),
            ('chair', False, 'Silla.'),
            ('door', False, 'Puerta.')]),
        dict(q='«Sit down» significa…', o=[
            ('siéntate', True, 'Orden de clase.'),
            ('levántate', False, 'Es stand up.'),
            ('escucha', False, 'Es listen.'),
            ('mira', False, 'Es look.')]),
        dict(q='What’s this? —', o=[
            ('It’s a book.', True, 'Respuesta.'),
            ('I’m a book.', False, 'No.'),
            ('Yes, book.', False, 'No.'),
            ('Book is.', False, 'No.')]),
    ],
    trucos=['What’s this? — It’s a…', 'Simon says!'],
    errores=['Decir «It’s pencil» sin «a».', 'Confundir rubber (goma) y ruler (regla).', 'Decir «a apple» en vez de «an apple».'],
    videos=[('m4ri3ciWEak', 'School objects: English song', 'Il Burbero Maestro Nicola')],
    mas='<p>Pon etiquetas en inglés a las cosas de tu mesa de estudio.</p>',
)
