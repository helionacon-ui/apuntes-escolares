from svgs import *
from ._fig import tabla


def figs():
    rows = [('who', 'personas: the girl who won', AC), ('which', 'cosas y animales: the book which I read', C2), ('that', 'personas o cosas (solo especificativas)', C3),
            ('whose', 'posesión: the man whose car was stolen', C4), ('where', 'lugar: the town where I was born', C5), ('when', 'tiempo: the year when we met', C6)]
    f1 = tabla(rows, w=600, x2=90, size=12.5, label='Pronombres y adverbios relativos')
    rows = [('Defining', 'necesaria, sin comas; se puede omitir el relativo objeto', AC), ('Non-defining', 'información extra, entre comas; nunca that ni omisión', C4),
            ('Omitir', 'The film (that) we saw was great → objeto', C2), ('No omitir', 'The man who lives next door… → sujeto', C6)]
    f2 = tabla(rows, w=600, x2=120, size=12.5, label='Especificativas y explicativas')
    return [('Relativos', f1, 'Elige según el antecedente: persona, cosa, lugar, tiempo o posesión.'),
            ('Tipos', f2, 'Las comas cambian el significado y las reglas.')]


T = dict(
    n=9, id='relatives', titulo='Relative clauses', bloque='Grammar', saberes=['A4', 'A6'],
    objetivo='Unir oraciones con who, which, that, whose, where y when, distinguir las relativas especificativas y explicativas y saber cuándo se puede omitir el relativo.',
    flash=[
        'who (personas), which (cosas), that (ambos, solo defining), whose (cuyo), where, when.',
        'Defining: sin comas, identifican; non-defining: con comas, añaden información.',
        'En non-defining nunca se usa that.',
        'Se puede omitir el relativo si es objeto de la relativa (defining).',
        'La preposición suele ir al final: the person I spoke to.',
    ],
    cero=[
        'Las relativas sirven para unir dos ideas sin repetir: «El chico que vive al lado».',
        'En inglés el pronombre cambia según sea persona o cosa.',
        'Las comas importan: cambian el significado.',
    ],
    fondo=[
        ('Defining relative clauses', r'''<p>Identifican de quién o de qué hablamos: <i>The students <b>who passed</b> got a certificate</i> (solo esos). Pueden usar <i>that</i> en lugar de <i>who/which</i>. Si el relativo es <b>objeto</b> se puede omitir: <i>The book (that) you lent me is amazing.</i> Si es <b>sujeto</b>, no: <i>The woman who lives upstairs…</i></p>'''),
        ('Non-defining relative clauses', r'''<p>Añaden información extra que podría quitarse; van entre comas: <i>Cartagena, <b>which</b> was founded by the Carthaginians, has a Roman theatre.</i> Nunca llevan <i>that</i> y el relativo no se omite. <i>which</i> también puede referirse a toda la oración anterior: <i>He passed all his exams, <b>which</b> surprised everyone.</i></p>'''),
        ('Whose, where, when', r'''<p><b>whose</b> indica posesión: <i>That's the singer <b>whose</b> song won the prize.</i> <b>where</b> = in which: <i>the café <b>where</b> we met</i>. <b>when</b> = in which (tiempo): <i>the summer <b>when</b> I learned to sail</i>.</p>'''),
        ('Preposiciones', r'''<p>En el inglés cotidiano la preposición va al final: <i>That's the girl I told you <b>about</b>.</i> En registro formal, delante de <i>whom/which</i>: <i>the person <b>to whom</b> it may concern</i>.</p>
<div class="box trap"><b>Cuidado</b> No repitas el pronombre: <i>The book that I bought <s>it</s></i> es incorrecto.</div>'''),
    ],
    reel='i1-t9-relatives', sim=('relatives', 'Relative pronoun challenge', 'Elige el relativo correcto en cada frase y decide si se puede omitir o si lleva comas.'),
    ejemplos=[
        dict(t='Unir con relativo', enun='Join: «That’s the boy. His sister is in my class.»',
             sol=r'''<p class="sol-ok">That's the boy whose sister is in my class.</p>'''),
        dict(t='Non-defining', enun='Join: «Murcia has a famous cathedral. It is in the Plaza Cardenal Belluga.»',
             sol=r'''<p class="sol-ok">Murcia has a famous cathedral, which is in the Plaza Cardenal Belluga.</p>'''),
        dict(t='Omisión', enun='¿Se puede omitir el relativo? a) «The film that we saw was boring.» b) «The man who called you is my uncle.»',
             sol=r'''<p class="sol-ok">a) Sí (objeto). b) No (sujeto).</p>'''),
    ],
    test=[
        dict(q='«My brother, ___ lives in Dublin, is a nurse.»', o=[('who', True, 'Non-defining, persona.'), ('that', False, 'No en non-defining.'), ('which', False, 'Persona.'), ('whose', False, 'No.')]),
        dict(q='«This is the house ___ I grew up.»', o=[('where', True, 'Lugar.'), ('which', False, 'Necesitaría «in».'), ('who', False, 'No.'), ('when', False, 'No.')]),
        dict(q='«The woman ___ bag was stolen called the police.»', o=[('whose', True, 'Posesión.'), ('who', False, 'No.'), ('which', False, 'No.'), ('that', False, 'No.')]),
        dict(q='¿Qué frase es incorrecta?', o=[('My mother, that is a teacher, …', True, 'That no va con comas.'), ('The car that I bought…', False, 'Correcta.'), ('The car I bought…', False, 'Correcta.'), ('My mother, who is a teacher, …', False, 'Correcta.')]),
    ],
    trucos=['Pregúntate: ¿la información es imprescindible? Sin comas.', 'Whose + sustantivo.', 'Omite solo el relativo objeto.'],
    errores=['That entre comas.', 'Repetir el pronombre.', 'Which para personas.'],
    videos=[('zz_nwx9IeZc', 'Relative pronouns and clauses explicado en español', 'Alejo Lopera Inglés')],
    mas=r'''<p>Describe tu pueblo o barrio con cinco relativas: un lugar donde…, una persona que…, un día en que…</p>''',
)
