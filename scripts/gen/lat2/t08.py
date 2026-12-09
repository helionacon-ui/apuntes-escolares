from svgs import *
from ._fig import rejilla


def figs():
    cab = ['+ indicativo', '+ subjuntivo']
    filas = [('cum', ['cuando (temporal)', 'como, cuando (histórico), ya que, aunque']), ('ut', ['como, cuando, tan pronto como', 'para que, que, de modo que']),
             ('ne', ['—', 'para que no (final)']), ('quod, quia', ['porque (causal)', 'porque (causa subjetiva)']), ('si, nisi', ['si (real)', 'si (posible, irreal)']),
             ('quamquam', ['aunque', '—']), ('etsi, licet', ['aunque', 'aunque (licet)']), ('postquam, ubi', ['después que, cuando', '—']), ('dum', ['mientras', 'hasta que']),
             ('quam', ['que (comparativa)', '—'])]
    f1 = rejilla(cab, filas, w0=110, cw=230, size=11.5, label='Nexos y su valor según el modo')
    b = ''
    filas2 = [('Real', 'si + indicativo', 'Si venis, gaudeo: «si vienes, me alegro»', C6), ('Posible', 'si + subj. presente', 'Si venias, gaudeam: «si vinieras, me alegraría»', C2),
              ('Irreal de presente', 'si + subj. imperfecto', 'Si venires, gauderem: «si vinieras (ahora), me alegraría»', C4), ('Irreal de pasado', 'si + subj. pluscuamperfecto', 'Si venisses, gavisus essem: «si hubieras venido, me habría alegrado»', C5)]
    for k, (t, f, e, c) in enumerate(filas2):
        y = 10 + k * 40
        b += f'<rect x="6" y="{y}" width="588" height="34" rx="6" fill="{c}" opacity=".1"/>' + txt(14, y + 15, t, c, 12, 'start', True) + txt(14, y + 29, f, MU, 10.5, 'start') + txt(180, y + 22, e, FG, 11.5, 'start')
    f2 = svg(600, 172, b, 'Tipos de condicionales')
    return [('Los nexos', f1, 'Muchos nexos cambian de valor según el modo del verbo: mira siempre si es indicativo o subjuntivo.'),
            ('Las condicionales', f2, 'Cuanto más lejos de la realidad, más «atrás» va el tiempo del subjuntivo.')]


