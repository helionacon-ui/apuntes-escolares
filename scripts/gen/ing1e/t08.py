from svgs import *
from ._fig import tabla


def figs():
    rows = [('can / can’t', 'habilidad y permiso: I can swim.', AC), ('could', 'habilidad en el pasado: I could read at five.', C2), ('must / mustn’t', 'obligación / prohibición', C4),
            ('have to', 'obligación: I have to get up at 7.', C3), ('don’t have to', 'no es necesario', C5), ('should / shouldn’t', 'consejo: You should rest.', C6)]
    f1 = tabla(rows, x2=130, size=12.5, label='Modal verbs')
    rows2 = [('No -s', 'He can (no *cans)', AC), ('Verbo base', 'You must study (no *to study)', C2), ('Negativa', 'can’t, mustn’t, shouldn’t', C3), ('Pregunta', 'Can you…? Should I…?', C4)]
    f2 = tabla(rows2, x2=110, size=12.5, label='Grammar rules')
    return [('Para qué sirven', f1, 'Mustn’t = está prohibido; don’t have to = no hace falta. ¡No significan lo mismo!'),
            ('Reglas', f2, 'Los modales no llevan -s, ni do, ni to.')]


T = dict(
    n=8, id='modals', titulo='Can, must and should', bloque='Grammar', saberes=['A4', 'A3'],
    objetivo='Expresar habilidad, permiso, obligación, prohibición y consejo con can, could, must, have to y should, y entender normas y señales.',
    flash=[
        'can: habilidad y permiso. could: habilidad pasada.',
        'must: obligación. mustn’t: prohibición.',
        'don’t have to: no es necesario.',
        'should: consejo.',
        'Modal + verbo base, sin -s ni to.',
    ],
    cero=[
        'Los modales añaden un matiz al verbo: poder, deber…',
        'Las normas del instituto se escriben con must y mustn’t.',
        'Para dar consejos, should.',
    ],
    fondo=[
        ('Habilidad y permiso', r'''<p><i>I can speak two languages. My dog can’t swim. Can you play the guitar? — Yes, I can.</i> En pasado, <b>could</b>: <i>When I was five, I could ride a bike.</i> Permiso: <i>Can I open the window? — Sure. / Sorry, you can’t.</i></p>'''),
        ('Obligación y prohibición', r'''<p><b>must</b>: obligación (normas, lo que el hablante considera necesario): <i>You must wear a helmet.</i> <b>mustn’t</b>: prohibición: <i>You mustn’t use your phone in class.</i> <b>have to</b>: obligación externa, con todos los tiempos: <i>I have to get up at 7.</i> <b>don’t have to</b>: no es necesario: <i>We don’t have to wear a uniform.</i></p>'''),
        ('Consejo', r'''<p><b>should / shouldn’t</b>: <i>You should wear sun cream at the beach. You shouldn’t eat so many sweets.</i> Para pedir consejo: <i>What should I do?</i></p>
<div class="box trap"><b>Cuidado</b> <i>You mustn’t</i> (prohibido) ≠ <i>You don’t have to</i> (no hace falta).</div>'''),
    ],
    reel='i1e-t8-modals', sim=('modals', 'Rules and advice', 'Lee cada situación (señales, normas del instituto, consejos) y elige el modal adecuado.'),
    ejemplos=[
        dict(t='Normas', enun='Write three rules for the school library.',
             sol='<p>must / mustn’t.</p><p class="sol-ok">You must be quiet. You mustn’t eat. You must return books on time.</p>'),
        dict(t='Consejo', enun='Your friend is always tired. Give two pieces of advice.',
             sol='<p>should / shouldn’t.</p><p class="sol-ok">You should go to bed earlier. You shouldn’t use your phone at night.</p>'),
        dict(t='Distinguir', enun='Explain the difference: «You mustn’t come» / «You don’t have to come».',
             sol='<p>Prohibición frente a no necesidad.</p><p class="sol-ok">La primera prohíbe venir; la segunda dice que no es obligatorio, pero puedes venir si quieres.</p>'),
    ],
    test=[
        dict(q='She ___ play the piano very well.', o=[
            ('can', True, 'Habilidad.'),
            ('cans', False, 'Los modales no llevan -s.'),
            ('can to', False, 'Sin to.'),
            ('must to', False, 'No.')]),
        dict(q='You ___ smoke here. It’s a hospital.', o=[
            ('mustn’t', True, 'Prohibición.'),
            ('don’t have to', False, 'Eso significa «no hace falta».'),
            ('should', False, 'Consejo.'),
            ('can', False, 'No.')]),
        dict(q='It’s Saturday. I ___ get up early.', o=[
            ('don’t have to', True, 'No es necesario.'),
            ('mustn’t', False, 'No está prohibido.'),
            ('can’t to', False, 'No.'),
            ('shouldn’t to', False, 'No.')]),
        dict(q='You look ill. You ___ see a doctor.', o=[
            ('should', True, 'Consejo.'),
            ('can’t', False, 'No.'),
            ('mustn’t', False, 'No.'),
            ('could', False, 'Pasado o posibilidad.')]),
    ],
    trucos=['Modal + base, siempre.', 'mustn’t = ¡prohibido!; don’t have to = no hace falta.', 'should = te aconsejo.'],
    errores=['*He cans.', '*You must to study.', 'Confundir mustn’t y don’t have to.'],
    videos=[('9wVe8IylVJY', 'Modal verbs: must, have to, can y should explicados en español', 'Inglés fácil con Miss Esperanza')],
    mas=r'''<p>Diseña en inglés un cartel de normas para la playa o la piscina de tu pueblo con must, mustn’t y should. Añade dibujos o señales.</p>''',
)
