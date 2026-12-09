from svgs import *
from ._fig import rejilla


def figs():
    cab = ['Masc. sg', 'Fem. sg', 'Neut. sg', 'Masc. pl', 'Fem. pl', 'Neut. pl']
    filas = [('N', ['ὁ', 'ἡ', 'τό', 'οἱ', 'αἱ', 'τά']), ('Ac', ['τόν', 'τήν', 'τό', 'τούς', 'τάς', 'τά']),
             ('G', ['τοῦ', 'τῆς', 'τοῦ', 'τῶν', 'τῶν', 'τῶν']), ('D', ['τῷ', 'τῇ', 'τῷ', 'τοῖς', 'ταῖς', 'τοῖς'])]
    f1 = rejilla(cab, filas, w0=40, cw=66, size=13, label='El artículo')
    cab2 = ['χώρα (1.ª)', 'γνώμη (1.ª)', 'πολίτης (1.ª m.)', 'λόγος (2.ª)', 'δῶρον (2.ª n.)']
    filas2 = [('N sg', ['χώρα', 'γνώμη', 'πολίτης', 'λόγος', 'δῶρον']), ('Ac sg', ['χώραν', 'γνώμην', 'πολίτην', 'λόγον', 'δῶρον']),
              ('G sg', ['χώρας', 'γνώμης', 'πολίτου', 'λόγου', 'δώρου']), ('D sg', ['χώρᾳ', 'γνώμῃ', 'πολίτῃ', 'λόγῳ', 'δώρῳ']),
              ('N pl', ['χῶραι', 'γνῶμαι', 'πολῖται', 'λόγοι', 'δῶρα']), ('Ac pl', ['χώρας', 'γνώμας', 'πολίτας', 'λόγους', 'δῶρα']),
              ('G pl', ['χωρῶν', 'γνωμῶν', 'πολιτῶν', 'λόγων', 'δώρων']), ('D pl', ['χώραις', 'γνώμαις', 'πολίταις', 'λόγοις', 'δώροις'])]
    f2 = rejilla(cab2, filas2, w0=52, cw=92, size=12, label='Primera y segunda declinación')
    return [('El artículo', f1, 'El artículo tiene las mismas terminaciones que la 1.ª (femenino) y la 2.ª declinación (masculino y neutro).'),
            ('Temas en -α y en -ο', f2, 'El genitivo plural de la 1.ª siempre es -ῶν, con circunflejo. Los neutros repiten N = Ac y hacen el plural en -α.')]


