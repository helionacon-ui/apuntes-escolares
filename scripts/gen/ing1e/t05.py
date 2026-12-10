from svgs import *
from ._fig import rejilla, tabla


def figs():
    f1 = rejilla(['was / were', 'regular verbs'],
                 [('Afirmativa', ['I/he/she/it was; we/you/they were', 'I played, she visited']), ('Negativa', ['wasn’t / weren’t', 'didn’t play']), ('Pregunta', ['Were you…? Was she…?', 'Did you play?'])],
                 w0=90, cw=180, rh=30, size=12, label='Past simple')
    rows = [('/t/', 'tras sonido sordo: walked, watched, stopped', AC), ('/d/', 'tras sonido sonoro: played, lived, cleaned', C2), ('/ɪd/', 'tras t o d: wanted, visited, needed', C4),
            ('-ied', 'study → studied', C3), ('doble consonante', 'stop → stopped', C5), ('Pistas', 'yesterday, last week, two days ago, in 2020', C6)]
    f2 = tabla(rows, x2=140, size=12.5, label='-ed: ortografía y pronunciación')
    return [('Pasado de be y regulares', f1, 'Con did el verbo vuelve a la forma base: Did you play? (no *played).'),
            ('Cómo suena -ed', f2, 'Solo se pronuncia como sílaba extra (/ɪd/) tras t o d.')]


T = dict(
    n=5, id='past-regular', titulo='Past simple: be and regular verbs', bloque='Grammar', saberes=['A4', 'A3'],
    objetivo='Usar el pasado de be (was/were) y de los verbos regulares en afirmativa, negativa e interrogativa, aplicar la ortografía y pronunciación de -ed y las expresiones de tiempo pasado.',
    flash=[
        'was (I, he, she, it) / were (you, we, they).',
        'Regulares: + -ed (played, visited).',
        'Negativa: didn’t + verbo base. Pregunta: Did + sujeto + verbo base?',
        '-ed suena /t/, /d/ o /ɪd/.',
        'yesterday, last…, … ago.',
    ],
    cero=[
        'Para contar lo que hiciste ayer necesitas el pasado.',
        'Muchos verbos solo añaden -ed.',
        'El pasado es igual para todas las personas (salvo was/were).',
    ],
    fondo=[
        ('Was / were', r'''<p><i>I was at home yesterday. My friends were at the beach. Was the film good? — Yes, it was. We weren’t tired.</i> Expresiones útiles: <i>there was / there were</i> (había): <i>There were a lot of people at the concert.</i></p>'''),
        ('Verbos regulares', r'''<p>Se añade <b>-ed</b>: <i>walk → walked</i>; <i>live → lived</i>; <i>study → studied</i>; <i>stop → stopped</i>. Negativa: <b>didn’t</b> + base: <i>We didn’t watch TV.</i> Pregunta: <b>Did</b> + sujeto + base: <i>Did you visit the Roman Theatre? — Yes, I did.</i></p>'''),
        ('Pronunciación y expresiones', r'''<p>La -ed suena <b>/t/</b> (<i>walked</i>), <b>/d/</b> (<i>played</i>) o <b>/ɪd/</b> (<i>wanted</i>). Expresiones de tiempo: <i>yesterday, last night, last summer, three days ago, in 2019, when I was six</i>. Van normalmente al final o al principio de la frase.</p>
<div class="box trap"><b>Cuidado</b> <i>Did you <b>watch</b>?</i>, no *Did you watched? El pasado ya lo lleva «did».</div>'''),
    ],
    reel='i1e-t5-past', sim=('ed', 'The -ed lab', 'Elige un verbo regular: verás su pasado, la regla de ortografía y cómo se pronuncia la -ed.'),
    ejemplos=[
        dict(t='Was / were', enun='Complete: «Where ___ you last night? — I ___ at my grandma’s.»',
             sol='<p>you → were; I → was.</p><p class="sol-ok">were / was.</p>'),
        dict(t='Negativa', enun='Make negative: «We visited the museum.»',
             sol='<p>didn’t + base.</p><p class="sol-ok">We didn’t visit the museum.</p>'),
        dict(t='Pronunciación', enun='Classify by the sound of -ed: watched, needed, cleaned.',
             sol='<p>/t/, /ɪd/, /d/.</p><p class="sol-ok">watched /t/, needed /ɪd/, cleaned /d/.</p>'),
    ],
    test=[
        dict(q='They ___ at school yesterday.', o=[
            ('were', True, 'they → were.'),
            ('was', False, 'Con they, were.'),
            ('are', False, 'Es pasado.'),
            ('did', False, 'No.')]),
        dict(q='___ you like the film?', o=[
            ('Did', True, 'Pregunta en pasado.'),
            ('Were', False, 'Con verbo principal, did.'),
            ('Do', False, 'Presente.'),
            ('Was', False, 'No.')]),
        dict(q='The past of «study» is…', o=[
            ('studied', True, 'Consonante + y → -ied.'),
            ('studyed', False, 'No.'),
            ('studed', False, 'No.'),
            ('studies', False, 'Presente.')]),
        dict(q='In which verb does -ed sound /ɪd/?', o=[
            ('visited', True, 'Tras t.'),
            ('played', False, '/d/.'),
            ('jumped', False, '/t/.'),
            ('opened', False, '/d/.')]),
    ],
    trucos=['Did se lleva el pasado.', 'Solo /ɪd/ tras t o d.', 'ago va detrás: two days ago.'],
    errores=['*Did you visited?', '*They was.', 'Pronunciar /ɪd/ en todos los verbos.'],
    videos=[('7oVxxDkyMFg', 'Verbos regulares e irregulares: el past simple', 'Easy English Now')],
    mas=r'''<p>Escribe un diario de tu último fin de semana con al menos diez verbos regulares en pasado. Subraya cada -ed con un color según su sonido.</p>''',
)
