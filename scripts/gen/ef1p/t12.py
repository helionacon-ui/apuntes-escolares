from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Mirar', 'antes de correr', AC), ('Sin empujar', 'nadie se hace daño', C3), ('Material', 'bien colocado', C4), ('Turno', 'esperar', C6)], w=360, x2=135, size=16, label='Jugar seguros')
    f2 = tabla([('Aviso', 'a un adulto', AC), ('112', 'emergencias', C4), ('Digo', 'qué pasa y dónde', C6)], w=360, x2=100, size=16, label='Pedir ayuda')
    return [('Jugar seguros', f1, 'El juego seguro es más divertido.'),
            ('Pedir ayuda', f2, 'El 112 es gratis y funciona desde cualquier teléfono.')]


T = dict(
    n=12, id='seguridad', titulo='Juego seguro y pido ayuda', bloque='Salud', saberes=['B2', 'B1', 'D1'],
    objetivo='Jugar sin hacernos daño, usar bien el material, ayudar a un compañero que se hace daño avisando a un adulto y conocer el teléfono 112.',
    flash=[
        'Juego sin empujar.',
        'Uso bien el material.',
        'Si alguien se hace daño, aviso.',
        'Emergencias: 112.',
        'Digo qué pasa y dónde.',
    ],
    cero=[
        'En el patio no se sube a las porterías.',
        'Si un compañero se cae, avisamos a la maestra.',
        'El 112 atiende emergencias en toda Europa.',
    ],
    fondo=[
        ('Jugar seguros', '<p>Para no hacernos daño, <b>miramos</b> antes de correr, <b>no empujamos</b>, usamos el <b>material</b> como se debe y esperamos nuestro <b>turno</b>. No nos subimos a las porterías ni a las canastas.</p>'),
        ('Si alguien se hace daño', '<p>Si un compañero se cae o se hace daño, <b>no lo movemos</b> y <b>avisamos a un adulto</b> enseguida. Le acompañamos y le tranquilizamos.</p>'),
        ('El 112', '<p>Si hay una emergencia y no hay ningún adulto que ayude, llamamos al <b>112</b>. Decimos <b>qué pasa</b> y <b>dónde estamos</b>, y no colgamos hasta que nos lo digan.</p>\n<div class="box tip"><b>En casa</b> Aprende tu dirección de memoria con tu familia.</div>'),
    ],
    reel='e1p-t12-seguridad', sim=('ayuda', 'Pedir ayuda', 'Elige qué harías en cada situación.'),
    ejemplos=[
        dict(t='Ayuda', enun='Un compañero se cae y le duele la rodilla. ¿Qué haces?',
             sol='<p>Primero avisar.</p><p class="sol-ok">Aviso a un adulto y me quedo con él.</p>'),
        dict(t='112', enun='¿Para qué sirve el 112?',
             sol='<p>Emergencias.</p><p class="sol-ok">Para pedir ayuda en una emergencia.</p>'),
        dict(t='Material', enun='¿Podemos colgarnos de la portería?',
             sol='<p>Seguridad.</p><p class="sol-ok">No: se puede caer encima.</p>'),
    ],
    test=[
        dict(q='El teléfono de emergencias es…', o=[
            ('el 112', True, 'Gratis.'),
            ('el 123', False, 'No.'),
            ('el 999', False, 'No.'),
            ('el 000', False, 'No.')]),
        dict(q='Si alguien se hace daño…', o=[
            ('aviso a un adulto', True, 'Primero.'),
            ('me voy', False, 'No.'),
            ('me río', False, 'No.'),
            ('lo muevo a la fuerza', False, 'No.')]),
        dict(q='En el patio…', o=[
            ('juego sin empujar', True, 'Seguro.'),
            ('empujo', False, 'No.'),
            ('me subo a la portería', False, 'No.'),
            ('corro sin mirar', False, 'No.')]),
        dict(q='Al llamar al 112 digo…', o=[
            ('qué pasa y dónde estoy', True, 'Información.'),
            ('un chiste', False, 'No.'),
            ('nada', False, 'No.'),
            ('mi color favorito', False, 'No.')]),
    ],
    trucos=['Sin empujar, mirando.', 'Avisar a un adulto · 112.'],
    errores=['Llamar al 112 en broma.', 'Mover a alguien que se ha hecho daño.', 'Subirse a las porterías.'],
    videos=[('EtdYprHNfWA', 'Jóvenes seguros: la conducta PAS', 'Fundación Mapfre')],
    mas='<p>Haced en casa un cartel con el 112 y vuestra dirección y ponedlo junto al teléfono.</p>',
)
