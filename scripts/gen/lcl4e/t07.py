from svgs import *
from ._fig import tabla


def figs():
    rows = [('Copulativas', 'y, e, ni: Estudia y trabaja', AC), ('Disyuntivas', 'o, u: ¿Vienes o te quedas?', C2), ('Adversativas', 'pero, sino, mas: Es caro, pero bueno', C3),
            ('Explicativas', 'es decir, o sea', C4), ('Yuxtapuestas', 'sin nexo, con signos: Llegué, vi, vencí', C6)]
    f1 = tabla(rows, x2=120, size=12.5, label='Coordinación y yuxtaposición')
    rows2 = [('Sujeto', 'Me gusta [que cantes]', AC), ('CD', 'Dijo [que vendría]', C2), ('Atributo', 'El problema es [que no estudias]', C3),
             ('C. Régimen', 'Se olvidó [de que había examen]', C4), ('CN', 'La idea [de que vengas]', C5), ('Interrogativa indirecta', 'No sé [si iré]', C6)]
    f2 = tabla(rows2, x2=175, size=12.5, label='Subordinadas sustantivas y sus funciones')
    return [('Coordinación', f1, 'Las coordinadas están al mismo nivel; ninguna depende de la otra.'),
            ('Sustantivas', f2, 'Se pueden sustituir por «eso» o «algo» y hacen las funciones de un sustantivo.')]


T = dict(
    n=7, id='compuesta', titulo='La oración compuesta: coordinación y sustantivas', bloque='Reflexión sobre la lengua', saberes=['D3'],
    objetivo='Distinguir oraciones simples y compuestas, analizar la coordinación y la yuxtaposición, y reconocer las subordinadas sustantivas y su función.',
    flash=[
        'Oración compuesta: dos o más verbos conjugados.',
        'Coordinadas: copulativas, disyuntivas, adversativas y explicativas. Yuxtapuestas: sin nexo.',
        'Sustantivas: se sustituyen por «eso»; nexos que, si, interrogativos.',
        'Funciones: sujeto, CD, atributo, C. Régimen, CN, CAdj.',
        'Estilo indirecto: «Dijo que vendría» (sustantiva de CD).',
    ],
    cero=[
        'Cuando hay más de un verbo conjugado, hay más de una oración dentro.',
        'Pueden ir al mismo nivel (coordinación) o una dentro de otra (subordinación).',
        'Las sustantivas funcionan como un sustantivo dentro de la principal.',
    ],
    fondo=[
        ('Coordinación y yuxtaposición', r'''<p>Las <b>coordinadas</b> se unen con un nexo y son independientes: <b>copulativas</b> (y, e, ni), <b>disyuntivas</b> (o, u), <b>adversativas</b> (pero, sino, mas, sin embargo), <b>explicativas</b> (es decir, o sea). Las <b>yuxtapuestas</b> se unen sin nexo, con coma, punto y coma o dos puntos: «Hace calor; vamos a la playa».</p>'''),
        ('Subordinadas sustantivas', r'''<p>Una oración hace la función de un sustantivo dentro de otra. Prueba: sustitúyela por «eso». «Quiero [que vengas]» → «Quiero eso» (CD). Nexos: <i>que</i>, <i>si</i> y los interrogativos (<i>qué, quién, cómo, dónde, cuándo</i>): «No sé [dónde vive]». También hay sustantivas de infinitivo: «Me gusta [nadar en Calblanque]» (sujeto).</p>'''),
        ('Cómo analizar', r'''<p>1) Cuenta los verbos y marca los nexos. 2) Separa las proposiciones con corchetes. 3) Si son independientes, clasifica la coordinación. 4) Si una depende de otra, sustitúyela por «eso» y averigua su función. 5) Analiza cada proposición por dentro.</p>
<div class="box trap"><b>Cuidado</b> En «Dijo que vendría», «que» es conjunción (no tiene función); en «El libro que leí», es relativo.</div>'''),
    ],
    reel='l4-t7-compuesta', sim=('sustantivas', 'Subordinadas sustantivas', 'Elige una oración: verás la subordinada, la prueba de sustitución y su función.'),
    ejemplos=[
        dict(t='Coordinación', enun='Clasifica: «No ha llovido, pero el pantano tiene agua».',
             sol='<p>Dos proposiciones unidas por «pero».</p><p class="sol-ok">Coordinada adversativa.</p>'),
        dict(t='Sustantiva', enun='Analiza: «Me preocupa que no duermas bien».',
             sol='<p>«que no duermas bien» → «eso me preocupa»: concuerda con el verbo.</p><p class="sol-ok">Sustantiva de sujeto.</p>'),
        dict(t='Interrogativa indirecta', enun='Analiza: «Pregúntale cuándo sale el autobús a Mazarrón».',
             sol='<p>«cuándo sale el autobús a Mazarrón» → «pregúntale eso»: CD.</p><p class="sol-ok">Sustantiva de CD (interrogativa indirecta).</p>'),
    ],
    test=[
        dict(q='«Llegué tarde: había atasco» es una oración…', o=[
            ('yuxtapuesta', True, 'Sin nexo, con dos puntos.'),
            ('coordinada copulativa', False, 'No hay «y».'),
            ('simple', False, 'Tiene dos verbos.'),
            ('subordinada', False, 'No hay dependencia gramatical marcada.')]),
        dict(q='En «Espero que apruebes», la subordinada es…', o=[
            ('sustantiva de CD', True, 'Espero eso.'),
            ('sustantiva de sujeto', False, 'El sujeto es «yo».'),
            ('de relativo', False, '«que» no tiene antecedente.'),
            ('adverbial', False, 'No.')]),
        dict(q='«Ni estudia ni trabaja» es coordinada…', o=[
            ('copulativa', True, '«ni» suma negaciones.'),
            ('disyuntiva', False, 'No hay alternativa.'),
            ('adversativa', False, 'No.'),
            ('explicativa', False, 'No.')]),
        dict(q='En «No sé si vendrá», «si» introduce…', o=[
            ('una interrogativa indirecta', True, 'No sé eso.'),
            ('una condicional', False, 'No expresa condición.'),
            ('una de relativo', False, 'No.'),
            ('una coordinada', False, 'No.')]),
    ],
    trucos=['Corchetes para cada proposición antes de nada.', 'La prueba de «eso» es la llave de las sustantivas.', 'Si hay verbo de habla o pensamiento, busca una sustantiva de CD.'],
    errores=['Confundir el «que» conjunción con el relativo.', 'Olvidar analizar la principal.', 'Considerar simple una oración con dos verbos.'],
    videos=[('XVjDEfjy9ic', 'Funciones de las oraciones subordinadas sustantivas', 'Susi Profe')],
    mas=r'''<p>Pasa a estilo indirecto un diálogo de una serie o de un cómic: verás cuántas sustantivas de CD aparecen y cómo cambian los tiempos y los pronombres.</p>''',
)
