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
    objetivo='Reconocer las distintas artes, describir una obra con palabras propias, conocer parte del patrimonio artístico de la Región de Murcia y saber comportarse en un museo o un espectáculo.',
    flash=[
        'Las artes: pintura, escultura, arquitectura, música, danza, teatro, cine y cómic.',
        'Para mirar una obra: mirar, describir, sentir y opinar.',
        'El patrimonio es la herencia artística que debemos cuidar.',
        'En el museo se mira sin tocar y se habla en voz baja.',
        'Salzillo, el Teatro Romano y la Catedral: arte cerca de casa.',
    ],
    cero=[
        'Si te paras ante un belén y miras las caras de las figuras, ya estás mirando arte.',
        'La música de una procesión, el traje de huertano o un mural de tu barrio también son arte.',
        'Una opinión vale más si explicas el porqué: «me gusta porque los colores son alegres».',
    ],
    fondo=[
        ('¿Qué es el arte?', r'''<p>El <b>arte</b> es la forma que tenemos las personas de expresar ideas, emociones e historias con imágenes, sonidos, movimientos o palabras. Hay <b>artes plásticas y visuales</b> (pintura, escultura, arquitectura, fotografía, cómic, cine) y <b>artes musicales y escénicas</b> (música, danza, teatro).</p>
<p>Cada época y cada cultura tiene su forma de hacer arte. Por eso, al mirar una obra, nos preguntamos <b>quién</b> la hizo, <b>cuándo</b> y <b>para qué</b>.</p>'''),
        ('Arte en la Región de Murcia', r'''<p>En Murcia está el <b>Museo Salzillo</b>, con el belén y los pasos de Semana Santa del escultor barroco <b>Francisco Salzillo</b>, del siglo XVIII. La <b>Catedral de Murcia</b> tiene una fachada barroca llena de esculturas. En Cartagena se puede visitar el <b>Teatro Romano</b>, que estuvo enterrado bajo el barrio y se descubrió en 1988.</p>
<p>El pintor murciano <b>Ramón Gaya</b> tiene un museo en la plaza de Santa Catalina de Murcia. Y la música también es patrimonio: los <b>auroros</b>, las <b>cuadrillas</b> o el <b>Cante de las Minas</b> de La Unión.</p>'''),
        ('Cómo comportarse', r'''<p>En un museo: <b>no se tocan</b> las obras, se habla en voz baja y no se usa el flash. En un concierto o en el teatro: se llega a tiempo, se apaga el móvil, se escucha en silencio y se aplaude al final.</p>
<div class="box tip"><b>Idea</b> Lleva una libreta y dibuja tu obra favorita. Dibujar te obliga a mirar mejor.</div>'''),
    ],
    reel='a6p-t1-mirar', sim=('museo', '¿Qué arte es?', 'Lee cada ejemplo y elige a qué arte pertenece. La última pregunta es sobre cómo comportarse.'),
    ejemplos=[
        dict(t='Describir', enun='Describe en una frase un paso de Salzillo, siguiendo los pasos «mirar, describir, sentir, opinar».',
             sol='<p>Miro las figuras de madera pintada; describo sus gestos y sus ropas; siento emoción; opino.</p><p class="sol-ok">«Las figuras parecen moverse y sus caras expresan tristeza; me gusta porque cuentan una historia sin palabras.»</p>'),
        dict(t='Clasificar', enun='¿Qué artes aparecen en el Bando de la Huerta?',
             sol='<p>Hay música (cuadrillas y coros), danza (parrandas y jotas) y trajes y adornos (artesanía).</p><p class="sol-ok">Música, danza y artes plásticas a la vez.</p>'),
        dict(t='Normas', enun='Tu amigo quiere hacer una foto con flash a un cuadro. ¿Qué le dices?',
             sol='<p>La luz fuerte puede estropear los colores con el tiempo y molesta a los demás.</p><p class="sol-ok">Que quite el flash, o que no haga la foto si el museo lo prohíbe.</p>'),
    ],
    test=[
        dict(q='¿Qué es una escultura?', o=[
            ('una figura con volumen', True, 'Se puede rodear.'),
            ('una imagen plana', False, 'Eso es pintura o dibujo.'),
            ('un sonido', False, 'Eso es música.'),
            ('un edificio', False, 'Eso es arquitectura.')]),
        dict(q='Francisco Salzillo fue…', o=[
            ('un escultor murciano', True, 'Hizo belenes y pasos de Semana Santa.'),
            ('un cantante', False, 'No.'),
            ('un arquitecto romano', False, 'No.'),
            ('un director de cine', False, 'No.')]),
        dict(q='En un museo…', o=[
            ('miramos sin tocar', True, 'Así las obras duran.'),
            ('podemos tocar todo', False, 'Las obras se estropean.'),
            ('gritamos', False, 'Hay que hablar bajo.'),
            ('comemos en las salas', False, 'No.')]),
        dict(q='¿Dónde está el Teatro Romano de la Región?', o=[
            ('en Cartagena', True, 'Se descubrió en 1988.'),
            ('en Lorca', False, 'No.'),
            ('en Yecla', False, 'No.'),
            ('en Águilas', False, 'No.')]),
    ],
    trucos=['Para opinar, empieza con «me gusta porque…» o «no me gusta porque…».', 'Pregunta siempre quién, cuándo y para qué se hizo la obra.'],
    errores=['Decir solo «es bonito» sin explicar por qué.', 'Pensar que el arte solo está en los museos.', 'Tocar las obras para ver cómo son.'],
    videos=[('HA3kCFM7848', 'Diez obras de arte imprescindibles para niños', 'Rafael López Borrego')],
    mas=r'''<p>Visita con tu familia un museo de tu municipio (muchos son gratis algunos días) y elige una obra para contarla en clase. En ESO estudiarás los estilos artísticos con más detalle.</p>''',
)
