from svgs import *
from ._fig import rejilla, tabla


def figs():
    f1 = rejilla(['consul (m.)', 'corpus (n.)'], [('N', ['consul / -es', 'corpus / corpor-a']), ('V', ['consul / -es', 'corpus / corpor-a']), ('Ac', ['consul-em / -es', 'corpus / corpor-a']),
                                                  ('G', ['consul-is / -um', 'corpor-is / -um']), ('D', ['consul-i / -ibus', 'corpor-i / -ibus']), ('Ab', ['consul-e / -ibus', 'corpor-e / -ibus'])],
                 w0=44, cw=160, rh=26, size=12.5, label='Tercera declinación (singular / plural)')
    rows = [('rex, regis', 'tema reg- → rey', AC), ('miles, militis', 'tema milit- → soldado', C2), ('urbs, urbis', 'tema urb- → ciudad', C4),
            ('nomen, nominis', 'tema nomin- (n.) → nombre', C5), ('mare, maris', 'tema mar- (n.) → mar', C6)]
    f2 = tabla(rows, x2=150, size=12.5, label='El tema sale del genitivo')
    return [('Tercera declinación', f1, 'Genitivo singular en -is; el nominativo puede ser muy distinto.'),
            ('Buscar el tema', f2, 'Quita -is al genitivo y añade las desinencias.')]


T = dict(
    n=5, id='tercera', titulo='La tercera declinación', bloque='El texto latino', saberes=['A2'],
    objetivo='Reconocer palabras de la tercera declinación por su enunciado, extraer el tema del genitivo y declinar sustantivos masculinos, femeninos y neutros.',
    flash=[
        'Tercera declinación: genitivo singular en -is.',
        'Nominativo muy variable: rex, miles, urbs, nomen.',
        'Tema = genitivo sin -is: reg-is → reg-.',
        'Neutros: N = V = Ac; plural en -a (nomina, corpora).',
        'Es la declinación más numerosa: muchas palabras castellanas vienen de ella.',
    ],
    cero=[
        'Aquí el nominativo «engaña»: rex significa rey, y su tema es reg-.',
        'El enunciado completo (rex, regis) es imprescindible.',
        'Casi todas las palabras en -ción vienen de esta declinación.',
    ],
    fondo=[
        ('El enunciado manda', r'''<p>En la tercera declinación el nominativo singular puede ser muy distinto del resto de casos: <i>rex, regis</i> (rey); <i>miles, militis</i> (soldado); <i>iter, itineris</i> (camino). Por eso hay que memorizar el <b>enunciado</b> y sacar el <b>tema</b> del genitivo: <i>regis</i> → <i>reg-</i> → <i>regem, regi, rege</i>.</p>'''),
        ('Desinencias', r'''<p>Masculinos y femeninos: N -/ -es, Ac -em / -es, G -is / -um, D -i / -ibus, Ab -e / -ibus. Neutros: N, V y Ac iguales (<i>nomen</i>) y en plural <b>-a</b> (<i>nomina</i>). Algunas palabras («temas en -i») hacen el genitivo plural en -ium: <i>urbium</i>, <i>maria</i>.</p>'''),
        ('Herencia en castellano', r'''<p>El castellano suele partir del acusativo: <i>regem</i> → rey, <i>legionem</i> → legión, <i>nationem</i> → nación. Por eso muchas palabras castellanas se parecen más al tema que al nominativo: «militar» (de <i>milit-</i>), «nominal» (de <i>nomin-</i>), «corporal» (de <i>corpor-</i>).</p>
<div class="box trap"><b>Cuidado</b> Una palabra en -us puede ser de la tercera: corpus, corporis (n.). Mira siempre el genitivo.</div>'''),
    ],
    reel='la4-t5-tercera', sim=('enunciado', '¿De qué declinación es?', 'Te muestro el enunciado de un sustantivo: identifica la declinación, el tema y el género.'),
    ejemplos=[
        dict(t='Tema', enun='Saca el tema de miles, militis y escribe el acusativo singular.',
             sol='<p>Tema <i>milit-</i>; acusativo <i>militem</i>.</p><p class="sol-ok">militem.</p>'),
        dict(t='Neutro', enun='Escribe el nominativo plural de nomen, nominis (n.).',
             sol='<p><i>nomina</i> (regla del neutro).</p><p class="sol-ok">nomina.</p>'),
        dict(t='Traducir', enun='Traduce: Rex milites in urbe videt.',
             sol='<p><i>videt</i>: ve. Sujeto <i>rex</i>; CD <i>milites</i> (acusativo plural); <i>in urbe</i> (ablativo): en la ciudad. «El rey ve a los soldados en la ciudad.»</p><p class="sol-ok">El rey ve a los soldados en la ciudad.</p>'),
    ],
    test=[
        dict(q='La tercera declinación tiene el genitivo singular en…', o=[
            ('-is', True, 'Rex, regis.'),
            ('-i', False, 'Segunda.'),
            ('-ae', False, 'Primera.'),
            ('-us', False, 'Cuarta.')]),
        dict(q='El tema de urbs, urbis es…', o=[
            ('urb-', True, 'Genitivo sin -is.'),
            ('urbs-', False, 'No.'),
            ('ur-', False, 'No.'),
            ('urbi-', False, 'No.')]),
        dict(q='«Corpus, corporis» es…', o=[
            ('neutro de la tercera', True, 'Plural corpora.'),
            ('masculino de la segunda', False, 'El genitivo es -is.'),
            ('femenino de la cuarta', False, 'No.'),
            ('de la primera', False, 'No.')]),
        dict(q='«Nación» viene del acusativo latino…', o=[
            ('nationem', True, 'El castellano parte del acusativo.'),
            ('natio', False, 'Es el nominativo.'),
            ('nationis', False, 'Genitivo.'),
            ('nationibus', False, 'Dativo o ablativo plural.')]),
    ],
    trucos=['Memoriza siempre nominativo + genitivo.', 'Tema = genitivo − is.', '-us con genitivo -oris: neutro de la tercera.'],
    errores=['Declinar a partir del nominativo (rexem).', 'Pensar que todo -us es de la segunda.', 'Hacer el plural neutro en -es.'],
    videos=[('pFl6OtpGRhQ', 'Repaso general de las declinaciones', 'LatínOnline.es')],
    mas=r'''<p>Haz una lista de diez palabras castellanas en -ción y busca su acusativo latino en -tionem.</p>''',
)
