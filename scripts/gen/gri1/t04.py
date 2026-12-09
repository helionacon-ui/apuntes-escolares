from svgs import *
from ._fig import rejilla, tabla


def figs():
    cab = ['Masc.', 'Fem.', 'Neutro']
    filas = [('N sg', ['ἀγαθός', 'ἀγαθή', 'ἀγαθόν']), ('Ac sg', ['ἀγαθόν', 'ἀγαθήν', 'ἀγαθόν']), ('G sg', ['ἀγαθοῦ', 'ἀγαθῆς', 'ἀγαθοῦ']), ('D sg', ['ἀγαθῷ', 'ἀγαθῇ', 'ἀγαθῷ']),
             ('N pl', ['ἀγαθοί', 'ἀγαθαί', 'ἀγαθά']), ('Ac pl', ['ἀγαθούς', 'ἀγαθάς', 'ἀγαθά']), ('G pl', ['ἀγαθῶν', 'ἀγαθῶν', 'ἀγαθῶν']), ('D pl', ['ἀγαθοῖς', 'ἀγαθαῖς', 'ἀγαθοῖς'])]
    f1 = rejilla(cab, filas, w0=56, cw=110, size=12.5, label='Adjetivo ἀγαθός, -ή, -όν')
    rows = [('ὁ ἀγαθὸς ἀνήρ', 'atributiva: «el hombre bueno»', AC), ('ὁ ἀνὴρ ὁ ἀγαθός', 'atributiva (repite el artículo): «el hombre bueno»', C2),
            ('ἀγαθὸς ὁ ἀνήρ', 'predicativa: «el hombre es bueno»', C4), ('ὁ ἀνὴρ ἀγαθός', 'predicativa: «el hombre es bueno»', C5),
            ('τὰ τῆς πόλεως', 'artículo + genitivo: «los asuntos de la ciudad»', C3), ('οἱ ἐν τῇ πόλει', 'artículo + preposición: «los de la ciudad»', C6)]
    f2 = tabla(rows, x2=150, size=12, label='Posición del adjetivo')
    return [('Adjetivos de tres terminaciones', f1, 'El masculino y el neutro se declinan como λόγος y δῶρον; el femenino, como la 1.ª declinación.'),
            ('Posición del adjetivo', f2, 'Si el adjetivo está entre el artículo y el nombre, es atributivo; si queda fuera, es predicativo y sobreentiende «es».')]


