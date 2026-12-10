from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Malas cosechas', ['frío y lluvias', 'hambre'], C4), ('Peste negra', ['1348', 'un tercio muere'], AC), ('Guerras', ['Cien Años', 'civiles'], C2), ('Revueltas', ['campesinos', 'y urbanas'], C5)],
               label='La crisis del siglo XIV', bw=110)
    rows = [('1337-1453', 'Guerra de los Cien Años (Francia e Inglaterra)', AC), ('1348', 'la peste negra llega a la península', C4), ('1369', 'Trastámara en Castilla tras la guerra civil', C2),
            ('1391', 'asaltos a juderías', C5), ('1453', 'los otomanos toman Constantinopla', C3), ('1469', 'boda de Isabel de Castilla y Fernando de Aragón', C6)]
    f2 = tabla(rows, x2=100, size=12.5, label='Del siglo XIV al final de la Edad Media')
    return [('Una crisis múltiple', f1, 'La peste negra mató a entre un tercio y la mitad de la población europea.'),
            ('Hacia la Edad Moderna', f2, 'Tras la crisis, los reyes fortalecieron su poder frente a la nobleza.')]


T = dict(
    n=12, id='crisis-baja-edad-media', titulo='La crisis de la Baja Edad Media', bloque='Sociedades y territorios: la Edad Media', saberes=['B8', 'A1'],
    objetivo='Explicar las causas y consecuencias de la crisis del siglo XIV, en especial la peste negra, describir los conflictos políticos y sociales de la época y relacionarlos con el paso a la Edad Moderna.',
    flash=[
        'Siglo XIV: hambre, peste y guerra.',
        'Peste negra (1347-1351): muere entre un tercio y la mitad de la población.',
        'Guerra de los Cien Años (1337-1453).',
        'Revueltas campesinas y urbanas; persecución de minorías.',
        'Recuperación en el siglo XV y monarquías más fuertes.',
    ],
    cero=[
        'Una pandemia puede cambiar la historia: lo vivimos en 2020.',
        'Cuando falta comida, crecen los conflictos.',
        'Tras la crisis llegó una nueva época.',
    ],
    fondo=[
        ('Hambre y peste', r'''<p>A comienzos del siglo XIV el clima se volvió más frío y lluvioso: hubo <b>malas cosechas</b> y hambrunas. En <b>1347</b> llegó a Europa, por barcos procedentes del mar Negro, la <b>peste negra</b>, una enfermedad bacteriana transmitida por las pulgas de las ratas y luego entre personas. En pocos años murió entre un <b>tercio y la mitad</b> de la población. Muchas aldeas quedaron abandonadas y faltaron brazos para trabajar el campo. Murcia sufrió también brotes de peste en esos años.</p>'''),
        ('Guerras y conflictos', r'''<p>La <b>Guerra de los Cien Años</b> (1337-1453) enfrentó a Francia e Inglaterra. En Castilla, una guerra civil llevó al trono a la dinastía <b>Trastámara</b> (1369). Los señores, que ingresaban menos, subieron las rentas, y estallaron <b>revueltas</b> campesinas (los payeses de remensa en Cataluña) y urbanas. Se buscaron culpables: en <b>1391</b> se asaltaron juderías en muchas ciudades. La Iglesia vivió también una crisis, el <b>Cisma de Occidente</b>, con dos y hasta tres papas a la vez.</p>'''),
        ('Recuperación y fin de la Edad Media', r'''<p>En el siglo XV la población y el comercio se recuperaron, y los reyes reforzaron su poder frente a la nobleza: nacían las <b>monarquías autoritarias</b>. La caída de <b>Constantinopla</b> (1453), la <b>imprenta</b> y los viajes atlánticos anuncian una nueva época. En la península, la boda de <b>Isabel y Fernando</b> (1469) y la conquista de Granada (1492) cierran la Edad Media.</p>
<div class="box trap"><b>Cuidado</b> La peste no la causaban los «malos aires» ni ninguna minoría, aunque entonces se creyera: la causaba una bacteria.</div>'''),
    ],
    reel='gh2-t12-crisis', sim=('peste', 'La peste en una ciudad', 'Ajusta cuánta gente se contagia y cuántos mueren y mira cómo cambia la población de una ciudad medieval de 10 000 habitantes.'),
    ejemplos=[
        dict(t='Causas', enun='Explica cómo se relacionan hambre, peste y guerra en el siglo XIV.',
             sol='<p>Se refuerzan entre sí.</p><p class="sol-ok">La población mal alimentada resistía peor la peste; la peste dejó campos sin trabajar y más hambre; las guerras destruían cosechas y subían los impuestos.</p>'),
        dict(t='Porcentaje', enun='Una villa de 6 000 habitantes perdió un 40 % de su población por la peste. ¿Cuántos sobrevivieron?',
             sol='<p>6 000 · 0,60.</p><p class="sol-ok">3 600 personas.</p>'),
        dict(t='Consecuencias', enun='¿Por qué tras la peste algunos campesinos pudieron pedir mejores condiciones?',
             sol='<p>Faltaba mano de obra.</p><p class="sol-ok">Porque al morir tanta gente faltaban trabajadores y su trabajo era más valioso; los señores, en cambio, intentaron endurecer las rentas, lo que provocó revueltas.</p>'),
    ],
    test=[
        dict(q='La peste negra llegó a Europa en…', o=[
            ('1347-1348', True, 'Desde el mar Negro.'),
            ('1212', False, 'No.'),
            ('1492', False, 'No.'),
            ('1085', False, 'No.')]),
        dict(q='La Guerra de los Cien Años enfrentó a…', o=[
            ('Francia e Inglaterra', True, '1337-1453.'),
            ('Castilla y Aragón', False, 'No.'),
            ('Bizancio y los otomanos', False, 'No.'),
            ('Venecia y Génova', False, 'No.')]),
        dict(q='La peste la causaba…', o=[
            ('una bacteria transmitida por pulgas', True, 'Yersinia pestis.'),
            ('el mal aire', False, 'Era la creencia de la época.'),
            ('un castigo divino', False, 'Era otra creencia.'),
            ('el agua del mar', False, 'No.')]),
        dict(q='En 1469 se casaron…', o=[
            ('Isabel de Castilla y Fernando de Aragón', True, 'Los Reyes Católicos.'),
            ('Alfonso X y Violante', False, 'No.'),
            ('Carlomagno y Hildegarda', False, 'No.'),
            ('Jaime I y Leonor', False, 'No.')]),
    ],
    trucos=['Siglo XIV = hambre + peste + guerra.', '1348 peste, 1453 fin de Bizancio, 1492 fin de la Edad Media.', 'Menos gente → trabajo más valioso → conflictos.'],
    errores=['Culpar a las minorías como se hizo entonces.', 'Pensar que la crisis fue solo sanitaria.', 'Confundir el Cisma de Occidente con el de 1054.'],
    videos=[('Yw_DZ5MtSpM', 'La crisis del siglo XIV y el final de la Edad Media', 'Historia Como Quieras')],
    mas=r'''<p>Compara la peste negra con la pandemia de COVID-19: causas, forma de contagio, medidas que se tomaron y consecuencias. Haz una tabla con semejanzas y diferencias.</p>''',
)
