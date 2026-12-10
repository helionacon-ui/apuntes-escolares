from svgs import *
from ._fig import tabla


def figs():
    rows = [('I / you / we / they', 'play — don’t play — Do you play?', AC), ('he / she / it', 'plays — doesn’t play — Does she play?', C2), ('-es', 'watch → watches, go → goes, do → does', C3),
            ('consonante + y', 'study → studies (pero play → plays)', C4), ('have', 'he has', C5)]
    f1 = tabla(rows, x2=150, size=12.5, label='Present simple')
    rows2 = [('07:15', 'I get up', AC), ('07:45', 'I have breakfast', C2), ('08:15', 'I go to school by bus', C3), ('14:30', 'I have lunch', C4), ('17:00', 'I do my homework', C5), ('22:00', 'I go to bed', C6)]
    f2 = tabla(rows2, x2=80, size=12.5, label='A typical day')
    return [('Forma', f1, 'Solo cambia la tercera persona del singular: añade -s y usa does.'),
            ('Rutinas', f2, 'La hora: at seven fifteen / at a quarter past seven.')]


T = dict(
    n=2, id='present-simple', titulo='Present simple: routines and habits', bloque='Grammar', saberes=['A4', 'A3', 'A5'],
    objetivo='Usar el present simple para hablar de rutinas, gustos y hechos, con la tercera persona, la negativa y las preguntas, los adverbios de frecuencia y las expresiones de tiempo.',
    flash=[
        'Rutinas, gustos y hechos: I play football on Saturdays.',
        'He/she/it: -s (plays), -es (watches), -ies (studies).',
        'Negativa: don’t / doesn’t + verbo base.',
        'Pregunta: Do / Does + sujeto + verbo base?',
        'Adverbios de frecuencia: always, usually, often, sometimes, never.',
    ],
    cero=[
        'El present simple es el presente de las costumbres.',
        'Con does, el verbo pierde la -s: Does she play? (no *plays).',
        'Like + -ing: I like reading.',
    ],
    fondo=[
        ('Afirmativa', r'''<p>Sujeto + verbo. En la <b>tercera persona del singular</b> se añade <b>-s</b>: <i>She lives in Molina de Segura.</i> Reglas: <b>-es</b> tras -s, -sh, -ch, -x, -o (<i>watches, goes</i>); consonante + y → <b>-ies</b> (<i>studies</i>). <i>Have</i> → <i>has</i>.</p>'''),
        ('Negativa y preguntas', r'''<p>Negativa: <b>don’t / doesn’t</b> + verbo base: <i>He doesn’t like fish.</i> Pregunta: <b>Do / Does</b> + sujeto + verbo base: <i>Do you walk to school? — Yes, I do.</i> Con partícula interrogativa: <i>What time does the bus leave? Where do you live?</i></p>'''),
        ('Frecuencia y tiempo', r'''<p>Los <b>adverbios de frecuencia</b> van delante del verbo y detrás de <i>be</i>: <i>I usually have toast. She is never late.</i> Otras expresiones van al final: <i>every day, once a week, at the weekend, on Mondays, in the morning</i>. Gustos: <i>like / love / hate + -ing</i>: <i>I love swimming at La Manga.</i></p>
<div class="box trap"><b>Cuidado</b> Con does el verbo va sin -s: <i>Does she <b>play</b>?</i></div>'''),
    ],
    reel='i1e-t2-routines', sim=('routine', 'Third person machine', 'Elige sujeto, verbo y tipo de frase: verás la forma correcta del present simple y la regla que se aplica.'),
    ejemplos=[
        dict(t='Tercera persona', enun='Write the he/she form: watch, study, play, go, fly.',
             sol='<p>Aplica la regla de cada terminación.</p><p class="sol-ok">watches, studies, plays, goes, flies.</p>'),
        dict(t='Negativa', enun='Make negative: «My cousin lives in Cieza.»',
             sol='<p>doesn’t + verbo base.</p><p class="sol-ok">My cousin doesn’t live in Cieza.</p>'),
        dict(t='Preguntas', enun='Write the question for the answer: «I get up at seven.»',
             sol='<p>What time + do + you + get up?</p><p class="sol-ok">What time do you get up?</p>'),
    ],
    test=[
        dict(q='My sister ___ TV every evening.', o=[
            ('watches', True, 'Tercera persona: -es.'),
            ('watch', False, 'Falta -es.'),
            ('watchs', False, 'Tras -ch, -es.'),
            ('is watch', False, 'No.')]),
        dict(q='___ your father work in Cartagena?', o=[
            ('Does', True, 'He/she/it: does.'),
            ('Do', False, 'Tercera persona.'),
            ('Is', False, 'No.'),
            ('Has', False, 'No.')]),
        dict(q='They ___ like spinach.', o=[
            ('don’t', True, 'They: don’t.'),
            ('doesn’t', False, 'Solo con he/she/it.'),
            ('aren’t', False, 'No.'),
            ('not', False, 'Falta el auxiliar.')]),
        dict(q='Choose the correct order.', o=[
            ('I always have breakfast at home.', True, 'El adverbio va delante del verbo.'),
            ('I have always breakfast at home.', False, 'No.'),
            ('Always I have breakfast at home.', False, 'No es lo habitual.'),
            ('I have breakfast always at home.', False, 'No.')]),
    ],
    trucos=['He, she, it: ¡no olvides la -s!', 'Does se lleva la -s: Does she play?', 'Adverbio delante del verbo, detrás de be.'],
    errores=['*She play.', '*Does he plays?', '*I like swim (→ I like swimming).'],
    videos=[('PHi80Uu1zYw', 'Present simple: inglés para hablantes de español', 'luisthree')],
    mas=r'''<p>Entrevista a un familiar sobre su rutina diaria y escribe un párrafo en tercera persona: «My grandmother gets up at…». Revisa todas las -s.</p>''',
)
