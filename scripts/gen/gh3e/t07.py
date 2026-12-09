from svgs import *
from ._fig import tabla


def figs():
    f1 = tabla([('h. 1450', 'imprenta de tipos móviles de Gutenberg', C2), ('1453', 'los turcos toman Constantinopla', AC), ('h. 1480', 'La primavera de Botticelli (Florencia)', C3),
                ('h. 1503', 'Leonardo empieza La Gioconda', C4), ('1508-1512', 'Miguel Ángel pinta la bóveda de la Capilla Sixtina', C5), ('1516', 'Utopía de Tomás Moro', C6),
                ('1543', 'Copérnico: la Tierra gira alrededor del Sol', AC)], x2=100, size=12.5, label='El Renacimiento en el tiempo')
    rows = [('Antropocentrismo', 'el ser humano, centro del interés', AC), ('Humanismo', 'recuperar los textos clásicos griegos y latinos', C2), ('Imprenta', 'libros más baratos: las ideas circulan', C3),
            ('Mecenazgo', 'los Médici de Florencia, los papas', C4), ('Arte', 'perspectiva, proporción, modelos clásicos', C5), ('España', 'Nebrija, gramática castellana (1492)', C6)]
    f2 = tabla(rows, x2=150, size=12.5, label='Claves del Renacimiento')
    return [('Un tiempo nuevo', f1, 'El Renacimiento nace en Italia en el siglo XV (Quattrocento) y se extiende por Europa en el XVI.'),
            ('Las ideas del Humanismo', f2, 'El humanista confía en la razón y en la educación para mejorar al ser humano.')]


T = dict(
    n=7, id='renacimiento', titulo='Humanismo y Renacimiento', bloque='Sociedades y territorios: la Edad Moderna', saberes=['B1', 'B6'],
    objetivo='Explicar el paso de la Edad Media a la Moderna, las ideas del Humanismo, el papel de la imprenta y las características del arte del Renacimiento en Italia, Europa y España.',
    flash=[
        'Edad Moderna: de 1453 (caída de Constantinopla) o 1492 a 1789.',
        'Humanismo: antropocentrismo, estudio de los clásicos, confianza en la razón.',
        'La imprenta de tipos móviles (Gutenberg, hacia 1450) difunde las ideas.',
        'Quattrocento (Florencia): Brunelleschi, Donatello, Botticelli. Cinquecento (Roma): Leonardo, Miguel Ángel, Rafael.',
        'En España: Garcilaso, Nebrija; El Escorial; El Greco en Toledo.',
    ],
    cero=[
        'Renacer: volver a admirar Grecia y Roma.',
        'El ser humano pasa al centro: antes era Dios (teocentrismo).',
        'Sin imprenta, cada libro se copiaba a mano.',
    ],
    fondo=[
        ('Del mundo medieval al moderno', r'''<p>En los siglos XV y XVI la economía crece, aumenta el comercio y la burguesía, los reyes refuerzan su poder (<b>monarquías autoritarias</b>) y los europeos llegan a nuevos continentes. La Edad Moderna empieza convencionalmente en <b>1453</b> o en <b>1492</b>.</p>'''),
        ('El Humanismo', r'''<p>Los <b>humanistas</b> leen a los autores griegos y latinos, estudian lenguas, defienden la educación y la crítica. <b>Erasmo de Róterdam</b> fue el más influyente; en España, <b>Antonio de Nebrija</b> publicó la primera gramática del castellano (1492) y Luis Vives escribió sobre educación. La <b>imprenta</b> multiplicó libros y lectores.</p>'''),
        ('El arte del Renacimiento', r'''<p>La arquitectura recupera columnas, cúpulas y proporciones clásicas (cúpula de Santa María del Fiore, de Brunelleschi). La pintura usa la <b>perspectiva</b> y el estudio del cuerpo (Leonardo, Rafael), y la escultura el desnudo clásico (David de Miguel Ángel). En España destacan el estilo plateresco, el Monasterio de El Escorial y El Greco. En la Región, la torre de la catedral de Murcia empezó a construirse en el siglo XVI con cuerpos renacentistas.</p>
<div class="box trap"><b>Cuidado</b> El Renacimiento no rompió con todo lo medieval: la religión siguió siendo muy importante.</div>'''),
    ],
    reel='gh3-t7-renacimiento', sim=('renacimiento', 'Fichas del Renacimiento', 'Lee la pista y adivina de qué artista, obra o idea se trata.'),
    ejemplos=[
        dict(t='Concepto', enun='Explica la diferencia entre teocentrismo y antropocentrismo.',
             sol='<p>¿Qué está en el centro?</p><p class="sol-ok">En el teocentrismo medieval Dios explica todo; en el antropocentrismo el ser humano y sus capacidades pasan a ser el centro del interés, sin negar a Dios.</p>'),
        dict(t='Imprenta', enun='¿Por qué la imprenta ayudó a extender el Humanismo y, después, la Reforma?',
             sol='<p>Más copias, más rápido, más baratas.</p><p class="sol-ok">Los libros y folletos se multiplicaron, llegaron a más lectores y las ideas se difundieron en pocos años.</p>'),
        dict(t='Arte', enun='Señala dos rasgos renacentistas en una cúpula como la de Florencia.',
             sol='<p>Mira las formas clásicas.</p><p class="sol-ok">Proporción y simetría, inspiración en la arquitectura romana (como el Panteón).</p>'),
    ],
    test=[
        dict(q='El Renacimiento nació en…', o=[
            ('Italia', True, 'Florencia, siglo XV.'),
            ('Francia', False, 'Llegó después.'),
            ('España', False, 'Llegó después.'),
            ('Alemania', False, 'No.')]),
        dict(q='Gutenberg es conocido por…', o=[
            ('la imprenta de tipos móviles', True, 'Hacia 1450.'),
            ('pintar la Capilla Sixtina', False, 'Fue Miguel Ángel.'),
            ('descubrir América', False, 'No.'),
            ('la gramática castellana', False, 'Fue Nebrija.')]),
        dict(q='El David y el techo de la Capilla Sixtina son obras de…', o=[
            ('Miguel Ángel', True, 'Escultor, pintor y arquitecto.'),
            ('Leonardo', False, 'No.'),
            ('Botticelli', False, 'No.'),
            ('El Greco', False, 'No.')]),
        dict(q='Un mecenas es…', o=[
            ('quien protege y paga a artistas y sabios', True, 'Como los Médici.'),
            ('un tipo de cúpula', False, 'No.'),
            ('un humanista holandés', False, 'No.'),
            ('un impresor', False, 'No.')]),
    ],
    trucos=['Quattrocento = Florencia; Cinquecento = Roma.', 'Humanismo: Hombre, Humanidades (clásicos), Hacer crítica.', 'Fechas frontera: 1453 y 1492.'],
    errores=['Decir que en el Renacimiento la gente dejó de ser religiosa.', 'Confundir Leonardo y Miguel Ángel.', 'Pensar que la imprenta se inventó en España.'],
    videos=[('D6rT9GPQ2tg', 'Así era el arte del Quattrocento', 'Belén Montilla'), ('zxjg3HhRNsg', 'El Cinquecento', 'Pero eso es otra Historia')],
    mas=r'''<p>Busca una imagen de La escuela de Atenas de Rafael (Museos Vaticanos) e intenta encontrar a Platón y Aristóteles. ¿Qué hacen con las manos y qué significa?</p>''',
)
