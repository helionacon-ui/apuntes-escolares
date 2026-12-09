from svgs import *
from ._fig import rejilla, tabla


def figs():
    cab = ['Activa', 'Media', 'Pasiva']
    filas = [('Presente', ['λύων, -ουσα, -ον', 'λυόμενος', 'λυόμενος']), ('Futuro', ['λύσων', 'λυσόμενος', 'λυθησόμενος']),
             ('Aoristo', ['λύσας, -ασα, -αν', 'λυσάμενος', 'λυθείς, -εῖσα, -έν']), ('Perfecto', ['λελυκώς, -υῖα, -ός', 'λελυμένος', 'λελυμένος']),
             ('Inf. pres.', ['λύειν', 'λύεσθαι', 'λύεσθαι']), ('Inf. aor.', ['λῦσαι', 'λύσασθαι', 'λυθῆναι'])]
    f1 = rejilla(cab, filas, w0=70, cw=140, size=12, label='Participios e infinitivos de λύω')
    rows = [('Atributivo', 'con artículo, sustantivado: οἱ λέγοντες, «los que hablan»', AC), ('Concertado', 'concuerda con un nombre: temporal, causal, final…', C2),
            ('Genitivo absoluto', 'nombre + participio en genitivo, sin función en la oración', C3), ('Predicativo', 'con τυγχάνω, λανθάνω, φαίνομαι, παύομαι, ὁράω', C4),
            ('Inf. con acusativo', 'λέγει τὸν ἄνδρα σοφὸν εἶναι: «que el hombre es sabio»', C5), ('Inf. articulado', 'τὸ φιλοσοφεῖν: «el filosofar»', C6)]
    f2 = tabla(rows, x2=150, size=12, label='Usos del participio y del infinitivo')
    return [('Las formas nominales', f1, 'El participio de aoristo indica anterioridad («después de desatar»); el de presente, simultaneidad («mientras desata»).'),
            ('Cómo traducirlos', f2, 'El genitivo absoluto es el equivalente griego del ablativo absoluto latino.')]


