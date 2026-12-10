from svgs import *
from ._fig import tabla


def figs():
    b = ''
    b += f'<rect x="10" y="20" width="200" height="50" rx="8" fill="{AC}" opacity=".15"/>' + txt(110, 52, 'Las gaviotas', AC, 20, 'middle', True) + txt(110, 92, 'SUJETO', AC, 14, 'middle', True)
    b += f'<rect x="220" y="20" width="250" height="50" rx="8" fill="{C4}" opacity=".15"/>' + txt(345, 52, 'vuelan sobre el puerto', C4, 20, 'middle', True) + txt(345, 92, 'PREDICADO', C4, 14, 'middle', True)
    b += txt(240, 122, '¿Quién vuela? → las gaviotas', MU, 14)
    f1 = svg(480, 135, b, 'Sujeto y predicado')
    rows = [('Enunciativa', 'Hoy hace sol.', AC), ('Interrogativa', '¿Vienes al parque?', C2), ('Exclamativa', '¡Qué bonito!', C3), ('Imperativa', 'Cierra la ventana.', C4), ('Desiderativa', 'Ojalá aprobemos.', C5)]
    f2 = tabla(rows, x2=130, size=15, label='Clases de oraciones')
    return [('Las dos partes de la oración', f1, 'El verbo es el núcleo del predicado. El sujeto concuerda con el verbo en número y persona.'),
            ('Según lo que queremos decir', f2, 'Las preguntas y exclamaciones llevan signo de apertura y de cierre.')]


T = dict(
    n=8, id='oracion', titulo='La oración', bloque='Reflexión sobre la lengua', saberes=['D3'],
    objetivo='Distinguir la oración de otros enunciados, encontrar el sujeto y el predicado, comprobar la concordancia y clasificar las oraciones según la intención del hablante.',
    flash=[
        'Oración: tiene un verbo y sentido completo.',
        'Sujeto: de quién se dice algo. Pregunta «¿quién?» al verbo.',
        'Predicado: lo que se dice del sujeto. Su núcleo es el verbo.',
        'Sujeto y verbo concuerdan en número y persona.',
        'Sujeto omitido: «Vamos al cine» (nosotros).',
    ],
    cero=[
        '«¡Hola!» es un enunciado, pero no una oración: no tiene verbo.',
        '«Los niños juegan» tiene sujeto (los niños) y predicado (juegan).',
        'A veces el sujeto no se dice, pero se sabe.',
    ],
    fondo=[
        ('Enunciado y oración', r'''<p>Un <b>enunciado</b> es un mensaje con sentido completo entre dos pausas. Si tiene verbo, es una <b>oración</b>: «El tren llega a las cinco». Si no tiene verbo, es una <b>frase</b>: «¡Qué calor!», «Buenos días».</p>'''),
        ('Sujeto y predicado', r'''<ol><li>Busca el <b>verbo</b>.</li><li>Pregunta al verbo <b>«¿quién?»</b> o <b>«¿qué?»</b>: la respuesta es el <b>sujeto</b>.</li><li>Todo lo demás es el <b>predicado</b>.</li></ol>
<p>Ejemplo: «En verano, <b>mis primos</b> visitan Cartagena». ¿Quién visita? Mis primos (sujeto). Predicado: «En verano visitan Cartagena».</p>
<div class="box key"><b>Idea clave</b> El sujeto no siempre va al principio.</div>'''),
        ('Concordancia y sujeto omitido', r'''<p>El sujeto y el verbo <b>concuerdan</b>: «El niño come» / «Los niños comen». Si cambias el número del sujeto, cambia el verbo.</p>
<p>A veces el sujeto no aparece: «Hemos ganado el partido». Por el verbo sabemos que es <b>nosotros</b>: es un <b>sujeto omitido</b>.</p>'''),
        ('Clases de oraciones', r'''<p>Según lo que quiere expresar quien habla:</p>
<ul><li><b>Enunciativas</b>: informan (afirmativas o negativas).</li><li><b>Interrogativas</b>: preguntan. ¿…?</li><li><b>Exclamativas</b>: expresan emoción. ¡…!</li><li><b>Imperativas</b>: ordenan o piden.</li><li><b>Desiderativas</b>: expresan deseos.</li><li><b>Dubitativas</b>: expresan duda: «Quizá llueva».</li></ul>
<div class="box trap"><b>Cuidado</b> En español se abre y se cierra: ¿…? y ¡…!</div>'''),
    ],
    reel='l5p-t8-oracion', sim=('sujeto', 'Encuentra el sujeto', 'Lee la oración y pulsa el grupo de palabras que es el sujeto. Ojo: a veces no está al principio o está omitido.'),
    ejemplos=[
        dict(t='Sujeto', enun='Señala el sujeto: «Por la mañana llegaron los barcos de pesca».',
             sol='<p>¿Quién llegó? Los barcos de pesca.</p><p class="sol-ok">Sujeto: los barcos de pesca (va al final).</p>'),
        dict(t='Omitido', enun='¿Cuál es el sujeto de «Comimos paella en la playa»?',
             sol='<p>El verbo está en 1.ª persona del plural.</p><p class="sol-ok">Sujeto omitido: nosotros.</p>'),
        dict(t='Clase', enun='¿Qué clase de oración es «Ojalá gane mi equipo»?',
             sol='<p>Expresa un deseo.</p><p class="sol-ok">Desiderativa.</p>'),
    ],
    test=[
        dict(q='En «Me gustan las fresas», el sujeto es…', o=[
            ('las fresas', True, '¿Qué me gusta? Las fresas: el verbo concuerda con «fresas».'),
            ('me', False, 'Es un pronombre, pero no el sujeto.'),
            ('yo', False, 'Error típico: el verbo es «gustan», en plural.'),
            ('no tiene', False, 'Sí tiene.')]),
        dict(q='¿Cuál de estos enunciados NO es una oración?', o=[
            ('¡Qué susto!', True, 'No tiene verbo.'),
            ('Llueve.', False, 'Tiene verbo.'),
            ('Ana lee.', False, 'Tiene verbo.'),
            ('¿Vienes?', False, 'Tiene verbo.')]),
        dict(q='«Quizá vayamos mañana» es una oración…', o=[
            ('dubitativa', True, 'Expresa duda.'),
            ('imperativa', False, 'No ordena.'),
            ('exclamativa', False, 'No lleva exclamación.'),
            ('interrogativa', False, 'No pregunta.')]),
        dict(q='El núcleo del predicado es…', o=[
            ('el verbo', True, 'Siempre.'),
            ('el sujeto', False, 'No.'),
            ('un adjetivo', False, 'No.'),
            ('la primera palabra', False, 'No.')]),
    ],
    trucos=['Cambia el sujeto a plural: el verbo también cambia.', 'Pregunta «¿quién?» al verbo.'],
    errores=['Pensar que el sujeto es siempre la primera palabra.', 'Olvidar el signo de apertura ¿ o ¡.', 'Buscar sujeto en enunciados sin verbo.'],
    videos=[('AFNypXZFLX4', 'La oración: el sujeto y el predicado', 'SmartFun')],
    mas=r'''<p>Escribe tres oraciones con el sujeto al final y pídele a alguien que lo encuentre. En ESO analizarás los complementos del verbo.</p>''',
)
