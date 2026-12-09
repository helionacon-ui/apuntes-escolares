from svgs import *
from ._fig import tabla, frase


def figs():
    rows = [('who', 'personas: the woman who called', AC), ('which', 'cosas, animales: the bus which goes…', C6), ('that', 'personas o cosas (solo especificativas)', C3),
            ('whose', 'posesión: the boy whose dog…', C5), ('where', 'lugar: the town where I was born', C4), ('when', 'tiempo: the day when we met', MU),
            ('whom', 'persona objeto, formal: to whom…', AC)]
    f1 = tabla(rows, x2=90, label='Pronombres y adverbios relativos')
    b = ''
    b += txt(10, 22, 'Defining (especificativa): sin comas', C6, 13, 'start', True)
    b += frase(10, 46, [('The students ', None, False), ('who passed the exam', C6, True), (' went to the beach.', None, False)], 14)
    b += txt(10, 66, '→ solo fueron los que aprobaron', MU, 11.5, 'start')
    b += txt(10, 100, 'Non-defining (explicativa): entre comas', C4, 13, 'start', True)
    b += frase(10, 124, [('The students', None, False), (', who passed the exam,', C4, True), (' went to the beach.', None, False)], 14)
    b += txt(10, 144, '→ fueron todos, y además todos aprobaron', MU, 11.5, 'start')
    b += f'<rect x="8" y="160" width="404" height="34" rx="6" fill="{C5}" opacity=".1" stroke="{C5}"/>' + txt(16, 182, 'En las explicativas: nunca «that» y nunca se omite el relativo', C5, 12, 'start', True)
    f2 = svg(420, 202, b, 'Diferencia entre oraciones de relativo especificativas y explicativas')
    return [('Relativos', f1, 'Elige el relativo según el antecedente (persona, cosa, lugar, tiempo) y su función.'),
            ('Con o sin comas', f2, 'Las comas cambian el significado: la explicativa añade información sobre todo el grupo.')]


