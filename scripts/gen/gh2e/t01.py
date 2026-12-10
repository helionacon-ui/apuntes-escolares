from svgs import *
from ._fig import tabla


def figs():
    w, b = 440, ''
    segs = [(40, 140, 'Alta Edad Media', 'siglos V-X', AC), (140, 300, 'Plena Edad Media', 'siglos XI-XIII', C2), (300, 400, 'Baja Edad Media', 'siglos XIV-XV', C5)]
    for x1, x2, t, s, c in segs:
        b += f'<rect x="{x1}" y="40" width="{x2-x1}" height="34" fill="{c}" opacity=".3" stroke="{c}"/>' + txt((x1 + x2) / 2, 60, t, FG, 11.5, bold=True) + txt((x1 + x2) / 2, 92, s, MU, 11)
    for x, a in [(40, '476'), (400, '1453/1492')]:
        b += line(x, 32, x, 82, FG, 2) + txt(x, 24, a, FG, 12, bold=True)
    b += txt(220, 124, 'Unos mil años: del fin de Roma a Colón', FG, 13)
    f1 = svg(w, 140, b, 'Las etapas de la Edad Media')
    rows = [('476', 'cae el Imperio romano de Occidente', AC), ('507', 'los visigodos se asientan en Hispania (Toledo, capital)', C2), ('589', 'Recaredo se convierte al catolicismo (III Concilio de Toledo)', C3),
            ('711', 'los musulmanes vencen en Guadalete: fin del reino visigodo', C4), ('713', 'Teodomiro pacta con los musulmanes: nace Tudmir', C5), ('Fuentes', 'crónicas, documentos, monedas, restos arqueológicos', MU)]
    f2 = tabla(rows, x2=80, size=12.5, label='Del Imperio romano a los visigodos')
    return [('Mil años de historia', f1, 'La Edad Media empieza en 476 y termina en 1453 (caída de Constantinopla) o en 1492.'),
            ('Los visigodos en Hispania', f2, 'El pacto de Teodomiro dio nombre a la cora de Tudmir, la actual Región de Murcia y alrededores.')]


