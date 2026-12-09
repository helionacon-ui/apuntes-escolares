from svgs import *
from ._fig import rejilla, tabla


def figs():
    cab = ['Imperfecto', 'Futuro', 'Aoristo']
    filas = [('1.ª sg', ['ἔλυον', 'λύσω', 'ἔλυσα']), ('2.ª sg', ['ἔλυες', 'λύσεις', 'ἔλυσας']), ('3.ª sg', ['ἔλυε(ν)', 'λύσει', 'ἔλυσε(ν)']),
             ('1.ª pl', ['ἐλύομεν', 'λύσομεν', 'ἐλύσαμεν']), ('2.ª pl', ['ἐλύετε', 'λύσετε', 'ἐλύσατε']), ('3.ª pl', ['ἔλυον', 'λύσουσι(ν)', 'ἔλυσαν']),
             ('Infinitivo', ['—', 'λύσειν', 'λῦσαι'])]
    f1 = rejilla(cab, filas, w0=70, cw=112, size=12.5, label='Imperfecto, futuro y aoristo de λύω')
    rows = [('Aumento silábico', 'ε- ante consonante: λύω > ἔλυον', AC), ('Aumento temporal', 'alarga la vocal: ἄγω > ἦγον; ἐλπίζω > ἤλπιζον', C2),
            ('Con preverbio', 'el aumento va detrás: ἀπο-βάλλω > ἀπ-έβαλλον', C3), ('Sufijo σ', 'futuro λύ-σ-ω; aoristo ἔ-λυ-σ-α', C4),
            ('Gutural + σ', 'κ, γ, χ + σ = ξ: ἄγω > ἄξω', C5), ('Labial + σ', 'π, β, φ + σ = ψ: γράφω > γράψω', C6)]
    f2 = tabla(rows, x2=150, size=12, label='Marcas de tiempo')
    return [('Tres tiempos más', f1, 'El aumento es la marca del pasado en indicativo: aparece en el imperfecto y en el aoristo, nunca en el futuro.'),
            ('Aumento y sigma', f2, 'Si ves una ε- inicial y desinencias secundarias, piensa en pasado; si ves una σ antes de la desinencia, en futuro o aoristo.')]


