from svgs import *
from ._fig import tabla, caja


def figs():
    b = arrow_defs()
    b += caja(10, 70, 110, 50, 'Emisor', [], AC) + caja(215, 70, 110, 50, 'Mensaje', [], C2) + caja(420, 70, 110, 50, 'Receptor', [], C3)
    b += line(122, 95, 213, 95, FG, 2, arrow=True) + line(327, 95, 418, 95, FG, 2, arrow=True)
    b += caja(215, 10, 110, 40, 'Código', [], C4) + caja(215, 140, 110, 40, 'Canal', [], C6) + caja(80, 190, 380, 34, 'Contexto / situación', [], C5)
    f1 = svg(540, 232, b, 'Elementos de la comunicación')
    rows = [('Adecuación', 'registro, intención y género apropiados a la situación', AC), ('Coherencia', 'un tema, ideas ordenadas, sin contradicciones', C2),
            ('Cohesión', 'conectores, referencias (pronombres, sinónimos, elipsis)', C3), ('Corrección', 'ortografía, gramática y léxico normativos', C4)]
    f2 = tabla(rows, x2=120, size=13, label='Propiedades del texto')
    return [('La comunicación', f1, 'El contexto condiciona todo lo demás: qué se dice y cómo.'),
            ('Propiedades', f2, 'Un buen texto cumple las cuatro.')]


