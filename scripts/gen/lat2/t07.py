from svgs import *
from ._fig import tabla


def figs():
    rows = [('Copulativas', 'et, -que, atque/ac, neque/nec', AC), ('Disyuntivas', 'aut, vel, -ve', C2), ('Adversativas', 'sed, autem, tamen, at', C4),
            ('Causales', 'nam, enim', C3), ('Ilativas', 'ergo, igitur, itaque', C6)]
    f1 = tabla(rows, x2=140, size=12, label='Conjunciones coordinantes')
    b = ''
    tipos = [('Completivas', ['infinitivo (Ac + inf.)', 'ut/ne + subjuntivo', 'quod + indicativo', 'interrogativa indirecta'], AC, 10),
             ('De relativo', ['qui, quae, quod', 'adjetivas: con antecedente', 'sustantivadas: sin él'], C2, 170),
             ('Adverbiales', ['temporales, causales', 'finales, consecutivas', 'condicionales, concesivas', 'comparativas'], C4, 330)]
    for t, ls, c, x in tipos:
        b += f'<rect x="{x}" y="20" width="150" height="126" rx="8" fill="{c}" opacity=".1" stroke="{c}"/>' + txt(x + 75, 42, t, c, 13, 'middle', True)
        for k, l in enumerate(ls):
            b += txt(x + 75, 66 + k * 18, l, FG, 11)
    b += txt(245, 166, 'sustantivas (sujeto, CD) · adjetivas (CN) · adverbiales (CC)', MU, 11)
    f2 = svg(490, 178, b, 'Tipos de oraciones subordinadas')
    return [('Coordinación', f1, '-que se pega a la segunda palabra: senatus populusque Romanus, «el senado y el pueblo romano».'),
            ('Subordinación', f2, 'Las subordinadas funcionan como un sustantivo, un adjetivo o un adverbio dentro de la principal.')]


