from svgs import *
from ._fig import rejilla, tabla


def figs():
    cab = ['Presente', 'Imperfecto', 'Futuro', 'Aoristo', 'Perfecto']
    filas = [('1.ª sg', ['λύω', 'ἔλυον', 'λύσω', 'ἔλυσα', 'λέλυκα']), ('2.ª sg', ['λύεις', 'ἔλυες', 'λύσεις', 'ἔλυσας', 'λέλυκας']),
             ('3.ª sg', ['λύει', 'ἔλυε(ν)', 'λύσει', 'ἔλυσε(ν)', 'λέλυκε(ν)']), ('1.ª pl', ['λύομεν', 'ἐλύομεν', 'λύσομεν', 'ἐλύσαμεν', 'λελύκαμεν']),
             ('2.ª pl', ['λύετε', 'ἐλύετε', 'λύσετε', 'ἐλύσατε', 'λελύκατε']), ('3.ª pl', ['λύουσι(ν)', 'ἔλυον', 'λύσουσι(ν)', 'ἔλυσαν', 'λελύκασι(ν)'])]
    f1 = rejilla(cab, filas, w0=52, cw=92, size=12, label='Indicativo activo de λύω')
    rows = [('Aumento ἐ-', 'pasado de indicativo: imperfecto, aoristo, pluscuamperfecto', AC), ('-σ-', 'futuro (λύσω) y aoristo sigmático (ἔλυσα)', C2),
            ('Reduplicación', 'perfecto: λε-λυ-κα', C3), ('-κ-', 'perfecto activo (λέλυκα)', C4), ('Aoristo temático', 'λείπω → ἔλιπον; λαμβάνω → ἔλαβον', C5),
            ('Aoristo irregular', 'λέγω → εἶπον; ὁράω → εἶδον; ἔρχομαι → ἦλθον', C6)]
    f2 = tabla(rows, x2=150, size=12, label='Marcas de tiempo')
    return [('El verbo λύω', f1, 'λύω, «desatar», es el modelo de los verbos regulares: el tema λυ- se ve en todas las formas.'),
            ('Cómo reconocer el tiempo', f2, 'El aoristo indica una acción puntual en el pasado: se traduce por el pretérito perfecto simple («desató»).')]


