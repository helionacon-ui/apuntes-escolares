from svgs import *
from ._fig import rejilla, tabla


def figs():
    cab = ['λύω (desatar)', 'εἰμί (ser)', 'Desinencia']
    filas = [('1.ª sg', ['λύω', 'εἰμί', '-ω']), ('2.ª sg', ['λύεις', 'εἶ', '-εις']), ('3.ª sg', ['λύει', 'ἐστί(ν)', '-ει']),
             ('1.ª pl', ['λύομεν', 'ἐσμέν', '-ομεν']), ('2.ª pl', ['λύετε', 'ἐστέ', '-ετε']), ('3.ª pl', ['λύουσι(ν)', 'εἰσί(ν)', '-ουσι(ν)']),
             ('Infinitivo', ['λύειν', 'εἶναι', '-ειν'])]
    f1 = rejilla(cab, filas, w0=70, cw=112, size=12.5, label='Presente de indicativo activo')
    rows = [('Tema', 'λυ- : lo que queda al quitar la -ω del enunciado', AC), ('Vocal temática', 'ο ante μ, ν; ε en el resto', C2),
            ('Desinencias', 'primarias: indican persona y número', C3), ('Enunciado', 'λύω, λύσω, ἔλυσα…: 1.ª sg de cada tema', C4),
            ('ν efelcística', 'λύουσι(ν): se añade ante vocal o al final', C5), ('Sujeto', 'va incluido en la desinencia: λύομεν «desatamos»', C6)]
    f2 = tabla(rows, x2=150, size=12, label='Partes del verbo')
    return [('Presente de indicativo', f1, 'εἰμί es irregular y sus formas son enclíticas: se apoyan en la palabra anterior.'),
            ('Partes de una forma verbal', f2, 'Tema + vocal temática + desinencia: λύ-ο-μεν.')]


