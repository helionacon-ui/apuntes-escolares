from svgs import *
from ._fig import tabla, frase


def figs():
    pasos = [('1 · Skim', 'lee el texto entero rápido: tema y orden de ideas', AC), ('2 · Questions', 'lee las preguntas y subraya las palabras clave', C3),
             ('3 · Scan', 'busca en el texto sinónimos de esas palabras', C6), ('4 · Read closely', 'lee despacio la frase y la de antes y después', C5),
             ('5 · Justify', 'copia solo el fragmento exacto que lo prueba', C4), ('6 · Check', 'comprueba que la cita prueba todo el enunciado', MU)]
    f1 = tabla(pasos, x2=150, label='Seis pasos para responder preguntas de comprensión')
    b = arrow_defs()
    b += txt(10, 22, 'Statement', C3, 13, 'start', True)
    b += frase(10, 44, [('The theatre was ', None, False), ('discovered by chance', C3, True), ('.', None, False)])
    b += line(60, 54, 60, 78, MU, 1.5, arrow=True)
    b += txt(10, 96, 'Evidence (cita breve del texto)', C6, 13, 'start', True)
    b += frase(10, 118, [('«…', None, False), ('workers found', C6, True), (' the first remains ', None, False), ('while preparing', C6, True)], 13.5)
    b += frase(10, 138, [('the site for a new crafts centre in 1988.»', None, False)], 13.5)
    b += line(60, 148, 60, 172, MU, 1.5, arrow=True)
    b += f'<rect x="8" y="178" width="404" height="30" rx="6" fill="{C6}" opacity=".12" stroke="{C6}"/>' + txt(16, 198, 'TRUE', C6, 14, 'start', True) + txt(404, 198, 'buscaban otra cosa: lo encontraron por azar', FG, 12, 'end')
    f2 = svg(420, 216, b, 'Ejemplo de respuesta verdadero o falso con su cita')
    return [('Método de lectura', f1, 'Primero el sentido general, después la búsqueda dirigida. Las preguntas siguen casi siempre el orden del texto.'),
            ('Verdadero o falso con cita', f2, 'La cita debe ser corta y probar exactamente lo que dice el enunciado: ni más ni menos.')]


