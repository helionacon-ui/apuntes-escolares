from svgs import *
from ._fig import tabla


def figs():
    rows = [('711-756', 'emirato dependiente de Damasco', AC), ('756-929', 'emirato independiente: Abderramán I', C2), ('929-1031', 'califato de Córdoba: Abderramán III', C3),
            ('1031-1086', 'reinos de taifas', C4), ('1086-1212', 'almorávides y almohades', C5), ('1238-1492', 'reino nazarí de Granada', C6)]
    f1 = tabla(rows, x2=105, size=12.5, label='Etapas de al-Ándalus')
    rows2 = [('713', 'pacto de Teodomiro: cora de Tudmir', AC), ('825', 'Abderramán II funda Madinat Mursiya (Murcia)', C2), ('1147-1172', 'Ibn Mardanish, el «Rey Lobo», rey de Murcia', C3),
             ('1165', 'nace en Murcia el sabio Ibn Arabi', C4), ('1228', 'Ibn Hud se rebela desde Murcia contra los almohades', C5), ('Legado', 'acequias, norias, palabras y cultivos de la huerta', C6)]
    f2 = tabla(rows2, x2=105, size=12.5, label='La Murcia andalusí')
    return [('Casi ocho siglos', f1, 'Al-Ándalus fue el territorio peninsular bajo dominio musulmán; su extensión cambió mucho con el tiempo.'),
            ('Murcia, ciudad andalusí', f2, 'La ciudad de Murcia nació en época islámica, junto al río Segura.')]


