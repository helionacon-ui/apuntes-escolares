from svgs import *
from ._fig import tabla


def figs():
    b = arrow_defs()
    b += f'<defs><linearGradient id="gcert" x1="0" x2="1"><stop offset="0" stop-color="#be185d" stop-opacity=".25"/><stop offset="1" stop-color="#17804f" stop-opacity=".3"/></linearGradient></defs>'
    b += f'<rect x="20" y="30" width="380" height="16" rx="8" fill="url(#gcert)"/>'
    b += txt(20, 20, '0 % seguro que NO', C5, 11.5, 'start', True) + txt(400, 20, '100 % seguro que SÍ', C6, 11.5, 'end', True)
    marcas = [(30, "can't", C5), (130, 'might / could', C3), (220, 'may', C3), (300, 'should', AC), (390, 'must', C6)]
    for x, m, c in marcas:
        b += line(x, 46, x, 62, c, 2) + txt(x, 78, m, c, 12.5, 'middle', True)
    b += txt(210, 110, 'Presente: He must be at home (sus llaves no están).', FG, 12, 'middle')
    b += txt(210, 132, "Pasado: He can't have seen us (estaba de espaldas).", FG, 12, 'middle')
    b += txt(210, 154, 'modal + have + participio = deducción sobre el pasado', MU, 11.5, 'middle')
    f1 = svg(420, 168, b, 'Escala de certeza de los modales de deducción')
    rows = [('must have done', 'seguro que lo hizo', C6), ("can't have done", 'imposible que lo hiciera', C5), ('might / may have done', 'quizá lo hizo', C3),
            ('should have done', 'debería haberlo hecho (y no lo hizo)', AC), ("needn't have done", 'lo hizo, pero no hacía falta', C4), ('could have done', 'podía, pero no lo hizo', MU)]
    f2 = tabla(rows, x2=170, label='Modales perfectos y su significado')
    return [('Escala de certeza', f1, 'Cuanto más a la derecha, más seguro estás. Mustn’t no es lo contrario de must en deducción: se usa can’t.'),
            ('Modales en pasado', f2, 'Modal + have + participio habla del pasado: deducción, crítica o posibilidad no realizada.')]


