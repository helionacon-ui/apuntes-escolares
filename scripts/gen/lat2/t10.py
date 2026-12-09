from svgs import *
from ._fig import tabla


def figs():
    rows = [('ad hoc', 'para esto, a propósito', AC), ('a priori / a posteriori', 'antes / después de la experiencia', C2), ('alter ego', 'otro yo', C3),
            ('curriculum vitae', 'carrera de la vida', C4), ('de facto', 'de hecho', C5), ('grosso modo', 'a grandes rasgos', C6), ('in situ', 'en el sitio', AC),
            ('ipso facto', 'en el acto', C2), ('motu proprio', 'por propia iniciativa', C3), ('per capita', 'por cabeza', C4), ('quorum', 'número mínimo para decidir', C5),
            ('sui generis', 'de su propio género, peculiar', C6), ('ultimatum', 'última propuesta', AC)]
    f1 = tabla(rows, x2=180, size=12, label='Latinismos frecuentes')
    rows = [('ante-, pre-', 'antes: anteponer, prever', AC), ('sub-', 'debajo: subterráneo', C2), ('super-, supra-', 'encima: superponer', C3), ('inter-', 'entre: internacional', C4),
            ('trans-', 'a través: transportar', C5), ('-cida, -cidio', '(caedo, matar): homicida', C6), ('-voro', '(voro, devorar): carnívoro', AC), ('-fero', '(fero, llevar): mamífero', C2),
            ('-cultura', '(colo, cultivar): agricultura', C3)]
    f2 = tabla(rows, x2=140, size=12, label='Prefijos y sufijos latinos')
    return [('Latinismos', f1, 'Son expresiones latinas usadas tal cual en castellano; la RAE recomienda escribirlas en cursiva y sin tilde.'),
            ('Formación de palabras', f2, 'Muchos términos científicos se forman con raíces latinas (y griegas).')]