T = dict(
    n=4, id='al-andalus', titulo='Al-Ándalus', bloque='Sociedades y territorios: la Edad Media', saberes=['B2', 'B9'],
    objetivo='Ordenar las etapas políticas de al-Ándalus, describir su economía, sociedad y cultura, conocer la historia de la Murcia andalusí y valorar su legado.',
    flash=[
        '711: llegada de los musulmanes; 1492: fin del reino nazarí.',
        '929: Abderramán III proclama el califato de Córdoba.',
        '825: fundación de Murcia (Madinat Mursiya).',
        'Sociedad: musulmanes (árabes, bereberes, muladíes), mozárabes (cristianos) y judíos.',
        'Legado: regadío, cultivos, palabras, ciencia y arte.',
    ],
    cero=[
        'Durante siglos, gran parte de la península fue musulmana.',
        'Córdoba llegó a ser una de las mayores ciudades de Europa.',
        'La huerta de Murcia debe mucho a los andalusíes.',
    ],
    fondo=[
        ('Etapas políticas', r'''<p>Tras 711, al-Ándalus fue un <b>emirato</b> dependiente de Damasco. En 756 <b>Abderramán I</b>, un omeya que huyó de los abasíes, lo hizo independiente. En 929 <b>Abderramán III</b> se proclamó <b>califa</b>: Córdoba vivió su esplendor, con la ampliación de la <b>Mezquita</b> y la ciudad palatina de <b>Medina Azahara</b>. En 1031 el califato se dividió en <b>reinos de taifas</b>, débiles frente a los cristianos; llegaron después dos imperios norteafricanos, <b>almorávides</b> y <b>almohades</b>. Tras la derrota de las Navas de Tolosa (1212), solo resistió el <b>reino nazarí de Granada</b> hasta 1492.</p>'''),
        ('Economía, sociedad y cultura', r'''<p>Al-Ándalus fue muy urbano, con zocos, artesanía y un activo comercio. Mejoró la agricultura de regadío con <b>acequias</b>, <b>norias</b> y <b>azudes</b>, e introdujo cultivos como el arroz, la naranja amarga, la caña de azúcar o el algodón. Convivían musulmanes, <b>mozárabes</b> (cristianos) y <b>judíos</b>, aunque con derechos distintos. Destacaron sabios como <b>Averroes</b> (filósofo cordobés) o <b>Maimónides</b> (médico y filósofo judío).</p>'''),
        ('La Murcia andalusí', r'''<p>El territorio de <b>Tudmir</b> mantuvo cierta autonomía tras el pacto de 713. En <b>825</b> el emir <b>Abderramán II</b> fundó <b>Madinat Mursiya</b>, la actual Murcia, junto al Segura. En el siglo XII Murcia fue capital de un reino poderoso con <b>Ibn Mardanish</b>, el «Rey Lobo», que resistió a los almohades. Allí nació el místico y poeta <b>Ibn Arabi</b> (1165). Se conservan restos como el <b>Castillejo de Monteagudo</b>, el palacio de al-Qasr al-Sagir (bajo el convento de Santa Clara) y el sistema de acequias Aljufía y Barreras.</p>
<div class="box trap"><b>Cuidado</b> Al-Ándalus no es lo mismo que Andalucía: abarcaba, según la época, casi toda la península.</div>'''),
    ],
    reel='gh2-t4-alandalus', sim=('alandalus', 'Ordena al-Ándalus', 'Coloca los hechos de al-Ándalus y de la Murcia andalusí en orden.'),
    ejemplos=[
        dict(t='Etapas', enun='¿Qué diferencia hay entre un emirato independiente y un califato?',
             sol='<p>Poder político frente a poder también religioso.</p><p class="sol-ok">El emir independiente no obedecía políticamente a Bagdad; el califa además se proclamaba jefe religioso de los creyentes, sin reconocer autoridad superior.</p>'),
        dict(t='Murcia', enun='¿Quién fundó Murcia y en qué año? ¿Por qué junto al Segura?',
             sol='<p>Emir omeya, siglo IX.</p><p class="sol-ok">Abderramán II en 825; junto al río para aprovechar el agua para el regadío y defender la vega.</p>'),
        dict(t='Legado', enun='Explica dos elementos del legado andalusí que aún puedes ver en la Región.',
             sol='<p>Agua y patrimonio.</p><p class="sol-ok">El sistema de acequias de la huerta y castillos como el de Monteagudo; también palabras y alimentos.</p>'),
    ],
    test=[
        dict(q='Abderramán III proclamó el califato en…', o=[
            ('929', True, 'Esplendor de Córdoba.'),
            ('756', False, 'Emirato independiente.'),
            ('1031', False, 'Fin del califato.'),
            ('711', False, 'No.')]),
        dict(q='Murcia fue fundada por…', o=[
            ('Abderramán II, en 825', True, 'Madinat Mursiya.'),
            ('los romanos', False, 'Cartagena sí es romana (y anterior).'),
            ('Alfonso X', False, 'Él la incorporó a Castilla.'),
            ('Teodomiro', False, 'Pactó en 713.')]),
        dict(q='El «Rey Lobo» fue…', o=[
            ('Ibn Mardanish', True, 'Rey de Murcia en el siglo XII.'),
            ('Ibn Arabi', False, 'Era un sabio y poeta.'),
            ('Boabdil', False, 'Último rey nazarí.'),
            ('Almanzor', False, 'Caudillo cordobés.')]),
        dict(q='Los cristianos que vivían en al-Ándalus se llamaban…', o=[
            ('mozárabes', True, 'Conservaban su religión.'),
            ('mudéjares', False, 'Eran musulmanes en reinos cristianos.'),
            ('muladíes', False, 'Cristianos convertidos al islam.'),
            ('almohades', False, 'Imperio norteafricano.')]),
    ],
    trucos=['711-756-929-1031-1492.', 'Mozárabe: cristiano en tierra musulmana. Mudéjar: musulmán en tierra cristiana.', 'Murcia: 825, Abderramán II.'],
    errores=['Confundir al-Ándalus con Andalucía.', 'Confundir mozárabes y mudéjares.', 'Pensar que Murcia es de origen romano.'],
    videos=[('cdEyJLCBv80', 'Al-Ándalus (2.º ESO)', 'leccionesdehistoria')],
    mas=r'''<p>Visita (o busca en la web del Ayuntamiento de Murcia) el Centro de Interpretación de San Esteban o el Museo de Santa Clara. Anota qué restos de la Murcia andalusí se conservan.</p>''',
)
