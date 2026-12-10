from svgs import *
from ._fig import tabla


def figs():
    b = ''
    V = [('Por la orilla de la mar', 'ar', AC, 8), ('camina una caracola,', 'ola', C4, 8), ('lleva la casa a cuestas', 'estas', MU, 8), ('y nunca se siente sola.', 'ola', C4, 8)]
    for i, (v, r, c, n) in enumerate(V):
        y = 30 + i * 34
        b += txt(14, y, v, FG, 17, 'start') + txt(320, y, f'{n} sílabas', MU, 13, 'start') + txt(410, y, r, c, 15, 'start', True)
    b += txt(14, 170, 'Rima asonante en los versos pares: -o-a', C4, 14, 'start', True)
    f1 = svg(470, 185, b, 'Una estrofa inventada')
    rows = [('Verso', 'cada línea de un poema', AC), ('Estrofa', 'grupo de versos', C2), ('Consonante', 'todas las letras: canción / corazón', C3),
            ('Asonante', 'solo vocales: playa / casa', C4), ('Comparación', 'ojos como luceros', C5), ('Personificación', 'el viento canta', C6)]
    f2 = tabla(rows, x2=140, size=15, label='El lenguaje de la poesía')
    return [('Contar sílabas y buscar la rima', f1, 'Versos de ocho sílabas o menos son de arte menor; de nueve o más, de arte mayor.'),
            ('Palabras con música', f2, 'La poesía juega con el sonido y con el significado de las palabras.')]


T = dict(
    n=12, id='poesia-tradicion', titulo='La poesía y la tradición oral', bloque='Educación literaria', saberes=['C3', 'C1'],
    objetivo='Reconocer versos, estrofas y rima, contar las sílabas de un verso, identificar comparaciones y personificaciones y valorar la literatura popular: refranes, adivinanzas, romances y el trovo.',
    flash=[
        'Verso: cada línea. Estrofa: grupo de versos.',
        'Rima consonante (todas las letras desde la tónica) o asonante (solo vocales).',
        'Comparación: «como». Personificación: cosas que actúan como personas.',
        'Tradición oral: refranes, adivinanzas, canciones, romances.',
        'Trovo: poesía improvisada típica del Campo de Cartagena y la Alpujarra.',
    ],
    cero=[
        'Las canciones que te sabes son poesía con música.',
        'Las adivinanzas son pequeños poemas con un enigma.',
        'Los refranes guardan la sabiduría popular en pocas palabras.',
    ],
    fondo=[
        ('Verso, estrofa y rima', r'''<p>Un poema se escribe en <b>versos</b>, que se agrupan en <b>estrofas</b>. Dos versos <b>riman</b> cuando suenan igual desde la última vocal tónica:</p>
<ul><li><b>Consonante</b>: coinciden vocales y consonantes: <i>camión / canción</i>.</li><li><b>Asonante</b>: solo las vocales: <i>caracola / sola</i> (o-a), <i>playa / casa</i> (a-a).</li></ul>'''),
        ('Medir los versos', r'''<p>Para medir un verso, cuenta sus sílabas. Dos reglas:</p>
<ul><li>Si una palabra acaba en vocal y la siguiente empieza por vocal, se unen en una sola sílaba (<b>sinalefa</b>): <i>ca-mi-<b>na u</b>-na</i>.</li><li>Si el verso acaba en palabra aguda, se suma una sílaba; si acaba en esdrújula, se resta una.</li></ul>'''),
        ('Recursos literarios', r'''<ul><li><b>Comparación</b>: une dos cosas con «como»: <i>el mar brillaba como plata</i>.</li><li><b>Personificación</b>: da cualidades humanas a cosas o animales: <i>la luna nos mira</i>.</li><li><b>Metáfora</b>: dice una cosa con el nombre de otra: <i>las perlas de tu boca</i> (los dientes).</li><li><b>Repetición</b>: repite palabras para dar ritmo.</li></ul>'''),
        ('La literatura de tradición oral', r'''<p>Antes de que casi todo el mundo supiera leer, las historias y los poemas pasaban de boca en boca: <b>refranes</b>, <b>adivinanzas</b>, <b>trabalenguas</b>, <b>canciones de corro</b> y <b>romances</b>.</p>
<p>En el Campo de Cartagena y en la Alpujarra se conserva el <b>trovo</b>: dos troveros improvisan versos en un duelo, normalmente en quintillas. En La Unión, el Festival Internacional del Cante de las Minas mantiene vivos los cantes mineros.</p>
<div class="box key"><b>Idea clave</b> La literatura popular es anónima: no sabemos quién la creó y cada generación la cambia un poco.</div>'''),
    ],
    reel='l6p-t12-poesia', sim=('refranes', 'Completa el refrán', 'Elige el final de cada refrán y descubre qué significa.'),
    ejemplos=[
        dict(t='Rima', enun='¿Qué rima tienen «ventana» y «mañana»? ¿Y «flor» y «sol»?',
             sol='<p>ventana/mañana: coinciden «-ana». flor/sol: coinciden solo la «o».</p><p class="sol-ok">Consonante; asonante.</p>'),
        dict(t='Recurso', enun='¿Qué recurso hay en «El viento silba entre los pinos»?',
             sol='<p>El viento hace algo propio de una persona.</p><p class="sol-ok">Personificación.</p>'),
        dict(t='Adivinanza', enun='Inventa una adivinanza sobre el faro de Cabo de Palos con dos versos que rimen.',
             sol='<p>Una pista en cada verso y rima al final.</p><p class="sol-ok">«De noche abro mi ojo de luz, / guío barcos sin decir ni mu» (rima asonante en u).</p>'),
    ],
    test=[
        dict(q='«Playa» y «casa» tienen rima…', o=[
            ('asonante', True, 'Desde la vocal tónica coinciden solo las vocales: a-a.'),
            ('consonante', False, 'Las consonantes (y, s) son distintas.'),
            ('ninguna', False, 'Sí riman: las dos acaban en a-a.'),
            ('libre', False, 'Ese no es un tipo de rima.')]),
        dict(q='«Tus ojos son como el mar» es una…', o=[
            ('comparación', True, 'Usa «como».'),
            ('personificación', False, 'No da cualidades humanas a una cosa.'),
            ('rima', False, 'No.'),
            ('estrofa', False, 'No.')]),
        dict(q='El trovo es…', o=[
            ('poesía improvisada en un duelo de troveros', True, 'Típico del Campo de Cartagena.'),
            ('un tipo de novela', False, 'No.'),
            ('un baile', False, 'No.'),
            ('un instrumento', False, 'No.')]),
        dict(q='Un grupo de versos se llama…', o=[
            ('estrofa', True, 'Exacto.'),
            ('párrafo', False, 'Eso es en prosa.'),
            ('capítulo', False, 'Eso es en la novela.'),
            ('escena', False, 'Eso es en el teatro.')]),
    ],
    trucos=['Para la rima, tapa todo menos el final desde la vocal que suena más fuerte.', 'Cuenta sílabas dando palmas.'],
    errores=['Contar sílabas sin unir vocales (sinalefa).', 'Confundir rima asonante y consonante.', 'Pensar que la poesía siempre tiene que rimar.'],
    videos=[('-zX1wElrRrQ', 'La rima asonante y consonante, verso y estrofa', 'SmartFun')],
    mas=r'''<p>Pregunta a tus abuelos qué canciones, refranes o adivinanzas conocen y haced un cancionero de clase. En ESO estudiarás las estrofas y los grandes poetas de la literatura española.</p>''',
)
