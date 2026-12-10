from svgs import *
from ._fig import tabla, rejilla


def figs():
    cab = ['Ilustración', 'Romanticismo']
    filas = [('Guía', ['la razón', 'el sentimiento']), ('Ideal', ['orden, norma', 'libertad, rebeldía']), ('Naturaleza', ['ordenada, útil', 'salvaje, reflejo del alma']),
             ('Época preferida', ['presente, progreso', 'Edad Media, lugares exóticos']), ('Héroe', ['ciudadano razonable', 'rebelde, solitario, maldito']), ('Final', ['moraleja', 'a menudo trágico'])]
    f1 = rejilla(cab, filas, w0=110, cw=150, rh=24, size=12, label='Dos actitudes')
    rows = [('Goethe', 'Werther (1774), Fausto', AC), ('Mary Shelley', 'Frankenstein (1818)', C2), ('Byron', 'el héroe rebelde y aventurero', C3),
            ('Victor Hugo', 'Nuestra Señora de París, Los miserables', C4), ('Edgar Allan Poe', 'cuentos de terror y misterio', C5), ('Pushkin', 'Eugenio Oneguin', C6)]
    f2 = tabla(rows, x2=130, size=12, label='Autores románticos')
    return [('Ilustración y Romanticismo', f1, 'El Romanticismo reaccionó contra el racionalismo: el yo, la emoción y la libertad pasan al centro.'),
            ('Autores clave', f2, 'De Alemania e Inglaterra el Romanticismo se extendió por toda Europa y América.')]


