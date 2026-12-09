from svgs import *
from ._fig import rejilla, tabla


def figs():
    filas = [('Movimiento', ['se separan', 'se acercan', 'se deslizan']), ('Litosfera', ['se crea', 'se destruye', 'ni se crea ni se destruye']),
             ('Relieve', ['dorsal, rift', 'fosa, cordillera', 'falla transformante']), ('Ejemplo', ['dorsal atlántica', 'Andes, Himalaya', 'falla de San Andrés'])]
    f1 = rejilla(['Divergente', 'Convergente', 'Transformante'], filas, w0=90, cw=130, rh=28, size=11, label='Tipos de bordes de placa')
    rows = [('Wegener (1912)', 'deriva continental: Pangea', C3), ('Pruebas', 'encaje de costas, fósiles, rocas, clima antiguo', AC),
            ('Años 60', 'expansión del fondo oceánico', C2), ('Tectónica de placas', 'litosfera en placas que se mueven', C6),
            ('Murcia', 'choque África-Eurasia: Béticas y terremotos', C4)]
    f2 = tabla(rows, x2=150, size=12.5, label='De la deriva a la tectónica')
    return [('Bordes', f1, 'Cada tipo de borde produce un relieve característico.'),
            ('Historia de la teoría', f2, 'Una idea rechazada que acabó siendo la base de la geología.')]


T = dict(
    n=10, id='tectonica', titulo='La tectónica de placas', bloque='Geología', saberes=['B2'],
    objetivo='Explicar la deriva continental y sus pruebas, la tectónica de placas, los tipos de bordes y sus manifestaciones (volcanes, terremotos, cordilleras), aplicándolo a la Región de Murcia.',
    flash=[
        'Wegener: los continentes estuvieron unidos en Pangea y se han desplazado.',
        'La litosfera está dividida en placas que se mueven unos centímetros al año.',
        'Bordes divergentes (dorsales), convergentes (subducción, cordilleras) y transformantes.',
        'Volcanes y terremotos se concentran en los bordes de placa.',
        'Murcia: choque de África y Eurasia → cordilleras Béticas y sismicidad (Lorca, 2011).',
    ],
    cero=[
        'La superficie de la Tierra está rota en grandes piezas llamadas placas.',
        'Las placas se mueven muy despacio, como crecen las uñas.',
        'Donde chocan o se separan hay volcanes, terremotos y montañas.',
    ],
    fondo=[
        ('La deriva continental', r'''<p>En 1912, Alfred <b>Wegener</b> propuso que los continentes formaron un supercontinente, <b>Pangea</b>, y se separaron. Sus pruebas: el encaje de las costas de África y Sudamérica, fósiles iguales a ambos lados del océano (<i>Mesosaurus</i>, <i>Glossopteris</i>), rocas y cordilleras que continúan y huellas de antiguos glaciares. No supo explicar la causa del movimiento y su idea fue rechazada.</p>'''),
        ('Tectónica de placas', r'''<p>En los años 60, el estudio del fondo marino mostró que en las <b>dorsales</b> se forma nueva corteza y que esta se destruye en las <b>fosas</b> por <b>subducción</b>. Nació la tectónica de placas: la litosfera está dividida en placas que se mueven sobre el manto, arrastradas por la convección y por el peso de la placa que subduce. En los bordes <b>divergentes</b> se separan; en los <b>convergentes</b> chocan (subducción o colisión continental: Himalaya); en los <b>transformantes</b> se deslizan.</p>'''),
        ('La Región de Murcia', r'''<p>Murcia está cerca del límite entre las placas <b>africana</b> y <b>euroasiática</b>, que se acercan unos milímetros al año. Esa compresión levantó las <b>cordilleras Béticas</b> y causa terremotos, como el de <b>Lorca</b> en 2011 (magnitud 5,1). En el Campo de Cartagena hay también restos de volcanismo reciente, como el Cabezo Negro de Tallante.</p>
<div class="box trap"><b>Cuidado</b> Las placas no «flotan» sobre magma líquido: se desplazan sobre un manto sólido que fluye lentamente.</div>'''),
    ],
    reel='bg4-t10-placas', sim=('placas', 'Bordes de placa', 'Elige un tipo de borde y una velocidad: verás qué estructuras forma y cuánto se separan o acercan las placas en el tiempo que elijas.'),
    ejemplos=[
        dict(t='Cálculo', enun='El Atlántico se abre unos 2,5 cm al año. ¿Cuánto se habrá abierto en 1 millón de años?',
             sol='<p>2,5 cm × 1 000 000 = 2 500 000 cm = 25 km.</p><p class="sol-ok">25 km.</p>'),
        dict(t='Borde', enun='¿Qué tipo de borde forma los Andes?',
             sol='<p>Convergente: la placa oceánica de Nazca subduce bajo la sudamericana.</p><p class="sol-ok">Convergente con subducción.</p>'),
        dict(t='Pruebas', enun='¿Por qué se encuentran fósiles de <i>Mesosaurus</i>, un reptil de agua dulce, en Brasil y en Sudáfrica?',
             sol='<p>Porque ambos continentes estaban unidos cuando vivía; no pudo cruzar un océano.</p><p class="sol-ok">Prueba de la deriva.</p>'),
    ],
    test=[
        dict(q='La deriva continental la propuso…', o=[
            ('Wegener', True, 'En 1912.'),
            ('Darwin', False, 'Evolución.'),
            ('Hutton', False, 'Otros principios.'),
            ('Mendel', False, 'Genética.')]),
        dict(q='En una dorsal oceánica las placas…', o=[
            ('se separan', True, 'Borde divergente.'),
            ('chocan', False, 'Convergente.'),
            ('se deslizan', False, 'Transformante.'),
            ('no se mueven', False, 'No.')]),
        dict(q='En la subducción, la placa que se hunde es la…', o=[
            ('más densa (oceánica)', True, 'Se hunde en el manto.'),
            ('continental', False, 'Es menos densa.'),
            ('más joven siempre', False, 'No.'),
            ('más grande', False, 'No.')]),
        dict(q='Las cordilleras Béticas se deben al choque entre…', o=[
            ('África y Eurasia', True, 'Compresión.'),
            ('América y Eurasia', False, 'Se separan.'),
            ('Pacífico y Nazca', False, 'No.'),
            ('India y Eurasia', False, 'Eso es el Himalaya.')]),
    ],
    trucos=['Divergente = diverge (se separa).', 'Volcanes y terremotos dibujan los bordes en el mapa.', 'Denso se hunde: el océano subduce.'],
    errores=['Pensar que las placas flotan en magma.', 'Confundir corteza con placa.', 'Creer que en Murcia no hay riesgo sísmico.'],
    videos=[('xVJSlBpoD4U', 'Tectónica de placas y placas litosféricas', 'Ángel Bardasco'), ('RfNmN8rD4K4', 'Tipos de bordes de placa', 'GeosVideos')],
    mas=r'''<p>Mira en un mapa de terremotos del Instituto Geográfico Nacional dónde se concentran los sismos en la península: ¿coinciden con las Béticas?</p>''',
)
