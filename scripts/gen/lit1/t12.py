from svgs import *
from ._fig import eje, tabla


def figs():
    ev = [(1915, 'La metamorfosis', C2, 0), (1922, 'Ulises', AC, 1), (1932, 'Un mundo feliz', C3, 2), (1942, 'El extranjero', C4, 3), (1949, '1984', C5, 0),
          (1958, 'Todo se desmorona', C6, 1), (1967, 'Cien años de soledad', AC, 2), (1986, 'Maus (libro)', C3, 3)]
    f1 = eje(ev, 1905, 1995, 520, 'Obras del siglo XX')
    rows = [('América Latina', 'Borges, Rulfo, Cortázar, García Márquez: realismo mágico', AC), ('África', 'Achebe, Soyinka, Ngũgĩ: tradición y colonialismo', C2),
            ('Asia', 'Tagore, Kawabata, Mo Yan: puentes entre culturas', C3), ('Cómic', 'Maus de Spiegelman: novela gráfica sobre el Holocausto', C4),
            ('Cine y series', 'adaptaciones de clásicos y nuevas formas de narrar', C5), ('Lectura digital', 'clubes de lectura, booktubers, bibliotecas en línea', C6)]
    f2 = tabla(rows, x2=130, size=12, label='Una literatura mundial')
    return [('Una línea del tiempo', f1, 'En un solo siglo la novela cambió más que en los tres anteriores.'),
            ('Literatura del mundo', f2, 'Desde mediados del siglo XX la literatura universal deja de ser solo europea.')]


