from svgs import *
from ._fig import tabla


def figs():
    rows = [('1 Talco', 'se raya con la uña', AC), ('2 Yeso', 'se raya con la uña', AC), ('3 Calcita', 'la raya una moneda de cobre', C2), ('4 Fluorita', 'la raya una navaja', C2),
            ('5 Apatito', 'la raya una navaja', C3), ('6 Ortosa', 'raya el vidrio', C4), ('7 Cuarzo', 'raya el acero', C4), ('8 Topacio', '', C5), ('9 Corindón', '', C5), ('10 Diamante', 'raya a todos', C6)]
    f1 = tabla(rows, x2=120, size=12, label='Escala de dureza de Mohs')
    rows2 = [('Magmáticas', 'se forman al enfriarse el magma: granito, basalto', C4), ('Sedimentarias', 'sedimentos que se compactan: caliza, arenisca, yeso', C2),
             ('Metamórficas', 'rocas transformadas por presión y calor: mármol, pizarra', C5), ('En la Región', 'galena y blenda (sierra minera), sal (San Pedro del Pinatar)', AC)]
    f2 = tabla(rows2, x2=125, size=12, label='Tipos de rocas')
    return [('Dureza', f1, 'Un mineral raya a los que tienen menor dureza.'),
            ('Rocas', f2, 'Las rocas están formadas por minerales; cambian de un tipo a otro en el ciclo de las rocas.')]


T = dict(
    n=3, id='minerales-rocas', titulo='La geosfera: minerales y rocas', bloque='Geología', saberes=['B2', 'F2'],
    objetivo='Describir las capas de la Tierra, distinguir minerales y rocas, identificar minerales por sus propiedades (dureza, brillo, color, raya, exfoliación), clasificar las rocas según su origen y valorar sus usos y su explotación sostenible.',
    flash=[
        'Geosfera: corteza, manto y núcleo.',
        'Mineral: sólido natural, inorgánico, con composición y estructura cristalina fijas.',
        'Roca: agregado de uno o varios minerales.',
        'Propiedades: dureza (Mohs), brillo, color, raya, exfoliación, densidad.',
        'Rocas magmáticas, sedimentarias y metamórficas.',
    ],
    cero=[
        'Las piedras del patio cuentan la historia de la Tierra.',
        'Los minerales están en el móvil, la sal y el yeso de las paredes.',
        'La Región tiene una larga historia minera.',
    ],
    fondo=[
        ('La geosfera', r'''<p>Es la parte sólida de la Tierra. Se divide en <b>corteza</b> (fina: continental y oceánica), <b>manto</b> (rocas a alta temperatura, que fluyen muy despacio) y <b>núcleo</b> (hierro y níquel). Los materiales de la corteza son los <b>minerales</b> y las <b>rocas</b>.</p>'''),
        ('Los minerales', r'''<p>Un <b>mineral</b> es una sustancia sólida, natural, inorgánica, con una composición química definida y sus átomos ordenados en un <b>cristal</b>. Se identifican por: <b>dureza</b> (resistencia a ser rayado, escala de Mohs del 1 al 10), <b>brillo</b> (metálico o no metálico), <b>color</b>, <b>raya</b> (color del polvo), <b>exfoliación</b> (se rompe en láminas o caras planas) y <b>densidad</b>. Ejemplos: cuarzo, calcita, yeso, halita (sal común), galena (mena del plomo), pirita.</p>'''),
        ('Las rocas', r'''<p>Según su origen: <b>magmáticas</b> (al enfriarse el magma: granito en el interior, basalto en la superficie; en Cartagena hay volcanes antiguos como el Cabezo Negro de Tallante), <b>sedimentarias</b> (sedimentos que se compactan: caliza, arenisca, arcilla, conglomerado) y <b>metamórficas</b> (rocas transformadas por presión y temperatura: mármol, pizarra). Usos: construcción, cemento, vidrio, metales, sal. La sierra minera de Cartagena-La Unión se explotó durante siglos (plomo, zinc, plata) y aún quedan residuos que hay que restaurar.</p>
<div class="box trap"><b>Cuidado</b> No toques ni pruebes minerales desconocidos y nunca entres en minas o balsas abandonadas: son peligrosas.</div>'''),
    ],
    reel='bg1e-t3-minerales', sim=('mohs', '¿Quién raya a quién?', 'Elige dos minerales: el simulador te dice cuál raya al otro según la escala de Mohs y con qué objeto cotidiano puedes probarlo.'),
    ejemplos=[
        dict(t='Dureza', enun='Un mineral raya el vidrio pero no lo raya el cuarzo… ¿qué dureza puede tener?',
             sol='<p>El vidrio tiene unos 5,5; el cuarzo, 7.</p><p class="sol-ok">Entre 5,5 y 7: podría ser ortosa (6).</p>'),
        dict(t='Mineral o roca', enun='¿Es el granito un mineral?',
             sol='<p>Mira si tiene un solo componente.</p><p class="sol-ok">No: es una roca formada por cuarzo, feldespato y mica.</p>'),
        dict(t='Origen', enun='Una roca tiene fósiles de conchas. ¿De qué tipo será?',
             sol='<p>Los fósiles quedan en los sedimentos.</p><p class="sol-ok">Sedimentaria (por ejemplo, caliza).</p>'),
    ],
    test=[
        dict(q='El mineral más duro de la escala de Mohs es…', o=[
            ('el diamante', True, 'Dureza 10.'),
            ('el cuarzo', False, 'Dureza 7.'),
            ('el talco', False, 'Es el más blando.'),
            ('la calcita', False, 'Dureza 3.')]),
        dict(q='La sal común es el mineral…', o=[
            ('halita', True, 'Cloruro de sodio.'),
            ('galena', False, 'Plomo.'),
            ('pirita', False, 'Hierro.'),
            ('cuarzo', False, 'Sílice.')]),
        dict(q='El mármol es una roca…', o=[
            ('metamórfica', True, 'Caliza transformada.'),
            ('magmática', False, 'No.'),
            ('sedimentaria', False, 'Procede de una, pero ya no lo es.'),
            ('volcánica', False, 'No.')]),
        dict(q='La raya de un mineral es…', o=[
            ('el color de su polvo', True, 'Se ve frotando en porcelana.'),
            ('su dureza', False, 'No.'),
            ('su forma', False, 'No.'),
            ('una grieta', False, 'No.')]),
    ],
    trucos=['Mohs: Talco, Yeso, Calcita, Fluorita, Apatito, Ortosa, Cuarzo, Topacio, Corindón, Diamante.', 'Mineral = una sustancia; roca = mezcla.', 'Fósiles → sedimentaria.'],
    errores=['Llamar mineral al granito.', 'Confundir dureza con dificultad para romperse.', 'Pensar que el color siempre identifica un mineral.'],
    videos=[],
    mas=r'''<p>Reúne cinco piedras de tu entorno (sin sacarlas de espacios protegidos). Prueba su dureza con la uña, una moneda y un clavo, y clasifícalas como puedas.</p>''',
)
