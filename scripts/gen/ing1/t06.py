from svgs import *
from ._fig import tabla


def figs():
    rows = [('Obligación', 'must (del hablante), have to (externa)', AC), ('Sin obligación', 'don’t have to / needn’t', C2), ('Prohibición', 'mustn’t, can’t', C4),
            ('Consejo', 'should, ought to, had better', C3), ('Capacidad', 'can, could, be able to', C5), ('Permiso', 'can, could, may', C6)]
    f1 = tabla(rows, w=600, x2=120, size=12.5, label='Modales: obligación, consejo, capacidad y permiso')
    rows = [('Seguro que sí', 'must: He must be tired.', AC), ('Posible', 'may / might / could: She might be at home.', C3), ('Seguro que no', 'can’t: It can’t be true.', C4),
            ('Pasado', 'modal + have + participio: You should have told me.', C6)]
    f2 = tabla(rows, w=600, x2=120, size=12.5, label='Modales de deducción y modales en pasado')
    return [('Usos', f1, 'Mustn’t (prohibido) y don’t have to (no es necesario) significan cosas muy distintas.'),
            ('Deducción', f2, 'Del 100 % al 0 %: must, may/might/could, can’t.')]


T = dict(
    n=6, id='modals', titulo='Modal verbs', bloque='Grammar', saberes=['A4', 'A3'],
    objetivo='Usar los verbos modales para expresar obligación, prohibición, consejo, capacidad, permiso y deducción en presente y en pasado.',
    flash=[
        'Modal + infinitivo sin to (salvo have to, ought to, be able to).',
        'must / have to: obligación; mustn’t: prohibición; don’t have to: no hace falta.',
        'should / ought to: consejo.',
        'must (seguro que sí), might (quizá), can’t (imposible).',
        'should have + participio: crítica o arrepentimiento sobre el pasado.',
    ],
    cero=[
        'Los modales matizan el verbo: puedo, debo, debería, podría.',
        'No llevan -s en tercera persona: she can, no she cans.',
        'No usan do en preguntas: Can you…?',
    ],
    fondo=[
        ('Obligación y prohibición', r'''<p><b>must</b> expresa una obligación que siente el hablante o una norma escrita; <b>have to</b>, una obligación externa: <i>I <b>have to</b> wear a uniform at work.</i> En pasado solo <b>had to</b>. <b>mustn't</b> = está prohibido: <i>You mustn't use your phone in the exam.</i> <b>don't have to</b> = no es necesario: <i>You don't have to come if you don't want to.</i></p>'''),
        ('Consejo, capacidad y permiso', r'''<p>Consejo: <i>You <b>should</b> wear sun cream in August.</i> <i>You'd better leave now</i> (advertencia). Capacidad: <i>can / could</i>, y <b>be able to</b> para los tiempos que faltan: <i>I'<b>ll be able to</b> drive next year.</i> Permiso: <i>Can I go out? / May I come in?</i> (más formal).</p>'''),
        ('Deducción', r'''<p>Según la seguridad: <i>The lights are on; they <b>must</b> be at home</i> (seguro). <i>She <b>might</b> be at the library</i> (quizá). <i>That <b>can't</b> be Juan, he's in London</i> (imposible). En pasado: <i>must have / might have / can't have + participio</i>: <i>He <b>must have missed</b> the bus.</i></p>'''),
        ('Modales perfectos de crítica', r'''<p><b>should have + participio</b>: algo que habría sido mejor hacer: <i>You <b>should have studied</b> more.</i> <b>shouldn't have</b>: arrepentimiento. <b>could have</b>: posibilidad no aprovechada: <i>We could have won.</i> <b>needn't have</b>: se hizo algo innecesario.</p>
<div class="box trap"><b>Cuidado</b> «Debe de estar cansado» (deducción) es <i>must be</i>, no <i>has to be</i>.</div>'''),
    ],
    reel='i1-t6-modals', sim=('certainty', 'How sure are you?', 'Mueve el deslizador de seguridad: verás qué modal corresponde y una frase de ejemplo en presente y en pasado.'),
    ejemplos=[
        dict(t='Obligación o no', enun='Complete with mustn’t or don’t have to: «You ___ smoke here» / «It’s Saturday: I ___ get up early.»',
             sol=r'''<p class="sol-ok">mustn't (prohibido) · don't have to (no hace falta).</p>'''),
        dict(t='Deducción', enun='Rewrite: «I’m sure he is tired.» / «It’s impossible that she lives here.»',
             sol=r'''<p class="sol-ok">He must be tired. · She can't live here.</p>'''),
        dict(t='Pasado', enun='Criticise: «You didn’t tell me about the party.» (should)',
             sol=r'''<p class="sol-ok">You should have told me about the party.</p>'''),
    ],
    test=[
        dict(q='«You ___ wear a helmet on a motorbike. It’s the law.»', o=[('have to', True, 'Obligación externa (también must).'), ('don’t have to', False, 'Al revés.'), ('might', False, 'No.'), ('could', False, 'No.')]),
        dict(q='«She ___ swim when she was four.»', o=[('could', True, 'Capacidad pasada.'), ('can', False, 'Presente.'), ('must', False, 'No.'), ('should', False, 'No.')]),
        dict(q='«They’re not answering. They ___ out.»', o=[('must have gone', True, 'Deducción pasada segura.'), ('must go', False, 'No.'), ('should go', False, 'No.'), ('can’t go', False, 'No.')]),
        dict(q='«You look tired. You ___ go to bed.»', o=[('should', True, 'Consejo.'), ('mustn’t', False, 'No.'), ('can’t', False, 'No.'), ('may', False, 'No.')]),
    ],
    trucos=['Gradúa la seguridad: must > may/might/could > can’t.', 'En pasado: modal + have + participio.', 'Have to cambia de tiempo; must no.'],
    errores=['Confundir mustn’t y don’t have to.', 'Poner to tras un modal (must to).', 'Usar has to be para deducir.'],
    videos=[('9wVe8IylVJY', 'Modal verbs: must, have to, can y should explicados en español', 'Inglés fácil con Miss Esperanza')],
    mas=r'''<p>Escribe las normas de tu instituto con must, mustn’t, have to y don’t have to, y añade tres consejos con should.</p>''',
)
