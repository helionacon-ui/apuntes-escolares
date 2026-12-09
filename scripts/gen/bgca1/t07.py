from svgs import *
from ._fig import tabla


def figs():
    P = {'magmáticas': (240, 30), 'sedimentarias': (60, 170), 'metamórficas': (420, 170)}
    cs = {'magmáticas': C5, 'sedimentarias': C3, 'metamórficas': C4}
    b = ''
    for k, (x, y) in P.items():
        b += f'<rect x="{x - 65}" y="{y - 16}" width="130" height="32" rx="10" fill="{cs[k]}" opacity=".2" stroke="{cs[k]}"/>' + txt(x, y + 5, k, cs[k], 13, 'middle', True)
    b += txt(240, 120, 'magma', MU, 12, 'middle', True)
    for (x1, y1, x2, y2, t, tx, ty) in [(205, 48, 90, 152, 'meteorización y erosión', 110, 95), (125, 175, 355, 175, 'presión y temperatura', 240, 195),
                                        (420, 152, 265, 125, 'fusión', 360, 125), (240, 110, 240, 48, 'enfriamiento', 290, 80)]:
        b += line(x1, y1, x2, y2, FG, 1.5) + txt(tx, ty, t, FG, 11, 'middle')
    f1 = svg(490, 210, b, 'El ciclo de las rocas')
    rows = [('Granito', 'magmática plutónica: cristales grandes', C5), ('Basalto', 'magmática volcánica: Campo de Cartagena', C5), ('Caliza', 'sedimentaria: carbonato cálcico', C3),
            ('Arenisca', 'sedimentaria detrítica', C3), ('Mármol', 'metamórfica, de caliza', C4), ('Pizarra', 'metamórfica, de arcilla', C4)]
    f2 = tabla(rows, x2=110, size=13, label='Rocas frecuentes')
    return [('Ciclo de las rocas', f1, 'Ninguna roca es eterna: se transforman unas en otras.'),
            ('Rocas', f2, 'En la Sierra Minera hay además minerales metálicos como galena y blenda.')]


