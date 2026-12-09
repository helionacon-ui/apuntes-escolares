from svgs import *
from ._fig import tabla


def figs():
    rows = [('Experiencias', 'Have you ever been to Scotland?', AC), ('Pasado reciente', 'I’ve just finished', C2), ('Hasta ahora', 'I’ve lived here for 5 years', C3),
            ('Resultado', 'I’ve lost my keys (y no las tengo)', C4), ('Past simple', 'cuándo exacto: I lost them yesterday', C5)]
    f1 = tabla(rows, x2=140, size=12.5, label='Usos del present perfect')
    rows2 = [('for', 'duración: for two years, for ages', AC), ('since', 'inicio: since 2020, since Monday', C2), ('ever / never', 'experiencias', C3),
             ('just', 'acabar de', C4), ('already', 'ya (antes de lo esperado)', C5), ('yet', 'ya (preguntas) / todavía (negativas), al final', C6)]
    f2 = tabla(rows2, x2=130, size=12.5, label='Palabras clave')
    return [('Usos', f1, 'El present perfect une el pasado con el presente; el past simple lo cierra.'),
            ('for, since, just…', f2, 'Estas palabras son las grandes pistas.')]


T = dict(
    n=3, id='perfect', titulo='Present perfect and past simple', bloque='Grammar', saberes=['A4', 'A3'],
    objetivo='Formar y usar el present perfect para experiencias, resultados y situaciones que llegan hasta hoy, con for, since, ever, never, just, already y yet, y distinguirlo del past simple.',
    flash=[
        'have/has + participio (worked, been, seen, done).',
        'Experiencias sin fecha: Have you ever…? I’ve never…',
        'for + duración / since + punto de inicio.',
        'just, already, yet; been (ida y vuelta) vs gone (está allí).',
        'Con un momento terminado (yesterday, in 2020, ago) → past simple.',
    ],
    cero=[
        'El present perfect se parece a «he comido», pero no siempre coinciden.',
        'Lo importante: ¿hay un momento concreto del pasado? Entonces, past simple.',
        'Si no lo hay o llega hasta ahora, present perfect.',
    ],
    fondo=[
        ('Forma y usos', r'''<p><b>have/has + participio</b>: <i>She <b>has visited</b> Murcia three times</i>. Usos: <b>experiencias</b> (<i>I’ve never eaten sushi</i>), <b>situaciones que continúan</b> (<i>We’ve lived in Águilas since 2018</i>), <b>resultados presentes</b> (<i>I’ve broken my arm</i>, ahora lo tengo roto) y <b>noticias recientes</b> (<i>The new cycle lane has opened</i>).</p>'''),
        ('Palabras clave', r'''<p><b>for</b> + periodo (<i>for three weeks</i>); <b>since</b> + inicio (<i>since last June</i>). <b>just</b> (acabo de), <b>already</b> (ya), <b>yet</b> (al final, en preguntas y negativas). <b>been</b> = fue y volvió; <b>gone</b> = se fue y está allí: <i>Tom has gone to London</i> (está allí).</p>'''),
        ('¿Perfect o past?', r'''<p>Si hay una referencia de tiempo terminado, past simple: <i>I <b>saw</b> that film last week</i>. Si no hay fecha o el periodo sigue abierto (today, this week, ever), present perfect: <i>I <b>have seen</b> that film</i>. Las preguntas con <i>When…?</i> siempre en past simple.</p>
<div class="box trap"><b>Cuidado</b> *I have seen it yesterday es incorrecto: yesterday pide past simple.</div>'''),
    ],
    reel='i4-t3-perfect', sim=('perfect', 'Perfect or past?', 'Elige la forma correcta en cada frase y lee por qué: for, since, ever, yet, just, already…'),
    ejemplos=[
        dict(t='for o since', enun='Complete: «I’ve known Lucía ___ primary school» / «___ eight years».',
             sol='<p>Punto de inicio → since; duración → for.</p><p class="sol-ok">since / for.</p>'),
        dict(t='Elegir tiempo', enun='Complete: «I ___ (be) to Madrid twice. The last time I ___ (go) was in May.»',
             sol='<p>Experiencia sin fecha → present perfect; con fecha → past simple.</p><p class="sol-ok">have been / went.</p>'),
        dict(t='yet / already', enun='Translate: «¿Has terminado ya los deberes? —Sí, ya los he terminado.»',
             sol='<p>yet en la pregunta, al final; already en la afirmativa.</p><p class="sol-ok">Have you finished your homework yet? — Yes, I’ve already finished it.</p>'),
    ],
    test=[
        dict(q='She ___ in Lorca since 2015.', o=[
            ('has lived', True, 'since → present perfect.'),
            ('lived', False, 'La situación continúa.'),
            ('lives', False, 'Con since, perfect.'),
            ('is living', False, 'No.')]),
        dict(q='I ___ that book last summer.', o=[
            ('read', True, 'last summer → past simple.'),
            ('have read', False, 'Hay fecha terminada.'),
            ('have been reading', False, 'No.'),
            ('reading', False, 'No.')]),
        dict(q='«Where’s Ana?» «She’s ___ to the shop.»', o=[
            ('gone', True, 'Está allí todavía.'),
            ('been', False, 'Sería fue y ha vuelto.'),
            ('went', False, 'Hace falta participio.'),
            ('go', False, 'No.')]),
        dict(q='Have you ever ___ a horse?', o=[
            ('ridden', True, 'Participio de ride.'),
            ('rode', False, 'Es el pasado.'),
            ('ride', False, 'Infinitivo.'),
            ('riding', False, 'No.')]),
    ],
    trucos=['¿Hay fecha terminada? → past simple.', 'Aprende los participios en la tercera columna de la lista.', 'been = viaje con vuelta.'],
    errores=['*I have seen him yesterday.', '*I live here since 2010.', 'Confundir been y gone.'],
    videos=[('jFAF-SrZDe4', 'Present perfect vs simple past, explicado en español', 'Teacher Cynthia')],
    mas=r'''<p>Haz una encuesta en clase con preguntas «Have you ever…?» (been on a plane, eaten caldero, swum in the Mar Menor…) y presenta los resultados en un gráfico.</p>''',
)
