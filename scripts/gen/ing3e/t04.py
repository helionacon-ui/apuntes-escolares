from svgs import *
from ._fig import tabla


def figs():
    rows = [('will', 'decisiones del momento, predicciones, promesas', AC), ('be going to', 'planes e intenciones; evidencias', C2),
            ('Present continuous', 'citas y planes organizados', C3), ('Present simple', 'horarios: The train leaves at 8', C4),
            ('Future continuous', 'acción en curso en el futuro: will be + -ing', C5)]
    f1 = tabla(rows, x2=170, size=12.5, label='Formas de futuro')
    rows2 = [('Opinión', 'I think it will rain', AC), ('Evidencia', 'Look at the clouds! It’s going to rain', C2),
             ('Decisión ahora', 'I’ll answer the phone', C3), ('Plan previo', 'I’m going to study Medicine', C4)]
    f2 = tabla(rows2, x2=130, size=12.5, label='will o going to')
    return [('Formas', f1, 'El inglés tiene varias formas de futuro según cómo de seguro o planeado esté.'),
            ('Contraste', f2, 'will para opiniones y decisiones; going to para planes y evidencias.')]


T = dict(
    n=4, id='future', titulo='Future forms', bloque='Grammar', saberes=['A4', 'A3'],
    objetivo='Elegir entre will, be going to, present continuous y present simple para hablar del futuro, y usar el future continuous y las oraciones temporales de futuro.',
    flash=[
        'will: predicciones con opinión, decisiones espontáneas, promesas, ofrecimientos.',
        'be going to: planes ya decididos y predicciones con evidencia.',
        'Present continuous: planes organizados (con hora o lugar).',
        'Present simple: horarios y programas.',
        'when, as soon as, before + present (no will): I’ll call you when I arrive.',
    ],
    cero=[
        'En español usamos «iré», «voy a ir» o «voy» casi indistintamente.',
        'En inglés la forma depende de si es una decisión, un plan o un horario.',
        'Pregúntate: ¿lo decidí antes? ¿hay pruebas? ¿es un horario?',
    ],
    fondo=[
        ('will y going to', r'''<p><b>will</b> + infinitivo: <i>I think Real Murcia <b>will</b> win</i> (opinión); <i>It’s cold. I’<b>ll</b> close the window</i> (decisión del momento); <i>I <b>won’t</b> tell anyone</i> (promesa). <b>be going to</b>: <i>I’m going to buy a bike this summer</i> (plan); <i>Be careful! You’re going to fall</i> (evidencia).</p>'''),
        ('Presentes con valor de futuro', r'''<p><b>Present continuous</b> para citas: <i>We’re playing a match on Saturday at 11</i>. <b>Present simple</b> para horarios: <i>The ferry to Tabarca leaves at 10.30</i>. Tras <i>when, as soon as, until, before, after</i> se usa presente: <i>I’ll text you <b>when</b> I <b>get</b> home</i>.</p>'''),
        ('Future continuous', r'''<p><b>will be + -ing</b>: acción en curso en un momento futuro: <i>This time tomorrow I <b>will be flying</b> to Dublin</i>.</p>
<div class="box trap"><b>Cuidado</b> *When I will arrive… es incorrecto: tras when, presente.</div>'''),
    ],
    reel='i3-t4-future', sim=('future', 'Choose the future', 'Lee cada situación y elige la forma de futuro más natural. Verás la explicación.'),
    ejemplos=[
        dict(t='Decisión o plan', enun='«The phone’s ringing.» «I ___ get it!» / «I ___ study Biology next year — I’ve already enrolled.»',
             sol='<p>Decisión espontánea → will; plan decidido → going to.</p><p class="sol-ok">’ll / am going to.</p>'),
        dict(t='Horario', enun='Complete: «Hurry up! The bus ___ (leave) at 8.15.»',
             sol='<p>Horario fijo.</p><p class="sol-ok">leaves.</p>'),
        dict(t='Oración temporal', enun='Correct: «I’ll call you when I will finish.»',
             sol='<p>Tras when, presente.</p><p class="sol-ok">I’ll call you when I finish.</p>'),
    ],
    test=[
        dict(q='Look at those dark clouds! It ___ rain.', o=[
            ('is going to', True, 'Evidencia.'),
            ('will', False, 'Hay pruebas: going to.'),
            ('rains', False, 'No es horario.'),
            ('is raining', False, 'No llueve aún.')]),
        dict(q='«I’m hungry.» «I ___ make you a sandwich.»', o=[
            ('’ll', True, 'Ofrecimiento espontáneo.'),
            ('am going to', False, 'No estaba planeado.'),
            ('make', False, 'No.'),
            ('am making', False, 'No es una cita.')]),
        dict(q='We ___ our grandparents in Caravaca on Sunday. It’s all arranged.', o=[
            ('are visiting', True, 'Plan organizado.'),
            ('visit', False, 'No es un horario.'),
            ('will visit', False, 'Mejor continuous para citas.'),
            ('visited', False, 'Es futuro.')]),
        dict(q='As soon as she ___, we’ll have dinner.', o=[
            ('arrives', True, 'Presente tras as soon as.'),
            ('will arrive', False, 'No se usa will.'),
            ('arrived', False, 'No.'),
            ('is going to arrive', False, 'No.')]),
    ],
    trucos=['¿Decidido antes? going to. ¿Ahora mismo? will.', 'Mira si hay hora y lugar: present continuous.', 'Nunca will después de when.'],
    errores=['*I will to go.', '*When I will be older…', 'Usar will para todo.'],
    videos=[('knIzG__84CE', 'Diferencia entre will y going to', 'Inglés Paso a Paso con Lucie')],
    mas=r'''<p>Escribe un correo a un amigo inglés contándole tus planes para las vacaciones de verano en la Región: usa going to, present continuous y will.</p>''',
)
