from svgs import *
from ._fig import tabla


def figs():
    rows = [('Privacidad', 'no compartas datos ni fotos', C4), ('Contraseñas', 'largas y secretas', C3), ('Respeto', 'no insultes ni te burles', AC), ('Ayuda', 'si algo te molesta, cuéntalo', C6), ('Tiempo', 'descansa de las pantallas', C2)]
    f1 = tabla(rows, x2=130, size=15, label='Cinco reglas digitales')
    rows2 = [('¿Quién lo dice?', 'busca el autor o la fuente', AC), ('¿Cuándo?', 'mira la fecha', C3), ('¿Dónde más?', 'compara con otras fuentes', C2), ('¿Me alarma?', 'los bulos buscan asustar', C4)]
    f2 = tabla(rows2, x2=140, size=15, label='Antes de reenviar')
    return [('Pantallas con cabeza', f1, 'Lo que subes a internet puede quedarse para siempre.'),
            ('¿Es un bulo?', f2, 'Si dudas, no lo reenvíes.')]


T = dict(
    n=4, id='digital', titulo='Pantallas con cabeza', bloque='Autoconocimiento y autonomía moral', saberes=['A4'],
    objetivo='Usar las tecnologías de forma segura y respetuosa, proteger tus datos, reconocer el ciberacoso y los bulos y pedir ayuda cuando algo te haga sentir mal.',
    flash=[
        'Tus datos y tus fotos son tuyos: no los compartas.',
        'Detrás de cada pantalla hay una persona: respeto.',
        'Ciberacoso: burlas o amenazas repetidas por internet.',
        'Bulo: noticia falsa que se difunde para engañar.',
        'Si algo te molesta, cuéntaselo a un adulto.',
    ],
    cero=[
        'Una contraseña como «123456» se adivina en segundos.',
        'Una foto enviada a un grupo puede reenviarse sin que lo sepas.',
        'Un mensaje que dice «¡reenvíalo a todos!» suele ser un bulo.',
    ],
    fondo=[
        ('Privacidad', r'''<p>Tu nombre completo, tu dirección, tu colegio y tus fotos son <b>datos personales</b>. No los compartas con desconocidos ni los publiques. Usa <b>contraseñas</b> largas, no se las digas a tus amigos y cierra la sesión en ordenadores compartidos. Muchas redes sociales no se pueden usar antes de los 14 años.</p>'''),
        ('Respeto y ciberacoso', r'''<p>El <b>ciberacoso</b> es molestar, insultar, excluir o amenazar a alguien de forma repetida por internet o por el móvil. Hace mucho daño. Si lo sufres o lo ves: no respondas, guarda las pruebas, <b>cuéntaselo a un adulto</b> y no reenvíes nada que humille a otra persona.</p>'''),
        ('Bulos', r'''<p>Un <b>bulo</b> es una información falsa que se difunde a propósito. Antes de creer o reenviar algo, pregúntate: ¿quién lo dice?, ¿de cuándo es?, ¿lo cuentan otras fuentes fiables?, ¿intenta asustarme?</p>
<div class="box tip"><b>Idea</b> Pacta con tu familia un horario de pantallas y zonas sin móvil, como la mesa y el dormitorio por la noche.</div>'''),
    ],
    reel='v5p-t4-digital', sim=('bulo', '¿Fiable o bulo?', 'Lee cada mensaje y decide si es fiable, dudoso o un bulo probable.'),
    ejemplos=[
        dict(t='Datos', enun='Un juego online te pide tu dirección y una foto para «ganar un premio». ¿Qué haces?',
             sol='<p>Son datos personales y el premio es sospechoso.</p><p class="sol-ok">No darlos y contárselo a un adulto.</p>'),
        dict(t='Ciberacoso', enun='En el grupo de clase se burlan cada día de un compañero. ¿Qué haces?',
             sol='<p>Es ciberacoso aunque «sea en broma».</p><p class="sol-ok">No participar ni reenviar, apoyar al compañero y avisar a un adulto.</p>'),
        dict(t='Bulo', enun='Te llega: «¡Mañana no hay cole en toda la Región! Pásalo». ¿Qué haces?',
             sol='<p>Sin fuente y urgente.</p><p class="sol-ok">No reenviarlo y comprobarlo en la web del colegio o preguntando al tutor.</p>'),
    ],
    test=[
        dict(q='¿Qué dato NO debes compartir con desconocidos?', o=[
            ('tu dirección', True, 'Es un dato personal.'),
            ('tu color favorito', False, 'No es peligroso.'),
            ('el nombre de tu juego favorito', False, 'No es peligroso.'),
            ('el tiempo que hace', False, 'No.')]),
        dict(q='El ciberacoso es…', o=[
            ('molestar o humillar a alguien por internet de forma repetida', True, 'Hace mucho daño.'),
            ('una broma sin importancia', False, 'Es grave.'),
            ('un videojuego', False, 'No.'),
            ('una contraseña', False, 'No.')]),
        dict(q='Antes de reenviar una noticia…', o=[
            ('compruebo quién la dice', True, 'Fuente.'),
            ('la reenvío rápido', False, 'Puede ser un bulo.'),
            ('cambio el título', False, 'No.'),
            ('le pongo emojis', False, 'No.')]),
        dict(q='Una buena contraseña es…', o=[
            ('larga y secreta', True, 'Difícil de adivinar.'),
            ('tu nombre', False, 'Fácil de adivinar.'),
            ('123456', False, 'La más usada.'),
            ('la misma que la de tu amigo', False, 'No.')]),
    ],
    trucos=['Antes de publicar: ¿me importaría que lo viera todo el colegio?', 'Si dudas, no lo reenvíes.'],
    errores=['Compartir contraseñas con amigos.', 'Reenviar fotos de otros sin permiso.', 'Callarse ante el ciberacoso.'],
    videos=[('tBObvkx_nOg', 'Uso responsable de la tecnología: primer móvil, ciberacoso, bulos y privacidad', 'Smile and Learn - Español')],
    mas=r'''<p>Con tu familia, revisa la configuración de privacidad de los dispositivos de casa. La web del Instituto Nacional de Ciberseguridad (INCIBE) tiene consejos para familias.</p>''',
)
