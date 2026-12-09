from svgs import *
from ._fig import tabla


def figs():
    pares = [('present simple', 'past simple', 'live → lived'), ('present continuous', 'past continuous', 'is → was working'),
             ('present perfect', 'past perfect', 'has → had left'), ('past simple', 'past perfect', 'went → had gone'),
             ('will', 'would', 'will → would'), ('can / may', 'could / might', 'can → could'), ('must', 'had to / must', 'must → had to')]
    b = arrow_defs()
    for k, (a, d, e) in enumerate(pares):
        y = 10 + k * 30
        b += f'<rect x="8" y="{y}" width="130" height="24" rx="5" fill="{AC}" opacity=".1"/>' + txt(73, y + 16, a, AC, 12, 'middle', True)
        b += line(142, y + 12, 172, y + 12, MU, 1.5, arrow=True)
        b += f'<rect x="176" y="{y}" width="120" height="24" rx="5" fill="{C4}" opacity=".1"/>' + txt(236, y + 16, d, C4, 12, 'middle', True)
        b += txt(304, y + 16, e, FG, 10.5, 'start')
    f1 = svg(420, 224, b, 'Cambios de tiempo verbal en estilo indirecto')
    rows = [('now', '→ then', AC), ('today / tonight', '→ that day / that night', C3), ('yesterday', '→ the day before / the previous day', C6),
            ('tomorrow', '→ the next day / the following day', C5), ('last week', '→ the week before', C4), ('here / this', '→ there / that', MU), ('ago', '→ before', AC)]
    f2 = tabla(rows, x2=150, label='Cambios de expresiones de tiempo y lugar en estilo indirecto')
    return [('Un paso atrás', f1, 'Si el verbo introductor está en pasado (said, told), el verbo retrocede un tiempo.'),
            ('Tiempo y lugar', f2, 'Las referencias al aquí y al ahora cambian porque el narrador está en otro momento y lugar.')]


