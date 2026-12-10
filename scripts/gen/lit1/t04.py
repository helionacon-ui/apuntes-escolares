from svgs import *
from ._fig import tabla, rejilla


def figs():
    cab = ['Versos', 'Rima', 'Función']
    filas = [('1.º cuarteto', ['4', 'ABBA', 'plantea el tema']), ('2.º cuarteto', ['4', 'ABBA', 'lo desarrolla']), ('1.º terceto', ['3', 'CDE', 'giro o reflexión']),
             ('2.º terceto', ['3', 'CDE', 'cierre o sorpresa'])]
    f1 = rejilla(cab, filas, w0=90, cw=106, rh=24, size=12, label='El soneto petrarquista')
    rows = [('Humanismo', 'vuelta a los clásicos grecolatinos; confianza en el ser humano', AC), ('Petrarca', 'Cancionero: el amor por Laura, el tiempo, la contradicción', C2),
            ('Ariosto', 'Orlando furioso: caballería con ironía y fantasía', C3), ('Rabelais', 'Gargantúa y Pantagruel: humor desmesurado y crítica', C4),
            ('Montaigne', 'Ensayos: pensar en voz alta sobre uno mismo', C5), ('Cervantes', 'el Quijote como cierre y parodia de la caballería', C6)]
    f2 = tabla(rows, x2=120, size=12, label='Renacimiento europeo')
    return [('El soneto', f1, 'Catorce versos endecasílabos: dos cuartetos y dos tercetos. Viajó de Italia a toda Europa.'),
            ('El Renacimiento', f2, 'El ser humano pasa al centro: se valoran la razón, la belleza y la experiencia individual.')]