T = dict(
    n=5, id='verbo', titulo='El verbo: presente activo y el verbo εἰμί', bloque='Morfología', saberes=['A4'],
    objetivo='Conocer las categorías del verbo griego, conjugar el presente de indicativo activo de los verbos temáticos y del verbo εἰμί, formar el infinitivo y traducir oraciones copulativas y predicativas sencillas.',
    flash=[
        'Categorías: persona, número, tiempo, aspecto, modo y voz.',
        'El diccionario enuncia el verbo por la 1.ª sg del presente: λύω.',
        'Presente: -ω, -εις, -ει, -ομεν, -ετε, -ουσι(ν). Infinitivo -ειν.',
        'εἰμί: εἰμί, εἶ, ἐστί, ἐσμέν, ἐστέ, εἰσί; infinitivo εἶναι.',
        'Con εἰμί, el atributo va en nominativo.',
    ],
    cero=[
        'El verbo griego lleva el sujeto incluido en la terminación.',
        'Cambiando la terminación sabes quién hace la acción.',
        'Se empieza por el presente, igual que en cualquier lengua.',
    ],
    fondo=[
        ('Las categorías del verbo', r'''<p>Una forma verbal griega indica <b>persona</b> (1.ª, 2.ª, 3.ª), <b>número</b> (singular y plural; en Homero también dual), <b>tiempo</b> (presente, pasado, futuro), <b>aspecto</b> (acción en curso, acción puntual o resultado), <b>modo</b> (indicativo, subjuntivo, optativo, imperativo) y <b>voz</b> (activa, media, pasiva). En Griego I nos centramos en la voz activa del indicativo. El griego organiza el verbo por <b>temas</b>: de presente, de futuro, de aoristo y de perfecto.</p>'''),
        ('El presente de indicativo', r'''<p>Se forma con el <b>tema de presente</b> + la <b>vocal temática</b> (ο/ε) + las <b>desinencias primarias</b>: λύ-ω, λύ-εις, λύ-ει, λύ-ο-μεν, λύ-ε-τε, λύ-ουσι(ν). La 3.ª plural puede llevar una <b>ν efelcística</b> ante vocal o pausa. Como en latín, el sujeto puede omitirse: <i>λύομεν</i> = «(nosotros) desatamos». Otros verbos frecuentes: γράφω «escribo», λέγω «digo», ἔχω «tengo», παιδεύω «educo», πέμπω «envío», φέρω «llevo».</p>'''),
        ('El verbo εἰμί', r'''<p><b>εἰμί</b> «ser, estar, existir» es <b>atemático</b> e irregular: εἰμί, εἶ, ἐστί(ν), ἐσμέν, ἐστέ, εἰσί(ν); infinitivo <b>εἶναι</b>. Muchas formas son <b>enclíticas</b>: pierden su acento y se apoyan en la palabra anterior. Al comienzo de frase, ἔστι con acento en la primera significa «hay, existe» o «es posible»: <i>ἔστι θεός</i> «existe un dios». Con dativo expresa posesión: <i>ἔστι μοι βιβλίον</i> «tengo un libro» (literalmente «hay para mí un libro»).</p>
<div class="box trap"><b>Cuidado</b> El atributo de εἰμί va en <b>nominativo</b>, no en acusativo: <i>ὁ ἀνήρ ἐστι σοφός</i>.</div>'''),
        ('El infinitivo', r'''<p>El <b>infinitivo</b> de presente activo acaba en <b>-ειν</b> (λύειν «desatar») y el de εἰμί es εἶναι. Funciona como un sustantivo neutro y puede llevar artículo (<i>τὸ γράφειν</i> «el escribir»). Muy a menudo complementa a verbos como βούλομαι «quiero», δεῖ «es necesario» o δύναμαι «puedo»: <i>δεῖ μανθάνειν</i> «hay que aprender».</p>'''),
    ],
    reel='gri1-t5-verbo', sim=('conjuga', 'Conjugador griego', 'Elige un verbo y un tiempo y mira sus seis personas. Empieza por el presente activo y por εἰμί.'),
    ejemplos=[
        dict(t='Analizar', enun=r'''<p>Analiza y traduce: <b>γράφομεν, λέγει, ἔχουσι, ἐστέ</b>.</p>''',
             sol=r'''<p><b>γράφομεν</b> 1.ª pl presente «escribimos». <b>λέγει</b> 3.ª sg «dice». <b>ἔχουσι</b> 3.ª pl «tienen». <b>ἐστέ</b> 2.ª pl de εἰμί «sois / estáis».</p>'''),
        dict(t='Copulativa', enun=r'''<p>Traduce: <i>ἡ ἀρετὴ καλή ἐστιν.</i></p>''',
             sol=r'''<p>Verbo ἐστιν; sujeto ἡ ἀρετή (N); atributo καλή (N, concuerda). → «<b>La virtud es bella</b>». Recuerda: el atributo concuerda con el sujeto y va en nominativo.</p>'''),
        dict(t='Dativo posesivo', enun=r'''<p>Traduce: <i>τῷ γεωργῷ ἔστιν ἀγρός.</i></p>''',
             sol=r'''<p>Literalmente «para el campesino hay un campo»: el dativo indica el poseedor. → «<b>El campesino tiene un campo</b>».</p>'''),
    ],
    test=[
        dict(q='λύομεν es…', o=[
            ('1.ª plural del presente', True, '«desatamos».'),
            ('3.ª plural', False, 'Sería λύουσι.'),
            ('Infinitivo', False, 'Sería λύειν.'),
            ('1.ª singular', False, 'Sería λύω.')]),
        dict(q='El infinitivo de εἰμί es…', o=[
            ('εἶναι', True, '«ser».'),
            ('εἰμεῖν', False, 'No existe.'),
            ('ἐστί', False, 'Es 3.ª sg.'),
            ('εἰσί', False, 'Es 3.ª pl.')]),
        dict(q='En ἔστι μοι ἵππος, μοι indica…', o=[
            ('El poseedor: «tengo un caballo»', True, 'Dativo posesivo.'),
            ('El CD', False, 'No.'),
            ('El sujeto', False, 'El sujeto es ἵππος.'),
            ('El lugar', False, 'No.')]),
        dict(q='El atributo de εἰμί va en…', o=[
            ('Nominativo', True, 'Concuerda con el sujeto.'),
            ('Acusativo', False, 'No.'),
            ('Genitivo', False, 'No.'),
            ('Dativo', False, 'No.')]),
    ],
    trucos=['Canta las desinencias: -ω, -εις, -ει, -ομεν, -ετε, -ουσι.', 'Busca siempre primero el verbo: te dice persona y número del sujeto.', 'Si hay un dativo de persona con ἐστί, traduce con «tener».'],
    errores=['Poner el atributo en acusativo.', 'Confundir λύει (3.ª sg) con λύειν (infinitivo).', 'Traducir ἔστι μοι como «es para mí» sin adaptar.'],
    videos=[],
    mas=r'''<p>Busca cinco verbos griegos que hayan dejado derivados en castellano (γράφω > gráfico, κινέω > cine) y conjuga su presente.</p>''',
)
