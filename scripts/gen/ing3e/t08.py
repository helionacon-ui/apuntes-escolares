from svgs import *
from ._fig import tabla


def figs():
    rows = [('Present simple', 'is/are + participle: Oranges are grown here', AC), ('Past simple', 'was/were + part.: It was built in 1890', C2),
            ('Present perfect', 'has/have been + part.', C3), ('Future', 'will be + part.', C4), ('Modal', 'can/must be + part.', C5)]
    f1 = tabla(rows, x2=135, size=12.5, label='La pasiva en distintos tiempos')
    rows2 = [('Activa', 'Students painted the mural.', AC), ('Pasiva', 'The mural was painted by students.', C2),
             ('Cuándo', 'importa la acción, no quién la hace', C3), ('by', 'solo si el agente es importante', C4)]
    f2 = tabla(rows2, x2=90, size=12.5, label='De activa a pasiva')
    return [('Formas', f1, 'Siempre be en el tiempo adecuado + participio.'),
            ('Transformación', f2, 'El objeto de la activa pasa a ser sujeto de la pasiva.')]


T = dict(
    n=8, id='passive', titulo='The passive voice', bloque='Grammar', saberes=['A4', 'A7'],
    objetivo='Formar la voz pasiva en presente, pasado, present perfect, futuro y con modales, transformar oraciones activas y saber cuándo usar el agente.',
    flash=[
        'be + participio pasado.',
        'El objeto de la activa se convierte en sujeto.',
        'by + agente solo si aporta información.',
        'Se usa en noticias, ciencia, procesos y cuando no importa quién lo hace.',
        'Have something done: I had my hair cut (me lo hicieron).',
    ],
    cero=[
        'En la pasiva el protagonista es lo que recibe la acción.',
        '«El puente fue construido en 1890» → The bridge was built in 1890.',
        'En español a veces decimos «se construyó»: en inglés, pasiva.',
    ],
    fondo=[
        ('Formación', r'''<p>Se conjuga <b>be</b> en el mismo tiempo que el verbo activo y se añade el <b>participio</b>: <i>They grow lemons here</i> → <i>Lemons <b>are grown</b> here</i>; <i>They opened the museum in 2008</i> → <i>The museum <b>was opened</b> in 2008</i>; <i>They will finish it soon</i> → <i>It <b>will be finished</b> soon</i>.</p>'''),
        ('Cuándo se usa', r'''<p>Cuando no sabemos o no importa quién hace la acción, o el foco está en el objeto: <i>The Roman Theatre of Cartagena <b>was discovered</b> in 1988</i>. En procesos: <i>The oranges are picked, washed and packed</i>. El agente con <b>by</b> solo si es relevante: <i>Don Quixote was written by Cervantes</i>.</p>'''),
        ('have something done', r'''<p>Para servicios que otra persona hace por nosotros: <i>I <b>had my phone repaired</b></i> (me lo repararon). </p>
<div class="box trap"><b>Cuidado</b> No olvides <i>be</i>: *The house built in 1900 → The house was built in 1900.</div>'''),
    ],
    reel='i3-t8-passive', sim=('passive', 'Passive machine', 'Elige una frase activa y un tiempo: el simulador la transforma paso a paso en pasiva.'),
    ejemplos=[
        dict(t='Transformar', enun='Passive: «They sell fresh fish at the market every morning.»',
             sol='<p>Present simple → are + participio; el agente «they» se omite.</p><p class="sol-ok">Fresh fish is sold at the market every morning.</p>'),
        dict(t='Pasado', enun='Passive: «A storm damaged the boats.»',
             sol='<p>was/were + damaged; el agente es relevante.</p><p class="sol-ok">The boats were damaged by a storm.</p>'),
        dict(t='have done', enun='Translate: «Me cortaron el pelo ayer.»',
             sol='<p>Servicio hecho por otra persona.</p><p class="sol-ok">I had my hair cut yesterday.</p>'),
    ],
    test=[
        dict(q='English ___ in many countries.', o=[
            ('is spoken', True, 'Presente pasivo.'),
            ('speaks', False, 'El inglés no habla: es hablado.'),
            ('is speaking', False, 'No.'),
            ('spoken', False, 'Falta be.')]),
        dict(q='The bridge ___ in 1890.', o=[
            ('was built', True, 'Pasado pasivo.'),
            ('built', False, 'Falta be.'),
            ('is built', False, 'Es pasado.'),
            ('has built', False, 'No.')]),
        dict(q='The results ___ tomorrow.', o=[
            ('will be published', True, 'Futuro pasivo.'),
            ('will publish', False, 'Es activa.'),
            ('are publishing', False, 'No.'),
            ('will published', False, 'Falta be.')]),
        dict(q='Choose the passive of «Someone has stolen my bike».', o=[
            ('My bike has been stolen.', True, 'Present perfect pasivo; sin agente.'),
            ('My bike has stolen.', False, 'Falta been.'),
            ('My bike was stealing.', False, 'No.'),
            ('My bike is stolen by someone.', False, 'Tiempo incorrecto y agente innecesario.')]),
    ],
    trucos=['Primero identifica el tiempo de la activa.', 'be en ese tiempo + participio.', 'Quita «by people / by someone».'],
    errores=['Olvidar be.', 'Cambiar el tiempo verbal al pasar a pasiva.', 'Poner by + agente innecesario.'],
    videos=[('I7b8-rtoEio', 'Voz pasiva en inglés (fácil)', 'Mr Geegs')],
    mas=r'''<p>Describe en pasiva cómo se produce algo típico de la Región: el pimentón, el arroz de Calasparra o las conservas de fruta. Primero, investiga los pasos.</p>''',
)
