from svgs import *
from ._fig import tabla


def figs():
    rows = [('Zero', 'If + present, present: If you heat ice, it melts', AC), ('First', 'If + present, will: If it rains, we’ll stay in', C2),
            ('Second', 'If + past, would: If I won, I’d travel', C3), ('Third', 'If + had + part., would have + part.', C4)]
    f1 = tabla(rows, x2=90, size=12.5, label='Tipos de condicionales')
    rows2 = [('unless', 'a menos que = if not', AC), ('as long as', 'siempre que', C2), ('in case', 'por si', C3), ('I wish + past', 'ojalá (presente)', C4)]
    f2 = tabla(rows2, x2=130, size=12.5, label='Otros nexos y deseos')
    return [('Condicionales', f1, 'Cada tipo indica cómo de real o probable es la condición.'),
            ('Nexos', f2, 'unless equivale a if… not; in case, a «por si acaso».')]


T = dict(
    n=7, id='conditionals', titulo='Conditionals and wishes', bloque='Grammar', saberes=['A4', 'A3'],
    objetivo='Formar condicionales de tipo 0, 1, 2 y 3, usar unless e in case, y expresar deseos sobre el presente con I wish.',
    flash=[
        'Zero: verdades generales. First: futuro probable.',
        'Second: situación imaginaria (If I were you…).',
        'Third: pasado irreal (If I had known…).',
        'No will en la oración con if.',
        'I wish + past = me gustaría que fuera distinto ahora.',
    ],
    cero=[
        '«Si estudias, aprobarás» → If you study, you’ll pass.',
        '«Si tuviera dinero, viajaría» → If I had money, I would travel.',
        'Si la parte con if va delante, lleva coma.',
    ],
    fondo=[
        ('Zero y first', r'''<p><b>Zero</b>: <i>If you <b>don’t water</b> plants, they <b>die</b></i>. <b>First</b>: <i>If we <b>leave</b> now, we’<b>ll catch</b> the train to Águilas</i>. En la oración con <i>if</i> no se usa will.</p>'''),
        ('Second y third', r'''<p><b>Second</b>: hipótesis imaginaria o improbable: <i>If I <b>lived</b> by the sea, I <b>would go</b> sailing every day</i>; <i>If I <b>were</b> you, I’d ask</i>. <b>Third</b>: hipótesis sobre el pasado: <i>If you <b>had told</b> me, I <b>would have helped</b> you</i>.</p>'''),
        ('unless, in case, wish', r'''<p><i><b>Unless</b> you hurry, you’ll be late</i> (= if you don’t hurry). <i>Take an umbrella <b>in case</b> it rains</i>. <i>I <b>wish</b> I <b>had</b> more free time</i> (ahora no tengo).</p>
<div class="box trap"><b>Cuidado</b> *If I will see her… → If I see her, I’ll tell her.</div>'''),
    ],
    reel='i4-t7-conditionals', sim=('conditional', 'Conditional builder', 'Elige el tipo de condicional y la situación: el simulador construye la frase y marca los tiempos de cada parte.'),
    ejemplos=[
        dict(t='First', enun='Complete: «If you ___ (not / hurry), you ___ (miss) the bus.»',
             sol='<p>Condición probable.</p><p class="sol-ok">don’t hurry / will miss.</p>'),
        dict(t='Second', enun='Complete: «If I ___ (be) the mayor, I ___ (build) more bike lanes.»',
             sol='<p>Situación imaginaria; were para todas las personas.</p><p class="sol-ok">were / would build.</p>'),
        dict(t='unless', enun='Rewrite with unless: «If you don’t study, you won’t pass.»',
             sol='<p>unless = if not.</p><p class="sol-ok">Unless you study, you won’t pass.</p>'),
    ],
    test=[
        dict(q='If it ___ tomorrow, we’ll go to the beach.', o=[
            ('is sunny', True, 'First conditional: presente tras if.'),
            ('will be sunny', False, 'No will tras if.'),
            ('was sunny', False, 'Sería second.'),
            ('had been sunny', False, 'Sería third.')]),
        dict(q='If I had a million euros, I ___ a house.', o=[
            ('would buy', True, 'Second conditional.'),
            ('will buy', False, 'Con past, would.'),
            ('bought', False, 'No.'),
            ('would have bought', False, 'Sería third.')]),
        dict(q='If she ___ harder, she would have passed.', o=[
            ('had studied', True, 'Third conditional.'),
            ('studied', False, 'Falta had.'),
            ('would study', False, 'No.'),
            ('has studied', False, 'No.')]),
        dict(q='I wish I ___ taller.', o=[
            ('were', True, 'Deseo sobre el presente: past.'),
            ('am', False, 'Tras wish, pasado.'),
            ('will be', False, 'No.'),
            ('be', False, 'No.')]),
    ],
    trucos=['Coma si el if va delante.', 'Second: «si + pasado» igual que en español «si tuviera».', 'unless ya es negativo: no le añadas not.'],
    errores=['*If I will…', '*If I would have…', '*Unless you don’t…'],
    videos=[('9JdfxQnwYgQ', 'Condicionales en inglés: zero, first, second y third', 'Actual Inglés')],
    mas=r'''<p>Juego en cadena: «If I won the lottery, I would buy a boat. If I bought a boat, I would…». Cada persona continúa con la consecuencia de la anterior.</p>''',
)
