from svgs import *
from ._fig import tabla, rejilla


def figs():
    cab = ['Ataque', 'Defensa']
    filas = [('Objetivo 1', ['conservar el balón', 'recuperar el balón']), ('Objetivo 2', ['avanzar hacia la meta', 'impedir el avance']),
             ('Objetivo 3', ['conseguir el tanto', 'proteger la meta']), ('Claves', ['desmarque, apoyo, amplitud', 'repliegue, marcaje, ayudas'])]
    f1 = rejilla(cab, filas, w0=90, cw=160, rh=26, size=11.5, label='Principios tácticos')
    rows = [('Colaboración-oposición', 'fútbol, baloncesto, balonmano, voleibol', AC), ('Adversario', 'bádminton, tenis, judo, esgrima', C2),
            ('Individuales', 'atletismo, natación, gimnasia', C3), ('Colaboración', 'acrosport, remo por equipos', C4),
            ('Espacio separado', 'voleibol, bádminton: red en medio', C5), ('Espacio común', 'fútbol, baloncesto: invasión', C6)]
    f2 = tabla(rows, x2=200, size=12, label='Clasificación de los deportes')
    return [('Principios del juego', f1, 'Los deportes de invasión comparten principios: cuando lo entiendes en uno, lo aplicas en los demás.'),
            ('Tipos de deporte', f2, 'La lógica interna (con quién y contra quién juegas, en qué espacio) decide la táctica.')]


