from svgs import *
from ._fig import tabla


def figs():
    b = arrow_defs()
    y0 = 40
    b += line(20, y0, 405, y0, FG, 2, arrow=True)
    for x, t in [(120, 'past'), (230, 'NOW'), (340, 'future')]:
        b += line(x, y0 - 6, x, y0 + 6, FG, 2) + txt(x, y0 - 12, t, C4 if t == 'NOW' else MU, 12, 'middle', t == 'NOW')
    filas = [('Present perfect', 'have lived (desde antes hasta ahora)', 60, 230, AC, 'I have lived here since 2019.'),
             ('Past perfect', 'had left (antes de otro pasado)', 40, 120, C3, 'The bus had left when I arrived.'),
             ('Future perfect', 'will have finished (antes de un futuro)', 230, 340, C6, 'I will have finished by June.')]
    for k, (n, e, x1, x2, c, ej) in enumerate(filas):
        y = 78 + k * 48
        b += f'<rect x="{x1}" y="{y - 8}" width="{x2 - x1}" height="10" rx="4" fill="{c}" opacity=".55"/>'
        b += line(x2, y0 + 6, x2, y - 8, c, 1, '3 3')
        b += txt(14, y + 20, n, c, 12.5, 'start', True) + txt(140, y + 20, ej, FG, 12, 'start')
    f1 = svg(420, 230, b, 'Línea de tiempo de los tiempos perfectos')
    rows = [('since', 'punto de inicio: since 2019, since Monday', AC), ('for', 'duración: for three years, for ages', C3), ('ago', 'pasado simple: two years ago', C6),
            ('yet / already', 'present perfect: haven’t … yet; have already …', C5), ('by the time', 'past / future perfect: by the time we arrived…', C4),
            ('when / while', 'past simple / past continuous', MU), ('this time tomorrow', 'future continuous', AC)]
    f2 = tabla(rows, x2=160, label='Expresiones temporales y el tiempo verbal que piden')
    return [('Los tiempos perfectos', f1, 'Un tiempo perfecto mira hacia atrás desde un momento: ahora (present perfect), un pasado (past perfect) o un futuro (future perfect).'),
            ('Marcadores temporales', f2, 'Las expresiones de tiempo te dicen qué tiempo verbal pide el hueco.')]