T = dict(
    n=6, id='pasado', titulo='Imperfecto, futuro y aoristo: el aumento y la sigma', bloque='Morfología', saberes=['A4'],
    objetivo='Formar y reconocer el imperfecto, el futuro y el aoristo sigmático de indicativo activo, aplicar las reglas del aumento y de la sigma ante consonante y distinguir el aspecto del imperfecto y del aoristo al traducir.',
    flash=[
        'Imperfecto: aumento + tema de presente + desinencias secundarias (ἔλυον).',
        'Futuro: tema + σ + desinencias del presente (λύσω).',
        'Aoristo sigmático: aumento + tema + σα (ἔλυσα).',
        'Aumento silábico ε- o temporal (alarga la vocal).',
        'Imperfecto = acción en curso («desataba»); aoristo = acción puntual («desató»).',
    ],
    cero=[
        'Para hablar del pasado, el griego añade una ε- al principio: el aumento.',
        'Para el futuro, mete una σ antes de la terminación.',
        'El aoristo es el tiempo de contar historias: «hizo, dijo, llegó».',
    ],
    fondo=[
        ('El aumento', r'''<p>El <b>aumento</b> es la marca de pasado en el indicativo. Si el verbo empieza por consonante, se añade <b>ε-</b> (aumento <b>silábico</b>): λύω > ἔ-λυον; γράφω > ἔ-γραφον. Si empieza por vocal, esta se <b>alarga</b> (aumento <b>temporal</b>): α > η (ἄγω > ἦγον), ε > η (ἐθέλω > ἤθελον), ο > ω (ὀνομάζω > ὠνόμαζον). En los verbos compuestos con preposición, el aumento va <b>entre la preposición y el verbo</b>: ἀποβάλλω > ἀπ-έ-βαλλον (la preposición pierde su vocal final).</p>'''),
        ('Imperfecto', r'''<p>Se forma con aumento + tema de presente + vocal temática + <b>desinencias secundarias</b>: ἔλυ-ο-ν, ἔλυ-ε-ς, ἔλυ-ε(ν), ἐλύ-ο-μεν, ἐλύ-ε-τε, ἔλυ-ο-ν. Fíjate en que la 1.ª sg y la 3.ª pl coinciden (ἔλυον). Expresa una acción <b>pasada en desarrollo</b> o repetida: <i>ἔγραφεν</i> «escribía». El imperfecto de εἰμί es ἦ (ἦν), ἦσθα, ἦν, ἦμεν, ἦτε, ἦσαν.</p>'''),
        ('Futuro y aoristo sigmáticos', r'''<p>El <b>futuro</b> añade una <b>σ</b> al tema y usa las desinencias del presente: λύ-σ-ω «desataré». El <b>aoristo</b> añade aumento y <b>σα</b>: ἔ-λυ-σα, ἔλυσας, ἔλυσε(ν), ἐλύσαμεν, ἐλύσατε, ἔλυσαν; infinitivo λῦσαι. Cuando el tema acaba en consonante, la σ se combina: <b>gutural + σ = ξ</b> (διώκω > διώξω, ἐδίωξα), <b>labial + σ = ψ</b> (γράφω > γράψω, ἔγραψα), y las <b>dentales caen</b> ante σ (πείθω > πείσω, ἔπεισα). Algunos verbos muy frecuentes tienen aoristo sin σ (aoristo temático o radical): λείπω > ἔλιπον, βάλλω > ἔβαλον; los verás en el diccionario.</p>
<div class="box trap"><b>Cuidado</b> El aoristo de indicativo se traduce por pretérito perfecto simple («desató»), no por pretérito perfecto compuesto ni por el perfecto latino de resultado.</div>'''),
        ('Aspecto: imperfecto o aoristo', r'''<p>Los dos son pasados, pero los mira de forma distinta: el <b>imperfecto</b> ve la acción en curso, como una película («mientras luchaban»); el <b>aoristo</b> la ve como un punto, terminada («lucharon»). En una narración, el aoristo cuenta los hechos que hacen avanzar la historia y el imperfecto describe el fondo: <i>οἱ στρατιῶται ἐμάχοντο· ὁ στρατηγὸς ἔπεσεν</i> «los soldados luchaban; el general cayó».</p>'''),
    ],
    reel='gri1-t6-pasado', sim=('aumento', '¿Qué tiempo es?', 'Analiza cada forma: busca el aumento, la sigma y la desinencia y decide si es presente, imperfecto, futuro o aoristo.'),
    ejemplos=[
        dict(t='Formar tiempos', enun=r'''<p>Forma la 3.ª sg del imperfecto, futuro y aoristo de <b>γράφω</b>.</p>''',
             sol=r'''<p>Imperfecto <b>ἔγραφε(ν)</b> «escribía»; futuro <b>γράψει</b> «escribirá» (φ + σ = ψ); aoristo <b>ἔγραψε(ν)</b> «escribió».</p>'''),
        dict(t='Aumento temporal', enun=r'''<p>Analiza <b>ἦγον</b> (de ἄγω «conducir») y <b>ἤλπισαν</b> (de ἐλπίζω «esperar»).</p>''',
             sol=r'''<p><b>ἦγον</b>: aumento temporal (α > η) + tema de presente + -ον: imperfecto, 1.ª sg o 3.ª pl, «conducía / conducían». <b>ἤλπισαν</b>: aumento temporal (ε > η) + ἐλπιδ- (la dental cae ante σ) + σα + ν: aoristo 3.ª pl, «esperaron».</p>'''),
        dict(t='Traducir con aspecto', enun=r'''<p>Traduce: <i>οἱ Ἀθηναῖοι τὴν πόλιν ἐφύλαττον· οἱ δὲ πολέμιοι ἀπέφυγον.</i> (φυλάττω «vigilar»; ἀποφεύγω «huir»)</p>''',
             sol=r'''<p>ἐφύλαττον: imperfecto, «vigilaban» (fondo). ἀπέφυγον: aoristo temático con preverbio, «huyeron» (hecho puntual). → «<b>Los atenienses vigilaban la ciudad; y los enemigos huyeron</b>».</p>'''),
    ],
    test=[
        dict(q='ἔλυσα es…', o=[
            ('Aoristo, 1.ª sg', True, 'Aumento + σα.'),
            ('Imperfecto', False, 'Sería ἔλυον.'),
            ('Futuro', False, 'No lleva aumento.'),
            ('Presente', False, 'No.')]),
        dict(q='El futuro de γράφω es…', o=[
            ('γράψω', True, 'φ + σ = ψ.'),
            ('γράφσω', False, 'La combinación se escribe ψ.'),
            ('ἔγραψα', False, 'Es aoristo.'),
            ('γράξω', False, 'No.')]),
        dict(q='El aumento de ἀποβάλλω va…', o=[
            ('Detrás de la preposición: ἀπέβαλλον', True, 'Entre preverbio y verbo.'),
            ('Al principio: ἐαποβάλλω', False, 'No.'),
            ('Al final', False, 'No.'),
            ('No lleva', False, 'Sí lleva.')]),
        dict(q='El imperfecto presenta la acción…', o=[
            ('En desarrollo, como un fondo', True, '«desataba».'),
            ('Puntual y terminada', False, 'Eso es el aoristo.'),
            ('Futura', False, 'No.'),
            ('Como resultado presente', False, 'Eso es el perfecto.')]),
    ],
    trucos=['ε- inicial + desinencia secundaria = pasado.', 'σ antes de la desinencia sin aumento = futuro; con aumento y -σα = aoristo.', 'Si el verbo lleva preposición, busca el aumento detrás de ella.'],
    errores=['Buscar el aumento al principio de un verbo compuesto.', 'Confundir ἔλυον 1.ª sg con 3.ª pl sin mirar el contexto.', 'Traducir el aoristo por «ha desatado».'],
    videos=[('_Q9VMjX6tIE', 'Griego clásico: tema de aoristo sigmático', 'TECUM EDUCA')],
    mas=r'''<p>Busca un párrafo de una fábula de Esopo en edición bilingüe y subraya los aoristos y los imperfectos: verás cómo se reparten la narración y la descripción.</p>''',
)