T = dict(
    n=12, id='actual', titulo='Literatura del mundo, otras artes y tu itinerario lector', bloque='Siglos XX y XXI', saberes=['B4', 'D1', 'A1'],
    objetivo='Ampliar el canon a la literatura latinoamericana, africana y asiática, relacionar la literatura con el cine, el cómic y la cultura digital y construir un itinerario lector propio con criterios y recursos de la Región de Murcia.',
    flash=[
        'Boom latinoamericano: García Márquez (Cien años de soledad, 1967), Cortázar, Vargas Llosa; antes Borges y Rulfo.',
        'Realismo mágico: lo extraordinario contado como natural.',
        'África: Chinua Achebe, Todo se desmorona (1958).',
        'Novela gráfica: Maus, de Art Spiegelman.',
        'Itinerario lector: elegir, leer, compartir y recomendar con criterio.',
    ],
    cero=[
        'La literatura universal es de todo el mundo, no solo de Europa.',
        'El cine, el cómic y las series también cuentan historias y dialogan con los libros.',
        'Leer por gusto también se aprende: buscando lo que te interesa.',
    ],
    fondo=[
        ('El boom latinoamericano', r'''<p>Entre los años sesenta y setenta, la novela de <b>América Latina</b> alcanzó un éxito internacional enorme: el <b>boom</b>. Sus precursores fueron <b>Jorge Luis Borges</b>, con cuentos fantásticos y filosóficos (laberintos, espejos, bibliotecas infinitas), y <b>Juan Rulfo</b>, con <i>Pedro Páramo</i>, un pueblo habitado por muertos. <b>Gabriel García Márquez</b> publicó en 1967 <b>Cien años de soledad</b>, la historia de la familia Buendía en el pueblo imaginario de Macondo, ejemplo del <b>realismo mágico</b>: los hechos más extraordinarios se cuentan con naturalidad. <b>Julio Cortázar</b> (<i>Rayuela</i>) y <b>Mario Vargas Llosa</b> renovaron la estructura de la novela.</p>'''),
        ('Otras literaturas', r'''<p>La literatura universal se ha abierto a voces de todos los continentes. <b>Chinua Achebe</b> (Nigeria) contó en <b>Todo se desmorona</b> (1958) la destrucción de una comunidad igbo con la llegada de los colonizadores, desde dentro y no desde la mirada europea. <b>Rabindranath Tagore</b> (India) fue el primer premio Nobel no europeo (1913); <b>Yasunari Kawabata</b> (Japón) lo recibió en 1968. Muchos autores actuales escriben entre culturas y lenguas, y la <b>traducción</b> es la que hace posible que los leamos.</p>'''),
        ('Literatura y otras artes', r'''<p>La literatura dialoga con el <b>cine</b> (adaptaciones de clásicos, guiones que usan técnicas de la novela), la <b>pintura</b> (Ofelia o el Quijote pintados), la <b>música</b> (óperas de Shakespeare, canciones sobre mitos) y el <b>cómic</b>: <b>Maus</b>, de Art Spiegelman, cuenta el Holocausto a través de la historia de su padre, dibujando a los judíos como ratones y a los nazis como gatos, y ganó un premio Pulitzer. Hoy las series y los videojuegos reescriben mitos y clásicos para nuevos públicos.</p>
<div class="box trap"><b>Cuidado</b> Una adaptación no es «peor» ni «mejor» por definición: cambia de lenguaje. Al comparar, analiza qué se conserva, qué se cambia y por qué.</div>'''),
        ('Tu itinerario lector', r'''<p>El currículo pide que construyas tu <b>identidad lectora</b>: elegir libros con criterio, leer de forma autónoma, compartir lecturas y recomendarlas. Algunas ideas: lleva un <b>diario de lectura</b> (qué te gustó, qué te sorprendió, citas breves); alterna clásicos y obras actuales; prueba géneros distintos (novela, teatro, poesía, cómic). Aprovecha las <b>bibliotecas públicas</b> de tu municipio y la <b>Biblioteca Regional de Murcia</b>, que tienen préstamo gratuito, clubes de lectura y actividades. Y recuerda que la literatura universal también se escribe desde aquí: el cartagenero <b>Arturo Pérez-Reverte</b> dialoga en novelas como <i>El club Dumas</i> con los folletines del XIX.</p>'''),
    ],
    reel='lit1-t12-actual', sim=('cronologia', 'Ordena las obras', 'Pulsa las obras de la más antigua a la más reciente: un repaso de todo el curso, de Gilgamesh a Cien años de soledad.'),
    ejemplos=[
        dict(t='Realismo mágico', enun=r'''<p>Escribe con tus palabras una escena breve de realismo mágico ambientada en tu ciudad.</p>''',
             sol=r'''<p>Respuesta abierta. Por ejemplo: «Aquella mañana el puerto amaneció lleno de peces voladores y nadie se extrañó: la abuela los recogía en una cesta mientras hablaba del precio del pan». La clave es contar lo <b>extraordinario</b> con <b>naturalidad</b>, sin que el narrador se sorprenda.</p>'''),
        dict(t='Comparar adaptación', enun=r'''<p>¿Qué preguntas harías para comparar una novela y su película?</p>''',
             sol=r'''<p>1) ¿Qué personajes y episodios se mantienen o se eliminan? 2) ¿Cómo se traduce el <b>narrador</b> (voz en off, cámara subjetiva)? 3) ¿Cambia el final o el mensaje? 4) ¿Qué aporta la imagen, la música o el montaje que el libro no tenía? 5) ¿Por qué crees que se hicieron esos cambios?</p>'''),
        dict(t='Recomendación', enun=r'''<p>Escribe una recomendación de lectura de 60 palabras sin destripar el final.</p>''',
             sol=r'''<p>Respuesta abierta. Incluye: título y autor, género, <b>planteamiento</b> sin desvelar el desenlace, qué te ha aportado (una emoción, una pregunta, un personaje) y a quién se la recomendarías. Evita frases vacías como «está muy bien»: da una razón concreta.</p>'''),
    ],
    test=[
        dict(q='Cien años de soledad es de…', o=[
            ('García Márquez', True, '1967.'),
            ('Borges', False, 'Escribió cuentos.'),
            ('Cortázar', False, 'Escribió Rayuela.'),
            ('Rulfo', False, 'Escribió Pedro Páramo.')]),
        dict(q='El realismo mágico consiste en…', o=[
            ('Contar lo extraordinario con naturalidad', True, 'Macondo.'),
            ('Describir la realidad con objetividad', False, 'Eso es el Realismo.'),
            ('Escribir sobre magos', False, 'No exactamente.'),
            ('Imaginar un futuro opresivo', False, 'Eso es la distopía.')]),
        dict(q='Maus es…', o=[
            ('Una novela gráfica sobre el Holocausto', True, 'Art Spiegelman.'),
            ('Una tragedia griega', False, 'No.'),
            ('Una distopía', False, 'No.'),
            ('Un poemario', False, 'No.')]),
        dict(q='Todo se desmorona, de Achebe, trata de…', o=[
            ('Una comunidad africana ante el colonialismo', True, 'Nigeria, 1958.'),
            ('Un pueblo de muertos', False, 'Eso es Pedro Páramo.'),
            ('La Revolución francesa', False, 'No.'),
            ('Un viaje espacial', False, 'No.')]),
    ],
    trucos=['Lleva un diario de lectura: te servirá para opinar con argumentos.', 'Al comparar libro y película, céntrate en el narrador y en el final.', 'Amplía el mapa: lee al menos un autor de cada continente.'],
    errores=['Pensar que la literatura universal es solo europea.', 'Despreciar el cómic como literatura menor.', 'Recomendar un libro contando el final.'],
    videos=[],
    mas=r'''<p>Organiza con tu clase un club de lectura de un trimestre: cada mes, una obra de un continente distinto. Usa el préstamo de la biblioteca de tu municipio o de la Biblioteca Regional de Murcia.</p>''',
)
