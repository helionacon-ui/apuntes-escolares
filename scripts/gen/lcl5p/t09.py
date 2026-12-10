from svgs import *
from ._fig import tabla


def figs():
    rows = [('Sinónimos', 'igual significado: bonito / precioso', AC), ('Antónimos', 'significado contrario: frío / caliente', C2), ('Polisémicas', 'varios significados: banco, hoja', C3),
            ('Homófonas', 'suenan igual: hola / ola', C4), ('Familia', 'mar, marinero, marítimo, marea', C5)]
    f1 = tabla(rows, x2=120, size=14, label='Relaciones entre palabras')
    rows2 = [('Prefijo', 'delante: des-hacer, re-leer, in-útil', AC), ('Lexema', 'la parte que da el significado: pan', C2), ('Sufijo', 'detrás: pan-adero, pan-ecillo', C3),
             ('Compuesta', 'dos palabras: saca + puntas', C4), ('Diminutivo', '-ito, -illo, -ico: barquico', C5)]
    f2 = tabla(rows2, x2=110, size=14, label='Cómo se forman las palabras')
    return [('Palabras que se parecen', f1, 'Usar sinónimos evita repetir palabras en un texto.'),
            ('Piezas de las palabras', f2, 'El sufijo -ico de los diminutivos es muy típico de la Región de Murcia.')]


T = dict(
    n=9, id='vocabulario', titulo='El vocabulario', bloque='Reflexión sobre la lengua', saberes=['D4'],
    objetivo='Reconocer sinónimos, antónimos, palabras polisémicas y homófonas, formar palabras con prefijos y sufijos, agrupar familias de palabras y usar el diccionario.',
    flash=[
        'Sinónimos: mismo significado. Antónimos: contrario.',
        'Polisémica: una palabra con varios significados.',
        'Prefijos (delante) y sufijos (detrás) forman palabras nuevas.',
        'Familia de palabras: comparten el lexema.',
        'Diccionario: orden alfabético y palabras guía.',
    ],
    cero=[
        'Un «ratón» puede ser un animal o el del ordenador.',
        '«Pan», «panadero» y «empanada» son de la misma familia.',
        'Las palabras en el diccionario aparecen en infinitivo y en masculino singular.',
    ],
    fondo=[
        ('Significado de las palabras', r'''<ul><li><b>Sinónimos</b>: significan lo mismo o casi: <i>empezar, comenzar, iniciar</i>.</li><li><b>Antónimos</b>: significan lo contrario: <i>subir / bajar, posible / imposible</i>.</li><li><b>Polisémicas</b>: tienen varios significados: <i>banco</i> (para sentarse, de dinero, de peces).</li><li><b>Homófonas</b>: suenan igual y se escriben distinto: <i>vaca / baca, hecho / echo</i>.</li></ul>'''),
        ('Formación de palabras', r'''<p>Muchas palabras se forman a partir de otra añadiendo piezas al <b>lexema</b>:</p>
<ul><li><b>Prefijos</b>: <i>des-</i> (contrario), <i>re-</i> (repetir), <i>pre-</i> (antes), <i>in-/im-</i> (no): <i>imposible</i>.</li><li><b>Sufijos</b>: <i>-ero/-era</i> (oficio), <i>-dad</i> (cualidad), <i>-mente</i> (modo): <i>pescadero, bondad, tranquilamente</i>.</li><li><b>Compuestas</b>: dos palabras se juntan: <i>abrelatas, girasol</i>.</li></ul>'''),
        ('Familias de palabras', r'''<p>Las palabras que comparten el mismo lexema forman una <b>familia</b>: <i>flor, florero, florista, florecer, floral</i>.</p>
<div class="box trap"><b>Cuidado</b> «Florida» puede ser de la familia, pero «floja» no: el parecido de letras no basta, hace falta relación de significado.</div>'''),
        ('Usar el diccionario', r'''<p>En el diccionario las palabras van en <b>orden alfabético</b>. Las <b>palabras guía</b> de arriba de cada página indican la primera y la última de esa página.</p>
<p>Busca los verbos en infinitivo (<i>corrió → correr</i>) y los nombres y adjetivos en masculino singular (<i>blancas → blanco</i>). El diccionario de la Real Academia Española se puede consultar gratis en internet sin registrarse.</p>'''),
    ],
    reel='l5p-t9-vocabulario', sim=('lexico', 'Reto de vocabulario', 'Responde a preguntas de sinónimos, antónimos, prefijos, sufijos y familias de palabras.'),
    ejemplos=[
        dict(t='Familia', enun='Escribe cuatro palabras de la familia de «pez».',
             sol='<p>Comparten el lexema pez/pesc-.</p><p class="sol-ok">Pescado, pescador, pescadería, pecera.</p>'),
        dict(t='Prefijo', enun='Forma el antónimo con un prefijo: «ordenado», «paciente», «hacer».',
             sol='<p>des-, im-, des-.</p><p class="sol-ok">Desordenado, impaciente, deshacer.</p>'),
        dict(t='Polisemia', enun='Escribe dos oraciones con dos significados de «hoja».',
             sol='<p>Una de árbol y otra de papel.</p><p class="sol-ok">«Cayó una hoja del naranjo». «Escribe en una hoja en blanco».</p>'),
    ],
    test=[
        dict(q='Un sinónimo de «rápido» es…', o=[
            ('veloz', True, 'Significan lo mismo.'),
            ('lento', False, 'Es el antónimo.'),
            ('rapidez', False, 'Es de su familia, pero es un sustantivo.'),
            ('raro', False, 'No.')]),
        dict(q='En «releer», «re-» es…', o=[
            ('un prefijo', True, 'Va delante y significa «otra vez».'),
            ('un sufijo', False, 'Los sufijos van detrás.'),
            ('el lexema', False, 'El lexema es «le-».'),
            ('una palabra compuesta', False, 'No.')]),
        dict(q='¿Qué palabra NO es de la familia de «tierra»?', o=[
            ('tierno', True, 'Se parece, pero no tiene relación de significado.'),
            ('terremoto', False, 'Sí es de la familia.'),
            ('enterrar', False, 'Sí es de la familia.'),
            ('terrestre', False, 'Sí es de la familia.')]),
        dict(q='Para buscar «cantábamos» en el diccionario, buscas…', o=[
            ('cantar', True, 'Los verbos se buscan en infinitivo.'),
            ('cantábamos', False, 'No aparece así.'),
            ('canto', False, 'No.'),
            ('cantante', False, 'Es otra palabra.')]),
    ],
    trucos=['Para encontrar el lexema, busca lo que se repite en la familia.', 'Lee la palabra guía antes de pasar páginas.'],
    errores=['Agrupar palabras por parecido de letras sin relación de significado.', 'Confundir homófonas: «a ver» y «haber».', 'Buscar verbos conjugados en el diccionario.'],
    videos=[('t8di_2Y5PAg', 'Cómo usar el diccionario', 'Clases Particulares en Ávila')],
    mas=r'''<p>Haz un cuaderno de palabras nuevas: cada vez que leas una que no conoces, apúntala con su significado. En ESO estudiarás la formación de palabras con más detalle.</p>''',
)
