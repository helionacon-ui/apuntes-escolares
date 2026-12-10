from svgs import *
from ._fig import rejilla, tabla


def figs():
    cab = ['Presente', 'Imperfecto', 'Futuro', 'Perfecto', 'Pluscuamp.', 'Fut. perf.']
    filas = [('1.ª sg', ['amo', 'amabam', 'amabo', 'amavi', 'amaveram', 'amavero']), ('2.ª sg', ['amas', 'amabas', 'amabis', 'amavisti', 'amaveras', 'amaveris']),
             ('3.ª sg', ['amat', 'amabat', 'amabit', 'amavit', 'amaverat', 'amaverit']), ('1.ª pl', ['amamus', 'amabamus', 'amabimus', 'amavimus', 'amaveramus', 'amaverimus']),
             ('2.ª pl', ['amatis', 'amabatis', 'amabitis', 'amavistis', 'amaveratis', 'amaveritis']), ('3.ª pl', ['amant', 'amabant', 'amabunt', 'amaverunt', 'amaverant', 'amaverint'])]
    f1 = rejilla(cab, filas, w0=50, cw=86, size=11, label='Indicativo activo de amo')
    rows = [('Tema de presente', 'presente, imperfecto, futuro (activa y pasiva)', AC), ('Tema de perfecto', 'perfecto, pluscuamperfecto, futuro perfecto (activa)', C4),
            ('Tema de supino', 'participio de perfecto: pasiva perfectiva (amatus est)', C6), ('Futuro 1.ª y 2.ª', '-bo, -bis, -bit (amabo, monebo)', C2),
            ('Futuro 3.ª y 4.ª', '-am, -es, -et (regam, audiam)', C3), ('Pasiva', '-r, -ris, -tur, -mur, -mini, -ntur', C5)]
    f2 = tabla(rows, x2=150, size=12, label='Los tres temas del verbo')
    return [('La conjugación regular', f1, 'Perfecto, pluscuamperfecto y futuro perfecto se forman sobre el tema de perfecto (amav-), igual en todas las conjugaciones.'),
            ('Temas y formaciones', f2, 'Del enunciado (amo, amas, amare, amavi, amatum) salen los tres temas.')]


