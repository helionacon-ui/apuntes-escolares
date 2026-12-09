from svgs import *
from ._fig import tabla, eje


def figs():
    f1 = eje([(711, 'Guadalete', C4, 0), (756, 'emirato independiente', C6, 1), (929, 'califato', C6, 2), (1031, 'fin del califato: taifas', C5, 3),
              (1085, 'Toledo', AC, 0), (1212, 'Navas de Tolosa', AC, 1), (1266, 'Murcia (Jaime I)', C3, 2), (1492, 'Granada', C4, 3)], 690, 1510,
             label='Línea de tiempo de al-Ándalus y la expansión cristiana')
    rows = [('Presura (s. VIII-X)', 'norte del Duero: pequeños propietarios libres', MU), ('Concejos (s. XI-XII)', 'Duero-Tajo: fueros y cartas pueblas', C6),
            ('Órdenes militares (s. XII-XIII)', 'La Mancha, Extremadura: grandes dominios', C3), ('Repartimientos (s. XIII)', 'Guadalquivir y Murcia: tierras a nobles y soldados', C4),
            ('Corona de Aragón', 'pactismo: Cortes, Generalitat, Justicia', AC)]
    f2 = tabla(rows, x2=210, size=11.5, label='Modelos de repoblación cristiana y pactismo aragonés')
    return [('Ocho siglos', f1, 'Al-Ándalus pasa de emirato a califato y a reinos de taifas mientras los reinos cristianos avanzan hacia el sur.'),
            ('Cómo se repobló', f2, 'Cuanto más al sur y más tarde, mayores propiedades y más poder de la nobleza y las órdenes militares.')]