T = dict(
    n=7, id='compuesta', titulo='La oración compuesta: coordinación, relativo y completivas', bloque='Sintaxis', saberes=['A3', 'A4'],
    objetivo='Distinguir coordinación y subordinación, traducir las oraciones de relativo y las completivas de infinitivo, de ut/ne, de quod y las interrogativas indirectas, y aplicar la consecutio temporum.',
    flash=[
        'Coordinadas: copulativas (et, -que, nec), disyuntivas (aut, vel), adversativas (sed, autem, tamen), causales (nam, enim), ilativas (igitur, itaque).',
        'Relativo: qui, quae, quod; adjetiva con antecedente, sustantivada sin él; con subjuntivo puede tener valor final o consecutivo.',
        'Completiva de infinitivo: verbos de lengua, pensamiento y sentido + sujeto en acusativo.',
        'Completivas con ut / ne + subjuntivo tras verbos de pedir, ordenar, procurar o temer (timeo ne «temo que»).',
        'Interrogativa indirecta: interrogativo + subjuntivo; consecutio temporum: principal presente → subj. presente/perfecto; pasado → imperfecto/pluscuamperfecto.',
    ],
    cero=[
        'Una oración compuesta tiene más de un verbo personal.',
        'Coordinar es poner al mismo nivel («y», «pero»); subordinar es meter una oración dentro de otra.',
        'Muchos textos de la PAU piden analizar una subordinada: aprende a reconocer el nexo y el modo.',
    ],
    fondo=[
        ('Coordinación', r'''<p>Las oraciones coordinadas son independientes y se unen con conjunciones: <b>copulativas</b> <i>et, -que, atque (ac)</i> y la negativa <i>neque (nec)</i>, «y no, ni»; <b>disyuntivas</b> <i>aut, vel</i>; <b>adversativas</b> <i>sed</i> (pero), <i>autem</i> (en cambio, pospositiva), <i>tamen</i> (sin embargo), <i>at</i>; <b>causales</b> <i>nam, enim</i> (pues); <b>ilativas</b> o conclusivas <i>ergo, igitur, itaque</i> (así pues). La partícula <i>-que</i> es <b>enclítica</b>: se une a la palabra que coordina (<i>arma virumque</i>). Las correlaciones son frecuentes: <i>et… et</i> (tanto… como), <i>neque… neque</i> (ni… ni), <i>aut… aut</i>.</p>'''),
        ('Oraciones de relativo', r'''<p>El relativo introduce una oración que complementa a un antecedente (<b>adjetiva</b>): <i>Puer, quem vides, frater meus est</i>. Sin antecedente se <b>sustantiva</b> (<i>Qui tacet consentire videtur</i>, «quien calla parece consentir»). Si el verbo va en <b>subjuntivo</b>, el relativo puede tener valor <b>final</b> (<i>legatos misit qui pacem peterent</i>, «envió embajadores para que pidieran la paz»), consecutivo o causal. Otros relativos: adverbios como <i>ubi</i> (donde), <i>unde</i> (de donde), <i>quo</i> (adonde).</p>'''),
        ('Completivas', r'''<p>Funcionan como sujeto o CD. 1) <b>De infinitivo</b> (ya vistas): <i>Scio te venturum esse</i>, «sé que vendrás». 2) Con <b><i>ut</i> / <i>ne</i> + subjuntivo</b> tras verbos de voluntad (<i>peto, rogo, impero, hortor, persuadeo</i>): <i>Caesar militibus imperavit ut castra munirent</i>, «ordenó a los soldados que fortificaran el campamento»; tras verbos de <b>temor</b> se invierten: <i>timeo ne veniat</i> «temo que venga», <i>timeo ut veniat</i> «temo que no venga». 3) Con <b><i>quod</i></b> + indicativo, «el hecho de que» (<i>Accidit quod…</i>). 4) <b>Interrogativas indirectas</b> con interrogativo + subjuntivo: <i>Rogat quis sit</i>, «pregunta quién es»; con <i>num</i> o <i>-ne</i>, «si».</p>'''),
        ('La correlación de tiempos', r'''<p>En las subordinadas en subjuntivo, el tiempo depende del de la principal (<b>consecutio temporum</b>). Si la principal está en <b>presente o futuro</b>: subjuntivo <b>presente</b> (acción simultánea o posterior) o <b>perfecto</b> (anterior): <i>Rogo quid facias / feceris</i>. Si la principal está en <b>pasado</b>: subjuntivo <b>imperfecto</b> (simultánea o posterior) o <b>pluscuamperfecto</b> (anterior): <i>Rogavi quid faceres / fecisses</i>. Al traducir, el castellano sigue una regla parecida: «pregunto qué haces / has hecho»; «pregunté qué hacías / habías hecho».</p>
<div class="box trap"><b>Cuidado</b> <i>ut</i> tiene muchos valores: con indicativo «como, cuando»; con subjuntivo final, completiva o consecutiva («de modo que»).</div>'''),
    ],
    reel='l-t7-compuesta', sim=('subord', '¿Qué tipo de oración es?', 'Lee la frase y clasifica la oración destacada: coordinada, de relativo, completiva de infinitivo, completiva con ut/ne o interrogativa indirecta.'),
    ejemplos=[
        dict(t='Relativo final', enun=r'''<p>Traduce: <i>Helvetii legatos ad Caesarem miserunt qui pacem peterent.</i></p>''',
             sol=r'''<p>Oración de relativo con subjuntivo (<i>peterent</i>, imperfecto de subjuntivo de <i>peto</i>) y valor <b>final</b>; antecedente <i>legatos</i>. «Los helvecios enviaron embajadores a César para que pidieran la paz» (o «que pidieran la paz»). Imperfecto porque la principal (<i>miserunt</i>) está en pasado.</p>'''),
        dict(t='Completiva', enun=r'''<p>Traduce: <i>Consul milites hortatus est ut fortiter pugnarent.</i></p>''',
             sol=r'''<p><i>hortatus est</i>: perfecto de <i>hortor</i> (deponente), «exhortó». Completiva con <i>ut</i> + subjuntivo (<i>pugnarent</i>), CD de <i>hortatus est</i>. «El cónsul exhortó a los soldados a que lucharan con valentía».</p>'''),
        dict(t='Interrogativa indirecta', enun=r'''<p>Traduce y explica el tiempo: <i>Caesar quaesivit cur hostes fugissent.</i></p>''',
             sol=r'''<p>«César preguntó por qué habían huido los enemigos». Interrogativa indirecta introducida por <i>cur</i>, CD de <i>quaesivit</i>. El verbo va en <b>pluscuamperfecto de subjuntivo</b> (<i>fugissent</i>) porque la principal está en pasado y la acción es anterior.</p>'''),
    ],
    test=[
        dict(q='timeo ne veniat significa…', o=[
            ('Temo que venga', True, 'Tras verbos de temor, ne = que.'),
            ('Temo que no venga', False, 'Sería ut.'),
            ('Temo venir', False, 'No.'),
            ('Para que no venga', False, 'No hay valor final aquí.')]),
        dict(q='-que es…', o=[
            ('Una conjunción copulativa enclítica', True, 'arma virumque.'),
            ('Un relativo', False, 'No.'),
            ('Un interrogativo', False, 'Es -ne.'),
            ('Una conjunción adversativa', False, 'No.')]),
        dict(q='Con principal en pasado y acción anterior, la subordinada va en…', o=[
            ('Pluscuamperfecto de subjuntivo', True, 'Consecutio temporum.'),
            ('Presente de subjuntivo', False, 'Principal en presente.'),
            ('Imperfecto de subjuntivo', False, 'Simultánea o posterior.'),
            ('Perfecto de subjuntivo', False, 'Principal en presente.')]),
        dict(q='Qui tacet consentire videtur contiene una relativa…', o=[
            ('Sustantivada (sin antecedente)', True, '«Quien calla…».'),
            ('Final', False, 'Va en indicativo.'),
            ('Explicativa con antecedente', False, 'No tiene antecedente.'),
            ('Interrogativa', False, 'No.')]),
    ],
    trucos=['Relativo + subjuntivo tras verbo de movimiento o envío = final.', 'Escribe el esquema de la oración con corchetes antes de traducir.', 'ut + indicativo = como/cuando; ut + subjuntivo = para que/que/de modo que.'],
    errores=['Olvidar que -que une la palabra a la que va pegada con la anterior.', 'Traducir ne con verbos de temor como «que no».', 'No respetar la correlación de tiempos.'],
    videos=[],
    mas=r'''<p>Lee el comienzo de <i>La guerra de las Galias</i> (<i>Gallia est omnis divisa in partes tres…</i>) y marca en colores las coordinadas, las relativas y las completivas.</p>''',
)
