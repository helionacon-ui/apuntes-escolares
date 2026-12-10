from svgs import *
from ._fig import tabla


def figs():
    rows = [('Asia', 'el mayor; Everest (8 849 m)', AC), ('América', 'de polo a polo; Andes', C2), ('África', 'mesetas; Sáhara, Nilo', C3), ('Antártida', 'cubierta de hielo', MU), ('Europa', 'pequeña y muy recortada', C4), ('Oceanía', 'Australia e islas', C5),
            ('Océanos', 'Pacífico, Atlántico, Índico, Glacial Ártico y Antártico', C6)]
    f1 = tabla(rows, x2=110, size=12.5, label='Continentes y océanos')
    rows2 = [('Montaña', 'gran elevación: cordilleras, sierras', AC), ('Llanura', 'terreno llano a poca altitud', C2), ('Meseta', 'llano y elevado', C3), ('Depresión', 'hundida respecto al entorno', C4),
             ('Costa', 'cabo, golfo, playa, acantilado, isla, península', C5), ('Agentes', 'agua, viento, hielo, seres vivos', C6)]
    f2 = tabla(rows2, x2=110, size=12.5, label='Formas del relieve')
    return [('El planeta', f1, 'El 71 % de la superficie terrestre está cubierta por agua.'),
            ('Relieve', f2, 'Las fuerzas internas levantan el relieve; las externas lo desgastan.')]


T = dict(
    n=2, id='relieve', titulo='El relieve de la Tierra', bloque='Medio físico', saberes=['A3'],
    objetivo='Describir la estructura de la Tierra y la formación del relieve, localizar continentes, océanos y grandes cordilleras e identificar las formas del relieve continental y costero y los agentes que lo modelan.',
    flash=[
        'Capas: corteza, manto, núcleo.',
        'Placas tectónicas: su choque forma cordilleras y produce terremotos y volcanes.',
        'Seis continentes y cinco océanos.',
        'Relieve continental: montaña, llanura, meseta, depresión.',
        'Agentes externos: agua, viento, hielo y seres vivos.',
    ],
    cero=[
        'El relieve son las formas de la superficie terrestre.',
        'Las montañas se forman muy despacio, en millones de años.',
        'El agua es el gran escultor del paisaje.',
    ],
    fondo=[
        ('Fuerzas internas', r'''<p>La corteza está dividida en <b>placas tectónicas</b> que se mueven sobre el manto unos centímetros al año. Donde chocan se forman <b>cordilleras</b> (Himalaya, Andes, Alpes, Béticas) y se producen <b>terremotos</b> y <b>volcanes</b>. La Región de Murcia está cerca del límite entre las placas africana y euroasiática; por eso hay terremotos, como el de Lorca de 2011.</p>'''),
        ('Continentes y océanos', r'''<p>Las tierras emergidas forman seis <b>continentes</b>: Asia, América, África, Antártida, Europa y Oceanía. Los <b>océanos</b> son el Pacífico (el mayor), el Atlántico, el Índico, el Glacial Ártico y el Glacial Antártico. Grandes cordilleras: Himalaya, Andes, Rocosas, Alpes, Atlas.</p>'''),
        ('Formas del relieve', r'''<p><b>Continental</b>: montañas, llanuras, mesetas, depresiones y valles. <b>Costero</b>: cabos (cabo de Palos), golfos, bahías, playas, acantilados, islas, penínsulas, albuferas o lagunas (Mar Menor). <b>Submarino</b>: plataforma continental, talud, llanura abisal y dorsales. Los <b>agentes externos</b> erosionan, transportan y sedimentan: ríos y ramblas, olas, viento, hielo y seres vivos.</p>
<div class="box trap"><b>Cuidado</b> Meseta y llanura son llanas; lo que cambia es la altitud: la meseta está elevada.</div>'''),
    ],
    reel='gh1e-t2-relieve', sim=('relievequiz', '¿Qué forma de relieve es?', 'Lee la descripción y elige la forma de relieve o el lugar del mundo.'),
    ejemplos=[
        dict(t='Localizar', enun='¿En qué continente están el Everest, los Andes y el Atlas?',
             sol='<p>Grandes cordilleras.</p><p class="sol-ok">Asia (Himalaya), América del Sur, África (norte).</p>'),
        dict(t='Costa', enun='¿Qué forma costera es el cabo de Palos? ¿Y el Mar Menor?',
             sol='<p>Tierra que entra en el mar / agua separada del mar.</p><p class="sol-ok">Un cabo; una laguna costera (albufera) separada del Mediterráneo por La Manga.</p>'),
        dict(t='Agentes', enun='¿Qué agente ha formado las ramblas de la Región?',
             sol='<p>Erosión por agua.</p><p class="sol-ok">El agua de lluvias torrenciales, que excava cauces que pasan casi todo el año secos.</p>'),
    ],
    test=[
        dict(q='El océano más grande es el…', o=[
            ('Pacífico', True, 'Ocupa un tercio del planeta.'),
            ('Atlántico', False, 'Segundo.'),
            ('Índico', False, 'Tercero.'),
            ('Ártico', False, 'El menor.')]),
        dict(q='Las cordilleras se forman sobre todo por…', o=[
            ('el choque de placas', True, 'Fuerzas internas.'),
            ('la erosión del viento', False, 'Desgasta.'),
            ('las mareas', False, 'No.'),
            ('la lluvia', False, 'Desgasta.')]),
        dict(q='Una meseta es…', o=[
            ('una llanura elevada', True, 'Llana y alta.'),
            ('una montaña aislada', False, 'No.'),
            ('una zona hundida', False, 'Eso es una depresión.'),
            ('un golfo', False, 'Es costero.')]),
        dict(q='¿Cuál es un agente externo del relieve?', o=[
            ('el viento', True, 'Erosiona y transporta.'),
            ('un volcán', False, 'Interno.'),
            ('un terremoto', False, 'Interno.'),
            ('el choque de placas', False, 'Interno.')]),
    ],
    trucos=['Placas chocan → montañas, terremotos, volcanes.', 'Meseta = llanura alta.', 'Cabo entra en el mar; golfo, el mar entra en la tierra.'],
    errores=['Confundir cabo y golfo.', 'Llamar continente a Europa y Asia como si estuvieran separadas por mar.', 'Olvidar la Antártida.'],
    videos=[('vhAHhCmX3I4', 'El relieve terrestre (1.º ESO)', 'leccionesdehistoria')],
    mas=r'''<p>Dibuja un perfil topográfico desde la costa de Mazarrón hasta Sierra Espuña con un visor de mapas: anota la altitud cada 5 km y une los puntos.</p>''',
)
