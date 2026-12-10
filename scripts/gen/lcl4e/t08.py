from svgs import *
from ._fig import tabla


def figs():
    rows = [('que', 'El libro [que me prestaste]', AC), ('quien / quienes', 'La chica [con quien hablé]', C2), ('el cual…', 'La razón [por la cual vine]', C3),
            ('cuyo', 'El autor [cuya novela leí]', C4), ('donde, cuando, como', 'El pueblo [donde nací]', C5), ('Sin antecedente', '[Quien quiera] que venga', C6)]
    f1 = tabla(rows, x2=150, size=12.5, label='Subordinadas de relativo')
    rows2 = [('Tiempo', 'cuando, mientras, en cuanto', AC), ('Lugar', 'donde', C2), ('Modo', 'como, según', C3), ('Causa', 'porque, ya que, puesto que', C4),
             ('Finalidad', 'para que, a fin de que', C5), ('Condición', 'si, siempre que, con tal de que', C6), ('Concesión', 'aunque, a pesar de que', MU), ('Consecuencia', 'así que, tan… que', FG)]
    f2 = tabla(rows2, x2=120, size=12, label='Subordinadas adverbiales: nexos')
    return [('De relativo', f1, 'El relativo sustituye al antecedente y tiene una función dentro de la subordinada.'),
            ('Adverbiales', f2, 'Expresan circunstancias o relaciones lógicas con la principal.')]


T = dict(
    n=8, id='relativo-adverbiales', titulo='Subordinadas de relativo y adverbiales', bloque='Reflexión sobre la lengua', saberes=['D3'],
    objetivo='Reconocer las subordinadas de relativo (con y sin antecedente, especificativas y explicativas), las adverbiales y sus nexos, y usarlas para escribir con precisión.',
    flash=[
        'De relativo: complementan a un antecedente (función de adjetivo, CN).',
        'El relativo tiene función dentro de la subordinada: «El libro [que leí]» → que = CD.',
        'Especificativas (sin comas) y explicativas (entre comas).',
        'Adverbiales: tiempo, lugar, modo, causa, finalidad, condición, concesión, consecuencia, comparación.',
        'Sustitución: tiempo → entonces; lugar → allí; modo → así.',
    ],
    cero=[
        'Algunas oraciones funcionan como un adjetivo: dicen cómo es un sustantivo.',
        'Otras funcionan como un adverbio o expresan causa, condición, fin…',
        'El nexo es la pista principal para clasificarlas.',
    ],
    fondo=[
        ('De relativo', r'''<p>Se unen a un <b>antecedente</b> mediante un pronombre (<i>que, quien, el cual, cuyo</i>) o adverbio relativo (<i>donde, cuando, como</i>). El relativo cumple una función en la subordinada: en «La playa [en la que nos bañamos]», «en la que» es CC de lugar. Las <b>especificativas</b> restringen («Los alumnos que estudian aprueban»: solo esos); las <b>explicativas</b>, entre comas, añaden información («Los alumnos, que estudian, aprueban»: todos). Sin antecedente (<b>sustantivadas</b>) funcionan como un sustantivo: «[Quien avisa] no es traidor».</p>'''),
        ('Adverbiales', r'''<p>Las <b>propias</b> (tiempo, lugar, modo) se pueden sustituir por un adverbio: «Llámame [cuando llegues]» → entonces. Las <b>impropias</b> expresan relaciones lógicas: <b>causa</b> (porque, ya que), <b>finalidad</b> (para que), <b>condición</b> (si), <b>concesión</b> (aunque), <b>consecuencia</b> (así que, tan… que), <b>comparación</b> (más… que).</p>'''),
        ('Escribir mejor', r'''<p>Variar subordinadas da precisión a un texto: «Aunque hacía viento, salimos a navegar por el Mar Menor porque la regata no se suspendió». Pero cuidado con frases demasiado largas: revisa que cada «que» tenga sentido.</p>
<div class="box trap"><b>Cuidado</b> «Cuyo» concuerda con lo poseído: «el autor cuya novela», no «cuyo novela».</div>'''),
    ],
    reel='l4-t8-relativo', sim=('nexos', 'Clasificador de nexos', 'Escribe o elige un nexo y verás qué tipo de oración introduce, con un ejemplo y una prueba para comprobarlo.'),
    ejemplos=[
        dict(t='Relativo', enun='Analiza: «El castillo que visitamos está en Lorca».',
             sol='<p>«que visitamos» complementa a «castillo»; «que» = el castillo, CD de «visitamos» (lo visitamos).</p><p class="sol-ok">Subordinada de relativo especificativa; CN de «castillo».</p>'),
        dict(t='Adverbial', enun='Clasifica: «Aunque estaba cansado, terminó la carrera».',
             sol='<p>Expresa una dificultad que no impide la acción.</p><p class="sol-ok">Adverbial concesiva.</p>'),
        dict(t='Explicativa', enun='¿Qué cambia entre «Mis primos que viven en Águilas vendrán» y «Mis primos, que viven en Águilas, vendrán»?',
             sol='<p>Sin comas, solo vendrán los primos de Águilas (especificativa). Con comas, todos los primos viven en Águilas (explicativa).</p><p class="sol-ok">Especificativa frente a explicativa.</p>'),
    ],
    test=[
        dict(q='En «La chica con quien hablé es mi vecina», «con quien» es…', o=[
            ('C. Circunstancial de compañía', True, 'Hablé con ella.'),
            ('Sujeto', False, 'El sujeto de «hablé» es yo.'),
            ('CD', False, 'No.'),
            ('nexo sin función', False, 'Los relativos sí tienen función.')]),
        dict(q='«Te lo digo para que lo sepas» es una subordinada…', o=[
            ('final', True, 'para que.'),
            ('causal', False, 'Sería porque.'),
            ('condicional', False, 'Sería si.'),
            ('temporal', False, 'No.')]),
        dict(q='«Si llueve, no iremos» es…', o=[
            ('condicional', True, 'Nexo si con valor de condición.'),
            ('interrogativa indirecta', False, 'No depende de un verbo de saber o preguntar.'),
            ('concesiva', False, 'No.'),
            ('de relativo', False, 'No.')]),
        dict(q='La explicativa se distingue porque…', o=[
            ('va entre comas', True, 'Añade información sobre todo el antecedente.'),
            ('lleva «cuyo»', False, 'No necesariamente.'),
            ('no tiene antecedente', False, 'Sí lo tiene.'),
            ('va al final', False, 'No.')]),
    ],
    trucos=['Busca el antecedente: si lo hay, es de relativo.', 'Sustituye por entonces, allí o así para las propias.', 'Lee la oración con y sin comas para ver si cambia el sentido.'],
    errores=['No dar función al relativo.', 'Confundir «porque» causal con «por que» (preposición + relativo).', '«Cuyo» mal concordado.'],
    videos=[('yV7Psit4ins', 'Subordinada de relativo con antecedente', 'LenGuay'), ('e85a3uF8MjY', 'Oraciones subordinadas adverbiales', 'Susi Profe')],
    mas=r'''<p>Busca en un periódico tres oraciones con subordinadas de relativo explicativas y reescríbelas como especificativas. ¿Cambia la información?</p>''',
)
