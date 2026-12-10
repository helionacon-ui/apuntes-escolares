from svgs import *
from ._fig import tabla


def figs():
    rows = [('present simple', '→ past simple', AC), ('present continuous', '→ past continuous', C2), ('past simple / present perfect', '→ past perfect', C3),
            ('will / can / may', '→ would / could / might', C4), ('now / today / tomorrow', '→ then / that day / the next day', C5), ('here / this', '→ there / that', C6)]
    f1 = tabla(rows, w=600, x2=190, size=12.5, label='Cambios en el estilo indirecto')
    rows = [('Statements', 'She said (that) she was tired.', AC), ('Questions', 'He asked me where I lived. / if I was ready.', C2), ('Orders', 'She told me to sit down / not to shout.', C4),
            ('Reporting verbs', 'advise, suggest, promise, refuse, warn, apologise for…', C6)]
    f2 = tabla(rows, w=600, x2=110, size=12.5, label='Tipos de estilo indirecto')
    return [('Retroceso', f1, 'Si el verbo introductor está en pasado, los tiempos «retroceden».'),
            ('Tipos', f2, 'Las preguntas indirectas no llevan inversión ni do.')]


T = dict(
    n=10, id='reported', titulo='Reported speech', bloque='Grammar', saberes=['A4', 'C2'],
    objetivo='Transmitir lo que otras personas han dicho: afirmaciones, preguntas y órdenes, con los cambios de tiempos, pronombres y expresiones temporales, y usar verbos introductores variados.',
    flash=[
        'say (that) / tell somebody (that).',
        'Los tiempos retroceden: am → was, will → would, have done → had done.',
        'Preguntas: asked + if/wh- + orden de afirmación.',
        'Órdenes: told/asked + somebody + (not) to + infinitivo.',
        'Cambian pronombres y referencias: tomorrow → the next day.',
    ],
    cero=[
        'Estilo indirecto es contar lo que dijo alguien: «Dijo que estaba cansado».',
        'Igual que en español, los tiempos cambian: «estoy» → «estaba».',
        'Es una forma de mediación: transmites el mensaje con tus palabras.',
    ],
    fondo=[
        ('Afirmaciones', r'''<p><i>"I'm tired," said Ana</i> → <i>Ana said (that) she <b>was</b> tired.</i> <b>Tell</b> necesita persona: <i>She <b>told me</b> she was tired.</i> Si lo dicho sigue siendo verdad o el verbo introductor está en presente, no hace falta cambiar el tiempo: <i>He says he likes it.</i></p>'''),
        ('Preguntas', r'''<p><i>"Where do you live?"</i> → <i>He asked me where I <b>lived</b>.</i> Sin <i>do</i> y con orden sujeto-verbo. Si la pregunta es de sí/no, se usa <b>if/whether</b>: <i>"Are you coming?"</i> → <i>She asked if I was coming.</i></p>'''),
        ('Órdenes y peticiones', r'''<p><i>"Close the door."</i> → <i>She <b>told me to close</b> the door.</i> <i>"Don't be late."</i> → <i>He told us <b>not to be</b> late.</i> Peticiones con <i>asked</i>.</p>'''),
        ('Verbos introductores', r'''<p>Dan más precisión: <i>advise/warn/remind someone to…</i>, <i>offer/promise/refuse to…</i>, <i>suggest + -ing / that…</i>, <i>apologise for + -ing</i>, <i>deny/admit + -ing</i>. <i>"I'll help you," he said</i> → <i>He <b>offered to help</b> me.</i></p>
<div class="box trap"><b>Cuidado</b> <i>Suggest</i> nunca va con <i>to</i>: <i>She suggested going</i>, no <i>suggested to go</i>.</div>'''),
    ],
    reel='i1-t10-reported', sim=('reported', 'Reported speech step by step', 'Elige una frase en estilo directo: el simulador muestra cada cambio (tiempo, pronombre, referencia temporal) hasta la frase final.'),
    ejemplos=[
        dict(t='Afirmación', enun='Report: «I will call you tomorrow,» Marta said to me.',
             sol=r'''<p class="sol-ok">Marta told me (that) she would call me the next day.</p>'''),
        dict(t='Pregunta', enun='Report: «Have you finished your homework?» my mother asked.',
             sol=r'''<p class="sol-ok">My mother asked me if I had finished my homework.</p>'''),
        dict(t='Reporting verb', enun='Report with a verb: «I’m sorry I broke your glasses,» Leo said.',
             sol=r'''<p class="sol-ok">Leo apologised for breaking my glasses.</p>'''),
    ],
    test=[
        dict(q='«"I live in Lorca," he said.» → He said he ___ in Lorca.', o=[('lived', True, 'Retroceso.'), ('lives', False, 'Posible solo si sigue siendo verdad y se quiere marcar.'), ('has lived', False, 'No.'), ('had live', False, 'No.')]),
        dict(q='«She asked me where ___.»', o=[('I was going', True, 'Orden de afirmación.'), ('was I going', False, 'Sin inversión.'), ('did I go', False, 'Sin do.'), ('I am going', False, 'Retroceso.')]),
        dict(q='«"Don’t touch it!"» → He told me ___ it.', o=[('not to touch', True, 'Orden negativa.'), ('don’t touch', False, 'No.'), ('to not touching', False, 'No.'), ('not touch', False, 'Falta to.')]),
        dict(q='«She ___ me she was busy.»', o=[('told', True, 'Tell + persona.'), ('said', False, 'Said no lleva persona directa.'), ('asked', False, 'No es pregunta.'), ('spoke', False, 'No.')]),
    ],
    trucos=['Tell + persona; say sin persona (o say to).', 'Pregunta indirecta = orden de afirmación.', 'Cambia las referencias de tiempo y lugar.'],
    errores=['«He said me…».', 'Inversión en preguntas indirectas.', '«Suggested to go».'],
    videos=[('LHIyX5QAguQ', 'Reported speech explicado en español (parte I)', 'AlbertoPerez_fluency')],
    mas=r'''<p>Cuenta en estilo indirecto una conversación de tu última clase: qué preguntó el profesor y qué respondisteis.</p>''',
)
