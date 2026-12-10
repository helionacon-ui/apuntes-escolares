from svgs import *
from ._fig import tabla


def figs():
    rows = [('Romance', '8 sílabas, asonante en pares', AC), ('Cuento popular', '«Érase una vez…»', C2), ('Leyenda', 'lugar real + maravilla', C3),
            ('Refrán', 'Más vale tarde que nunca', C4), ('Canción popular', 'nanas, villancicos', C5), ('Trovo', 'quintillas improvisadas', C6)]
    f1 = tabla(rows, x2=130, size=12, label='Formas de la tradición oral')
    rows2 = [('Cartagena y La Unión', 'trovo; Cante de las Minas (1961)', AC), ('Caravaca', 'leyenda de la Vera Cruz', C2),
             ('Huerta de Murcia', 'panocho y bandos', C3), ('Toda la Región', 'auroros', C5)]
    f2 = tabla(rows2, x2=165, size=13, label='La tradición oral en la Región')
    return [('Literatura que se transmite de boca en boca', f1, 'Al pasar de unos a otros, los textos cambian: hay muchas versiones.'),
            ('Cerca de casa', f2, 'La Región tiene una tradición oral muy viva.')]


T = dict(
    n=12, id='tradicion-oral', titulo='La literatura de tradición oral', bloque='Educación literaria', saberes=['C5', 'A2', 'C1'],
    objetivo='Reconocer los rasgos de la literatura de tradición oral (romances, cuentos populares, leyendas, refranes y canciones), y valorar las manifestaciones de la Región de Murcia como el trovo, las leyendas y el habla de la huerta.',
    flash=[
        'Literatura oral: anónima, colectiva, con variantes.',
        'Romance: octosílabos, rima asonante en los pares.',
        'Cuento popular: fórmulas de inicio y fin, repeticiones.',
        'Refranes: sabiduría popular en pocas palabras.',
        'Trovo: improvisación en quintillas (Cartagena, La Unión).',
    ],
    cero=[
        'Antes de los libros, las historias se contaban de viva voz.',
        'Tus abuelos saben cuentos y refranes que no están escritos.',
        'Cada vez que se cuenta, la historia cambia un poco.',
    ],
    fondo=[
        ('Rasgos', r'''<p>La literatura de <b>tradición oral</b> es <b>anónima</b> (no sabemos quién la creó), se <b>transmite de boca en boca</b> y por eso tiene muchas <b>variantes</b>. Usa recursos que ayudan a memorizar: repeticiones, fórmulas fijas, rima, ritmo. Muchas obras se recogieron por escrito más tarde.</p>'''),
        ('El romancero', r'''<p>Los <b>romances</b> son poemas narrativos de versos <b>octosílabos</b> con rima <b>asonante en los pares</b> y los impares libres. Se cantaban desde el siglo XV y cuentan historias de frontera, caballeros o amores. Empiezan muchas veces <i>in medias res</i> y terminan de forma abierta.</p>
<div class="box"><b>Romance del conde Arnaldos (anónimo)</b> ¡Quién hubiera tal ventura / sobre las aguas del mar / como hubo el conde Arnaldos / la mañana de San Juan!</div>'''),
        ('Tradición oral en la Región', r'''<p>En la zona de <b>Cartagena y La Unión</b> vive el <b>trovo</b>: dos o más troveros improvisan quintillas octosílabas en un duelo de ingenio, acompañados de guitarra. La Unión celebra desde 1961 el <b>Festival Internacional del Cante de las Minas</b>, dedicado a los cantes flamencos nacidos en las minas. En <b>Caravaca</b> se conserva la leyenda de la aparición de la Vera Cruz en el siglo XIII. En la huerta de Murcia, el <b>panocho</b> se usa en bandos y poemas festivos, y los <b>auroros</b> mantienen cantos religiosos aprendidos de oído.</p>
<div class="box trap"><b>Cuidado</b> Que un texto sea popular no significa que sea sencillo: el romancero tiene poemas de gran calidad.</div>'''),
    ],
    reel='l1e-t12-tradicion', sim=('refranes', 'Refranero', 'Completa el refrán y descubre qué enseña.'),
    ejemplos=[
        dict(t='Métrica', enun='Mide y señala la rima: «¡Quién hubiera tal ventura / sobre las aguas del mar / como hubo el conde Arnaldos / la mañana de San Juan!»',
             sol='<p>Octosílabos (mar y Juan son agudas: 7+1).</p><p class="sol-ok">Ocho sílabas cada verso; riman en asonante (a) los pares: mar / Juan.</p>'),
        dict(t='Cuento popular', enun='Escribe dos fórmulas de inicio y dos de cierre de cuentos populares.',
             sol='<p>Frases fijas.</p><p class="sol-ok">Inicio: «Érase una vez…», «Hace mucho, mucho tiempo…». Cierre: «Y colorín colorado, este cuento se ha acabado», «Y vivieron felices…».</p>'),
        dict(t='Refrán', enun='Explica: «Al que madruga, Dios le ayuda».',
             sol='<p>Sentido figurado.</p><p class="sol-ok">Quien se esfuerza y empieza pronto sus tareas suele tener éxito.</p>'),
    ],
    test=[
        dict(q='La literatura oral es…', o=[
            ('anónima y con muchas variantes', True, 'Pasa de boca en boca.'),
            ('obra de un autor conocido', False, 'Suele ser anónima.'),
            ('siempre en prosa', False, 'También en verso.'),
            ('reciente', False, 'Es muy antigua.')]),
        dict(q='El romance tiene versos…', o=[
            ('octosílabos con rima asonante en los pares', True, 'Forma típica.'),
            ('endecasílabos en cuartetos', False, 'No.'),
            ('libres', False, 'No.'),
            ('alejandrinos', False, 'No.')]),
        dict(q='El trovo es…', o=[
            ('poesía improvisada en quintillas', True, 'Duelo entre troveros.'),
            ('un baile de la huerta', False, 'No.'),
            ('un tipo de novela', False, 'No.'),
            ('un dulce típico', False, 'No.')]),
        dict(q='¿Dónde se celebra el Festival del Cante de las Minas?', o=[
            ('La Unión', True, 'Desde 1961.'),
            ('Lorca', False, 'No.'),
            ('Yecla', False, 'No.'),
            ('Águilas', False, 'No.')]),
    ],
    trucos=['Oral = anónimo + variantes.', 'Romance = octosílabos, asonante en pares.', 'Pregunta en casa: cada familia guarda refranes y cuentos.'],
    errores=['Creer que lo popular es de poca calidad.', 'Pensar que una leyenda es historia probada.', 'Medir el romance sin la ley del acento final.'],
    videos=[('kaZsU-gf5xc', '¿Qué es la tradición oral?', 'El Colegio de San Luis')],
    mas=r'''<p>Recoge de tus familiares un cuento, una canción o cinco refranes que se digan en casa. Escríbelos tal como te los cuenten, sin corregir el habla, y compáralos con los de tus compañeros.</p>''',
)
