from svgs import *
from ._fig import tabla, rejilla


def figs():
    f1 = rejilla(['Narración', 'Descripción', 'Diálogo'],
                 [('Para qué', ['contar hechos', 'mostrar cómo es', 'reproducir una charla']), ('Verbos', ['pretérito perfecto simple', 'imperfecto, presente', 'presente, imperativo']),
                  ('Palabras clave', ['luego, de pronto', 'adjetivos, comparaciones', 'guion, preguntas']), ('Ejemplo', ['un cuento', 'un retrato', 'una entrevista'])],
                 w0=96, cw=150, rh=30, size=12.5, label='Tres formas de texto')
    rows = [('Directo', 'Ana dijo: «Mañana voy a Calblanque».', AC), ('Indirecto', 'Ana dijo que al día siguiente iba allí.', C2),
            ('Cambios', 'personas, tiempos y adverbios', C4), ('Guion', '—¿Vienes? —preguntó Ana.', C5)]
    f2 = tabla(rows, x2=110, size=12.5, label='Estilo directo e indirecto')
    return [('Narrar, describir, dialogar', f1, 'Casi todos los relatos mezclan las tres formas.'),
            ('Reproducir palabras', f2, 'El guion largo (—) abre cada intervención en el diálogo escrito.')]


T = dict(
    n=4, id='narrar-describir', titulo='Narrar, describir y dialogar', bloque='Comunicación', saberes=['B4', 'B5'],
    objetivo='Reconocer y escribir textos narrativos, descriptivos y dialogados, ordenar los hechos con conectores temporales, describir con precisión y puntuar bien el diálogo en estilo directo e indirecto.',
    flash=[
        'Narrar: contar hechos ordenados en el tiempo.',
        'Describir: decir cómo es algo o alguien (orden, adjetivos, comparaciones).',
        'Dialogar: reproducir lo que dicen los personajes.',
        'Estructura del relato: planteamiento, nudo y desenlace.',
        'Diálogo escrito: raya (—) para cada intervención y para el narrador.',
    ],
    cero=[
        'Narramos cada día: lo que pasó en el recreo es una narración.',
        'Una buena descripción permite «ver» lo descrito.',
        'El diálogo da vida a los personajes.',
    ],
    fondo=[
        ('La narración', r'''<p>Narrar es contar unos <b>hechos</b> que les ocurren a unos <b>personajes</b> en un <b>lugar</b> y un <b>tiempo</b>. Se organiza en <b>planteamiento</b> (presenta la situación), <b>nudo</b> (surge el conflicto) y <b>desenlace</b> (se resuelve). Predominan los verbos de acción en pretérito perfecto simple (<i>salió, encontró</i>) y los conectores temporales: <i>primero, después, de repente, al final</i>.</p>'''),
        ('La descripción', r'''<p>Describir es mostrar cómo es una persona, un lugar, un objeto o un ambiente. Hay que seguir un <b>orden</b> (de lo general a lo particular, de arriba abajo, de cerca a lejos) y usar <b>adjetivos</b> precisos, <b>comparaciones</b> e imágenes sensoriales. Puede ser <b>objetiva</b> (técnica, sin opinión) o <b>subjetiva</b> (con sentimientos). El retrato de una persona combina el aspecto físico (<b>prosopografía</b>) y el carácter (<b>etopeya</b>).</p>
<div class="box"><b>Ejemplo</b> «Desde el castillo de la Concepción se ve todo el puerto de Cartagena: a la izquierda, los barcos grises del Arsenal; al fondo, la bocana entre dos montes; y abajo, el teatro romano, blanco y recogido como un abanico abierto.»</div>'''),
        ('El diálogo', r'''<p>Reproduce la conversación de los personajes. En <b>estilo directo</b> se copian sus palabras: en la novela, con <b>raya</b> (—); en otros textos, con comillas. En <b>estilo indirecto</b> el narrador lo cuenta con un verbo de lengua (<i>dijo que, preguntó si</i>) y cambian las personas, los tiempos y los adverbios.</p>
<div class="box trap"><b>Cuidado</b> La raya no se cierra al final de la intervención: —Ya voy —dijo Pablo—. Espérame.</div>'''),
    ],
    reel='l1e-t4-narrar', sim=('tipotexto', '¿Qué tipo de texto es?', 'Lee cada fragmento y decide si narra, describe, dialoga, expone o argumenta. La explicación te dice qué pistas mirar.'),
    ejemplos=[
        dict(t='Estructura', enun='Divide en planteamiento, nudo y desenlace: «Era domingo y Lucía paseaba por el puerto. De pronto, vio un perro atrapado entre las rocas. Llamó a los bomberos, que lo rescataron, y desde entonces el perro es suyo».',
             sol='<p>Busca el cambio que crea el conflicto.</p><p class="sol-ok">Planteamiento: domingo, paseo. Nudo: el perro atrapado. Desenlace: el rescate y la adopción.</p>'),
        dict(t='Estilo indirecto', enun='Pasa a estilo indirecto: —Hoy no puedo salir —dijo Mario.',
             sol='<p>Cambian tiempo, adverbio y persona.</p><p class="sol-ok">Mario dijo que ese día no podía salir.</p>'),
        dict(t='Describir', enun='Escribe una descripción subjetiva de tu calle en dos frases.',
             sol='<p>Orden, adjetivos y sensaciones.</p><p class="sol-ok">Mi calle es estrecha y tranquila, con naranjos que perfuman el aire en primavera. Por la tarde huele a pan recién hecho y parece que todo va más despacio.</p>'),
    ],
    test=[
        dict(q='En la narración predominan los verbos…', o=[
            ('de acción en pasado', True, 'Cuentan hechos.'),
            ('en imperativo', False, 'Eso es de las instrucciones.'),
            ('en futuro', False, 'No es lo habitual.'),
            ('en infinitivo', False, 'No.')]),
        dict(q='La etopeya describe…', o=[
            ('el carácter de una persona', True, 'Rasgos psicológicos.'),
            ('el aspecto físico', False, 'Eso es la prosopografía.'),
            ('un paisaje', False, 'No.'),
            ('un objeto', False, 'No.')]),
        dict(q='¿Qué signo abre cada intervención en un diálogo de novela?', o=[
            ('la raya (—)', True, 'Guion largo.'),
            ('el guion corto (-)', False, 'Ese une palabras.'),
            ('el paréntesis', False, 'No.'),
            ('el punto y coma', False, 'No.')]),
        dict(q='«Dijo que vendría al día siguiente» está en estilo…', o=[
            ('indirecto', True, 'Verbo de lengua + que.'),
            ('directo', False, 'No hay palabras literales.'),
            ('libre', False, 'No.'),
            ('teatral', False, 'No.')]),
    ],
    trucos=['Planteamiento, nudo, desenlace: el esquema de casi todos los cuentos.', 'Describe con los cinco sentidos.', 'Directo → indirecto: yo → él, hoy → ese día, mañana → al día siguiente.'],
    errores=['Cerrar la raya al final de la intervención.', 'Describir sin orden.', 'Repetir «y entonces» en cada frase.'],
    videos=[('BWfLu2q3gUQ', 'Narración, descripción y diálogo (1.º ESO)', 'Educación en las Nubes')],
    mas=r'''<p>Escribe un relato breve (unas 200 palabras) que ocurra en un lugar de tu pueblo o ciudad. Incluye una descripción del lugar y un diálogo de al menos cuatro intervenciones bien puntuadas.</p>''',
)