T = dict(
    n=9, id='modals', titulo='Modal verbs: obligation, advice, ability and deduction', bloque='Grammar', saberes=['A4', 'A3'],
    objetivo='Usar los verbos modales para expresar capacidad, permiso, obligación, consejo, prohibición y grados de certeza en presente y en pasado.',
    flash=[
        'Modal + infinitivo sin to. Sin -s en tercera persona. Sin do en preguntas y negaciones.',
        'Obligación: must (interna), have to (externa). Prohibición: mustn’t. Sin obligación: don’t have to / needn’t.',
        'Consejo: should / ought to / had better.',
        'Deducción: must (seguro sí), might/may/could (quizá), can’t (seguro no).',
        'Pasado: modal + have + participio: must have gone, should have told.',
    ],
    cero=[
        'Los modales son verbos auxiliares que añaden un matiz: poder, deber, ser probable… No se conjugan: <i>she can</i>, no <i>she cans</i>.',
        'Algunos no tienen todos los tiempos, así que se sustituyen: <i>can</i> → <i>be able to</i> (<i>I will be able to</i>), <i>must</i> → <i>have to</i> (<i>I had to</i>).',
        'La gran trampa: <i>mustn’t</i> (prohibido) no significa lo mismo que <i>don’t have to</i> (no es necesario).',
    ],
    fondo=[
        ('Obligación y prohibición', r'''<table class="tabla"><tr><th>Idea</th><th>Modal</th><th>Ejemplo</th></tr>
<tr><td>Obligación</td><td>must, have to</td><td>You <b>must</b> wear a helmet on a scooter.</td></tr>
<tr><td>Prohibición</td><td>mustn't, can't</td><td>You <b>mustn't</b> swim near the jellyfish.</td></tr>
<tr><td>No es necesario</td><td>don't have to, needn't</td><td>You <b>don't have to</b> pay: it's free.</td></tr>
<tr><td>Obligación pasada</td><td>had to</td><td>We <b>had to</b> wait an hour.</td></tr></table>'''),
        ('Deducción', r'''<p>Presente: <i>She <b>must be</b> tired: she's worked all day.</i> / <i>It <b>can't be</b> Ana: she's in London.</i> / <i>They <b>might be</b> stuck in traffic.</i></p>
<p>Pasado: <i>The road is wet. It <b>must have rained</b>.</i> / <i>He <b>can't have finished</b> already: he only started ten minutes ago.</i></p>
<div class="box trap"><b>Cuidado</b> Para «seguro que no» se usa <i>can't</i>, no <i>mustn't</i>: <i>He <s>mustn't</s> can't be at home: the lights are off.</i></div>'''),
        ('Críticas y lamentos', r'''<p><i>You <b>should have told</b> me</i> (no me lo dijiste y está mal). <i>You <b>needn't have brought</b> a present</i> (lo trajiste, pero no hacía falta). <i>We <b>could have gone</b> to the beach</i> (era posible, pero no fuimos). Encajan muy bien en las transformaciones: <i>It was a mistake not to book</i> → <i>We should have booked.</i></p>'''),
    ],
    reel='i-t9-modals', sim=('certainty', 'How sure are you?', 'Mueve el deslizador de certeza y elige presente o pasado: el simulador propone el modal adecuado y lo aplica a varias situaciones.'),
    ejemplos=[
        dict(t='Deducción pasada', enun=r'''<p>Rewrite with a modal: <i>«I'm sure Marta forgot her keys: they are on the table.»</i></p>''',
             sol=r'''<p><i>Marta <b>must have forgotten</b> her keys.</i> Seguridad sobre el pasado: <i>must have</i> + participio.</p>'''),
        dict(t='Crítica', enun=r'''<p>Rewrite: <i>«It was a bad idea to leave the car in the sun.»</i> → <b>We shouldn't…</b></p>''',
             sol=r'''<p><i>We <b>shouldn't have left</b> the car in the sun.</i> Crítica de algo que ya ocurrió.</p>'''),
        dict(t='No necesario', enun=r'''<p>Rewrite: <i>«It isn't necessary to bring food to the excursion to Sierra Espuña.»</i> → <b>You…</b></p>''',
             sol=r'''<p><i>You <b>don't have to</b> / <b>needn't</b> bring food to the excursion to Sierra Espuña.</i> No <i>mustn't</i>, que significaría «está prohibido».</p>'''),
    ],
    test=[
        dict(q='«You ___ pay to enter the museum on Sundays: it’s free.»', o=[
            ('don’t have to', True, 'No es necesario.'),
            ('mustn’t', False, 'Sería prohibido.'),
            ('can’t', False, 'Sería que no puedes.'),
            ('shouldn’t', False, 'Sería un consejo.')]),
        dict(q='«The lights are off. They ___ be at home.»', o=[
            ('can’t', True, 'Deducción negativa segura.'),
            ('mustn’t', False, 'Mustn’t es prohibición.'),
            ('must', False, 'La evidencia dice lo contrario.'),
            ('should', False, 'No es un consejo.')]),
        dict(q='«I’m not sure, but I ___ have left my phone in the bus.»', o=[
            ('might', True, 'Posibilidad: quizá.'),
            ('must', False, 'Expresa seguridad.'),
            ('can’t', False, 'Expresa imposibilidad.'),
            ('should', False, 'Sería crítica.')]),
        dict(q='¿Qué frase es correcta?', o=[
            ('She can speak three languages.', True, 'Modal + infinitivo sin to ni -s.'),
            ('She cans speak three languages.', False, 'Los modales no llevan -s.'),
            ('She can to speak three languages.', False, 'Sin to.'),
            ('She can speaks three languages.', False, 'El verbo va en infinitivo.')]),
    ],
    trucos=['Mustn’t = prohibido; don’t have to = opcional.', 'Seguro que no → can’t (have).', 'Crítica del pasado → should have + participio.'],
    errores=['«He must to go».', 'Usar mustn’t para deducción negativa.', '«I will can» (es will be able to).'],
    videos=[('WgjJSSw0KM8', 'Modals of deduction en presente', 'Aula de Inglés con Roberto'),
            ('QHu7KdkIovo', 'Modals of deduction en pasado', 'Aula de Inglés con Roberto')],
    mas=r'''<p>Mira una foto de una noticia y escribe tres deducciones sobre ella con <i>must</i>, <i>might</i> y <i>can't</i>. Es un ejercicio rápido para fijar la escala de certeza.</p>''',
)
