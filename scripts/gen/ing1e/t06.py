from svgs import *
from ._fig import tabla


def figs():
    rows = [('go', 'went', AC), ('have', 'had', C2), ('get', 'got', C3), ('make', 'made', C4), ('see', 'saw', C5), ('eat', 'ate', C6),
            ('take', 'took', AC), ('come', 'came', C2), ('buy', 'bought', C3), ('do', 'did', C4)]
    f1 = tabla(rows, x2=90, size=13, label='Top ten irregular verbs')
    rows2 = [('First', 'para empezar', AC), ('Then / Next', 'para seguir', C2), ('After that', 'después de eso', C3), ('Suddenly', 'de repente', C4), ('Finally / In the end', 'para terminar', C5)]
    f2 = tabla(rows2, x2=150, size=12.5, label='Sequencers for a story')
    return [('Irregulares', f1, 'Los irregulares se aprenden de memoria; repasa unos pocos cada día.'),
            ('Contar una historia', f2, 'Los conectores ordenan los hechos y hacen el relato más claro.')]


T = dict(
    n=6, id='past-irregular', titulo='Past simple: irregular verbs and stories', bloque='Grammar', saberes=['A4', 'A3', 'A7'],
    objetivo='Usar los verbos irregulares más frecuentes en pasado, preguntar y responder sobre experiencias pasadas y escribir un relato breve ordenado con conectores.',
    flash=[
        'Irregulares: go → went, have → had, see → saw…',
        'Negativa y pregunta igual que los regulares: didn’t go, Did you go?',
        'Preguntas con wh-: Where did you go? What did you eat?',
        'Conectores: first, then, after that, suddenly, finally.',
        'Relato: presentación, problema y final.',
    ],
    cero=[
        'Algunos verbos no siguen la regla del -ed.',
        'Solo cambian en la afirmativa: en negativa y pregunta va did + base.',
        'Con los irregulares ya puedes contar tus vacaciones.',
    ],
    fondo=[
        ('Verbos irregulares', r'''<p>Su pasado no termina en -ed y hay que memorizarlo: <i>go → went, see → saw, eat → ate, buy → bought, write → wrote, swim → swam, come → came, take → took, get → got</i>. En negativa y pregunta se usan <b>didn’t / did</b> + forma base: <i>I didn’t go. Did you see the fireworks?</i></p>'''),
        ('Preguntar por el pasado', r'''<p><i>Where did you go last summer? — We went to Águilas. What did you do? — We swam and ate ice cream. Who did you go with? How did you get there? — By car.</i> Respuestas cortas: <i>Yes, I did. / No, I didn’t.</i></p>'''),
        ('Escribir una historia', r'''<p>Un relato breve tiene <b>introducción</b> (cuándo, dónde, quién), <b>desarrollo</b> (qué pasó, con un problema o sorpresa) y <b>final</b>. Usa conectores de secuencia y adjetivos: <i>Last Saturday I went to Calblanque with my cousins. First, we swam. Then we had a picnic. Suddenly, the wind started and our umbrella flew away! Finally, a kind man caught it.</i></p>
<div class="box trap"><b>Cuidado</b> <i>Did you <b>go</b>?</i>, no *Did you went?</div>'''),
    ],
    reel='i1e-t6-irregular', sim=('irregular', 'Irregular verb cards', 'Elige un verbo, piensa su pasado y comprueba; escucha también su pronunciación.'),
    ejemplos=[
        dict(t='Pasado', enun='Write the past: write, swim, buy, think, give.',
             sol='<p>Irregulares.</p><p class="sol-ok">wrote, swam, bought, thought, gave.</p>'),
        dict(t='Preguntas', enun='Write questions for the answers: «I went to Lorca.» «I ate paella.»',
             sol='<p>Wh- + did + sujeto + base.</p><p class="sol-ok">Where did you go? What did you eat?</p>'),
        dict(t='Relato', enun='Order and connect: we got lost / we went to the mountains / a farmer helped us.',
             sol='<p>Usa first, then, finally.</p><p class="sol-ok">First, we went to the mountains. Then we got lost. Finally, a farmer helped us.</p>'),
    ],
    test=[
        dict(q='The past of «buy» is…', o=[
            ('bought', True, 'Irregular.'),
            ('buyed', False, 'Es irregular.'),
            ('brought', False, 'Es el de bring.'),
            ('buied', False, 'No.')]),
        dict(q='We ___ to the cinema last night.', o=[
            ('went', True, 'Pasado de go.'),
            ('goed', False, 'No.'),
            ('go', False, 'Presente.'),
            ('gone', False, 'Es participio.')]),
        dict(q='Did she ___ the email?', o=[
            ('write', True, 'Forma base tras did.'),
            ('wrote', False, 'Did ya lleva el pasado.'),
            ('written', False, 'No.'),
            ('writes', False, 'No.')]),
        dict(q='Which word introduces a surprise in a story?', o=[
            ('Suddenly', True, 'De repente.'),
            ('Finally', False, 'Final.'),
            ('First', False, 'Inicio.'),
            ('Then', False, 'Secuencia.')]),
    ],
    trucos=['Aprende los irregulares en grupos que suenan igual: bought, brought, thought, caught.', 'Did + base.', 'Historia: cuándo, dónde, quién → qué pasó → final.'],
    errores=['*Did you went?', '*goed, *buyed.', 'Contar todo sin conectores.'],
    videos=[('7oVxxDkyMFg', 'Verbos regulares e irregulares: el past simple', 'Easy English Now')],
    mas=r'''<p>Escribe una historia de 80 palabras que empiece por «Last summer something strange happened in…». Usa al menos ocho verbos irregulares y cuatro conectores.</p>''',
)