T = dict(
    n=2, id='texto', titulo='Comunicación y propiedades del texto', bloque='Comunicación', saberes=['B1', 'B3'],
    objetivo='Analizar la situación comunicativa, reconocer las funciones del lenguaje y los géneros discursivos, y comprobar en un texto la adecuación, la coherencia y la cohesión.',
    flash=[
        'Elementos: emisor, receptor, mensaje, código, canal y contexto.',
        'Funciones: representativa, expresiva, apelativa, fática, metalingüística y poética.',
        'Adecuación: registro y género ajustados a la situación.',
        'Coherencia: unidad de tema y orden de las ideas. Cohesión: los mecanismos que unen las frases.',
        'Mecanismos de cohesión: anáfora, catáfora, deixis, elipsis, sinónimos, hiperónimos y conectores.',
    ],
    cero=[
        'Un texto es una unidad completa de comunicación: puede ser una frase o un libro.',
        'No escribes igual un mensaje a un amigo que un correo a la directora.',
        'Las palabras de enlace («además», «sin embargo») guían al lector.',
    ],
    fondo=[
        ('La situación comunicativa', r'''<p>Todo texto nace en una situación: alguien (emisor) dice algo (mensaje) a alguien (receptor), con un código (la lengua), por un canal (oral, escrito, digital) y en un contexto. La <b>intención</b> del emisor determina la función dominante: informar (representativa), expresar sentimientos (expresiva), convencer u ordenar (apelativa), mantener el contacto (fática), hablar de la lengua (metalingüística) o crear belleza (poética).</p>'''),
        ('Géneros discursivos', r'''<p>Los textos se agrupan en géneros reconocibles: en el ámbito <b>académico</b>, el examen, la exposición oral, el trabajo de investigación, el resumen; en los <b>medios</b>, la noticia, la crónica, el reportaje, la entrevista, el artículo de opinión y el editorial; en el ámbito <b>digital</b>, la publicación en redes, el foro o el blog. Cada género tiene una estructura y un registro esperados.</p>'''),
        ('Coherencia', r'''<p>Un texto es coherente si gira en torno a un <b>tema</b>, sus ideas progresan de forma ordenada (cada párrafo aporta información nueva sobre lo ya dicho) y no se contradice ni contradice nuestro conocimiento del mundo. La estructura puede ser <b>analizante</b> (idea principal al inicio), <b>sintetizante</b> (al final), <b>encuadrada</b> (inicio y final) o paralela.</p>'''),
        ('Cohesión', r'''<p>Mecanismos gramaticales: <b>anáfora</b> (un pronombre se refiere a algo anterior), <b>catáfora</b> (anticipa algo posterior), <b>deixis</b> (señala la situación: aquí, ahora, yo), <b>elipsis</b> (se omite lo ya dicho). Mecanismos léxicos: repetición, <b>sinónimos</b>, <b>hiperónimos</b> (fruta → naranja), campos semánticos. Y <b>conectores</b>: aditivos (además), de oposición (sin embargo), causales (porque), consecutivos (por tanto), de orden (en primer lugar) y de cierre (en conclusión).</p>
<div class="box trap"><b>Cuidado</b> Un texto puede estar lleno de conectores y aun así ser incoherente si las ideas no tienen relación.</div>'''),
    ],
    reel='l1e-t2-texto', sim=('cohesion', 'Sigue los hilos del texto', 'Pulsa una palabra marcada y verás a qué se refiere y qué mecanismo de cohesión es.'),
    ejemplos=[
        dict(t='Funciones del lenguaje', enun='Indica la función dominante: a) «¡Qué frío hace!». b) «Cierra la ventana». c) «"Mesa" es un sustantivo». d) «¿Me oyes bien?».',
             sol=r'''<p class="sol-ok">a) expresiva; b) apelativa; c) metalingüística; d) fática.</p>'''),
        dict(t='Mecanismos de cohesión', enun='«El puerto de Cartagena recibió ayer tres cruceros. Sus pasajeros recorrieron la ciudad. Muchos visitaron el Teatro Romano; otros, el museo del ARQUA.» Señala los mecanismos.',
             sol=r'''<p>«Sus» remite a los cruceros (anáfora). «la ciudad» = Cartagena (sustitución léxica). «otros, el museo»: elipsis del verbo «visitaron». «Muchos… otros» distribuye a los pasajeros.</p><p class="sol-ok">Anáfora, sinónimo contextual y elipsis.</p>'''),
        dict(t='Adecuación', enun='Un estudiante escribe en un correo a la jefa de estudios: «Ey, ¿qué pasa? Mañana no voy, ¿vale?». ¿Qué falla y cómo lo corregirías?',
             sol=r'''<p>El registro es coloquial y falta información (motivo, fecha, despedida).</p><p class="sol-ok">«Buenos días: le escribo para informarle de que mañana no podré asistir a clase por una cita médica. Un saludo cordial.»</p>'''),
    ],
    test=[
        dict(q='«Juan llegó tarde. Él siempre llega tarde.» «Él» es…', o=[('anáfora', True, 'Remite a algo anterior.'), ('catáfora', False, 'Anticipa algo posterior.'), ('deixis', False, 'Señala la situación.'), ('elipsis', False, 'Es omitir.')]),
        dict(q='«Sin embargo» es un conector de…', o=[('oposición', True, 'Contraste.'), ('adición', False, 'No.'), ('causa', False, 'No.'), ('consecuencia', False, 'No.')]),
        dict(q='La función que predomina en un anuncio publicitario es…', o=[('apelativa', True, 'Busca convencer.'), ('fática', False, 'No.'), ('metalingüística', False, 'No.'), ('representativa', False, 'Secundaria.')]),
        dict(q='Si la tesis aparece al final, la estructura es…', o=[('sintetizante', True, 'Inductiva.'), ('analizante', False, 'Al principio.'), ('encuadrada', False, 'Principio y final.'), ('paralela', False, 'No.')]),
    ],
    trucos=['Para la intención, pregúntate: ¿qué quiere conseguir el emisor?', 'Cita ejemplos del texto para cada mecanismo.', 'Varía los conectores: no repitas «y» y «pero».'],
    errores=['Confundir anáfora y catáfora.', 'Hacer una lista de conectores sin explicar su función.', 'Escribir en registro coloquial en un examen.'],
    videos=[('QzWlz4WfMBg', 'El esquema comunicativo: elementos de la comunicación y funciones del lenguaje', 'logue1980')],
    mas=r'''<p>Compara la portada de dos periódicos el mismo día: ¿qué géneros aparecen? ¿Cómo cambia el registro entre una noticia y una columna de opinión?</p>''',
)
