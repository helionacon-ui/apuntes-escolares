from svgs import *
from ._fig import rejilla


def figs():
    cab = ['Masc.', 'Fem.', 'Neutro']
    filas = [('N sg', ['ὁ', 'ἡ', 'τό']), ('Ac sg', ['τόν', 'τήν', 'τό']), ('G sg', ['τοῦ', 'τῆς', 'τοῦ']), ('D sg', ['τῷ', 'τῇ', 'τῷ']),
             ('N pl', ['οἱ', 'αἱ', 'τά']), ('Ac pl', ['τούς', 'τάς', 'τά']), ('G pl', ['τῶν', 'τῶν', 'τῶν']), ('D pl', ['τοῖς', 'ταῖς', 'τοῖς'])]
    f1 = rejilla(cab, filas, w0=56, cw=100, size=12.5, label='El artículo')
    cab2 = ['ἡ χώρα', 'ἡ γνώμη', 'ὁ λόγος', 'τὸ δῶρον']
    filas2 = [('N sg', ['χώρα', 'γνώμη', 'λόγος', 'δῶρον']), ('V sg', ['χώρα', 'γνώμη', 'λόγε', 'δῶρον']), ('Ac sg', ['χώραν', 'γνώμην', 'λόγον', 'δῶρον']),
              ('G sg', ['χώρας', 'γνώμης', 'λόγου', 'δώρου']), ('D sg', ['χώρᾳ', 'γνώμῃ', 'λόγῳ', 'δώρῳ']), ('N-V pl', ['χῶραι', 'γνῶμαι', 'λόγοι', 'δῶρα']),
              ('Ac pl', ['χώρας', 'γνώμας', 'λόγους', 'δῶρα']), ('G pl', ['χωρῶν', 'γνωμῶν', 'λόγων', 'δώρων']), ('D pl', ['χώραις', 'γνώμαις', 'λόγοις', 'δώροις'])]
    f2 = rejilla(cab2, filas2, w0=56, cw=88, size=12, label='Primera y segunda declinación')
    return [('El artículo', f1, 'El artículo es la mejor pista: dice el género, el número y el caso del nombre al que acompaña.'),
            ('Primera y segunda declinación', f2, 'La 1.ª declinación (tema en -α/-η) es sobre todo femenina; la 2.ª (tema en -ο), masculina y neutra.')]