T = dict(
    n=7, id='romanticismo', titulo='El Romanticismo', bloque='Siglo XIX', saberes=['B3', 'B4', 'B5'],
    objetivo='Caracterizar el Romanticismo frente a la Ilustración, conocer sus autores y obras principales en Alemania, Inglaterra, Francia, Rusia y Estados Unidos y analizar los temas del yo, la naturaleza, la rebeldía y lo sobrenatural.',
    flash=[
        'Romanticismo (finales del XVIII-mediados del XIX): sentimiento, libertad, yo.',
        'Goethe: Las penas del joven Werther, Fausto.',
        'Mary Shelley: Frankenstein; Poe: el cuento de terror moderno.',
        'Victor Hugo: Los miserables; Byron: el héroe rebelde.',
        'Temas: amor imposible, naturaleza, noche, muerte, pasado medieval, exotismo.',
    ],
    cero=[
        'Los románticos pensaban que el corazón vale más que la razón.',
        'Les atraían las ruinas, las tormentas, los cementerios y los amores imposibles.',
        'Frankenstein y Drácula vienen de la estela romántica.',
    ],
    fondo=[
        ('Qué es el Romanticismo', r'''<p>El <b>Romanticismo</b> nació en Alemania e Inglaterra a finales del siglo XVIII como reacción contra el racionalismo ilustrado. Pone en el centro el <b>yo</b> y sus emociones, la <b>libertad</b> (artística, política, personal), la <b>imaginación</b> y lo <b>irracional</b>. La naturaleza deja de ser un jardín ordenado y se vuelve salvaje, reflejo del estado de ánimo del poeta. Los románticos admiraban la Edad Media, las leyendas y los países exóticos, y crearon el héroe rebelde y solitario que choca con la sociedad.</p>'''),
        ('Alemania e Inglaterra', r'''<p>El movimiento alemán <b>Sturm und Drang</b> («tempestad e ímpetu») anticipó el Romanticismo. <b>Goethe</b> escribió <b>Las penas del joven Werther</b> (1774), novela epistolar sobre un joven que se suicida por un amor imposible, y <b>Fausto</b>, el sabio que pacta con el diablo para conocerlo todo. En Inglaterra, Wordsworth y Coleridge renovaron la poesía con la naturaleza y lo cotidiano; <b>Byron</b> encarnó el héroe aventurero y rebelde; <b>Mary Shelley</b> publicó <b>Frankenstein o el moderno Prometeo</b> (1818), en el que un científico crea un ser vivo y lo abandona: es a la vez novela gótica y primera gran obra de ciencia ficción.</p>
<div class="box trap"><b>Cuidado</b> Frankenstein es el científico, Victor Frankenstein, no la criatura, que en la novela no tiene nombre.</div>'''),
        ('Francia, Rusia y Estados Unidos', r'''<p>En Francia, <b>Victor Hugo</b> fue la gran figura: en <b>Nuestra Señora de París</b> el jorobado Quasimodo ama a Esmeralda; en <b>Los miserables</b>, el expresidiario Jean Valjean busca redimirse perseguido por el inspector Javert. Alejandro <b>Dumas</b> popularizó la novela histórica de aventuras (<i>Los tres mosqueteros</i>). En Rusia, <b>Pushkin</b> escribió <i>Eugenio Oneguin</i>, novela en verso. En Estados Unidos, <b>Edgar Allan Poe</b> creó el cuento de terror psicológico (<i>El corazón delator</i>, <i>La caída de la casa Usher</i>) y el relato policíaco con el detective Dupin.</p>'''),
        ('Temas y pervivencia', r'''<p>Los temas románticos (el <b>amor imposible</b>, la <b>muerte</b>, la noche, las ruinas, el doble, el pacto con el diablo, la criatura que se rebela contra su creador) siguen vivos en la novela gótica, el cine de terror, el cómic y las series. Muchos personajes románticos (Fausto, Frankenstein, Quasimodo, los mosqueteros) se han convertido en mitos modernos.</p>'''),
    ],
    reel='lit1-t7-romanticismo', sim=('movimientos', '¿Qué movimiento es?', 'Lee un rasgo o una situación y decide si pertenece al Romanticismo, al Realismo, a la Ilustración o al Simbolismo.'),
    ejemplos=[
        dict(t='Rasgos románticos', enun=r'''<p>Señala tres rasgos románticos en Werther.</p>''',
             sol=r'''<p>1) El <b>yo</b> y sus emociones en primer plano (es una novela epistolar en primera persona). 2) El <b>amor imposible</b> por Lotte, prometida con otro. 3) La <b>naturaleza</b> como reflejo del ánimo, y el final trágico con el suicidio, que expresa el choque entre el individuo y la sociedad.</p>'''),
        dict(t='Frankenstein', enun=r'''<p>¿Por qué se considera Frankenstein una obra fundacional de la ciencia ficción?</p>''',
             sol=r'''<p>Porque el monstruo no surge de la magia, sino de la <b>ciencia</b> (el galvanismo, la anatomía), y la novela plantea los <b>límites éticos</b> de la investigación: la responsabilidad del creador ante lo que crea. Ese dilema sigue vivo en debates sobre inteligencia artificial o genética.</p>'''),
        dict(t='Poe', enun=r'''<p>¿Qué aporta Poe al cuento?</p>''',
             sol=r'''<p>La idea de que el cuento debe buscar un <b>efecto único</b> y leerse de una sentada, con cada detalle al servicio de ese efecto. Llevó el terror al interior de la <b>mente</b> (narradores trastornados) y creó el relato <b>policíaco</b> con el detective Auguste Dupin.</p>'''),
    ],
    test=[
        dict(q='El Romanticismo valora sobre todo…', o=[
            ('El sentimiento y la libertad', True, 'Frente a la razón ilustrada.'),
            ('Las normas clásicas', False, 'Las rechaza.'),
            ('La objetividad', False, 'Eso es el Realismo.'),
            ('La utilidad', False, 'No.')]),
        dict(q='Las penas del joven Werther es de…', o=[
            ('Goethe', True, '1774.'),
            ('Byron', False, 'No.'),
            ('Victor Hugo', False, 'No.'),
            ('Poe', False, 'No.')]),
        dict(q='En Frankenstein, Frankenstein es…', o=[
            ('El científico creador', True, 'Victor Frankenstein.'),
            ('El monstruo', False, 'La criatura no tiene nombre.'),
            ('Un vampiro', False, 'No.'),
            ('El narrador del mar', False, 'No.')]),
        dict(q='Poe es considerado el creador de…', o=[
            ('El relato policíaco moderno', True, 'Con Dupin.'),
            ('La novela epistolar', False, 'No.'),
            ('El soneto', False, 'No.'),
            ('La tragedia', False, 'No.')]),
    ],
    trucos=['Romántico = yo + emoción + libertad + noche + pasado.', 'Para cada autor, recuerda un personaje que se ha convertido en mito.', 'Compara siempre con la Ilustración: el contraste ayuda.'],
    errores=['Llamar Frankenstein al monstruo.', 'Pensar que «romántico» significa solo «amoroso».', 'Confundir la novela histórica romántica con la realista.'],
    videos=[('d4M0I_VoiHs', 'El Romanticismo: resumen y características', 'Cuaderno de Historia')],
    mas=r'''<p>Lee un cuento de Poe (por ejemplo, El corazón delator) en una noche tranquila y analiza cómo consigue el efecto de terror: narrador, ritmo, detalles.</p>''',
)