T = dict(
    n=10, id='lexico', titulo='El léxico latino: étimos, latinismos y derivación', bloque='Léxico', saberes=['B2', 'E1'],
    objetivo='Relacionar palabras castellanas con su étimo latino, explicar latinismos, prefijos y sufijos, formar familias léxicas y reconocer la huella latina en la toponimia de la Región de Murcia.',
    flash=[
        'Étimo: palabra de la que procede otra; familia léxica: palabras de un mismo étimo (aqua → agua, acuático, acueducto).',
        'Latinismos: expresiones latinas en uso (ad hoc, in situ, motu proprio, per capita, sui generis); en cursiva y sin tilde.',
        'Prefijos: ante-, post-, sub-, super-, inter-, trans-, ex-, in- (negación o dentro), re-, co(n)-.',
        'Sufijos y raíces cultas: -cida, -voro, -fero, -cultura, -forme, -ducto; son claves en el vocabulario científico.',
        'Topónimos: Carthago Nova dio Cartagena; Lorca se identifica con Eliocroca, en la vía Augusta.',
    ],
    cero=[
        'Más del 70 % del vocabulario castellano tiene origen latino.',
        'Conocer las raíces latinas ayuda a entender palabras que nunca has visto: «vermífugo», «ignífugo».',
        'Los latinismos aparecen en la prensa, el derecho y la ciencia.',
    ],
    fondo=[
        ('Étimos y familias', r'''<p>Un <b>étimo</b> es la palabra de la que procede otra. De un mismo étimo nacen <b>familias léxicas</b> que mezclan palabras patrimoniales y cultas: <i>aqua</i> → <i>agua, aguador</i> (patrimoniales) y <i>acuático, acuario, acueducto</i> (cultas); <i>caput, capitis</i> → <i>cabeza, cabo, capítulo, capital, decapitar</i>; <i>oculus</i> → <i>ojo, ojear, ocular, oculista, binóculo</i>; <i>pater</i> → <i>padre, paterno, patria, patrimonio</i>; <i>lex, legis</i> → <i>ley, legal, legislar, leal</i>. Muchas veces la palabra culta conserva mejor el significado técnico.</p>'''),
        ('Latinismos', r'''<p>Los <b>latinismos crudos</b> son palabras o expresiones latinas que se usan sin adaptar. La Ortografía de la RAE (2010) recomienda escribirlos en <b>cursiva</b> y sin tilde (<i>curriculum vitae</i>, <i>motu proprio</i>), mientras que los adaptados llevan tilde y van en redonda (<i>currículo, memorándum, ítem, réquiem</i>). Ejemplos frecuentes: <i>ad hoc</i> (adecuado para algo concreto), <i>a priori</i>, <i>alter ego</i>, <i>casus belli</i> (motivo de guerra), <i>de facto</i>, <i>grosso modo</i> (no «a grosso modo»), <i>in extremis</i>, <i>in situ</i>, <i>ipso facto</i>, <i>lapsus</i>, <i>modus operandi</i>, <i>per capita</i>, <i>post mortem</i>, <i>quorum</i>, <i>sine die</i>, <i>statu quo</i> (preferible a «status quo» en español), <i>sui generis</i>, <i>vox populi</i>.</p>'''),
        ('Prefijos, sufijos y vocabulario científico', r'''<p>Las <b>preposiciones</b> latinas dieron prefijos: <i>ab-</i> (separación: abstraer), <i>ad-</i> (dirección: adjuntar), <i>ante-</i>, <i>circum-</i>, <i>cum- (co-, con-)</i>, <i>de-</i>, <i>ex-</i>, <i>in-</i> (dentro o negación: inmóvil), <i>inter-</i>, <i>per-</i>, <i>post-</i>, <i>prae- (pre-)</i>, <i>pro-</i>, <i>re-</i>, <i>sub-</i>, <i>super-</i>, <i>trans-</i>. Raíces verbales cultas forman términos científicos: <i>-cida</i> (de <i>caedo</i>, matar: insecticida), <i>-fugo</i> (de <i>fugo</i>, ahuyentar: febrífugo), <i>-voro</i> (de <i>voro</i>, devorar: herbívoro), <i>-fero</i> (de <i>fero</i>, llevar: mamífero), <i>-paro</i> (de <i>pario</i>, parir: ovíparo), <i>-cola</i> (de <i>colo</i>, habitar o cultivar: arborícola). La biología usa el latín en la <b>nomenclatura binomial</b> (<i>Homo sapiens</i>).</p>'''),
        ('La huella latina en la Región de Murcia', r'''<p><b>Carthago Nova</b>, fundada por los cartagineses como Qart Hadasht hacia el 227 a. C. y conquistada por Escipión en el 209 a. C., fue colonia romana con el nombre de <i>Colonia Urbs Iulia Nova Carthago</i>; su nombre dio <b>Cartagena</b>. Lorca suele identificarse con la mansión romana de <i>Eliocroca</i>, en la vía Augusta. La Región conserva <b>inscripciones latinas</b> (epigrafía) en el Museo Arqueológico de Cartagena y en el de Murcia, y los yacimientos del Teatro Romano, el Foro y el Molinete. Las minas de plata de la sierra de Cartagena eran de las más ricas del Imperio, y la ciudad exportaba el <i>garum</i>, salsa de pescado muy apreciada. El nombre <b>Murcia</b>, en cambio, procede del árabe <i>Mursiya</i>, aunque su origen último se discute.</p>
<div class="box trap"><b>Cuidado</b> Es <i>grosso modo</i>, no «a grosso modo»; y <i>motu proprio</i>, no «de motu propio».</div>'''),
    ],
    reel='l-t10-lexico', sim=('dobletes', 'Patrimonial o cultismo', 'Lee el par de palabras que salen del mismo étimo y decide cuál es la patrimonial y cuál el cultismo.'),
    ejemplos=[
        dict(t='Familia léxica', enun=r'''<p>Escribe una familia léxica de <i>aqua</i> y de <i>caput, capitis</i>, distinguiendo patrimoniales y cultas.</p>''',
             sol=r'''<p><b>aqua</b>: patrimoniales <i>agua, aguacero, aguador</i>; cultas <i>acuático, acuario, acueducto, acuífero</i>. <b>caput</b>: patrimoniales <i>cabeza, cabo, cabecera, caudillo</i>; cultas <i>capital, capítulo, decapitar, capitán</i>. Las cultas conservan <i>-qu-/-cu-</i> y <i>-p-</i>, que las patrimoniales cambiaron.</p>'''),
        dict(t='Latinismos', enun=r'''<p>Completa con un latinismo: a) El consejo escolar no pudo votar porque no había ___. b) Los peritos analizaron las pruebas ___ en el Teatro Romano. c) El delegado dimitió ___.</p>''',
             sol=r'''<p>a) <i>quorum</i> (número mínimo de miembros para que una votación sea válida). b) <i>in situ</i> (en el mismo lugar). c) <i>motu proprio</i> (por propia iniciativa).</p>'''),
        dict(t='Vocabulario científico', enun=r'''<p>Explica el significado por su origen: <i>insecticida</i>, <i>carnívoro</i>, <i>acuífero</i>, <i>ovíparo</i>.</p>''',
             sol=r'''<p><i>insecticida</i>: <i>insectum</i> + <i>caedo</i> (matar): que mata insectos. <i>carnívoro</i>: <i>caro, carnis</i> + <i>voro</i> (devorar): que se alimenta de carne. <i>acuífero</i>: <i>aqua</i> + <i>fero</i> (llevar): que contiene o lleva agua. <i>ovíparo</i>: <i>ovum</i> + <i>pario</i> (parir): que pone huevos.</p>'''),
    ],
    test=[
        dict(q='La forma correcta es…', o=[
            ('grosso modo', True, 'Sin «a».'),
            ('a grosso modo', False, 'Error frecuente.'),
            ('de grosso modo', False, 'No.'),
            ('grossus modus', False, 'No.')]),
        dict(q='-cida procede de…', o=[
            ('caedo (matar)', True, 'homicida.'),
            ('cado (caer)', False, 'No.'),
            ('cedo (ceder)', False, 'No.'),
            ('cido (cortar)', False, 'No existe así.')]),
        dict(q='Carthago Nova fue conquistada por Roma en…', o=[
            ('209 a. C.', True, 'Escipión.'),
            ('27 a. C.', False, 'Inicio del Imperio.'),
            ('146 a. C.', False, 'Destrucción de Cartago.'),
            ('711 d. C.', False, 'No.')]),
        dict(q='Una palabra culta de la familia de oculus es…', o=[
            ('oculista', True, 'Conserva -c-.'),
            ('ojo', False, 'Patrimonial.'),
            ('ojear', False, 'Patrimonial.'),
            ('ojeras', False, 'Patrimonial.')]),
    ],
    trucos=['Para explicar un término científico, separa raíces y traduce cada una.', 'Escribe los latinismos en cursiva en el examen (subrayados a mano).', 'Una familia léxica debe mezclar patrimoniales y cultas.'],
    errores=['Escribir «status quo» o «de motu propio».', 'Confundir étimo con raíz castellana.', 'Atribuir origen latino a palabras árabes (acequia, noria, alcantarilla).'],
    videos=[('vwQ01M3J-14', '¿Qué son los latinismos?', 'Bluecinante')],
    mas=r'''<p>En el <a href="https://teatroromano.cartagena.es/" rel="noopener" target="_blank">Museo del Teatro Romano de Cartagena</a> se conservan inscripciones dedicadas a Cayo y Lucio César. Busca una inscripción latina de Carthago Nova y explica qué palabras castellanas derivan de sus términos.</p>''',
)
