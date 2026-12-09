from svgs import *


def figs():
    obras = [(1942, 'La familia de|Pascual Duarte', 'tremendismo', C4), (1945, 'Nada', 'existencial', C6), (1951, 'La colmena', 'realismo social', C3), (1962, 'Tiempo de|silencio', 'experimental', C5), (1967, 'Cien años|de soledad', 'realismo mágico', AC), (1981, 'Crónica de una|muerte anunciada', 'boom', AC)]
    b = line(20, 100, 400, 100, FG, 3)
    for k, (a, t, c2, c) in enumerate(obras):
        x = 45 + k * 66
        up = k % 2 == 0
        destac = t in ('Nada', 'Crónica de una|muerte anunciada')
        b += f'<circle cx="{x}" cy="100" r="{8 if destac else 5}" fill="{c}"/>' + line(x, 100, x, 76 if up else 124, c, 1.5)
        ls = t.split('|')
        if up:
            b += txt(x, 70, str(a), c, 12, bold=True) + ''.join(txt(x, 56 - 13 * (len(ls) - 1 - j), l, FG, 10.5, bold=destac) for j, l in enumerate(ls)) + txt(x, 56 - 13 * len(ls), c2, MU, 9.5)
        else:
            b += txt(x, 140, str(a), c, 12, bold=True) + ''.join(txt(x, 155 + 13 * j, l, FG, 10.5, bold=destac) for j, l in enumerate(ls)) + txt(x, 155 + 13 * len(ls), c2, MU, 9.5)
    f1 = svg(420, 195, b, 'Línea del tiempo de la narrativa en español del siglo XX con Nada y Crónica de una muerte anunciada')
    filas = [('', 'Nada (1945)', 'Crónica… (1981)'), ('Autor', 'Carmen Laforet', 'Gabriel García Márquez'), ('Narrador', 'Andrea adulta (1.ª pers.)', 'testigo que investiga'), ('Tiempo', 'un curso, posguerra', 'una mañana; 27 años después'), ('Espacio', 'Barcelona, calle de Aribau', 'pueblo del Caribe colombiano'), ('Temas', 'soledad, libertad, hambre', 'honor, fatalidad, culpa'), ('Estructura', 'tres partes', 'cinco capítulos, circular')]
    b = ''
    for k, (a, n, c) in enumerate(filas):
        y = 8 + k * 30
        if k:
            b += f'<rect x="8" y="{y}" width="404" height="26" rx="4" fill="{LN}" opacity="{.3 if k % 2 else .12}"/>'
        hdr = k == 0
        b += txt(16, y + 18, a, MU, 11.5, 'start', True) + txt(100, y + 18, n, C6 if hdr else FG, 12 if hdr else 11, 'start', hdr) + txt(262, y + 18, c, AC if hdr else FG, 12 if hdr else 11, 'start', hdr)
    f2 = svg(420, 222, b, 'Comparación entre Nada y Crónica de una muerte anunciada')
    return [('Narrativa del siglo XX', f1, 'De la novela existencial de la posguerra española al «boom» hispanoamericano.'),
            ('Dos novelas, dos narradores', f2, 'Las dos usan un narrador en primera persona que recuerda; pero Andrea cuenta su propia historia y el narrador de Crónica reconstruye la de otros.')]


