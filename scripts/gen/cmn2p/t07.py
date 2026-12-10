from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Madera', 'de los árboles · mesa', C4), ('Metal', 'duro y brillante · cuchara', AC), ('Vidrio', 'transparente · vaso', C2), ('Plástico', 'ligero · botella', C3), ('Lana', 'suave · jersey', C6)], w=360, x2=106, size=16, label='Materiales')
    f2 = tabla([('Sólida', 'hielo', C2), ('Líquida', 'agua del grifo', AC), ('Gas', 'vapor de la olla', C4)], w=360, x2=100, size=16, label='El agua cambia')
    return [('Materiales', f1, 'Cada objeto está hecho del material que mejor le va.'),
            ('El agua cambia', f2, 'Con frío se congela; con calor, se evapora.')]


T = dict(
    n=7, id='materiales', titulo='Los materiales y el agua', bloque='Cultura científica', saberes=['A4', 'C4'],
    objetivo='Reconocer de qué materiales están hechos los objetos, sus propiedades sencillas, los estados del agua y cómo separar los residuos para reciclar.',
    flash=[
        'Madera, metal, vidrio, plástico, papel, lana.',
        'Duro o blando, transparente o no.',
        'Agua: sólida, líquida y gas.',
        'Reciclar: amarillo, azul, verde.',
        'Ahorra agua.',
    ],
    cero=[
        'Las mesas del cole son de madera o metal.',
        'El hielo del congelador es agua sólida.',
        'El vapor sale de la olla cuando hierve.',
    ],
    fondo=[
        ('Los materiales', '<p>Los objetos están hechos de <b>materiales</b>: <b>madera</b> (de los árboles), <b>metal</b>, <b>vidrio</b>, <b>plástico</b>, <b>papel</b> y <b>lana</b>. Algunos son <b>duros</b> y otros <b>blandos</b>; unos son <b>transparentes</b> y otros no.</p>'),
        ('El agua cambia', '<p>El agua puede estar <b>sólida</b> (hielo), <b>líquida</b> (la del grifo) o en <b>gas</b> (vapor). Con frío se <b>congela</b>; con calor, el hielo se <b>derrite</b> y el agua se <b>evapora</b>.</p>'),
        ('Reciclar', '<p>Separamos la basura: <b>amarillo</b> para envases de plástico y latas, <b>azul</b> para papel y cartón, <b>verde</b> para vidrio. Y cerramos el grifo mientras nos lavamos los dientes.</p>\n<div class="box tip"><b>Experimento</b> Pon un cubito de hielo al sol y otro a la sombra: ¿cuál se derrite antes?</div>'),
    ],
    reel='c2p-t7-materiales', sim=('materiales', 'Materiales', 'Di de qué material son las cosas y qué le pasa al agua.'),
    ejemplos=[
        dict(t='Material', enun='¿De qué material es una ventana?',
             sol='<p>Es transparente.</p><p class="sol-ok">De vidrio.</p>'),
        dict(t='Agua', enun='Metes agua en el congelador. ¿Qué pasa?',
             sol='<p>Mucho frío.</p><p class="sol-ok">Se congela: se hace hielo.</p>'),
        dict(t='Reciclar', enun='¿Dónde tiras una caja de cartón?',
             sol='<p>Papel y cartón.</p><p class="sol-ok">En el contenedor azul.</p>'),
    ],
    test=[
        dict(q='La madera viene de…', o=[
            ('los árboles', True, 'Troncos.'),
            ('las rocas', False, 'No.'),
            ('el mar', False, 'No.'),
            ('las ovejas', False, 'Es la lana.')]),
        dict(q='El hielo es agua…', o=[
            ('sólida', True, 'Congelada.'),
            ('líquida', False, 'No.'),
            ('en gas', False, 'No.'),
            ('caliente', False, 'No.')]),
        dict(q='El vidrio va al contenedor…', o=[
            ('verde', True, 'Vidrio.'),
            ('azul', False, 'Papel.'),
            ('amarillo', False, 'Envases.'),
            ('gris', False, 'Resto.')]),
        dict(q='Un material transparente es…', o=[
            ('el vidrio', True, 'Se ve a través.'),
            ('la madera', False, 'No.'),
            ('el metal', False, 'No.'),
            ('la lana', False, 'No.')]),
    ],
    trucos=['Amarillo envases, azul papel, verde vidrio.', 'Frío: sólido. Calor: líquido y gas.'],
    errores=['Tirar el vidrio al contenedor amarillo.', 'Dejar el grifo abierto.', 'Pensar que el vapor no es agua.'],
    videos=[('3QVj99UGk3Q', 'El ciclo del agua: ¿por qué llueve?', 'Smile and Learn - Español')],
    mas='<p>Busca en casa un objeto de cada material y haz una lista.</p>',
)
