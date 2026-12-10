from svgs import *
from ._fig import tabla, rejilla


def figs():
    rows = [('1.ª -āre', 'amo, amas, amare, amavi, amatum', AC), ('2.ª -ēre', 'moneo, mones, monere, monui, monitum', C2), ('3.ª -ĕre', 'rego, regis, regere, rexi, rectum', C4),
            ('4.ª -īre', 'audio, audis, audire, audivi, auditum', C3), ('Mixta', 'capio, capis, capere, cepi, captum', C5), ('Desinencias', '-o/-m, -s, -t, -mus, -tis, -nt', C6)]
    f1 = tabla(rows, x2=110, size=12, label='Las conjugaciones')
    f2 = rejilla(['Presente', 'Imperfecto', 'Futuro'], [('1.ª sg', ['amo', 'amabam', 'amabo']), ('2.ª sg', ['amas', 'amabas', 'amabis']), ('3.ª sg', ['amat', 'amabat', 'amabit']),
                                                       ('1.ª pl', ['amamus', 'amabamus', 'amabimus']), ('2.ª pl', ['amatis', 'amabatis', 'amabitis']), ('3.ª pl', ['amant', 'amabant', 'amabunt'])],
                 w0=60, cw=104, rh=25, size=12.5, label='Tema de presente de amo')
    return [('Conjugaciones', f1, 'El enunciado da cinco formas: 1.ª sg y 2.ª sg del presente, infinitivo, perfecto y supino. El infinitivo dice la conjugación.'),
            ('Tema de presente', f2, 'Imperfecto con -ba-; futuro con -b- en la 1.ª y 2.ª conjugación, y con -a-/-e- en la 3.ª y 4.ª (reget, audiet).')]


