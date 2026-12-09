from svgs import *
from ._fig import tabla, frase


def figs():
    rows = [('Present simple', 'is / are built', AC), ('Present continuous', 'is / are being built', C3), ('Past simple', 'was / were built', C6),
            ('Present perfect', 'has / have been built', C5), ('Past perfect', 'had been built', C4), ('Future', 'will be built', MU),
            ('Modal', 'can / must / should be built', AC), ('Going to', 'is going to be built', C3)]
    f1 = tabla(rows, x2=170, label='La voz pasiva en cada tiempo: be en el tiempo + participio')
    b = arrow_defs()
    b += frase(10, 28, [('The council', AC, True), (' ', None, False), ('restored', C4, True), (' ', None, False), ('the castle', C6, True), (' in 2005.', None, False)], 15)
    b += line(150, 40, 150, 66, MU, 1.5, arrow=True)
    b += frase(10, 92, [('The castle', C6, True), (' ', None, False), ('was restored', C4, True), (' ', None, False), ('by the council', AC, True), (' in 2005.', None, False)], 15)
    b += txt(10, 128, 'CD → sujeto · be (mismo tiempo) + participio · by… opcional', MU, 11.5, 'start')
    b += line(10, 142, 410, 142, LN, 1)
    b += txt(10, 166, 'Causativa: lo hace otro por ti', C5, 13, 'start', True)
    b += frase(10, 190, [('I ', None, False), ('had', C5, True), (' ', None, False), ('my bike', C6, True), (' ', None, False), ('repaired', C4, True), ('.  (have + objeto + participio)', MU, False)], 14)
    f2 = svg(420, 205, b, 'Transformación de activa a pasiva y estructura causativa')
    return [('Tabla de la pasiva', f1, 'El verbo be toma el tiempo de la frase activa; el verbo principal siempre va en participio.'),
            ('De activa a pasiva', f2, 'El complemento directo pasa a sujeto. El agente (by…) solo se pone si aporta información.')]


