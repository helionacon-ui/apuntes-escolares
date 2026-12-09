from svgs import *
from ._fig import tabla


def columna(x, orden, c):
    """Columna esquemática de un orden griego, base en y=230."""
    b = ''
    alto = {'Dórico': 150, 'Jónico': 165, 'Corintio': 172}[orden]
    d = {'Dórico': 30, 'Jónico': 22, 'Corintio': 21}[orden]
    y0 = 230
    if orden != 'Dórico':
        b += f'<rect x="{x - d / 2 - 7}" y="{y0 - 12}" width="{d + 14}" height="12" rx="3" fill="{c}" opacity=".35" stroke="{c}"/>'
        y0 -= 12
    top = 230 - alto
    b += f'<polygon points="{x - d / 2},{y0} {x + d / 2},{y0} {x + d / 2 - 3},{top + 22} {x - d / 2 + 3},{top + 22}" fill="{c}" opacity=".18" stroke="{c}"/>'
    for k in (-1, 0, 1):
        b += line(x + k * d / 5, y0, x + k * d / 5 * .85, top + 22, c, .8)
    if orden == 'Dórico':
        b += f'<path d="M{x - d / 2 - 3},{top + 22} Q{x},{top + 8} {x + d / 2 + 3},{top + 22} Z" fill="{c}" opacity=".35" stroke="{c}"/>'
        b += f'<rect x="{x - d / 2 - 8}" y="{top + 2}" width="{d + 16}" height="10" fill="{c}" opacity=".45" stroke="{c}"/>'
    elif orden == 'Jónico':
        b += f'<rect x="{x - d / 2 - 10}" y="{top + 8}" width="{d + 20}" height="12" fill="{c}" opacity=".3" stroke="{c}"/>'
        for s in (-1, 1):
            b += f'<circle cx="{x + s * (d / 2 + 8)}" cy="{top + 19}" r="7" fill="none" stroke="{c}" stroke-width="2"/><circle cx="{x + s * (d / 2 + 8)}" cy="{top + 19}" r="2.5" fill="{c}"/>'
    else:
        for k in range(3):
            yy = top + 22 - k * 8
            for s in (-1, 0, 1):
                b += f'<path d="M{x + s * 9 - 6},{yy} Q{x + s * 9},{yy - 14} {x + s * 9 + 6},{yy}" fill="{c}" opacity=".35" stroke="{c}"/>'
        b += f'<rect x="{x - d / 2 - 9}" y="{top - 6}" width="{d + 18}" height="7" fill="{c}" opacity=".45" stroke="{c}"/>'
    return b


def figs():
    b = ''
    for k, (o, c, nota) in enumerate([('Dórico', AC, 'sin basa · equino'), ('Jónico', C2, 'basa · volutas'), ('Corintio', C3, 'hojas de acanto')]):
        x = 80 + k * 150
        b += columna(x, o, c) + txt(x, 255, o, c, 13, 'middle', True) + txt(x, 272, nota, MU, 11)
    f1 = svg(450, 284, b, 'Los tres órdenes griegos')
    # planta de templo períptero
    b = f'<rect x="60" y="40" width="340" height="140" rx="2" fill="none" stroke="{MU}" stroke-dasharray="3 3"/>'
    b += f'<rect x="100" y="70" width="260" height="80" fill="{AC}" opacity=".12" stroke="{AC}"/>'
    b += line(150, 70, 150, 150, AC, 2) + line(290, 70, 290, 150, AC, 2)
    for i in range(8):
        x = 75 + i * 44.3
        b += f'<circle cx="{x:.1f}" cy="52" r="5" fill="{C4}"/><circle cx="{x:.1f}" cy="168" r="5" fill="{C4}"/>'
    for j in range(1, 5):
        y = 52 + j * 23.2
        b += f'<circle cx="75" cy="{y:.1f}" r="5" fill="{C4}"/><circle cx="385" cy="{y:.1f}" r="5" fill="{C4}"/>'
    b += txt(125, 114, 'pronaos', AC, 11.5) + txt(220, 114, 'naos (cella)', AC, 12, 'middle', True) + txt(325, 114, 'opistodomos', AC, 11.5)
    b += txt(230, 30, 'peristilo: columnas alrededor (períptero)', C4, 11.5) + txt(230, 200, 'escalinata: estilóbato de tres gradas', MU, 11)
    f2 = svg(460, 212, b, 'Planta de un templo griego períptero')
    return [('Los órdenes', f1, 'Cada orden es un sistema de proporciones y adornos: del dórico, robusto, al corintio, el más esbelto.'),
            ('La planta del templo', f2, 'El templo era la casa del dios: la estatua estaba en la naos; los fieles quedaban fuera.')]