T = dict(
    n=4, id='tenses', titulo='Verb tenses: present, past, perfect and future', bloque='Grammar', saberes=['A4', 'A3'],
    objetivo='Elegir el tiempo verbal correcto según el momento y el aspecto (simple, continuo, perfecto) y reconocer los marcadores temporales que lo indican.',
    flash=[
        'Simple: hechos, hábitos, acciones completas. Continuous (be + -ing): acción en curso o temporal.',
        'Present perfect (have + participio): pasado conectado con el presente. Con since, for, yet, already, ever, just.',
        'Past simple: momento terminado y concreto (yesterday, in 2010, ago).',
        'Past perfect (had + participio): lo que pasó antes de otra acción pasada.',
        'Futuro: will (decisión, predicción), be going to (plan, evidencia), present continuous (cita fijada).',
    ],
    cero=[
        'En español también distinguimos «comí» y «he comido», o «como» y «estoy comiendo». El inglés hace lo mismo con dos ideas: el momento (presente, pasado, futuro) y el aspecto (simple, continuo, perfecto).',
        'Combinando momento y aspecto salen todos los tiempos: <i>I have been studying</i> = presente + perfecto + continuo.',
        'En el examen, el tiempo correcto lo marcan casi siempre las expresiones de tiempo de la frase.',
    ],
    fondo=[
        ('Present perfect frente a past simple', r'''<p><i>I <b>have visited</b> Cartagena twice</i> (en mi vida, hasta ahora) frente a <i>I <b>visited</b> Cartagena last summer</i> (momento terminado). Con <i>ago, yesterday, last…, in 2015</i> siempre past simple. Con <i>since</i> (desde) y <i>for</i> (durante), present perfect si la situación sigue: <i>She <b>has worked</b> at the port for ten years.</i></p>'''),
        ('Formas continuas', r'''<p>Acción en progreso en un momento (<i>At 9 pm I <b>was studying</b></i>), acción interrumpida (<i>I was cooking <b>when</b> the phone rang</i>), situación temporal (<i>I'<b>m living</b> with my aunt this month</i>) y duración hasta ahora (<i>It <b>has been raining</b> all morning</i>).</p>
<div class="box trap"><b>Cuidado</b> Los verbos de estado (<i>know, believe, want, belong, need, like</i>) no suelen ir en continuo: <i>I know</i>, no <i>I'm knowing</i>.</div>'''),
        ('El futuro', r'''<ul><li><b>will</b>: predicción sin pruebas, decisión en el momento, promesa: <i>I think it will rain.</i></li><li><b>be going to</b>: plan previo o predicción con pruebas: <i>Look at those clouds! It's going to rain.</i></li><li><b>present continuous</b>: plan fijado: <i>We're flying to Dublin on Friday.</i></li><li><b>future perfect</b>: terminado antes de un momento futuro: <i>By 2030 they will have built the new line.</i></li></ul>'''),
    ],
    reel='i-t4-tenses', sim=('tenses', 'Tense timeline', 'Elige un tiempo verbal: el simulador dibuja en la línea de tiempo cuándo ocurre la acción, da su estructura y un ejemplo.'),
    ejemplos=[
        dict(t='Perfecto o pasado', enun=r'''<p>Complete: <i>«The Mar Menor ___ (become) an internationally protected wetland (Ramsar site) in 1994, and since then many species ___ (return).»</i></p>''',
             sol=r'''<p><b>became</b> (fecha cerrada: 1994) · <b>have returned</b> (<i>since then</i>: desde entonces hasta ahora).</p>'''),
        dict(t='Past perfect', enun=r'''<p>Join with the past perfect: <i>«The concert started. Then we arrived at the Auditorio Víctor Villegas.»</i></p>''',
             sol=r'''<p><i>When we arrived at the Auditorio Víctor Villegas, the concert <b>had</b> already <b>started</b>.</i> La acción anterior va en <i>past perfect</i>.</p>'''),
        dict(t='Futuro', enun=r'''<p>Choose: <i>«I've bought the tickets: we ___ (see) the procession on Good Friday.»</i></p>''',
             sol=r'''<p><b>are going to see</b> o <b>are seeing</b>: es un plan decidido (ya tenemos las entradas). <i>Will see</i> no transmite esa idea de plan previo.</p>'''),
    ],
    test=[
        dict(q='«I ___ in Murcia since 2020.»', o=[
            ('have lived', True, 'since + situación que continúa: present perfect.'),
            ('lived', False, 'El past simple no conecta con el presente.'),
            ('live', False, 'Con since no se usa el presente simple.'),
            ('am living', False, 'Con since hace falta un tiempo perfecto.')]),
        dict(q='«When I got home, my brother ___ dinner, so I ate it cold.»', o=[
            ('had cooked', True, 'Lo hizo antes de que yo llegara.'),
            ('cooked', False, 'Sugiere que cocinó después.'),
            ('has cooked', False, 'No se mezcla present perfect en una narración en pasado.'),
            ('was cooking', False, 'Entonces estaría haciéndolo, no frío.')]),
        dict(q='«Look at that car! It ___.»', o=[
            ('is going to crash', True, 'Predicción con pruebas que vemos.'),
            ('will crash', False, 'Will es predicción sin pruebas.'),
            ('crashes', False, 'El presente simple no expresa esto.'),
            ('has crashed', False, 'Todavía no ha pasado.')]),
        dict(q='¿Qué frase es incorrecta?', o=[
            ('I am knowing the answer.', True, 'Know es verbo de estado: I know.'),
            ('I was reading when you called.', False, 'Correcta.'),
            ('She has just left.', False, 'Correcta.'),
            ('We will have finished by noon.', False, 'Correcta.')]),
    ],
    trucos=['Subraya los marcadores temporales: ago, since, for, by the time, yet.', 'Para una narración, el past perfect «retrocede» un paso.', 'Verbo de estado → nunca en -ing.'],
    errores=['«I have seen him yesterday» (con yesterday, past simple).', '«Since three years» (es for three years).', 'Usar will para planes ya decididos.'],
    videos=[('cY0Z_RWU10c', 'Past simple y present perfect: diferencias', 'Anoder Aprende Inglés'),
            ('Pz17XldbIGk', 'Present perfect y past perfect', 'Jesús Fresno Núñez')],
    mas=r'''<p>La <a href="https://learnenglish.britishcouncil.org/grammar" rel="noopener" target="_blank">gramática del British Council</a> explica cada tiempo verbal con ejercicios de autocorrección.</p>''',
)
