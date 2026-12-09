from svgs import *
from ._fig import tabla, caja


def figs():
    rows = [('καί, τε', 'copulativas: y; καί también «incluso»', AC), ('δέ, ἀλλά', 'adversativas: pero, sino; μέν… δέ: contraste', C2), ('ἤ, οὔτε… οὔτε', 'disyuntivas y negativas: o; ni… ni', C3),
            ('γάρ', 'explicativa (pospositiva): pues, porque', C4), ('οὖν, ἄρα', 'conclusivas (pospositivas): así pues', C5)]
    f1 = tabla(rows, x2=140, size=12, label='Coordinación')
    b = caja(10, 10, 160, 96, 'Sustantivas', ['ὅτι / ὡς + ind.: «que»', 'interrog. indirecta: εἰ, τίς', 'μή tras temor: «que»'], AC)
    b += caja(180, 10, 160, 96, 'Adjetivas', ['ὅς, ἥ, ὅ', 'ὅστις', 'antecedente + función'], C2)
    b += caja(350, 10, 160, 96, 'Adverbiales', ['ἵνα, ὅπως: final', 'ἐπεί, ὅτε: temporal', 'εἰ, ἐάν: condicional', 'ὥστε: consecutiva'], C3)
    f2 = svg(520, 116, b, 'Subordinación')
    return [('Coordinación', f1, 'γάρ, δέ, οὖν y μέν nunca van en primera posición: se colocan en segundo lugar de la oración.'),
            ('Subordinación', f2, 'Una misma conjunción puede tener varios valores: ὡς es «que», «como», «para que» o «cuando» según el modo y el contexto.')]


