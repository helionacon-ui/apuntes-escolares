from svgs import *
from ._fig import tabla


def figs():
    W, H = 440, 220
    b = arrow_defs()
    ets = [(80, 'CAMELLO', 'carga con el «tú debes»', MU), (220, 'LEÓN', '«yo quiero»: destruye', C5), (360, 'NIÑO', 'inocencia: crea valores', AC)]
    for x, a, e, c in ets:
        b += f'<circle cx="{x}" cy="80" r="46" fill="{c}" opacity=".13"/>' + txt(x, 76, a, c, 13, 'middle', True) + txt(x, 148, e, FG, 11, 'middle')
    b += line(128, 80, 172, 80, FG, 2, arrow=True) + line(268, 80, 312, 80, FG, 2, arrow=True)
    b += txt(W / 2, 190, 'Las tres transformaciones del espíritu (Así habló Zaratustra)', MU, 10.5, 'middle')
    b += txt(W / 2, 208, 'Del nihilismo pasivo a la creación de valores: el superhombre', C6, 11, 'middle', True)
    f1 = svg(W, H, b, 'Las tres transformaciones del espíritu de Nietzsche: camello, león y niño')
    rows = [('Moral de señores', 'bueno = noble, fuerte, afirma la vida', AC),
            ('Moral de esclavos', 'bueno = humilde, débil; nace del resentimiento', C5),
            ('Dios ha muerto', 'caen los valores absolutos: nihilismo', C4),
            ('Voluntad de poder', 'fuerza que crea y supera', C6),
            ('Eterno retorno', '¿querrías vivir tu vida infinitas veces?', C3)]
    f2 = tabla(rows, x2=150, size=11.5, label='Conceptos clave de Nietzsche')
    return [('Camello, león y niño', f1, 'El espíritu se libera de los valores heredados para poder crear otros propios.'),
            ('Mapa de conceptos', f2, 'La genealogía de la moral descubre que los valores tienen un origen humano, no divino.')]


