from svgs import *
from ._fig import tabla


def figs():
    b = line(10, 80, 470, 80, FG, 1)
    b += '<path d="M10 80 L200 80 L230 60 L250 60 L280 80 L470 80" fill="none" stroke="' + C3 + '" stroke-width="3"/>'
    b += txt(240, 50, 'dorsal', C3, 12, 'middle', True)
    b += line(170, 100, 120, 100, AC, 2) + txt(145, 118, '←', AC, 14, 'middle', True) + line(310, 100, 360, 100, AC, 2) + txt(335, 118, '→', AC, 14, 'middle', True)
    b += txt(240, 140, 'Nueva corteza en la dorsal; se aleja a ambos lados', FG, 11, 'middle')
    f1 = svg(480, 160, b, 'Borde divergente: dorsal oceánica')
    rows = [('Divergente', 'se separan: dorsales, rift africano', C6), ('Convergente', 'chocan: subducción, cordilleras', C5), ('Transformante', 'se deslizan: falla de San Andrés', C3),
            ('Punto caliente', 'pluma del manto: Hawái, Canarias', C4)]
    f2 = tabla(rows, x2=130, size=13, label='Tipos de bordes de placa')
    return [('Expansión del fondo oceánico', f1, 'Las rocas más jóvenes están junto a la dorsal.'),
            ('Bordes', f2, 'La mayoría de terremotos y volcanes se concentran en los bordes.')]


T = dict(
    n=6, id='tectonica', titulo='La tectónica de placas', bloque='Dinámica y composición terrestres', saberes=['D2'],
    objetivo='Explicar la teoría de la tectónica de placas, sus pruebas, los tipos de bordes y su relación con el relieve, los volcanes y los terremotos.',
    flash=[
        'Wegener (1912): deriva continental, Pangea.',
        'Pruebas: encaje de continentes, fósiles, rocas, paleoclimas, paleomagnetismo.',
        'La litosfera está dividida en placas que se mueven unos cm al año.',
        'Bordes divergentes, convergentes y transformantes.',
        'Motor: convección del manto y tirón de la placa que subduce.',
    ],
    cero=[
        'Los continentes se mueven, aunque muy despacio: como crecen las uñas.',
        'Los volcanes y terremotos se concentran donde las placas se tocan.',
        'La península ibérica está cerca del límite entre las placas euroasiática y africana.',
    ],
    fondo=[
        ('De la deriva continental a la tectónica', r'''<p>Alfred <b>Wegener</b> propuso en 1912 que los continentes estuvieron unidos en <b>Pangea</b>. Sus pruebas: el encaje de las costas, fósiles iguales en continentes separados (<i>Mesosaurus</i>, <i>Glossopteris</i>), rocas y cordilleras que continúan al otro lado del océano y huellas de glaciaciones en zonas hoy tropicales. No supo explicar el motor y fue rechazado. En los años sesenta, el estudio de los fondos oceánicos (dorsales, bandas magnéticas simétricas, edad de las rocas) dio lugar a la <b>tectónica de placas</b>.</p>'''),
        ('Bordes de placa', r'''<p><b>Divergentes</b> (constructivos): las placas se separan; asciende magma y se crea litosfera oceánica (dorsal mesoatlántica, rift de África oriental). <b>Convergentes</b> (destructivos): una placa oceánica <b>subduce</b> bajo otra, formando fosas, arcos de islas y cordilleras volcánicas (Andes, Japón); si chocan dos continentales se forman grandes cordilleras (Himalaya). <b>Transformantes</b> (pasivos): las placas se deslizan lateralmente (San Andrés).</p>'''),
        ('El motor', r'''<p>El calor interno genera <b>corrientes de convección</b> en el manto. Además, la placa que subduce, fría y densa, «tira» del resto (tirón de la placa) y la dorsal, elevada, la empuja. Los <b>puntos calientes</b> son plumas de material caliente que ascienden en mitad de una placa (Hawái).</p>'''),
        ('El sureste ibérico', r'''<p>La placa africana se acerca a la euroasiática unos 5 mm al año. Esta convergencia levantó las Cordilleras Béticas y explica la sismicidad de la Región de Murcia (fallas de Alhama, Carrascoy) y el volcanismo reciente del Campo de Cartagena.</p>
<div class="box trap"><b>Cuidado</b> Las placas son de litosfera, no de corteza: incluyen parte del manto.</div>'''),
    ],
    reel='bg1-t6-tectonica', sim=('placas', 'Bordes de placa', 'Elige un tipo de borde y una velocidad: verás qué estructuras forma y cuánto se separan o acercan las placas en el tiempo que elijas.'),
    ejemplos=[
        dict(t='Expansión', enun='El Atlántico norte se abre unos 2,5 cm al año. ¿Cuánto se ha abierto en 100 millones de años?',
             sol=r'''<p>\(2{,}5 \text{ cm} \cdot 10^8 = 2{,}5 \cdot 10^8 \text{ cm} = 2500\) km.</p><p class="sol-ok">Unos 2500 km.</p>'''),
        dict(t='Clasificar', enun='¿Qué tipo de borde forma los Andes? ¿Y el Himalaya?',
             sol=r'''<p class="sol-ok">Andes: convergente con subducción oceánica bajo continental. Himalaya: convergente continente-continente (colisión).</p>'''),
        dict(t='Pruebas', enun='¿Qué prueba aportan las bandas magnéticas simétricas a ambos lados de una dorsal?',
             sol=r'''<p class="sol-ok">Que el fondo oceánico se forma en la dorsal y se expande a ambos lados, registrando las inversiones del campo magnético.</p>'''),
    ],
    test=[
        dict(q='La deriva continental la propuso…', o=[('Wegener', True, '1912.'), ('Darwin', False, 'No.'), ('Hutton', False, 'No.'), ('Lyell', False, 'No.')]),
        dict(q='En una dorsal oceánica el borde es…', o=[('divergente', True, 'Se crea litosfera.'), ('convergente', False, 'No.'), ('transformante', False, 'No.'), ('pasivo', False, 'No.')]),
        dict(q='La subducción ocurre en bordes…', o=[('convergentes', True, 'Una placa se hunde.'), ('divergentes', False, 'No.'), ('transformantes', False, 'No.'), ('de punto caliente', False, 'No.')]),
        dict(q='Las Béticas se formaron por la convergencia de las placas…', o=[('africana y euroasiática', True, 'Orogenia alpina.'), ('americana y euroasiática', False, 'No.'), ('pacífica y africana', False, 'No.'), ('índica y euroasiática', False, 'Himalaya.')]),
    ],
    trucos=['Dorsal = se crea; fosa = se destruye; transformante = ni una cosa ni otra.', 'Distancia = velocidad × tiempo (cuidado con las unidades).', 'Relaciona con la Región: Béticas y terremotos.'],
    errores=['Decir que las placas son de corteza.', 'Olvidar los bordes transformantes.', 'Pensar que Wegener explicó el motor.'],
    videos=[('xVJSlBpoD4U','Tectónica de placas y placas litosféricas','Ángel Bardasco'), ('RfNmN8rD4K4','Tipos de bordes de placa','GeosVideos')],
    mas=r'''<p>Consulta el mapa de terremotos recientes del Instituto Geográfico Nacional y observa dónde se concentran en la península.</p>''',
)