T = dict(
    n=3, id='declinaciones', titulo='El artículo y las declinaciones primera y segunda', bloque='Morfología', saberes=['A2'],
    objetivo='Reconocer los cinco casos del griego y sus funciones, declinar el artículo y los sustantivos de la primera y la segunda declinación y usar el artículo para identificar el caso de cada palabra.',
    flash=[
        'Cinco casos: nominativo (sujeto), vocativo (llamada), acusativo (CD), genitivo (CN), dativo (CI, instrumento).',
        'El griego no tiene ablativo: sus funciones se reparten entre genitivo y dativo.',
        'Artículo: ὁ, ἡ, τό; plural οἱ, αἱ, τά.',
        '1.ª declinación: ἡ χώρα, -ας; ἡ γνώμη, -ης. 2.ª: ὁ λόγος, -ου; τὸ δῶρον, -ου.',
        'Neutros: N = V = Ac; plural en -α.',
    ],
    cero=[
        'Como en latín, la terminación indica la función de la palabra.',
        'El griego tiene artículo, como el castellano, y es una gran ayuda.',
        'Un diccionario da el nominativo, el genitivo y el artículo: ὁ λόγος, -ου.',
    ],
    fondo=[
        ('Casos y funciones', r'''<p>El griego tiene <b>cinco casos</b>. El <b>nominativo</b> es el del sujeto y el atributo; el <b>vocativo</b>, el de la llamada (ὦ φίλε, «¡oh, amigo!»); el <b>acusativo</b>, el del complemento directo y de la dirección con preposición; el <b>genitivo</b>, el del complemento del nombre y de la procedencia; el <b>dativo</b>, el del complemento indirecto, el instrumento y el lugar. Las funciones del ablativo latino las asumen el genitivo (separación, origen) y el dativo (instrumento, lugar).</p>'''),
        ('El artículo', r'''<p>El <b>artículo</b> ὁ, ἡ, τό se declina en los tres géneros. Sus formas te sirven de «tabla maestra»: τόν/τήν acaban en -ν como el acusativo singular; τοῦ/τῷ, en -ου/-ῳ como la 2.ª declinación; τῆς/τῇ, como la 1.ª. Fíjate en que el nominativo masculino y femenino (ὁ, ἡ, οἱ, αἱ) no lleva τ y sí espíritu áspero. El artículo no tiene vocativo: en su lugar se usa la interjección ὦ.</p>'''),
        ('Primera declinación', r'''<p>Son nombres con tema en <b>-α</b> o <b>-η</b>, casi todos <b>femeninos</b>. Hay tres modelos de singular: <b>χώρα, -ας</b> (α pura, tras ε, ι, ρ: se mantiene la α en todo el singular), <b>γνώμη, -ης</b> (η en todo el singular) y <b>θάλαττα, -ης</b> (α en N, V, Ac; η en G, D). El plural es igual para todos: -αι, -ας, -ῶν, -αις. También hay <b>masculinos</b> en -ης o -ας con genitivo en -ου: ὁ πολίτης, -ου («el ciudadano»), ὁ νεανίας, -ου («el joven»).</p>'''),
        ('Segunda declinación', r'''<p>Son nombres con tema en <b>-ο</b>: masculinos en <b>-ος</b> (ὁ λόγος, -ου «la palabra»), algunos femeninos en -ος (ἡ ὁδός, -οῦ «el camino», ἡ νῆσος «la isla») y neutros en <b>-ον</b> (τὸ δῶρον, -ου «el regalo»). El vocativo masculino singular acaba en -ε: ὦ ἄνθρωπε. Los neutros siguen la <b>regla del neutro</b>: nominativo, vocativo y acusativo iguales, y en plural en -α.</p>
<div class="box trap"><b>Cuidado</b> Una palabra en -ος no es siempre masculina: mira el artículo del diccionario (ἡ ὁδός es femenino). Y el artículo concuerda con el nombre, no con su terminación.</div>'''),
    ],
    reel='gri1-t3-declinaciones', sim=('declina', 'Declinador griego', 'Elige un sustantivo y mira su declinación completa con el artículo. Ocúltala para practicar de memoria.'),
    ejemplos=[
        dict(t='Analizar con el artículo', enun=r'''<p>Analiza: <b>τῆς χώρας, τοὺς λόγους, τὰ δῶρα</b>.</p>''',
             sol=r'''<p><b>τῆς χώρας</b>: genitivo singular femenino («del país»). <b>τοὺς λόγους</b>: acusativo plural masculino. <b>τὰ δῶρα</b>: nominativo o acusativo plural neutro. Fíjate en que χώρας solo podría ser también Ac pl, pero el artículo τῆς lo deshace.</p>'''),
        dict(t='Declinar', enun=r'''<p>Declina en singular <b>ὁ ἄνθρωπος, -ου</b>.</p>''',
             sol=r'''<p>N ὁ ἄνθρωπος · V ὦ ἄνθρωπε · Ac τὸν ἄνθρωπον · G τοῦ ἀνθρώπου · D τῷ ἀνθρώπῳ. El acento retrocede lo menos posible: si la última es larga (-ου, -ῳ), el acento pasa a la penúltima.</p>'''),
        dict(t='Traducir', enun=r'''<p>Traduce: <i>ὁ δοῦλος τῷ δεσπότῃ τὰ δῶρα φέρει.</i> (φέρει «lleva»)</p>''',
             sol=r'''<p>Verbo φέρει (3.ª sg). Sujeto ὁ δοῦλος (N sg). CD τὰ δῶρα (Ac pl n). CI τῷ δεσπότῃ (D sg). → «<b>El esclavo lleva los regalos al amo</b>».</p>'''),
    ],
    test=[
        dict(q='¿Cuántos casos tiene el griego?', o=[
            ('Cinco', True, 'N, V, Ac, G, D.'),
            ('Seis', False, 'Eso es el latín.'),
            ('Cuatro', False, 'No.'),
            ('Siete', False, 'No.')]),
        dict(q='τῷ es…', o=[
            ('Dativo singular masculino o neutro', True, 'Como λόγῳ, δώρῳ.'),
            ('Genitivo plural', False, 'Eso es τῶν.'),
            ('Nominativo', False, 'No.'),
            ('Acusativo', False, 'No.')]),
        dict(q='ἡ ὁδός es…', o=[
            ('Femenino de la 2.ª declinación', True, 'Lo dice el artículo ἡ.'),
            ('Masculino de la 2.ª', False, 'Mira el artículo.'),
            ('Neutro', False, 'No.'),
            ('De la 1.ª declinación', False, 'Genitivo -οῦ: 2.ª.')]),
        dict(q='El plural de τὸ δῶρον es…', o=[
            ('τὰ δῶρα', True, 'Neutro plural en -α.'),
            ('οἱ δῶροι', False, 'Eso sería masculino.'),
            ('αἱ δῶραι', False, 'No.'),
            ('τὰ δῶροι', False, 'No.')]),
        dict(q='En griego, las funciones del ablativo latino las hacen…', o=[
            ('El genitivo y el dativo', True, 'Separación, instrumento, lugar.'),
            ('El acusativo', False, 'No.'),
            ('El vocativo', False, 'No.'),
            ('El nominativo', False, 'No.')]),
    ],
    trucos=['Aprende el artículo antes que nada: es la plantilla de las dos declinaciones.', 'Si una forma es ambigua, mira su artículo.', 'Iota suscrita (ῳ, ῃ, ᾳ) en singular = dativo.'],
    errores=['Buscar un ablativo en griego.', 'Pensar que todo -ος es masculino.', 'Confundir χώρας (G sg o Ac pl) sin mirar el artículo.'],
    videos=[('hq7b6RNkfHo', 'Griego: primera declinación femenina', 'Paco Álvarez philologus')],
    mas=r'''<p>Haz tarjetas con veinte palabras de la 1.ª y la 2.ª declinación (con su artículo) y busca un derivado castellano de cada una: ψυχή > psicología, ἄνθρωπος > antropología…</p>''',
)
