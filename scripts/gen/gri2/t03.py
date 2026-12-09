from svgs import *
from ._fig import rejilla, tabla


def figs():
    cab = ['φύλαξ', 'ῥήτωρ', 'σῶμα (n.)', 'πόλις', 'γένος (n.)']
    filas = [('N sg', ['φύλαξ', 'ῥήτωρ', 'σῶμα', 'πόλις', 'γένος']), ('Ac sg', ['φύλακα', 'ῥήτορα', 'σῶμα', 'πόλιν', 'γένος']),
             ('G sg', ['φύλακος', 'ῥήτορος', 'σώματος', 'πόλεως', 'γένους']), ('D sg', ['φύλακι', 'ῥήτορι', 'σώματι', 'πόλει', 'γένει']),
             ('N pl', ['φύλακες', 'ῥήτορες', 'σώματα', 'πόλεις', 'γένη']), ('Ac pl', ['φύλακας', 'ῥήτορας', 'σώματα', 'πόλεις', 'γένη']),
             ('G pl', ['φυλάκων', 'ῥητόρων', 'σωμάτων', 'πόλεων', 'γενῶν']), ('D pl', ['φύλαξι(ν)', 'ῥήτορσι(ν)', 'σώμασι(ν)', 'πόλεσι(ν)', 'γένεσι(ν)'])]
    f1 = rejilla(cab, filas, w0=52, cw=92, size=12, label='Tercera declinación')
    rows = [('ἀγαθός, -ή, -όν', '1.ª y 2.ª: «bueno»', AC), ('δίκαιος, -α, -ον', '1.ª y 2.ª: «justo»', C2), ('εὐδαίμων, -ον', '3.ª, dos terminaciones: «feliz»', C3),
            ('ἀληθής, -ές', '3.ª, tema en -σ: «verdadero»', C4), ('πᾶς, πᾶσα, πᾶν', '3.ª y 1.ª: «todo»', C5), ('σοφώτερος / σοφώτατος', 'comparativo / superlativo', C6),
            ('ἀμείνων / ἄριστος', 'irregulares de ἀγαθός', MU)]
    f2 = tabla(rows, x2=180, size=12, label='Adjetivos')
    return [('Temas en consonante y en vocal', f1, 'El tema se saca del genitivo: φύλακ-ος, σώματ-ος. El dativo plural en -σι(ν) altera el tema: φύλακ-σι > φύλαξι.'),
            ('Adjetivos y grados', f2, 'El adjetivo concuerda con el nombre aunque sean de declinaciones distintas: ἡ ὁδὸς μακρά.')]


