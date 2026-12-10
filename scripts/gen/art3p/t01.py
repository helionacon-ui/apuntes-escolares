from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('Pintura', 'imagen plana con colores', C4), ('Escultura', 'figura con volumen', C3), ('Arquitectura', 'edificios y espacios', C2),
            ('Música', 'sonidos organizados', AC), ('Danza y teatro', 'el cuerpo y la voz en escena', C5), ('Cine y cómic', 'imágenes que cuentan', C6)]
    f1 = tabla(rows, x2=150, size=15, label='Las artes')
    f2 = flujo([('Mirar', ['despacio,', 'sin prisa'], AC), ('Describir', ['qué hay,', 'colores, formas'], C2), ('Sentir', ['qué me', 'transmite'], C3), ('Opinar', ['me gusta', 'porque…'], C6)],
               label='Cómo mirar una obra', bw=110, gap=20, h=78, size=14)
    return [('Muchas formas de arte', f1, 'Una misma fiesta puede reunir varias artes: música, danza, trajes y decoración.'),
            ('Cuatro pasos para mirar', f2, 'No hay respuestas tontas: cada persona ve cosas distintas en una obra.')]


T = dict(
    n=1, id='mirar', titulo='Mirar y disfrutar el arte', bloque='Recepción y análisis', saberes=['A1', 'A2', 'A3'],
    objetivo='Reconocer las distintas artes, mirar y escuchar obras con atención, describirlas con palabras sencillas, decir qué nos hacen sentir y comportarse bien en museos y espectáculos.',
    flash=[
        'Pintura, escultura, arquitectura, música, danza, teatro, cine y cómic.',
        'Mirar despacio, describir, sentir y opinar.',
        'En el museo: mirar sin tocar.',
        'En un concierto: escuchar en silencio y aplaudir al final.',
        'Todas las opiniones valen si se dicen con respeto.',
    ],
    cero=[
        'El belén de Salzillo, en Murcia, está hecho con figuras de madera.',
        'El Teatro Romano de Cartagena es arquitectura antigua.',
        'Una canción de cuna también es arte: es música.',
    ],
    fondo=[
        ('Las artes', r'''<p>Hay muchas formas de arte: la <b>pintura</b> (imágenes planas), la <b>escultura</b> (figuras con volumen), la <b>arquitectura</b> (edificios), la <b>música</b> (sonidos), la <b>danza</b> y el <b>teatro</b> (el cuerpo y la voz) y el <b>cine</b> y el <b>cómic</b> (imágenes que cuentan historias).</p>'''),
        ('Cómo mirar una obra', r'''<p>1. <b>Mira</b> despacio. 2. <b>Describe</b> lo que ves: personas, colores, formas. 3. Piensa qué te hace <b>sentir</b>. 4. Da tu <b>opinión</b>: «Me gusta porque…». Con la música es igual, pero escuchando.</p>'''),
        ('Museos y espectáculos', r'''<p>En la Región hay museos para visitar en familia, como el Museo Salzillo o el Museo Arqueológico de Murcia y el Museo del Teatro Romano de Cartagena. En los museos: no tocar, no correr, hablar bajito. En un teatro o un concierto: llegar puntual, apagar el móvil y aplaudir al final.</p>
<div class="box tip"><b>Juego</b> «Veo, veo» con un cuadro: describe un detalle y que tu familia lo encuentre.</div>'''),
    ],
    reel='a3p-t1-mirar', sim=('museo', '¿Qué arte es?', 'Lee cada ejemplo y elige a qué arte pertenece. La última pregunta es sobre cómo comportarse en un museo.'),
    ejemplos=[
        dict(t='Clasificar', enun='¿Qué arte es una catedral? ¿Y una canción?',
             sol='<p>Edificio / sonidos.</p><p class="sol-ok">Arquitectura y música.</p>'),
        dict(t='Describir', enun='Describe en una frase un cuadro de un barco en el mar.',
             sol='<p>Qué hay y cómo es.</p><p class="sol-ok">Hay un barco blanco sobre un mar azul oscuro y el cielo está naranja.</p>'),
        dict(t='Opinar', enun='Da tu opinión sobre una obra que te guste.',
             sol='<p>Me gusta porque…</p><p class="sol-ok">Me gusta porque los colores son alegres y me recuerda al verano.</p>'),
    ],
    test=[
        dict(q='Una figura de madera con volumen es…', o=[
            ('una escultura', True, 'Se puede rodear.'),
            ('una pintura', False, 'Es plana.'),
            ('una canción', False, 'No.'),
            ('un cómic', False, 'No.')]),
        dict(q='En un museo debemos…', o=[
            ('mirar sin tocar', True, 'Para cuidar las obras.'),
            ('correr', False, 'No.'),
            ('tocar las esculturas', False, 'No.'),
            ('gritar', False, 'No.')]),
        dict(q='El primer paso para mirar una obra es…', o=[
            ('mirar despacio', True, 'Sin prisa.'),
            ('dar una nota', False, 'No.'),
            ('irse rápido', False, 'No.'),
            ('hacer una foto', False, 'No es lo primero.')]),
        dict(q='Al acabar un concierto…', o=[
            ('aplaudimos', True, 'Es una forma de dar las gracias.'),
            ('nos vamos sin más', False, 'No.'),
            ('silbamos', False, 'No.'),
            ('miramos el móvil', False, 'No.')]),
    ],
    trucos=['Mirar, describir, sentir, opinar.', 'Mira con los ojos, no con las manos.'],
    errores=['Decir solo «es feo» sin explicar por qué.', 'Tocar las obras.', 'Hablar alto en un concierto.'],
    videos=[('HA3kCFM7848', 'Diez obras de arte imprescindibles para niños', 'Rafael López Borrego')],
    mas=r'''<p>Visita con tu familia un museo de tu localidad y elige tu obra favorita para explicarla en clase.</p>''',
)