T = dict(
    n=2, id='grecia', titulo='El arte griego', bloque='Las raíces del arte europeo', saberes=['B1', 'A1'],
    objetivo='Explicar los rasgos de la arquitectura griega y sus órdenes, analizar el templo y el teatro, y comentar la evolución de la escultura del periodo arcaico al helenístico.',
    flash=[
        'Arte al servicio de la polis y de los dioses, con ideal de belleza basado en la proporción, la armonía y el antropocentrismo.',
        'Arquitectura adintelada en piedra (mármol): órdenes dórico, jónico y corintio; correcciones ópticas.',
        'Templo: casa del dios (naos con la estatua); el Partenón (447-432 a. C.) de Ictino y Calícrates, con Fidias.',
        'Escultura: arcaica (kurós, sonrisa arcaica), clásica (Mirón, Policleto y el canon, Fidias), siglo IV (Praxíteles, Lisipo), helenística (Laocoonte).',
        'Contrapposto: el peso en una pierna crea una curva del cuerpo natural y equilibrada.',
    ],
    cero=[
        'Los griegos pensaban que la belleza era cuestión de números: las partes deben guardar proporción con el todo.',
        'Un templo griego no es una iglesia: los fieles no entraban; las ceremonias se hacían fuera, ante el altar.',
        'La escultura griega pasa de figuras rígidas a cuerpos en movimiento en solo tres siglos.',
    ],
    fondo=[
        ('La arquitectura y los órdenes', r'''<p>La arquitectura griega es <b>adintelada</b>: vigas de piedra horizontales sobre columnas. Busca la <b>armonía</b> mediante un <b>módulo</b> (el radio de la columna) que fija las proporciones. Se organiza en <b>órdenes</b>: el <b>dórico</b>, sin basa, fuste con estrías de arista viva y capitel de equino y ábaco; friso con <b>triglifos y metopas</b>. El <b>jónico</b>, más esbelto, con basa, capitel de <b>volutas</b> y friso corrido. El <b>corintio</b>, variante del jónico con capitel de <b>hojas de acanto</b>, más usado después por Roma. Los arquitectos aplicaron <b>correcciones ópticas</b> (curvatura del estilóbato, ligero abultamiento del fuste o <b>éntasis</b>, columnas de esquina más gruesas) para que el edificio pareciera perfecto a la vista.</p>'''),
        ('El templo y la Acrópolis', r'''<p>El <b>templo</b> se levanta sobre un basamento escalonado (crepidoma, con el estilóbato arriba). En su interior la <b>naos</b> guardaba la estatua del dios; delante está el <b>pronaos</b> y detrás el <b>opistodomos</b> (tesoro). Según la colocación de las columnas, puede ser próstilo, anfipróstilo, <b>períptero</b> (rodeado de columnas) o díptero. En los frontones y frisos se colocaban relieves. La <b>Acrópolis de Atenas</b>, reconstruida por Pericles tras las guerras médicas, reúne el <b>Partenón</b> (dórico con elementos jónicos, 447-432 a. C.), el Erecteion (jónico, con la tribuna de las <b>cariátides</b>), los Propileos y el templo de Atenea Niké. También destacan el <b>teatro</b> (Epidauro, con graderío semicircular aprovechando una ladera, orquestra circular y escena).</p>'''),
        ('La escultura: de lo arcaico a lo clásico', r'''<p>En el periodo <b>arcaico</b> (siglos VII-VI a. C.) dominan los <b>kurós</b> (jóvenes desnudos) y las <b>korés</b> (muchachas vestidas): frontales, rígidos, con la <b>sonrisa arcaica</b>, influidos por Egipto. En el estilo <b>severo</b> y el <b>clásico</b> (siglo V) llega el naturalismo y el <b>contrapposto</b>: el peso descansa en una pierna, la cadera y los hombros se compensan. <b>Mirón</b> estudió el movimiento (<i>Discóbolo</i>, bronce conocido por copias romanas). <b>Policleto</b> fijó un <b>canon</b> de siete cabezas en el <i>Doríforo</i>. <b>Fidias</b> dirigió la decoración del Partenón con sus «paños mojados» y la serenidad idealizada.</p>'''),
        ('Del siglo IV al helenismo', r'''<p>En el siglo <b>IV a. C.</b> la escultura se humaniza: <b>Praxíteles</b> crea figuras de curva sinuosa («curva praxiteliana») y aire melancólico (<i>Hermes con Dioniso niño</i>, <i>Afrodita de Cnido</i>, primer gran desnudo femenino); <b>Escopas</b> expresa el pathos (emociones intensas); <b>Lisipo</b> alarga el canon a <b>ocho cabezas</b> y abre la figura al espacio (<i>Apoxiómeno</i>). En el periodo <b>helenístico</b> (desde Alejandro Magno, 323-31 a. C.) el arte se extiende por Oriente, busca el dramatismo, el movimiento y la variedad de temas (niños, ancianos, dolor): <i>Laocoonte y sus hijos</i>, <i>Victoria de Samotracia</i>, el <i>Altar de Pérgamo</i>.</p>
<div class="box trap"><b>Cuidado</b> Muchas esculturas griegas en bronce solo se conocen por copias romanas en mármol: dilo en el comentario.</div>'''),
    ],
    reel='a-t2-grecia', sim=('ordenes', 'Los órdenes griegos', 'Elige un orden y observa cómo cambian la columna, el capitel y las proporciones. Comprueba con el módulo cuánto mide la columna.'),
    ejemplos=[
        dict(t='Partenón', enun=r'''<p>Comenta brevemente el Partenón: tipo de templo, orden y significado.</p>''',
             sol=r'''<p><b>Catalogación</b>: Partenón, Acrópolis de Atenas, 447-432 a. C., arquitectos Ictino y Calícrates; decoración escultórica dirigida por Fidias. <b>Análisis</b>: templo <b>dórico, períptero, octástilo</b> (8 columnas en la fachada y 17 en los lados), en mármol del Pentélico; incorpora rasgos jónicos (friso corrido en la naos, columnas jónicas en el opistodomos) y <b>correcciones ópticas</b>. <b>Significado</b>: dedicado a Atenea Parthenos; frontones con el nacimiento de Atenea y su disputa con Poseidón; friso de las Panateneas. <b>Contexto</b>: obra de la Atenas de Pericles tras las guerras médicas, símbolo del poder y la cultura de la ciudad.</p>'''),
        dict(t='Doríforo', enun=r'''<p>¿Qué es el canon de Policleto y cómo se aplica en el <i>Doríforo</i>?</p>''',
             sol=r'''<p>El <b>canon</b> es un sistema de proporciones ideales: la figura mide <b>siete cabezas</b> y cada parte guarda relación con las demás. El <i>Doríforo</i> (portador de lanza, hacia 440 a. C., conocido por copias romanas) muestra además el <b>contrapposto</b>: apoya el peso en la pierna derecha, la izquierda se retrasa; la cadera y los hombros se inclinan en sentidos opuestos, creando un equilibrio natural (quiasmo). Es una síntesis de naturalismo e idealización clásica.</p>'''),
        dict(t='Helenismo', enun=r'''<p>Compara el <i>Doríforo</i> con el <i>Laocoonte</i>.</p>''',
             sol=r'''<p>El <i>Doríforo</i> (clásico, siglo V a. C.) es <b>sereno</b>, de composición cerrada, figura aislada, rostro sin emoción, belleza ideal basada en el canon. El <i>Laocoonte</i> (helenístico, siglos II-I a. C., escuela de Rodas) es <b>dramático</b>: grupo de tres figuras en composición <b>abierta y en diagonal</b>, musculatura tensa, rostro de dolor (<b>pathos</b>) y movimiento violento. El cambio refleja el paso de la polis clásica, que busca el equilibrio, a los reinos helenísticos, que valoran la expresión y el virtuosismo. El <i>Laocoonte</i>, descubierto en Roma en 1506, impresionó a Miguel Ángel.</p>'''),
    ],
    test=[
        dict(q='El orden sin basa es el…', o=[
            ('Dórico', True, 'Apoya directamente en el estilóbato.'),
            ('Jónico', False, 'Tiene basa.'),
            ('Corintio', False, 'Tiene basa.'),
            ('Toscano', False, 'Es romano y tiene basa.')]),
        dict(q='El canon de Lisipo mide…', o=[
            ('Ocho cabezas', True, 'Más esbelto que el de Policleto.'),
            ('Siete cabezas', False, 'Es el de Policleto.'),
            ('Seis cabezas', False, 'No.'),
            ('Diez cabezas', False, 'No.')]),
        dict(q='El contrapposto consiste en…', o=[
            ('Cargar el peso en una pierna y compensar caderas y hombros', True, 'Naturalidad y equilibrio.'),
            ('Una postura frontal y rígida', False, 'Es lo arcaico.'),
            ('Un grupo de figuras en diagonal', False, 'Es una composición.'),
            ('Policromar la escultura', False, 'No.')]),
        dict(q='En la naos del templo griego estaba…', o=[
            ('La estatua del dios', True, 'Era su casa.'),
            ('El altar de los sacrificios', False, 'Estaba fuera.'),
            ('El público', False, 'Los fieles no entraban.'),
            ('El tesoro', False, 'Estaba en el opistodomos.')]),
    ],
    trucos=['Para identificar el orden, mira el capitel: equino (dórico), volutas (jónico), acanto (corintio).', 'Cronología de la escultura: arcaico (rígido) → clásico (equilibrio) → s. IV (gracia) → helenístico (drama).', 'Cita siempre que muchos bronces son copias romanas.'],
    errores=['Decir que los fieles entraban al templo.', 'Atribuir el Discóbolo a Policleto (es de Mirón).', 'Confundir el periodo helenístico con el clásico.'],
    videos=[('CdgwZzH6R5o', 'La escultura griega: Policleto, Fidias, Praxíteles, Escopas y Lisipo', 'Carmen Plutón · Profe online')],
    mas=r'''<p>El <a href="https://www.man.es/" rel="noopener" target="_blank">Museo Arqueológico Nacional</a> conserva cerámica y escultura griega. Busca una pieza y explica a qué periodo pertenece por sus rasgos.</p>''',
)