T = dict(
    n=2, id='medieval', titulo='Al-Ándalus y los reinos cristianos (711-1492)', bloque='Raíces históricas', saberes=['A2', 'C1'],
    objetivo='Explicar la evolución política de al-Ándalus, la formación y expansión de los reinos cristianos, los modelos de repoblación y las instituciones de Castilla y de la Corona de Aragón.',
    flash=[
        'Al-Ándalus: emirato dependiente (711), emirato independiente (756, Abderramán I), califato (929, Abderramán III), taifas (1031).',
        'Almorávides y almohades: imperios norteafricanos que reunifican al-Ándalus; derrota almohade en las Navas de Tolosa (1212).',
        'Repoblación: presura, concejos, órdenes militares, repartimientos.',
        'Murcia: taifa (Ibn Mardanís, el Rey Lobo), protectorado castellano (Alcaraz, 1243), conquista por Jaime I (1266) para Castilla.',
        'Corona de Aragón: pactismo (el rey gobierna pactando con las Cortes). Castilla: monarquía más autoritaria.',
    ],
    cero=[
        'Durante casi ocho siglos convivieron en la Península territorios musulmanes y cristianos. No fue una guerra continua: hubo largos periodos de paz, comercio y pactos.',
        'Córdoba fue en el siglo X una de las ciudades más grandes y cultas de Europa. Murcia también fue una ciudad andalusí importante, con huerta, acequias y norias que todavía vemos.',
        'Los reinos cristianos crecieron hacia el sur y repoblaron las tierras conquistadas de formas distintas: de eso dependió quién era dueño de la tierra durante siglos.',
    ],
    fondo=[
        ('Evolución política de al-Ándalus', r'''<p>En 711 los musulmanes vencieron al rey Rodrigo en <b>Guadalete</b> y en pocos años dominaron casi toda la Península. Primero fue un <b>emirato dependiente</b> de Damasco; en 756 <b>Abderramán I</b>, un omeya superviviente, fundó el <b>emirato independiente</b>. En 929 <b>Abderramán III</b> se proclamó califa: el <b>califato de Córdoba</b> fue la etapa de mayor esplendor, con una administración fuerte, ejército profesional y gran riqueza. A finales del siglo X el poder real lo tuvo <b>Almanzor</b>, que hizo campañas contra los cristianos. Tras su muerte (1002) vino una guerra civil y el califato desapareció en 1031, dividido en <b>reinos de taifas</b>.</p>'''),
        ('Los reinos cristianos y la repoblación', r'''<p>Desde los núcleos del norte (Asturias, Navarra, Aragón, condados catalanes) los reinos avanzaron hacia el sur: <b>Toledo</b> (1085, Alfonso VI), Zaragoza (1118), y tras las <b>Navas de Tolosa</b> (1212) el valle del Guadalquivir (Córdoba 1236, Sevilla 1248), Valencia (1238) y Murcia. La <b>repoblación</b> siguió cuatro modelos: la <b>presura</b> (ocupación libre de tierras), los <b>concejos</b> con fueros, las <b>órdenes militares</b> (Santiago, Calatrava) con grandes dominios, y los <b>repartimientos</b> de tierras entre nobles y soldados en el sur.</p>
<p>El reino de Murcia se convirtió en <b>protectorado castellano</b> por el Tratado de Alcaraz (1243); tras la revuelta mudéjar, <b>Jaime I de Aragón</b> lo conquistó (1266) y lo entregó a Castilla, como se había acordado en el Tratado de Almizra (1244).</p>'''),
        ('Instituciones: Castilla y Aragón', r'''<p>En <b>Castilla</b> el rey tenía mucho poder; las Cortes votaban impuestos y presentaban peticiones. La <b>Corona de Aragón</b> era una unión de reinos (Aragón, Cataluña, Valencia, Mallorca) con leyes propias, y el rey debía jurar sus fueros: es el <b>pactismo</b>. Instituciones como la <b>Generalitat</b> o el <b>Justicia de Aragón</b> limitaban al monarca. En 1412, el <b>Compromiso de Caspe</b> eligió a Fernando de Antequera, de la dinastía castellana Trastámara, como rey de Aragón.</p>
<div class="box trap"><b>Cuidado</b> «Reconquista» es un término discutido por los historiadores: hoy se prefiere hablar de expansión de los reinos cristianos, porque no existía una España única que recuperar.</div>'''),
    ],
    reel='h-t2-medieval', sim=('frontera', 'La frontera se mueve', 'Mueve el año entre 711 y 1492: el simulador indica qué grandes ciudades estaban ya en manos cristianas y qué etapa vivía al-Ándalus.'),
    ejemplos=[
        dict(t='Pregunta corta', enun=r'''<p>Explica el desarrollo político del califato de Córdoba (929-1031).</p>''',
             sol=r'''<p>En 929 Abderramán III se proclamó califa, rompiendo con el califato abasí: tenía poder político y religioso. Pacificó al-Ándalus, sometió a los reinos cristianos a parias y frenó a los fatimíes del norte de África. Su hijo Alhakén II (961-976) fue un gran mecenas cultural. Con Hisham II, el poder real pasó a <b>Almanzor</b>, que dirigió campañas devastadoras contra los cristianos. Tras su muerte (1002) estalló una guerra civil (<i>fitna</i>) y el califato se disolvió en 1031 en los <b>reinos de taifas</b>.</p>'''),
        dict(t='Pregunta corta', enun=r'''<p>Describe la repoblación cristiana tras la conquista de Toledo (1085).</p>''',
             sol=r'''<p>Entre el Duero y el Tajo se repobló mediante <b>concejos</b>: el rey concedía <b>fueros</b> o cartas pueblas con privilegios para atraer pobladores a ciudades como Ávila, Segovia o Salamanca, que controlaban amplios territorios. Las milicias concejiles defendían la frontera. Más al sur (La Mancha, Extremadura), en el siglo XII, la repoblación se encomendó a las <b>órdenes militares</b>, que recibieron grandes dominios.</p>'''),
        dict(t='Región de Murcia', enun=r'''<p>¿Cómo pasó el reino de Murcia a Castilla?</p>''',
             sol=r'''<p>Por el <b>Tratado de Alcaraz</b> (1243) la taifa de Murcia aceptó ser protectorado del infante Alfonso de Castilla. Tras la revuelta mudéjar de 1264, <b>Jaime I</b> de Aragón ocupó Murcia (1266) y, respetando el Tratado de Almizra, la entregó a Castilla. Se repobló mediante <b>repartimientos</b> con castellanos y catalanoaragoneses.</p>'''),
    ],
    test=[
        dict(q='¿Quién proclamó el califato de Córdoba?', o=[
            ('Abderramán III, en 929', True, 'Máximo esplendor de al-Ándalus.'),
            ('Abderramán I, en 756', False, 'Fundó el emirato independiente.'),
            ('Almanzor', False, 'Fue el hombre fuerte, no califa.'),
            ('Boabdil', False, 'Último rey nazarí.')]),
        dict(q='La repoblación por concejos se dio sobre todo…', o=[
            ('Entre el Duero y el Tajo (s. XI-XII)', True, 'Con fueros y cartas pueblas.'),
            ('En el valle del Guadalquivir', False, 'Allí fueron repartimientos.'),
            ('En Asturias', False, 'Núcleo inicial.'),
            ('En Granada', False, 'Fue conquistada en 1492.')]),
        dict(q='El pactismo es…', o=[
            ('El gobierno del rey pactando con las Cortes y respetando los fueros (Corona de Aragón)', True, 'Limita el poder real.'),
            ('Una alianza entre califas', False, 'No.'),
            ('Un tratado con Francia', False, 'No.'),
            ('El matrimonio de los Reyes Católicos', False, 'No.')]),
        dict(q='En 1266 Murcia fue conquistada por…', o=[
            ('Jaime I de Aragón, que la entregó a Castilla', True, 'Según lo pactado en Almizra.'),
            ('Fernando III', False, 'Conquistó Córdoba y Sevilla.'),
            ('Alfonso VI', False, 'Toledo, 1085.'),
            ('Los almohades', False, 'Eran musulmanes.')]),
    ],
    trucos=['Al-Ándalus en cuatro palabras: emirato, emirato independiente, califato, taifas.', 'Repoblación: cuanto más al sur, más grandes las propiedades.', 'Usa el ejemplo de Murcia: Alcaraz 1243, Jaime I 1266.'],
    errores=['Confundir emirato independiente (756) y califato (929).', 'Pensar que la conquista cristiana fue continua.', 'Atribuir la conquista de Murcia a Castilla sin mencionar a Jaime I.'],
    videos=[('NygVTB08oKc', 'La Edad Media: al-Ándalus y reinos cristianos', 'La cuna de Halicarnaso'), ('iRvKC_-FfUE', 'Al-Ándalus: del reino visigodo al califato de Córdoba', 'Academia Play')],
    mas=r'''<p>En Murcia quedan huellas de la etapa andalusí: el sistema de acequias de la huerta, la noria de La Ñora y los restos del palacio de Ibn Mardanís en el monasterio de Santa Clara la Real.</p>''',
)
