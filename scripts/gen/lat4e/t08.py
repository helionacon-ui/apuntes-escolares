from svgs import *
from ._fig import flujo, tabla


def figs():
    f1 = flujo([('1. Verbo', ['busca la forma', 'personal'], AC), ('2. Sujeto', ['nominativo que', 'concuerda'], C2), ('3. Complementos', ['acusativo, dativo,', 'ablativo…'], C4),
                ('4. Ordenar', ['frase natural', 'en castellano'], C5)], label='Método para traducir', bw=100)
    rows = [('et, -que, atque', 'copulativas: y', AC), ('sed, autem', 'adversativas: pero', C2), ('aut, vel', 'disyuntivas: o', C4),
            ('nam, enim', 'explicativas: pues', C5), ('itaque, ergo', 'consecutivas: así pues', C6)]
    f2 = tabla(rows, x2=130, size=12.5, label='Conjunciones coordinantes')
    return [('Método', f1, 'Primero el verbo, después el sujeto y los complementos.'),
            ('Coordinación', f2, '-que se escribe pegada a la segunda palabra: senatus populusque.')]


T = dict(
    n=8, id='traduccion', titulo='Traducir oraciones simples y coordinadas', bloque='El texto latino', saberes=['A5', 'A6'],
    objetivo='Aplicar un método de traducción, analizar la oración simple (sujeto, predicado y complementos) y traducir oraciones coordinadas con las conjunciones más frecuentes.',
    flash=[
        'Paso 1: busca el verbo. Paso 2: el sujeto en nominativo que concuerde.',
        'Paso 3: complementos según el caso. Paso 4: reordena en castellano.',
        'Copulativas: et, -que, atque. Adversativas: sed, autem.',
        'Disyuntivas: aut, vel. Explicativas: nam, enim.',
        'Usa el diccionario: el enunciado te dice qué buscar.',
    ],
    cero=[
        'Traducir no es sustituir palabra por palabra.',
        'Se analiza la oración y luego se escribe en buen castellano.',
        'Un método ordenado evita casi todos los errores.',
    ],
    fondo=[
        ('El método', r'''<p>1) Localiza el <b>verbo</b> (forma personal) y sepáralo de los demás si hay varios. 2) Busca el <b>sujeto</b>: un nominativo que concuerde en número con el verbo. Si no hay, está implícito en la desinencia. 3) Identifica los <b>complementos</b> según su caso: acusativo (CD), dativo (CI), ablativo (circunstancial), genitivo (complemento del nombre). 4) <b>Ordena</b> en castellano natural.</p>'''),
        ('Oraciones coordinadas', r'''<p>Dos oraciones del mismo nivel se unen con conjunciones: <i>et</i> (y), <i>sed</i> (pero), <i>aut</i> (o), <i>nam</i> (pues). La enclítica <b>-que</b> se pega a la segunda palabra: <i>Senatus Populusque Romanus</i> (SPQR) = «el Senado y el Pueblo Romano». <i>Autem</i> y <i>enim</i> van en segunda posición: <i>Ego autem…</i> («yo, en cambio…»).</p>'''),
        ('El diccionario', r'''<p>Busca los sustantivos por el nominativo singular y los verbos por la 1.ª persona del presente. Elige el significado que tenga sentido en el texto. Una traducción adecuada respeta el sentido y suena natural en castellano.</p>
<div class="box trap"><b>Cuidado</b> Si una oración tiene dos verbos, tiene dos oraciones: busca la conjunción que las une.</div>'''),
    ],
    reel='la4-t8-traduccion', sim=('traduce', 'Traductor guiado', 'Analiza paso a paso una oración latina: verbo, sujeto, complementos y traducción final.'),
    ejemplos=[
        dict(t='Simple', enun='Traduce: Romani in Hispania multas urbes aedificaverunt.',
             sol='<p>Verbo <i>aedificaverunt</i> (perfecto: construyeron). Sujeto <i>Romani</i>. CD <i>multas urbes</i>. CC lugar <i>in Hispania</i>. «Los romanos construyeron muchas ciudades en Hispania.»</p><p class="sol-ok">Método completo.</p>'),
        dict(t='Coordinada', enun='Traduce: Puellae cantant et pueri saltant, sed magister dormit.',
             sol='<p>Tres verbos: tres oraciones. «Las niñas cantan y los niños bailan, pero el maestro duerme.»</p><p class="sol-ok">et copulativa, sed adversativa.</p>'),
        dict(t='-que', enun='Traduce: Marcus Iuliaque ad forum ambulant.',
             sol='<p>«Marco y Julia pasean hacia el foro.» <i>-que</i> = «y», unida a <i>Iulia</i>.</p><p class="sol-ok">Sujeto múltiple: verbo en plural.</p>'),
    ],
    test=[
        dict(q='El primer paso para traducir es…', o=[
            ('localizar el verbo', True, 'Organiza la oración.'),
            ('traducir la primera palabra', False, 'El orden latino es libre.'),
            ('buscar todo en el diccionario', False, 'Primero analiza.'),
            ('buscar el adjetivo', False, 'No.')]),
        dict(q='«-que» significa…', o=[
            ('y', True, 'Copulativa enclítica.'),
            ('pero', False, 'Sed.'),
            ('o', False, 'Aut.'),
            ('que (relativo)', False, 'Es qui, quae, quod.')]),
        dict(q='«Sed» es una conjunción…', o=[
            ('adversativa', True, 'Pero.'),
            ('copulativa', False, 'Et.'),
            ('disyuntiva', False, 'Aut.'),
            ('explicativa', False, 'Nam.')]),
        dict(q='Si el verbo está en plural y no hay nominativo plural…', o=[
            ('el sujeto está implícito o es múltiple', True, 'Revisa -que, et.'),
            ('el sujeto es un acusativo', False, 'Nunca.'),
            ('la oración está mal', False, 'No necesariamente.'),
            ('el sujeto es un ablativo', False, 'No.')]),
    ],
    trucos=['Rodea los verbos antes de empezar.', 'Sujeto = nominativo que concuerda.', '-que: busca la palabra a la que va pegada.'],
    errores=['Traducir palabra a palabra en orden latino.', 'Tomar un acusativo neutro como sujeto sin comprobar.', 'Olvidar que el sujeto puede estar implícito.'],
    videos=[('2OexRiv0miI', 'Paso a paso: cómo traducir latín (con análisis morfosintáctico)', 'Paco Álvarez philologus')],
    mas=r'''<p>Busca la inscripción SPQR en fotos de Roma y explica su significado palabra a palabra.</p>''',
)
