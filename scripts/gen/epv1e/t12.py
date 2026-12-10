from svgs import *
from ._fig import flujo, tabla


def figs():
    f1 = flujo([('Idea', ['tema e', 'intención'], C4), ('Investigar', ['referentes y', 'bocetos'], C3), ('Planificar', ['técnica, materiales', 'y tiempos'], AC), ('Producir', ['realizar la', 'obra'], C2),
                ('Exponer', ['mostrar y', 'valorar'], C6)], label='Fases de un proyecto artístico', bw=86)
    rows = [('Vanguardias', 'principios del siglo XX: cubismo, surrealismo, abstracción', AC), ('Arte urbano', 'grafiti, murales; siempre en espacios permitidos', C2), ('Instalación', 'obra que ocupa un espacio y se recorre', C3),
            ('Performance', 'acción artística en directo', C4), ('Patrimonio', 'Museo Salzillo, Museo Ramón Gaya, MUBAM (Murcia)', C5), ('Autoría', 'cita referentes; no copies obras ajenas', C6)]
    f2 = tabla(rows, x2=110, size=12, label='Arte contemporáneo y patrimonio')
    return [('Proyecto', f1, 'Un proyecto artístico sigue fases parecidas a las de un proyecto técnico.'),
            ('Arte de hoy', f2, 'El arte contemporáneo amplía qué puede ser una obra de arte.')]


T = dict(
    n=12, id='proyecto', titulo='Arte contemporáneo y proyecto artístico', bloque='Proyecto artístico y patrimonio', saberes=['E1'],
    objetivo='Reconocer las principales vanguardias y lenguajes del arte contemporáneo, valorar el patrimonio artístico de la Región de Murcia y desarrollar un proyecto artístico propio respetando la autoría.',
    flash=[
        'Vanguardias (inicio del siglo XX): rompen con la imitación de la realidad.',
        'Arte actual: instalación, performance, arte urbano, videoarte, arte digital.',
        'Patrimonio regional: Salzillo, Ramón Gaya, Museo de Bellas Artes de Murcia.',
        'Proyecto: idea → investigación → planificación → producción → exposición.',
        'Autoría: inspirarse sí, copiar no; cita tus referentes.',
    ],
    cero=[
        'El arte de hoy no solo es pintura y escultura.',
        'También son arte un mural, una instalación o un vídeo.',
        'Puedes crear tu propio proyecto con un tema que te importe.',
    ],
    fondo=[
        ('Las vanguardias', r'''<p>A principios del siglo XX, los artistas dejan de imitar la realidad: el <b>fauvismo</b> libera el color, el <b>cubismo</b> rompe la perspectiva única, la <b>abstracción</b> renuncia a representar objetos, el <b>surrealismo</b> pinta los sueños. Después llegan el expresionismo abstracto, el <b>pop art</b> (publicidad y consumo) y el arte conceptual, donde la idea es lo principal.</p>'''),
        ('Arte actual y patrimonio', r'''<p>Hoy conviven la <b>instalación</b>, la <b>performance</b>, el <b>videoarte</b>, el <b>arte digital</b> y el <b>arte urbano</b> (murales y grafitis, legítimos cuando se hacen en espacios autorizados). En la Región puedes visitar el <b>Museo Salzillo</b>, el <b>Museo Ramón Gaya</b> (pintor murciano del siglo XX) y el <b>Museo de Bellas Artes de Murcia</b>, además del patrimonio romano de Cartagena.</p>'''),
        ('Tu proyecto', r'''<p>Elige un tema (el agua, tu barrio, la identidad…), busca <b>referentes</b>, haz bocetos, decide técnica y formato, planifica los tiempos, realiza la obra y prepara una pequeña <b>exposición</b> con una cartela (título, técnica, medidas, año). Si usas imágenes o ideas de otros, <b>cítalos</b>: inspirarse es legítimo; copiar, no.</p>
<div class="box trap"><b>Cuidado</b> Pintar en paredes o mobiliario sin permiso no es arte urbano: es dañar un bien de todos.</div>'''),
    ],
    reel='pl1-t12-proyecto', sim=('ismos', 'Explorador de vanguardias', 'Elige un movimiento artístico del siglo XX: fecha y lugar, artistas, obra clave y qué rompe con el arte anterior.'),
    ejemplos=[
        dict(t='Identificar', enun='Una obra muestra un rostro visto de frente y de perfil a la vez, con formas geométricas. ¿Qué vanguardia es?',
             sol='<p>Cubismo: representa varios puntos de vista a la vez.</p><p class="sol-ok">Cubismo.</p>'),
        dict(t='Cartela', enun='Escribe la cartela de tu obra para la exposición.',
             sol='<p>Autor/a · Título · Técnica (por ejemplo, acrílico sobre cartón) · Medidas (50 × 70 cm) · Año.</p><p class="sol-ok">Datos básicos.</p>'),
        dict(t='Autoría', enun='Te gusta mucho una ilustración que viste en internet. ¿Cómo la usas en tu proyecto?',
             sol='<p>Como referente: analizar qué te gusta (color, composición) y crear algo propio; si la reproduces o la citas, nombra a su autor y respeta su licencia.</p><p class="sol-ok">Inspirarse, no copiar.</p>'),
    ],
    test=[
        dict(q='El surrealismo se interesa por…', o=[
            ('los sueños y el subconsciente', True, 'Dalí, Miró.'),
            ('la publicidad', False, 'Pop art.'),
            ('la velocidad', False, 'Futurismo.'),
            ('la geometría pura', False, 'Abstracción geométrica.')]),
        dict(q='Una obra que ocupa un espacio y se recorre es una…', o=[
            ('instalación', True, 'Arte contemporáneo.'),
            ('acuarela', False, 'No.'),
            ('xilografía', False, 'No.'),
            ('miniatura', False, 'No.')]),
        dict(q='Ramón Gaya fue…', o=[
            ('un pintor murciano del siglo XX', True, 'Museo en Murcia.'),
            ('un escultor romano', False, 'No.'),
            ('un director de cine', False, 'No.'),
            ('un arquitecto gótico', False, 'No.')]),
        dict(q='La primera fase de un proyecto artístico es…', o=[
            ('la idea', True, 'Tema e intención.'),
            ('la exposición', False, 'Es la última.'),
            ('comprar materiales', False, 'Después.'),
            ('enmarcar', False, 'No.')]),
    ],
    trucos=['Vanguardia = ruptura.', 'Cita tus referentes.', 'Cartela: autor, título, técnica, medidas, año.'],
    errores=['Confundir arte urbano con vandalismo.', 'Copiar sin citar.', 'Saltarse los bocetos.'],
    videos=[('scZf0l4529M', '¿Qué es el arte contemporáneo? En 11 minutos', 'Artefact')],
    mas=r'''<p>Visita (en persona o en su web) uno de los museos de la Región y elige una obra para presentarla a la clase en dos minutos.</p>''',
)
