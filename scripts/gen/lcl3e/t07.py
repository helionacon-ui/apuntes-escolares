from svgs import *
from ._fig import tabla


def figs():
    rows = [('Copulativas', 'y, e, ni: Estudia y trabaja', AC), ('Disyuntivas', 'o, u: ¿Vienes o te quedas?', C2), ('Adversativas', 'pero, sino, mas: Es caro, pero bueno', C3),
            ('Explicativas', 'es decir, o sea: Es ovíparo, es decir, pone huevos', C4), ('Yuxtapuestas', 'sin nexo, con signos: Llegué, vi, vencí', C6)]
    f1 = tabla(rows, x2=120, size=12.5, label='Coordinación y yuxtaposición')
    rows = [('Sustantivas', 'Quiero [que vengas] → CD', AC), ('De relativo', 'El libro [que leí] → CN', C2),
            ('Adverbiales', 'tiempo, lugar, modo, causa, fin…', C4), ('Construcciones', 'condición, concesión, consecuencia', C6)]
    f2 = tabla(rows, x2=130, size=12.5, label='Tipos de subordinadas')
    return [('Coordinación', f1, 'Las coordinadas están al mismo nivel; ninguna depende de la otra.'),
            ('Subordinación', f2, 'La subordinada cumple una función dentro de la principal.')]


