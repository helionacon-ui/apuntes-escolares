from svgs import *


def figs():
    hitos = [(1910, 'Orihuela', AC), (1933, 'Perito en lunas', C3), (1936, 'El rayo que no cesa', C4), (1937, 'Vientos del pueblo', C6), (1939, 'Cárcel', C5), (1942, 'Muere', MU)]
    b = line(20, 110, 400, 110, FG, 3)
    for k, (a, t, c) in enumerate(hitos):
        x = 45 + k * 66
        up = k % 2 == 0
        b += f'<circle cx="{x}" cy="110" r="7" fill="{c}"/>' + line(x, 110, x, 70 if up else 150, c, 1.5)
        b += txt(x, 62 if up else 168, str(a), c, 13, bold=True) + txt(x, 44 if up else 186, t, FG, 11.5)
    f1 = svg(420, 200, b, 'Cronología de la vida y la obra de Miguel Hernández')
    def esc(y, sil, total, nota):
        s, x = '', 12
        for k, p in enumerate(sil):
            w = 7.5 * len(p) + 9
            s += f'<rect x="{x}" y="{y}" width="{w}" height="28" rx="5" fill="{C6 if "‿" in p else AC}" opacity=".16"/>' + txt(x + w / 2, y + 19, p, FG, 12, bold=True) + txt(x + w / 2, y + 42, str(k + 1), MU, 10)
            x += w + 3
        return s + txt(410, y + 19, total, C4, 13, 'end', True) + txt(12, y + 62, nota, MU, 11, 'start')
    b = esc(10, ['No', 'ce', 'sa', 'rá‿es', 'te', 'ra', 'yo', 'que', 'me‿ha', 'bi', 'ta'], '11', 'Endecasílabo: dos sinalefas (en verde); termina en llana, no se suma nada.')
    b += esc(100, ['An', 'da', 'lu', 'ces', 'de', 'Ja', 'én'], '7 + 1 = 8', 'Octosílabo: termina en palabra aguda (Jaén), se suma una sílaba.')
    f2 = svg(420, 180, b, 'Medición de un endecasílabo y un octosílabo de Miguel Hernández')
    return [('Vida y obra', f1, 'Su poesía pasa del juego culto de Perito en lunas al amor trágico de El rayo que no cesa y al compromiso de la guerra en Vientos del pueblo.'),
            ('Medir versos', f2, 'Sinalefa: la vocal final de una palabra se une a la inicial de la siguiente. Aguda: +1. Esdrújula: −1.')]