T = dict(
    n=8, id='relatives', titulo='Relative clauses: defining and non-defining', bloque='Grammar', saberes=['A4', 'A6'],
    objetivo='Unir oraciones con relativos (who, which, that, whose, where, when), distinguir especificativas y explicativas y saber cuándo se puede omitir el relativo.',
    flash=[
        'who: personas; which: cosas; that: ambas en especificativas; whose: posesión; where: lugar; when: tiempo.',
        'Especificativa: sin comas, imprescindible para saber de quién hablamos.',
        'Explicativa: entre comas, información extra; nunca that.',
        'Se puede omitir el relativo cuando es objeto en una especificativa: the book (that) I read.',
        'Which al final puede referirse a toda la frase: He passed, which surprised everyone.',
    ],
    cero=[
        'Las oraciones de relativo funcionan como un adjetivo: añaden información sobre un sustantivo. En español usamos «que», «quien», «donde», «cuyo».',
        'En inglés hay que elegir según el antecedente: persona (<i>who</i>), cosa (<i>which</i>), lugar (<i>where</i>)…',
        'En la PAU sirven para unir dos frases en una (pregunta 5) y para escribir con más fluidez en la redacción.',
    ],
    fondo=[
        ('Unir dos frases', r'''<p><i>Cartagena has a Roman theatre. It was discovered in 1988.</i> → <i>Cartagena has a Roman theatre <b>which / that</b> was discovered in 1988.</i></p>
<p><i>Isaac Peral was born in Cartagena. He designed an early electric submarine.</i> → <i>Isaac Peral, <b>who</b> designed an early electric submarine, was born in Cartagena.</i></p>
<p>El pronombre sustituye a la palabra repetida: no dejes las dos (<s>which it was discovered</s>).</p>'''),
        ('Whose, where y preposiciones', r'''<p><i>I met a girl. Her brother plays for FC Cartagena.</i> → <i>I met a girl <b>whose</b> brother plays for FC Cartagena.</i></p>
<p><i>This is the house <b>where</b> I grew up</i> = <i>the house <b>(which)</b> I grew up <b>in</b></i> = (formal) <i>the house <b>in which</b> I grew up</i>. Con preposición delante solo <i>which</i> o <i>whom</i>, nunca <i>that</i>.</p>'''),
        ('Omitir el relativo', r'''<p>Se puede omitir cuando el relativo es <b>objeto</b> (detrás viene otro sujeto): <i>The film (that) we saw was great.</i> No se puede cuando es <b>sujeto</b>: <i>The film <b>that</b> won the prize…</i></p>
<div class="box trap"><b>Cuidado</b> Las explicativas sobre personas o lugares únicos llevan comas: <i>My mother, who is a nurse,…</i> (solo tengo una madre).</div>'''),
    ],
    reel='i-t8-relatives', sim=('relatives', 'Relative pronoun challenge', 'Elige el relativo correcto para cada frase. Si la oración admite omitirlo, también puedes elegir «—» (ninguno).'),
    ejemplos=[
        dict(t='Unir con whose', enun=r'''<p>Join: <i>«That's the scientist. Her research on seagrass won a prize.»</i></p>''',
             sol=r'''<p><i>That's the scientist <b>whose</b> research on seagrass won a prize.</i> <i>Her research</i> → <i>whose research</i>.</p>'''),
        dict(t='Explicativa', enun=r'''<p>Join: <i>«The Mar Menor is one of the largest saltwater lagoons in Europe. It is in the Region of Murcia.»</i></p>''',
             sol=r'''<p><i>The Mar Menor, <b>which</b> is in the Region of Murcia, is one of the largest saltwater lagoons in Europe.</i> Lleva comas porque el Mar Menor es único; no se puede usar <i>that</i>.</p>'''),
        dict(t='Omisión', enun=r'''<p>¿Se puede omitir el relativo? a) <i>The teacher who helped me retired.</i> b) <i>The song that you sang was beautiful.</i></p>''',
             sol=r'''<p>a) <b>No</b>: <i>who</i> es sujeto de <i>helped</i>. b) <b>Sí</b>: <i>that</i> es objeto de <i>sang</i> (el sujeto es <i>you</i>): <i>The song you sang was beautiful.</i></p>'''),
    ],
    test=[
        dict(q='«The town ___ I spent my holidays is near Lorca.»', o=[
            ('where', True, 'Lugar en el que pasa algo.'),
            ('which', False, 'Necesitaría preposición: which … in.'),
            ('who', False, 'Es para personas.'),
            ('whose', False, 'Es posesión.')]),
        dict(q='¿Qué frase es incorrecta?', o=[
            ('My father, that works in Murcia, is a doctor.', True, 'En explicativas nunca that: who.'),
            ('The man who called is my uncle.', False, 'Correcta.'),
            ('The book I bought is great.', False, 'Correcta: relativo objeto omitido.'),
            ('He failed, which annoyed him.', False, 'Correcta: which se refiere a toda la frase.')]),
        dict(q='«I have a friend ___ father is a pilot.»', o=[
            ('whose', True, 'Posesión.'),
            ('who’s', False, 'Es who is.'),
            ('who', False, 'No expresa posesión.'),
            ('which', False, 'No expresa posesión.')]),
        dict(q='En «The students, who were tired, left early», salieron…', o=[
            ('todos los estudiantes', True, 'Explicativa: se refiere a todo el grupo.'),
            ('solo los cansados', False, 'Eso sería sin comas.'),
            ('ninguno', False, 'No.'),
            ('no se sabe', False, 'Las comas lo indican.')]),
    ],
    trucos=['Pregúntate: ¿la información es imprescindible? Sin comas. ¿Es extra? Con comas.', 'Detrás del relativo hay otro sujeto → se puede omitir.', 'Whose = cuyo.'],
    errores=['Dejar el pronombre repetido: «the house which I live in it».', 'Usar that en explicativas.', 'Confundir whose y who’s.'],
    videos=[('EAT_Dzgg1-c', 'Relative clauses: defining y non-defining (2.º Bachillerato)', 'Mari Carmen Formarformación'),
            ('ezTizklj8Cg', 'Relative clauses and pronouns', 'Inglés Para Perezosos')],
    mas=r'''<p>Describe a tres personas o lugares de tu ciudad con una oración de relativo cada uno: <i>Murcia is a city where…</i> Te servirá en la redacción.</p>''',
)