T = dict(
    n=10, id='nietzsche', titulo='Nietzsche: crítica de la cultura occidental y superhombre', bloque='Filosofía contemporánea', saberes=['C2', 'D1'],
    objetivo='Explicar la crítica de Nietzsche a la metafísica, la moral cristiana, la ciencia y el lenguaje, el nihilismo y la muerte de Dios, y sus propuestas: voluntad de poder, eterno retorno y superhombre.',
    flash=[
        'Apolíneo (orden, razón) y dionisíaco (vida, instinto). Sócrates y Platón traicionaron lo dionisíaco.',
        'Crítica a la metafísica: los «trasmundos» (Ideas, cielo) desprecian la vida. El lenguaje y los conceptos falsean la realidad cambiante.',
        'Genealogía de la moral: moral de señores frente a moral de esclavos (resentimiento). Cristianismo = «platonismo para el pueblo».',
        '«Dios ha muerto»: crisis de los valores absolutos → nihilismo (pasivo o activo).',
        'Propuestas: transmutación de los valores, voluntad de poder, eterno retorno, superhombre.',
    ],
    cero=[
        'Nietzsche se preguntó de dónde salen nuestros valores. Su respuesta escandalizó: no vienen del cielo, sino de personas con intereses y miedos.',
        'Creyó que la cultura occidental, desde Platón, había preferido un mundo imaginado a la vida real, con su dolor y su alegría.',
        'Al anunciar que «Dios ha muerto» no celebraba nada: avisaba de que, sin esos valores, había que crear otros.',
    ],
    fondo=[
        ('Contexto y estilo', r'''<p>Friedrich Nietzsche (1844-1900), alemán, catedrático de filología griega en Basilea a los 24 años, abandonó la docencia por su mala salud y vivió como un errante; desde 1889 sufrió una grave enfermedad mental. Escribe con <b>aforismos</b>, metáforas y poesía: es un «filósofo del martillo». Obras: <i>El nacimiento de la tragedia</i> (1872), <i>Sobre verdad y mentira en sentido extramoral</i> (1873), <i>La gaya ciencia</i> (1882), <i>Así habló Zaratustra</i> (1883-1885), <i>Más allá del bien y del mal</i> (1886), <i>La genealogía de la moral</i> (1887), <i>El crepúsculo de los ídolos</i> (1888). Le influyen Schopenhauer y la tragedia griega. Su hermana manipuló su obra, y el nazismo la utilizó de forma interesada; Nietzsche despreciaba el antisemitismo.</p>'''),
        ('La crítica', r'''<p>En la tragedia griega convivían lo <b>apolíneo</b> (forma, medida) y lo <b>dionisíaco</b> (embriaguez vital, caos). <b>Sócrates</b> y <b>Platón</b> impusieron la razón contra la vida y se inventaron un mundo verdadero más allá del sensible. Ese error se repite en el cristianismo («platonismo para el pueblo»), en la filosofía y en la ciencia moderna. Crítica a la <b>metafísica</b>: la realidad es devenir (Heráclito); el «ser», la «sustancia» o el «más allá» son ficciones que niegan la vida. Crítica al <b>conocimiento</b>: los conceptos nacen de igualar lo desigual; la verdad es «un ejército móvil de metáforas» que olvidamos que lo son. Crítica a la <b>moral</b>: con el método <b>genealógico</b> descubre dos orígenes. La <b>moral de señores</b> llama «bueno» a lo noble, fuerte y afirmativo. La <b>moral de esclavos</b>, nacida del <b>resentimiento</b> de los débiles, invierte los valores: llama bueno a lo humilde, compasivo y obediente, y malo a lo fuerte. El cristianismo es su triunfo: una moral <b>antinatural</b> que culpa los instintos.</p>'''),
        ('Muerte de Dios y propuestas', r'''<p>En <i>La gaya ciencia</i>, un loco anuncia que <b>Dios ha muerto</b> y que lo hemos matado nosotros: la fe en los valores absolutos ya no sostiene la cultura. Esto conduce al <b>nihilismo</b>: el <b>pasivo</b> (todo carece de sentido, resignación) y el <b>activo</b> (destruir los viejos valores para crear otros). Nietzsche propone la <b>transmutación de todos los valores</b>, con la vida como criterio. La <b>voluntad de poder</b> es la esencia de la vida: impulso de crecer, crear y superarse, no deseo de dominar a otros. El <b>eterno retorno</b> es una prueba: vivir de tal forma que quisieras repetir tu vida infinitas veces; supone aceptar el destino (<b>amor fati</b>). El <b>superhombre</b> (o transhombre) es quien supera al ser humano actual, crea sus propios valores y afirma la vida en su totalidad. Lo simbolizan las <b>tres transformaciones</b> de Zaratustra: camello, león y niño.</p>
<div class="box trap"><b>Cuidado</b> El superhombre no es una raza ni un dictador: es un ideal de creación de valores y de afirmación de la vida.</div>'''),
    ],
    reel='f-t10-nietzsche', sim=('valores', 'Detector de genealogía', 'Lee un valor (humildad, orgullo, obediencia, creatividad, compasión…) y clasifícalo como moral de señores o de esclavos; el simulador explica la lectura de Nietzsche.'),
    ejemplos=[
        dict(t='Analiza', enun=r'''<p>Explica qué quiere decir Nietzsche con «Dios ha muerto».</p>''',
             sol=r'''<p>No es una afirmación de ateísmo científico, sino un <b>diagnóstico cultural</b>: la sociedad moderna ya no vive según la fe en un fundamento absoluto (Dios, la Verdad, el Bien), aunque aún no lo sabe. Hemos sido nosotros, con la ciencia y la crítica, quienes lo hemos «matado». Las consecuencias son enormes: sin ese fundamento, los valores pierden su base y surge el <b>nihilismo</b>. La tarea es crear valores nuevos que afirmen la vida.</p>'''),
        dict(t='Relaciona', enun=r'''<p>Relaciona la crítica de Nietzsche a Platón.</p>''',
             sol=r'''<p><b>Platón</b>: el mundo verdadero es el inteligible, eterno e inmutable; el sensible es apariencia, y el cuerpo es cárcel del alma. <b>Nietzsche</b> invierte esta jerarquía: el único mundo es el que cambia, el de los sentidos; el «mundo verdadero» es una fábula inventada por cansancio de vivir. Donde Platón ve ascenso de la razón, Nietzsche ve decadencia de los instintos.</p>'''),
        dict(t='Disertación', enun=r'''<p>¿Es la compasión una virtud o una debilidad?</p>''',
             sol=r'''<p>Esquema: <b>Nietzsche</b>: la compasión de la moral de esclavos multiplica el sufrimiento y debilita; sospecha del que ayuda para sentirse superior. <b>Hume</b> o la ética cristiana: la simpatía y la compasión son la base de la moral. <b>Ejemplos</b>: voluntariado de Cruz Roja en la costa de Murcia con la llegada de pateras. <b>Conclusión</b>: la compasión que da autonomía al otro (no la que lo humilla) es una virtud; la crítica de Nietzsche sirve para revisar motivaciones.</p>'''),
    ],
    test=[
        dict(q='Para Nietzsche, el cristianismo es…', o=[
            ('«Platonismo para el pueblo»', True, 'Traslada el trasmundo platónico a la religión.'),
            ('La moral de señores', False, 'Es moral de esclavos.'),
            ('La afirmación de la vida', False, 'La niega.'),
            ('Una forma de voluntad de poder sana', False, 'No.')]),
        dict(q='El eterno retorno funciona como…', o=[
            ('Prueba para afirmar la vida', True, '¿Querrías repetirla?'),
            ('Teoría física comprobada', False, 'No.'),
            ('Promesa de un más allá', False, 'No.'),
            ('Ciclo económico', False, 'No.')]),
        dict(q='En la metáfora de las tres transformaciones, el león…', o=[
            ('Destruye los viejos valores', True, '«Yo quiero».'),
            ('Crea valores nuevos', False, 'Eso es el niño.'),
            ('Carga con los deberes', False, 'Eso es el camello.'),
            ('Es el superhombre', False, 'No.')]),
        dict(q='Para Nietzsche la verdad es…', o=[
            ('Un ejército móvil de metáforas', True, 'Ficciones útiles olvidadas.'),
            ('Lo claro y distinto', False, 'Descartes.'),
            ('Adecuación a las Ideas', False, 'Platón.'),
            ('Lo que dice la mayoría', False, 'No.')]),
    ],
    trucos=['Nietzsche está contra todos: Platón, el cristianismo, Kant… En la relación, elige uno y explica qué rechaza.', 'Ordena: crítica (metafísica, moral, conocimiento) → muerte de Dios → nihilismo → propuestas.', 'Usa la lógica camello-león-niño para explicar el nihilismo activo.'],
    errores=['Decir que Nietzsche era nazi o antisemita.', 'Confundir voluntad de poder con deseo de mandar sobre otros.', 'Pensar que «Dios ha muerto» es solo una frase atea.'],
    videos=[('_TGWTlDjl6Q', 'Nietzsche (más fácil de lo que piensas)', 'Titi CLB'), ('_a7hLvi3MTw', 'Friedrich Nietzsche: introducción', 'Rafael Aragüés')],
    mas=r'''<p>Para profundizar sin prisa: <i>Así habló Zaratustra</i> es una obra literaria; empieza por el prólogo y el discurso «De las tres transformaciones». Compara con los fragmentos de la antología oficial de la PAU.</p>''',
)
