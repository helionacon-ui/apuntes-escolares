from svgs import *
from ._fig import tabla


def figs():
    rows = [('Zero', 'If + present, present: If you heat ice, it melts.', AC), ('First', 'If + present, will: If it rains, we’ll stay home.', C2),
            ('Second', 'If + past, would: If I had more time, I’d learn Japanese.', C3), ('Third', 'If + past perfect, would have: If I had studied, I’d have passed.', C4)]
    f1 = tabla(rows, w=600, x2=80, size=12.5, label='Los cuatro condicionales')
    rows = [('unless', '= if … not: Unless you hurry, you’ll miss it.', AC), ('as long as / provided that', 'con tal de que', C2), ('in case', 'por si acaso', C3),
            ('I wish + past', 'deseo sobre el presente: I wish I lived by the sea.', C4), ('I wish + past perfect', 'arrepentimiento: I wish I hadn’t said that.', C6)]
    f2 = tabla(rows, w=600, x2=150, size=12.5, label='Otros nexos y deseos')
    return [('Tipos', f1, 'Real, probable, imaginario en presente e imaginario en pasado.'),
            ('Nexos y deseos', f2, 'If I were you… es la forma típica de dar consejo.')]


T = dict(
    n=7, id='conditionals', titulo='Conditionals and wishes', bloque='Grammar', saberes=['A4', 'A3'],
    objetivo='Construir condicionales de tipo 0, 1, 2 y 3, usar unless, as long as e in case, y expresar deseos y arrepentimiento con I wish e If only.',
    flash=[
        'Zero: verdades generales. First: situaciones probables.',
        'Second: situaciones imaginarias en el presente (If I were…).',
        'Third: pasado que no ocurrió (If I had known…).',
        'unless = if not; in case = por si.',
        'I wish + past (presente) / past perfect (pasado) / would (queja).',
    ],
    cero=[
        '«Si llueve, me quedo en casa» → If it rains, I’ll stay at home.',
        '«Si fuera rico, viajaría» → If I were rich, I would travel.',
        'La oración con if puede ir delante o detrás: si va delante, lleva coma.',
    ],
    fondo=[
        ('Zero y first', r'''<p><b>Zero</b>: hechos que siempre se cumplen: <i>If you <b>mix</b> blue and yellow, you <b>get</b> green.</i> <b>First</b>: futuro probable: <i>If we <b>leave</b> now, we'<b>ll catch</b> the train.</i> En la oración con <i>if</i> no se usa <i>will</i>.</p>'''),
        ('Second', r'''<p>Situación imaginaria o poco probable en el presente o el futuro: <i>If I <b>won</b> the lottery, I <b>would buy</b> a house in Calblanque</i>. Con el verbo <i>be</i> se prefiere <b>were</b> para todas las personas: <i>If I <b>were</b> you, I'd apologise.</i></p>'''),
        ('Third', r'''<p>Hipótesis sobre el pasado, que ya no se puede cambiar: <i>If you <b>had told</b> me, I <b>would have helped</b> you.</i> Se usa para lamentarse o criticar. Hay condicionales <b>mixtos</b>: <i>If I had studied Medicine, I would be a doctor now.</i></p>'''),
        ('Deseos', r'''<p><b>I wish / If only + past</b>: me gustaría que el presente fuera distinto: <i>I wish I <b>had</b> a bigger room.</i> <b>+ past perfect</b>: lamento sobre el pasado: <i>I wish I <b>had gone</b> to the concert.</i> <b>+ would</b>: queja sobre lo que hace otra persona: <i>I wish you <b>would</b> stop talking.</i></p>
<div class="box trap"><b>Cuidado</b> «If I would have…» es un error frecuente: en la oración con if va <i>had + participio</i>.</div>'''),
    ],
    reel='i1-t7-conditionals', sim=('conditional', 'Conditional builder', 'Elige el tipo de condicional y la situación: el simulador construye la frase y marca los tiempos de cada parte.'),
    ejemplos=[
        dict(t='First conditional', enun='Complete: «If you ___ (not / hurry), you ___ (miss) the bus.»',
             sol=r'''<p class="sol-ok">don't hurry · will miss. (o: Unless you hurry, you'll miss the bus.)</p>'''),
        dict(t='Second conditional', enun='Advice: «I’ve had a toothache for a week.» (If I were you…)',
             sol=r'''<p class="sol-ok">If I were you, I would go to the dentist.</p>'''),
        dict(t='Third conditional', enun='Join: «I didn’t know it was your birthday. I didn’t buy you a present.»',
             sol=r'''<p class="sol-ok">If I had known it was your birthday, I would have bought you a present.</p>'''),
    ],
    test=[
        dict(q='«If I ___ you, I wouldn’t do that.»', o=[('were', True, 'Second, consejo.'), ('am', False, 'No.'), ('would be', False, 'No en la parte con if.'), ('had been', False, 'Third.')]),
        dict(q='«If it ___ tomorrow, we’ll cancel the trip.»', o=[('rains', True, 'First: presente.'), ('will rain', False, 'No con if.'), ('rained', False, 'Second.'), ('would rain', False, 'No.')]),
        dict(q='«I wish I ___ harder last year.»', o=[('had studied', True, 'Lamento sobre el pasado.'), ('studied', False, 'Presente.'), ('would study', False, 'No.'), ('study', False, 'No.')]),
        dict(q='«___ you study, you won’t pass.»', o=[('Unless', True, '= if you don’t.'), ('If', False, 'Cambia el sentido.'), ('In case', False, 'Por si.'), ('As long as', False, 'Con tal de que.')]),
    ],
    trucos=['Nunca will ni would en la parte con if.', 'If I were you = consejo.', 'Third: had + participio / would have + participio.'],
    errores=['«If I will…».', '«If I would have known…».', 'Confundir in case con if.'],
    videos=[('9JdfxQnwYgQ', 'Condicionales en inglés: zero, first, second y third', 'Actual Inglés')],
    mas=r'''<p>Escribe una cadena de condicionales: «If I had more free time, I would… If I…» al menos cinco eslabones.</p>''',
)
