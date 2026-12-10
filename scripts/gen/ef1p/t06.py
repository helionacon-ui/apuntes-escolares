from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Rayuela', 'saltar casillas', AC), ('Comba', 'saltar con cuerda', C3), ('Pañuelo', 'correr a por él', C4), ('Escondite', 'buscar y esconderse', C6)], w=360, x2=116, size=16, label='Juegos de siempre')
    f2 = tabla([('Tiza', 'rayuela', AC), ('Cuerda', 'comba', C3), ('Peonza', 'bailarla', C4), ('Canicas', 'al hoyo', C6)], w=360, x2=100, size=16, label='Material')
    return [('Juegos de siempre', f1, 'Pregunta a tus abuelos a qué jugaban.'),
            ('Material', f2, 'Muchos juegos no necesitan casi nada.')]


T = dict(
    n=6, id='juegos-populares', titulo='Juegos populares', bloque='Juegos', saberes=['E1', 'C2'],
    objetivo='Conocer y practicar juegos populares y tradicionales que se juegan en la calle y en el patio, como los que jugaban nuestros abuelos.',
    flash=[
        'Rayuela, comba, pañuelo, escondite.',
        'Peonza y canicas.',
        'Juegos de los abuelos.',
        'Con canciones y reglas.',
        'Se juegan en grupo.',
    ],
    cero=[
        'Las canciones de comba pasan de abuelos a nietos.',
        'La rayuela se dibuja con tiza.',
        'El pañuelo se juega en dos equipos.',
    ],
    fondo=[
        ('Juegos de siempre', '<p>Los <b>juegos populares</b> se juegan desde hace mucho tiempo en la calle y el patio: <b>rayuela</b>, <b>comba</b>, <b>pañuelo</b>, <b>escondite</b>, <b>peonza</b>, <b>canicas</b>, <b>pilla-pilla</b>…</p>'),
        ('Las reglas', '<p>Cada juego tiene sus <b>reglas</b>. Antes de empezar, nos ponemos de acuerdo. Muchos juegos de comba y corro llevan <b>canciones</b>.</p>'),
        ('De abuelos a nietos', '<p>Estos juegos nos los enseñan los <b>mayores</b>. Necesitan muy poco material: una tiza, una cuerda o un pañuelo.</p>\n<div class="box tip"><b>Entrevista</b> Pregunta a tus abuelos a qué jugaban y enséñaselo a tu clase.</div>'),
    ],
    reel='e1p-t6-juegos', sim=('juegos', 'Juegos populares', 'Elige un juego y lee cómo se juega, qué material necesitas y qué trabajas.'),
    ejemplos=[
        dict(t='Material', enun='¿Qué necesitas para la rayuela?',
             sol='<p>Dibujo en el suelo.</p><p class="sol-ok">Una tiza y una piedrecita.</p>'),
        dict(t='Reglas', enun='¿Qué hacemos antes de empezar un juego?',
             sol='<p>Acuerdo.</p><p class="sol-ok">Explicar y aceptar las reglas.</p>'),
        dict(t='Tradición', enun='¿Quién nos enseña los juegos populares?',
             sol='<p>Los mayores.</p><p class="sol-ok">Abuelos, padres y amigos mayores.</p>'),
    ],
    test=[
        dict(q='Para la comba necesito…', o=[
            ('una cuerda', True, 'Para saltar.'),
            ('una pelota', False, 'No.'),
            ('un pañuelo', False, 'No.'),
            ('una tiza', False, 'No.')]),
        dict(q='La rayuela se juega…', o=[
            ('saltando casillas', True, 'A la pata coja.'),
            ('nadando', False, 'No.'),
            ('lanzando a canasta', False, 'No.'),
            ('en bici', False, 'No.')]),
        dict(q='Los juegos populares…', o=[
            ('se juegan desde hace mucho', True, 'Tradición.'),
            ('son nuevos', False, 'No.'),
            ('necesitan pantallas', False, 'No.'),
            ('son de un solo jugador siempre', False, 'No.')]),
        dict(q='En el pañuelo hay…', o=[
            ('dos equipos', True, 'Que corren a por él.'),
            ('un solo jugador', False, 'No.'),
            ('pelotas', False, 'No.'),
            ('agua', False, 'No.')]),
    ],
    trucos=['Reglas claras antes de jugar.', 'Los abuelos saben muchos juegos.'],
    errores=['Cambiar las reglas a mitad sin avisar.', 'No dejar jugar a alguien.', 'Pensar que sin pantallas no se juega.'],
    videos=[('mx8pNoOUjU4', '15 juegos tradicionales con los que jugaban padres y abuelos', 'MUNDO DE LA ACTIVIDAD FÍSICA.')],
    mas='<p>Jugad en familia a un juego de cuando vuestros abuelos eran pequeños.</p>',
)
