from svgs import *
from ._fig import tabla


def figs():
    rows = [('at', 'horas: at 8 o’clock, at night', AC), ('on', 'días: on Monday, on my birthday', C2), ('in', 'meses y años: in July, in 2025', C3), ('in', 'estaciones: in summer', C4), ('in', 'partes del día: in the morning', C5)]
    f1 = tabla(rows, x2=50, size=12.5, label='Prepositions of time')
    rows2 = [('Sujeto', 'I, you, he, she, it, we, they', AC), ('Objeto', 'me, you, him, her, it, us, them', C2), ('Adjetivo posesivo', 'my, your, his, her, its, our, their', C3),
             ('Pronombre posesivo', 'mine, yours, his, hers, ours, theirs', C4), ('Whose?', 'Whose is this bag? — It’s mine.', C5)]
    f2 = tabla(rows2, x2=150, size=12.5, label='Pronouns and possessives')
    return [('At, on, in', f1, 'Truco: de lo más concreto (at) a lo más amplio (in).'),
            ('Pronombres', f2, 'El pronombre objeto va detrás del verbo: I love her.')]


T = dict(
    n=10, id='pronouns-prepositions', titulo='Pronouns, possessives and prepositions', bloque='Grammar', saberes=['A4', 'A6'],
    objetivo='Usar correctamente los pronombres sujeto y objeto, los adjetivos y pronombres posesivos, el genitivo sajón y las preposiciones de tiempo y lugar.',
    flash=[
        'Objeto: me, you, him, her, it, us, them.',
        'Posesivos: my/mine, your/yours, her/hers…',
        'Genitivo sajón: Ana’s phone; my parents’ house.',
        'Tiempo: at (hora), on (día), in (mes, año).',
        'Lugar: in, on, at, under, next to, between, opposite.',
    ],
    cero=[
        'Las palabras pequeñas son las que más fallan.',
        'En inglés el sujeto es obligatorio: It’s raining.',
        'At/on/in siguen reglas fáciles de recordar.',
    ],
    fondo=[
        ('Pronombres', r'''<p>El <b>pronombre sujeto</b> es obligatorio: <i>She is my friend. It’s cold.</i> El <b>pronombre objeto</b> va detrás del verbo o de una preposición: <i>Call me. I’m with them. Look at him.</i> Los <b>pronombres posesivos</b> sustituyen a adjetivo + nombre: <i>This is my book → This book is mine.</i></p>'''),
        ('Genitivo sajón', r'''<p>Para indicar posesión de personas: <b>’s</b>: <i>Pablo’s dog, my sister’s room</i>. Plural acabado en -s: solo apóstrofo: <i>the students’ desks</i>. Pregunta: <b>Whose</b> …?: <i>Whose jacket is this? — It’s Elena’s.</i></p>'''),
        ('Preposiciones', r'''<p><b>Tiempo</b>: <i>at</i> + hora, <i>at night, at the weekend</i>; <i>on</i> + día o fecha; <i>in</i> + mes, año, estación, <i>in the morning/afternoon/evening</i>. <b>Lugar</b>: <i>in</i> (dentro), <i>on</i> (encima), <i>under</i>, <i>next to</i>, <i>between</i>, <i>behind</i>, <i>in front of</i>, <i>opposite</i> (enfrente). <i>at home, at school</i>; <i>in Murcia</i>.</p>
<div class="box trap"><b>Cuidado</b> <i>on Monday</i>, no *in Monday; <i>at night</i>, pero <i>in the morning</i>.</div>'''),
    ],
    reel='i1e-t10-prepositions', sim=('prep', 'At, on or in?', 'Elige la preposición correcta para cada expresión de tiempo o lugar.'),
    ejemplos=[
        dict(t='Pronombres', enun='Replace the words in bold: «I see **Ana and Luis** every day. **Ana** gives **the book** to **me and my brother**.»',
             sol='<p>Sujeto u objeto.</p><p class="sol-ok">I see them every day. She gives it to us.</p>'),
        dict(t='Posesivos', enun='Rewrite: «This is my phone. That is your phone.»',
             sol='<p>Pronombres posesivos.</p><p class="sol-ok">This phone is mine. That one is yours.</p>'),
        dict(t='Preposiciones', enun='Complete: «My birthday is ___ June, ___ the 14th. The party is ___ 6 pm.»',
             sol='<p>Mes, fecha, hora.</p><p class="sol-ok">in / on / at.</p>'),
    ],
    test=[
        dict(q='Can you help ___?', o=[
            ('me', True, 'Objeto.'),
            ('I', False, 'Es sujeto.'),
            ('my', False, 'Es adjetivo posesivo.'),
            ('mine', False, 'No.')]),
        dict(q='The match is ___ Saturday.', o=[
            ('on', True, 'Días.'),
            ('in', False, 'No.'),
            ('at', False, 'No.'),
            ('to', False, 'No.')]),
        dict(q='Is this ___ bag? — No, it isn’t ___.', o=[
            ('your / mine', True, 'Adjetivo y pronombre posesivo.'),
            ('yours / my', False, 'Al revés.'),
            ('you / me', False, 'No.'),
            ('your / my', False, 'Falta el pronombre.')]),
        dict(q='The bank is ___ the café and the pharmacy.', o=[
            ('between', True, 'Entre dos.'),
            ('opposite', False, 'Enfrente.'),
            ('under', False, 'Debajo.'),
            ('on', False, 'Encima.')]),
    ],
    trucos=['AT hora, ON día, IN mes/año.', 'Verbo + me/him/her/us/them.', 'mine, yours, hers: sin nombre detrás.'],
    errores=['*in Monday.', '*Is raining (falta it).', '*Help I.'],
    videos=[('J2DHn27Hv0o', 'Subject pronouns, object pronouns and possessive adjectives', 'Learn English With Elmoudni')],
    mas=r'''<p>Dibuja un plano de tu barrio y escribe instrucciones para llegar del instituto a tu casa: «Go straight on, turn left… The bakery is opposite the park».</p>''',
)
