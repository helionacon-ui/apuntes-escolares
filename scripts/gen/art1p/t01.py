from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Pintura', 'colores sobre papel o tela', AC), ('Escultura', 'figuras con volumen', C3), ('Música', 'sonidos que se escuchan', C4), ('Danza', 'el cuerpo que baila', C6)], w=369, x2=116, size=16, label='Tipos de arte')
    f2 = tabla([('Miro', 'sin tocar', AC), ('Hablo', 'en voz baja', C3), ('Ando', 'sin correr', C4), ('Opino', '¿qué me hace sentir?', C6)], w=360, x2=100, size=16, label='En el museo')
    return [('Tipos de arte', f1, 'También son arte el teatro, el cine y la fotografía.'),
            ('En el museo', f2, 'Así las obras duran para todos.')]


T = dict(
    n=1, id='arte', titulo='Miramos y escuchamos el arte', bloque='Mirar y escuchar', saberes=['A1', 'A3', 'A2'],
    objetivo='Conocer distintos tipos de arte, mirar y escuchar obras con atención, decir lo que nos hacen sentir y saber comportarnos en un museo o un espectáculo.',
    flash=[
        'Pintura, escultura, música, danza, teatro, cine.',
        'Miro con atención.',
        '¿Qué veo? ¿Qué siento?',
        'En el museo: mirar sin tocar.',
        'Hay arte en nuestra Región.',
    ],
    cero=[
        'En Murcia está el Museo Salzillo, con figuras de belén.',
        'El Teatro Romano de Cartagena tiene unos 2000 años.',
        'La música de la banda del pueblo también es arte.',
    ],
    fondo=[
        ('Tipos de arte', '<p>El <b>arte</b> son las cosas bonitas o interesantes que crean las personas: <b>pinturas</b>, <b>esculturas</b>, <b>edificios</b>, <b>música</b>, <b>danza</b>, <b>teatro</b> y <b>cine</b>.</p>'),
        ('Mirar y escuchar', '<p>Para disfrutar del arte, miramos despacio y nos preguntamos: <b>¿qué veo?</b>, <b>¿qué colores hay?</b>, <b>¿qué me hace sentir?</b> No hay una única respuesta: cada persona siente cosas distintas.</p>'),
        ('Arte cerca de casa', '<p>En la Región de Murcia hay mucho arte: el <b>Museo Salzillo</b> en Murcia, el <b>Teatro Romano</b> de Cartagena, las <b>fiestas</b> y la <b>música</b> de cada pueblo. En los museos <b>miramos sin tocar</b> y hablamos bajito.</p>\n<div class="box tip"><b>Plan</b> Visitad en familia un museo de vuestra localidad: muchos son gratuitos.</div>'),
    ],
    reel='a1p-t1-arte', sim=('museo', '¿Qué tipo de arte es?', 'Lee cada obra y di qué tipo de arte es.'),
    ejemplos=[
        dict(t='Tipo', enun='Una figura de madera de un pastor. ¿Qué arte es?',
             sol='<p>Tiene volumen.</p><p class="sol-ok">Escultura.</p>'),
        dict(t='Sentir', enun='Miras un cuadro con colores alegres. ¿Qué puedes decir?',
             sol='<p>Lo que sientes.</p><p class="sol-ok">«Me pone contento porque tiene colores brillantes.»</p>'),
        dict(t='Museo', enun='¿Puedes tocar las esculturas de un museo?',
             sol='<p>Normas.</p><p class="sol-ok">No: se miran sin tocar.</p>'),
    ],
    test=[
        dict(q='Un cuadro es…', o=[
            ('una pintura', True, 'Colores sobre tela.'),
            ('una escultura', False, 'No.'),
            ('una canción', False, 'No.'),
            ('una danza', False, 'No.')]),
        dict(q='La danza usa…', o=[
            ('el cuerpo', True, 'Bailando.'),
            ('pinceles', False, 'No.'),
            ('barro', False, 'No.'),
            ('cámaras', False, 'No.')]),
        dict(q='En un museo…', o=[
            ('miro sin tocar', True, 'Normas.'),
            ('corro', False, 'No.'),
            ('grito', False, 'No.'),
            ('toco todo', False, 'No.')]),
        dict(q='El Teatro Romano está en…', o=[
            ('Cartagena', True, 'Tiene unos 2000 años.'),
            ('Madrid', False, 'No.'),
            ('París', False, 'No.'),
            ('Roma solo', False, 'Hay uno en Cartagena.')]),
    ],
    trucos=['¿Qué veo? ¿Qué siento?', 'Museo: mirar sin tocar.'],
    errores=['Decir «no me gusta» sin mirar con calma.', 'Tocar las obras.', 'Pensar que solo es arte la pintura.'],
    videos=[('HA3kCFM7848', 'Diez obras de arte imprescindibles para niños', 'Rafael López Borrego')],
    mas='<p>Elige un cuadro famoso en un libro y cuéntale a tu familia qué ves y qué sientes.</p>',
)