T = dict(
    n=1, id='reading', titulo='Reading comprehension: true/false, multiple choice', bloque='Reading', saberes=['A1', 'C1'],
    objetivo='Entender el sentido general y los detalles de un texto de unas 350 palabras y responder preguntas de opción múltiple y de verdadero o falso justificadas con una cita breve.',
    flash=[
        'Skimming: lectura rápida para captar el tema. Scanning: búsqueda de un dato concreto.',
        'El texto parafrasea la pregunta: busca sinónimos, no las mismas palabras.',
        'True/False: la justificación es una cita literal corta (una o dos líneas) que prueba el enunciado entero.',
        'Multiple choice: descarta las opciones con palabras absolutas (always, never, only) que el texto no dice.',
        'Una opción puede ser cierta en el mundo y falsa según el texto: solo cuenta el texto.',
    ],
    cero=[
        'En la PAU de Murcia el examen empieza con un texto en inglés de tema actual (viajes, tecnología, salud, redes sociales) y varias preguntas sobre él.',
        'No hace falta entender cada palabra. Hace falta saber dónde está la información que te piden y comprobar que dice exactamente eso.',
        'Lee primero el texto completo sin diccionario, luego las preguntas, y vuelve al texto a buscar las respuestas una por una.',
    ],
    fondo=[
        ('Cómo funcionan los distractores', r'''<p>Las opciones incorrectas de una pregunta de opción múltiple suelen ser de cuatro tipos:</p>
<ul><li><b>Palabra repetida, idea distinta</b>: usa las mismas palabras del texto pero dice otra cosa.</li>
<li><b>Exageración</b>: el texto dice <i>some tourists</i> y la opción dice <i>all tourists</i>.</li>
<li><b>Cierto pero no responde</b>: es verdad según el texto, pero no es lo que pregunta el enunciado.</li>
<li><b>Opinión del lector</b>: es razonable, pero el texto no lo dice.</li></ul>'''),
        ('Justificar un verdadero o falso', r'''<p>Copia el fragmento <b>mínimo</b> que prueba la respuesta, entre comillas. Si copias medio párrafo, el corrector no sabe qué parte usas y puede no puntuarlo. Si el enunciado es falso, la cita debe mostrar lo contrario, no solo «que no se menciona».</p>
<div class="box trap"><b>Cuidado</b> Cuando el enunciado tiene dos partes («The theatre is Roman <i>and</i> was found in 2008»), basta con que una sea falsa para que todo sea <b>FALSE</b>.</div>'''),
        ('Inferencias y palabras pequeñas', r'''<p>Fíjate en <i>not, hardly, rarely, no longer, still, yet, only, even</i>: cambian el sentido de la frase. <i>«Few people knew»</i> (casi nadie) no es lo mismo que <i>«a few people knew»</i> (algunos). Las preguntas de inferencia piden lo que el texto da a entender sin decirlo: busca la conclusión lógica, no una opinión tuya.</p>'''),
    ],
    reel='i-t1-reading', sim=('truefalse', 'True or false? Prove it', 'Lee el texto sobre el Teatro Romano de Cartagena, decide si cada enunciado es verdadero o falso y después pulsa la frase que lo justifica.'),
    ejemplos=[
        dict(t='True/False', enun=r'''<p>Text: <i>«Although the Mar Menor is famous among Spanish families, international tourists rarely visit it in winter.»</i></p><p>Statement: <b>Foreign visitors often go to the Mar Menor in the cold months.</b></p>''',
             sol=r'''<p><b>FALSE</b>. Evidence: «international tourists <b>rarely</b> visit it in winter». <i>Rarely</i> significa «casi nunca», lo contrario de <i>often</i>; <i>foreign visitors</i> = <i>international tourists</i>; <i>cold months</i> = <i>winter</i>.</p>'''),
        dict(t='Multiple choice', enun=r'''<p>Text: <i>«Some experts believe that high-speed trains could replace short flights within Europe, although building new lines remains extremely expensive.»</i></p><p>According to the text, high-speed trains… a) have already replaced short flights. b) might become an alternative to some flights. c) are cheaper to build than airports.</p>''',
             sol=r'''<p><b>b)</b>. <i>Could replace</i> expresa posibilidad = <i>might become an alternative</i>. a) exagera (<i>already</i>: el texto habla del futuro). c) el texto dice que construir líneas es caro y no compara con aeropuertos.</p>'''),
        dict(t='Inferencia', enun=r'''<p>Text: <i>«By the time the firefighters arrived, the neighbours had already put out the flames with buckets of water.»</i></p><p>What can we infer?</p>''',
             sol=r'''<p>Que los bomberos <b>no fueron necesarios para apagar el fuego</b>: el pasado perfecto <i>had already put out</i> indica que los vecinos lo apagaron antes de que llegaran. El texto no lo dice directamente, pero se deduce.</p>'''),
    ],
    test=[
        dict(q='Statement: «Everyone in the town supported the project.» Text: «Most residents supported the project.» The statement is…', o=[
            ('False', True, '«Most» (la mayoría) no es «everyone» (todos).'),
            ('True', False, 'Fíjate en la diferencia entre most y everyone.'),
            ('Not mentioned', False, 'En la PAU solo hay true o false, y aquí el texto lo contradice.'),
            ('True, because most = everyone', False, 'No son sinónimos.')]),
        dict(q='La justificación de un true/false debe ser…', o=[
            ('Una cita breve y literal que pruebe todo el enunciado', True, 'Corta, exacta y entre comillas.'),
            ('Un párrafo completo, por si acaso', False, 'El corrector necesita ver qué parte usas.'),
            ('Una explicación con tus palabras', False, 'Se pide citar el texto.'),
            ('La palabra true o false repetida', False, 'Eso no justifica nada.')]),
        dict(q='«Few people attended» significa…', o=[
            ('Casi nadie asistió', True, 'Few, sin artículo, tiene sentido negativo.'),
            ('Algunas personas asistieron', False, 'Eso es «a few».'),
            ('Mucha gente asistió', False, 'Al contrario.'),
            ('Nadie asistió', False, 'Sería «nobody».')]),
        dict(q='Una opción de respuesta dice algo cierto en la vida real que el texto no menciona. Es…', o=[
            ('Incorrecta', True, 'Solo cuenta lo que dice el texto.'),
            ('Correcta', False, 'La pregunta es «according to the text».'),
            ('Correcta si es de cultura general', False, 'No.'),
            ('Medio punto', False, 'No hay puntuación parcial por eso.')]),
    ],
    trucos=['Lee las preguntas antes de la segunda lectura: sabrás qué buscar.', 'Subraya en el texto la línea de cada respuesta y numérala.', 'Si dudas entre dos opciones, busca la palabra que hace falsa a una de ellas.'],
    errores=['Contestar con lo que tú sabes del tema y no con lo que dice el texto.', 'Copiar una cita larguísima como justificación.', 'Ignorar palabras como only, still, rarely o no longer.'],
    videos=[('glF9vTPGWDo', 'True/false en la EBAU: cinco estrategias', 'ClasBits'),
            ('NvoWRvBj0K0', 'Reading: preguntas de opción múltiple', 'ClasBits')],
    mas=r'''<p>El <a href="https://learnenglish.britishcouncil.org/skills/reading" rel="noopener" target="_blank">apartado de lectura del British Council</a> tiene textos graduados por nivel con ejercicios corregidos. Para el nivel de la PAU, busca los de nivel B1 y B2.</p>''',
)
