from svgs import *
from ._fig import tabla


def figs():
    rows = [('Juego limpio', 'respetar reglas, rivales, árbitros y compañeros', AC), ('Igualdad', 'mismas oportunidades y visibilidad para chicas y chicos', C2),
            ('Inclusión', 'adaptar reglas para que todos participen', C3), ('Dopaje', 'hace trampa y pone en riesgo la salud', C4),
            ('Violencia', 'insultos y agresiones no tienen lugar en el deporte', C5), ('Consumo', 'el deporte también es negocio: mirada crítica', C6)]
    f1 = tabla(rows, x2=110, size=12, label='Valores y problemas del deporte')
    rows2 = [('Respirar', 'inspira 4 s, espira 6 s, varias veces', AC), ('Nombrar', 'reconoce la emoción: «estoy frustrado»', C2),
             ('Pensar', '¿qué depende de mí ahora?', C3), ('Hablar', 'pide ayuda o explica cómo te sientes', C4),
             ('Celebrar', 'con respeto hacia el rival', C5), ('Aprender', 'después del partido, analiza sin culpas', C6)]
    f2 = tabla(rows2, x2=110, size=12, label='Gestionar las emociones')
    return [('Deporte y sociedad', f1, 'El deporte transmite valores, pero también reproduce problemas sociales que hay que reconocer.'),
            ('Emociones en juego', f2, 'Ganar y perder forman parte del deporte: saber gestionarlo es una competencia para la vida.')]