T = dict(
    n=7, id='reported', titulo='Reported speech: statements, questions, orders and reporting verbs', bloque='Grammar', saberes=['A4', 'C2'],
    objetivo='Pasar a estilo indirecto afirmaciones, preguntas, órdenes y peticiones, aplicando los cambios de tiempo, pronombres y expresiones, y usar verbos introductores como suggest, advise o deny.',
    flash=[
        'Say (sin objeto) / tell + persona: He said that… / He told me that…',
        'Con verbo introductor en pasado, el verbo retrocede: is → was, has done → had done, will → would.',
        'Preguntas: orden afirmativo y sin interrogación. Yes/no → if/whether; wh- → la misma partícula.',
        'Órdenes: tell / ask + persona + (not) to + infinitivo.',
        'Suggest + -ing / that + sujeto + (should) verbo; nunca suggest + to.',
    ],
    cero=[
        'El estilo indirecto sirve para contar lo que dijo otra persona sin repetir sus palabras exactas: <i>«I’m tired» → She said she was tired.</i>',
        'Es una forma de mediación: transmites el mensaje adaptándolo al nuevo momento y a quién habla.',
        'Cambian tres cosas: los tiempos verbales, los pronombres (I → he/she) y las referencias de tiempo y lugar (tomorrow → the next day).',
    ],
    fondo=[
        ('Preguntas indirectas', r'''<ul><li><i>«Do you live in Cartagena?»</i> → <i>She asked me <b>if I lived</b> in Cartagena.</i></li><li><i>«Where are you going?»</i> → <i>He asked me <b>where I was going</b>.</i> (sujeto antes del verbo, sin <i>do/did</i>)</li></ul>
<div class="box trap"><b>Cuidado</b> <i>He asked me where <s>was I going</s></i> es incorrecto: en estilo indirecto la pregunta deja de serlo.</div>'''),
        ('Verbos introductores', r'''<table class="tabla"><tr><th>Estructura</th><th>Verbos</th><th>Ejemplo</th></tr>
<tr><td>+ to + inf.</td><td>agree, offer, promise, refuse, threaten</td><td>He <b>promised to call</b>.</td></tr>
<tr><td>+ persona + to + inf.</td><td>advise, ask, invite, remind, tell, warn</td><td>She <b>advised me to rest</b>.</td></tr>
<tr><td>+ -ing</td><td>admit, deny, suggest, recommend</td><td>He <b>denied taking</b> it.</td></tr>
<tr><td>+ prep. + -ing</td><td>apologise for, accuse … of, insist on</td><td>She <b>apologised for being</b> late.</td></tr></table>'''),
        ('Cuándo no cambia el tiempo', r'''<p>Si el verbo introductor está en presente (<i>She says…</i>), no hay retroceso. Tampoco es obligatorio si lo dicho sigue siendo verdad: <i>He said that the Mar Menor <b>is</b> a lagoon.</i> En la PAU, sin embargo, lo más seguro es aplicar el retroceso salvo en verdades generales.</p>'''),
    ],
    reel='i-t7-reported', sim=('reported', 'Reported speech step by step', 'Elige una frase en estilo directo y pulsa «Siguiente cambio»: el simulador aplica uno a uno los cambios de pronombre, tiempo y expresiones.'),
    ejemplos=[
        dict(t='Afirmación', enun=r'''<p>Report: <i>«I will visit the Museo Arqueológico tomorrow,» Laura said.</i></p>''',
             sol=r'''<p><i>Laura said (that) she <b>would visit</b> the Museo Arqueológico <b>the next day</b>.</i> <i>I</i> → <i>she</i>; <i>will</i> → <i>would</i>; <i>tomorrow</i> → <i>the next day</i>.</p>'''),
        dict(t='Pregunta', enun=r'''<p>Report: <i>«Have you ever been to Calblanque?» my cousin asked me.</i></p>''',
             sol=r'''<p><i>My cousin asked me <b>if I had ever been</b> to Calblanque.</i> Pregunta de sí/no → <i>if</i>; orden afirmativo; present perfect → past perfect.</p>'''),
        dict(t='Verbo introductor', enun=r'''<p>Rewrite with <b>suggest</b>: <i>«Let's take the train to Murcia,» said Pablo.</i></p>''',
             sol=r'''<p><i>Pablo <b>suggested taking</b> the train to Murcia.</i> o <i>Pablo suggested <b>that we (should) take</b> the train to Murcia.</i> Nunca <i>suggested to take</i>.</p>'''),
    ],
    test=[
        dict(q='«I am tired,» she said. →', o=[
            ('She said she was tired.', True, 'am → was, I → she.'),
            ('She said she is tired.', False, 'Falta el retroceso.'),
            ('She told she was tired.', False, 'Tell necesita persona: told me.'),
            ('She said I was tired.', False, 'El pronombre no cambia bien.')]),
        dict(q='«Where do you work?» he asked me. →', o=[
            ('He asked me where I worked.', True, 'Orden afirmativo y retroceso.'),
            ('He asked me where did I work.', False, 'No se mantiene el orden de pregunta.'),
            ('He asked me where I work?', False, 'Sin interrogación y con retroceso.'),
            ('He asked me if I worked where.', False, 'If solo para preguntas de sí/no.')]),
        dict(q='«Don’t touch it!» the guide told us. →', o=[
            ('The guide told us not to touch it.', True, 'tell + persona + not to + infinitivo.'),
            ('The guide told us don’t touch it.', False, 'No se conserva el imperativo.'),
            ('The guide told us to not touching it.', False, 'Infinitivo, no -ing.'),
            ('The guide said us not to touch it.', False, 'Say no lleva persona directa.')]),
        dict(q='«I didn’t break the window,» said Tom. → Tom denied…', o=[
            ('breaking the window', True, 'deny + -ing.'),
            ('to break the window', False, 'deny no lleva to.'),
            ('that broke the window', False, 'Falta el sujeto.'),
            ('not breaking the window', False, 'Deny ya es negativo.')]),
    ],
    trucos=['Say something / tell somebody.', 'Pregunta indirecta = frase afirmativa.', 'Memoriza qué verbos van con -ing: admit, deny, suggest, recommend.'],
    errores=['«She said me that…» (said to me / told me).', '«He suggested me to go».', 'Olvidar cambiar tomorrow, here o this.'],
    videos=[('cfMFhlshEVc', 'Reported speech (B2, EBAU)', 'La Teacher Miss Claire'),
            ('nNS8M9IB9Yo', 'Reporting verbs', 'Aprende inglés con Marcos')],
    mas=r'''<p>Escucha una entrevista corta en inglés y resume en estilo indirecto tres cosas que dijo la persona entrevistada.</p>''',
)
