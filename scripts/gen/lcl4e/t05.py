from svgs import *
from ._fig import tabla


def figs():
    rows = [('Derivación', 'lexema + afijos: pan → panadería, des-hacer', AC), ('Composición', 'dos lexemas: sacacorchos, agridulce', C2),
            ('Parasíntesis', 'prefijo y sufijo a la vez: en-roj-ecer', C3), ('Acronimia', 'trozos de palabras: Mercosur', C4),
            ('Siglas', 'iniciales: ONU, DGT', C5), ('Préstamos', 'de otras lenguas: wifi, fútbol, almohada', C6)]
    f1 = tabla(rows, x2=125, size=12.5, label='Procedimientos de formación de palabras')
    rows2 = [('Sinonimia', 'mismo significado: empezar / comenzar', AC), ('Antonimia', 'significado opuesto: frío / calor', C2),
             ('Polisemia', 'una palabra, varios sentidos: banco', C3), ('Homonimia', 'misma forma, distinto origen: vino (bebida / venir)', C4),
             ('Hiperonimia', 'general / particular: flor / rosa', C5), ('Denotación', 'sentido literal; connotación: el añadido', C6)]
    f2 = tabla(rows2, x2=125, size=12.5, label='Relaciones de significado')
    return [('Formar palabras', f1, 'La mayor parte del léxico nuevo se forma con piezas que ya existen.'),
            ('Significado', f2, 'Las palabras se relacionan entre sí formando redes de sentido.')]


T = dict(
    n=5, id='lexico', titulo='El léxico: formación de palabras y significado', bloque='Reflexión sobre la lengua', saberes=['D1'],
    objetivo='Analizar la estructura de las palabras (lexema y morfemas), reconocer los procedimientos de formación y las relaciones de significado, y usar el diccionario con precisión.',
    flash=[
        'Lexema: parte con el significado. Morfemas: flexivos (género, número, persona) y derivativos (prefijos y sufijos).',
        'Derivada: lexema + afijo. Compuesta: dos lexemas. Parasintética: prefijo + sufijo a la vez, o composición + derivación.',
        'Siglas (ONU), acrónimos (Renfe), préstamos (selfi) y calcos.',
        'Sinonimia, antonimia, polisemia, homonimia, hiperonimia.',
        'Denotación (sentido objetivo) y connotación (valores añadidos).',
    ],
    cero=[
        'Las palabras se construyen con piezas, como las de un juego de construcción.',
        'Conociendo las piezas puedes adivinar el significado de palabras nuevas.',
        'Además, las palabras se relacionan: sinónimos, contrarios, familias…',
    ],
    fondo=[
        ('Estructura de la palabra', r'''<p>En <i>panaderas</i>: <b>pan</b> (lexema), <b>-ader-</b> (morfema derivativo sufijo), <b>-a</b> (género) y <b>-s</b> (número). Los prefijos van delante (<i>re-</i>, <i>des-</i>, <i>in-</i>) y los sufijos detrás (<i>-ero</i>, <i>-dad</i>, <i>-ción</i>). Las palabras que comparten lexema forman una <b>familia léxica</b>: mar, marino, marea, marisco, amerizar.</p>'''),
        ('Formación', r'''<p><b>Derivación</b>: añadir afijos (<i>huerta → huertano</i>). <b>Composición</b>: unir lexemas (<i>limpiaparabrisas</i>, <i>pelirrojo</i>). <b>Parasíntesis</b>: <i>a-tard-ecer</i> (no existe *atarde ni *tardecer) o <i>quinceañero</i> (composición + derivación). Además, la lengua toma <b>préstamos</b> (del árabe <i>acequia</i> o <i>noria</i>, tan presentes en la huerta murciana; del inglés <i>wifi</i>) y crea <b>siglas</b> y <b>acrónimos</b>.</p>'''),
        ('Relaciones de significado', r'''<p>Una palabra <b>polisémica</b> tiene varios significados relacionados (<i>pluma</i> de ave y de escribir). Los <b>homónimos</b> coinciden por casualidad: <i>haya</i> (árbol) y <i>haya</i> (de haber). Los <b>hiperónimos</b> engloban a los <b>hipónimos</b>. La <b>connotación</b> añade valores subjetivos: <i>casa</i> y <i>hogar</i> denotan lo mismo, pero <i>hogar</i> connota afecto.</p>
<div class="box trap"><b>Cuidado</b> En <i>enrojecer</i> no basta con decir derivada: prefijo y sufijo entran a la vez (parasintética).</div>'''),
    ],
    reel='l4-t5-lexico', sim=('palabras', 'Desmonta palabras', 'Elige una palabra: verás su lexema, sus morfemas y el procedimiento de formación.'),
    ejemplos=[
        dict(t='Análisis', enun='Analiza la estructura de «deshacían».',
             sol='<p><i>des-</i> (prefijo), <i>hac-</i> (lexema), <i>-ía</i> (tiempo y modo), <i>-n</i> (persona y número).</p><p class="sol-ok">Derivada por prefijación.</p>'),
        dict(t='Formación', enun='Clasifica: «sacapuntas», «empobrecer», «ONG», «librería».',
             sol='<p>Sacapuntas: compuesta. Empobrecer: parasintética. ONG: sigla. Librería: derivada.</p><p class="sol-ok">Compuesta, parasintética, sigla y derivada.</p>'),
        dict(t='Significado', enun='¿Qué relación hay entre «banco» (asiento) y «banco» (entidad)?',
             sol='<p>La RAE los considera una misma palabra con varias acepciones que comparten origen.</p><p class="sol-ok">Polisemia.</p>'),
    ],
    test=[
        dict(q='En «gatitos», «-it-» es…', o=[
            ('un sufijo diminutivo', True, 'Morfema derivativo.'),
            ('el lexema', False, 'El lexema es «gat-».'),
            ('un morfema de número', False, 'Ese es «-s».'),
            ('un prefijo', False, 'Va detrás.')]),
        dict(q='«Aterrizar» es una palabra…', o=[
            ('parasintética', True, 'a- y -izar a la vez: no existen *aterra ni *terrizar con ese sentido.'),
            ('compuesta', False, 'Solo hay un lexema.'),
            ('simple', False, 'Tiene afijos.'),
            ('una sigla', False, 'No.')]),
        dict(q='«Flor» respecto a «margarita» es…', o=[
            ('hiperónimo', True, 'Más general.'),
            ('hipónimo', False, 'Al revés.'),
            ('sinónimo', False, 'No significan lo mismo.'),
            ('antónimo', False, 'No.')]),
        dict(q='«Acequia» es un préstamo del…', o=[
            ('árabe', True, 'Como «noria» o «aljibe».'),
            ('latín', False, 'No directamente.'),
            ('inglés', False, 'No.'),
            ('francés', False, 'No.')]),
    ],
    trucos=['Para hallar el lexema, busca palabras de la misma familia.', 'Parasintética: prueba a quitar solo el prefijo o solo el sufijo; si no existe la palabra, lo es.', 'Usa el diccionario en línea de la RAE para comprobar acepciones.'],
    errores=['Confundir morfema flexivo y derivativo.', 'Llamar compuesta a cualquier palabra larga.', 'Confundir polisemia y homonimia.'],
    videos=[('CeD0Yf9-ZhA', '¿Cómo saber si es una palabra simple, derivada, compuesta o parasintética?', 'AnaProfedeLengua')],
    mas=r'''<p>Investiga palabras de origen árabe relacionadas con el agua y el regadío en la Vega del Segura: acequia, azud, aljibe, noria, alberca… ¿Qué significa cada una?</p>''',
)