T = dict(
    n=12, id='sociedad', titulo='Deporte, emociones y sociedad', bloque='Cultura motriz', saberes=['D1', 'E1'],
    objetivo='Gestionar las emociones y los conflictos en la práctica física, actuar con juego limpio, igualdad e inclusión, analizar críticamente el deporte como fenómeno social (medios, consumo, dopaje, violencia) y conocer las oportunidades de ocio activo de tu entorno.',
    flash=[
        'Juego limpio: respeto a reglas, rivales, árbitros y compañeros.',
        'Igualdad de género y deporte inclusivo y adaptado.',
        'Gestión emocional: respirar, nombrar la emoción, centrarse en lo que depende de ti.',
        'Problemas: dopaje, violencia, presión, estereotipos, apuestas.',
        'Ocio activo: clubes, escuelas municipales, espacios públicos.',
    ],
    cero=[
        'El deporte enseña a cooperar, a esforzarse y a respetar.',
        'Perder también es parte del juego.',
        'Mirar el deporte con espíritu crítico ayuda a disfrutarlo mejor.',
    ],
    fondo=[
        ('Emociones en la práctica', r'''<p>En la actividad física aparecen emociones intensas: alegría, frustración, nervios, enfado. Gestionarlas no es no sentirlas, sino <b>reconocerlas</b> y <b>actuar</b> bien: respirar despacio (por ejemplo, inspirar 4 s y espirar 6 s), ponerles nombre, centrarse en lo que depende de uno (la próxima jugada, no el error pasado) y hablar con el grupo. El deporte practicado con buen clima mejora la <b>autoestima</b>, reduce el estrés y crea vínculos.</p>'''),
        ('Juego limpio, igualdad e inclusión', r'''<p>El <b>juego limpio</b> va más allá del reglamento: incluye respetar al rival y al árbitro, ayudar a quien se cae, reconocer una falta propia y saber ganar y perder. La <b>igualdad</b> exige las mismas oportunidades, instalaciones y visibilidad para chicas y chicos, y romper estereotipos de «deportes de chicos» y «de chicas». La <b>inclusión</b> supone adaptar reglas, materiales y espacios para que participen personas con discapacidad o con distinto nivel; deportes como el goalball o el baloncesto en silla muestran que la adaptación no resta valor.</p>'''),
        ('El deporte como fenómeno social', r'''<p>El deporte de élite es espectáculo y negocio: mueve medios, patrocinios y publicidad. Conviene analizar críticamente los <b>mensajes</b> (cuerpos idealizados, productos milagro), la <b>presión</b> sobre deportistas jóvenes, la <b>violencia</b> en gradas y redes, el <b>dopaje</b> (usar sustancias o métodos prohibidos, que además de ser trampa dañan la salud) y la publicidad de <b>apuestas</b>, que es especialmente perjudicial para menores. Ser espectador también implica responsabilidad.</p>
<div class="box trap"><b>Cuidado</b> Animar a tu equipo es compatible con respetar al rival: el insulto no es «parte del ambiente».</div>'''),
        ('Ocio activo en tu entorno', r'''<p>Fuera del instituto hay muchas opciones gratuitas o asequibles: <b>escuelas deportivas municipales</b>, <b>clubes</b> de barrio, instalaciones públicas, paseos marítimos y carriles bici, rutas por parques regionales y actividades de las concejalías de deportes y juventud de tu municipio. Combinar varias actividades a lo largo del año ayuda a mantener la motivación y a cumplir las recomendaciones de salud toda la vida.</p>'''),
    ],
    reel='ef1e-t12-sociedad', sim=('juegolimpio', '¿Qué harías?', 'Lee cada situación de juego o de grada y elige la respuesta que mejor refleja el juego limpio, la igualdad y la gestión emocional.'),
    ejemplos=[
        dict(t='Juego limpio', enun=r'''<p>En un partido, el árbitro da un gol que tú sabes que fue con la mano de tu compañero. ¿Qué haces?</p>''',
             sol=r'''<p>Respuesta reflexiva: el <b>juego limpio</b> invita a reconocerlo. Aunque el reglamento lo dé por bueno, el deporte educativo valora la honestidad por encima del resultado. Comentarlo con tu equipo y con el árbitro es un ejemplo de deportividad.</p>'''),
        dict(t='Inclusión', enun=r'''<p>En tu clase hay un compañero que usa silla de ruedas. Adapta un juego de balonmano para que todos participen.</p>''',
             sol=r'''<p>Ejemplos: el balón se pasa obligatoriamente a todos antes de tirar; el compañero puede tener una zona de tiro propia o un gol suyo valer doble; reducir la velocidad del juego (pases en lugar de botes); campo sin obstáculos. Lo importante es que su participación sea <b>real</b>, no simbólica.</p>'''),
        dict(t='Análisis crítico', enun=r'''<p>Un anuncio muestra a un futbolista famoso animando a apostar. Analízalo.</p>''',
             sol=r'''<p>Usa la <b>admiración</b> por un ídolo para normalizar el juego con dinero, que puede crear <b>adicción</b>; los menores no pueden apostar por ley y son especialmente vulnerables a esta publicidad. Es un ejemplo de cómo el deporte se usa para vender productos que no tienen relación con la salud.</p>'''),
    ],
    test=[
        dict(q='El juego limpio incluye…', o=[
            ('Respetar a rivales, árbitros y compañeros', True, 'Más allá del reglamento.'),
            ('Ganar a cualquier precio', False, 'No.'),
            ('Insultar si el árbitro falla', False, 'No.'),
            ('Solo cumplir las reglas escritas', False, 'Es más que eso.')]),
        dict(q='El dopaje…', o=[
            ('Es trampa y daña la salud', True, 'Doble problema.'),
            ('Es legal si no te pillan', False, 'No.'),
            ('Solo existe en el ciclismo', False, 'No.'),
            ('Mejora la salud', False, 'No.')]),
        dict(q='Una estrategia de gestión emocional es…', o=[
            ('Respirar despacio y centrarse en lo que depende de uno', True, 'Autorregulación.'),
            ('Gritar al compañero que falla', False, 'No.'),
            ('Abandonar el juego', False, 'No es lo ideal.'),
            ('Ignorar lo que sientes', False, 'Mejor reconocerlo.')]),
        dict(q='El deporte inclusivo busca…', o=[
            ('Adaptar el juego para que todos participen', True, 'Inclusión real.'),
            ('Separar a quien tiene menos nivel', False, 'No.'),
            ('Que solo jueguen los mejores', False, 'No.'),
            ('Eliminar las reglas', False, 'No.')]),
    ],
    trucos=['Antes de reaccionar: respira 4-6.', 'Pregunta siempre: ¿todos pueden participar?', 'Ante un anuncio deportivo: ¿qué me venden?'],
    errores=['Pensar que el insulto es parte del deporte.', 'Confundir competitividad con agresividad.', 'Creer que adaptar un juego lo hace aburrido.'],
    videos=[('O4xzOIDT3fA', 'El respeto y los valores en el deporte', 'Sapos y Princesas')],
    mas=r'''<p>Busca las escuelas deportivas y actividades gratuitas de tu ayuntamiento y elige una que no hayas probado nunca. Al terminar el trimestre, cuenta a la clase tu experiencia.</p>''',
)
