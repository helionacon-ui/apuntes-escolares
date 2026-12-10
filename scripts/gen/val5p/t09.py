from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Calmarse', ['respirar,', 'esperar'], C2), ('Escuchar', ['cada uno', 'su versión'], AC), ('Necesidades', ['qué necesita', 'cada uno'], C3), ('Acuerdo', ['buscar una', 'solución'], C6)],
               label='Resolver un conflicto', bw=112, gap=20, h=78, size=14)
    rows = [('Es acoso si…', 'se repite, hace daño y hay abuso', C4), ('Si lo sufres', 'cuéntalo: no es culpa tuya', C3), ('Si lo ves', 'no te rías, apoya y avisa', AC), ('Nunca', 'violencia ni insultos', C5)]
    f2 = tabla(rows, x2=150, size=15, label='Acoso escolar')
    return [('Paso a paso', f1, 'Un conflicto bien resuelto puede hacer más fuerte una amistad.'),
            ('No mires a otro lado', f2, 'Los testigos pueden parar el acoso: el silencio lo alimenta.')]


T = dict(
    n=9, id='convivencia', titulo='Convivir y resolver conflictos', bloque='Sociedad, justicia y democracia', saberes=['B5'],
    objetivo='Resolver conflictos de forma pacífica con diálogo y mediación, reconocer el acoso escolar y saber qué hacer si lo sufres o lo ves.',
    flash=[
        'Los conflictos son normales; la violencia, no.',
        'Calmarse, escuchar, pensar qué necesita cada uno y acordar.',
        'Mediación: una tercera persona ayuda a dialogar.',
        'Acoso: daño repetido y abuso de poder.',
        'Si lo ves o lo sufres: cuéntalo a un adulto.',
    ],
    cero=[
        'Dos grupos quieren la pista a la vez: eso es un conflicto.',
        'Hablar por turnos sin interrumpir es la base del diálogo.',
        'Contar un acoso no es «chivarse»: es ayudar.',
    ],
    fondo=[
        ('Los conflictos', r'''<p>Un <b>conflicto</b> aparece cuando dos personas quieren cosas distintas. Es normal y se puede resolver bien: <b>calmarse</b>, <b>escuchar</b> la versión del otro, pensar qué <b>necesita</b> cada uno y buscar un <b>acuerdo</b> en el que ganen los dos. Hablar en primera persona ayuda: «me sentí mal cuando…».</p>'''),
        ('La mediación', r'''<p>En muchos colegios hay <b>mediadores</b>: alumnos o profesores que ayudan a dialogar. No deciden quién tiene razón: ayudan a que las dos partes se escuchen y encuentren su propia solución.</p>'''),
        ('El acoso escolar', r'''<p>Hay <b>acoso</b> cuando alguien hace daño a otra persona de forma <b>repetida</b> (insultos, golpes, burlas, exclusión, mensajes) y hay un <b>abuso de poder</b>. Si lo sufres, no es tu culpa: <b>cuéntalo</b>. Si lo ves, no te rías ni lo grabes; apoya a la víctima y avisa a un adulto.</p>
<div class="box trap"><b>Importante</b> Pedir ayuda es de valientes. Tu familia y tu colegio tienen que protegerte.</div>'''),
    ],
    reel='v5p-t9-convivencia', sim=('mediacion', 'Haz de mediador', 'Elige un conflicto y, en cada paso, escoge lo que diría un buen mediador.'),
    ejemplos=[
        dict(t='Conflicto', enun='Dos compañeros quieren el mismo balón en el recreo. Propón un acuerdo.',
             sol='<p>Que ganen los dos.</p><p class="sol-ok">Jugar juntos, o por turnos de 15 minutos cada uno.</p>'),
        dict(t='Primera persona', enun='Cambia «¡Eres un pesado!» por una frase en primera persona.',
             sol='<p>Hablar de lo que sientes, sin insultar.</p><p class="sol-ok">«Me agobia que me interrumpas; ¿me dejas terminar?»</p>'),
        dict(t='Acoso', enun='Un grupo esconde cada día la mochila de un compañero y se ríe. ¿Qué haces?',
             sol='<p>Es repetido y hace daño: es acoso.</p><p class="sol-ok">No reírte, apoyar al compañero y contárselo a un profesor o a tu familia.</p>'),
    ],
    test=[
        dict(q='Un buen primer paso ante un conflicto es…', o=[
            ('calmarse', True, 'Antes de hablar.'),
            ('gritar', False, 'No.'),
            ('pegar', False, 'Nunca.'),
            ('irse para siempre', False, 'No.')]),
        dict(q='El mediador…', o=[
            ('ayuda a que las dos partes dialoguen', True, 'No decide por ellas.'),
            ('castiga al culpable', False, 'No.'),
            ('elige quién gana', False, 'No.'),
            ('no escucha', False, 'No.')]),
        dict(q='Hay acoso cuando…', o=[
            ('alguien hace daño a otro de forma repetida', True, 'Y con abuso de poder.'),
            ('dos amigos discuten un día', False, 'Eso es un conflicto.'),
            ('se juega al fútbol', False, 'No.'),
            ('alguien pierde un partido', False, 'No.')]),
        dict(q='Si ves acoso…', o=[
            ('se lo cuento a un adulto', True, 'Ayudas a parar el acoso.'),
            ('me río', False, 'Lo alimenta.'),
            ('lo grabo', False, 'Empeora el daño.'),
            ('miro a otro lado', False, 'El silencio lo alimenta.')]),
    ],
    trucos=['«Me siento… cuando… y necesito…».', 'Contar no es chivarse: es proteger.'],
    errores=['Responder a la violencia con violencia.', 'Pensar que el acoso es «cosa de niños».', 'Reírse para no quedar mal con el grupo.'],
    videos=[('iteAEkw8Ptk', 'Resolución de conflictos para niños', 'Smile and Learn - Español')],
    mas=r'''<p>Pregunta en tu colegio si hay alumnos mediadores y cómo se puede formar parte. Hablad en familia de qué hacer ante un caso de acoso.</p>''',
)
