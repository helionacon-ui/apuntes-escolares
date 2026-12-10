from svgs import *
from ._fig import tabla


def figs():
    w, b = 440, ''
    b += f'<path d="M150 220 L150 90 Q150 40 220 30 Q290 40 290 90 L290 220" fill="{C2}" opacity=".15" stroke="{FG}" stroke-width="2"/>'
    b += f'<rect x="80" y="80" width="18" height="140" fill="{MU}" opacity=".5"/><rect x="342" y="80" width="18" height="140" fill="{MU}" opacity=".5"/>'
    b += f'<path d="M98 100 Q120 80 150 95" fill="none" stroke="{C4}" stroke-width="4"/><path d="M342 100 Q320 80 290 95" fill="none" stroke="{C4}" stroke-width="4"/>'
    b += f'<polygon points="89,80 84,60 94,60" fill="{MU}"/><polygon points="351,80 346,60 356,60" fill="{MU}"/>'
    b += f'<rect x="185" y="110" width="70" height="80" fill="{C5}" opacity=".35" stroke="{C5}"/>'
    b += txt(220, 155, 'vidriera', FG, 11) + txt(120, 70, 'arbotante', C4, 11) + txt(60, 140, 'contrafuerte', MU, 11) + txt(60, 54, 'pináculo', MU, 11) + txt(220, 22, 'bóveda de crucería', FG, 11)
    f1 = svg(w, 235, b, 'Corte de una catedral gótica')
    rows = [('Catedrales', 'León, Burgos, Toledo; Notre-Dame y Chartres', AC), ('Catedral de Murcia', 'gótica en su interior, iniciada en 1394', C2), ('Capilla de los Vélez', 'gótico flamígero (finales s. XV - inicios s. XVI)', C3),
            ('Escultura', 'más naturalista: sonrisas, movimiento', C4), ('Pintura', 'retablos sobre tabla; primitivos flamencos', C5), ('Arte mudéjar', 'técnicas islámicas en edificios cristianos', C6)]
    f2 = tabla(rows, x2=155, size=12, label='El gótico en Europa, España y Murcia')
    return [('Más alto y más luz', f1, 'Los arbotantes llevan el empuje de las bóvedas hacia los contrafuertes exteriores.'),
            ('Obras clave', f2, 'La catedral de Murcia muestra varios estilos: gótico dentro, barroco en la fachada.')]


