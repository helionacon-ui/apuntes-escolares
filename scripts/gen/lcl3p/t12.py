from svgs import *
from ._fig import tabla


def figs():
    rows = [('Verso', 'cada línea del poema', AC), ('Estrofa', 'grupo de versos', C3), ('Rima', 'sonidos iguales al final', C4), ('Comparación', 'blanco como la nieve', C6)]
    f1 = tabla(rows, x2=120, size=15, label='El poema')
    rows2 = [('Personajes', 'quién habla', AC), ('Diálogo', 'lo que dicen', C3), ('Acotación', 'entre paréntesis: cómo y dónde', C4), ('Actos y escenas', 'las partes de la obra', C6)]
    f2 = tabla(rows2, x2=165, size=15, label='El texto teatral')
    return [('Poesía', f1, 'Los poemas se leen con ritmo, como una canción.'),
            ('Teatro', f2, 'Las acotaciones no se dicen en voz alta: se representan.')]


T = dict(
    n=12, id='poesia', titulo='Poesía, teatro y tradición oral', bloque='Educación literaria', saberes=['C3'],
    objetivo='Reconocer verso, estrofa y rima, recitar poemas, identificar las partes de un texto teatral y disfrutar de refranes, adivinanzas, trabalenguas y canciones populares.',
    flash=[
        'Verso: cada línea. Estrofa: grupo de versos.',
        'Rima: sonidos iguales al final de los versos.',
        'Comparación: «como»…',
        'Teatro: diálogo y acotaciones.',
        'Tradición oral: refranes, adivinanzas, trabalenguas.',
    ],
    cero=[
        '«Luna» y «cuna» riman.',
        'En el teatro, «(Entra corriendo)» es una acotación.',
        '«Al que madruga, Dios le ayuda» es un refrán.',
    ],
    fondo=[
        ('La poesía', r'''<p>Un <b>poema</b> se escribe en <b>versos</b> (líneas) agrupados en <b>estrofas</b>. Muchos tienen <b>rima</b>: palabras con el mismo sonido al final (barco/charco). Los poetas usan <b>comparaciones</b> («sus ojos brillan como estrellas») y <b>personificaciones</b> («el viento canta»).</p>'''),
        ('El teatro', r'''<p>Un <b>texto teatral</b> se escribe para ser representado. Aparecen los nombres de los <b>personajes</b>, lo que dicen (<b>diálogo</b>) y las <b>acotaciones</b> entre paréntesis, que explican cómo se mueven o hablan. La obra se divide en <b>actos</b> y <b>escenas</b>.</p>'''),
        ('La tradición oral', r'''<p>Hay textos que aprendemos de oídas: <b>refranes</b> («En abril, aguas mil»), <b>adivinanzas</b>, <b>trabalenguas</b> y <b>canciones</b> populares. En Murcia se conservan cantos de la huerta y aguilandos navideños.</p>
<div class="box tip"><b>Truco</b> Para recitar, marca el ritmo con suaves golpes en la mesa.</div>'''),
    ],
    reel='l3p-t12-poesia', sim=('refranes', 'Completa el refrán', 'Elige el final de cada refrán y descubre qué significa.'),
    ejemplos=[
        dict(t='Rima', enun='Busca palabras que rimen con «mar».',
             sol='<p>Que acaben en -ar.</p><p class="sol-ok">jugar, cantar, nadar, soñar</p>'),
        dict(t='Comparación', enun='Completa: «El agua del Mar Menor es tan tranquila como…»',
             sol='<p>Con «como» y algo parecido.</p><p class="sol-ok">…como un espejo.</p>'),
        dict(t='Acotación', enun='Escribe una acotación para un personaje que entra asustado.',
             sol='<p>Entre paréntesis.</p><p class="sol-ok">(Entra temblando y mirando hacia atrás.)</p>'),
    ],
    test=[
        dict(q='Cada línea de un poema es…', o=[
            ('un verso', True, 'Línea.'),
            ('una estrofa', False, 'Grupo de versos.'),
            ('una rima', False, 'Sonido final.'),
            ('un párrafo', False, 'Eso es en prosa.')]),
        dict(q='¿Qué palabras riman?', o=[
            ('flor / color', True, 'Acaban en -or.'),
            ('sol / luna', False, 'No.'),
            ('casa / perro', False, 'No.'),
            ('mesa / silla', False, 'No.')]),
        dict(q='En teatro, las acotaciones van…', o=[
            ('entre paréntesis', True, 'Y no se dicen en voz alta.'),
            ('entre comillas', False, 'No.'),
            ('en verso', False, 'No.'),
            ('al final de la obra', False, 'No.')]),
        dict(q='«En abril, aguas mil» es…', o=[
            ('un refrán', True, 'Dicho popular.'),
            ('una adivinanza', False, 'No pregunta nada.'),
            ('una acotación', False, 'No.'),
            ('un trabalenguas', False, 'No.')]),
    ],
    trucos=['Rima = mismo final.', 'Acotación = paréntesis.'],
    errores=['Leer las acotaciones en voz alta al representar.', 'Recitar sin pausas al final del verso.', 'Pensar que todos los poemas riman.'],
    videos=[('-zX1wElrRrQ', 'La rima asonante y consonante, verso y estrofa', 'SmartFun')],
    mas=r'''<p>Aprende con tu familia un trabalenguas y una adivinanza y recítalos en clase.</p>''',
)
