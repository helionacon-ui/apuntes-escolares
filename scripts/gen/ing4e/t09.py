from svgs import *
from ._fig import tabla


def figs():
    rows = [('who', 'personas: the girl who lives next door', AC), ('which', 'cosas y animales: the bike which I bought', C2), ('that', 'personas o cosas (solo defining)', C3),
            ('whose', 'posesión: the boy whose dog is lost', C4), ('where', 'lugares: the town where I was born', C5), ('when', 'tiempo: the day when we met', C6)]
    f1 = tabla(rows, x2=90, size=12.5, label='Pronombres y adverbios relativos')
    rows2 = [('Defining', 'información necesaria, sin comas', AC), ('Non-defining', 'información extra, entre comas, nunca that', C2),
             ('Omitir', 'si el relativo es objeto: the film (that) I saw', C3)]
    f2 = tabla(rows2, x2=120, size=12.5, label='Tipos de oraciones de relativo')
    return [('Relativos', f1, 'Cada relativo se elige según el antecedente.'),
            ('Defining y non-defining', f2, 'Las comas cambian el significado y prohíben that.')]


T = dict(
    n=9, id='relatives', titulo='Relative clauses', bloque='Grammar', saberes=['A4', 'A6'],
    objetivo='Unir ideas con who, which, that, whose, where y when, distinguir oraciones de relativo especificativas y explicativas y saber cuándo se puede omitir el relativo.',
    flash=[
        'who (personas), which (cosas), that (ambos en defining), whose (de quien), where, when.',
        'Defining: información necesaria; sin comas.',
        'Non-defining: información añadida; entre comas; nunca that.',
        'Se puede omitir el relativo si es objeto en defining.',
        'Sirven para definir: A lifeguard is a person who…',
    ],
    cero=[
        'Las oraciones de relativo dan información sobre un sustantivo.',
        '«La chica que vive al lado» → The girl who lives next door.',
        'Sirven para unir dos frases cortas en una.',
    ],
    fondo=[
        ('Elegir el relativo', r'''<p><i>A doctor is a person <b>who</b> helps sick people</i>. <i>This is the bus <b>which/that</b> goes to La Manga</i>. <i>That’s the singer <b>whose</b> song won the prize</i>. <i>Cieza is the town <b>where</b> the peach trees blossom in spring</i>.</p>'''),
        ('Defining y non-defining', r'''<p><b>Defining</b>: identifica de quién o qué hablamos: <i>Students who study every day get better results</i>. <b>Non-defining</b>: añade un dato, entre comas: <i>My sister, <b>who</b> lives in Valencia, is a nurse</i>. En las non-defining no se usa <i>that</i> ni se omite el relativo.</p>'''),
        ('Omitir el relativo', r'''<p>Si el relativo es <b>objeto</b> de su oración, puede omitirse: <i>The film (that) we watched was great</i>. Si es sujeto, no: <i>The man <b>who</b> called you</i>.</p>
<div class="box trap"><b>Cuidado</b> *My father, that is a teacher… → My father, who is a teacher…</div>'''),
    ],
    reel='i4-t9-relatives', sim=('relatives', 'Relative pronoun challenge', 'Elige el relativo correcto en cada frase y decide si se puede omitir o si lleva comas.'),
    ejemplos=[
        dict(t='Unir frases', enun='Join: «That’s the restaurant. We had dinner there.»',
             sol='<p>Lugar → where.</p><p class="sol-ok">That’s the restaurant where we had dinner.</p>'),
        dict(t='whose', enun='Join: «I met a girl. Her brother plays for Real Murcia.»',
             sol='<p>Posesión → whose.</p><p class="sol-ok">I met a girl whose brother plays for Real Murcia.</p>'),
        dict(t='Non-defining', enun='Join: «Lorca is famous for its castle. It’s in the Guadalentín valley.»',
             sol='<p>Información extra sobre un nombre propio → entre comas, which.</p><p class="sol-ok">Lorca, which is in the Guadalentín valley, is famous for its castle.</p>'),
    ],
    test=[
        dict(q='The woman ___ called you is my aunt.', o=[
            ('who', True, 'Persona, sujeto.'),
            ('which', False, 'which es para cosas.'),
            ('whose', False, 'No es posesión.'),
            ('where', False, 'No es lugar.')]),
        dict(q='In which sentence can you omit the relative?', o=[
            ('The book that I read was long.', True, '«that» es objeto de «read».'),
            ('The boy who won is my friend.', False, '«who» es sujeto.'),
            ('My mum, who is a nurse, works nights.', False, 'Non-defining: no se omite.'),
            ('The dog which bit me ran away.', False, '«which» es sujeto.')]),
        dict(q='Murcia, ___ is my hometown, is very hot in summer.', o=[
            ('which', True, 'Non-defining: no that.'),
            ('that', False, 'No se usa that entre comas.'),
            ('who', False, 'Murcia no es persona.'),
            ('where', False, 'Hace de sujeto: which.')]),
        dict(q='That’s the man ___ car was stolen.', o=[
            ('whose', True, 'Posesión.'),
            ('who', False, 'Falta la idea de posesión.'),
            ('which', False, 'No.'),
            ('that', False, 'No.')]),
    ],
    trucos=['Persona → who; cosa → which; ¿de quién? → whose.', 'Las comas avisan: información extra, sin that.', 'Para definir palabras: «a person who…», «a thing which…».'],
    errores=['*The man which…', 'that en non-defining.', 'Repetir el pronombre: *the book that I read it.'],
    videos=[('zz_nwx9IeZc', 'Relative pronouns & clauses explicado en español', 'Alejo Lopera Inglés')],
    mas=r'''<p>Juego de definiciones: describe un lugar, un objeto o un personaje con una oración de relativo y que tus compañeros lo adivinen. «It’s a place where…».</p>''',
)
