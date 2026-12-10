from svgs import *
from ._fig import tabla


def figs():
    rows = [('present simple', '→ past simple', AC), ('present continuous', '→ past continuous', C2), ('past simple', '→ past perfect', C3),
            ('present perfect', '→ past perfect', C4), ('will', '→ would', C5), ('can / must', '→ could / had to', C6)]
    f1 = tabla(rows, x2=170, size=12.5, label='Cambios de tiempo en estilo indirecto')
    rows2 = [('now', 'then', AC), ('today', 'that day', C2), ('tomorrow', 'the next day', C3), ('yesterday', 'the day before', C4), ('here', 'there', C5), ('this', 'that', C6)]
    f2 = tabla(rows2, x2=110, size=13, label='Cambios de tiempo y lugar')
    return [('Tiempos', f1, 'Si el verbo introductor está en pasado, el tiempo «retrocede» un paso.'),
            ('Referencias', f2, 'También cambian las palabras de tiempo y lugar.')]


T = dict(
    n=10, id='reported', titulo='Reported speech', bloque='Grammar', saberes=['A4', 'C2'],
    objetivo='Transmitir lo que otros dicen, preguntan u ordenan con el estilo indirecto, aplicando los cambios de tiempo, pronombres y referencias, y usando say, tell y ask.',
    flash=[
        'say (something) / tell (somebody) something.',
        'Los tiempos retroceden: am → was, will → would, did → had done.',
        'Cambian pronombres y referencias: tomorrow → the next day.',
        'Preguntas: ask + if/whether o wh- + orden afirmativo.',
        'Órdenes: tell/ask + (not) to + infinitivo.',
    ],
    cero=[
        'Estilo directo: «Tengo hambre», dijo. Estilo indirecto: Dijo que tenía hambre.',
        'En inglés pasa lo mismo: los tiempos se desplazan al pasado.',
        'Es la forma de contar a otra persona lo que alguien dijo: mediar.',
    ],
    fondo=[
        ('Afirmaciones', r'''<p><i>“I’m tired,” she said</i> → <i>She said (that) she <b>was</b> tired</i>. <i>“We will win,” they said</i> → <i>They said they <b>would</b> win</i>. <b>say</b> no lleva persona; <b>tell</b> sí: <i>He told <b>me</b> that…</i></p>'''),
        ('Preguntas', r'''<p>Se usa <b>ask</b> y el orden de una afirmación (sin do/does/did ni signo de interrogación). Sí/no: <i>“Do you like surfing?”</i> → <i>He asked me <b>if</b> I liked surfing</i>. Wh-: <i>“Where do you live?”</i> → <i>She asked me where I <b>lived</b></i>.</p>'''),
        ('Órdenes y peticiones', r'''<p><b>tell/ask + objeto + (not) to + infinitivo</b>: <i>“Close the door”</i> → <i>She told me <b>to close</b> the door</i>; <i>“Don’t shout”</i> → <i>He asked us <b>not to shout</b></i>.</p>
<div class="box trap"><b>Cuidado</b> *She asked me where did I live → She asked me where I lived.</div>'''),
    ],
    reel='i3-t10-reported', sim=('reported', 'Reported speech step by step', 'Elige una frase en estilo directo: el simulador muestra cada cambio (tiempo, pronombre, referencia temporal) hasta la frase final.'),
    ejemplos=[
        dict(t='Afirmación', enun='Report: «I’m visiting Cartagena tomorrow,» Tom said.',
             sol='<p>am visiting → was visiting; tomorrow → the next day.</p><p class="sol-ok">Tom said (that) he was visiting Cartagena the next day.</p>'),
        dict(t='Pregunta', enun='Report: «Have you finished?» the teacher asked us.',
             sol='<p>if + orden afirmativo; have finished → had finished.</p><p class="sol-ok">The teacher asked us if we had finished.</p>'),
        dict(t='Orden', enun='Report: «Don’t forget your passport,» Mum told me.',
             sol='<p>told + objeto + not to + infinitivo.</p><p class="sol-ok">Mum told me not to forget my passport.</p>'),
    ],
    test=[
        dict(q='«I can swim,» he said. → He said he ___ swim.', o=[
            ('could', True, 'can → could.'),
            ('can', False, 'Retrocede.'),
            ('will', False, 'No.'),
            ('had', False, 'No.')]),
        dict(q='She ___ me that she was busy.', o=[
            ('told', True, 'tell + persona.'),
            ('said', False, 'say no lleva persona directamente.'),
            ('asked', False, 'No es una pregunta.'),
            ('spoke', False, 'No.')]),
        dict(q='«Where are you going?» → He asked me where ___.', o=[
            ('I was going', True, 'Orden afirmativo y tiempo pasado.'),
            ('was I going', False, 'Sin inversión.'),
            ('I am going', False, 'Falta retroceder.'),
            ('am I going', False, 'No.')]),
        dict(q='«Sit down, please.» → The teacher asked us ___.', o=[
            ('to sit down', True, 'ask + to + infinitivo.'),
            ('sit down', False, 'Falta to.'),
            ('that we sit down', False, 'No.'),
            ('sitting down', False, 'No.')]),
    ],
    trucos=['Un paso atrás en el tiempo.', 'Pregunta indirecta = orden de afirmación.', 'say something / tell someone.'],
    errores=['*He said me…', 'Mantener la inversión en preguntas indirectas.', 'Olvidar cambiar pronombres y referencias.'],
    videos=[('LHIyX5QAguQ', 'Reported speech explicado en español (parte I)', 'AlbertoPerez_fluency')],
    mas=r'''<p>Entrevista a un compañero con cinco preguntas en inglés y después escribe la entrevista en estilo indirecto: «I asked him… He said…».</p>''',
)
