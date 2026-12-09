from svgs import *
from ._fig import tabla, frase


def figs():
    filas = [('Zero', 'If + present, present', 'If you heat ice, it melts.', 'siempre cierto', MU),
             ('First', 'If + present, will + inf.', 'If it rains, we will stay in.', 'posible, real', AC),
             ('Second', 'If + past, would + inf.', 'If I had a car, I would drive.', 'imaginario ahora', C3),
             ('Third', 'If + past perfect, would have + part.', 'If I had studied, I would have passed.', 'pasado irreal', C4),
             ('Mixed', 'If + past perfect, would + inf.', 'If I had saved, I would be rich now.', 'pasado → presente', C6)]
    b = ''
    for k, (n, e, ej, s, c) in enumerate(filas):
        y = 8 + k * 46
        b += f'<rect x="8" y="{y}" width="404" height="40" rx="6" fill="{c}" opacity=".1" stroke="{c}"/>'
        b += txt(16, y + 17, n, c, 13, 'start', True) + txt(76, y + 17, e, FG, 12, 'start') + txt(404, y + 17, s, MU, 11, 'end')
        b += txt(76, y + 33, ej, FG, 12, 'start', italic=True)
    f1 = svg(420, 240, b, 'Tabla de los tipos de oraciones condicionales')
    rows = [('I wish + past', 'deseo presente: I wish I lived here.', AC), ('I wish + past perfect', 'lamento pasado: I wish I had gone.', C4),
            ('I wish + would', 'queja: I wish you would listen.', C3), ('If only…', 'igual que wish, más intenso', C5),
            ('unless', '= if … not (unless you hurry)', C6), ('provided / as long as', '= solo si', MU)]
    f2 = tabla(rows, x2=170, size=12, label='Deseos con wish e if only y alternativas a if')
    return [('Los condicionales', f1, 'El tiempo de la oración con if marca lo real o lo imaginario: un paso atrás en el tiempo = menos real.'),
            ('Wish, if only y unless', f2, 'Wish también «retrocede» un tiempo: deseo presente con pasado; lamento pasado con past perfect.')]