T = dict(
    n=1, id='germanicos', titulo='El fin de Roma y los reinos germánicos', bloque='Sociedades y territorios: la Edad Media', saberes=['A1', 'B1', 'B9'],
    objetivo='Situar la Edad Media en el tiempo y en sus etapas, explicar la caída del Imperio romano de Occidente y la formación de los reinos germánicos, describir el reino visigodo de Toledo y trabajar con fuentes históricas.',
    flash=[
        'Edad Media: 476-1453 (o 1492). Alta, Plena y Baja Edad Media.',
        'Causas de la caída de Roma: crisis económica, división del Imperio y presión de los pueblos germánicos.',
        'Reino visigodo de Toledo: Leovigildo unifica el territorio; Recaredo, la religión (589).',
        '711: batalla de Guadalete; fin del reino visigodo.',
        'Pacto de Teodomiro (713): origen de Tudmir.',
    ],
    cero=[
        'Medieval significa «de en medio»: entre la Edad Antigua y la Moderna.',
        'Roma no cayó en un día: fue un proceso de siglos.',
        'Los historiadores trabajan como detectives, con fuentes.',
    ],
    fondo=[
        ('El fin del Imperio romano', r'''<p>En el siglo III el Imperio romano vivía una profunda <b>crisis</b>: guerras civiles, impuestos altos y comercio en declive. En 395 se dividió en dos: el de <b>Oriente</b>, con capital en Constantinopla, sobrevivió mil años más; el de <b>Occidente</b> no resistió la llegada de los <b>pueblos germánicos</b> (visigodos, francos, ostrogodos, vándalos, suevos). En <b>476</b> fue depuesto el último emperador de Occidente: es la fecha convencional del inicio de la Edad Media.</p>'''),
        ('El reino visigodo de Toledo', r'''<p>Los <b>visigodos</b> se instalaron en Hispania y fijaron su capital en <b>Toledo</b>. <b>Leovigildo</b> unificó casi toda la península y <b>Recaredo</b> se convirtió al catolicismo en <b>589</b>, lo que unió a visigodos e hispanorromanos. La monarquía era <b>electiva</b>, lo que provocaba frecuentes luchas por el trono. En <b>711</b>, aprovechando una de esas luchas, un ejército musulmán venció al rey Rodrigo en <b>Guadalete</b>. En nuestra tierra, el noble visigodo <b>Teodomiro</b> firmó en 713 un pacto con los musulmanes que respetaba sus ciudades a cambio de tributos: ese territorio se llamó <b>Tudmir</b>.</p>'''),
        ('Cómo sabemos lo que pasó', r'''<p>Las <b>fuentes primarias</b> son de la época (crónicas, leyes, monedas, cerámicas, iglesias como San Juan de Baños, en Palencia); las <b>secundarias</b> son estudios posteriores. Hay que preguntarse quién las escribió, cuándo y con qué intención. El tiempo histórico se mide en <b>siglos</b>, que se escriben en números romanos: el año 711 pertenece al siglo VIII.</p>
<div class="box trap"><b>Cuidado</b> El año 476 es del siglo V, no del IV: siglo = centenas + 1.</div>'''),
    ],
    reel='gh2-t1-germanicos', sim=('edades', 'Ordena la Alta Edad Media', 'Coloca los hechos desde el más antiguo al más reciente.'),
    ejemplos=[
        dict(t='Siglos', enun='¿A qué siglo pertenecen los años 476, 711 y 1266?',
             sol='<p>Centenas + 1, en números romanos.</p><p class="sol-ok">Siglo V, siglo VIII y siglo XIII.</p>'),
        dict(t='Causas', enun='Explica dos causas de la caída del Imperio romano de Occidente.',
             sol='<p>Internas y externas.</p><p class="sol-ok">La crisis económica y política interna, y la presión e invasión de los pueblos germánicos.</p>'),
        dict(t='Fuente', enun='El pacto de Teodomiro se conserva en copias de autores árabes posteriores. ¿Es una fuente primaria o secundaria? ¿Qué precauciones tomarías?',
             sol='<p>Piensa en quién la copió y cuándo.</p><p class="sol-ok">Es el texto de un pacto de la época transmitido en copias posteriores: conviene comparar varias versiones y tener en cuenta posibles cambios del copista.</p>'),
    ],
    test=[
        dict(q='La Edad Media empieza convencionalmente en…', o=[
            ('476', True, 'Fin del Imperio romano de Occidente.'),
            ('711', False, 'Llegada del islam a la península.'),
            ('1492', False, 'Es el final.'),
            ('395', False, 'División del Imperio.')]),
        dict(q='La capital del reino visigodo fue…', o=[
            ('Toledo', True, 'Desde el siglo VI.'),
            ('Córdoba', False, 'Capital omeya.'),
            ('Murcia', False, 'Fundada después.'),
            ('Mérida', False, 'Fue capital romana de Lusitania.')]),
        dict(q='Recaredo se convirtió al catolicismo en…', o=[
            ('589', True, 'III Concilio de Toledo.'),
            ('711', False, 'No.'),
            ('476', False, 'No.'),
            ('1212', False, 'No.')]),
        dict(q='Tudmir debe su nombre a…', o=[
            ('Teodomiro', True, 'Noble visigodo que pactó en 713.'),
            ('un califa', False, 'No.'),
            ('Alfonso X', False, 'No.'),
            ('un río', False, 'No.')]),
    ],
    trucos=['Siglo = centenas + 1.', '476, 589, 711: las tres fechas visigodas clave.', 'Primaria = de la época; secundaria = estudio posterior.'],
    errores=['Pensar que Roma cayó de golpe.', 'Confundir el siglo de un año.', 'Creer que el Imperio de Oriente cayó en 476.'],
    videos=[('uAPL_4DhSgg', 'Caída del Imperio romano y el Imperio bizantino (2.º ESO)', 'leccionesdehistoria')],
    mas=r'''<p>Busca información sobre el Tolmo de Minateda (Hellín) o sobre Begastri (Cehegín), ciudades de época visigoda cercanas, y escribe qué nos cuentan de la vida en esa época.</p>''',
)
