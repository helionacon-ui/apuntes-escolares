from svgs import *
from ._fig import rejilla, tabla


def figs():
    cab = ['Presente', 'Imperfecto', 'Aoristo medio', 'Aoristo pasivo']
    filas = [('1.ª sg', ['λύομαι', 'ἐλυόμην', 'ἐλυσάμην', 'ἐλύθην']), ('2.ª sg', ['λύῃ (λύει)', 'ἐλύου', 'ἐλύσω', 'ἐλύθης']),
             ('3.ª sg', ['λύεται', 'ἐλύετο', 'ἐλύσατο', 'ἐλύθη']), ('1.ª pl', ['λυόμεθα', 'ἐλυόμεθα', 'ἐλυσάμεθα', 'ἐλύθημεν']),
             ('2.ª pl', ['λύεσθε', 'ἐλύεσθε', 'ἐλύσασθε', 'ἐλύθητε']), ('3.ª pl', ['λύονται', 'ἐλύοντο', 'ἐλύσαντο', 'ἐλύθησαν'])]
    f1 = rejilla(cab, filas, w0=52, cw=108, size=12, label='Voz media y pasiva de λύω')
    cab2 = ['τιμάω', 'ποιέω', 'δηλόω', 'εἰμί']
    filas2 = [('1.ª sg', ['τιμῶ', 'ποιῶ', 'δηλῶ', 'εἰμί']), ('2.ª sg', ['τιμᾷς', 'ποιεῖς', 'δηλοῖς', 'εἶ']), ('3.ª sg', ['τιμᾷ', 'ποιεῖ', 'δηλοῖ', 'ἐστί(ν)']),
              ('1.ª pl', ['τιμῶμεν', 'ποιοῦμεν', 'δηλοῦμεν', 'ἐσμέν']), ('2.ª pl', ['τιμᾶτε', 'ποιεῖτε', 'δηλοῦτε', 'ἐστέ']), ('3.ª pl', ['τιμῶσι(ν)', 'ποιοῦσι(ν)', 'δηλοῦσι(ν)', 'εἰσί(ν)'])]
    f2 = rejilla(cab2, filas2, w0=52, cw=100, size=12, label='Contractos y εἰμί')
    return [('Media y pasiva', f1, 'Presente, imperfecto y perfecto tienen una sola forma medio-pasiva; futuro y aoristo distinguen la media (λύσομαι, ἐλυσάμην) de la pasiva (λυθήσομαι, ἐλύθην).'),
            ('Verbos contractos', f2, 'La vocal del tema (α, ε, ο) se funde con la terminación: τιμά-ω > τιμῶ. El diccionario da la forma sin contraer.')]


