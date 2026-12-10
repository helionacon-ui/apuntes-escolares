from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Antes', ['título, imágenes', '¿de qué irá?'], AC), ('Durante', ['subrayar', 'palabras nuevas'], C2), ('Después', ['idea principal', 'resumen'], C4)],
               label='Leer en tres momentos', bw=120, gap=36, h=80, size=14)
    rows = [('Literal', '¿Qué dice el texto?', AC), ('Inferencial', '¿Qué se deduce aunque no lo diga?', C2), ('Crítica', '¿Qué opino yo?', C4)]
    f2 = tabla(rows, x2=110, size=15, label='Tres tipos de preguntas')
    return [('Leer con un plan', f1, 'Antes de leer, haz hipótesis; durante, comprueba; después, resume.'),
            ('Preguntas sobre un texto', f2, 'Si alguien entra con el paraguas mojado, deduces que llueve: eso es inferir.')]


T = dict(
    n=3, id='comprension', titulo='Leer y comprender', bloque='Comunicación', saberes=['B3', 'C1'],
    objetivo='Usar estrategias antes, durante y después de leer, encontrar la idea principal y las secundarias, hacer inferencias, resumir un texto y opinar sobre él.',
    flash=[
        'Antes de leer: título, imágenes, hipótesis.',
        'Idea principal: lo más importante del texto o del párrafo.',
        'Ideas secundarias: amplían o explican la principal.',
        'Inferir: deducir lo que el texto no dice.',
        'Resumir: contar lo esencial con tus palabras y más corto.',
    ],
    cero=[
        'Leer bien no es leer rápido: es entender.',
        'Cada párrafo suele tener una idea importante.',
        'La biblioteca del cole y las bibliotecas municipales prestan libros gratis.',
    ],
    fondo=[
        ('Estrategias de lectura', r'''<ol><li><b>Antes</b>: mira el título y las imágenes y piensa de qué tratará.</li><li><b>Durante</b>: subraya lo importante y busca en el diccionario las palabras que no entiendas.</li><li><b>Después</b>: di con una frase de qué trata y resume.</li></ol>'''),
        ('Idea principal e ideas secundarias', r'''<p>Lee este párrafo:</p>
<p><i>Las tortugas bobas a veces dejan sus huevos en las playas de la Región de Murcia. Las hembras salen de noche, cavan un hoyo en la arena y ponen alrededor de cien huevos. Por eso es importante no dejar basura en la playa.</i></p>
<p>La <b>idea principal</b> es que las tortugas bobas ponen huevos en playas de la Región. Las <b>secundarias</b> explican cómo lo hacen y por qué hay que cuidar la playa.</p>'''),
        ('Inferir', r'''<p>Inferir es deducir algo que el texto no dice directamente. Si lees «Marta cerró el paraguas y se sacudió el abrigo antes de entrar», puedes inferir que <b>estaba lloviendo</b>.</p>'''),
        ('Resumir y opinar', r'''<p>Un <b>resumen</b>:</p><ul><li>Es más corto que el texto (más o menos una cuarta parte).</li><li>Recoge solo las ideas importantes.</li><li>Está escrito con tus palabras, sin copiar frases.</li><li>No incluye tu opinión.</li></ul>
<p>Después de resumir, puedes <b>valorar</b> el texto: ¿te ha gustado?, ¿estás de acuerdo?, ¿por qué?</p>
<div class="box trap"><b>Cuidado</b> Un resumen no es copiar las primeras líneas.</div>'''),
    ],
    reel='l5p-t3-leer', sim=('lectura', 'Lee y responde', 'Lee el texto y contesta: hay preguntas literales, de inferir y de opinar.'),
    ejemplos=[
        dict(t='Idea principal', enun='«El esparto crece en zonas secas de Murcia. Con él se hacían cuerdas, cestos y alpargatas. Hoy algunos artesanos mantienen este oficio». ¿Cuál es la idea principal?',
             sol='<p>Todo el texto habla del esparto y sus usos.</p><p class="sol-ok">El esparto es una planta de zonas secas de Murcia que se usa en artesanía.</p>'),
        dict(t='Inferir', enun='«Pablo miró el reloj, cogió la mochila a toda prisa y salió corriendo sin desayunar». ¿Qué le pasa?',
             sol='<p>Las prisas y el reloj dan la pista.</p><p class="sol-ok">Llega tarde.</p>'),
        dict(t='Resumir', enun='Resume en una frase el párrafo de las tortugas bobas.',
             sol='<p>Solo lo esencial.</p><p class="sol-ok">Las tortugas bobas ponen huevos en playas de la Región y hay que mantenerlas limpias.</p>'),
    ],
    test=[
        dict(q='La idea principal de un texto es…', o=[
            ('lo más importante que dice', True, 'Lo demás la desarrolla.'),
            ('la primera palabra', False, 'No.'),
            ('el título siempre', False, 'A veces el título la resume, pero no siempre.'),
            ('un detalle curioso', False, 'Eso es una idea secundaria.')]),
        dict(q='Un buen resumen…', o=[
            ('usa tus palabras y es más corto', True, 'Recoge lo esencial.'),
            ('copia el primer párrafo', False, 'No.'),
            ('incluye tu opinión', False, 'La opinión va aparte.'),
            ('es más largo que el texto', False, 'No.')]),
        dict(q='«Al abrir la puerta, el perro saltó y movió la cola sin parar». Se infiere que el perro…', o=[
            ('está contento', True, 'Mover la cola indica alegría.'),
            ('está enfadado', False, 'No.'),
            ('está dormido', False, 'No.'),
            ('tiene frío', False, 'No.')]),
        dict(q='Antes de leer conviene…', o=[
            ('mirar el título y las imágenes', True, 'Así haces hipótesis.'),
            ('leer el final', False, 'No es lo recomendado.'),
            ('subrayarlo todo', False, 'Se subraya durante y solo lo importante.'),
            ('nada', False, 'Hay estrategias útiles.')]),
    ],
    trucos=['Pregúntate en cada párrafo: «¿de qué me habla?».', 'Subraya poco: si lo subrayas todo, no destaca nada.'],
    errores=['Copiar frases enteras en el resumen.', 'Confundir un detalle con la idea principal.', 'Mezclar la opinión con el resumen.'],
    videos=[('SBIyxR8pBNc', 'Comprensión lectora para niños', 'La BiBlioTHeKa')],
    mas=r'''<p>Visita con tu familia la biblioteca de tu barrio y apunta en un cuaderno los libros que lees. En ESO harás resúmenes y esquemas de textos más largos.</p>''',
)