T = dict(
    n=4, id='adjetivos', titulo='Adjetivos, concordancia y usos del artículo', bloque='Morfología', saberes=['A2', 'A5'],
    objetivo='Declinar los adjetivos de la primera clase, hacerlos concordar con los sustantivos, distinguir la posición atributiva de la predicativa y aprovechar el artículo para sustantivar cualquier palabra o grupo.',
    flash=[
        'Adjetivos de tres terminaciones: ἀγαθός, -ή, -όν; δίκαιος, -α, -ον.',
        'Adjetivos de dos terminaciones: ἄδικος, -ον (masculino y femenino iguales).',
        'Concordancia: mismo género, número y caso que el nombre.',
        'Atributivo: artículo + adjetivo + nombre. Predicativo: fuera del bloque, sobreentiende «es».',
        'El artículo sustantiva: οἱ ἀγαθοί «los buenos»; τὰ ἐν τῇ πόλει «lo que hay en la ciudad».',
    ],
    cero=[
        'Los adjetivos griegos se declinan como los sustantivos.',
        'Tienen que ir de acuerdo con su nombre en género, número y caso.',
        'La posición respecto al artículo cambia el sentido de la frase.',
    ],
    fondo=[
        ('Adjetivos de la primera clase', r'''<p>Los adjetivos más frecuentes siguen la 2.ª declinación en masculino y neutro y la 1.ª en femenino: <b>ἀγαθός, ἀγαθή, ἀγαθόν</b> «bueno»; <b>καλός, -ή, -όν</b> «bello»; <b>δίκαιος, -α, -ον</b> «justo» (femenino con α pura tras ι). Algunos, sobre todo compuestos, tienen <b>dos terminaciones</b>: <b>ἄδικος, -ον</b> «injusto» usa -ος para masculino y femenino. Muchos adjetivos dan derivados: καλός > caligrafía, μέγας > megáfono, μικρός > microscopio.</p>'''),
        ('Concordancia', r'''<p>El adjetivo concuerda con el nombre en <b>género, número y caso</b>, aunque las terminaciones no coincidan: <i>ὁ ἀγαθὸς πολίτης</i> («el buen ciudadano»: πολίτης es masculino de la 1.ª, ἀγαθός sigue en -ος). Igual ocurre con <i>ἡ καλὴ ὁδός</i>: ὁδός es femenino de la 2.ª y el adjetivo va en femenino. Para unir adjetivo y nombre, compara el artículo, no las terminaciones.</p>'''),
        ('Posición atributiva y predicativa', r'''<p>El artículo crea un <b>bloque</b>. Si el adjetivo está <b>dentro</b> (entre artículo y nombre, o detrás de un segundo artículo), es <b>atributivo</b>: <i>ὁ σοφὸς ἀνήρ</i> o <i>ὁ ἀνὴρ ὁ σοφός</i> = «el hombre sabio». Si está <b>fuera</b>, es <b>predicativo</b> y equivale a una oración con «es»: <i>σοφὸς ὁ ἀνήρ</i> = «el hombre es sabio». Por eso en griego se omite muchas veces el verbo ἐστί.</p>
<div class="box trap"><b>Cuidado</b> ὁ ἀνὴρ σοφός no significa «el hombre sabio», sino «el hombre es sabio». La diferencia está en un solo artículo.</div>'''),
        ('El artículo sustantivador', r'''<p>Con el artículo, cualquier palabra puede funcionar como un sustantivo: un adjetivo (<i>οἱ σοφοί</i> «los sabios»), un adverbio (<i>οἱ νῦν</i> «los de ahora»), un grupo con preposición (<i>οἱ ἐν Ἀθήναις</i> «los que están en Atenas»), un genitivo (<i>τὰ τῆς πόλεως</i> «los asuntos de la ciudad») o un infinitivo (<i>τὸ φιλοσοφεῖν</i> «el filosofar»). En neutro plural suele traducirse por «las cosas», «los asuntos» o «lo»: <i>τὰ καλά</i> «lo bello».</p>'''),
    ],
    reel='gri1-t4-adjetivos', sim=('concordancia', 'Atributivo o predicativo', 'Lee el grupo y decide: ¿el adjetivo es atributivo, predicativo o está sustantivado? Fíjate en dónde está el artículo.'),
    ejemplos=[
        dict(t='Concordancia', enun=r'''<p>Escribe en dativo plural «los buenos ciudadanos» (ὁ πολίτης, -ου).</p>''',
             sol=r'''<p><b>τοῖς ἀγαθοῖς πολίταις</b>. El artículo y el adjetivo van en masculino de la 2.ª (-οις); el nombre, de la 1.ª (-αις). Concuerdan en género, número y caso, no en terminación.</p>'''),
        dict(t='Posición', enun=r'''<p>Traduce: a) <i>ἡ καλὴ θάλαττα</i>; b) <i>καλὴ ἡ θάλαττα</i>.</p>''',
             sol=r'''<p>a) «<b>el mar bello</b>» (atributivo, dentro del bloque). b) «<b>el mar es bello</b>» (predicativo, fuera del bloque; se sobreentiende ἐστί).</p>'''),
        dict(t='Sustantivación', enun=r'''<p>Traduce: <i>οἱ ἐν τῇ ἀγορᾷ λέγουσι τὰ τῆς πόλεως.</i> (λέγουσι «hablan de, dicen»)</p>''',
             sol=r'''<p><b>οἱ ἐν τῇ ἀγορᾷ</b> = «los que están en el ágora» (sujeto); <b>τὰ τῆς πόλεως</b> = «los asuntos de la ciudad» (CD). → «<b>Los que están en el ágora hablan de los asuntos de la ciudad</b>».</p>'''),
    ],
    test=[
        dict(q='ὁ ἀνὴρ ὁ σοφός significa…', o=[
            ('El hombre sabio', True, 'Atributivo con artículo repetido.'),
            ('El hombre es sabio', False, 'Para eso, el adjetivo iría sin artículo.'),
            ('Los hombres sabios', False, 'Es singular.'),
            ('El sabio del hombre', False, 'No.')]),
        dict(q='ἄδικος, -ον es un adjetivo de…', o=[
            ('Dos terminaciones', True, 'Masculino y femenino iguales.'),
            ('Tres terminaciones', False, 'No.'),
            ('Una terminación', False, 'No.'),
            ('La 3.ª declinación', False, 'No.')]),
        dict(q='En τοῖς ἀγαθοῖς πολίταις, el caso es…', o=[
            ('Dativo plural', True, '-οις, -αις.'),
            ('Genitivo plural', False, 'Sería -ῶν.'),
            ('Acusativo plural', False, 'Sería -ους, -ας.'),
            ('Nominativo', False, 'No.')]),
        dict(q='τὰ καλά se traduce mejor por…', o=[
            ('Lo bello / las cosas bellas', True, 'Neutro plural sustantivado.'),
            ('Los bellos', False, 'Sería οἱ καλοί.'),
            ('La bella', False, 'No.'),
            ('Bellamente', False, 'Eso es adverbio.')]),
    ],
    trucos=['Rodea con un círculo cada artículo y une con una flecha todo lo que concuerda con él.', 'Si ves un artículo sin nombre detrás, busca qué palabra o grupo sustantiva.', 'Adjetivo fuera del bloque = añade «es».'],
    errores=['Exigir que adjetivo y nombre tengan la misma terminación.', 'Traducir como atributivo un adjetivo predicativo.', 'Olvidar traducir el artículo sustantivador.'],
    videos=[],
    mas=r'''<p>Inventa cinco grupos con artículo, adjetivo y nombre, y escribe cada uno en posición atributiva y predicativa. Pide a un compañero que los traduzca.</p>''',
)
