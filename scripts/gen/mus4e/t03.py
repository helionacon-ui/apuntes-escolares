from svgs import *
from ._fig import tabla


def figs():
    b = ''
    formas = [('Binaria', 'AB', [AC, C2]), ('Ternaria', 'ABA', [AC, C2, AC]), ('Rondó', 'ABACA', [AC, C2, AC, C3, AC]), ('Estrofa-estribillo', 'EeEeE', [C5, C4, C5, C4, C5])]
    for j, (n, s, cs) in enumerate(formas):
        y = 16 + j * 44
        b += txt(12, y + 20, n, FG, 12.5, 'start', True)
        for i, (l, c) in enumerate(zip(s, cs)):
            b += f'<rect x="{150 + i * 50}" y="{y}" width="46" height="30" rx="5" fill="{c}" fill-opacity=".25" stroke="{c}"/>' + txt(173 + i * 50, y + 20, l.upper(), c, 13, 'middle', True)
    b += txt(260, 196, 'E = estrofa · e = estribillo', MU, 11, 'middle')
    f1 = svg(420, 204, b, 'Formas musicales')
    rows = [('Monodía', 'una sola melodía (canto gregoriano)', AC), ('Melodía acompañada', 'melodía + acordes (casi todo el pop)', C2), ('Homofonía', 'varias voces con el mismo ritmo (coral)', C3),
            ('Contrapunto', 'voces independientes que se imitan (canon)', C4), ('Ostinato', 'motivo que se repite sin parar', C5)]
    f2 = tabla(rows, x2=170, size=12, label='Texturas')
    return [('Forma', f1, 'La forma es la organización de las partes: repetición, contraste y variación.'),
            ('Textura', f2, 'La textura describe cómo se combinan las líneas sonoras.')]


T = dict(
    n=3, id='forma', titulo='Forma y textura', bloque='Escucha y análisis', saberes=['A1'],
    objetivo='Reconocer al escuchar las formas musicales más habituales y los tipos de textura, y utilizar la repetición, el contraste y la variación al crear.',
    flash=[
        'Principios: repetición, contraste y variación.',
        'Formas: binaria AB, ternaria ABA, rondó ABACA, estrofa-estribillo, tema y variaciones.',
        'Partes de una canción: introducción, estrofa, estribillo, puente, coda.',
        'Texturas: monodía, melodía acompañada, homofonía, contrapunto.',
        'Ostinato: motivo repetido.',
    ],
    cero=[
        'Las canciones tienen partes que se repiten y partes nuevas.',
        'Reconocer esas partes ayuda a escuchar y a componer.',
        'La textura es como el «tejido»: más fino o más denso.',
    ],
    fondo=[
        ('La forma', r'''<p>Toda música combina <b>repetición</b> (da unidad), <b>contraste</b> (da interés) y <b>variación</b> (repite cambiando algo). Las letras representan secciones: <b>AB</b> (binaria), <b>ABA</b> (ternaria), <b>ABACA</b> (rondó). En la música popular domina la forma <b>estrofa-estribillo</b>, con introducción, estrofas (letra cambiante), estribillo (se repite igual), puente (sección contrastante) y coda (final).</p>'''),
        ('La textura', r'''<p>La <b>monodía</b> es una sola línea melódica. La <b>melodía acompañada</b> tiene una melodía principal y un acompañamiento de acordes. En la <b>homofonía</b> todas las voces avanzan con el mismo ritmo, como en un coro que canta acordes. En el <b>contrapunto</b> cada voz es independiente; en el <b>canon</b> todas cantan la misma melodía entrando en momentos distintos.</p>'''),
        ('Escuchar con atención', r'''<p>Para analizar una obra: anota el instrumento o la voz que lleva la melodía, marca con letras cada sección nueva y cuándo vuelve una conocida, y fíjate en si las voces van juntas o separadas. Un <b>musicograma</b> representa todo esto con dibujos y colores.</p>
<div class="box trap"><b>Cuidado</b> Una sección que vuelve con un pequeño cambio se marca A′ (A prima), no con una letra nueva.</div>'''),
    ],
    reel='mu4-t3-forma', sim=('forma', 'Reconoce la forma y la textura', 'Responde preguntas sobre formas musicales y texturas a partir de descripciones de lo que se escucha.'),
    ejemplos=[
        dict(t='Analizar', enun='Una canción: intro, estrofa 1, estribillo, estrofa 2, estribillo, puente, estribillo, coda. Escríbelo con letras.',
             sol='<p>Intro – A – B – A – B – C – B – coda (A estrofa, B estribillo, C puente).</p><p class="sol-ok">Estrofa-estribillo con puente.</p>'),
        dict(t='Textura', enun='Un cantautor canta acompañándose con la guitarra. ¿Qué textura es?',
             sol='<p>Melodía acompañada: voz principal y acordes de guitarra.</p><p class="sol-ok">Melodía acompañada.</p>'),
        dict(t='Rondó', enun='¿Por qué el rondó se parece a un estribillo?',
             sol='<p>Porque la sección A vuelve una y otra vez entre episodios diferentes, igual que el estribillo entre estrofas.</p><p class="sol-ok">A recurrente.</p>'),
    ],
    test=[
        dict(q='ABA es una forma…', o=[
            ('ternaria', True, 'Exposición, contraste, vuelta.'),
            ('binaria', False, 'AB.'),
            ('rondó', False, 'ABACA.'),
            ('libre', False, 'No.')]),
        dict(q='El canto gregoriano tiene textura…', o=[
            ('monódica', True, 'Una sola línea.'),
            ('homofónica', False, 'No.'),
            ('contrapuntística', False, 'No.'),
            ('de melodía acompañada', False, 'No lleva acompañamiento.')]),
        dict(q='El puente en una canción es…', o=[
            ('una sección contrastante', True, 'Suele ir antes del último estribillo.'),
            ('el final', False, 'Eso es la coda.'),
            ('el estribillo', False, 'No.'),
            ('la introducción', False, 'No.')]),
        dict(q='Un canon es un ejemplo de…', o=[
            ('contrapunto imitativo', True, 'Las voces se imitan.'),
            ('monodía', False, 'No.'),
            ('homofonía', False, 'No.'),
            ('ostinato', False, 'No.')]),
    ],
    trucos=['Letra nueva = sección nueva.', 'A′ = A con cambios.', 'Estribillo = letra que se repite.'],
    errores=['Llamar estribillo a cualquier parte pegadiza.', 'Confundir homofonía y melodía acompañada.', 'Poner letra nueva a una vuelta variada.'],
    videos=[('mwjguk-LRgE', 'La textura musical', 'Profe Música Instituto')],
    mas=r'''<p>Elige tu canción favorita y haz un musicograma con colores para cada sección.</p>''',
)