T = dict(
    n=7, id='participio', titulo='Participio e infinitivo', bloque='Sintaxis', saberes=['A3', 'A4'],
    objetivo='Reconocer los participios y los infinitivos y traducir sus construcciones: participio atributivo, concertado, predicativo y genitivo absoluto; infinitivo sujeto, complemento, con acusativo, articulado y con ὥστε.',
    flash=[
        'Participio de presente λύων (-οντος); de aoristo λύσας (-αντος); pasivo λυθείς (-έντος); medio λυόμενος.',
        'Valor temporal relativo: presente = simultáneo; aoristo = anterior; futuro = posterior (a menudo final).',
        'Genitivo absoluto: τοῦ ἡλίου δύνοντος, «al ponerse el sol».',
        'Participio predicativo: ἔτυχε παρών, «casualmente estaba presente»; ἔλαθε φυγών, «huyó sin ser visto».',
        'Infinitivo con sujeto en acusativo tras verbos de decir y pensar; τὸ + infinitivo = sustantivo.',
    ],
    cero=[
        'El griego usa muchísimos participios: donde nosotros ponemos «que…», «cuando…», «porque…», el griego pone un participio.',
        'El participio se declina como un adjetivo: busca con qué nombre concuerda.',
        'Tradúcelo primero con «que» o «cuando» y luego busca una forma más natural.',
    ],
    fondo=[
        ('El participio: formas', r'''<p>Hay participios de presente (λύων, λύουσα, λῦον; gen. λύοντος), futuro (λύσων), aoristo (λύσας, λύσασα, λῦσαν; gen. λύσαντος) y perfecto (λελυκώς), en voz activa, media (λυόμενος, λυσάμενος) y pasiva (λυθείς, λυθεῖσα, λυθέν; gen. λυθέντος). El masculino y el neutro siguen la 3.ª declinación; el femenino, la 1.ª. El participio de εἰμί es ὤν, οὖσα, ὄν (gen. ὄντος), de donde «ontología».</p>'''),
        ('Usos del participio', r'''<p><b>Atributivo</b>: con artículo, como adjetivo o sustantivado: ὁ παρὼν καιρός, «el momento presente»; οἱ φεύγοντες, «los que huyen». <b>Concertado</b> (circunstancial): sin artículo, concuerda con un nombre de la oración y equivale a una subordinada: ὁ Κῦρος ἀκούσας ταῦτα ἀπῆλθε, «Ciro, tras oír esto (cuando oyó esto), se marchó». Partículas como ὡς (causa subjetiva o finalidad con futuro), καίπερ (concesión) o ἅτε (causa) precisan su valor. <b>Genitivo absoluto</b>: sustantivo y participio en genitivo, independientes: Κύρου βασιλεύοντος, «mientras reinaba Ciro». <b>Predicativo</b>: completa el significado de ciertos verbos: τυγχάνω («resulta que»), λανθάνω («hago sin ser visto»), φθάνω («me adelanto»), παύομαι («dejo de»), φαίνομαι («se ve que»), y verbos de percepción y conocimiento: ὁρῶ σε τρέχοντα, «te veo correr».</p>'''),
        ('El infinitivo', r'''<p>Formas: λύειν (pres.), λύσειν (fut.), λῦσαι (aor.), λελυκέναι (perf.); medio-pasivo λύεσθαι, λύσασθαι, λυθῆναι; εἶναι («ser»). Funciones: <b>sujeto</b> (χαλεπόν ἐστι τὰ καλὰ μαθεῖν, «es difícil aprender lo bello») o <b>complemento</b> de verbos como βούλομαι, δύναμαι, δεῖ, ἔξεστι. <b>Oración de infinitivo</b> tras verbos de decir y pensar: el sujeto va en <b>acusativo</b> si es distinto del principal (λέγει τὸν Σωκράτη σοφὸν εἶναι) y en <b>nominativo</b> o elíptico si es el mismo (ἔφη σοφὸς εἶναι, «dijo que era sabio»). <b>Articulado</b>: el artículo neutro lo convierte en sustantivo declinable: διὰ τὸ φοβεῖσθαι, «por tener miedo». Con <b>ὥστε</b>: consecutiva (ὥστε μηδένα φυγεῖν, «de modo que nadie huyó»).</p>'''),
        ('Traducir el participio', r'''<p>Opciones, de más literal a más natural: 1) participio castellano («oídas estas cosas»), 2) gerundio («habiendo oído esto»), 3) subordinada («después de oír esto, cuando oyó esto»), 4) coordinada («oyó esto y se marchó»). El aoristo suele expresar anterioridad; el presente, simultaneidad. En la PAU conviene indicar en el comentario sintáctico qué tipo de participio es y con qué palabra concuerda.</p>
<div class="box trap"><b>Cuidado</b> El participio de aoristo no siempre indica pasado: con verbos como λανθάνω o φθάνω expresa una acción simultánea y puntual.</div>'''),
    ],
    reel='g-t7-participio', sim=('participio', '¿Qué construcción es?', 'Decide si la forma destacada es un participio atributivo, concertado, predicativo, un genitivo absoluto o un infinitivo.'),
    ejemplos=[
        dict(t='Participio concertado', enun=r'''<p>Traduce: οἱ στρατιῶται τὴν πόλιν λαβόντες οἴκαδε ἀπῆλθον.</p>''',
             sol=r'''<p>λαβόντες: participio de aoristo activo de λαμβάνω (aoristo temático ἔλαβον), nominativo masculino plural, concertado con οἱ στρατιῶται; valor temporal, anterior. «Los soldados, después de tomar la ciudad, se marcharon a casa» o «tomaron la ciudad y se marcharon a casa».</p>'''),
        dict(t='Genitivo absoluto', enun=r'''<p>Traduce: τῶν πολεμίων ἐπιόντων, οἱ Ἀθηναῖοι ἔφυγον.</p>''',
             sol=r'''<p>τῶν πολεμίων ἐπιόντων: genitivo absoluto (ἐπιόντων, participio de presente de ἔπειμι, «atacar»); simultaneidad, valor temporal-causal. «Al atacar los enemigos, los atenienses huyeron».</p>'''),
        dict(t='Infinitivo', enun=r'''<p>Traduce: λέγουσι τὸν Ὅμηρον τυφλὸν εἶναι.</p>''',
             sol=r'''<p>Oración de infinitivo, CD de λέγουσι; sujeto del infinitivo en acusativo τὸν Ὅμηρον; atributo τυφλόν en acusativo concordando con él. «Dicen que Homero era ciego».</p>'''),
    ],
    test=[
        dict(q='Κύρου βασιλεύοντος es…', o=[
            ('Genitivo absoluto', True, 'Nombre + participio en genitivo.'),
            ('Participio atributivo', False, 'No lleva artículo.'),
            ('Complemento del nombre', False, 'No.'),
            ('Infinitivo', False, 'No.')]),
        dict(q='οἱ λέγοντες significa…', o=[
            ('Los que hablan', True, 'Participio sustantivado.'),
            ('Diciendo', False, 'Falta el artículo.'),
            ('Habiendo hablado', False, 'Sería aoristo.'),
            ('Para hablar', False, 'No.')]),
        dict(q='En ἔφη σοφὸς εἶναι el sujeto del infinitivo…', o=[
            ('Es el mismo del verbo principal: va en nominativo', True, '«Dijo que (él) era sabio».'),
            ('Va en acusativo', False, 'Solo si es otro.'),
            ('Es σοφός, en acusativo', False, 'σοφός es nominativo.'),
            ('No existe', False, 'Está sobrentendido.')]),
        dict(q='λαβών es participio de…', o=[
            ('Aoristo de λαμβάνω', True, 'Aoristo temático ἔλαβον.'),
            ('Presente de λαμβάνω', False, 'Sería λαμβάνων.'),
            ('Futuro', False, 'Sería ληψόμενος.'),
            ('Perfecto', False, 'εἰληφώς.')]),
    ],
    trucos=['Busca el nombre con el que concuerda el participio: mismo caso, género y número.', 'Dos genitivos sin artículo y uno es participio: genitivo absoluto.', 'τυγχάνω + participio = «resulta que, casualmente».'],
    errores=['Traducir todos los participios como gerundios.', 'Confundir el genitivo absoluto con un complemento del nombre.', 'Poner el sujeto del infinitivo en nominativo cuando es distinto del principal.'],
    videos=[],
    mas=r'''<p>Lee la <i>Anábasis</i> de Jenofonte en traducción: casi cada frase empieza con un participio de aoristo («después de oír esto, Ciro…»). El texto griego está en el <a href="https://www.perseus.tufts.edu/hopper/" rel="noopener" target="_blank">Perseus</a>.</p>''',
)
