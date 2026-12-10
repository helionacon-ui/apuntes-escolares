from svgs import *
from ._fig import tabla


def figs():
    rows = [('Present simple', 'hábitos y verdades: I study every day', AC), ('Present continuous', 'ahora o temporal: I’m studying now', C2),
            ('Futuro planeado', 'I’m meeting Ana tomorrow', C3), ('Stative verbs', 'like, love, know, want, need: no -ing', C4)]
    f1 = tabla(rows, x2=170, size=12.5, label='Present simple y continuous')
    rows2 = [('Siempre', 'always', AC), ('Normalmente', 'usually', C2), ('A menudo', 'often', C3), ('A veces', 'sometimes', C5),
             ('Casi nunca', 'hardly ever', C4), ('Nunca', 'never', MU)]
    f2 = tabla(rows2, x2=130, size=13, label='Adverbios de frecuencia')
    return [('Dos presentes', f1, 'El simple describe rutinas; el continuo, lo que pasa ahora o es temporal.'),
            ('Frecuencia', f2, 'Van delante del verbo principal y detrás de «be»: She is always late.')]


T = dict(
    n=1, id='present', titulo='Present simple and present continuous', bloque='Grammar', saberes=['A4', 'A3'],
    objetivo='Usar el present simple y el present continuous para hablar de rutinas, acciones en curso y planes, colocar los adverbios de frecuencia y reconocer los verbos de estado.',
    flash=[
        'Present simple: hábitos, horarios, verdades. 3.ª persona: -s (she plays, he watches).',
        'Present continuous: am/is/are + -ing; acciones en este momento o temporales.',
        'Adverbios de frecuencia: delante del verbo, detrás de be.',
        'Stative verbs (like, know, want, believe) no suelen ir en continuo.',
        'Present continuous también para planes ya organizados.',
    ],
    cero=[
        'En español «estudio» puede ser rutina o ahora; en inglés se distinguen.',
        'I study = estudio (normalmente). I’m studying = estoy estudiando (ahora).',
        'Fíjate en las pistas: every day, usually → simple; now, at the moment → continuous.',
    ],
    fondo=[
        ('Present simple', r'''<p>Forma: sujeto + verbo (+ <b>-s/-es</b> en he/she/it). Negativa e interrogativa con <b>do/does</b>: <i>She doesn’t like horror films. Do you play tennis?</i> Uso: rutinas (<i>I get up at 7</i>), hechos (<i>Water boils at 100 °C</i>), horarios (<i>The bus to Mazarrón leaves at 9</i>).</p>'''),
        ('Present continuous', r'''<p>Forma: <b>am/is/are + -ing</b>. Uso: lo que ocurre ahora (<i>Look! It’s raining</i>), situaciones temporales (<i>I’m staying with my cousins this week</i>), cambios (<i>The town is growing</i>) y planes cerrados (<i>We’re visiting the Roman Theatre on Saturday</i>). Ortografía: <i>make → making, swim → swimming, lie → lying</i>.</p>'''),
        ('Verbos de estado', r'''<p>Expresan estados, no acciones: <i>like, love, hate, want, need, know, understand, believe, belong, seem</i>. No suelen ir en continuo: <i>I <b>know</b> the answer</i> (no *I’m knowing). Algunos cambian de sentido: <i>I think it’s good</i> (opinión) / <i>I’m thinking about it</i> (proceso).</p>
<div class="box trap"><b>Cuidado</b> No olvides la -s de la tercera persona: <i>He lives in Lorca</i>.</div>'''),
    ],
    reel='i4-t1-present', sim=('tenses', 'Tense timeline', 'Elige un tiempo verbal: verás en la línea de tiempo cuándo ocurre la acción, su estructura y un ejemplo.'),
    ejemplos=[
        dict(t='Elegir el tiempo', enun='Complete: «My brother usually ___ (walk) to school, but today he ___ (take) the bus.»',
             sol='<p>«usually» → simple; «today», situación distinta → continuous.</p><p class="sol-ok">walks / is taking.</p>'),
        dict(t='Frecuencia', enun='Put the adverb in the right place: «She is late for class.» (never)',
             sol='<p>Con «be», el adverbio va detrás.</p><p class="sol-ok">She is never late for class.</p>'),
        dict(t='Stative', enun='Correct the mistake: «I’m wanting a new phone.»',
             sol='<p>«want» es un verbo de estado.</p><p class="sol-ok">I want a new phone.</p>'),
    ],
    test=[
        dict(q='Water ___ at 100 °C.', o=[
            ('boils', True, 'Verdad general.'),
            ('is boiling', False, 'No es algo que pase solo ahora.'),
            ('boil', False, 'Falta la -s.'),
            ('boiling', False, 'Falta el verbo.')]),
        dict(q='Listen! Someone ___ the piano.', o=[
            ('is playing', True, '«Listen!» indica que ocurre ahora.'),
            ('plays', False, 'No es una rutina.'),
            ('play', False, 'No.'),
            ('played', False, 'No es pasado.')]),
        dict(q='___ your sister speak French?', o=[
            ('Does', True, 'Tercera persona: does.'),
            ('Do', False, 'Con he/she/it, does.'),
            ('Is', False, 'Con verbo principal se usa does.'),
            ('Has', False, 'No.')]),
        dict(q='Which verb is NOT normally used in the continuous?', o=[
            ('know', True, 'Verbo de estado.'),
            ('play', False, 'Es de acción.'),
            ('run', False, 'Es de acción.'),
            ('read', False, 'Es de acción.')]),
    ],
    trucos=['Busca las palabras pista: every, usually, now, at the moment.', 'Si puedes decir «estoy + -ndo», probablemente es continuous.', 'Repasa la ortografía del -ing.'],
    errores=['Olvidar la -s de he/she/it.', 'Usar stative verbs en -ing.', '*Do she like? → Does she like?'],
    videos=[('PHi80Uu1zYw', 'Present simple: inglés para hablantes de español', 'luisthree'), ('rTehLEHMruc', 'El presente continuo en inglés explicado en español', 'The English Grid - inglés sencillo')],
    mas=r'''<p>Graba un vídeo corto describiendo tu rutina (present simple) y lo que está pasando en tu calle ahora mismo (present continuous). Compártelo solo con tu clase.</p>''',
)