T = dict(
    n=4, id='renacimiento', titulo='El Renacimiento: Petrarca, el soneto y el ensayo', bloque='Renacimiento', saberes=['B3', 'B5', 'C1'],
    objetivo='Explicar el humanismo y el Renacimiento, analizar el Cancionero de Petrarca y la forma del soneto, conocer la narrativa renacentista y el nacimiento del ensayo con Montaigne, y rastrear la expansión del petrarquismo por Europa.',
    flash=[
        'Humanismo: estudio de los clásicos y confianza en el ser humano (s. XIV-XVI).',
        'Petrarca, Cancionero: amor por Laura, contradicciones del amor, paso del tiempo.',
        'Soneto: 14 endecasílabos, ABBA ABBA CDE CDE (o CDC DCD).',
        'Narrativa: Ariosto, Rabelais; Cervantes como culminación.',
        'Montaigne inventa el ensayo: reflexión personal en prosa.',
    ],
    cero=[
        'En el Renacimiento Europa redescubre a los autores griegos y latinos.',
        'El soneto es una forma de poema de catorce versos que todavía se escribe.',
        'El ensayo nació como «probar» a pensar sobre cualquier tema.',
    ],
    fondo=[
        ('Humanismo y Renacimiento', r'''<p>Desde la Italia del siglo XIV, los <b>humanistas</b> buscaron y estudiaron manuscritos griegos y latinos y pusieron al <b>ser humano</b> en el centro del conocimiento (antropocentrismo). La <b>imprenta</b> (hacia 1450) difundió los libros como nunca antes. El arte y la literatura buscaron la armonía, el equilibrio y la imitación de la naturaleza y de los clásicos. Los temas preferidos fueron el <b>amor</b> idealizado, la <b>naturaleza</b> como lugar ameno, la <b>mitología</b> y la reflexión sobre el <b>tiempo</b> (carpe diem).</p>'''),
        ('Petrarca y el Cancionero', r'''<p><b>Francesco Petrarca</b> (1304-1374) escribió en italiano el <b>Cancionero</b>, más de trescientos poemas, sobre todo sonetos, inspirados en su amor por <b>Laura</b>, antes y después de la muerte de ella. Su novedad fue la <b>introspección</b>: el poeta analiza sus contradicciones (arde y se hiela, desea y rechaza), mediante <b>antítesis</b> y paradojas, y convierte el amor en una experiencia interior. Su modelo, el <b>petrarquismo</b>, llegó a Garcilaso en España, a Ronsard en Francia y a Shakespeare en Inglaterra.</p>'''),
        ('El soneto', r'''<p>El <b>soneto</b> tiene <b>catorce versos endecasílabos</b> distribuidos en dos <b>cuartetos</b> (rima ABBA ABBA) y dos <b>tercetos</b> (CDE CDE, CDC DCD u otras combinaciones). Su estructura invita a un razonamiento: los cuartetos plantean y desarrollan una idea y los tercetos dan un giro o una conclusión. En Inglaterra se adaptó en tres cuartetos y un pareado final (soneto isabelino o shakespeariano).</p>
<div class="box trap"><b>Cuidado</b> En el soneto isabelino la rima es ABAB CDCD EFEF GG: no confundirlo con el petrarquista.</div>'''),
        ('Narrativa y ensayo', r'''<p><b>Ariosto</b> escribió el <b>Orlando furioso</b>, una epopeya caballeresca llena de magia e ironía. <b>Rabelais</b>, en Francia, creó con <b>Gargantúa y Pantagruel</b> una sátira desbordante de gigantes glotones y sabios. <b>Montaigne</b> inventó el <b>ensayo</b>: en sus <b>Ensayos</b> (1580) reflexiona libremente, en primera persona, sobre la amistad, la muerte, la educación o las costumbres de otros pueblos, convencido de que examinarse a uno mismo ayuda a entender a todos. Cervantes, ya a comienzos del XVII, cerró la época con el Quijote, parodia de los libros de caballerías y primera novela moderna.</p>'''),
    ],
    reel='lit1-t4-renacimiento', sim=('soneto', 'Detective de sonetos', 'Lee el esquema de rimas y decide qué forma es: soneto petrarquista, soneto isabelino u otra estrofa.'),
    ejemplos=[
        dict(t='Identificar la forma', enun=r'''<p>Un poema de 14 versos tiene la rima ABAB CDCD EFEF GG. ¿Qué es?</p>''',
             sol=r'''<p>Un <b>soneto isabelino o shakespeariano</b>: tres cuartetos con rima alterna y un <b>pareado</b> final (GG) que suele resumir o dar un giro a todo el poema.</p>'''),
        dict(t='Antítesis petrarquista', enun=r'''<p>Escribe con tus palabras un verso que exprese las contradicciones del amor al estilo de Petrarca.</p>''',
             sol=r'''<p>Respuesta abierta. Por ejemplo: «quiero huir y a la vez me quedo; tiemblo de frío y estoy ardiendo». Usa <b>antítesis</b> (huir/quedar, frío/ardor) para mostrar un sentimiento dividido, el rasgo más típico del petrarquismo.</p>'''),
        dict(t='El ensayo', enun=r'''<p>¿Por qué se dice que Montaigne es el padre del ensayo?</p>''',
             sol=r'''<p>Porque llamó «ensayos» (intentos, pruebas) a unos textos en prosa en los que <b>reflexiona en primera persona</b>, sin pretender agotar el tema ni seguir un orden fijo, y usando su propia experiencia. Ese tono personal y libre define el género hasta hoy.</p>'''),
    ],
    test=[
        dict(q='El soneto petrarquista tiene…', o=[
            ('Dos cuartetos y dos tercetos', True, '14 versos.'),
            ('Tres cuartetos y un pareado', False, 'Ese es el isabelino.'),
            ('Cuatro tercetos', False, 'No.'),
            ('Siete pareados', False, 'No.')]),
        dict(q='La amada del Cancionero de Petrarca es…', o=[
            ('Laura', True, 'Antes y después de su muerte.'),
            ('Beatriz', False, 'Es la de Dante.'),
            ('Dulcinea', False, 'Es la de don Quijote.'),
            ('Julieta', False, 'Es la de Romeo.')]),
        dict(q='Montaigne es conocido por…', o=[
            ('Crear el ensayo', True, 'Ensayos, 1580.'),
            ('Escribir sonetos a Laura', False, 'Eso es Petrarca.'),
            ('El Orlando furioso', False, 'Es de Ariosto.'),
            ('Gargantúa', False, 'Es de Rabelais.')]),
        dict(q='El humanismo se caracteriza por…', o=[
            ('El estudio de los clásicos y el antropocentrismo', True, 'El ser humano en el centro.'),
            ('El rechazo de la Antigüedad', False, 'Al contrario.'),
            ('La literatura solo religiosa', False, 'No.'),
            ('La épica oral', False, 'No.')]),
    ],
    trucos=['Para un soneto: cuenta versos, marca rimas con letras y busca el giro en los tercetos.', 'Petrarca = introspección y antítesis.', 'Ensayo = yo + reflexión + libertad.'],
    errores=['Llamar soneto a cualquier poema de catorce versos sin mirar la rima.', 'Pensar que el Renacimiento rechaza la religión.', 'Confundir el ensayo con un artículo académico.'],
    videos=[('PfK6JiDRPTU', 'Petrarca: el Cancionero (análisis literario)', 'Crónicas Lunares di Sun (CLdS)')],
    mas=r'''<p>Escribe tu propio soneto sobre un tema actual siguiendo el esquema ABBA ABBA CDE CDE. No hace falta que sea perfecto: intenta que los tercetos den un giro.</p>''',
)
