from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('1. Lee', ['en voz alta,', 'entera'], MU), ('2. Verbo', ['persona, número', 'y tiempo'], C4), ('3. Sujeto', ['nominativo que', 'concuerde'], AC),
                ('4. Resto', ['CD, CI, CN,', 'circunstanciales'], C3), ('5. Traduce', ['orden castellano', 'y revisa'], C6)], 'Método de traducción', bw=94, gap=16, h=62, size=11)
    rows = [('Copulativas', 'et, -que, atque/ac «y»; nec/neque «y no, ni»', AC), ('Disyuntivas', 'aut, vel, -ve «o»', C2), ('Adversativas', 'sed «pero», autem «pero, en cambio» (2.º lugar)', C4),
            ('Causales', 'nam, enim «pues» (enim en 2.º lugar)', C3), ('Ilativas', 'ergo, igitur, itaque «así pues, por tanto»', C5), ('Orden latino', 'sujeto … complementos … verbo al final', MU)]
    f2 = tabla(rows, x2=120, size=12, label='Conjunciones coordinantes')
    return [('Método de traducción', f1, 'Si hay varias oraciones, sepáralas primero por los verbos conjugados y las conjunciones, y traduce cada una.'),
            ('Coordinación', f2, '-que se pega a la segunda palabra: Senatus Populusque Romanus = «el Senado y el Pueblo Romano» (SPQR).')]