T = dict(
    n=8, id='adverbiales', titulo='Las subordinadas adverbiales', bloque='Sintaxis', saberes=['A3', 'A4'],
    objetivo='Reconocer y traducir las subordinadas temporales, causales, finales, consecutivas, condicionales, concesivas y comparativas, con especial atención a los valores de cum y ut.',
    flash=[
        'Cum + indicativo: temporal; cum + subjuntivo: cum histórico («como, cuando», con imperfecto o pluscuamperfecto), causal o concesivo.',
        'Final: ut / ne + subjuntivo («para que», «para que no»); también relativo + subjuntivo, ad + gerundio, supino.',
        'Consecutiva: tam, ita, tantus, sic… ut + subjuntivo («tan… que»).',
        'Causal: quod, quia, quoniam + indicativo; condicional: si, nisi; concesiva: quamquam, etsi + indicativo, cum, licet + subjuntivo.',
        'Temporales: postquam, ubi, ut primum, simul ac (+ perfecto de indicativo, «después que, cuando»), dum («mientras»; + subj. «hasta que»).',
    ],
    cero=[
        'Las adverbiales funcionan como un complemento circunstancial: cuándo, por qué, para qué…',
        'Cum es el nexo más frecuente de la PAU: aprende a distinguir sus valores.',
        'Para saber qué tipo de subordinada es, mira el nexo, el modo y el sentido.',
    ],
    fondo=[
        ('Cum y las temporales', r'''<p><b>Cum + indicativo</b> es temporal: «cuando». <b>Cum + subjuntivo</b> es muy frecuente en la narración histórica: el <b>cum histórico</b> (o narrativo), con imperfecto o pluscuamperfecto de subjuntivo, se traduce por «como» + subjuntivo, «cuando» + indicativo o con gerundio: <i>Cum Caesar in Galliam venisset, legatos misit</i>, «como César hubiera llegado (habiendo llegado César) a la Galia, envió embajadores». Con subjuntivo también puede ser <b>causal</b> («puesto que») o <b>concesivo</b> («aunque», a menudo con <i>tamen</i> en la principal). Otras temporales: <i>postquam, ubi, ut, simul ac</i> + perfecto de indicativo («después que, en cuanto»); <i>dum</i> + presente de indicativo («mientras»); <i>dum, donec, quoad</i> + subjuntivo («hasta que»); <i>priusquam, antequam</i> («antes de que»).</p>'''),
        ('Finales y consecutivas', r'''<p><b>Finales</b>: <i>ut</i> + subjuntivo («para que») y <i>ne</i> + subjuntivo («para que no»): <i>Edimus ut vivamus</i>, «comemos para vivir». Si hay un comparativo, <i>quo</i> (<i>quo facilius</i>, «para que más fácilmente»). La finalidad también se expresa con relativo + subjuntivo, <i>ad</i> + gerundio o gerundivo, <i>causā</i> + genitivo de gerundio y el supino. <b>Consecutivas</b>: un antecedente intensivo en la principal (<i>tam, ita, sic, adeo, tantus, talis, tot</i>) y <i>ut</i> (<i>ut non</i> si es negativa) + subjuntivo: <i>Tanta erat tempestas ut naves navigare non possent</i>, «la tempestad era tan grande que las naves no podían navegar».</p>'''),
        ('Causales, condicionales y concesivas', r'''<p><b>Causales</b>: <i>quod, quia, quoniam</i> + indicativo (causa real); con subjuntivo, causa alegada por otro. <b>Condicionales</b>: <i>si</i> («si»), <i>nisi</i> («si no»), <i>sin</i>. Tipos: <b>real</b> (indicativo), <b>posible</b> (presente o perfecto de subjuntivo), <b>irreal de presente</b> (imperfecto de subjuntivo) e <b>irreal de pasado</b> (pluscuamperfecto de subjuntivo). <b>Concesivas</b>: <i>quamquam, etsi, tametsi</i> + indicativo; <i>cum, licet, quamvis, ut</i> + subjuntivo; «aunque». Suele aparecer <i>tamen</i> («sin embargo») en la principal.</p>'''),
        ('Comparativas y estrategia', r'''<p><b>Comparativas</b>: <i>ut, sicut, velut</i> («como»), <i>quam</i> («que», tras comparativo), <i>tamquam, quasi</i> + subjuntivo («como si»). <b>Estrategia</b> para una subordinada en la PAU: 1) localiza el nexo; 2) mira el <b>modo</b> del verbo; 3) busca correlativos en la principal (<i>tam</i>, <i>tamen</i>, <i>ita</i>); 4) comprueba que el sentido encaja; 5) en el análisis sintáctico indica el tipo, la función (CC de tiempo, causa, finalidad…) y el nexo. Recuerda que las subordinadas pueden encajarse unas dentro de otras.</p>
<div class="box trap"><b>Cuidado</b> <i>ubi</i> + indicativo perfecto es temporal («cuando»), pero <i>ubi</i> también es adverbio relativo o interrogativo («donde», «¿dónde?»).</div>'''),
    ],
    reel='l-t8-adverbiales', sim=('cumut', '¿Qué valor tiene el nexo?', 'Lee la frase y decide si el cum, ut, ne, quod o si es temporal, causal, final, consecutivo, concesivo, completivo o condicional.'),
    ejemplos=[
        dict(t='Cum histórico', enun=r'''<p>Traduce: <i>Cum hostes appropinquarent, Caesar milites in aciem eduxit.</i></p>''',
             sol=r'''<p><i>Cum</i> + imperfecto de subjuntivo (<i>appropinquarent</i>): cum histórico, simultaneidad en el pasado. «Como los enemigos se acercaban, César sacó a los soldados en orden de batalla» o «acercándose los enemigos…». <i>in aciem</i>: <i>in</i> + acusativo, dirección.</p>'''),
        dict(t='Consecutiva', enun=r'''<p>Traduce: <i>Hannibal tam celeriter Alpes transiit ut Romani eum non exspectarent.</i></p>''',
             sol=r'''<p>Correlativo <i>tam</i> en la principal + <i>ut</i> + subjuntivo (<i>exspectarent</i>) con <i>non</i>: consecutiva. «Aníbal atravesó los Alpes tan rápidamente que los romanos no lo esperaban».</p>'''),
        dict(t='Condicional irreal', enun=r'''<p>Traduce: <i>Si Romani Carthaginem non delevissent, Hannibalis patria hodie floreret.</i></p>''',
             sol=r'''<p>Mixta: prótasis irreal de pasado (<i>delevissent</i>, pluscuamperfecto de subjuntivo) y apódosis irreal de presente (<i>floreret</i>, imperfecto de subjuntivo). «Si los romanos no hubieran destruido Cartago, la patria de Aníbal florecería hoy».</p>'''),
    ],
    test=[
        dict(q='Cum + pluscuamperfecto de subjuntivo en una narración suele ser…', o=[
            ('Cum histórico', True, '«Como hubiera…», «habiendo…».'),
            ('Final', False, 'cum no es final.'),
            ('Condicional', False, 'No.'),
            ('Comparativo', False, 'No.')]),
        dict(q='ita… ut + subjuntivo indica una…', o=[
            ('Consecutiva', True, '«tan… que».'),
            ('Final', False, 'No hay intensivo en la final.'),
            ('Completiva', False, 'No.'),
            ('Temporal', False, 'No.')]),
        dict(q='Si + pluscuamperfecto de subjuntivo es…', o=[
            ('Irreal de pasado', True, '«si hubiera…».'),
            ('Real', False, 'Indicativo.'),
            ('Posible', False, 'Presente de subjuntivo.'),
            ('Irreal de presente', False, 'Imperfecto.')]),
        dict(q='postquam se construye normalmente con…', o=[
            ('Perfecto de indicativo', True, '«después que».'),
            ('Presente de subjuntivo', False, 'No.'),
            ('Infinitivo', False, 'No.'),
            ('Gerundio', False, 'No.')]),
    ],
    trucos=['Cum + subjuntivo en narración: prueba primero «como» o un gerundio.', 'Busca tam, ita, tantus en la principal antes de decidir entre final y consecutiva.', 'En el análisis sintáctico, di tipo, nexo, modo y función.'],
    errores=['Traducir todo ut como «para que».', 'Confundir la consecutiva (ut non) con la final (ne).', 'Olvidar tamen como pista de concesiva.'],
    videos=[('RqjzIOEJOJE', 'Valores del cum + esquema', 'Ad Astra'), ('kh5URjjGOCE', 'Valores del ut + esquema', 'Ad Astra')],
    mas=r'''<p>En el libro IV del <i>Breviario</i> de Eutropio (guerras púnicas y macedónicas) busca cinco oraciones con <i>cum</i> y clasifícalas según su valor.</p>''',
)
