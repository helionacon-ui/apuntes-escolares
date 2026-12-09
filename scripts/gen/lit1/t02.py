from svgs import *
from ._fig import tabla


def figs():
    p = Plot(420, 230, (0, 10), (0, 5), pad=30)
    pts = [(1.2, 1.0), (3.2, 2.4), (5, 4.2), (6.8, 2.4), (8.8, 1.0)]
    for a, b in zip(pts, pts[1:]):
        p.seg(a[0], a[1], b[0], b[1], AC, 3)
    for (x, y), t, dx, dy, an in zip(pts, ['Exposición', 'Nudo', 'Clímax', 'Caída', 'Desenlace'], [0, -10, 0, 10, 0], [22, 4, -10, 4, 22], ['middle', 'end', 'middle', 'start', 'middle']):
        p.dot(x, y, C4, 5, t, dx, dy, an, 12)
    f1 = p.render('Estructura de la tragedia')
    rows = [('Hybris', 'desmesura: el héroe se cree por encima de los límites', AC), ('Hamartía', 'error o fallo trágico del protagonista', C2),
            ('Peripecia', 'giro de la fortuna, de la dicha a la desgracia', C3), ('Anagnórisis', 'reconocimiento: el héroe descubre la verdad', C4),
            ('Catarsis', 'purificación del espectador por compasión y temor', C5), ('Coro', 'comenta la acción y expresa la voz de la ciudad', C6)]
    f2 = tabla(rows, x2=120, size=12, label='Conceptos de la tragedia')
    return [('Estructura dramática', f1, 'La tensión sube hasta un punto culminante y luego cae hacia el desenlace.'),
            ('Conceptos clave', f2, 'Aristóteles definió estos conceptos en su Poética, el primer tratado de teoría literaria conservado.')]


