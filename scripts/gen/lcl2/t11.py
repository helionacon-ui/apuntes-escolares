from svgs import *


def figs():
    b = arrow_defs()
    b += f'<circle cx="210" cy="60" r="34" fill="{C4}" opacity=".85"/>' + txt(210, 58, 'BERNARDA', '#fff', 12, bold=True) + txt(210, 74, '60 años', '#fff', 10)
    hijas = [('Angustias', '39'), ('Magdalena', '30'), ('Amelia', '27'), ('Martirio', '24'), ('Adela', '20')]
    for k, (n, e) in enumerate(hijas):
        x = 42 + k * 84
        c = C6 if n == 'Adela' else (C3 if n in ('Angustias', 'Martirio') else MU)
        b += line(210, 94, x, 128, MU, 1.2) + f'<rect x="{x - 38}" y="128" width="76" height="34" rx="8" fill="{c}" opacity=".2" stroke="{c}"/>' + txt(x, 144, n, FG, 11.5, bold=True) + txt(x, 157, e + ' años', MU, 10)
    b += f'<rect x="150" y="196" width="120" height="30" rx="15" fill="none" stroke="{AC}" stroke-dasharray="5 4" stroke-width="2"/>' + txt(210, 216, 'Pepe el Romano', AC, 12, bold=True)
    b += line(42, 162, 170, 198, C3, 1.5, '4 3') + txt(70, 190, 'novia', C3, 10.5)
    b += line(378, 162, 262, 198, C6, 2) + txt(350, 190, 'amante', C6, 10.5, bold=True)
    b += line(294, 162, 250, 198, C3, 1.5, '2 3') + txt(300, 182, 'celos', C3, 10.5)
    b += txt(40, 30, 'La Poncia', MU, 12, bold=True) + txt(40, 46, 'criada', MU, 10) + txt(380, 30, 'María Josefa', MU, 12, bold=True) + txt(380, 46, 'madre, loca', MU, 10)
    f1 = svg(420, 236, b, 'Mapa de personajes de La casa de Bernarda Alba')
    sim = [('Negro', 'luto, muerte, represión', '#333'), ('Blanco', 'casa encalada, pureza aparente', '#bbb'), ('Verde', 'vestido de Adela: deseo y rebeldía', C6), ('Bastón', 'autoridad de Bernarda', C4), ('Agua / sed', 'deseo insatisfecho', AC), ('Caballo garañón', 'fuerza sexual', C3), ('Muros', 'encierro y apariencias', C5)]
    b = ''
    for k, (n, t, c) in enumerate(sim):
        y = 8 + k * 30
        b += f'<rect x="8" y="{y}" width="24" height="24" rx="4" fill="{c}" opacity=".8"/>' + txt(42, y + 17, n, FG, 12.5, 'start', True) + txt(160, y + 17, t, MU, 12, 'start')
    f2 = svg(420, 222, b, 'Símbolos principales de La casa de Bernarda Alba')
    return [('Personajes', f1, 'Bernarda impone ocho años de luto. Pepe el Romano, que nunca sale a escena, pretende a Angustias por su dinero y se cita con Adela.'),
            ('Símbolos', f2, 'Lorca carga de sentido los colores, los objetos y los espacios: la casa es una cárcel.')]


