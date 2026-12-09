from svgs import *
from ._fig import tabla


def figs():
    rows = [('will', 'predicción, decisión espontánea, promesa: I’ll help you.', AC), ('be going to', 'intención, predicción con pruebas: It’s going to rain.', C2),
            ('Present continuous', 'plan acordado: I’m meeting Ana tomorrow.', C3), ('Present simple', 'horarios: The bus leaves at 7.', C4),
            ('Future continuous', 'acción en curso en el futuro: This time tomorrow I’ll be flying.', C5), ('Future perfect', 'terminado antes de: By June I’ll have finished.', C6)]
    f1 = tabla(rows, w=600, x2=150, size=12.5, label='Formas de futuro')
    rows = [('Probable', 'will probably / is likely to', AC), ('Seguro', 'will definitely / is bound to', C2), ('A punto', 'be about to', C4), ('Time clauses', 'when / as soon as + presente: When I finish, I’ll call you.', C6)]
    f2 = tabla(rows, w=600, x2=110, size=12.5, label='Grados de seguridad y oraciones temporales')
    return [('Futuros', f1, 'El inglés elige el futuro según la intención y las pruebas.'),
            ('Matices', f2, 'Tras when, as soon as, until… no se usa will.')]


T = dict(
    n=3, id='future', titulo='Future forms', bloque='Grammar', saberes=['A4', 'A3'],
    objetivo='Elegir entre will, be going to, el present continuous y el present simple para hablar del futuro, y usar el future continuous y el future perfect.',
    flash=[
        'will: predicciones, decisiones en el momento, ofertas y promesas.',
        'be going to: planes ya decididos y predicciones basadas en lo que vemos.',
        'Present continuous: citas y planes acordados; present simple: horarios.',
        'Future continuous: will be + -ing. Future perfect: will have + participio.',
        'Después de when, as soon as, before, until → presente, no will.',
    ],
    cero=[
        'En español usamos «voy a», «iré» o «quedo mañana»; el inglés también distingue.',
        'Si ya lo has decidido antes, usa going to.',
        'Si lo decides ahora mismo, usa will.',
    ],
    fondo=[
        ('Will y going to', r'''<p><i>The phone's ringing. — I'<b>ll</b> get it!</i> (decisión espontánea). <i>I'<b>m going to</b> study Medicine</i> (plan). <i>Look at the sky: it'<b>s going to</b> rain</i> (prueba visible). <i>I think Murcia <b>will</b> win</i> (opinión sin pruebas). Las promesas y ofertas van con will: <i>I'll lend you my notes.</i></p>'''),
        ('Presentes con valor de futuro', r'''<p>El <b>present continuous</b> para planes acordados con otras personas, a menudo con hora o fecha: <i>We'<b>re playing</b> a match on Saturday.</i> El <b>present simple</b> para horarios oficiales: <i>The train to Madrid <b>leaves</b> at 8.15.</i></p>'''),
        ('Future continuous y future perfect', r'''<p><i>This time next week I'<b>ll be lying</b> on the beach</i> (en curso en un momento futuro). <i>By the end of the course we'<b>ll have read</b> three books</i> (terminado antes de un momento futuro, con <i>by</i>).</p>'''),
        ('Oraciones temporales', r'''<p>Tras <i>when, as soon as, before, after, until</i> y también <i>if</i>, el inglés usa presente aunque la idea sea futura: <i>I'll text you <b>when I arrive</b></i>, no <i>when I will arrive</i>. Igual que en español: «cuando llegue».</p>
<div class="box trap"><b>Cuidado</b> <i>Shall</i> se usa sobre todo para ofrecer o sugerir: <i>Shall I open the window? Shall we go?</i></div>'''),
    ],
    reel='i1-t3-future', sim=('future', 'Choose the future', 'Lee cada situación y elige la forma de futuro más natural. Verás la explicación.'),
    ejemplos=[
        dict(t='Decisión o plan', enun='Complete: A: «We’ve run out of milk.» B: «Really? I ___ (buy) some.» / A: «Why are you wearing trainers?» B: «I ___ (go) for a run.»',
             sol=r'''<p class="sol-ok">I'll buy (decisión ahora) · I'm going to go (plan previo).</p>'''),
        dict(t='Future perfect', enun='Complete: «By 2030, scientists ___ (find) a solution to the problem.»',
             sol=r'''<p class="sol-ok">will have found.</p>'''),
        dict(t='Oración temporal', enun='Correct the mistake: «I will call you when I will get home.»',
             sol=r'''<p class="sol-ok">I will call you when I get home.</p>'''),
    ],
    test=[
        dict(q='«Look out! You ___ fall!»', o=[('are going to', True, 'Prueba visible.'), ('will', False, 'Menos natural.'), ('are falling', False, 'No.'), ('fall', False, 'No.')]),
        dict(q='«The film ___ at 9.30 tonight.»', o=[('starts', True, 'Horario.'), ('is going to start', False, 'Menos natural.'), ('will have started', False, 'No.'), ('starting', False, 'No.')]),
        dict(q='«Don’t worry, I ___ tell anyone.»', o=[('won’t', True, 'Promesa.'), ('am not going', False, 'Incompleto.'), ('don’t', False, 'No.'), ('am not telling', False, 'No es promesa.')]),
        dict(q='«This time tomorrow I ___ my exam.»', o=[('will be doing', True, 'Future continuous.'), ('will do', False, 'No.'), ('do', False, 'No.'), ('have done', False, 'No.')]),
    ],
    trucos=['¿Decidido antes? going to. ¿Ahora? will.', 'Con hora y otra persona: present continuous.', 'By + fecha → future perfect.'],
    errores=['Usar will después de when.', 'Usar present simple para planes personales.', 'Olvidar «be» en be going to.'],
    videos=[('knIzG__84CE', 'Diferencia entre will y going to', 'Inglés Paso a Paso con Lucie')],
    mas=r'''<p>Escribe tus planes para el verano con tres formas de futuro distintas y explica por qué has elegido cada una.</p>''',
)