T = dict(
    n=12, id='narrativa', titulo='La narrativa del siglo XX: Nada y Crónica de una muerte anunciada', bloque='Educación literaria', saberes=['C4', 'C1'],
    objetivo='Situar Nada y Crónica de una muerte anunciada en la narrativa del siglo XX, y explicar su argumento, personajes, temas, narrador, tiempo y espacio para comentar un fragmento.',
    flash=[
        'Nada (1945), de Carmen Laforet: premio Nadal; Andrea llega a Barcelona a estudiar y vive en la casa familiar de la calle de Aribau.',
        'Novela existencial de posguerra: hambre, violencia doméstica, soledad y búsqueda de libertad; narradora en 1.ª persona retrospectiva.',
        'Crónica de una muerte anunciada (1981), de García Márquez: los gemelos Vicario matan a Santiago Nasar para vengar el honor de su hermana Ángela; todo el pueblo lo sabe y nadie lo impide.',
        'Estructura circular y prolepsis: se sabe el final desde la primera línea. Temas: honor, destino, culpa colectiva.',
        'Pregunta tipo PAU: personajes, temas y técnica narrativa a partir de un fragmento.',
    ],
    cero=[
        'Las dos novelas cuentan historias en las que un grupo (una familia, un pueblo) asfixia a las personas.',
        'En Nada, una joven de 18 años descubre que la Barcelona de sus sueños es, tras la guerra, una casa sucia y violenta llena de parientes amargados. Al final se marcha a Madrid con la esperanza de una vida nueva.',
        'En Crónica, un narrador vuelve a su pueblo años después para entender cómo pudo ocurrir un asesinato que todos sabían que iba a suceder.',
    ],
    fondo=[
        ('Nada, de Carmen Laforet', r'''<p><b>Personajes</b>: Andrea (narradora), la abuela, los tíos Román (músico, manipulador) y Juan (violento), Gloria (mujer de Juan), la tía Angustias (rígida y religiosa) y Ena (amiga de la universidad). <b>Estructura</b>: tres partes (la casa de Aribau; la amistad con Ena; el desenlace con la muerte de Román y la marcha). <b>Temas</b>: la decadencia de la burguesía tras la guerra, el hambre, la violencia, la soledad y la amistad como salvación.</p>'''),
        ('Crónica de una muerte anunciada', r'''<p><b>Argumento</b>: Bayardo San Román devuelve a Ángela Vicario a su casa la noche de bodas porque no es virgen; ella nombra a Santiago Nasar y sus hermanos Pedro y Pablo lo matan a la mañana siguiente. <b>Técnica</b>: narrador-investigador que reconstruye los hechos con testimonios, estilo periodístico, tiempo fragmentado y anticipaciones. <b>Temas</b>: el código del honor, el destino trágico, la responsabilidad colectiva y la crítica social.</p>'''),
        ('Comentar un fragmento', r'''<p>Sitúa el fragmento en la obra, identifica el tema, explica la función del narrador (qué sabe, desde cuándo cuenta) y los recursos (descripción, diálogo, símbolos), y relaciónalo con el conjunto.</p>
<div class="box trap"><b>Cuidado</b> No cuentes toda la novela: céntrate en el fragmento y usa el argumento solo para situarlo.</div>'''),
    ],
    reel='l-t12-narrativa', sim=('narrativa', 'Compara las dos novelas', 'Elige un aspecto (narrador, tiempo, espacio, personajes, temas, final): verás cómo lo trata cada novela y una pregunta para practicar.'),
    ejemplos=[
        dict(t='Narrador en Nada', enun=r'Explica el tipo de narrador de Nada y su efecto.',
             sol=r'''<p>Narradora protagonista en primera persona: Andrea adulta recuerda el año que pasó en Barcelona. Combina la mirada ingenua de la joven con la reflexión de la adulta; el lector conoce la casa de Aribau a través de sus sensaciones, lo que intensifica la atmósfera de asfixia.</p>'''),
        dict(t='Estructura de Crónica', enun=r'¿Por qué se dice que Crónica de una muerte anunciada tiene una estructura circular?',
             sol=r'''<p>Empieza anunciando la muerte de Santiago Nasar y termina con su asesinato narrado en detalle. Entre medias, el narrador retrocede y avanza en el tiempo. El interés no está en qué pasará, sino en cómo y por qué nadie lo evitó.</p>'''),
        dict(t='Comparar temas', enun=r'Relaciona un tema común a las dos novelas.',
             sol=r'''<p>La presión del grupo sobre el individuo: en Nada, la familia y la sociedad de posguerra limitan la libertad de Andrea; en Crónica, el código del honor del pueblo empuja a los gemelos a matar y al resto a callar. En ambas, las apariencias pesan más que las personas.</p>'''),
    ],
    test=[
        dict(q='¿Qué premio ganó Nada?', o=[
            ('El premio Nadal (1944)', True, 'Fue su primera edición; se publicó en 1945.'),
            ('El Cervantes', False, 'No.'),
            ('El Planeta', False, 'No existía aún.'),
            ('El Nobel', False, 'No.')]),
        dict(q='En Crónica, ¿quiénes matan a Santiago Nasar?', o=[
            ('Los gemelos Pedro y Pablo Vicario', True, 'Para vengar el honor de su hermana.'),
            ('Bayardo San Román', False, 'Es el marido que devuelve a Ángela.'),
            ('El narrador', False, 'Es un testigo.'),
            ('Nadie: muere de accidente', False, 'Es asesinado.')]),
        dict(q='La casa de Andrea en Barcelona está en la calle…', o=[
            ('Aribau', True, 'Escenario principal.'),
            ('Las Ramblas', False, 'No.'),
            ('Gran Vía', False, 'No.'),
            ('Diagonal', False, 'No.')]),
        dict(q='La técnica de anunciar el final al principio se llama…', o=[
            ('Prolepsis o anticipación', True, 'Adelanta hechos.'),
            ('Analepsis', False, 'Eso es volver atrás.'),
            ('In medias res', False, 'Empezar en mitad de la acción.'),
            ('Monólogo interior', False, 'No.')]),
    ],
    trucos=['Prepara una ficha de cada novela: autor, fecha, narrador, tiempo, espacio, personajes, temas, estructura.', 'Aprende tres o cuatro escenas clave de cada una para situar fragmentos.', 'Usa términos de narratología: narrador, focalización, analepsis, prolepsis.'],
    errores=['Confundir autor y narrador.', 'Resumir la novela entera.', 'Situar Nada en la Guerra Civil: transcurre en la posguerra.'],
    videos=[('h5-QMxwYU0A', 'Nada, de Carmen Laforet: resumen y análisis', 'CULTURE & EDUCATION'),
            ('mwlP1aO4j1w', 'Crónica de una muerte anunciada: análisis y resumen', 'Quiero saber...')],
    mas=r'''<p>Nada se publicó en 1945, cuando Carmen Laforet tenía 23 años; García Márquez recibió el Nobel en 1982, un año después de publicar Crónica. Para leer críticas y entrevistas, el <a href="https://cvc.cervantes.es/" rel="noopener" target="_blank">Centro Virtual Cervantes</a> es una buena puerta.</p>''',
)
