from svgs import *
from ._fig import tabla


def figs():
    rows = [('Diegética', 'la oyen los personajes: radio, banda en la escena', AC), ('Extradiegética', 'solo la oye el público: orquesta de fondo', C2), ('Leitmotiv', 'tema ligado a un personaje o idea', C3),
            ('Función expresiva', 'crea emoción: miedo, alegría, tensión', C4), ('Función estructural', 'une escenas, marca cambios', C5), ('Efectos de sala', 'sonidos creados en estudio (foley)', C6)]
    f1 = tabla(rows, x2=150, size=12, label='Música en el cine')
    rows2 = [('Jingle', 'melodía breve asociada a una marca', AC), ('Sintonía', 'música que identifica un programa', C2), ('Música adaptativa', 'cambia según la acción del videojuego', C3),
             ('Bucle (loop)', 'fragmento que se repite sin que se note', C4), ('Efectos de interfaz', 'sonidos de menú, monedas, saltos', C5)]
    f2 = tabla(rows2, x2=155, size=12, label='Publicidad, radio y videojuegos')
    return [('Cine', f1, 'Prueba a ver una escena sin sonido: cambia por completo.'),
            ('Otros medios', f2, 'La música ayuda a vender, a reconocer y a jugar.')]


T = dict(
    n=11, id='medios', titulo='Música en el cine, la publicidad y los videojuegos', bloque='Escucha y análisis', saberes=['A2'],
    objetivo='Analizar las funciones de la música en los medios audiovisuales, distinguir música diegética y extradiegética, reconocer el leitmotiv y valorar la música adaptativa de los videojuegos.',
    flash=[
        'Diegética: dentro de la historia. Extradiegética: fuera, solo para el público.',
        'Leitmotiv: tema musical asociado a un personaje o idea.',
        'Funciones: expresiva, narrativa, estructural, ambiental.',
        'Jingle: melodía publicitaria corta y pegadiza.',
        'Videojuegos: música adaptativa y en bucle.',
    ],
    cero=[
        'Sin música, las películas de miedo darían mucho menos miedo.',
        'Los anuncios usan melodías que no se olvidan.',
        'En los videojuegos la música reacciona a lo que haces.',
    ],
    fondo=[
        ('Cine', r'''<p>Desde el cine mudo, con pianistas en la sala, la música acompaña a la imagen. Puede ser <b>diegética</b> (forma parte de la historia: un personaje enciende la radio) o <b>extradiegética</b> (la orquesta que solo oye el espectador). El <b>leitmotiv</b>, idea tomada de la ópera, asocia un tema a un personaje: al oírlo sabemos que aparece o que se le recuerda. La música tiene funciones <b>expresivas</b> (emoción), <b>narrativas</b> (anticipa lo que pasará) y <b>estructurales</b> (une escenas).</p>'''),
        ('Publicidad, radio y televisión', r'''<p>El <b>jingle</b> es una melodía breve, fácil de recordar, que se asocia a una marca. Las <b>sintonías</b> identifican programas. La publicidad también usa canciones conocidas para atraer a un público concreto, pagando derechos a sus autores.</p>'''),
        ('Videojuegos', r'''<p>La música de los videojuegos es <b>adaptativa</b> o <b>interactiva</b>: cambia según lo que hace el jugador (más tensa en un combate, más tranquila al explorar). Se compone en <b>bucles</b> que se repiten sin cortes y en capas que se suman o se quitan. Los primeros juegos tenían pocos canales de sonido de chip; hoy se graban con orquestas.</p>
<div class="box trap"><b>Cuidado</b> Una misma canción puede ser diegética en una escena y extradiegética en otra: depende de si los personajes la oyen.</div>'''),
    ],
    reel='mu4-t11-medios', sim=('leitmotiv', '¿Qué función cumple esta música?', 'Lee la situación de una película, un anuncio o un videojuego y decide qué tipo de música o recurso es.'),
    ejemplos=[
        dict(t='Diegética', enun='En una boda de una película toca una orquesta en el salón y los invitados bailan. ¿Qué tipo de música es?',
             sol='<p>Diegética: los personajes la oyen y reaccionan a ella.</p><p class="sol-ok">Dentro de la historia.</p>'),
        dict(t='Función', enun='Antes de que el monstruo aparezca, suena una nota grave cada vez más fuerte. ¿Qué función cumple?',
             sol='<p>Narrativa y expresiva: anticipa el peligro y crea tensión.</p><p class="sol-ok">Anticipación.</p>'),
        dict(t='Crear', enun='Diseña la música de un videojuego de exploración por Cartagena: ¿qué cambiaría en una persecución?',
             sol='<p>Exploración: bucle tranquilo con guitarra y percusión suave. Persecución: se añaden capas de percusión, sube el tempo y entra un bajo insistente; al escapar, se retiran las capas.</p><p class="sol-ok">Música adaptativa por capas.</p>'),
    ],
    test=[
        dict(q='La música que solo oye el espectador es…', o=[
            ('extradiegética', True, 'Fuera de la historia.'),
            ('diegética', False, 'La oyen los personajes.'),
            ('un jingle', False, 'Publicidad.'),
            ('un leitmotiv', False, 'Puede ser de cualquier tipo.')]),
        dict(q='El leitmotiv se asocia a…', o=[
            ('un personaje o una idea', True, 'Vuelve cuando aparece.'),
            ('un anuncio', False, 'Eso es jingle.'),
            ('un efecto de sonido', False, 'No.'),
            ('el final de la película', False, 'No.')]),
        dict(q='La música adaptativa es típica de…', o=[
            ('los videojuegos', True, 'Reacciona al jugador.'),
            ('la radio', False, 'No.'),
            ('el cine mudo', False, 'No.'),
            ('la publicidad impresa', False, 'No.')]),
        dict(q='Un jingle es…', o=[
            ('una melodía publicitaria breve', True, 'Para recordar la marca.'),
            ('una sinfonía', False, 'No.'),
            ('un efecto de sala', False, 'No.'),
            ('un instrumento', False, 'No.')]),
    ],
    trucos=['¿La oyen los personajes? → diegética.', 'Leitmotiv = tema con nombre propio.', 'Videojuego: capas y bucles.'],
    errores=['Llamar banda sonora solo a las canciones.', 'Confundir jingle con sintonía.', 'Olvidar los efectos de sonido.'],
    videos=[('ug4RRgRi2Iw', 'Funciones de la música de cine', 'Juan Antonio César')],
    mas=r'''<p>Elige una escena de una película apta para tu edad, quítale el sonido y ponle tres músicas distintas: describe cómo cambia la emoción.</p>''',
)