T = dict(
    n=11, id='gotico', titulo='El arte gótico', bloque='Sociedades y territorios: la Edad Media', saberes=['B7', 'B5'],
    objetivo='Reconocer las características del arte gótico y compararlo con el románico, relacionarlo con el auge de las ciudades y analizar ejemplos en España y en la Región de Murcia, incluido el arte mudéjar.',
    flash=[
        'Siglos XII-XV; arte de las ciudades y de la burguesía.',
        'Arco apuntado, bóveda de crucería, arbotantes y pináculos.',
        'Muros finos y grandes vidrieras: luz como símbolo divino.',
        'Catedrales de León, Burgos y Toledo; catedral de Murcia (1394).',
        'Mudéjar: técnicas islámicas (ladrillo, yeso, madera) en edificios cristianos.',
    ],
    cero=[
        'Las catedrales góticas querían acercarse al cielo.',
        'Las vidrieras llenaban el templo de colores.',
        'Las ciudades competían por tener la catedral más alta.',
    ],
    fondo=[
        ('Arquitectura gótica', r'''<p>El gótico nace en Francia a mediados del siglo XII. La <b>bóveda de crucería</b>, formada por nervios que se cruzan, concentra el peso en unos pocos puntos; los <b>arbotantes</b> lo llevan hacia los <b>contrafuertes</b> exteriores, rematados por <b>pináculos</b>. Así los muros pueden ser finos y abrir enormes <b>vidrieras</b> y <b>rosetones</b>. Con el <b>arco apuntado</b> los edificios ganan altura. Es un arte urbano: las <b>catedrales</b>, los ayuntamientos y las lonjas mostraban el orgullo de las ciudades.</p>'''),
        ('Escultura y pintura', r'''<p>La escultura se vuelve más <b>naturalista</b> y humana: las figuras sonríen, se mueven y expresan sentimientos. La pintura pasa de los muros a los <b>retablos</b> sobre tabla; en el siglo XV los pintores flamencos, como <b>Van Eyck</b>, perfeccionan la pintura al óleo con gran detalle.</p>'''),
        ('Gótico y mudéjar en Murcia', r'''<p>La <b>catedral de Murcia</b> se empezó en <b>1394</b> sobre la antigua mezquita mayor; su interior es gótico, con girola y capillas. Destaca la <b>capilla de los Vélez</b>, de gótico flamígero muy decorado. El <b>arte mudéjar</b>, hecho por artesanos musulmanes o con sus técnicas (ladrillo, yeso, techos de madera llamados artesonados), fue muy característico de la península, con grandes ejemplos en Aragón, Toledo o Andalucía.</p>
<div class="box trap"><b>Cuidado</b> La fachada principal de la catedral de Murcia es barroca (siglo XVIII), no gótica: hay que mirar el interior y las capillas.</div>'''),
    ],
    reel='gh2-t11-gotico', sim=('gotico', 'Analiza una catedral', 'Elige un elemento de la catedral gótica y descubre para qué sirve; luego compáralo con el románico.'),
    ejemplos=[
        dict(t='Técnica', enun='Explica cómo consigue el gótico muros finos y grandes ventanas.',
             sol='<p>Bóveda de crucería + arbotantes.</p><p class="sol-ok">La bóveda de crucería concentra el peso en los pilares y los arbotantes lo trasladan a los contrafuertes exteriores, así el muro no tiene que sostener y se puede abrir.</p>'),
        dict(t='Sociedad', enun='¿Por qué se dice que el gótico es un arte urbano?',
             sol='<p>Ciudades y burguesía.</p><p class="sol-ok">Porque se desarrolló con el crecimiento de las ciudades: la burguesía y los concejos financiaron catedrales, lonjas y ayuntamientos.</p>'),
        dict(t='Murcia', enun='Si visitas la catedral de Murcia, ¿dónde verías gótico y dónde barroco?',
             sol='<p>Fachada e interior.</p><p class="sol-ok">Gótico en las naves, la girola y la capilla de los Vélez; barroco en la fachada principal de Jaime Bort.</p>'),
    ],
    test=[
        dict(q='El arco típico del gótico es…', o=[
            ('apuntado', True, 'Gana altura.'),
            ('de medio punto', False, 'Románico.'),
            ('de herradura', False, 'No.'),
            ('rebajado', False, 'No.')]),
        dict(q='El arbotante sirve para…', o=[
            ('llevar el empuje de la bóveda al contrafuerte exterior', True, 'Es un medio arco exterior.'),
            ('decorar la portada', False, 'No.'),
            ('iluminar el templo', False, 'Eso hacen las vidrieras.'),
            ('sostener el campanario', False, 'No.')]),
        dict(q='La catedral de Murcia se empezó a construir en…', o=[
            ('1394', True, 'Sobre la mezquita mayor.'),
            ('825', False, 'Fundación de la ciudad.'),
            ('1266', False, 'No.'),
            ('1737', False, 'Fachada barroca.')]),
        dict(q='El arte mudéjar se caracteriza por…', o=[
            ('usar técnicas islámicas en edificios cristianos', True, 'Ladrillo, yeso, artesonados.'),
            ('ser el arte de los visigodos', False, 'No.'),
            ('los arbotantes', False, 'No.'),
            ('el mármol blanco', False, 'No.')]),
    ],
    trucos=['Gótico: alto, fino, luminoso.', 'Crucería + arbotante = muro libre.', 'Murcia: gótico dentro, barroco fuera.'],
    errores=['Confundir arbotante y contrafuerte.', 'Decir que la fachada de la catedral de Murcia es gótica.', 'Pensar que el mudéjar es arte musulmán de al-Ándalus.'],
    videos=[('09VWWNMRe30', 'Historia del arte gótico (arquitectura gótica)', 'Pero eso es otra Historia')],
    mas=r'''<p>Visita la catedral de Murcia o su web y localiza la capilla de los Vélez. Dibuja un detalle de su decoración y explica por qué se llama gótico «flamígero» (en forma de llama).</p>''',
)
