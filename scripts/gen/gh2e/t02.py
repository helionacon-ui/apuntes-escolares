from svgs import *
from ._fig import rejilla, tabla


def figs():
    f1 = rejilla(['Bizancio', 'Imperio carolingio'],
                 [('Capital', ['Constantinopla', 'Aquisgrán']), ('Gran figura', ['Justiniano (s. VI)', 'Carlomagno (800)']), ('Lengua', ['griego', 'latín']),
                  ('Religión', ['cristianos ortodoxos', 'cristianos católicos']), ('Fin', ['1453 (otomanos)', 'se divide en 843'])],
                 w0=96, cw=150, rh=30, size=12.5, label='Dos imperios cristianos')
    rows = [('Basileus', 'emperador bizantino, con poder político y religioso', AC), ('Corpus iuris civilis', 'recopilación del derecho romano (Justiniano)', C2), ('Santa Sofía', 'gran cúpula, Constantinopla (s. VI)', C3),
            ('Marcas', 'territorios fronterizos carolingios: Marca Hispánica', C4), ('Condes', 'gobernaban los condados en nombre del emperador', C5), ('Cisma de 1054', 'separación de católicos y ortodoxos', C6)]
    f2 = tabla(rows, x2=150, size=12, label='Palabras clave')
    return [('Oriente y Occidente', f1, 'Bizancio conservó la herencia romana y griega durante mil años.'),
            ('Conceptos', f2, 'La Marca Hispánica fue el origen de los condados catalanes.')]


T = dict(
    n=2, id='bizancio-carolingios', titulo='Bizancio y el Imperio carolingio', bloque='Sociedades y territorios: la Edad Media', saberes=['B1'],
    objetivo='Describir el Imperio bizantino y su legado, explicar la formación del Imperio carolingio y su organización, y compararlos.',
    flash=[
        'Bizancio: Imperio romano de Oriente, capital Constantinopla, hasta 1453.',
        'Justiniano (s. VI): recopilación del derecho romano y Santa Sofía.',
        'Carlomagno, coronado emperador por el papa en el año 800.',
        'Organización carolingia: condados, marcas y missi dominici.',
        'Cisma de Oriente (1054): ortodoxos y católicos.',
    ],
    cero=[
        'Mientras Occidente se dividía, en Oriente seguía existiendo un imperio.',
        'Carlomagno quiso resucitar el Imperio romano de Occidente.',
        'Los dos eran cristianos, pero acabaron separándose.',
    ],
    fondo=[
        ('El Imperio bizantino', r'''<p>El Imperio romano de Oriente, llamado <b>bizantino</b>, tuvo como capital <b>Constantinopla</b> (antigua Bizancio, hoy Estambul), una ciudad rica por su comercio entre Europa y Asia. Su emperador más importante, <b>Justiniano</b> (527-565), intentó reconquistar el Mediterráneo occidental (llegó a dominar el sureste de Hispania, con Cartagena, la antigua Carthago Spartaria), mandó recopilar el <b>derecho romano</b> y construir <b>Santa Sofía</b>. El Imperio duró hasta <b>1453</b>, cuando los turcos otomanos tomaron Constantinopla.</p>'''),
        ('El Imperio carolingio', r'''<p>Los <b>francos</b> formaron el reino germánico más poderoso. <b>Carlomagno</b> lo amplió y fue coronado <b>emperador</b> por el papa en Roma en el año <b>800</b>. Dividió el territorio en <b>condados</b>, gobernados por condes, y en las fronteras creó <b>marcas</b>, como la <b>Marca Hispánica</b>, al sur de los Pirineos. Unos inspectores, los <i>missi dominici</i>, vigilaban a los condes. Impulsó la cultura en monasterios y escuelas. Tras su muerte el Imperio se dividió (Tratado de Verdún, 843).</p>'''),
        ('Un legado dividido', r'''<p>Las diferencias entre la Iglesia de Roma y la de Constantinopla crecieron hasta el <b>Cisma de 1054</b>: desde entonces hay cristianos <b>católicos</b> y <b>ortodoxos</b> (en Grecia, Rusia, Serbia…). Bizancio transmitió a Europa el derecho romano y textos griegos clásicos; el arte bizantino destaca por sus <b>mosaicos</b> dorados y sus iconos.</p>
<div class="box trap"><b>Cuidado</b> Cartagena fue bizantina durante unas décadas del siglo VI y comienzos del VII, hasta que la conquistaron los visigodos.</div>'''),
    ],
    reel='gh2-t2-imperios', sim=('imperios', '¿Bizancio o carolingios?', 'Lee cada pista y decide a qué imperio corresponde.'),
    ejemplos=[
        dict(t='Comparar', enun='Compara la capital, la lengua y la duración de los dos imperios.',
             sol='<p>Usa la tabla.</p><p class="sol-ok">Bizancio: Constantinopla, griego, hasta 1453. Carolingio: Aquisgrán, latín, se dividió en 843, menos de un siglo después de su formación.</p>'),
        dict(t='Marca', enun='¿Qué era la Marca Hispánica y por qué es importante en la historia de España?',
             sol='<p>Frontera carolingia.</p><p class="sol-ok">Una zona fronteriza al sur de los Pirineos organizada en condados; de ella surgieron los condados catalanes.</p>'),
        dict(t='Cartagena', enun='¿Por qué a Justiniano le interesaba controlar Cartagena?',
             sol='<p>Puerto y comercio.</p><p class="sol-ok">Era un gran puerto del Mediterráneo occidental, útil para el comercio y para controlar el mar frente a los visigodos.</p>'),
    ],
    test=[
        dict(q='Carlomagno fue coronado emperador en…', o=[
            ('800', True, 'En Roma, por el papa.'),
            ('476', False, 'No.'),
            ('1054', False, 'Cisma.'),
            ('711', False, 'No.')]),
        dict(q='La capital bizantina era…', o=[
            ('Constantinopla', True, 'Hoy Estambul.'),
            ('Roma', False, 'No.'),
            ('Aquisgrán', False, 'Carolingia.'),
            ('Atenas', False, 'No.')]),
        dict(q='Justiniano mandó construir…', o=[
            ('Santa Sofía', True, 'Gran cúpula del siglo VI.'),
            ('Notre-Dame', False, 'Gótica, posterior.'),
            ('la Alhambra', False, 'Nazarí.'),
            ('El Escorial', False, 'Moderna.')]),
        dict(q='El Cisma de 1054 separó a…', o=[
            ('católicos y ortodoxos', True, 'Roma y Constantinopla.'),
            ('cristianos y musulmanes', False, 'No.'),
            ('francos y visigodos', False, 'No.'),
            ('protestantes y católicos', False, 'Eso fue en el siglo XVI.')]),
    ],
    trucos=['Oriente: griego, ortodoxo, 1453.', 'Occidente: Carlomagno, 800, condados.', 'Marca = frontera.'],
    errores=['Confundir Bizancio con el Imperio carolingio.', 'Pensar que todo el Imperio romano cayó en 476.', 'Confundir el Cisma de 1054 con la Reforma.'],
    videos=[('DhtuTaybJwI', 'El Imperio carolingio (2.º ESO)', 'leccionesdehistoria')],
    mas=r'''<p>Busca imágenes de los mosaicos de Rávena (Italia) en los que aparecen Justiniano y Teodora. Describe cómo se representa el poder del emperador.</p>''',
)
