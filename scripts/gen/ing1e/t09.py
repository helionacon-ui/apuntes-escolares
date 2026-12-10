from svgs import *
from ._fig import tabla


def figs():
    rows = [('be going to', 'plan: I’m going to visit Lorca.', AC), ('be going to', 'evidencia: It’s going to rain.', C2),
            ('will', 'decisión ahora: I’ll open it.', C3), ('will', 'opinión: I think it’ll be sunny.', C4), ('will', 'promesa: I’ll help you.', C5),
            ('Pres. continuous', 'cita: I’m meeting Ana at 5.', C6)]
    f1 = tabla(rows, x2=135, size=12.5, label='Talking about the future')
    rows2 = [('tomorrow', 'mañana', AC), ('next week / month / year', 'la próxima…', C2), ('in two days', 'dentro de dos días', C3), ('soon', 'pronto', C4), ('this weekend', 'este fin de semana', C5)]
    f2 = tabla(rows2, x2=170, size=12.5, label='Future time expressions')
    return [('Tres formas de futuro', f1, 'El español usa casi siempre «voy a» o el futuro; el inglés elige según la intención.'),
            ('Expresiones de tiempo', f2, 'In + tiempo = dentro de: in ten minutes.')]


T = dict(
    n=9, id='future', titulo='Future: be going to and will', bloque='Grammar', saberes=['A4', 'A3'],
    objetivo='Hablar de planes, intenciones, predicciones, decisiones espontáneas y promesas con be going to, will y el present continuous, con las expresiones de tiempo futuro.',
    flash=[
        'going to: planes e intenciones; predicción con pruebas.',
        'will: decisión en el momento, predicción u opinión, promesa.',
        'will + base: I’ll, won’t.',
        'Present continuous: citas organizadas.',
        'tomorrow, next…, in + tiempo.',
    ],
    cero=[
        'I’m going to = voy a (ya lo había decidido).',
        'I’ll = lo decido ahora o lo prometo.',
        'won’t = will not.',
    ],
    fondo=[
        ('Be going to', r'''<p>Forma: <b>am/is/are going to + base</b>. Planes ya decididos: <i>This summer I’m going to learn to sail in Los Alcázares.</i> Predicción con evidencias: <i>Be careful! You’re going to fall!</i> Negativa y pregunta: <i>She isn’t going to come. Are you going to play?</i></p>'''),
        ('Will', r'''<p>Forma: <b>will (’ll) + base</b>, negativa <b>won’t</b>. Decisión espontánea: <i>It’s cold. I’ll close the window.</i> Predicción u opinión: <i>I think robots will do many jobs in the future.</i> Promesas y ofrecimientos: <i>I’ll call you tonight. I’ll carry your bag.</i></p>'''),
        ('Present continuous de futuro', r'''<p>Para citas y planes ya organizados con hora o lugar: <i>We’re playing a match on Saturday at 10.</i> Expresiones: <i>tonight, tomorrow, next Monday, next year, in three weeks, soon</i>.</p>
<div class="box trap"><b>Cuidado</b> Tras <i>will</i> no va <i>to</i>: <i>I will go</i>, no *I will to go.</div>'''),
    ],
    reel='i1e-t9-future', sim=('futuro', 'Going to or will?', 'Lee la situación y elige la forma de futuro correcta; la explicación te dice por qué.'),
    ejemplos=[
        dict(t='Planes', enun='Write three plans for next summer with going to.',
             sol='<p>Intenciones ya decididas.</p><p class="sol-ok">I’m going to visit London. I’m going to read three books. I’m not going to stay at home all day.</p>'),
        dict(t='Espontáneo', enun='Your friend says: «I can’t open this jar.» Offer help.',
             sol='<p>Decisión en el momento.</p><p class="sol-ok">Don’t worry, I’ll open it for you.</p>'),
        dict(t='Predicción', enun='Make a prediction about life in 2050.',
             sol='<p>Opinión: I think + will.</p><p class="sol-ok">I think people will travel in electric planes.</p>'),
    ],
    test=[
        dict(q='Look at the sky! It ___ rain.', o=[
            ('’s going to', True, 'Predicción con pruebas.'),
            ('will', False, 'Hay evidencias: going to.'),
            ('rains', False, 'No.'),
            ('is raining to', False, 'No.')]),
        dict(q='The phone is ringing. — I ___ answer it!', o=[
            ('’ll', True, 'Decisión en el momento.'),
            ('’m going to', False, 'No estaba planeado.'),
            ('answer', False, 'No.'),
            ('’m answer', False, 'No.')]),
        dict(q='I promise I ___ tell anyone.', o=[
            ('won’t', True, 'Promesa negativa.'),
            ('don’t', False, 'No.'),
            ('’m not going', False, 'Falta to + verbo.'),
            ('willn’t', False, 'No existe.')]),
        dict(q='We ___ our grandparents next weekend. We bought the tickets.', o=[
            ('are visiting', True, 'Plan organizado.'),
            ('will visit', False, 'No es espontáneo.'),
            ('visit', False, 'No.'),
            ('visiting', False, 'Falta be.')]),
    ],
    trucos=['¿Ya lo tenías pensado? going to. ¿Lo decides ahora? will.', 'Nubes negras → going to rain.', 'won’t = will not.'],
    errores=['*I will to go.', '*I’m going visit (falta to).', 'Usar will para planes ya hechos.'],
    videos=[('knIzG__84CE', 'Diferencia entre will y going to', 'Inglés Paso a Paso con Lucie')],
    mas=r'''<p>Escribe una carta a tu «yo» de dentro de diez años con predicciones (will) y planes (going to). Guárdala y léela al terminar 4.º de ESO.</p>''',
)