T = dict(
    n=4, id='verbo', titulo='Morfología verbal', bloque='Morfología', saberes=['A2'],
    objetivo='Analizar y traducir las formas personales del verbo latino en las cuatro conjugaciones y la mixta: tiempos de presente y de perfecto, voz activa y pasiva, modos indicativo, subjuntivo e imperativo, deponentes y el verbo sum.',
    flash=[
        'Enunciado: amo, amas, amare, amavi, amatum → tema de presente (ama-), de perfecto (amav-) y de supino (amat-).',
        'Desinencias activas: -o/-m, -s, -t, -mus, -tis, -nt; pasivas: -r, -ris, -tur, -mur, -mini, -ntur.',
        'Imperfecto -ba-; futuro -b- (1.ª y 2.ª) o -a-/-e- (3.ª y 4.ª); subjuntivo presente -e- (1.ª) o -a- (las demás); imperfecto de subjuntivo = infinitivo + desinencia.',
        'Perfecto: -i, -isti, -it, -imus, -istis, -erunt; pasiva perfectiva = participio + sum (amatus est).',
        'Deponentes: forma pasiva y significado activo (sequor, sequi, secutus sum «seguir»).',
    ],
    cero=[
        'Un verbo latino lleva en una sola palabra la persona, el tiempo, el modo y la voz: amabantur = «eran amados».',
        'Si sabes las desinencias personales y algunos «marcadores» (-ba-, -bi-, -era-, -isse-), puedes analizar casi cualquier forma.',
        'El verbo sum es irregular pero imprescindible: aparece en casi todos los textos.',
    ],
    fondo=[
        ('Tema de presente', r'''<p>Las cuatro conjugaciones se distinguen por la vocal del tema: <b>1.ª</b> <i>-a-</i> (<i>amare</i>), <b>2.ª</b> <i>-ē-</i> (<i>monēre</i>), <b>3.ª</b> consonante (<i>regĕre</i>), <b>4.ª</b> <i>-i-</i> (<i>audire</i>) y la <b>mixta</b> (<i>capio, capĕre</i>). <b>Presente</b>: <i>amo, moneo, rego, audio, capio</i>. <b>Imperfecto</b> con <i>-ba-</i>: <i>amabam, monebam, regebam, audiebam</i>. <b>Futuro</b>: <i>-bo, -bis</i> en 1.ª y 2.ª (<i>amabo</i>); <i>-am, -es, -et</i> en 3.ª, 4.ª y mixta (<i>regam, reges</i>; <i>audiam</i>): ¡cuidado con confundir <i>reges</i> (futuro) con el presente <i>regis</i>! La <b>pasiva</b> cambia la desinencia: <i>amatur</i> «es amado», <i>amabantur</i> «eran amados», <i>regetur</i> «será regido».</p>'''),
        ('Tema de perfecto y pasiva perfectiva', r'''<p>El <b>perfecto</b> se toma del enunciado (<i>amavi, monui, rexi, audivi, cepi</i>) y lleva desinencias propias: <i>-i, -isti, -it, -imus, -istis, -erunt</i> (o <i>-ere</i>). El <b>pluscuamperfecto</b> añade <i>-eram</i> (<i>rexeram</i>) y el <b>futuro perfecto</b> <i>-ero</i> (<i>rexero</i>). En subjuntivo: perfecto <i>-erim</i>, pluscuamperfecto <i>-issem</i> (<i>rexissem</i>). La <b>pasiva</b> de estos tiempos es analítica: <b>participio de perfecto + sum</b>: <i>amatus est</i> «fue amado», <i>amatus erat</i> «había sido amado», <i>amatus sit</i>, <i>amatus esset</i>. El participio concuerda con el sujeto: <i>urbs capta est</i>, «la ciudad fue tomada».</p>'''),
        ('Subjuntivo e imperativo', r'''<p><b>Presente de subjuntivo</b>: <i>-e-</i> en la 1.ª (<i>amem</i>) y <i>-a-</i> en las demás (<i>moneam, regam, audiam</i>): fíjate en que <i>regam</i> es a la vez futuro y subjuntivo en la 1.ª persona. <b>Imperfecto de subjuntivo</b>: infinitivo + desinencias (<i>amarem, regerem, essem</i>). En la oración principal el subjuntivo expresa deseo, mandato o posibilidad (<i>Vivat rex!</i>, «¡viva el rey!»); en las subordinadas depende del nexo. <b>Imperativo</b>: <i>ama, amate</i>; <i>rege, regite</i>; <i>audi, audite</i>; irregulares <i>dic, duc, fac, fer</i>. Prohibición: <i>noli</i> + infinitivo (<i>noli timere</i>, «no temas»).</p>'''),
        ('Sum, compuestos y deponentes', r'''<p><b>Sum, es, esse, fui</b>: presente <i>sum, es, est, sumus, estis, sunt</i>; imperfecto <i>eram</i>; futuro <i>ero</i>; subjuntivo <i>sim, essem</i>; perfecto <i>fui</i>. Compuestos: <i>possum</i> (poder: <i>potest, poterat, potuit</i>), <i>absum, adsum, prosum</i>. Otros irregulares: <i>eo, ire</i> (ir), <i>fero, ferre, tuli, latum</i> (llevar), <i>volo, nolo, malo</i>, <i>fio</i> (hacerse, pasiva de <i>facio</i>). Los <b>deponentes</b> tienen forma pasiva y significado activo: <i>hortor, hortari, hortatus sum</i> (exhortar), <i>sequor</i> (seguir), <i>loquor</i> (hablar), <i>proficiscor</i> (partir), <i>morior</i> (morir), <i>patior</i> (sufrir): <i>Caesar profectus est</i>, «César partió».</p>
<div class="box trap"><b>Cuidado</b> <i>-erunt</i> es perfecto (<i>amaverunt</i>), pero <i>-ebant</i> es imperfecto y <i>-ent</i> puede ser futuro de la 3.ª o subjuntivo de la 1.ª.</div>'''),
    ],
    reel='l-t4-verbo', sim=('conjuga', 'Conjugador', 'Elige un verbo, un tiempo y una voz: el simulador conjuga las seis personas y explica cómo se forma.'),
    ejemplos=[
        dict(t='Análisis', enun=r'''<p>Analiza: <i>audiebantur</i>, <i>rexerat</i>, <i>amemus</i>, <i>capta est</i>, <i>secuti sunt</i>.</p>''',
             sol=r'''<p><i>audiebantur</i>: 3.ª pl. pretérito imperfecto de indicativo pasivo de <i>audio</i>, «eran oídos». <i>rexerat</i>: 3.ª sg. pluscuamperfecto de indicativo activo de <i>rego</i>, «había regido». <i>amemus</i>: 1.ª pl. presente de subjuntivo activo de <i>amo</i>, «amemos». <i>capta est</i>: 3.ª sg. pretérito perfecto de indicativo pasivo de <i>capio</i>, femenino, «fue tomada». <i>secuti sunt</i>: 3.ª pl. pretérito perfecto de indicativo de <i>sequor</i> (deponente), «siguieron».</p>'''),
        dict(t='Futuro o presente', enun=r'''<p>Distingue y traduce: <i>regit</i>, <i>reget</i>, <i>regat</i>.</p>''',
             sol=r'''<p><i>regit</i>: presente de indicativo, «rige». <i>reget</i>: futuro imperfecto de indicativo (3.ª conj. con <i>-e-</i>), «regirá». <i>regat</i>: presente de subjuntivo (3.ª conj. con <i>-a-</i>), «rija». En la 3.ª conjugación la vocal entre el tema y la desinencia lo decide todo.</p>'''),
        dict(t='Pasiva', enun=r'''<p>Pasa a pasiva y traduce: <i>Romani Carthaginem deleverunt.</i></p>''',
             sol=r'''<p><i>Carthago a Romanis deleta est.</i> «Cartago fue destruida por los romanos». El CD (<i>Carthaginem</i>) pasa a sujeto en nominativo; el sujeto pasa a complemento agente con <i>a/ab</i> + ablativo (es una persona); el perfecto activo <i>deleverunt</i> pasa a la pasiva perfectiva <i>deleta est</i>, con el participio en femenino singular, concertado con <i>Carthago</i>.</p>'''),
    ],
    test=[
        dict(q='amabuntur es…', o=[
            ('Futuro pasivo, 3.ª pl.: «serán amados»', True, '-bu- + -ntur.'),
            ('Imperfecto pasivo', False, 'Sería amabantur.'),
            ('Presente pasivo', False, 'Sería amantur.'),
            ('Perfecto activo', False, 'Sería amaverunt.')]),
        dict(q='El pluscuamperfecto de subjuntivo de rego es…', o=[
            ('rexissem', True, 'Tema de perfecto + -issem.'),
            ('regerem', False, 'Imperfecto de subjuntivo.'),
            ('rexeram', False, 'Pluscuamperfecto de indicativo.'),
            ('rexerim', False, 'Perfecto de subjuntivo.')]),
        dict(q='Un verbo deponente…', o=[
            ('Tiene forma pasiva y significado activo', True, 'sequor = sigo.'),
            ('Solo tiene voz activa', False, 'No.'),
            ('Carece de perfecto', False, 'No.'),
            ('Es siempre impersonal', False, 'No.')]),
        dict(q='potuit significa…', o=[
            ('Pudo', True, 'Perfecto de possum.'),
            ('Puede', False, 'potest.'),
            ('Podía', False, 'poterat.'),
            ('Podrá', False, 'poterit.')]),
    ],
    trucos=['Busca los marcadores: -ba- imperfecto, -bi-/-bu- futuro, -era- pluscuamperfecto, -isse- pluscuamperfecto de subjuntivo.', 'Si ves una forma pasiva de un verbo que en el diccionario aparece en -or, es deponente: tradúcelo en activa.', 'Analiza siempre: persona, número, tiempo, modo, voz, verbo y conjugación.'],
    errores=['Confundir futuro de la 3.ª (reget) con presente.', 'Traducir los deponentes en pasiva.', 'Olvidar concertar el participio en la pasiva perfectiva.'],
    videos=[('akCH9l-2xbQ', 'Enunciado y temas de los verbos latinos', 'María Jesús P.')],
    mas=r'''<p>El diccionario en línea <a href="https://www.wiktionary.org/" rel="noopener" target="_blank">Wikcionario</a> muestra la conjugación completa de los verbos latinos. Busca <i>fero</i> y anota las formas más irregulares.</p>''',
)
