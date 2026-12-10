from svgs import *
from ._fig import tabla


def figs():
    rows = [('can / could', 'capacidad, permiso, petición', AC), ('must', 'obligación personal, deducción segura', C2), ('have to', 'obligación externa (normas)', C3),
            ('mustn’t', 'prohibición', C4), ('don’t have to', 'no es necesario', C5), ('should', 'consejo', C6), ('may / might', 'posibilidad', MU)]
    f1 = tabla(rows, x2=135, size=12.5, label='Verbos modales')
    rows2 = [('100 %', 'must be: It must be Ana', C6), ('50 %', 'may / might / could be', C3), ('0 %', 'can’t be: It can’t be true', C4)]
    f2 = tabla(rows2, x2=100, size=13, label='Modales de deducción')
    return [('Usos', f1, 'Los modales no llevan -s ni do/does, y van seguidos de infinitivo sin to.'),
            ('Deducción', f2, 'Según lo seguros que estemos, elegimos un modal u otro.')]


T = dict(
    n=6, id='modals', titulo='Modal verbs', bloque='Grammar', saberes=['A4', 'A3'],
    objetivo='Usar los verbos modales para expresar capacidad, permiso, obligación, prohibición, consejo, posibilidad y deducción, distinguiendo mustn’t y don’t have to.',
    flash=[
        'Modal + infinitivo sin to; sin -s en 3.ª persona; negativa con not.',
        'must (obligación personal) / have to (externa).',
        'mustn’t = prohibido; don’t have to = no hace falta.',
        'should = consejo; may/might = quizá.',
        'Deducción: must (seguro), might (posible), can’t (imposible).',
    ],
    cero=[
        'Los modales son verbos que añaden matices: poder, deber, quizá…',
        'Son muy regulares: no cambian con el sujeto.',
        'Atención a las parejas que se parecen pero significan cosas distintas.',
    ],
    fondo=[
        ('Capacidad y permiso', r'''<p><b>can</b> (puedo/sé), <b>could</b> (podía o petición educada), <b>be able to</b> para otros tiempos: <i>I’ll be able to drive next year</i>. Permiso: <i>Can I go out? May I come in?</i> (más formal).</p>'''),
        ('Obligación y consejo', r'''<p><b>must</b>: obligación que siente quien habla (<i>I must study more</i>). <b>have to</b>: obligación externa (<i>We have to wear a uniform</i>). <b>mustn’t</b>: prohibición (<i>You mustn’t swim when the red flag is up</i>). <b>don’t have to</b>: falta de necesidad (<i>You don’t have to come if you’re tired</i>). <b>should</b>: consejo (<i>You should wear sun cream</i>).</p>'''),
        ('Posibilidad y deducción', r'''<p><b>may/might/could</b>: algo posible: <i>It might rain later</i>. Deducción: <i>She <b>must</b> be tired, she’s been training all day</i>; <i>That <b>can’t</b> be Jorge, he’s in Dublin</i>.</p>
<div class="box trap"><b>Cuidado</b> mustn’t (prohibido) ≠ don’t have to (no es obligatorio).</div>'''),
    ],
    reel='i4-t6-modals', sim=('certainty', 'How sure are you?', 'Mueve el deslizador de seguridad: verás qué modal corresponde y una frase de ejemplo en presente y en pasado.'),
    ejemplos=[
        dict(t='Prohibición o no necesidad', enun='Complete: «You ___ use your phone in the exam» / «It’s Saturday: I ___ get up early.»',
             sol='<p>Prohibido → mustn’t; no hace falta → don’t have to.</p><p class="sol-ok">mustn’t / don’t have to.</p>'),
        dict(t='Consejo', enun='Give advice: «I’ve got a headache.»',
             sol='<p>should + infinitivo.</p><p class="sol-ok">You should drink some water and rest.</p>'),
        dict(t='Deducción', enun='«The lights are off and nobody answers.» Make a deduction.',
             sol='<p>Estamos casi seguros.</p><p class="sol-ok">They must be out.</p>'),
    ],
    test=[
        dict(q='She ___ speak three languages.', o=[
            ('can', True, 'Capacidad.'),
            ('cans', False, 'Los modales no llevan -s.'),
            ('can to', False, 'Sin to.'),
            ('must to', False, 'No.')]),
        dict(q='You ___ pay: the museum is free on Sundays.', o=[
            ('don’t have to', True, 'No es necesario.'),
            ('mustn’t', False, 'Sería prohibido.'),
            ('can’t', False, 'No.'),
            ('shouldn’t to', False, 'No.')]),
        dict(q='He’s been running for two hours. He ___ be exhausted.', o=[
            ('must', True, 'Deducción casi segura.'),
            ('can’t', False, 'Es lo contrario.'),
            ('should to', False, 'No.'),
            ('has', False, 'No.')]),
        dict(q='I think you ___ apologise to her.', o=[
            ('should', True, 'Consejo.'),
            ('must to', False, 'No.'),
            ('may', False, 'No es consejo.'),
            ('can’t', False, 'No.')]),
    ],
    trucos=['Modal + verbo sin to, siempre.', 'Piensa: ¿quién impone la obligación?', 'Para el pasado: had to, could, was able to.'],
    errores=['*He musts.', '*You must to go.', 'Confundir mustn’t y don’t have to.'],
    videos=[('9wVe8IylVJY', 'Modal verbs: must, have to, can y should explicados en español', 'Inglés fácil con Miss Esperanza')],
    mas=r'''<p>Escribe las normas de la piscina o de la playa en inglés (must, mustn’t, have to, can) y conviértelas en un cartel para turistas.</p>''',
)