T = dict(
    n=3, id='tercera', titulo='Tercera declinación y adjetivos', bloque='Morfología', saberes=['A2'],
    objetivo='Declinar los temas en consonante y en vocal de la tercera declinación, sacar el tema del genitivo, reconocer los adjetivos de las dos clases y formar los grados de comparación.',
    flash=[
        'Desinencias de la 3.ª: -ς/–, -α/-ν, -ος, -ι; -ες, -ας, -ων, -σι(ν).',
        'El tema sale del genitivo: φύλαξ, φύλακ-ος; σῶμα, σώματ-ος; ῥήτωρ, ῥήτορ-ος.',
        'Temas en -ι (πόλις, -εως), en -ευ (βασιλεύς, -έως) y en -σ (γένος, -ους) sufren contracciones.',
        'Adjetivos: de la 1.ª-2.ª (ἀγαθός, -ή, -όν) y de la 3.ª (εὐδαίμων, -ον; ἀληθής, -ές).',
        'Comparativo -τερος, superlativo -τατος; irregulares: ἀγαθός → ἀμείνων, ἄριστος; κακός → κακίων, κάκιστος.',
    ],
    cero=[
        'La tercera declinación es la más variada: el nominativo a veces no se parece al resto (φύλαξ, φύλακος).',
        'Por eso el diccionario da el genitivo: ahí está la raíz de verdad.',
        'Muchas palabras castellanas salen del genitivo, no del nominativo: σῶμα, σώματος > somático.',
    ],
    fondo=[
        ('Temas en consonante', r'''<p>Se añaden las desinencias al tema: N -ς o sin desinencia, Ac -α, G -ος, D -ι; plural -ες, -ας, -ων, -σι(ν). <b>Oclusivas</b>: φύλαξ, -ακος, ὁ («guardián»), con κ+σ = ξ; ἐλπίς, -ίδος, ἡ («esperanza»). <b>Líquidas y nasales</b>: ῥήτωρ, -ορος, ὁ («orador»), ἀγών, -ῶνος, ὁ («certamen»), con dativo plural ῥήτορσι. <b>Neutros en -ματ-</b>: σῶμα, -ατος, τό («cuerpo»), πρᾶγμα, -ατος, τό; dativo plural σώμασι (cae la τ). Irregulares frecuentes: ἀνήρ, ἀνδρός, ὁ («hombre»); γυνή, γυναικός, ἡ («mujer»); πατήρ, πατρός, ὁ.</p>'''),
        ('Temas en vocal, diptongo y -σ', r'''<p><b>Temas en -ι</b>: πόλις, πόλεως, ἡ («ciudad»): Ac πόλιν, D πόλει, plural πόλεις, πόλεων, πόλεσι. <b>Temas en -ευ</b>: βασιλεύς, -έως, ὁ («rey»): Ac βασιλέα, D βασιλεῖ, plural βασιλῆς (o βασιλεῖς), βασιλέας, βασιλέων, βασιλεῦσι. <b>Temas en -σ</b>: la σ entre vocales se pierde y las vocales se contraen: γένος, γένους, τό (de *γένεσ-ος); plural γένη (de *γένεσ-α). Así se declinan también los adjetivos ἀληθής, -ές y los nombres propios como Σωκράτης, -ους.</p>'''),
        ('Adjetivos', r'''<p><b>Primera clase</b> (2.ª y 1.ª declinación): ἀγαθός, -ή, -όν; δίκαιος, -α, -ον (α pura); algunos tienen solo dos terminaciones (ἄδικος, -ον). <b>Segunda clase</b> (3.ª): εὐδαίμων, -ον (tema en ν), ἀληθής, -ές (tema en σ). <b>Mixtos</b>: πᾶς, πᾶσα, πᾶν («todo»), μέγας, μεγάλη, μέγα («grande»), πολύς, πολλή, πολύ («mucho»). Posición: ὁ ἀγαθὸς ἀνήρ / ὁ ἀνὴρ ὁ ἀγαθός = atributiva («el hombre bueno»); ἀγαθὸς ὁ ἀνήρ = predicativa («el hombre es bueno»).</p>'''),
        ('Grados de comparación', r'''<p>Regulares: σοφός, σοφώτερος, σοφώτατος; δίκαιος, δικαιότερος, δικαιότατος (-ώτερος tras sílaba breve). El segundo término va en <b>genitivo</b> o con <b>ἤ</b> («que»): σοφώτερος τοῦ πατρός = σοφώτερος ἢ ὁ πατήρ. Irregulares: ἀγαθός → ἀμείνων / βελτίων, ἄριστος (de ahí «aristocracia», el gobierno de los mejores); κακός → κακίων, κάκιστος; μέγας → μείζων, μέγιστος; ὀλίγος → ἐλάττων, ὀλίγιστος; πολύς → πλείων, πλεῖστος.</p>
<div class="box trap"><b>Cuidado</b> πόλεως, con ω, es genitivo singular, no un plural. Y γένη es plural neutro, no una forma de la 1.ª.</div>'''),
    ],
    reel='g-t3-tercera', sim=('tercera', 'Saca el tema', 'Decide de qué tipo es cada sustantivo o adjetivo de la tercera declinación y en qué caso está la forma.'),
    ejemplos=[
        dict(t='Tema y caso', enun=r'''<p>Analiza: τοὺς φύλακας, τῆς πόλεως, τοῖς σώμασιν.</p>''',
             sol=r'''<p><b>τοὺς φύλακας</b>: acusativo plural masculino de φύλαξ, -ακος (tema en gutural). <b>τῆς πόλεως</b>: genitivo singular femenino de πόλις, -εως (tema en -ι). <b>τοῖς σώμασιν</b>: dativo plural neutro de σῶμα, -ατος (tema en dental; ν eufónica).</p>'''),
        dict(t='Comparativo', enun=r'''<p>Traduce: ὁ Σωκράτης σοφώτερός ἐστι τῶν ἄλλων.</p>''',
             sol=r'''<p>σοφώτερος, comparativo de σοφός; segundo término en genitivo, τῶν ἄλλων. «Sócrates es más sabio que los demás».</p>'''),
        dict(t='Posición del adjetivo', enun=r'''<p>Distingue: ἡ καλὴ πόλις / καλὴ ἡ πόλις.</p>''',
             sol=r'''<p><b>ἡ καλὴ πόλις</b>: posición atributiva (adjetivo entre artículo y nombre): «la hermosa ciudad». <b>καλὴ ἡ πόλις</b>: posición predicativa (fuera del grupo artículo + nombre), se sobrentiende ἐστί: «la ciudad es hermosa».</p>'''),
    ],
    test=[
        dict(q='El tema de σῶμα, σώματος es…', o=[
            ('σωματ-', True, 'Sale del genitivo.'),
            ('σωμ-', False, 'Falta la τ.'),
            ('σωμα-', False, 'Falta la τ.'),
            ('σωματο-', False, 'La ο es desinencia.')]),
        dict(q='πόλεως es…', o=[
            ('Genitivo singular', True, 'Tema en -ι con alternancia.'),
            ('Genitivo plural', False, 'Es πόλεων.'),
            ('Acusativo plural', False, 'Es πόλεις.'),
            ('Dativo', False, 'Es πόλει.')]),
        dict(q='El superlativo de ἀγαθός es…', o=[
            ('ἄριστος', True, 'De ahí aristocracia.'),
            ('ἀγαθώτατος', False, 'No existe en ático.'),
            ('ἀμείνων', False, 'Es comparativo.'),
            ('μέγιστος', False, 'Es de μέγας.')]),
        dict(q='El segundo término de la comparación puede ir…', o=[
            ('En genitivo o con ἤ', True, 'σοφώτερος τοῦ πατρός.'),
            ('En dativo', False, 'No.'),
            ('En acusativo con ὡς', False, 'No.'),
            ('Solo con ἤ', False, 'También genitivo.')]),
    ],
    trucos=['Busca la palabra por el nominativo, pero declina con el tema del genitivo.', 'Dativo plural en -σι(ν): tercera declinación.', '-ους puede ser genitivo singular de un tema en -σ (γένους) o acusativo plural de la 2.ª (λόγους): mira el artículo.'],
    errores=['Declinar φύλαξ como si el tema fuera φυλαξ-.', 'Confundir γένους (gen. sg) con λόγους (ac. pl).', 'Traducir un adjetivo predicativo como atributivo.'],
    videos=[('Oe7tyFA6lJs', 'Griego: tercera declinación (entenderla de verdad)', 'Paco Álvarez philologus')],
    mas=r'''<p>Fíjate en cuántos términos médicos salen del genitivo: σῶμα, -ατος (somático), αἷμα, -ατος (hematoma), δέρμα, -ατος (dermatología). Busca más en el <a href="https://dle.rae.es/" rel="noopener" target="_blank">Diccionario de la lengua española</a>, que indica la etimología.</p>''',
)
