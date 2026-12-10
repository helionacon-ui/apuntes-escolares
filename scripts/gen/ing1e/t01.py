from svgs import *
from ._fig import tabla, rejilla


def figs():
    f1 = rejilla(['be', 'have got'],
                 [('I', ['I am (I’m)', 'I have got (I’ve got)']), ('you / we / they', ['are (’re)', 'have got (’ve got)']), ('he / she / it', ['is (’s)', 'has got (’s got)']),
                  ('Negativa', ['I’m not / isn’t / aren’t', 'haven’t / hasn’t got']), ('Pregunta', ['Are you…? Is she…?', 'Have you got…? Has he got…?'])],
                 w0=110, cw=150, rh=30, size=12.5, label='To be y have got')
    rows = [('What’s your name?', 'My name’s Lucía.', AC), ('How old are you?', 'I’m thirteen (years old).', C2), ('Where are you from?', 'I’m from Cartagena, in Spain.', C3),
            ('When’s your birthday?', 'It’s on the 4th of May.', C4), ('Have you got a pet?', 'Yes, I’ve got a dog.', C5), ('What’s your favourite subject?', 'It’s Science.', C6)]
    f2 = tabla(rows, x2=225, size=12, label='Personal information')
    return [('Dos verbos básicos', f1, 'Con «be» se dice la edad: I am 13, no *I have 13.'),
            ('Preséntate', f2, 'Las preguntas con «be» invierten sujeto y verbo: Are you…?')]


T = dict(
    n=1, id='be-have-got', titulo='To be, have got and personal information', bloque='Grammar', saberes=['A4', 'A3', 'A5'],
    objetivo='Usar los verbos be y have got en afirmativa, negativa e interrogativa para presentarse, describir a personas y hablar de lo que se tiene, con los pronombres personales y los adjetivos posesivos.',
    flash=[
        'be: I am, you are, he/she/it is, we/you/they are.',
        'have got: I/you/we/they have got; he/she/it has got.',
        'La edad va con be: I’m 13.',
        'Preguntas: inversión (Are you…? Has she got…?).',
        'Posesivos: my, your, his, her, its, our, their.',
    ],
    cero=[
        'Be = ser y estar a la vez.',
        'Have got = tener (posesión, familia, rasgos físicos).',
        'Las contracciones (I’m, she’s) son muy frecuentes al hablar.',
    ],
    fondo=[
        ('To be', r'''<p>Se usa para la identidad, la edad, el origen, la profesión, los estados y la localización: <i>I’m Pablo. I’m 12. I’m from Murcia. My mum is a nurse. We’re tired. The keys are on the table.</i> Negativa con <b>not</b>: <i>She isn’t at home.</i> Pregunta invirtiendo: <i>Is he your cousin? — Yes, he is. / No, he isn’t.</i></p>'''),
        ('Have got', r'''<p>Expresa posesión, relaciones y rasgos: <i>I’ve got a bike. She’s got two sisters. He’s got blue eyes.</i> Negativa: <i>We haven’t got a dog.</i> Pregunta: <i>Have you got a pet? — Yes, I have.</i> Cuidado: <i>he’s</i> puede ser <i>he is</i> o <i>he has</i>; el contexto lo aclara (<i>He’s got</i> = he has got).</p>'''),
        ('Posesivos', r'''<p>Adjetivos posesivos (van delante del nombre): <b>my, your, his</b> (de él), <b>her</b> (de ella), <b>its, our, your, their</b>. No cambian con el plural: <i>my friends</i>. El genitivo sajón indica de quién es algo: <i>Ana’s bag</i> (la mochila de Ana), <i>my parents’ car</i>.</p>
<div class="box trap"><b>Cuidado</b> «Tengo 13 años» es <i>I’m 13</i>, no *<i>I have 13</i>.</div>'''),
    ],
    reel='i1e-t1-be', sim=('tobe', 'Be or have got?', 'Completa cada frase con la forma correcta de be o have got.'),
    ejemplos=[
        dict(t='Presentarse', enun='Write three sentences about you with be and two with have got.',
             sol='<p>Edad y origen con be; familia y objetos con have got.</p><p class="sol-ok">I’m Marta. I’m 12. I’m from Lorca. I’ve got a sister. I haven’t got a pet.</p>'),
        dict(t='Preguntas', enun='Make questions: «she / from Águilas?» «they / a big house?»',
             sol='<p>Inversión.</p><p class="sol-ok">Is she from Águilas? Have they got a big house?</p>'),
        dict(t='Posesivos', enun='Complete: «This is Tom and this is ___ (de él) bike. Ana and Luis are here with ___ (de ellos) dog.»',
             sol='<p>his = de él; their = de ellos.</p><p class="sol-ok">his / their.</p>'),
    ],
    test=[
        dict(q='How old ___ your brother?', o=[
            ('is', True, 'Tercera persona singular.'),
            ('has', False, 'La edad va con be.'),
            ('are', False, 'Es singular.'),
            ('have', False, 'No.')]),
        dict(q='She ___ got long hair.', o=[
            ('has', True, 'he/she/it has got.'),
            ('have', False, 'Tercera persona: has.'),
            ('is', False, 'No.'),
            ('are', False, 'No.')]),
        dict(q='We ___ from Murcia.', o=[
            ('are', True, 'we are.'),
            ('is', False, 'No.'),
            ('am', False, 'Solo con I.'),
            ('have', False, 'No.')]),
        dict(q='This is Luis and that’s ___ sister.', o=[
            ('his', True, 'De él.'),
            ('her', False, 'De ella.'),
            ('their', False, 'De ellos.'),
            ('he', False, 'Es pronombre sujeto.')]),
    ],
    trucos=['Edad, origen, estado → be.', 'Familia, objetos, aspecto → have got.', 'his (de él), her (de ella).'],
    errores=['*I have 12 years.', '*She have got.', 'Confundir his y her.'],
    videos=[('wEhe6De4o4s', 'The verb «have got»: el verbo tener en inglés, explicado en español', 'The English Grid - inglés sencillo')],
    mas=r'''<p>Prepara una ficha de presentación tuya en inglés (nombre, edad, ciudad, familia, gustos) y grábate leyéndola en voz alta. Escucha y corrige tu pronunciación.</p>''',
)
