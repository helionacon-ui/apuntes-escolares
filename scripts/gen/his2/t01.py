from svgs import *
from ._fig import tabla, eje


def figs():
    f1 = eje([(-227, 'Carthago Nova', C4, 0), (-218, 'Roma desembarca', AC, 1), (-19, 'fin guerras cántabras', AC, 2), (74, 'latinidad (Vespasiano)', C6, 3),
              (418, 'visigodos federados', C3, 0), (554, 'Bizancio: Spania', C5, 1), (589, 'Recaredo católico', C3, 2), (711, 'Guadalete', C4, 3)], -260, 760,
             label='Línea de tiempo desde la fundación de Carthago Nova hasta 711')
    rows = [('Paleolítico', 'cazadores-recolectores · Atapuerca · Altamira', MU), ('Neolítico', 'agricultura y ganadería · arte levantino', C6),
            ('Edad de los Metales', 'El Argar (La Bastida, Totana)', C3), ('Colonizaciones', 'fenicios · griegos · cartagineses', C5),
            ('Pueblos prerromanos', 'íberos (costa) · celtas · celtíberos', AC), ('Hispania romana', 'romanización: latín, ciudades, derecho', C4),
            ('Reino visigodo', 'capital Toledo · concilios · Liber Iudiciorum', C3)]
    f2 = tabla(rows, x2=150, size=12, label='Etapas de la Península desde la Prehistoria hasta los visigodos')
    return [('De Carthago Nova a Guadalete', f1, 'Casi mil años separan la fundación cartaginesa de Cartagena y la llegada de los musulmanes.'),
            ('Las grandes etapas', f2, 'Cada etapa deja una herencia: la agricultura, la ciudad, el latín, el derecho romano, la unidad religiosa visigoda.')]