T = dict(
    n=5, id='verbo', titulo='El verbo: temas, tiempos y modos (voz activa)', bloque='Morfología', saberes=['A3'],
    objetivo='Reconocer el aumento, la reduplicación y las marcas de tiempo, conjugar el indicativo activo de los temas de presente, futuro, aoristo y perfecto, distinguir los aoristos sigmáticos y temáticos y localizar un verbo en el diccionario.',
    flash=[
        'Desinencias primarias activas: -ω, -εις, -ει, -ομεν, -ετε, -ουσι(ν); secundarias: -ον, -ες, -ε(ν), -ομεν, -ετε, -ον.',
        'Aumento ἐ- solo en los tiempos pasados del indicativo; temporal: α, ε > η; ο > ω.',
        'Futuro y aoristo sigmático con -σ-: λύσω, ἔλυσα. Aoristo temático sin σ: ἔλιπον.',
        'Perfecto con reduplicación y -κ-: λέλυκα («he desatado», estado presente).',
        'Modos: indicativo, subjuntivo (vocal larga: λύω, λύῃς), optativo (-οι-: λύοιμι), imperativo (λῦε).',
    ],
    cero=[
        'El verbo griego se construye en capas: aumento + tema + marca de tiempo + vocal + desinencia.',
        'ἐ-λυ-σ-α-μεν: aumento (pasado), tema (desatar), σ (aoristo), α, desinencia (nosotros).',
        'Si quitas las capas, encuentras la forma del diccionario.',
    ],
    fondo=[
        ('Temas y desinencias', r'''<p>Un verbo griego tiene varios <b>temas</b>: de presente (λυ-), futuro (λυσ-), aoristo (λυσ-), perfecto (λελυκ-). Sobre cada tema se forman los modos y las formas nominales. Las <b>desinencias primarias</b> (presente, futuro, perfecto) son -ω, -εις, -ει, -ομεν, -ετε, -ουσι(ν); las <b>secundarias</b> (imperfecto, aoristo, pluscuamperfecto) son -ον, -ες, -ε(ν), -ομεν, -ετε, -ον. La ν final de -ουσι(ν) o -ε(ν) es «eufónica»: aparece ante vocal o en final de frase.</p>'''),
        ('El aumento', r'''<p>Marca el <b>pasado</b> y solo aparece en el <b>indicativo</b>. <b>Silábico</b>: ἐ- ante consonante (λύω → ἔλυον). <b>Temporal</b>: alarga la vocal inicial: α, ε → η (ἄγω → ἦγον); ο → ω (ὀνομάζω → ὠνόμαζον); αι → ῃ (αἱρέω → ᾕρουν). En los <b>compuestos</b> va entre la preposición y el verbo: ἀπο-βάλλω → ἀπ-έ-βαλλον; προσ-φέρω → προσ-έ-φερον. Por eso, para buscar ἀπέβαλε en el diccionario, hay que quitar el aumento y restituir la vocal de la preposición: ἀπο-βάλλω.</p>'''),
        ('Futuro, aoristo y perfecto', r'''<p>El <b>futuro</b> añade -σ- al tema (λύσω); con oclusivas: π, β, φ + σ = ψ (πέμπω → πέμψω); κ, γ, χ + σ = ξ (ἄγω → ἄξω); τ, δ, θ caen (πείθω → πείσω). El <b>aoristo sigmático</b> lleva aumento, -σα- y desinencias secundarias (ἔλυσα, ἔπεμψα). El <b>aoristo temático</b> (o «segundo aoristo») usa un tema distinto sin σ y las desinencias del imperfecto: λείπω → ἔλιπον; λαμβάνω → ἔλαβον; φεύγω → ἔφυγον; μανθάνω → ἔμαθον. Hay aoristos de raíz distinta: λέγω → εἶπον, ὁράω → εἶδον, ἔρχομαι → ἦλθον, φέρω → ἤνεγκον. El <b>perfecto</b> reduplica la primera consonante con ε (λέ-λυ-κα) y expresa el estado resultante: τέθνηκε, «está muerto».</p>'''),
        ('Los modos', r'''<p>El <b>subjuntivo</b> alarga la vocal temática (λύωμεν, λύητε) y no tiene aumento: se usa en oraciones finales (ἵνα λύῃ), con ἄν o en exhortaciones (λύωμεν, «desatemos»). El <b>optativo</b> lleva -οι- o -αι- (λύοιμι, λύσαιμι): expresa deseo (εἴθε λύοι, «ojalá desate») o posibilidad con ἄν. El <b>imperativo</b>: λῦε, λυέτω, λύετε, λυόντων. El aoristo fuera del indicativo no indica tiempo pasado sino <b>aspecto</b> puntual: λῦσαι, «desatar (una vez)».</p>
<div class="box trap"><b>Cuidado</b> ἔλυον es a la vez 1.ª persona del singular y 3.ª del plural del imperfecto: el contexto (el sujeto) lo decide.</div>'''),
    ],
    reel='g-t5-verbo', sim=('conjuga', 'Conjugador', 'Elige verbo, tiempo, modo y voz y observa la conjugación con sus marcas.'),
    ejemplos=[
        dict(t='Quitar capas', enun=r'''<p>Analiza ἐπέμψαμεν y busca su enunciado.</p>''',
             sol=r'''<p>ἐ- (aumento) + πεμ- (tema) + ψ (π + σ) + -αμεν (aoristo, 1.ª plural). 1.ª persona del plural del aoristo de indicativo activo de <b>πέμπω</b>, «enviar»: «enviamos».</p>'''),
        dict(t='Compuesto', enun=r'''<p>Analiza ἀπέφυγον.</p>''',
             sol=r'''<p>ἀπ- (preposición ἀπό) + ἔ- (aumento) + φυγ- (tema de aoristo) + -ον. Aoristo temático de indicativo activo de <b>ἀποφεύγω</b>, «escapar», 1.ª persona del singular o 3.ª del plural: «escapé» o «escaparon».</p>'''),
        dict(t='Traducir', enun=r'''<p>Traduce: οἱ Ἀθηναῖοι τὰς ναῦς ἔπεμψαν εἰς τὴν Σικελίαν.</p>''',
             sol=r'''<p>Verbo ἔπεμψαν, 3.ª plural del aoristo de πέμπω. Sujeto οἱ Ἀθηναῖοι; CD τὰς ναῦς (ναῦς, νεώς, ἡ, «nave»); dirección εἰς τὴν Σικελίαν. «Los atenienses enviaron las naves a Sicilia».</p>'''),
    ],
    test=[
        dict(q='ἔλυσα es…', o=[
            ('Aoristo de indicativo activo, 1.ª sg', True, 'Aumento + σα.'),
            ('Imperfecto', False, 'Sería ἔλυον.'),
            ('Futuro', False, 'Sin aumento: λύσω.'),
            ('Perfecto', False, 'λέλυκα.')]),
        dict(q='El aumento aparece en…', o=[
            ('Los tiempos pasados del indicativo', True, 'Imperfecto, aoristo, pluscuamperfecto.'),
            ('Todos los modos', False, 'Solo indicativo.'),
            ('El futuro', False, 'No.'),
            ('El perfecto', False, 'El perfecto lleva reduplicación.')]),
        dict(q='El aoristo de λέγω es…', o=[
            ('εἶπον', True, 'Aoristo de otra raíz.'),
            ('ἔλεξα', False, 'Poco usado en ático.'),
            ('ἔλεγον', False, 'Es el imperfecto.'),
            ('λέξω', False, 'Futuro.')]),
        dict(q='λέλυκα significa…', o=[
            ('He desatado', True, 'Perfecto: estado resultante.'),
            ('Desataba', False, 'Imperfecto.'),
            ('Desataré', False, 'Futuro.'),
            ('Desaté', False, 'Aoristo.')]),
    ],
    trucos=['ἐ- + tema + σα = aoristo.', 'Reduplicación + κα = perfecto.', 'En los compuestos busca el aumento después de la preposición.'],
    errores=['Buscar en el diccionario la forma con aumento.', 'Traducir el aoristo de subjuntivo o infinitivo como pasado.', 'Confundir el futuro λύσω con el aoristo de subjuntivo λύσω (mira el contexto: ἵνα, ἐάν).'],
    videos=[('_Q9VMjX6tIE', 'Griego clásico: tema de aoristo sigmático', 'TECUM EDUCA'), ('UaSVoSovOk8', 'Griego clásico: tema de aoristo temático', 'TECUM EDUCA')],
    mas=r'''<p>Usa el analizador morfológico del <a href="https://www.perseus.tufts.edu/hopper/" rel="noopener" target="_blank">Perseus</a> para comprobar tus análisis de formas verbales.</p>''',
)
