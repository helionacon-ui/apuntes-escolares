from svgs import *
from ._fig import rejilla, tabla


def figs():
    cab = ['ὁ φύλαξ', 'ὁ ῥήτωρ', 'τὸ σῶμα', 'ἡ πόλις']
    filas = [('N sg', ['φύλαξ', 'ῥήτωρ', 'σῶμα', 'πόλις']), ('V sg', ['φύλαξ', 'ῥῆτορ', 'σῶμα', 'πόλι']), ('Ac sg', ['φύλακα', 'ῥήτορα', 'σῶμα', 'πόλιν']),
             ('G sg', ['φύλακος', 'ῥήτορος', 'σώματος', 'πόλεως']), ('D sg', ['φύλακι', 'ῥήτορι', 'σώματι', 'πόλει']), ('N-V pl', ['φύλακες', 'ῥήτορες', 'σώματα', 'πόλεις']),
             ('Ac pl', ['φύλακας', 'ῥήτορας', 'σώματα', 'πόλεις']), ('G pl', ['φυλάκων', 'ῥητόρων', 'σωμάτων', 'πόλεων']), ('D pl', ['φύλαξι(ν)', 'ῥήτορσι(ν)', 'σώμασι(ν)', 'πόλεσι(ν)'])]
    f1 = rejilla(cab, filas, w0=56, cw=88, size=12, label='Tercera declinación')
    rows = [('Paso 1', 'mira el genitivo del diccionario: φύλαξ, -ακος', AC), ('Paso 2', 'quita -ος: tema φυλακ-', C2), ('Paso 3', 'añade las desinencias: -α, -ος, -ι, -ες, -ας, -ων, -σι', C3),
            ('Gutural + σ', 'φυλακ-σι > φύλαξι', C4), ('Dental + σ', 'σωματ-σι > σώμασι (la τ cae)', C5), ('Neutros', 'N = V = Ac; plural en -α', C6)]
    f2 = tabla(rows, x2=120, size=12, label='Cómo declinar')
    return [('Modelos de la tercera', f1, 'El nominativo singular cambia mucho; el genitivo, en cambio, deja ver el tema.'),
            ('Paso a paso', f2, 'En la 3.ª declinación, el acusativo singular de los temas en consonante acaba en -α y no en -ν.')]