T = dict(
    n=4, id='verbo', titulo='El verbo: conjugaciones y tema de presente', bloque='Morfología verbal', saberes=['A4'],
    objetivo='Reconocer la conjugación de un verbo por su enunciado, formar y traducir el presente, el imperfecto y el futuro de indicativo en voz activa, el imperativo y el infinitivo, y analizar formas verbales por persona, número, tiempo, modo y voz.',
    flash=[
        'Enunciado: amo, amas, amare, amavi, amatum. El infinitivo da la conjugación (-āre, -ēre, -ĕre, -īre).',
        'Desinencias activas: -o/-m, -s, -t, -mus, -tis, -nt.',
        'Imperfecto: tema + -ba- + desinencia (amabam, regebam, audiebam).',
        'Futuro: 1.ª y 2.ª con -bo, -bis, -bit; 3.ª y 4.ª con -am, -es, -et (regam, reges).',
        'Imperativo: ama!, amate!; infinitivo de presente: amare.',
    ],
    cero=[
        'El verbo latino, como el castellano, cambia para indicar quién hace la acción y cuándo.',
        'La terminación dice la persona: por eso el latín a menudo no escribe el sujeto.',
        'Hay cuatro grupos de verbos, llamados conjugaciones, más uno mixto.',
    ],
    fondo=[
        ('El enunciado del verbo', r'''<p>Los verbos aparecen en el diccionario con su <b>enunciado</b>: 1.ª persona del presente (amo), 2.ª persona del presente (amas), infinitivo (amare), 1.ª persona del perfecto (amavi) y supino (amatum). Del enunciado salen tres <b>temas</b>: el de <b>presente</b> (ama-), el de <b>perfecto</b> (amav-) y el de <b>supino</b> (amat-). El <b>infinitivo</b> indica la conjugación: 1.ª -āre (amare), 2.ª -ēre con e larga (monere), 3.ª -ĕre con e breve (regere), 4.ª -īre (audire). La 3.ª mixta (capio, capere) mezcla rasgos de la 3.ª y la 4.ª.</p>'''),
        ('Presente, imperfecto y futuro', r'''<p>La forma verbal es <b>tema + característica temporal + desinencia personal</b>. Desinencias activas: -o (o -m), -s, -t, -mus, -tis, -nt. <b>Presente</b>: amo, amas, amat… En la 3.ª aparece una vocal de unión: rego, regis, regit, regimus, regitis, regunt. <b>Imperfecto</b> (acción pasada durativa, «amaba»): característica -ba-: amabam, monebam, regebam, audiebam. <b>Futuro</b> («amaré»): en la 1.ª y 2.ª, -bo, -bis, -bit, -bimus, -bitis, -bunt (amabo, monebo); en la 3.ª y 4.ª, -am, -es, -et, -emus, -etis, -ent (regam, reges; audiam, audies).</p>
<div class="box trap"><b>Cuidado</b> <i>reget</i> es futuro («regirá») y <i>regit</i> presente («rige»). En la 3.ª, la e del futuro es la clave.</div>'''),
        ('Imperativo e infinitivo', r'''<p>El <b>imperativo</b> de presente da órdenes: en singular es el tema (ama!, mone!, rege!, audi!) y en plural añade -te (amate!, monete!, regite!, audite!). Las órdenes negativas se forman con <i>noli/nolite</i> + infinitivo: <i>Noli timere</i> «No temas». El <b>infinitivo de presente</b> activo termina en -re (amare, regere) y funciona como un sustantivo: <i>Errare humanum est</i> «Equivocarse es humano». El verbo <b>sum</b> tiene el infinitivo esse y el imperativo es!, este!; sus compuestos (possum «poder», absum «estar ausente», adsum «estar presente») se conjugan igual: possum, potes, potest…</p>'''),
        ('Analizar y traducir', r'''<p>Para analizar una forma verbal se indica <b>persona, número, tiempo, modo, voz</b> y el verbo del que procede: <i>audiebant</i> → 3.ª pl, imperfecto de indicativo activo de audio, «oían». Pasos: separa la desinencia (-nt = 3.ª pl), busca la característica (-ba- = imperfecto) y el tema (audi-, 4.ª). Al traducir, recuerda que el sujeto puede estar incluido en el verbo: <i>Ambulamus</i> «Paseamos».</p>'''),
    ],
    reel='lat1-t4-verbo', sim=('conjuga', 'Conjugador', 'Elige un verbo, un tiempo y una persona: verás la forma latina y su traducción. Cambia de conjugación para comparar.'),
    ejemplos=[
        dict(t='Analizar formas', enun=r'''<p>Analiza y traduce: <i>monebatis, reget, audiunt, amabimus</i>.</p>''',
             sol=r'''<p><i>monebatis</i>: 2.ª pl imperfecto ind. activo de moneo, «aconsejabais». <i>reget</i>: 3.ª sg futuro de rego, «regirá». <i>audiunt</i>: 3.ª pl presente de audio, «oyen». <i>amabimus</i>: 1.ª pl futuro de amo, «amaremos».</p>'''),
        dict(t='Traducir', enun=r'''<p>Traduce: <i>Magister pueris fabulas narrabat; pueri laeti audiebant.</i></p>''',
             sol=r'''<p>«<b>El maestro contaba historias a los niños; los niños, contentos, (las) escuchaban</b>». <i>pueris</i>: D pl; <i>fabulas</i>: Ac pl; <i>laeti</i>: N pl concertado con pueri.</p>'''),
        dict(t='Pasar a otro tiempo', enun=r'''<p>Pasa a futuro y a imperfecto: <i>Agricolae agros arant</i> «Los agricultores aran los campos».</p>''',
             sol=r'''<p>Futuro: <b>arabunt</b> «ararán» (aro es de la 1.ª). Imperfecto: <b>arabant</b> «araban».</p>'''),
    ],
    test=[
        dict(q='Un verbo con infinitivo en -ēre (e larga) es de la…', o=[
            ('Segunda conjugación', True, 'monēre.'),
            ('Tercera conjugación', False, 'Esa es -ĕre, e breve.'),
            ('Primera', False, 'Es -āre.'),
            ('Cuarta', False, 'Es -īre.')]),
        dict(q='«Amabant» es…', o=[
            ('3.ª pl del imperfecto: «amaban»', True, '-ba- + -nt.'),
            ('3.ª pl del futuro', False, 'Sería amabunt.'),
            ('3.ª pl del presente', False, 'Sería amant.'),
            ('Infinitivo', False, 'Sería amare.')]),
        dict(q='El futuro de «rego» en 3.ª sg es…', o=[
            ('reget', True, 'En la 3.ª el futuro va con -e-.'),
            ('regebit', False, 'Ese tipo es de la 1.ª y 2.ª.'),
            ('regit', False, 'Es presente.'),
            ('regebat', False, 'Es imperfecto.')]),
        dict(q='El imperativo plural de «audio» es…', o=[
            ('audite', True, 'Tema + -te.'),
            ('audi', False, 'Es el singular.'),
            ('audire', False, 'Es el infinitivo.'),
            ('audiunt', False, 'Es el presente.')]),
    ],
    trucos=['Desinencia al final, característica en medio, tema al principio: analiza de derecha a izquierda.', '-ba- siempre es imperfecto de indicativo.', 'En la 3.ª conjugación, una e delante de la desinencia anuncia futuro.'],
    errores=['Confundir el futuro de la 3.ª (reget) con el presente (regit).', 'Olvidar que el sujeto puede ir dentro del verbo.', 'Mirar solo la 1.ª persona del enunciado y no el infinitivo.'],
    videos=[('akCH9l-2xbQ', 'Enunciado y temas de los verbos latinos', 'María Jesús P.')],
    mas=r'''<p>Busca expresiones latinas con imperativos que se siguen usando: <i>carpe diem</i>, <i>memento mori</i>, <i>festina lente</i>. Averigua qué verbos son y qué significan literalmente.</p>''',
)