T = dict(
    n=7, id='rocas', titulo='Minerales, rocas y procesos geológicos', bloque='Dinámica y composición terrestres', saberes=['D3'],
    objetivo='Identificar minerales y rocas, explicar su origen en el ciclo de las rocas y relacionar los procesos internos (magmatismo, metamorfismo, deformación) y externos (meteorización, erosión, sedimentación) con el relieve.',
    flash=[
        'Mineral: sólido natural, inorgánico, con composición y estructura cristalina definidas.',
        'Rocas magmáticas (plutónicas y volcánicas), sedimentarias y metamórficas.',
        'Procesos externos: meteorización, erosión, transporte, sedimentación.',
        'Deformaciones: pliegues (dúctil) y fallas (frágil).',
        'Galena (PbS) y blenda (ZnS) en la Sierra Minera de Cartagena-La Unión.',
    ],
    cero=[
        'Las rocas están hechas de minerales, como un turrón de sus ingredientes.',
        'El agua, el viento y el hielo esculpen el paisaje.',
        'Las fuerzas internas pliegan y rompen las rocas.',
    ],
    fondo=[
        ('Minerales', r'''<p>Un <b>mineral</b> es un sólido natural, inorgánico, con una composición química definida y una estructura cristalina ordenada. Se identifican por su dureza (escala de Mohs: talco 1, diamante 10), color, raya, brillo, exfoliación y densidad. Los silicatos son los más abundantes de la corteza. Ejemplos: cuarzo, feldespato, calcita, yeso, halita, galena.</p>'''),
        ('Tipos de rocas', r'''<p><b>Magmáticas</b>: se forman al enfriarse el magma. Las <b>plutónicas</b> (granito) se enfrían lento en el interior y tienen cristales grandes; las <b>volcánicas</b> (basalto) se enfrían rápido en la superficie y tienen cristales pequeños o vidrio. <b>Sedimentarias</b>: se forman por acumulación y compactación de sedimentos (arenisca, conglomerado), por precipitación química (caliza, yeso) o con restos de seres vivos (carbón). <b>Metamórficas</b>: se transforman en estado sólido por presión y temperatura (mármol, pizarra, esquisto, gneis).</p>'''),
        ('Procesos externos', r'''<p>La <b>meteorización</b> descompone las rocas in situ (física: gelifracción; química: disolución de calizas, que forma cuevas y simas). La <b>erosión</b>, el <b>transporte</b> y la <b>sedimentación</b> los realizan el agua, el viento, el hielo y el mar. En el sureste, las lluvias torrenciales forman ramblas y cárcavas (badlands de Abanilla y Mula).</p>'''),
        ('Deformación y procesos internos', r'''<p>Los esfuerzos tectónicos producen <b>pliegues</b> (anticlinales y sinclinales) en rocas dúctiles y <b>fallas</b> (normales, inversas, de desgarre) en rocas frágiles. El <b>magmatismo</b> y el <b>metamorfismo</b> se relacionan con los bordes de placa. En el Campo de Cartagena hay volcanes de hace pocos millones de años, como el Cabezo Negro de Tallante.</p>
<div class="box trap"><b>Cuidado</b> El carbón y el petróleo no son minerales: son de origen orgánico.</div>'''),
    ],
    reel='bg1-t7-rocas', sim=('rocas', 'Identifica la roca', 'Responde a las preguntas de la clave dicotómica (cristales, capas, fósiles, efervescencia…) hasta identificar la roca.'),
    ejemplos=[
        dict(t='Textura', enun='Una roca tiene cristales grandes de cuarzo, feldespato y mica. ¿Cuál es y cómo se formó?',
             sol=r'''<p class="sol-ok">Granito: roca magmática plutónica, enfriada lentamente en profundidad.</p>'''),
        dict(t='Caliza', enun='¿Cómo comprobarías que una roca es caliza?',
             sol=r'''<p class="sol-ok">Con unas gotas de ácido clorhídrico diluido: hace efervescencia (desprende CO₂).</p>'''),
        dict(t='Ciclo', enun='Describe cómo un granito puede acabar siendo un gneis.',
             sol=r'''<p class="sol-ok">Si queda enterrado a gran profundidad, la presión y la temperatura lo transforman (metamorfismo) en gneis, sin fundirse.</p>'''),
    ],
    test=[
        dict(q='El mineral más duro de la escala de Mohs es…', o=[('el diamante', True, '10.'), ('el cuarzo', False, '7.'), ('el talco', False, '1.'), ('la calcita', False, '3.')]),
        dict(q='El basalto es una roca…', o=[('volcánica', True, 'Enfriamiento rápido.'), ('plutónica', False, 'No.'), ('sedimentaria', False, 'No.'), ('metamórfica', False, 'No.')]),
        dict(q='El mármol procede del metamorfismo de…', o=[('la caliza', True, 'Recristaliza la calcita.'), ('el granito', False, 'Gneis.'), ('la arcilla', False, 'Pizarra.'), ('el basalto', False, 'No.')]),
        dict(q='La galena es un mineral de…', o=[('plomo', True, 'PbS.'), ('zinc', False, 'Blenda.'), ('hierro', False, 'No.'), ('cobre', False, 'No.')]),
    ],
    trucos=['Cristales grandes = enfriamiento lento.', 'Efervescencia con ácido = carbonato.', 'Metamórfica: cambia sin fundirse.'],
    errores=['Llamar mineral a cualquier roca.', 'Confundir plutónica y volcánica.', 'Decir que el metamorfismo funde la roca.'],
    videos=[('576UnKVoCh4','El ciclo de las rocas','Clases Particulares en Ávila')],
    mas=r'''<p>Visita el Museo Minero de La Unión o el Parque Minero y fotografía minerales de la sierra. Clasifícalos con la clave del simulador.</p>''',
)
