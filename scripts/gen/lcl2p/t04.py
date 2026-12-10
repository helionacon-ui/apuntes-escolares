from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Antes', ['título y dibujo'], AC), ('Durante', ['leer despacio'], C3), ('Después', ['contar qué pasó'], C6)], label='Leer bien', bw=125, gap=26, h=64, size=14)
    rows = [('¿Quién?', 'los personajes', AC), ('¿Dónde?', 'el lugar', C3), ('¿Qué pasa?', 'lo que ocurre', C4), ('¿Cómo acaba?', 'el final', C6)]
    f2 = tabla(rows, w=360, x2=150, size=16, label='Preguntas para entender')
    return [('Tres momentos', f1, 'Mira el título y los dibujos antes de empezar.'),
            ('Preguntas mágicas', f2, 'Si sabes responderlas, has entendido el texto.')]


T = dict(
    n=4, id='lectura', titulo='Leer y comprender', bloque='Comunicación', saberes=['B3', 'C1'],
    objetivo='Leer en voz alta con buena pronunciación y ritmo, entender textos breves respondiendo a preguntas sencillas y disfrutar de la lectura en la biblioteca de aula.',
    flash=[
        'Mira el título y los dibujos.',
        'Lee despacio y en voz alta.',
        'Para en los puntos.',
        '¿Quién? ¿Dónde? ¿Qué pasa?',
        'Cuenta con tus palabras lo que has leído.',
    ],
    cero=[
        'Leer con tu familia antes de dormir.',
        'En la biblioteca del cole hay libros para ti.',
        'Los carteles de la calle también se leen.',
    ],
    fondo=[
        ('Antes de leer', '<p>Miramos el <b>título</b> y los <b>dibujos</b>. ¿De qué tratará? Así nuestra cabeza se prepara para entender.</p>'),
        ('Mientras leemos', '<p>Leemos <b>despacio</b> y <b>claro</b>. En el <b>punto</b> paramos un poco. En las preguntas (¿?) la voz sube, y en las exclamaciones (¡!) ponemos emoción. Si una palabra es difícil, la leemos dos veces.</p>'),
        ('Después de leer', '<p>Contestamos: <b>¿quién?</b>, <b>¿dónde?</b>, <b>¿qué pasa?</b>, <b>¿cómo acaba?</b> Después contamos la historia con nuestras palabras y decimos si nos ha gustado.</p>\n<div class="box tip"><b>Idea</b> Hazte socio de la biblioteca municipal de tu pueblo o barrio con tu familia: es gratis.</div>'),
    ],
    reel='l2p-t4-leer', sim=('lectura', 'El barco de Pablo', 'Lee el texto y contesta las preguntas.'),
    ejemplos=[
        dict(t='Quién', enun='«Marta juega con su perro Toby en el parque.» ¿Quién juega?',
             sol='<p>Busca el nombre.</p><p class="sol-ok">Marta y su perro Toby.</p>'),
        dict(t='Dónde', enun='En la misma frase, ¿dónde juegan?',
             sol='<p>Busca el lugar.</p><p class="sol-ok">En el parque.</p>'),
        dict(t='Leer con emoción', enun='¿Cómo lees «¡Qué bonito!»?',
             sol='<p>Lleva ¡!</p><p class="sol-ok">Con alegría, con emoción.</p>'),
    ],
    test=[
        dict(q='Antes de leer miramos…', o=[
            ('el título y los dibujos', True, 'Nos preparan.'),
            ('el final', False, 'No.'),
            ('nada', False, 'No.'),
            ('la última página', False, 'No.')]),
        dict(q='En un punto…', o=[
            ('paramos un poco', True, 'Pausa.'),
            ('gritamos', False, 'No.'),
            ('seguimos sin parar', False, 'No.'),
            ('cerramos el libro', False, 'No.')]),
        dict(q='«¿Dónde?» pregunta por…', o=[
            ('el lugar', True, 'Dónde pasa.'),
            ('la persona', False, 'Es ¿quién?'),
            ('la hora', False, 'Es ¿cuándo?'),
            ('el final', False, 'No.')]),
        dict(q='Después de leer…', o=[
            ('cuento con mis palabras lo que pasó', True, 'Así compruebo que lo entendí.'),
            ('lo olvido', False, 'No.'),
            ('leo otro sin pensar', False, 'No.'),
            ('arranco la hoja', False, 'No.')]),
    ],
    trucos=['Título, dibujos, ¡a leer!', 'Quién, dónde, qué pasa, cómo acaba.'],
    errores=['Leer tan rápido que no se entiende.', 'No parar en los puntos.', 'Inventar palabras en vez de leerlas.'],
    videos=[('SBIyxR8pBNc', 'Comprensión lectora para niños', 'La BiBlioTHeKa')],
    mas='<p>Lee cada noche un ratito con tu familia y elegid juntos el siguiente libro en la biblioteca.</p>',
)