T = dict(
    n=5, id='conditional', titulo='Conditionals and wishes', bloque='Grammar', saberes=['A4', 'A3'],
    objetivo='Formar y transformar oraciones condicionales (tipos 0, 1, 2, 3 y mixtas), expresar deseos con wish e if only y usar unless, provided y as long as.',
    flash=[
        'First: If + present, will. Second: If + past, would. Third: If + past perfect, would have + participio.',
        'Nunca will ni would dentro de la oración con if (salvo cortesía: If you would wait…).',
        'If I were you… (were para todas las personas en el segundo condicional).',
        'Unless = if not. Provided / as long as = solo si.',
        'I wish + past (presente), + past perfect (pasado), + would (queja).',
    ],
    cero=[
        'Las condicionales tienen dos partes: la condición (<i>if…</i>) y el resultado. Pueden ir en cualquier orden; si la condición va primero, se pone coma.',
        'Cuanto menos real es la situación, más «atrás» va el verbo: presente para lo posible, pasado para lo imaginario, pasado perfecto para lo que ya no puede cambiar.',
        'En la PAU aparecen sobre todo en la pregunta 5 (transformaciones): convierte dos frases en una condicional.',
    ],
    fondo=[
        ('Transformar en condicional', r'''<p>Cuando la frase cuenta un hecho real, la condicional dice lo contrario:</p>
<ul><li><i>I didn't take an umbrella, so I got wet.</i> → <i>If I <b>had taken</b> an umbrella, I <b>wouldn't have got</b> wet.</i></li>
<li><i>I don't have time, so I can't help you.</i> → <i>If I <b>had</b> time, I <b>could</b> help you.</i></li></ul>
<p>Afirmativo ↔ negativo: lo que pasó se niega, lo que no pasó se afirma.</p>'''),
        ('Mixtas e inversión', r'''<p>Una causa pasada con efecto presente: <i>If I <b>had accepted</b> the job in Dublin, I <b>would be</b> living there now.</i> En registro formal se puede invertir sin <i>if</i>: <i><b>Had</b> I known, I would have called</i> = <i>If I had known…</i>; <i><b>Should</b> you need help, call us</i> = <i>If you need help…</i></p>'''),
        ('Deseos y lamentos', r'''<p><i>I wish I <b>knew</b> the answer</i> (no la sé). <i>I wish I <b>hadn't eaten</b> so much</i> (comí demasiado). <i>I wish the neighbours <b>would turn</b> down the music</i> (me molesta). Con <i>wish</i> sobre uno mismo no se usa <i>would</i>: <i>I wish I could swim</i>, no <i>I wish I would swim</i>.</p>
<div class="box trap"><b>Cuidado</b> <i>Unless</i> ya es negativo: <i>Unless you study, you'll fail</i>, no <i>Unless you don't study</i>.</div>'''),
    ],
    reel='i-t5-conditionals', sim=('conditional', 'Conditional builder', 'Elige la situación y el tipo de condicional: el simulador construye la oración, marca cada parte y explica qué expresa.'),
    ejemplos=[
        dict(t='Tercer condicional', enun=r'''<p>Rewrite: <i>«We didn't book a table, so we couldn't eat at the restaurant in the port.»</i> → <b>If we…</b></p>''',
             sol=r'''<p><i>If we <b>had booked</b> a table, we <b>could have eaten</b> at the restaurant in the port.</i> Ambas partes se vuelven afirmativas porque el hecho real era negativo.</p>'''),
        dict(t='Unless', enun=r'''<p>Rewrite: <i>«If you don't leave now, you will miss the train to Águilas.»</i> → <b>Unless…</b></p>''',
             sol=r'''<p><i><b>Unless</b> you <b>leave</b> now, you will miss the train to Águilas.</i> El verbo pasa a afirmativo porque <i>unless</i> ya contiene la negación.</p>'''),
        dict(t='Wish', enun=r'''<p>Rewrite: <i>«It's a pity I can't speak German.»</i> → <b>I wish…</b></p>''',
             sol=r'''<p><i>I wish I <b>could speak</b> German.</i> Deseo sobre el presente: <i>can</i> retrocede a <i>could</i>.</p>'''),
    ],
    test=[
        dict(q='«If I ___ you, I would apologise.»', o=[
            ('were', True, 'Segundo condicional: were para todas las personas.'),
            ('am', False, 'Sería primer condicional, y no encaja con would.'),
            ('would be', False, 'Nunca would en la parte del if.'),
            ('had been', False, 'Sería tercer condicional.')]),
        dict(q='«If she had left earlier, she ___ the bus.»', o=[
            ('would have caught', True, 'Tercer condicional.'),
            ('would catch', False, 'No concuerda con had left (pasado irreal).'),
            ('will catch', False, 'Primer condicional.'),
            ('caught', False, 'Falta would have.')]),
        dict(q='«Unless you hurry,…» significa…', o=[
            ('If you don’t hurry,…', True, 'Unless = if not.'),
            ('If you hurry,…', False, 'Al revés.'),
            ('Because you hurry,…', False, 'No es causal.'),
            ('Although you hurry,…', False, 'No es concesiva.')]),
        dict(q='«I wish I ___ to the party last night.»', o=[
            ('had gone', True, 'Lamento del pasado: past perfect.'),
            ('went', False, 'Wish + past es para el presente.'),
            ('would go', False, 'Wish + would es para quejas.'),
            ('go', False, 'No retrocede.')]),
    ],
    trucos=['Un tiempo atrás en el if = un grado menos de realidad.', 'En las transformaciones, cambia afirmativo ↔ negativo.', 'Unless + afirmativo.'],
    errores=['«If I would have…» (sin would en la parte del if).', '«Unless you don’t…» (doble negación).', '«I wish I would…» hablando de uno mismo.'],
    videos=[('kxocDuw0cKw', 'Condicionales zero, first, second y third', 'luisthree'),
            ('PiBLQfNb8RQ', 'All conditionals: 0, 1, 2, 3 and mixed', 'Oxford English Now')],
    mas=r'''<p>Escribe cinco frases sobre tu ciudad con el segundo condicional: <i>If I were the mayor of Murcia, I would…</i> Es un buen calentamiento para la redacción de opinión.</p>''',
)
