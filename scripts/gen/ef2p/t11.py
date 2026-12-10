from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Parque', 'juegos y paseos', AC), ('Playa', 'carreras en la arena', C2), ('Monte', 'paseo por el sendero', C6)], w=360, x2=100, size=16, label='Al aire libre')
    f2 = tabla([('Basura', 'a mi bolsa', C4), ('Plantas', 'no las arranco', C6), ('Animales', 'los miro sin molestar', C3), ('Grupo', 'no me separo', AC)], w=360, x2=106, size=16, label='Cuidar la naturaleza')
    return [('Al aire libre', f1, 'En la Región hay playas, montes y parques.'),
            ('Cuidar la naturaleza', f2, 'Dejamos el lugar como lo encontramos.')]


T = dict(
    n=11, id='naturaleza', titulo='Jugamos en la naturaleza', bloque='Naturaleza', saberes=['F1', 'A1'],
    objetivo='Jugar y pasear al aire libre (parque, playa y monte), protegerse del sol, no separarse del grupo y cuidar la naturaleza.',
    flash=[
        'Parque, playa y monte.',
        'Gorra, agua y crema.',
        'No me separo del grupo.',
        'La basura, a mi bolsa.',
        'Plantas y animales, sin molestar.',
    ],
    cero=[
        'Pasear por Calblanque o por Sierra Espuña con la familia.',
        'Jugar en la arena de la playa.',
        'Buscar pistas en un parque.',
    ],
    fondo=[
        ('Jugar fuera', '<p>Al <b>aire libre</b> podemos correr en el <b>parque</b>, jugar en la <b>playa</b> y pasear por el <b>monte</b>. En la Región tenemos lugares preciosos como <b>Sierra Espuña</b> o <b>Calblanque</b>.</p>'),
        ('Con seguridad', '<p>Llevamos <b>gorra</b>, <b>agua</b> y <b>crema solar</b>. Vamos siempre con un <b>adulto</b>, por el <b>sendero</b> y sin separarnos del grupo.</p>'),
        ('Cuidar la naturaleza', '<p>No dejamos <b>basura</b> (la guardamos en nuestra bolsa), no arrancamos <b>plantas</b> y miramos a los <b>animales</b> sin molestarlos. Dejamos el lugar como lo encontramos.</p>\n<div class="box tip"><b>Juego</b> Haced en el parque una búsqueda del tesoro con pistas dibujadas.</div>'),
    ],
    reel='e2p-t11-naturaleza', sim=('excursion', 'De excursión', 'Elige qué harías en cada situación de una excursión.'),
    ejemplos=[
        dict(t='Mochila', enun='¿Qué llevas a la playa en verano?',
             sol='<p>Calor y sol.</p><p class="sol-ok">Agua, gorra y crema solar.</p>'),
        dict(t='Basura', enun='Terminas el almuerzo en el monte. ¿Qué haces con el papel?',
             sol='<p>Nada en el suelo.</p><p class="sol-ok">Lo guardo en mi bolsa.</p>'),
        dict(t='Grupo', enun='Ves un camino bonito fuera del sendero. ¿Qué haces?',
             sol='<p>Seguridad.</p><p class="sol-ok">Sigo con el grupo por el sendero.</p>'),
    ],
    test=[
        dict(q='En el monte vamos…', o=[
            ('por el sendero', True, 'Seguros.'),
            ('por donde quiera', False, 'No.'),
            ('solos', False, 'No.'),
            ('corriendo cuesta abajo', False, 'No.')]),
        dict(q='La basura…', o=[
            ('a mi bolsa', True, 'Nada en el suelo.'),
            ('bajo una piedra', False, 'No.'),
            ('al río', False, 'No.'),
            ('al suelo', False, 'No.')]),
        dict(q='Con mucho sol llevo…', o=[
            ('gorra y agua', True, 'Protección.'),
            ('abrigo', False, 'No.'),
            ('nada', False, 'No.'),
            ('bufanda', False, 'No.')]),
        dict(q='Los animales del campo…', o=[
            ('se miran sin molestar', True, 'Respeto.'),
            ('se cogen', False, 'No.'),
            ('se persiguen', False, 'No.'),
            ('se llevan a casa', False, 'No.')]),
    ],
    trucos=['Sendero, grupo, adulto.', 'Nada en el suelo.'],
    errores=['Separarse del grupo.', 'Dejar basura en la naturaleza.', 'Ir sin agua ni gorra en verano.'],
    videos=[('490Yu-0c7oU', 'Formas de orientarse: puntos cardinales, mapas, el sol y la brújula', 'Smile and Learn - Español')],
    mas='<p>Organizad un paseo en familia por un parque o un monte cercano y recoged la basura que encontréis.</p>',
)