T = dict(
    n=7, id='compuesta', titulo='La oración compuesta', bloque='Reflexión sobre la lengua', saberes=['D4'],
    objetivo='Distinguir oraciones simples y compuestas, reconocer la coordinación, la yuxtaposición y la subordinación, y analizar subordinadas sustantivas, de relativo y adverbiales sencillas.',
    flash=[
        'Oración compuesta: dos o más verbos conjugados (o formas no personales con valor oracional).',
        'Coordinadas: copulativas, disyuntivas, adversativas, explicativas. Yuxtapuestas: sin nexo.',
        'Sustantivas: se sustituyen por «eso» y hacen de S, CD, Atributo, CRég, CN…',
        'De relativo: el relativo (que, quien, el cual, cuyo, donde) tiene función en la subordinada.',
        'Adverbiales: tiempo, lugar, modo, causa, finalidad, condición, concesión, consecuencia, comparación.',
    ],
    cero=[
        'Si hay dos verbos conjugados, normalmente hay dos oraciones.',
        'Se pueden unir en pie de igualdad o una dentro de otra.',
        'Los nexos (y, pero, que, porque, si…) son la pista para clasificarlas.',
    ],
    fondo=[
        ('Coordinación y yuxtaposición', r'''<p>Las oraciones <b>coordinadas</b> son sintácticamente independientes y se unen con un nexo: <b>copulativas</b> (suman: y, e, ni), <b>disyuntivas</b> (eligen: o, u), <b>adversativas</b> (oponen: pero, sino, mas, sin embargo) y <b>explicativas</b> (aclaran: es decir, o sea). Las <b>yuxtapuestas</b> se unen sin nexo, con coma, punto y coma o dos puntos: «Hacía calor: fuimos a la playa».</p>'''),
        ('Subordinadas sustantivas', r'''<p>Equivalen a un sustantivo y pueden sustituirse por «eso»: «Me alegra [que vengas]» (sujeto), «Dijo [que llovería]» (CD), «Me acuerdo [de que lo prometiste]» (CRég), «Tengo miedo [de que se caiga]» (CN). Nexos: <i>que</i>, <i>si</i> (interrogativas indirectas) y pronombres interrogativos: «No sé [quién vendrá]». También pueden ir en infinitivo: «Me gusta [leer]».</p>'''),
        ('Subordinadas de relativo', r'''<p>Complementan a un sustantivo (antecedente) como un adjetivo: «La chica [que conocí en Murcia] es actriz». El relativo tiene doble papel: enlaza y cumple una función dentro de la subordinada (aquí, «que» = a la cual, CD de «conocí»). Pueden ser <b>especificativas</b> (sin comas, restringen) o <b>explicativas</b> (entre comas, añaden información). Sin antecedente se sustantivan: «Quien lo sepa, que hable».</p>'''),
        ('Subordinadas adverbiales', r'''<p>Expresan circunstancias: <b>tiempo</b> (cuando llegues), <b>lugar</b> (donde quieras), <b>modo</b> (como te dije), <b>causa</b> (porque llovía), <b>finalidad</b> (para que aprendas), <b>condición</b> (si estudias, aprobarás), <b>concesión</b> (aunque llueva, iré), <b>consecuencia</b> (pienso, luego existo; tan cansado que se durmió) y <b>comparación</b> (más alto que su padre). Las cinco últimas se llaman hoy a menudo <b>construcciones</b>.</p>
<div class="box trap"><b>Cuidado</b> «Que» puede ser conjunción (sustantivas: no tiene función) o pronombre relativo (sí la tiene, y equivale a «el cual»).</div>'''),
    ],
    reel='l3-t7-compuesta', sim=('nexos', 'Clasificador de nexos', 'Escribe o elige un nexo y verás qué tipo de oración introduce, con un ejemplo y una prueba para comprobarlo.'),
    ejemplos=[
        dict(t='Coordinadas', enun='Clasifica: a) «No estudia, sino que trabaja». b) «Llovía; nos quedamos en casa». c) «¿Estudias o trabajas?».',
             sol=r'''<p class="sol-ok">a) coordinadas adversativas (exclusivas: «sino que» corrige); b) yuxtapuestas; c) coordinadas disyuntivas.</p>'''),
        dict(t='Sustantiva', enun='Analiza la subordinada en: «Mis padres esperan que apruebe todo».',
             sol=r'''<p>«que apruebe todo» → «Mis padres lo esperan»: CD. «Que»: conjunción sin función; dentro, sujeto omitido (yo), verbo «apruebe», CD «todo».</p><p class="sol-ok">Subordinada sustantiva de CD.</p>'''),
        dict(t='Relativo', enun='Analiza: «El barco que vimos en el puerto venía de Italia».',
             sol=r'''<p>Antecedente: «el barco». «que» = el cual, CD de «vimos» (vimos el barco). Sujeto omitido: nosotros. CCL: en el puerto.</p><p class="sol-ok">Subordinada de relativo especificativa, CN de «barco».</p>'''),
    ],
    test=[
        dict(q='«Aunque está cansado, sigue estudiando» es una subordinada…', o=[('concesiva', True, 'Aunque = a pesar de que.'), ('causal', False, 'No.'), ('adversativa coordinada', False, '«Aunque» subordina.'), ('final', False, 'No.')]),
        dict(q='En «Sé que vendrás», la subordinada es…', o=[('sustantiva de CD', True, 'Lo sé.'), ('de relativo', False, '«Que» no tiene antecedente.'), ('causal', False, 'No.'), ('sujeto', False, 'El sujeto es «yo».')]),
        dict(q='Las oraciones yuxtapuestas se unen…', o=[('sin nexo, con signos de puntuación', True, 'Coma, punto y coma, dos puntos.'), ('con «y»', False, 'Copulativa.'), ('con «que»', False, 'No.'), ('con «pero»', False, 'Adversativa.')]),
        dict(q='«Cuyo» es…', o=[('un determinante relativo posesivo', True, 'Concuerda con lo poseído.'), ('una conjunción', False, 'No.'), ('un adverbio', False, 'No.'), ('un pronombre personal', False, 'No.')]),
    ],
    trucos=['Cuenta los verbos y marca los nexos.', 'Sustituye por «eso» (sustantiva), «el cual» (relativo) o un adverbio (adverbial).', 'Analiza primero la principal y luego cada subordinada por dentro.'],
    errores=['Confundir «que» relativo con «que» conjunción.', 'Olvidar la función del relativo.', 'Clasificar «aunque» como adversativa.'],
    videos=[('gAIRO1kusAw', 'La oración subordinada sustantiva', 'LenGuay')],
    mas=r'''<p>Coge un párrafo de un artículo de opinión, subraya los verbos y clasifica todas sus oraciones. Verás que la prensa abusa poco de la subordinación larga: busca por qué.</p>''',
)
