from svgs import *
from ._fig import tabla, rejilla


def figs():
    f1 = rejilla(['manus (f.) 4.ª', 'manus (pl.)', 'res (f.) 5.ª', 'res (pl.)'],
                 [('N', ['man-us', 'man-us', 'r-es', 'r-es']), ('V', ['man-us', 'man-us', 'r-es', 'r-es']), ('Ac', ['man-um', 'man-us', 'r-em', 'r-es']),
                  ('G', ['man-us', 'man-uum', 'r-ei', 'r-erum']), ('D', ['man-ui', 'man-ibus', 'r-ei', 'r-ebus']), ('Ab', ['man-u', 'man-ibus', 'r-e', 'r-ebus'])],
                 w0=40, cw=110, rh=26, size=12.5, label='Cuarta y quinta declinación')
    rows = [('Con acusativo', 'ad «a, hacia», per «a través de», post «después de»', C4), ('', 'ante «delante de», contra, trans «al otro lado», propter «a causa de»', C4),
            ('Con ablativo', 'a/ab «desde, por», e/ex «de, desde dentro», de «de, sobre»', C6), ('', 'cum «con», sine «sin», pro «delante de, en favor de»', C6),
            ('Con los dos', 'in + Ac «hacia, contra» · in + Ab «en» (lugar)', AC), ('', 'sub + Ac «hacia debajo» · sub + Ab «debajo de»', AC)]
    f2 = tabla(rows, x2=120, size=11.5, label='Preposiciones')
    return [('Cuarta y quinta declinación', f1, '4.ª: genitivo en -us (exercitus, -us «ejército»; domus «casa»). 5.ª: genitivo en -ei (res «cosa», dies «día», fides «fe»).'),
            ('Preposiciones', f2, 'In con acusativo indica movimiento hacia un lugar; con ablativo, situación en un lugar: in urbem venit «vino a la ciudad»; in urbe est «está en la ciudad».')]