T = dict(
    n=9, id='tactica', titulo='Táctica en deportes colectivos y de adversario', bloque='Situaciones motrices', saberes=['C1', 'D1'],
    objetivo='Clasificar los deportes según su lógica interna, aplicar los principios tácticos de ataque y defensa en deportes de invasión y de red, tomar decisiones adecuadas en situaciones de juego y valorar la cooperación y el juego limpio.',
    flash=[
        'Lógica interna: compañeros, adversarios, espacio y forma de puntuar.',
        'Ataque: conservar, avanzar, conseguir el tanto.',
        'Defensa: recuperar, impedir el avance, proteger la meta.',
        'Desmarque, apoyo, amplitud y profundidad; marcaje, ayudas y repliegue.',
        'En red: enviar el móvil donde el rival no llegue y recuperar la posición base.',
    ],
    cero=[
        'Jugar bien no es solo tener técnica: es tomar buenas decisiones.',
        'Los deportes de equipo se parecen más de lo que crees.',
        'Moverse sin balón es tan importante como tenerlo.',
    ],
    fondo=[
        ('Lógica interna', r'''<p>Los deportes se clasifican por su <b>lógica interna</b>: si hay <b>compañeros</b> (colaboración), <b>adversarios</b> (oposición) o ambos, si el <b>espacio</b> es común (invasión: fútbol, baloncesto, balonmano, rugby) o separado por una red (voleibol, bádminton, tenis), y si la participación es simultánea o alternativa. Cada tipo plantea problemas tácticos distintos.</p>'''),
        ('Principios de ataque y defensa', r'''<p>En los deportes de <b>invasión</b>, el equipo que ataca busca <b>conservar</b> el móvil, <b>avanzar</b> hacia la meta y <b>conseguir</b> el tanto; para ello usa el <b>desmarque</b> (moverse a un espacio libre para recibir), el <b>apoyo</b> (ofrecer una línea de pase cercana), la <b>amplitud</b> (abrirse a los lados) y la <b>profundidad</b> (estirar el campo). El equipo que defiende busca <b>recuperar</b> el móvil, <b>impedir el avance</b> y <b>proteger</b> su meta, mediante el <b>marcaje</b> (individual, en zona o mixto), las <b>ayudas</b> y el <b>repliegue</b> rápido tras perder el balón.</p>'''),
        ('Deportes de red y de adversario', r'''<p>En deportes de <b>red</b> (bádminton, voleibol, tenis) el objetivo es enviar el móvil donde el rival no pueda devolverlo: <b>variar</b> la dirección, la profundidad y la velocidad, y volver a la <b>posición base</b> después de cada golpe. En los de <b>lucha</b> y adversario directo (judo, esgrima), hay que leer las intenciones del rival, mantener el equilibrio propio y aprovechar el desequilibrio del otro, siempre con respeto a las normas y a la integridad del compañero.</p>
<div class="box trap"><b>Cuidado</b> Todos corriendo detrás del balón es el error táctico más común: ocupar espacios y dar opciones de pase es más eficaz.</div>'''),
        ('Tomar decisiones', r'''<p>En cada acción el jugador <b>percibe</b> (dónde están compañeros, rivales, espacios), <b>decide</b> (pasar, conducir, tirar, esperar) y <b>ejecuta</b>. Se aprende con juegos modificados (menos jugadores, campo reducido, reglas que premian una idea táctica) y reflexionando después: ¿qué opciones había?, ¿cuál era mejor? En Murcia y Cartagena, los clubes y escuelas deportivas municipales ofrecen muchas modalidades para seguir practicando.</p>'''),
    ],
    reel='ef1e-t9-tactica', sim=('tactica', 'Decisiones de juego', 'Lee cada situación de juego y elige la mejor decisión táctica. La explicación te dice qué principio se aplica.'),
    ejemplos=[
        dict(t='Desmarque', enun=r'''<p>Tu compañero tiene el balón presionado por dos rivales. Tú estás detrás de un defensor. ¿Qué haces?</p>''',
             sol=r'''<p><b>Desmarcarte</b>: moverte a un espacio libre, fuera de la sombra del defensor, para ofrecer una <b>línea de pase</b> clara (principio de apoyo). Quedarse quieto detrás del rival no ayuda.</p>'''),
        dict(t='Transición defensiva', enun=r'''<p>Tu equipo pierde el balón en el campo rival. ¿Qué principio aplicas?</p>''',
             sol=r'''<p><b>Repliegue</b> rápido o presión inmediata al poseedor si estás cerca, para <b>impedir el avance</b> y dar tiempo a que el equipo se reorganice. Lo peor es quedarse lamentando la pérdida.</p>'''),
        dict(t='Bádminton', enun=r'''<p>Tu rival está pegado a la red. ¿Dónde envías el volante?</p>''',
             sol=r'''<p>Al <b>fondo</b> de su campo con un golpe alto (despeje), para obligarle a retroceder. Después vuelve a tu <b>posición base</b> en el centro.</p>'''),
    ],
    test=[
        dict(q='El voleibol es un deporte de…', o=[
            ('Colaboración-oposición con espacio separado', True, 'Red en medio.'),
            ('Invasión', False, 'No hay invasión del campo rival.'),
            ('Adversario individual', False, 'Hay compañeros.'),
            ('Solo colaboración', False, 'Hay rivales.')]),
        dict(q='Ofrecer una línea de pase cercana al poseedor es…', o=[
            ('Apoyo', True, 'Principio de ataque.'),
            ('Repliegue', False, 'Es defensivo.'),
            ('Marcaje', False, 'Es defensivo.'),
            ('Falta', False, 'No.')]),
        dict(q='Tras perder el balón, el equipo debe…', o=[
            ('Replegarse o presionar para impedir el avance', True, 'Transición defensiva.'),
            ('Pararse', False, 'No.'),
            ('Protestar', False, 'No.'),
            ('Atacar todos', False, 'No tienes el balón.')]),
        dict(q='En bádminton, tras golpear hay que…', o=[
            ('Volver a la posición base', True, 'Para cubrir el campo.'),
            ('Quedarse donde se golpeó', False, 'Deja huecos.'),
            ('Ir siempre a la red', False, 'No siempre.'),
            ('Darse la vuelta', False, 'No.')]),
    ],
    trucos=['Con balón: ¿puedo avanzar? Sin balón: ¿dónde soy útil?', 'Abre el campo en ataque y ciérralo en defensa.', 'En red: manda el móvil lejos del rival.'],
    errores=['Ir todos detrás del balón.', 'No volver tras perder el balón.', 'Quedarse quieto cuando no tienes el balón.'],
    videos=[('jzHLHki2AJQ', 'Táctica y estrategia deportiva (Secundaria)', 'Educacion Fisica Con el profe Irving')],
    mas=r'''<p>Mira un partido de cualquier deporte de equipo y fíjate solo en un jugador sin balón durante 5 minutos. Anota cuántas veces se desmarca, apoya o repliega.</p>''',
)