T = dict(
    n=9, id='compuesta', titulo='La oración compuesta', bloque='Sintaxis', saberes=['A4'],
    objetivo='Reconocer los nexos coordinantes y subordinantes, distinguir las oraciones sustantivas, adjetivas y adverbiales y traducirlas, prestando atención al modo verbal y a la partícula ἄν.',
    flash=[
        'Pospositivas: δέ, γάρ, οὖν, μέν, τε van en segunda posición.',
        'ὅτι / ὡς + indicativo (u optativo oblicuo): completiva «que» o causal «porque».',
        'ἵνα, ὅπως, ὡς + subjuntivo (u optativo): finales «para que».',
        'Condicionales: εἰ + indicativo (real); ἐάν + subjuntivo (eventual); εἰ + optativo… ἄν + optativo (posible); εἰ + pasado de indicativo… ἄν (irreal).',
        'ὥστε + infinitivo o indicativo: consecutiva «de modo que».',
    ],
    cero=[
        'Una oración compuesta tiene varios verbos personales.',
        'Primero localiza los nexos: te dicen dónde empieza cada oración.',
        'Después mira el modo del verbo: indicativo, subjuntivo u optativo cambian el sentido.',
    ],
    fondo=[
        ('Coordinación', r'''<p>Copulativas: <b>καί</b> («y»; también «incluso, también»), <b>τε</b> (enclítico; τε… καί, «tanto… como»). Adversativas: <b>δέ</b> («y, pero»), <b>ἀλλά</b> («pero, sino»), y la correlación <b>μέν… δέ</b>, que marca contraste y muchas veces no se traduce. Disyuntivas: <b>ἤ</b> («o»), ἤ… ἤ. Negativas: <b>οὔτε… οὔτε</b> / μήτε… μήτε («ni… ni»). Explicativa: <b>γάρ</b> («pues»). Conclusivas: <b>οὖν</b>, <b>ἄρα</b>, <b>τοίνυν</b> («así pues, por tanto»). La negación es <b>οὐ</b> (οὐκ, οὐχ) en las oraciones de indicativo que afirman hechos y <b>μή</b> en las de voluntad, deseo, finales, condicionales y con infinitivo.</p>'''),
        ('Sustantivas y adjetivas', r'''<p><b>Completivas</b> con <b>ὅτι</b> o <b>ὡς</b> tras verbos de decir, saber o percibir: λέγει ὅτι ὁ Κῦρος τέθνηκε, «dice que Ciro ha muerto». Tras un verbo en pasado pueden llevar <b>optativo oblicuo</b> sin cambio de sentido: εἶπεν ὅτι ὁ Κῦρος τεθνηκὼς εἴη. <b>Interrogativas indirectas</b> con εἰ («si»), τίς, ὅστις, πῶς, ποῦ: ἤρετο εἰ ἔλθοι, «preguntó si había venido». Tras verbos de <b>temor</b>, μή + subjuntivo u optativo: φοβοῦμαι μὴ ἔλθῃ, «temo que venga». Las <b>relativas</b> con ὅς u ὅστις funcionan como un adjetivo y pueden llevar subjuntivo con ἄν (valor eventual: ὃς ἂν ἔλθῃ, «el que venga»).</p>'''),
        ('Adverbiales', r'''<p><b>Finales</b>: ἵνα, ὅπως, ὡς + subjuntivo (u optativo tras pasado): ἦλθεν ἵνα ἴδῃ, «vino para ver». <b>Causales</b>: ὅτι, διότι, ἐπεί + indicativo («porque, ya que»). <b>Temporales</b>: ὅτε, ἐπεί, ἐπειδή («cuando, después de que») + indicativo; ἕως («hasta que, mientras»); πρίν + infinitivo («antes de»). <b>Consecutivas</b>: ὥστε + infinitivo (consecuencia posible o natural) o + indicativo (consecuencia real). <b>Condicionales</b>: prótasis con εἰ (negación μή) y apódosis principal; su tipo depende del modo: real (εἰ + indicativo), eventual (ἐάν + subjuntivo… futuro o presente), potencial (εἰ + optativo… ἄν + optativo) e irreal (εἰ + imperfecto o aoristo de indicativo… ἄν + indicativo). <b>Concesivas</b>: εἰ καί, καὶ εἰ («aunque»).</p>'''),
        ('La partícula ἄν', r'''<p>No tiene traducción propia: modifica el modo. Con <b>optativo</b> en oración principal expresa posibilidad (ἴδοις ἄν, «podrías ver»). Con <b>indicativo de pasado</b>, irrealidad (ἦλθεν ἄν, «habría venido»). Unida a conjunciones con <b>subjuntivo</b> crea formas eventuales: ἐάν (εἰ + ἄν), ὅταν (ὅτε + ἄν), ἐπειδάν. Si la ves, fíjate en el modo del verbo que la acompaña.</p>
<div class="box trap"><b>Cuidado</b> ὡς tiene muchos valores: «que» (completiva), «como» (comparativa), «para que» (final con subjuntivo), «cuando» (temporal) y, con superlativo, «lo más… posible» (ὡς τάχιστα, «lo más rápido posible»).</div>'''),
    ],
    reel='g-t9-compuesta', sim=('nexos', '¿Qué valor tiene el nexo?', 'Identifica el tipo de oración que introduce cada nexo destacado.'),
    ejemplos=[
        dict(t='Final', enun=r'''<p>Traduce: οἱ Ἀθηναῖοι πρέσβεις ἔπεμψαν ἵνα εἰρήνην ποιήσωνται.</p>''',
             sol=r'''<p>ἵνα + subjuntivo aoristo (ποιήσωνται, voz media de ποιέω: «hacer para sí, concertar»): final. «Los atenienses enviaron embajadores para concertar la paz».</p>'''),
        dict(t='Completiva', enun=r'''<p>Traduce: ὁ ἄγγελος εἶπεν ὅτι οἱ πολέμιοι ἐγγὺς εἶεν.</p>''',
             sol=r'''<p>ὅτι + optativo oblicuo (εἶεν, de εἰμί) tras un verbo en pasado: completiva, CD de εἶπεν. «El mensajero dijo que los enemigos estaban cerca».</p>'''),
        dict(t='Condicional', enun=r'''<p>Traduce: εἰ τοῦτο ἔλεγες, ἐπίστευον ἄν σοι.</p>''',
             sol=r'''<p>εἰ + imperfecto de indicativo en la prótasis y imperfecto + ἄν en la apódosis: condicional irreal de presente. «Si dijeras esto, te creería».</p>'''),
    ],
    test=[
        dict(q='γάρ suele traducirse…', o=[
            ('Pues, porque', True, 'Explicativa pospositiva.'),
            ('Pero', False, 'Es δέ o ἀλλά.'),
            ('Así pues', False, 'Es οὖν.'),
            ('Y', False, 'Es καί.')]),
        dict(q='ἵνα + subjuntivo introduce una oración…', o=[
            ('Final', True, '«Para que».'),
            ('Causal', False, 'No.'),
            ('Temporal', False, 'No.'),
            ('Consecutiva', False, 'Es ὥστε.')]),
        dict(q='ἐάν equivale a…', o=[
            ('εἰ + ἄν: «si» con subjuntivo', True, 'Condicional eventual.'),
            ('ἐπεί: «cuando»', False, 'No.'),
            ('ἵνα', False, 'No.'),
            ('Un pronombre', False, 'No.')]),
        dict(q='μή tras φοβοῦμαι se traduce…', o=[
            ('«Que»', True, 'Temo que venga.'),
            ('«No»', False, 'Sería μὴ οὐ: «que no».'),
            ('«Para que»', False, 'No.'),
            ('«Si»', False, 'No.')]),
    ],
    trucos=['Marca todos los nexos antes de traducir.', 'Subjuntivo con ἵνα: final; optativo con ἄν: posibilidad.', 'μέν… δέ: traduce «por un lado… por otro» solo si suena natural.'],
    errores=['Empezar una oración por δέ o γάρ en la traducción de forma rígida.', 'Traducir el optativo oblicuo como deseo.', 'No ver que ὡς + superlativo es «lo más… posible».'],
    videos=[],
    mas=r'''<p>Para practicar con textos sencillos y analizados, el <a href="https://www.perseus.tufts.edu/hopper/" rel="noopener" target="_blank">Perseus</a> ofrece las fábulas de Esopo y la <i>Anábasis</i> con análisis de cada palabra.</p>''',
)
