from svgs import *
from ._fig import tabla


def figs():
    rows = [('Present simple', 'is/are + participio: English is spoken here.', AC), ('Past simple', 'was/were + participio: The castle was built in…', C2), ('Present perfect', 'has/have been + participio', C3),
            ('Future', 'will be + participio', C4), ('Modal', 'can/must be + participio', C5), ('Continuous', 'is being / was being + participio', C6)]
    f1 = tabla(rows, w=600, x2=130, size=12.5, label='La pasiva en cada tiempo')
    rows = [('Cuándo', 'importa la acción o el objeto, no quién lo hace', AC), ('by', 'solo si el agente es importante', C2), ('have something done', 'causativa: I had my hair cut', C4),
            ('It is said that…', 'pasiva impersonal: It is believed that…', C6)]
    f2 = tabla(rows, w=600, x2=150, size=12.5, label='Usos de la pasiva')
    return [('Formas', f1, 'Siempre be en el tiempo del verbo activo + participio.'),
            ('Usos', f2, 'Muy frecuente en noticias, textos científicos e historia.')]


T = dict(
    n=8, id='passive', titulo='The passive voice', bloque='Grammar', saberes=['A4', 'A7'],
    objetivo='Transformar frases activas en pasivas en distintos tiempos, decidir cuándo incluir el agente, y usar la causativa have/get something done y la pasiva impersonal.',
    flash=[
        'Pasiva = be (en el tiempo del verbo activo) + participio.',
        'El objeto de la activa pasa a sujeto de la pasiva.',
        'by + agente solo si es relevante.',
        'have/get something done: encargar algo a otra persona.',
        'It is said / believed that… o He is said to be…',
    ],
    cero=[
        '«Cervantes escribió el Quijote» → «El Quijote fue escrito por Cervantes».',
        'En inglés la pasiva se usa más que en español.',
        '«Se habla inglés» → English is spoken.',
    ],
    fondo=[
        ('Formación', r'''<p>Activa: <i>The Romans <b>built</b> the theatre.</i> Pasiva: <i>The theatre <b>was built</b> by the Romans.</i> El tiempo lo marca <i>be</i>: <i>is built, was built, has been built, will be built, is being built, can be built</i>. Solo los verbos con objeto (transitivos) admiten pasiva.</p>'''),
        ('Cuándo usarla', r'''<p>Cuando el agente es desconocido, obvio o poco importante, o cuando queremos destacar el objeto: <i>The Roman Theatre of Cartagena <b>was discovered</b> in 1988.</i> Es típica de noticias, procesos e informes científicos: <i>The water <b>is heated</b> to 90 °C.</i></p>'''),
        ('Verbos con dos objetos', r'''<p><i>They gave <b>Ana</b> a prize</i> → <i><b>Ana was given</b> a prize</i> (lo más natural) o <i>A prize was given to Ana.</i></p>'''),
        ('Causativa y pasiva impersonal', r'''<p><b>have/get + objeto + participio</b>: <i>I'<b>m having</b> my bike <b>repaired</b></i> (me la arreglan). <b>Pasiva impersonal</b>: <i>It <b>is said</b> that the city was founded by Hasdrubal</i> o <i>The city <b>is said to have been founded</b> by Hasdrubal.</i></p>
<div class="box trap"><b>Cuidado</b> «I cut my hair» significa que te lo cortaste tú; en la peluquería: <i>I had my hair cut.</i></div>'''),
    ],
    reel='i1-t8-passive', sim=('passive', 'Passive machine', 'Elige una frase activa y un tiempo: el simulador la transforma paso a paso en pasiva.'),
    ejemplos=[
        dict(t='Activa a pasiva', enun='Rewrite: «They are building a new hospital in Cartagena.»',
             sol=r'''<p class="sol-ok">A new hospital is being built in Cartagena.</p>'''),
        dict(t='Con agente', enun='Rewrite: «Carthaginian general Hasdrubal founded Qart Hadasht around 227 BC.»',
             sol=r'''<p class="sol-ok">Qart Hadasht (today Cartagena) was founded by Hasdrubal around 227 BC.</p>'''),
        dict(t='Causativa', enun='Complete: «I don’t clean my car myself. I ___ (it / clean) every month.»',
             sol=r'''<p class="sol-ok">I have it cleaned every month.</p>'''),
    ],
    test=[
        dict(q='«The results ___ next week.»', o=[('will be published', True, 'Futuro pasivo.'), ('will publish', False, 'Activa.'), ('are publishing', False, 'Activa.'), ('will been published', False, 'No.')]),
        dict(q='«My phone ___ yesterday.»', o=[('was stolen', True, 'Past simple pasivo.'), ('stole', False, 'Activa.'), ('has stolen', False, 'No.'), ('was stole', False, 'Participio: stolen.')]),
        dict(q='«I need to have my eyes ___.»', o=[('tested', True, 'Causativa.'), ('test', False, 'No.'), ('testing', False, 'No.'), ('to test', False, 'No.')]),
        dict(q='«It ___ that he is very rich.»', o=[('is said', True, 'Pasiva impersonal.'), ('says', False, 'No.'), ('is saying', False, 'No.'), ('said', False, 'No.')]),
    ],
    trucos=['Identifica el tiempo activo y pon be en ese tiempo.', 'Quita el agente si es «people», «they» o «someone».', 'Aprende bien los participios irregulares.'],
    errores=['Olvidar el verbo be.', 'Usar el past simple en lugar del participio.', 'Mantener «by people».'],
    videos=[('RqVT3yHWNY8', 'Passive voice explicado en español', 'Easy HomeworkS')],
    mas=r'''<p>Busca una noticia en inglés sobre ciencia y subraya todas las pasivas. ¿Por qué crees que el periodista las ha elegido?</p>''',
)