T = dict(
    n=2, id='tragedia', titulo='El teatro griego: tragedia y comedia', bloque='Antigüedad', saberes=['B2', 'C1'],
    objetivo='Explicar el origen y la representación del teatro griego, analizar la estructura y los conceptos de la tragedia con obras de Esquilo, Sófocles y Eurípides, conocer la comedia de Aristófanes y valorar la pervivencia de los mitos trágicos.',
    flash=[
        'El teatro nace en Atenas en las fiestas de Dioniso (s. VI-V a. C.).',
        'Tragedia: héroe que cae por su error o su desmesura; final desgraciado.',
        'Esquilo (Orestíada), Sófocles (Edipo rey, Antígona), Eurípides (Medea).',
        'Conceptos: hybris, hamartía, peripecia, anagnórisis, catarsis.',
        'Comedia: Aristófanes, sátira política y fantasía.',
    ],
    cero=[
        'Hace 2500 años los atenienses iban al teatro como una fiesta de toda la ciudad.',
        'Las tragedias plantean dilemas que siguen siendo actuales.',
        'Muchas palabras de teatro son griegas: escena, drama, coro, protagonista.',
    ],
    fondo=[
        ('Origen y representación', r'''<p>El teatro surgió en <b>Atenas</b> a partir de los coros que cantaban en honor de <b>Dioniso</b>. En las <b>Grandes Dionisias</b> varios autores competían con tres tragedias y un drama satírico ante miles de ciudadanos. El edificio tenía <b>gradas</b> (theatron) excavadas en una ladera, una <b>orquestra</b> circular para el coro y una <b>skené</b> al fondo. Actuaban solo hombres, con <b>máscaras</b>; al principio un actor y el coro; Esquilo añadió el segundo y Sófocles el tercero.</p>'''),
        ('La tragedia', r'''<p>La tragedia presenta a un héroe de alta condición que pasa de la dicha a la desgracia. Según la <b>Poética</b> de Aristóteles, la caída se debe a una <b>hamartía</b> (error) y, a menudo, a la <b>hybris</b> (desmesura); la acción incluye <b>peripecia</b> (giro de fortuna) y <b>anagnórisis</b> (reconocimiento), y provoca en el público compasión y temor que producen una <b>catarsis</b>. Formalmente alterna partes dialogadas (episodios) y cantos del <b>coro</b> (estásimos), entre un prólogo y un éxodo.</p>'''),
        ('Esquilo, Sófocles y Eurípides', r'''<p><b>Esquilo</b> escribió la <b>Orestíada</b>, única trilogía conservada: el asesinato de Agamenón y la venganza de su hijo Orestes, que termina con la fundación de un tribunal en Atenas (la justicia sustituye a la venganza). <b>Sófocles</b> creó personajes complejos: en <b>Edipo rey</b>, el rey investiga una peste y descubre que él mismo es el culpable que busca; en <b>Antígona</b>, la protagonista desobedece la orden del rey Creonte para enterrar a su hermano, enfrentando la ley de la ciudad y la ley moral. <b>Eurípides</b> llevó a escena pasiones extremas y personajes femeninos poderosos, como <b>Medea</b>, abandonada por Jasón.</p>
<div class="box trap"><b>Cuidado</b> En la tragedia griega las muertes no suelen verse en escena: las cuenta un mensajero.</div>'''),
        ('La comedia', r'''<p>La <b>comedia antigua</b> de <b>Aristófanes</b> mezclaba fantasía, crítica política y humor grosero: en <b>Lisístrata</b>, las mujeres de Grecia hacen una huelga para obligar a los hombres a firmar la paz; en <b>Las nubes</b>, se burla de Sócrates y de los sofistas. Más tarde, la <b>comedia nueva</b> de Menandro trató enredos familiares y amorosos, y a través de los romanos Plauto y Terencio influyó en toda la comedia europea.</p>'''),
    ],
    reel='lit1-t2-tragedia', sim=('tragedia', 'Laboratorio de tragedia', 'Elige una tragedia y descubre su conflicto, su hybris, su anagnórisis y su pervivencia. Después, identifica conceptos en situaciones nuevas.'),
    ejemplos=[
        dict(t='Anagnórisis', enun=r'''<p>¿Cuál es la anagnórisis de Edipo rey?</p>''',
             sol=r'''<p>El momento en que Edipo <b>descubre</b> que el hombre que mató en un cruce de caminos era su padre, Layo, y que su esposa Yocasta es su madre. La investigación que él mismo impulsó lo lleva a reconocerse culpable: es a la vez peripecia y anagnórisis.</p>'''),
        dict(t='Conflicto', enun=r'''<p>Explica el conflicto de Antígona y por qué sigue siendo actual.</p>''',
             sol=r'''<p>Se enfrentan la <b>ley de la ciudad</b> (Creonte prohíbe enterrar a Polinices, traidor) y la <b>ley moral o divina</b> (Antígona cree que todo muerto merece sepultura). Plantea preguntas actuales: ¿hay que obedecer una ley injusta?, ¿dónde están los límites del poder? Por eso se sigue representando y adaptando.</p>'''),
        dict(t='Comedia y tragedia', enun=r'''<p>Señala dos diferencias entre la tragedia y la comedia griegas.</p>''',
             sol=r'''<p>1) <b>Personajes</b>: la tragedia trata de héroes y reyes míticos; la comedia, de ciudadanos corrientes o caricaturas de personas reales. 2) <b>Final y efecto</b>: la tragedia acaba en desgracia y busca la catarsis; la comedia acaba bien y busca la risa y la crítica.</p>'''),
    ],
    test=[
        dict(q='El teatro griego nació en las fiestas de…', o=[
            ('Dioniso', True, 'Las Dionisias.'),
            ('Atenea', False, 'No.'),
            ('Zeus', False, 'No.'),
            ('Apolo', False, 'No.')]),
        dict(q='La anagnórisis es…', o=[
            ('El reconocimiento de la verdad', True, 'Como en Edipo rey.'),
            ('La desmesura', False, 'Eso es la hybris.'),
            ('La purificación del público', False, 'Eso es la catarsis.'),
            ('El canto del coro', False, 'No.')]),
        dict(q='Antígona es obra de…', o=[
            ('Sófocles', True, 'También Edipo rey.'),
            ('Esquilo', False, 'Escribió la Orestíada.'),
            ('Eurípides', False, 'Escribió Medea.'),
            ('Aristófanes', False, 'Era comediógrafo.')]),
        dict(q='En el teatro griego actuaban…', o=[
            ('Solo hombres, con máscara', True, 'También en papeles femeninos.'),
            ('Hombres y mujeres', False, 'No.'),
            ('Solo el coro', False, 'Había actores.'),
            ('Esclavos', False, 'No.')]),
    ],
    trucos=['Edipo = anagnórisis; Antígona = conflicto de leyes; Medea = pasión.', 'Aprende los conceptos con un ejemplo de cada uno.', 'Busca el mito detrás de cada tragedia.'],
    errores=['Confundir catarsis (efecto en el público) con anagnórisis (descubrimiento del personaje).', 'Atribuir Antígona a Esquilo.', 'Pensar que las muertes se veían en escena.'],
    videos=[('f7Zn3fauXSw', '«Antígona» de Sófocles: introducción a la tragedia griega', 'Raíces de Europa'), ('ADZiHFR5Irw', 'Tragedia griega: introducción y definición', 'Analía Sapere')],
    mas=r'''<p>Lee Antígona en una traducción actual y debate en clase: ¿quién tiene razón, Antígona o Creonte? Busca adaptaciones modernas de la obra.</p>''',
)