T = dict(
    n=2, id='nombre', titulo='El artículo y las declinaciones temáticas', bloque='Morfología', saberes=['A2'],
    objetivo='Declinar el artículo y los sustantivos de la primera (temas en -α/-η) y segunda declinación (temas en -ο), reconocer sus casos y usar el enunciado del diccionario.',
    flash=[
        'Cinco casos: nominativo, vocativo, acusativo, genitivo, dativo (sin ablativo: sus valores los asumen el genitivo y el dativo).',
        'Artículo: ὁ, ἡ, τό; τοῦ, τῆς, τοῦ; τῷ, τῇ, τῷ…',
        '1.ª declinación: femeninos en -α / -η (χώρα, γνώμη) y masculinos en -ας / -ης (νεανίας, πολίτης, gen. -ου).',
        '2.ª declinación: masculinos en -ος (λόγος) y neutros en -ον (δῶρον); algunos femeninos (ἡ ὁδός).',
        'Neutro plural + verbo en singular: τὰ ζῷα τρέχει, «los animales corren».',
    ],
    cero=[
        'El griego, como el latín, cambia la terminación según la función: λόγος (sujeto), λόγον (CD), λόγου (de la palabra).',
        'La ventaja del griego: el artículo va delante y te dice el caso.',
        'Aprende primero el artículo: con él ya sabes las terminaciones de dos declinaciones.',
    ],
    fondo=[
        ('Los casos y sus funciones básicas', r'''<p>El griego tiene cinco casos: <b>nominativo</b> (sujeto y atributo), <b>vocativo</b> (llamada: ὦ φίλε), <b>acusativo</b> (CD y dirección), <b>genitivo</b> (complemento del nombre, y también origen o separación, como el ablativo latino) y <b>dativo</b> (CI, y también instrumento, lugar y tiempo). El <b>artículo</b> (ὁ, ἡ, τό) concuerda con el nombre en género, número y caso; puede sustantivar adjetivos, participios o adverbios: οἱ σοφοί, «los sabios»; οἱ νῦν, «los de ahora».</p>'''),
        ('Primera declinación', r'''<p>Temas en <b>-α</b>. Femeninos: con α pura tras ε, ι, ρ (χώρα, -ας; ἡμέρα), con η (γνώμη, -ης; τέχνη) y con α impura, que cambia a η en genitivo y dativo singular (θάλαττα, -ης). Masculinos en <b>-ας</b> y <b>-ης</b>, con genitivo singular en <b>-ου</b> como la 2.ª: νεανίας, -ου, «joven»; πολίτης, -ου, «ciudadano» (vocativo πολῖτα). Plural igual para todos: -αι, -ας, -ῶν, -αις.</p>'''),
        ('Segunda declinación', r'''<p>Temas en <b>-ο</b>. Masculinos (y algunos femeninos) en <b>-ος</b>: λόγος, -ου, ὁ, «palabra, razón»; ἡ ὁδός, «camino»; ἡ νῆσος, «isla». Vocativo singular en -ε: ὦ ἄνθρωπε. Neutros en <b>-ον</b>: δῶρον, -ου, τό, «regalo», con nominativo, vocativo y acusativo iguales y plural en <b>-α</b>. Regla ática: un sujeto <b>neutro plural</b> lleva el verbo en <b>singular</b>: τὰ δῶρα καλά ἐστιν.</p>'''),
        ('Cómo leer el enunciado', r'''<p>El diccionario da nominativo, terminación del genitivo y artículo: <b>γνώμη, -ης, ἡ</b> = 1.ª declinación, femenino; <b>στρατιώτης, -ου, ὁ</b> = 1.ª, masculino; <b>ἵππος, -ου, ὁ</b> = 2.ª, masculino; <b>ἔργον, -ου, τό</b> = 2.ª, neutro. Como masculinos de la 1.ª y de la 2.ª comparten el genitivo -ου, mira el nominativo y el artículo.</p>
<div class="box trap"><b>Cuidado</b> -ας puede ser genitivo singular (χώρας) o acusativo plural (τὰς χώρας). El artículo lo resuelve: τῆς χώρας / τὰς χώρας.</div>'''),
    ],
    reel='g-t2-nombre', sim=('declina', 'Declinador', 'Elige un sustantivo y observa sus formas con el artículo. Oculta el singular o el plural para practicar.'),
    ejemplos=[
        dict(t='Analizar', enun=r'''<p>Analiza: τῆς θαλάττης, τοῖς πολίταις, τὰ δῶρα.</p>''',
             sol=r'''<p><b>τῆς θαλάττης</b>: genitivo singular femenino de θάλαττα, -ης (1.ª, α impura). <b>τοῖς πολίταις</b>: dativo plural masculino de πολίτης, -ου (1.ª masculina). <b>τὰ δῶρα</b>: nominativo o acusativo plural neutro de δῶρον, -ου (2.ª).</p>'''),
        dict(t='Traducir', enun=r'''<p>Traduce: οἱ πολῖται τῷ στρατηγῷ τὰ δῶρα φέρουσιν.</p>''',
             sol=r'''<p>Verbo φέρουσιν, 3.ª plural del presente de φέρω, «llevar». Sujeto οἱ πολῖται; CI τῷ στρατηγῷ (dativo); CD τὰ δῶρα. «Los ciudadanos llevan los regalos al general».</p>'''),
        dict(t='Neutro plural', enun=r'''<p>Traduce: τὰ ζῷα ἐν τῇ χώρᾳ ἐστίν.</p>''',
             sol=r'''<p>Sujeto neutro plural τὰ ζῷα con verbo en singular ἐστίν. ἐν τῇ χώρᾳ: ἐν + dativo, lugar en donde. «Los animales están en el campo (en la región)».</p>'''),
    ],
    test=[
        dict(q='τῷ es…', o=[
            ('Dativo singular masculino o neutro del artículo', True, 'Con iota suscrita.'),
            ('Genitivo plural', False, 'Es τῶν.'),
            ('Nominativo', False, 'No.'),
            ('Acusativo', False, 'No.')]),
        dict(q='πολίτης, -ου es…', o=[
            ('Masculino de la 1.ª declinación', True, 'Tema en -α con nominativo -ης.'),
            ('Femenino de la 1.ª', False, 'Lleva ὁ.'),
            ('De la 2.ª', False, 'El nominativo es -ης.'),
            ('De la 3.ª', False, 'No.')]),
        dict(q='En griego, un neutro plural sujeto lleva el verbo en…', o=[
            ('Singular', True, 'Regla ática.'),
            ('Plural', False, 'No en ático.'),
            ('Dual', False, 'No.'),
            ('Infinitivo', False, 'No.')]),
        dict(q='¿Qué caso latino no tiene el griego?', o=[
            ('El ablativo', True, 'Sus valores pasan al genitivo y al dativo.'),
            ('El genitivo', False, 'Sí lo tiene.'),
            ('El vocativo', False, 'Sí.'),
            ('El dativo', False, 'Sí.')]),
    ],
    trucos=['Primero el artículo, después el nombre.', '-ου: genitivo singular de la 2.ª o de los masculinos de la 1.ª.', 'Iota suscrita bajo la última vocal = dativo singular.'],
    errores=['Tomar -ας siempre por acusativo plural.', 'Poner el verbo en plural con un neutro plural.', 'Olvidar que ἡ ὁδός es femenino.'],
    videos=[('hq7b6RNkfHo', 'Griego: primera declinación femenina', 'Paco Álvarez philologus')],
    mas=r'''<p>Repasa la flexión nominal con el diccionario en línea de <a href="https://www.perseus.tufts.edu/hopper/" rel="noopener" target="_blank">Perseus</a>, que analiza cualquier forma griega.</p>''',
)
