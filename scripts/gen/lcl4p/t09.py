from svgs import *
from ._fig import tabla


def figs():
    rows = [('Sinónimos', 'contento = alegre', AC), ('Antónimos', 'alto ≠ bajo', C2), ('Familia', 'mar, marinero, marea', C3), ('Polisemia', 'banco (asiento / dinero)', C4), ('Compuestas', 'saca + corchos', C6)]
    f1 = tabla(rows, x2=120, size=15, label='Relaciones entre palabras')
    rows2 = [('Orden', 'alfabético: a, b, c…', AC), ('Palabras guía', 'arriba de cada página', C3), ('Entrada', 'la palabra en negrita', C4), ('Acepciones', 'significados numerados', C6)]
    f2 = tabla(rows2, x2=130, size=15, label='Usar el diccionario')
    return [('Jugar con las palabras', f1, 'Prefijos como re- o des- también crean palabras nuevas.'),
            ('El diccionario', f2, 'Busca los verbos en infinitivo y los adjetivos en masculino singular.')]


T = dict(
    n=9, id='vocabulario', titulo='Vocabulario y diccionario', bloque='Reflexión sobre la lengua', saberes=['D4'],
    objetivo='Ampliar el vocabulario con sinónimos, antónimos, familias de palabras, palabras compuestas, prefijos y sufijos y polisemia, y usar el diccionario para buscar significados.',
    flash=[
        'Sinónimos: significan lo mismo.',
        'Antónimos: significan lo contrario.',
        'Familia de palabras: comparten la misma raíz.',
        'Prefijos (des-, re-) y sufijos (-ito, -ero).',
        'Diccionario: orden alfabético y palabras guía.',
    ],
    cero=[
        '«Bonito» y «precioso» son sinónimos.',
        '«Pan», «panadero» y «panadería» son de la misma familia.',
        '«Paraguas» es una palabra compuesta: para + aguas.',
    ],
    fondo=[
        ('Relaciones de significado', r'''<p>Los <b>sinónimos</b> tienen un significado parecido (rápido, veloz) y los <b>antónimos</b>, contrario (abrir, cerrar). Una palabra <b>polisémica</b> tiene varios significados: «sierra» es una herramienta y también un grupo de montañas, como la Sierra Espuña.</p>'''),
        ('Formar palabras', r'''<p>Las palabras de una misma <b>familia</b> comparten la raíz: flor, florero, floristería. Con <b>prefijos</b> (delante) y <b>sufijos</b> (detrás) formamos palabras nuevas: hacer → <b>des</b>hacer, casa → cas<b>ita</b>. Las palabras <b>compuestas</b> unen dos palabras: sacapuntas, girasol.</p>'''),
        ('El diccionario', r'''<p>En el diccionario las palabras están en <b>orden alfabético</b>. Las <b>palabras guía</b> de arriba indican la primera y la última de la página. Si una palabra tiene varios significados, aparecen numerados: son las <b>acepciones</b>.</p>
<div class="box tip"><b>Truco</b> «Corrí» no está en el diccionario: busca «correr».</div>'''),
    ],
    reel='l4p-t9-vocabulario', sim=('lexico', 'Reto de vocabulario', 'Responde a preguntas de sinónimos, antónimos, prefijos, sufijos y familias de palabras.'),
    ejemplos=[
        dict(t='Familia', enun='Escribe tres palabras de la familia de «pez».',
             sol='<p>Misma raíz.</p><p class="sol-ok">pescado, pescador, pescadería</p>'),
        dict(t='Antónimos', enun='Escribe el antónimo con un prefijo: ordenado, hacer, posible.',
             sol='<p>des- o im-.</p><p class="sol-ok">desordenado, deshacer, imposible</p>'),
        dict(t='Orden', enun='Ordena alfabéticamente: naranja, limón, granada, higo.',
             sol='<p>g, h, l, n.</p><p class="sol-ok">granada, higo, limón, naranja</p>'),
    ],
    test=[
        dict(q='Un sinónimo de «enfadado» es…', o=[
            ('molesto', True, 'Significa lo mismo.'),
            ('feliz', False, 'Es antónimo.'),
            ('cansado', False, 'No.'),
            ('dormido', False, 'No.')]),
        dict(q='¿Qué palabra es compuesta?', o=[
            ('salvavidas', True, 'salva + vidas.'),
            ('librería', False, 'Lleva sufijo.'),
            ('deshacer', False, 'Lleva prefijo.'),
            ('mesa', False, 'Es simple.')]),
        dict(q='Para buscar «saltaron» en el diccionario busco…', o=[
            ('saltar', True, 'El infinitivo.'),
            ('saltaron', False, 'Las formas conjugadas no aparecen.'),
            ('salto', False, 'Es otra palabra.'),
            ('salta', False, 'No.')]),
        dict(q='¿Cuál NO es de la familia de «tierra»?', o=[
            ('tiempo', True, 'No comparte raíz.'),
            ('terreno', False, 'Sí lo es.'),
            ('enterrar', False, 'Sí lo es.'),
            ('terrestre', False, 'Sí lo es.')]),
    ],
    trucos=['Prefijo delante, sufijo detrás.', 'Verbos en infinitivo para buscar en el diccionario.'],
    errores=['Buscar una forma conjugada en el diccionario.', 'Repetir la misma palabra en un texto: usa sinónimos.', 'Pensar que todas las palabras parecidas son de la misma familia.'],
    videos=[('t8di_2Y5PAg', 'Cómo usar el diccionario', 'Clases Particulares en Ávila')],
    mas=r'''<p>Apunta en un cuaderno las palabras nuevas que aprendas cada semana con su significado y un dibujo.</p>''',
)
