from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Paleolítico', ['cazar y', 'recolectar'], AC), ('Neolítico', ['agricultura', 'y ganadería'], C3), ('Metales', ['cobre, bronce', 'y hierro'], C4), ('Edad Antigua', ['escritura,', 'Roma'], C6)], label='Las primeras etapas de la historia', bw=112, gap=20, h=78, size=13.5)
    rows = [('Sima de las Palomas', 'neandertales · Torre Pacheco', AC), ('La Bastida', 'poblado argárico · Totana', C3), ('La Encarnación', 'santuario íbero · Caravaca', C4), ('Teatro Romano', 'Carthago Nova · Cartagena', C6)]
    f2 = tabla(rows, x2=180, size=14, label='Patrimonio de la Región')
    return [('De la Prehistoria a Roma', f1, 'La Prehistoria termina cuando se inventa la escritura.'),
            ('Huellas del pasado', f2, 'Muchos de estos lugares se pueden visitar.')]


T = dict(
    n=12, id='historia', titulo='La Prehistoria y la Edad Antigua', bloque='Sociedades y territorios', saberes=['C2'],
    objetivo='Ordenar hechos en el tiempo, conocer cómo vivían las personas en la Prehistoria y en la Edad Antigua, y valorar los restos de esas épocas en la Región de Murcia, como Carthago Nova.',
    flash=[
        'La historia se divide en edades.',
        'Prehistoria: Paleolítico, Neolítico y Metales.',
        'La escritura marca el fin de la Prehistoria.',
        'Íberos, cartagineses y romanos en la Región.',
        'Cartagena: Qart Hadasht → Carthago Nova.',
    ],
    cero=[
        'El Teatro Romano de Cartagena tiene unos 2000 años.',
        'En el Neolítico las personas empezaron a cultivar.',
        'Un yacimiento es un lugar donde se encuentran restos antiguos.',
    ],
    fondo=[
        ('El tiempo histórico', r'''<p>Para estudiar el pasado usamos <b>líneas del tiempo</b>. Un <b>siglo</b> son 100 años. Los años antes del nacimiento de Cristo se escriben <b>a. C.</b> La historia se divide en <b>edades</b>: Prehistoria, Edad Antigua, Media, Moderna y Contemporánea.</p>'''),
        ('La Prehistoria', r'''<p>En el <b>Paleolítico</b> las personas eran <b>nómadas</b>: cazaban, pescaban y recolectaban, y vivían en cuevas. En el <b>Neolítico</b> aprendieron la <b>agricultura</b> y la <b>ganadería</b> y se hicieron <b>sedentarias</b>. En la <b>Edad de los Metales</b> trabajaron el cobre, el bronce y el hierro. En la Región hay restos muy importantes, como La Bastida (Totana).</p>'''),
        ('La Edad Antigua', r'''<p>Empieza con la <b>escritura</b>. En la península vivían los <b>íberos</b>. Los <b>cartagineses</b> fundaron <b>Qart Hadasht</b> (Cartagena) y después los <b>romanos</b> la conquistaron y la llamaron <b>Carthago Nova</b>. Los romanos trajeron el latín, las calzadas, los acueductos y los teatros.</p>
<div class="box tip"><b>Visita</b> El Museo del Teatro Romano de Cartagena o el Museo Arqueológico de Murcia.</div>'''),
    ],
    reel='c3p-t12-historia', sim=('linea', 'Ordena la historia', 'Pulsa los hechos del más antiguo al más reciente.'),
    ejemplos=[
        dict(t='Etapa', enun='Un grupo de personas vive en una cueva y caza ciervos. ¿Qué etapa es?',
             sol='<p>Nómadas que cazan.</p><p class="sol-ok">El Paleolítico.</p>'),
        dict(t='Cambio', enun='¿Qué cambió al llegar la agricultura?',
             sol='<p>Ya no se mueven.</p><p class="sol-ok">Las personas se quedaron a vivir en poblados junto a sus campos: se hicieron sedentarias.</p>'),
        dict(t='Romanos', enun='Nombra dos cosas que nos dejaron los romanos.',
             sol='<p>Lengua y construcciones.</p><p class="sol-ok">El latín (origen del castellano) y el Teatro Romano de Cartagena.</p>'),
    ],
    test=[
        dict(q='La Prehistoria termina con…', o=[
            ('la invención de la escritura', True, 'Empieza la Edad Antigua.'),
            ('la llegada de los romanos', False, 'No exactamente.'),
            ('el descubrimiento del fuego', False, 'Fue en el Paleolítico.'),
            ('la agricultura', False, 'Fue en el Neolítico.')]),
        dict(q='En el Neolítico las personas…', o=[
            ('cultivaban y criaban animales', True, 'Agricultura y ganadería.'),
            ('solo cazaban', False, 'Eso es Paleolítico.'),
            ('usaban hierro', False, 'Edad de los Metales.'),
            ('escribían libros', False, 'No.')]),
        dict(q='Los romanos llamaron a Cartagena…', o=[
            ('Carthago Nova', True, 'Cartago Nueva.'),
            ('Mursiya', False, 'Es Murcia en época musulmana.'),
            ('Qart Hadasht', False, 'Ese nombre lo pusieron los cartagineses.'),
            ('Ilici', False, 'Es Elche.')]),
        dict(q='Un siglo son…', o=[
            ('100 años', True, 'Una centuria.'),
            ('10 años', False, 'Es una década.'),
            ('1000 años', False, 'Es un milenio.'),
            ('50 años', False, 'No.')]),
    ],
    trucos=['Paleo = viejo (piedra antigua). Neo = nuevo.', 'Antes de Cristo, los números van hacia atrás.'],
    errores=['Pensar que los dinosaurios convivieron con las personas.', 'Confundir siglo y década.', 'Llevarse piedras de un yacimiento.'],
    videos=[('XQrZ7giSLxI', 'La Prehistoria: 5 cosas que deberías saber', 'Smile and Learn - Español')],
    mas=r'''<p>Visita con tu familia un museo o yacimiento de la Región y dibuja un objeto antiguo explicando para qué servía.</p>''',
)
