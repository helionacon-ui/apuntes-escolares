from svgs import *
from ._fig import tabla


def figs():
    cx, cy = 150, 150
    b = ''
    for r, c, t in [(140, C3, 'corteza y manto'), (75, C4, 'núcleo externo (líquido)'), (36, C5, 'núcleo interno')]:
        b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}" opacity=".25" stroke="{c}"/>'
    b += txt(cx, 30, 'manto', C3, 12, 'middle', True) + txt(cx, 100, 'núcleo externo', C4, 11, 'middle', True) + txt(cx, 154, 'interno', C5, 11, 'middle', True)
    for y, t in [(40, 'Moho: 5-70 km'), (90, 'Gutenberg: 2900 km'), (130, 'Lehmann: 5150 km'), (170, 'centro: 6370 km')]:
        b += txt(300, y, t, FG, 12, 'start')
    f1 = svg(450, 300, b, 'Capas de la Tierra (no a escala exacta)')
    rows = [('Ondas P', 'longitudinales, atraviesan sólidos y líquidos', AC), ('Ondas S', 'transversales, solo sólidos', C4), ('Corteza', 'continental (granito) y oceánica (basalto)', C3),
            ('Litosfera', 'rígida: corteza + manto superior', C2), ('Astenosfera', 'manto plástico bajo la litosfera', C5)]
    f2 = tabla(rows, x2=120, size=13, label='Ondas sísmicas y capas')
    return [('Modelo geoquímico', f1, 'Las discontinuidades son cambios bruscos en la velocidad de las ondas.'),
            ('Ondas y capas', f2, 'Que las ondas S no atraviesen el núcleo externo prueba que es líquido.')]


T = dict(
    n=5, id='estructura', titulo='Estructura y composición de la Tierra', bloque='Dinámica y composición terrestres', saberes=['D1'],
    objetivo='Explicar los métodos de estudio del interior terrestre, en especial el sísmico, y describir los modelos geoquímico y dinámico de la estructura de la Tierra.',
    flash=[
        'Métodos directos (sondeos, volcanes) e indirectos (sísmico, gravimétrico, meteoritos).',
        'Ondas P (rápidas, sólidos y líquidos) y S (lentas, solo sólidos).',
        'Discontinuidades: Mohorovičić, Gutenberg, Lehmann.',
        'Modelo geoquímico: corteza, manto, núcleo.',
        'Modelo dinámico: litosfera, astenosfera/manto, núcleo externo e interno.',
    ],
    cero=[
        'El sondeo más profundo apenas llegó a unos 12 km: el radio terrestre es de 6370 km.',
        'Conocemos el interior gracias a las ondas de los terremotos.',
        'Las ondas cambian de velocidad al cambiar el material.',
    ],
    fondo=[
        ('Métodos de estudio', r'''<p>Los métodos <b>directos</b> (minas, sondeos, rocas volcánicas) solo llegan a pocos kilómetros. Los <b>indirectos</b> son clave: el estudio de los <b>meteoritos</b> (restos de la formación del sistema solar), la densidad media (5,5 g/cm³, mayor que la de las rocas superficiales, por lo que el núcleo debe ser denso), el magnetismo y, sobre todo, el <b>método sísmico</b>.</p>'''),
        ('Ondas sísmicas', r'''<p>Las <b>ondas P</b> (primarias) son longitudinales y las más rápidas; atraviesan sólidos y líquidos. Las <b>ondas S</b> (secundarias) son transversales, más lentas y no atraviesan líquidos. Su velocidad aumenta con la rigidez del material y cambia bruscamente en las <b>discontinuidades</b>. Al no recibir ondas S en el lado opuesto de un terremoto (zona de sombra), se dedujo que el núcleo externo es líquido.</p>'''),
        ('Modelo geoquímico', r'''<p>Según la composición: <b>corteza</b> (continental, granítica, hasta 70 km; oceánica, basáltica, unos 7 km), <b>manto</b> (peridotita, hasta 2900 km) y <b>núcleo</b> (hierro y níquel). Las discontinuidades de <b>Mohorovičić</b> (corteza-manto) y <b>Gutenberg</b> (manto-núcleo) separan las capas.</p>'''),
        ('Modelo dinámico', r'''<p>Según el comportamiento mecánico: <b>litosfera</b> rígida (corteza y manto superior, dividida en placas), <b>astenosfera</b> o manto sublitosférico capaz de fluir lentamente, <b>capa D″</b> en la base del manto, <b>núcleo externo</b> líquido (sus corrientes generan el campo magnético) y <b>núcleo interno</b> sólido (discontinuidad de Lehmann).</p>
<div class="box trap"><b>Cuidado</b> Litosfera no es lo mismo que corteza: incluye también la parte superior del manto.</div>'''),
    ],
    reel='bg1-t5-estructura', sim=('ondas', 'Ondas que atraviesan la Tierra', 'Mueve una sonda imaginaria hacia el centro de la Tierra: verás la capa, la velocidad de las ondas P y S y si las S pueden pasar.'),
    ejemplos=[
        dict(t='Ondas', enun='Un sismógrafo registra ondas P y S separadas 40 s. Si vP = 8 km/s y vS = 4,5 km/s, ¿a qué distancia está el foco?',
             sol=r'''<p>\(d/4{,}5 - d/8 = 40 \Rightarrow d\,(0{,}222 - 0{,}125) = 40 \Rightarrow d \approx 411\) km.</p><p class="sol-ok">Unos 410 km.</p>'''),
        dict(t='Núcleo líquido', enun='¿Qué observación prueba que el núcleo externo es líquido?',
             sol=r'''<p class="sol-ok">Las ondas S no lo atraviesan, y crean una zona de sombra al otro lado de la Tierra.</p>'''),
        dict(t='Modelos', enun='¿A qué capa del modelo dinámico corresponde el manto superior rígido?',
             sol=r'''<p class="sol-ok">A la litosfera, junto con la corteza.</p>'''),
    ],
    test=[
        dict(q='Las ondas que no atraviesan líquidos son las…', o=[('S', True, 'Transversales.'), ('P', False, 'Sí los atraviesan.'), ('superficiales', False, 'No.'), ('de radio', False, 'No.')]),
        dict(q='La discontinuidad de Gutenberg separa…', o=[('manto y núcleo', True, 'A 2900 km.'), ('corteza y manto', False, 'Moho.'), ('núcleo externo e interno', False, 'Lehmann.'), ('litosfera y astenosfera', False, 'No.')]),
        dict(q='La corteza oceánica es sobre todo de…', o=[('basalto', True, 'Fina y densa.'), ('granito', False, 'Continental.'), ('caliza', False, 'No.'), ('hierro', False, 'Núcleo.')]),
        dict(q='El campo magnético terrestre se genera en…', o=[('el núcleo externo líquido', True, 'Corrientes de hierro fundido.'), ('la corteza', False, 'No.'), ('el manto', False, 'No.'), ('la atmósfera', False, 'No.')]),
    ],
    trucos=['P = primeras y pasan por todo; S = segundas y solo sólidos.', 'MoGuLe: Moho, Gutenberg, Lehmann, de fuera a dentro.', 'Composición ≠ comportamiento: dos modelos.'],
    errores=['Confundir litosfera y corteza.', 'Decir que el núcleo es todo líquido.', 'Mezclar los dos modelos.'],
    videos=[('HRQWySAtG6A', 'Estructura de la Tierra y deriva continental', 'Ángel Bardasco')],
    mas=r'''<p>Busca un sismograma real del Instituto Geográfico Nacional e identifica la llegada de las ondas P y S.</p>''',
)