T = dict(
    n=6, id='passive', titulo='The passive voice and the causative', bloque='Grammar', saberes=['A4'],
    objetivo='Transformar frases de activa a pasiva en todos los tiempos, usar las pasivas impersonales (it is said that…) y la estructura causativa (have something done).',
    flash=[
        'Pasiva = be (en el tiempo de la activa) + participio. El CD de la activa pasa a sujeto.',
        'El agente (by…) solo si importa: no se pone by people, by someone, by them.',
        'Con dos objetos: Someone gave me a prize → I was given a prize.',
        'Impersonal: It is said that he is rich = He is said to be rich.',
        'Causativa: have / get + objeto + participio: I had my hair cut.',
    ],
    cero=[
        'La pasiva sirve para poner el foco en lo que recibe la acción cuando quién la hace no importa o no se sabe: <i>The theatre was discovered in 1988.</i>',
        'Es muy frecuente en noticias y textos científicos, así que la verás en el texto de la PAU y te la pedirán en las transformaciones.',
        'La clave es no cambiar el tiempo: si la activa está en present perfect, <i>be</i> va en present perfect (<i>has been</i>).',
    ],
    fondo=[
        ('Pasos de la transformación', r'''<ol><li>Localiza el complemento directo: será el nuevo sujeto.</li><li>Identifica el tiempo del verbo activo.</li><li>Pon <i>be</i> en ese tiempo, concordando con el nuevo sujeto, y añade el participio.</li><li>Añade <i>by + agente</i> solo si es relevante.</li></ol>
<p><i>They are building a new hospital in Cartagena.</i> → <i>A new hospital <b>is being built</b> in Cartagena.</i></p>'''),
        ('Pasivas impersonales', r'''<p>Con verbos de opinión (<i>say, believe, think, expect, know, report</i>):</p>
<ul><li><i>People say that the castle is haunted.</i> → <i><b>It is said that</b> the castle is haunted.</i> → <i>The castle <b>is said to be</b> haunted.</i></li>
<li>Si la creencia se refiere a algo anterior: <i>They believe the thief escaped by car</i> → <i>The thief <b>is believed to have escaped</b> by car.</i></li></ul>'''),
        ('Causativa', r'''<p><i>I <b>had</b> my eyes <b>tested</b></i> (me hicieron una revisión: lo hizo otro). <i>We're <b>getting</b> the kitchen <b>painted</b></i> (más informal). También para cosas malas que nos pasan: <i>She <b>had</b> her phone <b>stolen</b></i> (le robaron el móvil).</p>
<div class="box trap"><b>Cuidado</b> Los verbos intransitivos (<i>arrive, happen, die</i>) no tienen pasiva: no tienen complemento directo.</div>'''),
    ],
    reel='i-t6-passive', sim=('passive', 'Passive machine', 'Elige una frase activa y el tiempo verbal: el simulador construye la pasiva paso a paso y marca qué parte va a cada sitio.'),
    ejemplos=[
        dict(t='Present perfect', enun=r'''<p>Rewrite in the passive: <i>«Scientists have found microplastics in the Mar Menor.»</i></p>''',
             sol=r'''<p><i>Microplastics <b>have been found</b> in the Mar Menor (by scientists).</i> <i>Have</i> concuerda con el plural <i>microplastics</i>; el agente puede omitirse si se sobreentiende.</p>'''),
        dict(t='Impersonal', enun=r'''<p>Rewrite: <i>«People believe that the Carthaginians founded Cartagena around 227 BC.»</i> → <b>The Carthaginians…</b></p>''',
             sol=r'''<p><i>The Carthaginians <b>are believed to have founded</b> Cartagena around 227 BC.</i> La creencia es actual (<i>are believed</i>) y la acción es anterior (<i>to have founded</i>).</p>'''),
        dict(t='Causativa', enun=r'''<p>Rewrite: <i>«A mechanic is checking my car.»</i> → <b>I am…</b></p>''',
             sol=r'''<p><i>I am <b>having</b> my car <b>checked</b>.</i> <i>Have</i> lleva el tiempo (present continuous) y <i>check</i> va en participio.</p>'''),
    ],
    test=[
        dict(q='«They will open the new bridge next year.» →', o=[
            ('The new bridge will be opened next year.', True, 'will + be + participio.'),
            ('The new bridge will opened next year.', False, 'Falta be.'),
            ('The new bridge is opened next year.', False, 'Cambia el tiempo.'),
            ('The new bridge will be open by them next year.', False, 'Open es adjetivo y by them sobra.')]),
        dict(q='«Someone sent her a letter.» → ¿Cuál es correcta y natural?', o=[
            ('She was sent a letter.', True, 'La persona como sujeto es lo más natural.'),
            ('She sent a letter.', False, 'Eso es activa con otro sentido.'),
            ('She was sending a letter.', False, 'Activa continua.'),
            ('A letter was sent her by someone.', False, 'Falta to y by someone sobra.')]),
        dict(q='«It is said that he lives in Lorca.» = He is said…', o=[
            ('to live in Lorca', True, 'Misma época: infinitivo simple.'),
            ('to have lived in Lorca', False, 'Eso sería anterior.'),
            ('living in Lorca', False, 'Tras said va infinitivo.'),
            ('that lives in Lorca', False, 'No es correcto.')]),
        dict(q='«I cut my hair at the hairdresser’s.» Lo correcto es…', o=[
            ('I had my hair cut.', True, 'Lo hizo otra persona: causativa.'),
            ('I had cut my hair.', False, 'Eso es past perfect.'),
            ('I was cut my hair.', False, 'No es gramatical.'),
            ('I have cut my hair.', False, 'Diría que lo hiciste tú.')]),
    ],
    trucos=['Copia el tiempo del verbo activo en be.', 'Quita by people, by someone, by them.', 'Have something done = me lo hacen.'],
    errores=['Olvidar be: «The bridge built in 1900».', 'Cambiar el tiempo al pasar a pasiva.', 'Poner el participio regular de un irregular: «builded».'],
    videos=[('dhozI_4a5HM', 'La voz pasiva en todos los tiempos', 'INGLÉS CON EL TEACHER BOCARANDO'),
            ('TEeCswCjZTU', 'The passive causative (Selectividad)', 'Méndez Núñez Academia de Enseñanza')],
    mas=r'''<p>Busca en una noticia en inglés tres frases en pasiva y piensa por qué el periodista no dice quién hizo la acción.</p>''',
)
