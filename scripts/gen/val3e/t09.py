from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Escuchar', ['cada parte', 'habla'], C2), ('Entender', ['qué', 'necesita'], C3), ('Proponer', ['opciones', 'entre ambos'], C6), ('Acordar', ['y revisar', 'después'], AC)],
               label='Pasos de la mediación', bw=104)
    rows = [('Acoso escolar', 'agresión repetida, desequilibrio de poder, intención de dañar', C4), ('Tipos', 'físico, verbal, social (excluir), ciberacoso', C5),
            ('Víctima', 'contarlo no es «chivarse»', C2), ('Testigos', 'su papel es decisivo: apoyar y avisar', C6), ('Agresor', 'también necesita ayuda para cambiar', C3),
            ('Ayuda', 'tutor, orientación; teléfono 116 111 de ayuda a la infancia', AC)]
    f2 = tabla(rows, x2=120, size=12.5, label='El acoso escolar')
    return [('Resolver sin violencia', f1, 'La mediación busca que ganen las dos partes: no hay vencedor ni vencido.'),
            ('Romper el silencio', f2, 'Un conflicto puntual no es acoso; el acoso es repetido y con abuso de poder.')]


T = dict(
    n=9, id='convivencia', titulo='Convivencia y conflictos', bloque='Sociedad, justicia y democracia', saberes=['B5'],
    objetivo='Entender el conflicto como parte de la convivencia, aplicar estrategias pacíficas como la negociación y la mediación, distinguir un conflicto del acoso escolar y saber actuar como víctima o testigo.',
    flash=[
        'Conflicto: choque de intereses o necesidades; es normal en la convivencia.',
        'Formas de resolverlo: evitar, imponerse, ceder, negociar, mediar.',
        'Mediación: una tercera persona neutral ayuda a llegar a un acuerdo.',
        'Acoso escolar: repetido, con desequilibrio de poder e intención de dañar.',
        'Testigos activos: no reírse, apoyar a la víctima y avisar.',
    ],
    cero=[
        'Discutir no es malo; hacer daño sí.',
        'Escuchar es la mitad de la solución.',
        'El acoso se para cuando el grupo deja de mirar hacia otro lado.',
    ],
    fondo=[
        ('El conflicto', r'''<p>Un <b>conflicto</b> surge cuando dos personas o grupos tienen intereses o necesidades distintos. Bien gestionado, ayuda a crecer. Podemos <b>evitarlo</b>, <b>imponernos</b> (yo gano, tú pierdes), <b>ceder</b>, o <b>negociar</b> hasta encontrar una solución en la que ganen ambos. Para negociar hay que separar a la persona del problema, hablar de necesidades y no de posiciones, y buscar opciones creativas.</p>'''),
        ('La mediación', r'''<p>En la <b>mediación</b>, una tercera persona neutral (en muchos institutos, alumnado formado como mediador) ayuda a que las partes se escuchen y lleguen a un acuerdo. El mediador no decide ni juzga: guía el diálogo. Es voluntaria y confidencial. Funciona muy bien en conflictos entre iguales, pero <b>no en el acoso</b>, porque las partes no están en igualdad.</p>'''),
        ('El acoso escolar', r'''<p>Hay <b>acoso</b> cuando un alumno o grupo agrede de forma <b>repetida</b> a otro que no puede defenderse, con intención de hacerle daño: golpes, insultos, motes, exclusión, rumores o ciberacoso. Las consecuencias pueden ser muy graves: ansiedad, fracaso escolar, depresión. La víctima debe saber que <b>contarlo no es chivarse</b>. Los <b>testigos</b> son decisivos. Los centros tienen un protocolo de actuación y existe el teléfono de ayuda a la infancia y la adolescencia <b>116 111</b>.</p>
<div class="box trap"><b>Cuidado</b> «Son cosas de niños» es una frase que ha ocultado mucho sufrimiento.</div>'''),
    ],
    reel='val3-t9-convivencia', sim=('mediacion', 'Simulador de mediación', 'Elige un conflicto y, en cada paso, la frase que ayudaría a resolverlo: verás si acercas o alejas el acuerdo.'),
    ejemplos=[
        dict(t='¿Acoso o conflicto?', enun='Dos amigos discuten un día por un partido y se insultan. ¿Es acoso?',
             sol='<p>Repetición y desequilibrio.</p><p class="sol-ok">No: es un conflicto puntual entre iguales (aunque insultar está mal). Sería acoso si fuera repetido y uno no pudiera defenderse.</p>'),
        dict(t='Negociar', enun='Tu hermana y tú queréis usar el ordenador a la misma hora. Propón una solución en la que ganéis ambos.',
             sol='<p>Necesidades, no posiciones.</p><p class="sol-ok">Ver qué necesita cada uno (entregar un trabajo, jugar) y repartir el tiempo según la urgencia, o hacer el trabajo en el instituto.</p>'),
        dict(t='Testigo', enun='Ves que cada día dejan solo a un compañero en el recreo y se ríen de él. ¿Qué puedes hacer?',
             sol='<p>Pasar de espectador a testigo activo.</p><p class="sol-ok">No reírte, acercarte e invitarle a tu grupo y contárselo al tutor o a orientación.</p>'),
    ],
    test=[
        dict(q='En la mediación, el mediador…', o=[
            ('ayuda a dialogar sin decidir por las partes', True, 'Es neutral.'),
            ('impone la solución', False, 'Eso sería arbitraje.'),
            ('castiga al culpable', False, 'No.'),
            ('defiende a uno', False, 'Es neutral.')]),
        dict(q='Es un rasgo del acoso escolar…', o=[
            ('la repetición en el tiempo', True, 'Junto al desequilibrio de poder.'),
            ('una discusión puntual', False, 'Es un conflicto.'),
            ('una broma entre iguales', False, 'No.'),
            ('un desacuerdo de opiniones', False, 'No.')]),
        dict(q='Negociar busca…', o=[
            ('que ganen las dos partes', True, 'Gano-ganas.'),
            ('que gane el más fuerte', False, 'Eso es imponerse.'),
            ('evitar hablar', False, 'No.'),
            ('ceder siempre', False, 'No.')]),
        dict(q='El teléfono de ayuda a la infancia y la adolescencia es…', o=[
            ('116 111', True, 'Gratuito.'),
            ('016', False, 'Violencia de género.'),
            ('112', False, 'Emergencias generales.'),
            ('091', False, 'Policía Nacional.')]),
    ],
    trucos=['Conflicto sí, violencia no.', 'Acoso = repetido + desequilibrio + intención.', 'Testigo activo: no me río, apoyo, aviso.'],
    errores=['Pensar que contar el acoso es chivarse.', 'Usar la mediación en casos de acoso.', 'Creer que el que calla no participa.'],
    videos=[('egdTzYCrul4', 'Mediación escolar: resolver conflictos', 'educacciontv')],
    mas=r'''<p>Pregunta en tu instituto si hay un equipo de mediación o de alumnado ayudante. Si no lo hay, redacta con tu clase una propuesta para crearlo.</p>''',
)