T = dict(
    n=11, id='teatro', titulo='El teatro del siglo XX: La casa de Bernarda Alba', bloque='Educación literaria', saberes=['C3', 'C1'],
    objetivo='Situar a García Lorca y La casa de Bernarda Alba en el teatro español del siglo XX, explicar su argumento, personajes, temas, símbolos y lenguaje dramático, y comentar una escena.',
    flash=[
        'Federico García Lorca (Fuente Vaqueros 1898 – asesinado en 1936). La casa de Bernarda Alba: terminada en junio de 1936, estrenada en 1945 en Buenos Aires.',
        'Subtítulo: «Drama de mujeres en los pueblos de España». Tres actos; solo personajes femeninos en escena.',
        'Temas: autoritarismo, honra y apariencias, represión del deseo, libertad frente a tradición, condición de la mujer.',
        'Símbolos: colores (negro, blanco, verde), bastón, agua y sed, caballo, muros.',
        'Lenguaje: prosa poética, réplicas breves y tensas, acotaciones simbólicas; realismo con intensidad trágica.',
    ],
    cero=[
        'Bernarda acaba de enterrar a su segundo marido y encierra a sus cinco hijas en casa durante ocho años de luto. Todas desean salir y casarse, pero Bernarda solo piensa en el «qué dirán».',
        'Pepe el Romano, el mozo más guapo del pueblo, pide la mano de Angustias, la mayor y la única con dinero, pero de noche se ve con Adela, la pequeña.',
        'La obra es una tragedia sobre la falta de libertad. Termina con la muerte de Adela y con la orden de Bernarda: silencio.',
    ],
    fondo=[
        ('Lorca y su teatro', r'''<p>Lorca, de la Generación del 27, dirigió el grupo teatral universitario La Barraca y escribió farsas, dramas y tragedias rurales: <i>Bodas de sangre</i> (1933), <i>Yerma</i> (1934) y <i>La casa de Bernarda Alba</i> (1936). En todas, el deseo choca contra una norma social que lo aplasta.</p>'''),
        ('Estructura y argumento', r'''<p><b>Acto I</b>: tras el funeral, Bernarda impone el luto; se anuncia el compromiso de Angustias. <b>Acto II</b>: celos y tensión; desaparece el retrato de Pepe de la habitación de Angustias y aparece entre las cosas de Martirio. <b>Acto III</b>: Martirio descubre a Adela con Pepe; Bernarda dispara contra él; Martirio dice que ha muerto y Adela se suicida. Bernarda ordena que digan que murió virgen y exige silencio.</p>
<blockquote class="texto"><p>BERNARDA. —¡Silencio!</p></blockquote>'''),
        ('Personajes y lenguaje', r'''<p><b>Bernarda</b>: tiranía y obsesión por la honra. <b>Adela</b>: rebeldía y deseo de vivir. <b>Martirio</b>: envidia y frustración. <b>La Poncia</b>: criada, voz del pueblo y de la prudencia. <b>María Josefa</b>: la locura que dice verdades (quiere casarse y tener hijos). Los nombres son simbólicos (Angustias, Martirio, Adela).</p>
<div class="box key"><b>Idea clave</b> Pepe el Romano no aparece nunca: es el deseo que está fuera de los muros.</div>'''),
    ],
    reel='l-t11-bernarda', sim=('bernarda', 'Explorador de símbolos', 'Elige un símbolo o un personaje: verás qué representa, en qué momentos aparece y una pregunta tipo PAU para practicar.'),
    ejemplos=[
        dict(t='Escena del abanico (acto I)', enun=r'Explica el sentido de la escena en que Bernarda tira al suelo un abanico de flores rojas y verdes y exige uno negro.',
             sol=r'''<p>Al principio de la obra, Bernarda rechaza el abanico de colores que le ofrecen y pide uno negro: impone el luto incluso en los objetos. Los colores vivos simbolizan la vida y el deseo; el negro, la muerte y la represión. La escena anticipa el conflicto entre la autoridad de Bernarda y la vitalidad de sus hijas, sobre todo de Adela.</p>'''),
        dict(t='Tema principal', enun=r'Enuncia el tema de la obra en una línea y relaciónalo con su época.',
             sol=r'''<p class="sol-ok">El enfrentamiento entre el autoritarismo y la libertad individual, en una sociedad rural dominada por la honra.</p><p>Escrita en 1936, puede leerse también como reflejo de una España dividida entre la tradición y la modernidad.</p>'''),
        dict(t='Final', enun=r'¿Por qué Bernarda insiste en que Adela «ha muerto virgen»?',
             sol=r'''<p>Porque para ella importa más la honra y la apariencia que la vida y el dolor de su hija. El final cierra la obra con la misma palabra con que había impuesto su ley: silencio.</p>'''),
    ],
    test=[
        dict(q='¿Cuántos años de luto impone Bernarda?', o=[
            ('Ocho', True, 'Como era costumbre en su familia.'),
            ('Uno', False, 'No.'),
            ('Tres', False, 'No.'),
            ('Toda la vida', False, 'Dice ocho años.')]),
        dict(q='El color verde se asocia a…', o=[
            ('Adela: deseo y rebeldía', True, 'Su vestido verde.'),
            ('El luto', False, 'Ese es el negro.'),
            ('Bernarda', False, 'Ella viste de negro.'),
            ('La pureza', False, 'Ese es el blanco.')]),
        dict(q='Pepe el Romano…', o=[
            ('No aparece nunca en escena', True, 'Solo se le oye o se le nombra.'),
            ('Es el marido de Bernarda', False, 'El marido ha muerto.'),
            ('Mata a Adela', False, 'Adela se suicida.'),
            ('Es el hermano de la Poncia', False, 'No.')]),
        dict(q='La obra se estrenó…', o=[
            ('En 1945 en Buenos Aires', True, 'Por la compañía de Margarita Xirgu.'),
            ('En 1936 en Madrid', False, 'Lorca fue asesinado antes.'),
            ('En 1933 en Granada', False, 'No.'),
            ('Nunca', False, 'Sí se estrenó.')]),
    ],
    trucos=['Plantilla: localización en la obra → tema de la escena → personajes → símbolos → lenguaje → relación con el conjunto.', 'Cita una acotación: en Lorca son muy simbólicas.', 'Relaciona siempre con el tema del autoritarismo y la libertad.'],
    errores=['Contar el argumento entero en vez de comentar la escena.', 'Confundir a Martirio con Angustias.', 'Olvidar que es una obra de 1936 (contexto).'],
    videos=[('GcmqsUjw9Vw', 'Análisis express de La casa de Bernarda Alba', 'Cultura Literaria con Alberto Sánchez Argüello'),
            ('ZFW7whI4sjk', 'La casa de Bernarda Alba: análisis', 'Demiurgo: Literatura Española')],
    mas=r'''<p>Puedes leer la obra completa en la <a href="https://www.cervantesvirtual.com/" rel="noopener" target="_blank">Biblioteca Virtual Miguel de Cervantes</a>. El Centro Federico García Lorca de Granada organiza exposiciones sobre su vida.</p>''',
)