T = dict(
    n=8, id='sintaxis', titulo='La oración simple y compuesta: método de traducción', bloque='Sintaxis y traducción', saberes=['A5', 'A6'],
    objetivo='Aplicar un método ordenado para traducir: localizar verbos, separar oraciones, identificar el sujeto y los complementos por su caso, reconocer la coordinación y usar el diccionario con eficacia.',
    flash=[
        'Primero el verbo: da la persona y el número del sujeto.',
        'Sujeto en nominativo y concordando en número con el verbo; puede estar omitido.',
        'Orden habitual: sujeto – complementos – verbo. En castellano reordenamos.',
        'Coordinación: et, -que, atque; sed, autem; aut; nam, enim; itaque, igitur.',
        'Diccionario: busca por el enunciado (nominativo singular, 1.ª persona del presente), no por la forma del texto.',
    ],
    cero=[
        'Traducir no es adivinar: es aplicar unos pasos siempre en el mismo orden.',
        'Lo primero es encontrar el verbo y luego quién hace la acción.',
        'El diccionario es una herramienta: hay que saber buscar en él.',
    ],
    fondo=[
        ('La oración simple', r'''<p>Una oración tiene un <b>verbo conjugado</b>. Las oraciones pueden ser <b>atributivas</b> (con sum: sujeto y atributo en nominativo) o <b>predicativas</b>: <b>transitivas</b> (con CD en acusativo: <i>Romani urbem expugnant</i>) o <b>intransitivas</b> (sin CD: <i>Puellae ambulant</i>). El latín no tiene artículo: <i>puella</i> puede ser «la niña» o «una niña» según el contexto. El orden de palabras es libre, aunque lo normal es sujeto al principio y verbo al final; el orden castellano es sujeto, verbo, complementos.</p>'''),
        ('Paso a paso', r'''<p>1) <b>Lee</b> la oración entera y fíjate en la puntuación. 2) Localiza los <b>verbos conjugados</b>: habrá tantas oraciones como verbos. 3) Para cada verbo, busca el <b>sujeto</b> en nominativo que concuerde en número (si no lo hay, está implícito: «él, ella»). 4) Busca el <b>CD</b> en acusativo si el verbo es transitivo, el <b>CI</b> en dativo, los <b>genitivos</b> (pegados a un sustantivo) y los <b>ablativos</b> y preposiciones (circunstanciales). 5) Une los adjetivos con sus sustantivos. 6) <b>Traduce</b> en orden castellano y relee: el resultado debe tener sentido.</p>
<div class="box trap"><b>Cuidado</b> No traduzcas palabra por palabra en el orden latino: «De los romanos las ciudades grandes eran» suena mal. Reordena: «Las ciudades de los romanos eran grandes».</div>'''),
        ('La coordinación', r'''<p>Dos oraciones o palabras del mismo nivel se unen con <b>conjunciones coordinantes</b>: copulativas (<i>et, atque, ac</i>, y el enclítico <b>-que</b>, que se pega a la segunda palabra: <i>pueri puellaeque</i> «los niños y las niñas»; <i>nec/neque</i> «y no»), disyuntivas (<i>aut, vel</i>), adversativas (<i>sed</i>; <i>autem</i>, que va en segundo lugar), causales (<i>nam</i>; <i>enim</i>, en segundo lugar) e ilativas (<i>itaque, igitur, ergo</i>). Cuando hay coordinación, a menudo un elemento se omite en la segunda oración porque ya estaba en la primera.</p>'''),
        ('Usar el diccionario', r'''<p>Antes de buscar, hay que «quitar la terminación» y pensar en el <b>enunciado</b>: si en el texto aparece <i>militibus</i>, se busca <i>miles, militis</i>; si aparece <i>rexerunt</i>, se busca <i>rego</i>. El diccionario da el enunciado, el género, las acepciones y a veces el régimen (qué caso pide el verbo). Elige la acepción que encaja en el contexto, no la primera. Las palabras pequeñas (adverbios, preposiciones, conjunciones) conviene aprenderlas de memoria: son las más frecuentes.</p>'''),
    ],
    reel='lat1-t8-sintaxis', sim=('traduce', 'Traducción guiada', 'Elige una oración y ve desvelando los pasos: verbo, sujeto, complementos y traducción final. Intenta cada paso antes de pulsar.'),
    ejemplos=[
        dict(t='Oración coordinada', enun=r'''<p>Traduce: <i>Galli fortiter pugnabant, sed Romani oppidum expugnaverunt.</i></p>''',
             sol=r'''<p>Dos verbos: <i>pugnabant</i> (imperfecto) y <i>expugnaverunt</i> (perfecto), unidos por <i>sed</i>. 1.ª: sujeto <i>Galli</i>; <i>fortiter</i> adverbio. 2.ª: sujeto <i>Romani</i>, CD <i>oppidum</i>. → «<b>Los galos luchaban valientemente, pero los romanos tomaron la ciudad</b>».</p>'''),
        dict(t='Con -que', enun=r'''<p>Traduce: <i>Senatus populusque Romanus Scipionem laudavit.</i></p>''',
             sol=r'''<p>Sujeto doble: <i>senatus</i> (4.ª) y <i>populus</i>, unidos por <i>-que</i>; <i>Romanus</i> concuerda con los dos. CD <i>Scipionem</i> (Ac de Scipio, -onis). Verbo singular porque el sujeto se siente como una unidad. → «<b>El senado y el pueblo romano alabaron a Escipión</b>».</p>'''),
        dict(t='Sujeto omitido', enun=r'''<p>Traduce: <i>Hannibal in Italiam venit; multas victorias reportavit, sed Romam non cepit.</i></p>''',
             sol=r'''<p>Tres verbos, mismo sujeto (Hannibal), omitido en la 2.ª y la 3.ª. <i>in Italiam</i>: dirección. <i>multas victorias</i>: CD. <i>Romam</i>: CD (aquí no es lugar). → «<b>Aníbal llegó a Italia; consiguió muchas victorias, pero no tomó Roma</b>».</p>'''),
    ],
    test=[
        dict(q='¿Por dónde conviene empezar a traducir una oración?', o=[
            ('Por el verbo conjugado', True, 'Da la persona, el número y el tiempo.'),
            ('Por la primera palabra', False, 'El orden latino es libre.'),
            ('Por la palabra más larga', False, 'No.'),
            ('Por el diccionario, palabra a palabra', False, 'Primero analiza.')]),
        dict(q='«Pueri puellaeque» significa…', o=[
            ('«los niños y las niñas»', True, '-que = y, pegado a la segunda.'),
            ('«los niños que las niñas»', False, '-que no es relativo.'),
            ('«los niños de las niñas»', False, 'No.'),
            ('«o los niños o las niñas»', False, 'No.')]),
        dict(q='Si un verbo está en 3.ª persona del plural y no hay nominativo plural, el sujeto…', o=[
            ('Está omitido: «ellos/ellas»', True, 'Va implícito en el verbo.'),
            ('Es el acusativo', False, 'No.'),
            ('No existe', False, 'Siempre hay sujeto, aunque omitido.'),
            ('Es el dativo', False, 'No.')]),
        dict(q='Para buscar «militibus» en el diccionario hay que buscar…', o=[
            ('miles', True, 'El nominativo del enunciado.'),
            ('militibus', False, 'No viene así.'),
            ('milit', False, 'No.'),
            ('militia', False, 'Es otra palabra.')]),
    ],
    trucos=['Subraya los verbos y marca los nominativos antes de escribir nada.', 'Rodea las preposiciones y su caso: forman bloques que se traducen juntos.', 'Relee tu traducción en voz alta: si no suena a castellano, reordena.'],
    errores=['Traducir en el orden latino.', 'Elegir siempre la primera acepción del diccionario.', 'Olvidar el sujeto omitido.'],
    videos=[('2OexRiv0miI', 'Paso a paso: cómo traducir latín (con análisis morfosintáctico)', 'Paco Álvarez philologus')],
    mas=r'''<p>Prueba con textos latinos adaptados de nivel inicial, como las fábulas de Fedro en versiones escolares. Empieza por oraciones de una línea y llega a un párrafo.</p>''',
)
