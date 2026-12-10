from svgs import *
from ._fig import rejilla, tabla


def figs():
    rows = [('+ acusativo', 'ad, per, post, ante, contra', AC), ('+ ablativo', 'a/ab, cum, de, e/ex, sine', C2),
            ('in + Ac.', 'movimiento: in urbem (a la ciudad)', C4), ('in + Ab.', 'situación: in urbe (en la ciudad)', C5)]
    f1 = tabla(rows, x2=110, size=12.5, label='Preposiciones y su caso')
    f2 = rejilla(['4.ª: portus, -us', '5.ª: res, rei'], [('N', ['port-us / -us', 'r-es / -es']), ('Ac', ['port-um / -us', 'r-em / -es']), ('G', ['port-us / -uum', 'r-ei / -erum']),
                                                       ('D', ['port-ui / -ibus', 'r-ei / -ebus']), ('Ab', ['port-u / -ibus', 'r-e / -ebus'])],
                 w0=44, cw=160, rh=26, size=12.5, label='Cuarta y quinta declinación (sg / pl)')
    return [('Preposiciones', f1, 'Cada preposición rige acusativo, ablativo o ambos.'),
            ('Cuarta y quinta', f2, 'Son las menos numerosas: genitivo en -us y en -ei.')]


T = dict(
    n=6, id='preposiciones', titulo='Preposiciones, cuarta y quinta declinación', bloque='El texto latino', saberes=['A2', 'A5'],
    objetivo='Usar las preposiciones más frecuentes con el caso adecuado, distinguir in + acusativo e in + ablativo y reconocer la cuarta y la quinta declinación.',
    flash=[
        'Preposiciones de acusativo: ad, per, post, ante, contra…',
        'Preposiciones de ablativo: a/ab, cum, de, e/ex, sine, pro.',
        'In + acusativo: movimiento («a, hacia»); in + ablativo: situación («en»).',
        'Cuarta: genitivo -us (portus, portus); quinta: -ei (res, rei; dies, diei).',
        'Nombres de ciudad: sin preposición (Romam = a Roma).',
    ],
    cero=[
        'Las preposiciones se unen a un sustantivo en un caso concreto.',
        'Forman complementos circunstanciales: lugar, compañía, tiempo…',
        'Quedan dos declinaciones pequeñas para completar el cuadro.',
    ],
    fondo=[
        ('Preposiciones', r'''<p>Las preposiciones latinas rigen un caso: <b>acusativo</b> (<i>ad portum</i>, «hacia el puerto»; <i>per vias</i>, «por los caminos») o <b>ablativo</b> (<i>cum amicis</i>, «con los amigos»; <i>ex urbe</i>, «desde la ciudad»; <i>sine aqua</i>, «sin agua»). <b>In</b> rige los dos: <i>in portum</i> (movimiento, «al puerto») e <i>in portu</i> (situación, «en el puerto»).</p>'''),
        ('Cuarta y quinta declinación', r'''<p>La <b>cuarta</b> tiene el genitivo en <b>-us</b>: <i>portus, -us</i> (puerto), <i>exercitus, -us</i> (ejército), <i>manus, -us</i> (mano, femenino). La <b>quinta</b>, en <b>-ei</b>: <i>res, rei</i> (cosa), <i>dies, diei</i> (día). De <i>res publica</i> viene «república»: «la cosa pública».</p>'''),
        ('Complementos de lugar', r'''<p>Para indicar lugar se usan preposiciones: <i>in Hispania</i> (en Hispania), <i>ad Hispaniam</i> (hacia Hispania), <i>ex Hispania</i> (desde Hispania). Con nombres de ciudad no se pone preposición: <i>Carthaginem</i> (a Cartagena), <i>Carthagine</i> (desde Cartagena). Para decir «en» una ciudad se usa el locativo: <i>Romae</i> (en Roma).</p>
<div class="box trap"><b>Cuidado</b> Portus puede ser nominativo singular, genitivo singular o nominativo/acusativo plural: decide por el contexto.</div>'''),
    ],
    reel='la4-t6-preposiciones', sim=('preposiciones', 'Preposición y caso', 'Elige la preposición adecuada y el caso que rige para completar complementos circunstanciales.'),
    ejemplos=[
        dict(t='In', enun='Traduce: Nautae in portum navigant. Naves in portu sunt.',
             sol='<p>«Los marineros navegan hacia el puerto.» (movimiento: acusativo) «Las naves están en el puerto.» (situación: ablativo)</p><p class="sol-ok">Ac. movimiento, Ab. situación.</p>'),
        dict(t='Compañía', enun='Traduce: Puer cum amicis ex oppido venit.',
             sol='<p>«El niño viene con sus amigos desde la ciudad.»</p><p class="sol-ok">cum + Ab., ex + Ab.</p>'),
        dict(t='Quinta', enun='¿Qué significa «res publica» y de qué declinaciones son las palabras?',
             sol='<p>«La cosa pública», el Estado. <i>res</i>: quinta; <i>publica</i>: adjetivo de la primera/segunda.</p><p class="sol-ok">De ahí «república».</p>'),
    ],
    test=[
        dict(q='«Cum» rige…', o=[
            ('ablativo', True, 'Cum amicis.'),
            ('acusativo', False, 'No.'),
            ('genitivo', False, 'No.'),
            ('dativo', False, 'No.')]),
        dict(q='«In urbem» expresa…', o=[
            ('movimiento hacia la ciudad', True, 'In + acusativo.'),
            ('situación en la ciudad', False, 'Sería in urbe.'),
            ('origen desde la ciudad', False, 'Sería ex urbe.'),
            ('compañía', False, 'No.')]),
        dict(q='La quinta declinación tiene el genitivo en…', o=[
            ('-ei', True, 'Res, rei.'),
            ('-us', False, 'Cuarta.'),
            ('-is', False, 'Tercera.'),
            ('-ae', False, 'Primera.')]),
        dict(q='«Sine» significa…', o=[
            ('sin', True, 'Sine aqua.'),
            ('con', False, 'Cum.'),
            ('desde', False, 'Ex, ab.'),
            ('hacia', False, 'Ad.')]),
    ],
    trucos=['In + Ac. = movimiento; in + Ab. = quietud.', 'Cum, sine, ex, de, ab: ablativo.', 'Ciudad sin preposición.'],
    errores=['Traducir siempre «in» por «en».', 'Confundir la cuarta (-us) con la segunda.', 'Poner preposición con nombres de ciudad.'],
    videos=[('kTKRnpxFBBQ', 'Cuarta declinación', 'LatínOnline.es - Samuel González Ruiz'), ('3Qt-ZPttNoY', 'Quinta declinación', 'LatinOnline.es - Samuel González Ruiz')],
    mas=r'''<p>Describe en latín un viaje de Roma a Carthago Nova usando ad, ex, in y per.</p>''',
)