T = dict(
    n=6, id='cuarta', titulo='Cuarta y quinta declinación; las preposiciones', bloque='Morfología nominal', saberes=['A2', 'A5'],
    objetivo='Declinar los sustantivos de la cuarta y la quinta declinación, completar el cuadro de las cinco declinaciones, usar las preposiciones de acusativo y de ablativo y traducir los complementos de lugar.',
    flash=[
        '4.ª: genitivo singular -us (manus, -us; exercitus, -us). Neutros en -u (cornu).',
        '5.ª: genitivo singular -ei (res, rei; dies, diei).',
        'Preposiciones de acusativo: ad, per, post, ante, contra, trans, propter…',
        'Preposiciones de ablativo: a/ab, e/ex, de, cum, sine, pro.',
        'In: + acusativo «a, hacia» (dónde a); + ablativo «en» (dónde).',
    ],
    cero=[
        'Con la cuarta y la quinta se completan las cinco declinaciones.',
        'Son pocas palabras, pero muy frecuentes: manus «mano», dies «día», res «cosa».',
        'Las preposiciones, como en castellano, introducen complementos de lugar, tiempo y modo.',
    ],
    fondo=[
        ('La cuarta declinación', r'''<p>Tiene el genitivo singular en <b>-us</b> (con u larga). Son sobre todo masculinos: <i>exercitus</i> «ejército», <i>senatus</i> «senado», <i>fructus</i> «fruto», <i>portus</i> «puerto»; algunos femeninos (<i>manus</i> «mano», <i>domus</i> «casa», que mezcla formas de la 2.ª) y pocos neutros en -u (<i>cornu</i> «cuerno»). Desinencias: -us, -us, -um, -us, -ui, -u | -us, -us, -us, -uum, -ibus, -ibus. La forma <i>-us</i> es muy ambigua: puede ser N, V o G singular y N, V o Ac plural.</p>'''),
        ('La quinta declinación', r'''<p>Tiene el genitivo singular en <b>-ei</b>. Son femeninos salvo <i>dies</i> (masculino, femenino cuando significa «fecha»). Las palabras más frecuentes son <i>res, rei</i> «cosa, asunto» (de ahí <i>res publica</i> «la cosa pública, el Estado»), <i>dies</i> «día», <i>fides</i> «fe, lealtad», <i>spes</i> «esperanza» y <i>acies</i> «línea de batalla». Desinencias: -es, -es, -em, -ei, -ei, -e | -es, -es, -es, -erum, -ebus, -ebus. Con las cinco declinaciones, lo práctico es aprender el genitivo singular de cada una: <b>-ae, -i, -is, -us, -ei</b>.</p>'''),
        ('Las preposiciones', r'''<p>Las preposiciones latinas rigen un caso: <b>acusativo</b> (ad, ante, apud, circum, contra, inter, ob, per, post, propter, trans…) o <b>ablativo</b> (a/ab, cum, de, e/ex, pro, sine…). <b>In</b> y <b>sub</b> rigen los dos con significados distintos: con acusativo indican <b>movimiento hacia</b> (in Hispaniam «a Hispania»); con ablativo, <b>situación</b> (in Hispania «en Hispania»). Con <i>cum</i> el pronombre personal se pega detrás: <i>mecum</i> «conmigo», <i>tecum</i> «contigo».</p>
<div class="box trap"><b>Cuidado</b> Con nombres de ciudades no se usa preposición: Romam «a Roma», Roma «desde Roma», Romae «en Roma» (locativo). Lo mismo con domus: domum «a casa», domi «en casa».</div>'''),
        ('Complementos de lugar', r'''<p>Los romanos distinguían cuatro preguntas de lugar: <b>¿dónde?</b> (in + ablativo: in urbe; locativo con ciudades: Carthagine «en Cartago»), <b>¿adónde?</b> (in/ad + acusativo: ad urbem; acusativo solo con ciudades: Carthaginem), <b>¿de dónde?</b> (a/ab, e/ex, de + ablativo; ablativo solo con ciudades: Carthagine) y <b>¿por dónde?</b> (per + acusativo: per vias). Los de tiempo usan el ablativo para «cuándo» (eo die «ese día») y el acusativo para «durante cuánto tiempo» (tres dies «durante tres días»).</p>'''),
    ],
    reel='lat1-t6-cuarta', sim=('preposiciones', 'Preposiciones y lugar', 'Elige la traducción correcta de cada complemento con preposición y descubre qué caso rige y qué pregunta de lugar contesta.'),
    ejemplos=[
        dict(t='Lugar', enun=r'''<p>Traduce: <i>Exercitus ex Italia in Hispaniam per mare venit.</i></p>''',
             sol=r'''<p><i>exercitus</i>: N sg (4.ª), sujeto. <i>ex Italia</i>: ablativo, «desde Italia» (de dónde). <i>in Hispaniam</i>: acusativo, «a Hispania» (adónde). <i>per mare</i>: acusativo, «por mar» (por dónde). → «<b>El ejército vino desde Italia a Hispania por mar</b>».</p>'''),
        dict(t='Quinta declinación', enun=r'''<p>Traduce: <i>Multos dies senatus de re publica deliberabat.</i></p>''',
             sol=r'''<p><i>multos dies</i>: Ac pl, duración «durante muchos días». <i>senatus</i>: N sg 4.ª. <i>de re publica</i>: ablativo con de, «sobre el Estado». → «<b>Durante muchos días el senado deliberaba sobre el Estado</b>».</p>'''),
        dict(t='In con dos casos', enun=r'''<p>Explica la diferencia: <i>In portum navigant</i> / <i>In portu navigant</i>.</p>''',
             sol=r'''<p>In + Ac <i>portum</i>: «navegan <b>hacia</b> el puerto» (movimiento). In + Ab <i>portu</i> (4.ª): «navegan <b>en</b> el puerto» (situación).</p>'''),
    ],
    test=[
        dict(q='El genitivo singular de la quinta declinación termina en…', o=[
            ('-ei', True, 'rei, diei.'),
            ('-us', False, 'Es de la cuarta.'),
            ('-is', False, 'Es de la tercera.'),
            ('-ae', False, 'Es de la primera.')]),
        dict(q='«In urbem» significa…', o=[
            ('«a la ciudad» (movimiento)', True, 'In + acusativo.'),
            ('«en la ciudad»', False, 'Sería in urbe.'),
            ('«desde la ciudad»', False, 'Sería ex urbe.'),
            ('«por la ciudad»', False, 'Sería per urbem.')]),
        dict(q='¿Qué preposición rige ablativo?', o=[
            ('cum', True, 'cum amicis.'),
            ('ad', False, 'Acusativo.'),
            ('per', False, 'Acusativo.'),
            ('post', False, 'Acusativo.')]),
        dict(q='«Romae» en «Romae habitat» es…', o=[
            ('Locativo: «en Roma»', True, 'Con nombres de ciudad.'),
            ('Genitivo: «de Roma»', False, 'Aquí indica lugar.'),
            ('Nominativo plural', False, 'No.'),
            ('Dativo', False, 'No.')]),
    ],
    trucos=['Memoriza los genitivos: -ae, -i, -is, -us, -ei.', 'In + acusativo = movimiento; in + ablativo = quietud.', 'Con ciudades, sin preposición: el caso solo ya indica el lugar.'],
    errores=['Traducir in + acusativo como «en».', 'Confundir el -us de la 4.ª con el de la 2.ª (exercitus no es como dominus).', 'Poner preposición con nombres de ciudad.'],
    videos=[('kTKRnpxFBBQ', 'Cuarta declinación', 'LatínOnline.es - Samuel González Ruiz'), ('3Qt-ZPttNoY', 'Quinta declinación', 'LatinOnline.es - Samuel González Ruiz')],
    mas=r'''<p>Escribe en latín el viaje de un legionario desde Roma hasta Carthago Nova: <i>Roma … Carthaginem Novam … per mare …</i>. Usa los cuatro complementos de lugar.</p>''',
)
