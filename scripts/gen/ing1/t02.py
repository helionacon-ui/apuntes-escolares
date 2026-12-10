from svgs import *
from ._fig import tabla


def figs():
    b = arrow_defs()
    y0 = 50
    b += line(20, y0, 520, y0, FG, 2, arrow=True)
    b += txt(470, y0 - 12, 'NOW', C4, 12, 'middle', True)
    b += f'<rect x="60" y="{y0 + 20}" width="160" height="12" rx="4" fill="{C2}" opacity=".6"/>' + txt(60, y0 + 50, 'past continuous: I was walking home…', C2, 12.5, 'start', True)
    b += f'<circle cx="170" cy="{y0 + 26}" r="7" fill="{AC}"/>' + txt(180, y0 + 72, '…when it started to rain (past simple)', AC, 12.5, 'start', True)
    b += f'<rect x="20" y="{y0 + 92}" width="60" height="12" rx="4" fill="{C6}" opacity=".6"/>' + txt(20, y0 + 122, 'past perfect: I had forgotten my umbrella.', C6, 12.5, 'start', True)
    f1 = svg(540, 190, b, 'Tiempos narrativos en una línea de tiempo')
    rows = [('Past simple', 'acciones terminadas en secuencia: I got up, had breakfast…', AC), ('Past continuous', 'fondo, acción interrumpida: was/were + -ing', C2),
            ('Past perfect', 'acción anterior a otra pasada: had + participio', C6), ('used to / would', 'hábitos pasados (would solo con acciones)', C4)]
    f2 = tabla(rows, w=600, x2=140, size=12.5, label='Tiempos para contar historias')
    return [('Narrar', f1, 'El fondo en continuous, los hechos en simple, lo anterior en perfect.'),
            ('Resumen', f2, 'Used to sirve para estados y acciones; would solo para acciones repetidas.')]


T = dict(
    n=2, id='narrative', titulo='Narrative tenses and past habits', bloque='Grammar', saberes=['A4', 'A3'],
    objetivo='Contar historias combinando past simple, past continuous y past perfect, y expresar hábitos pasados con used to y would.',
    flash=[
        'Past simple: hechos terminados (-ed o irregular: went, saw, took).',
        'Past continuous: was/were + -ing para el fondo o la acción interrumpida.',
        'Past perfect: had + participio para lo que pasó antes.',
        'used to + infinitivo: hábitos o estados pasados que ya no ocurren.',
        'when + acción breve; while/as + acción larga.',
    ],
    cero=[
        '«Estaba andando cuando empezó a llover» → I was walking when it started to rain.',
        '«Ya se había ido» → He had already left.',
        '«De pequeño jugaba en la playa» → I used to play on the beach.',
    ],
    fondo=[
        ('Past simple y past continuous', r'''<p>El <b>past simple</b> cuenta los hechos uno tras otro: <i>We <b>arrived</b>, <b>left</b> our bags and <b>went</b> to the beach.</i> El <b>past continuous</b> describe el escenario o una acción larga que otra interrumpe: <i>The sun <b>was shining</b> and people <b>were swimming</b> when the storm <b>arrived</b>.</i> Con <i>while</i>, dos acciones largas simultáneas.</p>'''),
        ('Past perfect', r'''<p>Marca lo anterior a otro momento pasado: <i>When we got to the station, the train <b>had</b> already <b>left</b>.</i> Si el orden es evidente (con <i>after</i> o <i>before</i>), a veces basta el past simple. Existe también el <b>past perfect continuous</b> para la duración: <i>She was tired because she <b>had been running</b>.</i></p>'''),
        ('Used to y would', r'''<p><b>used to</b> expresa hábitos y estados pasados: <i>I <b>used to</b> live in Lorca. / I <b>didn't use to</b> like vegetables.</i> <b>would</b> solo con acciones repetidas, nunca con estados: <i>Every summer we <b>would</b> go to La Manga.</i> No confundas con <b>be used to + -ing</b> (estar acostumbrado): <i>I'm used to getting up early.</i></p>'''),
        ('Contar una historia', r'''<p>Una buena narración usa conectores temporales: <i>at first, then, after that, suddenly, as soon as, eventually, in the end</i>, y combina los tiempos para dar ritmo. Los verbos irregulares (<i>go-went-gone, see-saw-seen, take-took-taken</i>) hay que saberlos de memoria.</p>
<div class="box trap"><b>Cuidado</b> <i>Eventually</i> significa «finalmente», no «eventualmente».</div>'''),
    ],
    reel='i1-t2-narrative', sim=('narrative', 'Story builder', 'Completa la historia eligiendo el tiempo verbal de cada hueco: verás por qué es correcto o no.'),
    ejemplos=[
        dict(t='Interrupción', enun='Join: «I was having a shower. The phone rang.» (when)',
             sol=r'''<p class="sol-ok">I was having a shower when the phone rang.</p>'''),
        dict(t='Past perfect', enun='Complete: «When I got to the cinema, the film ___ (already / start).»',
             sol=r'''<p class="sol-ok">had already started.</p>'''),
        dict(t='Used to', enun='Rewrite: «When I was a child, I played in the huerta every afternoon. I don’t do it now.»',
             sol=r'''<p class="sol-ok">I used to play (o I would play) in the huerta every afternoon.</p>'''),
    ],
    test=[
        dict(q='«While I ___ TV, the lights went out.»', o=[('was watching', True, 'Acción larga interrumpida.'), ('watched', False, 'No da el fondo.'), ('had watched', False, 'No.'), ('watch', False, 'No.')]),
        dict(q='«She ___ a car, but she sold it.»', o=[('used to have', True, 'Estado pasado.'), ('would have', False, 'Would no va con estados.'), ('was having', False, 'No.'), ('has had', False, 'No.')]),
        dict(q='«By the time we arrived, they ___.»', o=[('had left', True, 'Anterior a llegar.'), ('left', False, 'Pierde el orden.'), ('were leaving', False, 'No.'), ('have left', False, 'No.')]),
        dict(q='Past of «take»:', o=[('took', True, 'take-took-taken.'), ('taked', False, 'Irregular.'), ('taken', False, 'Participio.'), ('tooken', False, 'No.')]),
    ],
    trucos=['When + acción corta; while + acción larga.', 'Pregunta: ¿qué pasó antes? → past perfect.', 'Repasa una lista de 60 verbos irregulares.'],
    errores=['Usar would con estados.', 'Confundir used to y be used to.', 'Abusar del past perfect.'],
    videos=[('VLj-Dbz-CWk', 'Past simple vs past continuous', 'Clases de inglés en español. Gramática fácil.')],
    mas=r'''<p>Escribe un relato de 150 palabras que empiece con «It was a hot August night in Cartagena…» y usa al menos dos past continuous y un past perfect.</p>''',
)