T = dict(
    n=6, id='voces', titulo='Voz media y pasiva, contractos y verbos en -μι', bloque='Morfología', saberes=['A3'],
    objetivo='Distinguir las voces activa, media y pasiva, reconocer el aoristo y el futuro pasivos, conjugar los verbos contractos en -άω, -έω, -όω, el verbo εἰμί y los principales verbos atemáticos en -μι.',
    flash=[
        'Desinencias medio-pasivas: -μαι, -σαι (-ῃ), -ται, -μεθα, -σθε, -νται; secundarias: -μην, -σο (-ου), -το, -μεθα, -σθε, -ντο.',
        'Voz media: el sujeto actúa para sí (λούομαι, «me lavo»; λύομαι, «rescato para mí»).',
        'Aoristo pasivo en -θη-: ἐλύθην, «fui desatado»; futuro pasivo λυθήσομαι.',
        'Deponentes: forma media o pasiva, significado activo: βούλομαι, γίγνομαι, ἔρχομαι.',
        'Contractos: α + ε = α; ε + ε = ει; ο + ε = ου… τιμῶ, ποιῶ, δηλῶ. Atemáticos: δίδωμι, τίθημι, ἵστημι, εἰμί.',
    ],
    cero=[
        'El griego tiene tres voces: activa (yo desato), media (yo desato para mí) y pasiva (yo soy desatado).',
        'Muchas formas sirven a la vez para media y pasiva: el contexto decide.',
        'Si un verbo del diccionario acaba en -ομαι y significa algo activo, es deponente.',
    ],
    fondo=[
        ('Voz media y pasiva', r'''<p>La <b>voz media</b> indica que el sujeto participa en la acción o se beneficia de ella: λούω, «lavo»; λούομαι, «me lavo»; παύω, «hago cesar»; παύομαι, «ceso». En presente, imperfecto, perfecto y pluscuamperfecto, media y pasiva tienen las mismas formas; en <b>futuro y aoristo</b> se distinguen: media λύσομαι, ἐλυσάμην; pasiva λυθήσομαι, ἐλύθην (con -θη-). El complemento agente de la pasiva va con <b>ὑπό + genitivo</b>: ἡ πόλις ὑπὸ τῶν πολεμίων ἐλήφθη, «la ciudad fue tomada por los enemigos». Los <b>deponentes</b> solo tienen formas medias o pasivas con significado activo: βούλομαι («quiero»), δύναμαι («puedo»), γίγνομαι («llego a ser»), ἔρχομαι («voy»), μάχομαι («lucho»).</p>'''),
        ('Verbos contractos', r'''<p>Su tema acaba en vocal (α, ε, ο), que se contrae con la vocal de la desinencia en presente e imperfecto: <b>τιμάω</b> → τιμῶ, τιμᾷς, τιμᾷ… (α + ο/ω = ω; α + ε/η = α); <b>ποιέω</b> → ποιῶ, ποιεῖς… (ε + ε = ει; ε + ο = ου); <b>δηλόω</b> → δηλῶ, δηλοῖς… (ο + ε = ου; ο + ει = οι). En los demás tiempos la vocal se alarga ante el sufijo: τιμήσω, ἐποίησα, ἐδήλωσα. Frecuentes: ὁράω («ver»), νικάω («vencer»), καλέω («llamar»), φιλέω («amar»), οἰκέω («habitar»), ἀξιόω («considerar digno»).</p>'''),
        ('εἰμί y los verbos en -μι', r'''<p><b>εἰμί</b> («ser, estar»): presente εἰμί, εἶ, ἐστί(ν), ἐσμέν, ἐστέ, εἰσί(ν); imperfecto ἦ (ἦν), ἦσθα, ἦν, ἦμεν, ἦτε, ἦσαν; futuro ἔσομαι, ἔσῃ, ἔσται…; infinitivo εἶναι; participio ὤν, οὖσα, ὄν. Con dativo indica posesión: ἔστι μοι βιβλίον, «tengo un libro». Los <b>atemáticos</b> añaden la desinencia sin vocal intermedia y suelen reduplicar el presente: <b>δίδωμι</b> («dar», aor. ἔδωκα), <b>τίθημι</b> («poner», aor. ἔθηκα), <b>ἵστημι</b> («colocar», aor. ἔστησα / ἔστην «me puse en pie»), <b>ἵημι</b> («lanzar»), <b>δείκνυμι</b> («mostrar»). Otros irregulares: <b>εἶμι</b> («iré»), <b>φημί</b> («decir»), <b>οἶδα</b> (perfecto con valor de presente: «sé»).</p>'''),
        ('El perfecto medio-pasivo', r'''<p>Se forma con la reduplicación y las desinencias medias sin vocal: λέλυμαι, λέλυσαι, λέλυται, λελύμεθα, λέλυσθε, λέλυνται («he sido desatado» o «estoy desatado»). Con temas en consonante, la 3.ª persona del plural se hace con participio + εἰσί: γεγραμμένοι εἰσί («están escritos»). El participio de perfecto pasivo (λελυμένος) es muy frecuente en los textos.</p>
<div class="box trap"><b>Cuidado</b> ἐστί (es) y ἔστι (hay, existe, es posible) se distinguen por el acento y la posición. Y no confundas ἦν, imperfecto de εἰμί («era»), con ἤν, forma contraída de la conjunción ἐάν («si»).</div>'''),
    ],
    reel='g-t6-voces', sim=('formas', 'Analiza la forma verbal', 'Identifica el tiempo y la voz de cada forma verbal, como en el comentario morfológico de la PAU.'),
    ejemplos=[
        dict(t='Pasiva', enun=r'''<p>Traduce: ὁ στρατηγὸς ὑπὸ τῶν πολιτῶν ἐτιμήθη.</p>''',
             sol=r'''<p>ἐτιμήθη: aoristo pasivo (-θη-) de τιμάω, 3.ª singular. Agente ὑπὸ τῶν πολιτῶν (ὑπό + genitivo). «El general fue honrado por los ciudadanos».</p>'''),
        dict(t='Contracto', enun=r'''<p>Analiza y traduce: οἱ Ἕλληνες τοὺς βαρβάρους ἐνίκων.</p>''',
             sol=r'''<p>ἐνίκων: imperfecto de indicativo activo de νικάω (ἐνίκαον > ἐνίκων, α + ο = ω), 3.ª plural. «Los griegos vencían a los bárbaros».</p>'''),
        dict(t='Deponente', enun=r'''<p>Traduce: βούλομαι εἰς τὴν πόλιν ἐλθεῖν.</p>''',
             sol=r'''<p>βούλομαι: deponente, «quiero». ἐλθεῖν: infinitivo de aoristo de ἔρχομαι (aspecto puntual, no pasado). «Quiero ir a la ciudad».</p>'''),
    ],
    test=[
        dict(q='ἐλύθην es…', o=[
            ('Aoristo pasivo', True, 'Marca -θη-.'),
            ('Aoristo medio', False, 'Es ἐλυσάμην.'),
            ('Imperfecto medio', False, 'ἐλυόμην.'),
            ('Futuro pasivo', False, 'λυθήσομαι.')]),
        dict(q='El agente de la pasiva se expresa con…', o=[
            ('ὑπό + genitivo', True, 'ὑπὸ τῶν πολεμίων.'),
            ('ἀπό + dativo', False, 'No.'),
            ('Ablativo', False, 'El griego no tiene ablativo.'),
            ('ἐν + dativo', False, 'Lugar.')]),
        dict(q='ποιεῖς viene de…', o=[
            ('ποιέω, contracto en -έω', True, 'ε + ει = ει.'),
            ('ποιάω', False, 'No existe.'),
            ('ποιόω', False, 'No.'),
            ('ποιεῖμι', False, 'No.')]),
        dict(q='βούλομαι es…', o=[
            ('Deponente: forma media, significado activo', True, '«Quiero».'),
            ('Pasivo: «soy querido»', False, 'No.'),
            ('Contracto', False, 'No.'),
            ('Atemático', False, 'No.')]),
    ],
    trucos=['-θη- = pasiva (aoristo o futuro).', '-μαι, -ται, -νται = media o pasiva: mira si hay agente.', 'Circunflejo en la última sílaba del presente: piensa en un contracto.'],
    errores=['Traducir siempre la voz media como pasiva.', 'Buscar τιμῶ en el diccionario: está como τιμάω.', 'Confundir ἔστησα (puse) y ἔστην (me detuve).'],
    videos=[],
    mas=r'''<p>Las tablas de verbos irregulares del <a href="https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.04.0007" rel="noopener" target="_blank">manual de Smyth en Perseus</a> (en inglés) recogen todas las formas de los verbos en -μι.</p>''',
)