T = dict(
    n=7, id='tercera', titulo='La tercera declinación', bloque='Morfología', saberes=['A2'],
    objetivo='Obtener el tema de los sustantivos de la tercera declinación a partir del genitivo, declinar los temas en consonante, en -ι y en -σ más frecuentes y reconocer los cambios fonéticos que se producen ante la σ del dativo plural.',
    flash=[
        'Se reconoce por el genitivo singular en -ος (o -ως, -ους).',
        'Tema = genitivo sin -ος: φύλαξ, φύλακ-ος.',
        'Desinencias: -, -α/-ν, -ος, -ι | -ες, -ας, -ων, -σι(ν).',
        'Ante σ: gutural > ξ, labial > ψ, dental cae.',
        'Temas en -ι (πόλις, -εως) y en -σ (γένος, -ους) tienen formas contractas.',
    ],
    cero=[
        'Es la declinación más variada, pero sigue un patrón.',
        'El nominativo engaña: el genitivo dice la verdad.',
        'Muchas palabras famosas son de la 3.ª: πόλις, σῶμα, ἀνήρ, πατήρ.',
    ],
    fondo=[
        ('Temas en consonante', r'''<p>Son la mayoría. El tema acaba en <b>gutural</b> (φύλαξ, -ακος «guardián»), <b>labial</b> (ἡ φλέψ, φλεβός «vena»), <b>dental</b> (ἡ ἐλπίς, -ίδος «esperanza»; τὸ σῶμα, -ατος «cuerpo»), <b>líquida</b> (ὁ ῥήτωρ, -ορος «orador») o <b>nasal</b> (ὁ ἀγών, -ῶνος «competición»). Desinencias: N sg variable, Ac sg <b>-α</b>, G <b>-ος</b>, D <b>-ι</b>; plural <b>-ες, -ας, -ων, -σι(ν)</b>. Los neutros (σῶμα) tienen N = V = Ac y plural en -α. En el dativo plural, la σ produce cambios: φύλακ-σι > <b>φύλαξι</b>; σώματ-σι > <b>σώμασι</b>.</p>'''),
        ('Temas en vocal y en diptongo', r'''<p>Los <b>temas en -ι</b> como <b>ἡ πόλις, -εως</b> «ciudad» cambian la vocal del tema (ι/ε): πόλιν, πόλεως, πόλει; plural πόλεις, πόλεων, πόλεσι. Los temas en <b>-ευ</b> como <b>ὁ βασιλεύς, -έως</b> «rey» hacen βασιλέα, βασιλέως, βασιλεῖ. Fíjate en el genitivo en <b>-εως</b>: es una pista clara de estos dos grupos.</p>'''),
        ('Temas en -σ', r'''<p>Los neutros como <b>τὸ γένος, -ους</b> «linaje» tenían un tema γενεσ-. Entre vocales, la σ se perdió y las vocales se contrajeron: *γένεσ-ος > γένεος > <b>γένους</b>; *γένεσ-α > <b>γένη</b>. Igual se declinan τὸ ἔθνος «pueblo» (étnico), τὸ ἔτος «año», τὸ τεῖχος «muralla». Muchos nombres propios siguen este tipo: Σωκράτης, -ους (Sócrates).</p>
<div class="box trap"><b>Cuidado</b> τὸ γένος acaba en -ος pero es neutro de la 3.ª: el artículo τό te lo avisa. No lo declines como λόγος.</div>'''),
        ('Irregulares frecuentes', r'''<p>Algunos nombres de parentesco pierden la vocal del tema en ciertos casos: <b>ὁ πατήρ, πατρός</b> «padre», <b>ἡ μήτηρ, μητρός</b> «madre», <b>ὁ ἀνήρ, ἀνδρός</b> «hombre, varón» (con una δ añadida). Otros conviene aprenderlos de memoria: <b>ἡ γυνή, γυναικός</b> «mujer», <b>ὁ παῖς, παιδός</b> «niño», <b>ἡ ναῦς, νεώς</b> «nave», <b>ὁ Ζεύς, Διός</b> «Zeus». Muchos dejan derivados: ἀνδρ- > androide, γυναικ- > ginecología, παιδ- > pediatra.</p>'''),
    ],
    reel='gri1-t7-tercera', sim=('tercera', 'Tercera declinación', 'Responde: tema, caso y número de formas de la 3.ª declinación. Recuerda partir siempre del genitivo.'),
    ejemplos=[
        dict(t='Obtener el tema', enun=r'''<p>Da el tema y el dativo plural de <b>ἡ ἐλπίς, -ίδος</b> y <b>ὁ ἀγών, -ῶνος</b>.</p>''',
             sol=r'''<p>ἐλπίς: tema <b>ἐλπιδ-</b>; D pl ἐλπιδ-σι > <b>ἐλπίσι(ν)</b> (la dental cae). ἀγών: tema <b>ἀγων-</b>; D pl ἀγων-σι > <b>ἀγῶσι(ν)</b> (la ν también cae ante σ).</p>'''),
        dict(t='Analizar', enun=r'''<p>Analiza: <b>τῶν ῥητόρων, τὰ σώματα, τῇ πόλει, τοῦ βασιλέως</b>.</p>''',
             sol=r'''<p><b>τῶν ῥητόρων</b> G pl m «de los oradores». <b>τὰ σώματα</b> N o Ac pl n «los cuerpos». <b>τῇ πόλει</b> D sg f «a/en la ciudad». <b>τοῦ βασιλέως</b> G sg m «del rey».</p>'''),
        dict(t='Traducir', enun=r'''<p>Traduce: <i>ὁ πατὴρ τῷ παιδὶ τὴν τῆς πόλεως ἱστορίαν λέγει.</i></p>''',
             sol=r'''<p>Sujeto ὁ πατήρ; CI τῷ παιδί; CD τὴν ἱστορίαν, con el genitivo τῆς πόλεως encajado entre artículo y nombre. → «<b>El padre cuenta al niño la historia de la ciudad</b>».</p>'''),
    ],
    test=[
        dict(q='El tema de σῶμα, σώματος es…', o=[
            ('σωματ-', True, 'Genitivo sin -ος.'),
            ('σωμ-', False, 'No.'),
            ('σωμα-', False, 'Falta la τ.'),
            ('σωματο-', False, 'No.')]),
        dict(q='φύλαξι es…', o=[
            ('Dativo plural', True, 'φυλακ-σι.'),
            ('Nominativo singular', False, 'Sería φύλαξ.'),
            ('Genitivo', False, 'No.'),
            ('Acusativo', False, 'No.')]),
        dict(q='τὸ γένος es…', o=[
            ('Neutro de la 3.ª, tema en -σ', True, 'Genitivo γένους.'),
            ('Masculino de la 2.ª', False, 'Mira el artículo.'),
            ('Femenino', False, 'No.'),
            ('Un adjetivo', False, 'No.')]),
        dict(q='El genitivo de ἀνήρ es…', o=[
            ('ἀνδρός', True, 'Con δ añadida.'),
            ('ἀνέρος', False, 'Forma poética, no la ática.'),
            ('ἀνήρου', False, 'No.'),
            ('ἀνῆρος', False, 'No.')]),
    ],
    trucos=['Aprende cada palabra con su genitivo: no hay atajo.', 'Ante σ: κ, γ, χ > ξ; π, β, φ > ψ; τ, δ, θ, ν desaparecen.', 'Genitivo en -εως: temas en -ι o en -ευ.'],
    errores=['Sacar el tema del nominativo.', 'Declinar γένος como λόγος.', 'Pensar que el acusativo singular siempre acaba en -ν.'],
    videos=[('Oe7tyFA6lJs', 'Griego: tercera declinación (entenderla de verdad)', 'Paco Álvarez philologus')],
    mas=r'''<p>Busca derivados castellanos de σῶμα (somático), πόλις (metrópoli), ἀνήρ (androide), γυνή (ginecólogo), παῖς (pedagogía), πατήρ (patriarca) y explica la relación con el tema.</p>''',
)