T = dict(
    n=10, id='poesia', titulo='La poesía del siglo XX: Miguel Hernández', bloque='Educación literaria', saberes=['C2', 'C1'],
    objetivo='Situar la poesía de Miguel Hernández en su contexto (Generación del 27, Guerra Civil), explicar los temas, símbolos y formas de El rayo que no cesa y Vientos del pueblo, y comentar un poema con su métrica y sus recursos.',
    flash=[
        'Miguel Hernández (Orihuela 1910 – Alicante 1942): poeta autodidacta, cercano a la Generación del 27.',
        'El rayo que no cesa (1936): amor y pena; sonetos; símbolos del rayo, el toro, el cuchillo y la sangre.',
        'Vientos del pueblo (1937): poesía de guerra, comprometida y popular («Aceituneros», «El niño yuntero»).',
        'Métrica: soneto (14 endecasílabos, ABBA ABBA CDC DCD), romance (octosílabos, rima asonante en pares).',
        'Recursos: metáfora, hipérbole, anáfora, paralelismo, encabalgamiento, apóstrofe.',
    ],
    cero=[
        'Miguel Hernández fue pastor de cabras en Orihuela y llegó a ser uno de los grandes poetas en español aprendiendo casi solo, leyendo a los clásicos.',
        'Su vida y su obra están unidas a la de España en los años treinta: el amor, la Guerra Civil, la cárcel y la muerte con 31 años.',
        'En la PAU de Murcia sus poemas aparecen como texto literario: hay que situarlo, explicar el tema y comentar cómo está escrito.',
    ],
    fondo=[
        ('Contexto: el 27 y la guerra', r'''<p>La Generación del 27 (Lorca, Alberti, Cernuda, Aleixandre…) une tradición y vanguardia. Hernández, algo más joven, admira a Góngora y a Quevedo, se relaciona con Neruda y Aleixandre en Madrid y, con la guerra, se convierte en poeta del pueblo en el bando republicano.</p>'''),
        ('El rayo que no cesa (1936)', r'''<p>Libro de amor doloroso, en su mayoría sonetos. El amor es una herida, un destino trágico; la pena es constante. Símbolos: el <b>rayo</b> (pasión que no para), el <b>toro</b> (fuerza y destino trágico del enamorado), el <b>cuchillo</b> y la <b>sangre</b> (dolor), el <b>limón</b> (deseo).</p>
<blockquote class="texto"><p>No cesará este rayo que me habita<br>el corazón de exasperadas fieras<br>y de fraguas coléricas y herreras<br>donde el metal más fresco se marchita.</p></blockquote>'''),
        ('Vientos del pueblo (1937)', r'''<p>Poesía de urgencia, para leerse en el frente o en la radio: versos largos o romances, tono exaltado, apóstrofes al pueblo y denuncia de la explotación.</p>
<blockquote class="texto"><p>Andaluces de Jaén,<br>aceituneros altivos,<br>decidme en el alma: ¿quién,<br>quién levantó los olivos?</p></blockquote>
<div class="box key"><b>Idea clave</b> Del «yo» amoroso de El rayo al «nosotros» colectivo de Vientos del pueblo: cambia el tema, se mantiene la intensidad.</div>'''),
    ],
    reel='l-t10-hernandez', sim=('metrica', 'Medidor de versos', 'Escribe un verso o elige uno de Miguel Hernández: el medidor separa las sílabas, marca las sinalefas, aplica la regla del acento final y te dice el nombre del verso.'),
    ejemplos=[
        dict(t='Métrica de un cuarteto', enun=r'Mide y da la rima del primer cuarteto de «No cesará este rayo que me habita» (arriba).',
             sol=r'''<p>Los cuatro versos son endecasílabos (no-ce-sa-rá‿es-te-ra-yo-que-me‿ha-bi-ta = 11). Rima consonante: habita / marchita (A), fieras / herreras (B): <b>ABBA</b>, cuarteto del soneto.</p>'''),
        dict(t='Tema y recursos de «Aceituneros»', enun=r'Explica el tema y dos recursos de la primera estrofa de «Aceituneros».',
             sol=r'''<p>Tema: la denuncia de que los jornaleros que trabajan los olivos no son sus dueños, y la llamada a que tomen conciencia. Recursos: <b>apóstrofe</b> («Andaluces de Jaén»), <b>pregunta retórica</b> con <b>anadiplosis</b> («¿quién, / quién levantó…»). Octosílabos con rima consonante alterna ABAB (Jaén / quién, altivos / olivos).</p>'''),
        dict(t='Símbolos', enun=r'¿Qué significa el toro en El rayo que no cesa?',
             sol=r'''<p>El poeta se identifica con el toro: fuerza, virilidad y nobleza, pero también destino trágico (nace para morir en la plaza) y pena de amor. Es su doble poético.</p>'''),
    ],
    test=[
        dict(q='«No cesará este rayo que me habita» tiene…', o=[
            ('11 sílabas', True, 'Dos sinalefas; llana.'),
            ('13 sílabas', False, 'Faltan las sinalefas.'),
            ('8 sílabas', False, 'No.'),
            ('12 sílabas', False, 'No.')]),
        dict(q='El rayo que no cesa se publicó en…', o=[
            ('1936', True, 'Justo antes de la guerra.'),
            ('1933', False, 'Ese es Perito en lunas.'),
            ('1937', False, 'Ese es Vientos del pueblo.'),
            ('1942', False, 'Murió ese año.')]),
        dict(q='En un verso que termina en palabra esdrújula…', o=[
            ('Se resta una sílaba', True, 'Esdrújula: −1.'),
            ('Se suma una sílaba', False, 'Eso es la aguda.'),
            ('No cambia', False, 'Eso es la llana.'),
            ('Se suman dos', False, 'No.')]),
        dict(q='El tono de Vientos del pueblo es…', o=[
            ('Comprometido y exaltado', True, 'Poesía de guerra.'),
            ('Intimista y amoroso', False, 'Ese es El rayo que no cesa.'),
            ('Humorístico', False, 'No.'),
            ('Gongorino y hermético', False, 'Eso es Perito en lunas.')]),
    ],
    trucos=['Plantilla de comentario: autor y obra → tema → estructura → métrica → recursos con efecto → valoración.', 'Para medir: separa sílabas, mira sinalefas y la última palabra.', 'Cita siempre el verso del recurso.'],
    errores=['Contar sílabas gramaticales sin sinalefas.', 'Hacer una lista de figuras sin explicar su efecto.', 'Confundir el periodo de El rayo con el de la guerra.'],
    videos=[('RYC_43Q9GDI', 'El rayo que no cesa (lectura completa en voz alta)', 'Los Libros Nos Hacen Libres'),
            ('zpnZyqA1J2U', 'El rayo que no cesa, de Miguel Hernández', 'SpainEdOffice')],
    mas=r'''<p>La <a href="https://www.cervantesvirtual.com/portales/miguel_hernandez/" rel="noopener" target="_blank">Biblioteca Virtual Miguel de Cervantes</a> tiene un portal dedicado al poeta. Su casa museo está en Orihuela, a menos de una hora de Murcia.</p>''',
)
