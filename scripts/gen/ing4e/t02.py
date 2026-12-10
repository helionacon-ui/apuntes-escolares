from svgs import *
from ._fig import tabla


def figs():
    P = Plot(420, 150, (0, 10), (-1, 2), pad=20)
    P.seg(0.3, 0, 9.7, 0, MU, 2, arrow=True)
    P.rect(1.5, 0.15, 5, 0.5, C2, .35)
    P.label(4, 0.95, 'I was walking home (past continuous)', C2, 13, bold=True)
    P.seg(4.5, -0.3, 4.5, 0.7, C4, 3)
    P.label(4.5, -0.75, 'when it started to rain (past simple)', C4, 13, bold=True)
    P.label(9.4, 0.25, 'now', MU, 12)
    f1 = P.render('Una acción larga en past continuous interrumpida por otra corta en past simple')
    rows = [('Regular', 'work → worked, study → studied, stop → stopped', AC), ('Irregular', 'go → went, see → saw, buy → bought', C2),
            ('Past continuous', 'was/were + -ing', C3), ('used to', 'hábitos pasados: I used to live in Lorca', C4), ('when / while', 'when + simple; while + continuous', C5)]
    f2 = tabla(rows, x2=135, size=12.5, label='Tiempos de pasado')
    return [('Simple y continuo', f1, 'La acción larga sirve de fondo; la corta la interrumpe.'),
            ('Formas', f2, 'Los irregulares hay que aprenderlos; los regulares añaden -ed.')]


T = dict(
    n=2, id='past', titulo='Past simple, past continuous and used to', bloque='Grammar', saberes=['A4', 'A3'],
    objetivo='Narrar hechos pasados con el past simple y el past continuous, usar when y while, y hablar de hábitos pasados con used to.',
    flash=[
        'Past simple: acciones terminadas (yesterday, last week, ago). Negativa e interrogativa con did.',
        'Past continuous: was/were + -ing; acción en curso en un momento del pasado.',
        'when + past simple (acción corta); while + past continuous (acción larga).',
        'used to + infinitivo: hábitos o estados pasados que ya no ocurren.',
        'Irregulares: go-went, have-had, make-made, take-took, write-wrote…',
    ],
    cero=[
        'Para contar historias necesitamos varios pasados.',
        'Uno para lo que pasó (fui, vi) y otro para el fondo (estaba lloviendo).',
        '«Solía» se dice used to.',
    ],
    fondo=[
        ('Past simple', r'''<p>Regulares en <b>-ed</b> (<i>played, studied, stopped</i>); irregulares de memoria. Negativa e interrogativa con <b>did</b> + infinitivo: <i>I <b>didn’t go</b> out. <b>Did</b> you <b>see</b> it?</i> Uso: acciones terminadas en un momento concreto: <i>We <b>visited</b> Lorca Castle last summer.</i></p>'''),
        ('Past continuous', r'''<p><b>was/were + -ing</b>. Describe una acción en curso: <i>At 8 pm I <b>was having</b> dinner</i>. Se combina con el past simple para una interrupción: <i>I <b>was sleeping</b> when the phone <b>rang</b></i>. Con <i>while</i>, dos acciones largas simultáneas: <i>While I was cooking, my brother was watching TV</i>.</p>'''),
        ('used to', r'''<p><b>used to + infinitivo</b> expresa hábitos o estados del pasado que ya no se dan: <i>I <b>used to</b> play football, but now I swim</i>. Negativa: <i>didn’t use to</i>. No hay forma de presente: para hábitos actuales se usa <i>usually</i>.</p>
<div class="box trap"><b>Cuidado</b> Tras <i>did/didn’t</i> el verbo va en infinitivo: <i>Did you went</i> es incorrecto.</div>'''),
    ],
    reel='i4-t2-past', sim=('narrative', 'Story builder', 'Completa la historia eligiendo el tiempo verbal de cada hueco: verás por qué es correcto o no.'),
    ejemplos=[
        dict(t='Interrupción', enun='Join with when: «I was cycling to school. I saw an accident.»',
             sol='<p>La acción larga en continuous, la corta en simple.</p><p class="sol-ok">I was cycling to school when I saw an accident.</p>'),
        dict(t='used to', enun='Rewrite: «When I was a child, I played with toy cars every day.»',
             sol='<p>Hábito pasado que ya no ocurre.</p><p class="sol-ok">When I was a child, I used to play with toy cars.</p>'),
        dict(t='Pregunta', enun='Make a question: «They went to Cabo de Palos.» (Where…?)',
             sol='<p>did + sujeto + infinitivo.</p><p class="sol-ok">Where did they go?</p>'),
    ],
    test=[
        dict(q='The past of «buy» is…', o=[
            ('bought', True, 'Irregular.'),
            ('buyed', False, 'Es irregular.'),
            ('brought', False, 'Es el pasado de bring.'),
            ('buying', False, 'Es el -ing.')]),
        dict(q='While she ___ , her phone fell into the water.', o=[
            ('was swimming', True, 'Acción larga con while.'),
            ('swam', False, 'Con while, mejor continuous.'),
            ('swims', False, 'Es presente.'),
            ('is swimming', False, 'Es presente.')]),
        dict(q='I ___ have long hair, but now it’s short.', o=[
            ('used to', True, 'Estado pasado que ya no es así.'),
            ('use to', False, 'En afirmativa, used to.'),
            ('was used', False, 'No.'),
            ('am used to', False, 'Significa estar acostumbrado.')]),
        dict(q='Did you ___ the match yesterday?', o=[
            ('watch', True, 'Infinitivo tras did.'),
            ('watched', False, 'El pasado ya lo marca did.'),
            ('watching', False, 'No.'),
            ('watches', False, 'No.')]),
    ],
    trucos=['Haz tarjetas con los 50 irregulares más comunes.', 'Fondo = continuous; acción = simple.', 'when → corta; while → larga.'],
    errores=['*Did you went…?', '*I was know… (stative en continuo).', 'Confundir used to y be used to.'],
    videos=[('VLj-Dbz-CWk', 'Past simple vs past continuous', 'Clases de inglés en español. Gramática fácil.')],
    mas=r'''<p>Escribe una historia de 100 palabras que empiece así: «It was a hot August night in Cartagena and everyone was sleeping when…».</p>''',
)