T = dict(
    n=1, id='raices', titulo='Raíces: de la Prehistoria al reino visigodo', bloque='Raíces históricas', saberes=['A1', 'A2', 'C1'],
    objetivo='Explicar las etapas de la Prehistoria peninsular, las colonizaciones, la romanización de Hispania y la monarquía visigoda, y situarlas en el tiempo.',
    flash=[
        'Atapuerca (Burgos): restos humanos muy antiguos de Europa occidental. Altamira: arte paleolítico.',
        'Neolítico: agricultura, ganadería, cerámica, sedentarismo. El Argar: cultura de la Edad del Bronce en el sureste.',
        'Cartagineses: Asdrúbal funda Qart Hadasht (Carthago Nova) hacia 227 a. C.',
        'Romanización (218 a. C. – 19 a. C. la conquista): latín, ciudades, calzadas, derecho, cristianismo.',
        'Visigodos: capital en Toledo; Leovigildo unifica el territorio, Recaredo se convierte al catolicismo (589).',
    ],
    cero=[
        'La historia de España no empieza en 1492: la Península lleva habitada cientos de miles de años, y cada pueblo que llegó dejó algo que todavía usamos.',
        'De Roma heredamos el idioma, el derecho y muchas ciudades. Cartagena es un buen ejemplo: fundada por los cartagineses, fue una gran ciudad romana con teatro, foro y puerto.',
        'En la PAU de Murcia esta etapa entra en las preguntas cortas del apartado A: hay que explicar un proceso con precisión en pocas líneas.',
    ],
    fondo=[
        ('Prehistoria y colonizaciones', r'''<p>En el <b>Paleolítico</b> los grupos humanos eran nómadas, cazadores y recolectores; en Atapuerca se han hallado restos de <i>Homo antecessor</i>, de hace unos 800 000 años. El <b>Neolítico</b> trajo la agricultura y la ganadería, el sedentarismo y la cerámica. En la Edad de los Metales destaca <b>El Argar</b>, en el sureste (La Bastida de Totana).</p>
<p>Desde el primer milenio a. C. llegaron <b>fenicios</b> (Gadir), <b>griegos</b> (Emporion) y <b>cartagineses</b>, atraídos por los metales y el comercio. Los pueblos prerromanos eran los <b>íberos</b> en el este y el sur, y los <b>celtas</b> y <b>celtíberos</b> en el interior y el norte.</p>'''),
        ('La romanización', r'''<p>Roma llegó en el 218 a. C., durante la Segunda Guerra Púnica contra Cartago, y tardó dos siglos en dominar toda la Península (las guerras cántabras terminaron en el 19 a. C.). La <b>romanización</b> fue la adopción de la cultura romana: el <b>latín</b>, la vida urbana, las <b>calzadas</b>, el <b>derecho romano</b> y, más tarde, el <b>cristianismo</b>. La economía se basó en la minería (las minas de plata de Carthago Nova), la agricultura (trigo, vid, olivo) y el comercio de productos como el <i>garum</i>.</p>'''),
        ('El reino visigodo', r'''<p>Los visigodos entraron como aliados de Roma y, tras la caída del Imperio de Occidente (476), crearon un reino con capital en <b>Toledo</b>. <b>Leovigildo</b> unificó casi todo el territorio; <b>Recaredo</b> se convirtió al catolicismo en el III Concilio de Toledo (589), lo que unió a visigodos e hispanorromanos; <b>Recesvinto</b> promulgó el <i>Liber Iudiciorum</i> (654), un código común. La monarquía era electiva y débil, y las luchas entre nobles facilitaron la invasión musulmana de 711.</p>
<div class="box trap"><b>Cuidado</b> Cartagena fue bizantina durante unos setenta años (desde mediados del siglo VI): el Imperio bizantino ocupó parte de la costa sureste hasta que los visigodos la recuperaron hacia el 625.</div>'''),
    ],
    reel='h-t1-raices', sim=('cronologia', '¿Antes o después?', 'Te muestra dos hechos de la historia de España: pulsa el que ocurrió antes. Cada acierto te da la fecha y una pista para recordarla.'),
    ejemplos=[
        dict(t='Pregunta corta', enun=r'''<p>Explica brevemente la economía de Hispania durante el Imperio romano.</p>''',
             sol=r'''<p>Hispania fue una provincia rica para Roma. Destacaba la <b>minería</b> (plata en Carthago Nova y Sierra Morena, oro en el noroeste), la <b>agricultura</b> de la tríada mediterránea (trigo, vid y olivo, con gran exportación de aceite de la Bética) y la producción de <b>salazones y garum</b>. Las <b>calzadas</b> y los puertos permitían un intenso comercio con Roma, y la moneda romana se generalizó. Era una economía integrada en el Imperio y basada en gran parte en el trabajo esclavo.</p>'''),
        dict(t='Concepto', enun=r'''<p>Define romanización.</p>''',
             sol=r'''<p>Proceso por el que los pueblos de la Península adoptaron la cultura romana tras la conquista: lengua latina, derecho, urbanismo, organización política, religión y costumbres. Fue más intenso en el sur y el este (Bética, costa mediterránea) que en el norte.</p>'''),
        dict(t='Causas', enun=r'''<p>¿Por qué fue importante la conversión de Recaredo?</p>''',
             sol=r'''<p>Los visigodos eran arrianos y la población hispanorromana, católica. Al convertirse Recaredo al catolicismo (589), desapareció la barrera religiosa entre ambos grupos, la Iglesia se convirtió en un apoyo de la monarquía (los concilios de Toledo) y se avanzó hacia la unidad del reino.</p>'''),
    ],
    test=[
        dict(q='¿Quién fundó Carthago Nova?', o=[
            ('Los cartagineses (Asdrúbal), hacia 227 a. C.', True, 'Qart Hadasht, «ciudad nueva».'),
            ('Los romanos, en el siglo I', False, 'Roma la conquistó en el 209 a. C.'),
            ('Los visigodos', False, 'Llegaron siglos después.'),
            ('Los griegos', False, 'Los griegos fundaron Emporion.')]),
        dict(q='La romanización supuso sobre todo…', o=[
            ('La adopción del latín, el derecho y la vida urbana romana', True, 'Es la definición.'),
            ('La llegada del islam', False, 'Eso es 711.'),
            ('El fin de la agricultura', False, 'Al contrario.'),
            ('La unidad religiosa católica', False, 'Eso es Recaredo (589).')]),
        dict(q='El III Concilio de Toledo (589) marca…', o=[
            ('La conversión de Recaredo al catolicismo', True, 'Fin del arrianismo oficial.'),
            ('La invasión musulmana', False, 'Es de 711.'),
            ('La llegada de Roma', False, 'Es de 218 a. C.'),
            ('El Liber Iudiciorum', False, 'Es de 654.')]),
        dict(q='El Argar es…', o=[
            ('Una cultura de la Edad del Bronce del sureste peninsular', True, 'Con yacimientos en Almería y Murcia.'),
            ('Un pueblo celta', False, 'No.'),
            ('Una ciudad romana', False, 'No.'),
            ('Un rey visigodo', False, 'No.')]),
    ],
    trucos=['Aprende una fecha «ancla» por etapa: 218 a. C., 589, 711.', 'En las preguntas cortas: definición + dos o tres rasgos + una consecuencia.', 'Usa ejemplos de la Región: Carthago Nova, La Bastida, el teatro romano.'],
    errores=['Decir que Roma conquistó la Península de golpe.', 'Confundir arrianismo (visigodos) con islam.', 'Olvidar la etapa bizantina del sureste.'],
    videos=[('CoIKM6k3lbo', 'Prehistoria, Hispania romana y reino visigodo', 'La cuna de Halicarnaso'), ('bQVP4Bo7xVU', 'Conquista romana de Hispania', 'Memorias Hispánicas')],
    mas=r'''<p>Visita el <a href="https://teatroromano.cartagena.es/" rel="noopener" target="_blank">Museo del Teatro Romano de Cartagena</a> y el yacimiento de La Bastida (Totana): son dos de los mejores lugares de España para ver la Antigüedad y la Prehistoria.</p>''',
)
