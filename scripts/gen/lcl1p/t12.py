from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('Rima', 'ratón · camión', AC), ('Adivinanza', 'una pregunta con pistas', C3), ('Trabalenguas', 'difícil de decir rápido', C4), ('Canción', 'se canta jugando', C6)]
    f1 = tabla(rows, w=380, x2=130, size=16, label='Jugar con las palabras')
    rows2 = [('Sol', 'caracol', AC), ('Luna', 'cuna', C3), ('Mar', 'jugar', C4)]
    f2 = tabla(rows2, w=240, x2=80, size=17, label='Palabras que riman')
    return [('Poesía y juegos', f1, 'La poesía se escribe en versos, líneas cortas que suenan bonito.'),
            ('Riman', f2, 'Dos palabras riman si terminan igual.')]


T = dict(
    n=12, id='poesia', titulo='Poesías, adivinanzas y trabalenguas', bloque='Educación literaria', saberes=['C3', 'B2'],
    objetivo='Recitar poemas cortos, descubrir palabras que riman, resolver e inventar adivinanzas y decir trabalenguas y canciones populares.',
    flash=[
        'La poesía se escribe en versos.',
        'Riman las palabras que acaban igual.',
        'Adivinanza: pistas para adivinar algo.',
        'Trabalenguas: difícil de decir rápido.',
        'Canciones de corro y de comba.',
    ],
    cero=[
        'Las canciones para saltar a la comba.',
        'Las adivinanzas que cuentan los abuelos.',
        'Los poemas que recitas en clase.',
    ],
    fondo=[
        ('La poesía', '<p>Los <b>poemas</b> se escriben en líneas cortas llamadas <b>versos</b>. Muchos versos <b>riman</b>: terminan con sonidos iguales, como <b>sol</b> y <b>caracol</b>. Recitamos despacio y con ritmo.</p>'),
        ('Adivinanzas', '<p>Una <b>adivinanza</b> da <b>pistas</b> para descubrir algo: «Tengo agujas y no sé coser…» (el reloj). Para inventar una, piensa en algo y describe cómo es sin decir su nombre.</p>'),
        ('Trabalenguas y canciones', '<p>Los <b>trabalenguas</b> juegan con sonidos parecidos y son difíciles de decir deprisa. Las <b>canciones</b> de corro y de comba las aprendemos jugando y pasan de abuelos a nietos.</p>\n<div class="box tip"><b>Pregunta en casa</b> ¿Qué canciones de comba o adivinanzas sabían tus abuelos?</div>'),
    ],
    reel='l1p-t12-poesia', sim=('adivinanzas', 'Adivinanzas y rimas', 'Resuelve adivinanzas y busca palabras que riman.'),
    ejemplos=[
        dict(t='Rima', enun='Busca una palabra que rime con «gato».',
             sol='<p>Termina en -ato.</p><p class="sol-ok">pato, zapato, plato…</p>'),
        dict(t='Adivinanza', enun='Tiene cuatro patas y no anda; tiene respaldo y no es cama. ¿Qué es?',
             sol='<p>Sirve para sentarse.</p><p class="sol-ok">La silla.</p>'),
        dict(t='Inventar', enun='Inventa pistas para «el sol».',
             sol='<p>Cómo es sin decir su nombre.</p><p class="sol-ok">«Soy redondo, amarillo y caliente, y salgo por la mañana.»</p>'),
    ],
    test=[
        dict(q='Las líneas de un poema se llaman…', o=[
            ('versos', True, 'Líneas cortas.'),
            ('frases largas', False, 'No.'),
            ('párrafos', False, 'No.'),
            ('títulos', False, 'No.')]),
        dict(q='¿Qué rima con «luna»?', o=[
            ('cuna', True, 'Acaban en -una.'),
            ('sol', False, 'No.'),
            ('noche', False, 'No.'),
            ('estrella', False, 'No.')]),
        dict(q='Una adivinanza da…', o=[
            ('pistas', True, 'Para adivinar.'),
            ('la respuesta al principio', False, 'No.'),
            ('órdenes', False, 'No.'),
            ('números', False, 'No.')]),
        dict(q='Un trabalenguas es…', o=[
            ('difícil de decir rápido', True, 'Juega con sonidos.'),
            ('un cuento largo', False, 'No.'),
            ('una carta', False, 'No.'),
            ('una lista', False, 'No.')]),
    ],
    trucos=['Riman si acaban igual.', 'Adivinanza: describe sin decir el nombre.'],
    errores=['Decir la respuesta en la propia adivinanza.', 'Pensar que todas las poesías tienen que rimar.', 'Recitar demasiado rápido.'],
    videos=[('-zX1wElrRrQ', 'La rima asonante y consonante, verso y estrofa', 'SmartFun')],
    mas='<p>Pregunta a tus abuelos por una canción de cuando eran niños y apréndela.</p>',
)
