from svgs import *
from ._fig import tabla


def figs():
    rows = [('Sustantivo', 'nombra: playa, Lucía, alegría', AC), ('Adjetivo', 'dice cómo es: azul, tranquilo', C2), ('Determinante', 'acompaña: el, una, este, mi, dos', C3),
            ('Pronombre', 'sustituye: yo, tú, ella, nosotros', C4), ('Verbo', 'acción o estado: nadar, ser', C5)]
    f1 = tabla(rows, x2=125, size=14, label='Palabras que cambian')
    rows2 = [('Adverbio', 'cómo, dónde, cuándo: bien, aquí, hoy', AC), ('Preposición', 'a, de, en, con, por, para, sin…', C2), ('Conjunción', 'une: y, o, pero, porque', C3), ('Interjección', 'expresa emoción: ¡ay!, ¡olé!', C4)]
    f2 = tabla(rows2, x2=125, size=14, label='Palabras que no cambian')
    return [('Varían en género y número', f1, 'Los sustantivos, adjetivos, determinantes y pronombres cambian: el niño alto / las niñas altas.'),
            ('Siempre igual', f2, 'Estas palabras no cambian nunca de forma: «aquí» siempre es «aquí».')]


T = dict(
    n=6, id='clases-palabras', titulo='Las clases de palabras', bloque='Reflexión sobre la lengua', saberes=['D1'],
    objetivo='Reconocer sustantivos, adjetivos, determinantes, pronombres, adverbios, preposiciones y conjunciones, y explicar su función y si varían de forma.',
    flash=[
        'Sustantivo: nombra. Puede ser común o propio, concreto o abstracto.',
        'Adjetivo: dice cómo es el sustantivo y concuerda con él.',
        'Determinantes: artículos, demostrativos, posesivos, numerales, indefinidos.',
        'Pronombre: ocupa el lugar del sustantivo.',
        'Invariables: adverbio, preposición, conjunción, interjección.',
    ],
    cero=[
        'En «Mi hermana pequeña juega aquí», cada palabra tiene un papel.',
        'Si cambias «niño» por «niñas», también cambian las palabras de alrededor.',
        'Las preposiciones son palabras cortas que unen: «de», «con», «para».',
    ],
    fondo=[
        ('Sustantivo y adjetivo', r'''<p>El <b>sustantivo</b> nombra personas, animales, cosas o ideas. Es <b>propio</b> si nombra a uno concreto (Cartagena, Ana) y va en mayúscula; <b>común</b> si nombra a cualquiera (ciudad, niña). Es <b>abstracto</b> si nombra algo que no se ve ni se toca (alegría).</p>
<p>El <b>adjetivo</b> dice cómo es el sustantivo y concuerda con él en género y número: <i>barco blanco, barcas blancas</i>.</p>'''),
        ('Determinantes', r'''<p>Van delante del sustantivo y lo concretan:</p>
<ul><li><b>Artículos</b>: el, la, los, las, un, una, unos, unas.</li><li><b>Demostrativos</b> (distancia): este, ese, aquel.</li><li><b>Posesivos</b> (de quién): mi, tu, su, nuestro.</li><li><b>Numerales</b>: dos, tercero.</li><li><b>Indefinidos</b>: algún, varios, muchos.</li></ul>'''),
        ('Pronombres', r'''<p>El <b>pronombre personal</b> sustituye al sustantivo para no repetirlo: «Lucía vino. <b>Ella</b> trajo la pelota».</p>
<p>Son yo, tú, él, ella, usted, nosotros, nosotras, vosotros, vosotras, ellos, ellas, ustedes, y también me, te, lo, la, le, nos, os, los, las, les.</p>
<div class="box trap"><b>Cuidado</b> «Este libro» (determinante, va con el sustantivo) y «Quiero este» (pronombre, va solo).</div>'''),
        ('Palabras invariables', r'''<ul><li><b>Adverbio</b>: dice cómo, dónde, cuándo o cuánto: <i>bien, cerca, mañana, mucho</i>. Muchos acaban en <b>-mente</b>: <i>rápidamente</i>.</li><li><b>Preposición</b>: a, ante, bajo, con, contra, de, desde, en, entre, hacia, hasta, para, por, según, sin, sobre, tras.</li><li><b>Conjunción</b>: une palabras u oraciones: y, e, ni, o, u, pero, porque.</li><li><b>Interjección</b>: expresa emociones: ¡ay!, ¡bravo!</li></ul>'''),
    ],
    reel='l5p-t6-palabras', sim=('clases', '¿Qué clase de palabra es?', 'Mira la palabra en negrita dentro de la oración y elige su clase.'),
    ejemplos=[
        dict(t='Analizar', enun='Clasifica las palabras de «Mi perro corre muy rápido».',
             sol='<p>Mi: determinante posesivo. perro: sustantivo común. corre: verbo. muy: adverbio. rápido: adverbio (dice cómo corre).</p><p class="sol-ok">Det. · sust. · verbo · adv. · adv.</p>'),
        dict(t='Concordancia', enun='Pasa a plural: «La gaviota blanca vuela sobre el puerto».',
             sol='<p>Cambian determinante, sustantivo, adjetivo y verbo.</p><p class="sol-ok">«Las gaviotas blancas vuelan sobre el puerto».</p>'),
        dict(t='Pronombres', enun='Evita la repetición: «Pedro tiene una bici. Pedro usa la bici cada día».',
             sol='<p>Sustituye por pronombres.</p><p class="sol-ok">«Pedro tiene una bici. Él la usa cada día».</p>'),
    ],
    test=[
        dict(q='En «La alegría de Ana», «alegría» es un sustantivo…', o=[
            ('abstracto', True, 'No se ve ni se toca.'),
            ('propio', False, 'Ana es el propio.'),
            ('concreto', False, 'No se puede tocar.'),
            ('adjetivo', False, 'Es un sustantivo.')]),
        dict(q='En «Aquel faro es antiguo», «aquel» es…', o=[
            ('determinante demostrativo', True, 'Acompaña a «faro» e indica distancia.'),
            ('pronombre', False, 'Va con un sustantivo.'),
            ('adjetivo', False, 'No dice cómo es.'),
            ('adverbio', False, 'No.')]),
        dict(q='¿Cuál es una preposición?', o=[
            ('hacia', True, 'Está en la lista de preposiciones.'),
            ('rápido', False, 'Es adjetivo o adverbio.'),
            ('pero', False, 'Es una conjunción.'),
            ('nosotros', False, 'Es un pronombre.')]),
        dict(q='En «Llegó tarde», «tarde» es…', o=[
            ('un adverbio de tiempo', True, 'Dice cuándo llegó.'),
            ('un sustantivo', False, 'Aquí no nombra la parte del día.'),
            ('un verbo', False, 'No.'),
            ('una conjunción', False, 'No.')]),
    ],
    trucos=['Si puedes poner «el/la» delante, probablemente es un sustantivo.', 'Si puedes cambiarlo a femenino y plural, no es adverbio.'],
    errores=['Confundir determinante y pronombre.', 'Pensar que todos los adverbios acaban en -mente.', 'Olvidar la mayúscula en los sustantivos propios.'],
    videos=[('59zlV_wZ1fM', 'Tipos de palabras o categorías gramaticales', 'José Luis Usero')],
    mas=r'''<p>Juega en familia a «Palabras encadenadas» pero diciendo la clase de cada palabra. En ESO aprenderás la función de cada palabra dentro de la oración.</p>''',
)
