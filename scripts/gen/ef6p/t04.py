from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Calentamiento', ['10 minutos', 'de menos a más'], C3), ('Parte principal', ['juego o', 'deporte'], C4), ('Vuelta a la calma', ['5 minutos', 'de más a menos'], C2)],
               label='Las tres partes de una sesión', bw=130, gap=26, h=78, size=14)
    rows = [('Ropa', 'cómoda y transpirable', AC), ('Zapatillas', 'deportivas, bien atadas', C4), ('Agua', 'botella propia', C2), ('Aseo', 'lavarse y cambiarse de camiseta', C6), ('Sol', 'gorra y crema en el exterior', C3)]
    f2 = tabla(rows, x2=130, size=15, label='Preparados para la clase')
    return [('Una sesión completa', f1, 'Calentar prepara el cuerpo; la vuelta a la calma lo devuelve al reposo.'),
            ('Material e higiene', f2, 'En la Región hace calor muchos meses: el agua y la sombra son imprescindibles.')]


T = dict(
    n=4, id='calentamiento', titulo='Calentamiento, vuelta a la calma e higiene', bloque='Organización y gestión de la actividad física', saberes=['B1', 'A1'],
    objetivo='Dirigir un calentamiento general sencillo, terminar la sesión con una vuelta a la calma y adoptar hábitos de higiene y seguridad en la clase de Educación Física.',
    flash=[
        'Sesión: calentamiento, parte principal y vuelta a la calma.',
        'Calentamiento: trote, movilidad, estiramientos dinámicos y juego.',
        'Vuelta a la calma: caminar, estirar suave y respirar.',
        'Ropa cómoda, zapatillas atadas, agua y gorra.',
        'Después de la clase: aseo y camiseta limpia.',
    ],
    cero=[
        'Un coche en invierno funciona mejor tras unos minutos en marcha: tu cuerpo también.',
        'Los futbolistas calientan antes de salir al campo.',
        'Si terminas de correr y te sientas de golpe, puedes marearte.',
    ],
    fondo=[
        ('Calentar', r'''<p>El <b>calentamiento</b> prepara el cuerpo para el esfuerzo y reduce el riesgo de lesiones. Dura unos <b>10 minutos</b> y va de menos a más: <b>trote suave</b>, <b>movilidad articular</b> (círculos de tobillos, rodillas, caderas, hombros y cuello, de abajo arriba), <b>estiramientos dinámicos</b> y un <b>juego de activación</b>.</p>'''),
        ('Volver a la calma', r'''<p>Al final, la <b>vuelta a la calma</b> baja poco a poco las pulsaciones: caminar, <b>estiramientos suaves</b> de unos 20 segundos sin rebotes ni dolor y respiraciones profundas. Es un buen momento para comentar la sesión.</p>'''),
        ('Higiene y material', r'''<p>Viste ropa cómoda, zapatillas deportivas bien atadas y lleva tu <b>botella de agua</b>. Al terminar, lávate y cámbiate de camiseta. Recoge el material entre todos y cuida las instalaciones.</p>
<div class="box tip"><b>Idea</b> Prepárate un calentamiento de 10 minutos y dirígelo en clase para tus compañeros.</div>'''),
    ],
    reel='e6p-t4-calentamiento', sim=('calentamiento', 'Ordena la sesión', 'Pulsa las fases de la sesión en orden: calentamiento, parte principal y vuelta a la calma.'),
    ejemplos=[
        dict(t='Orden', enun='Ordena: estiramientos dinámicos, trote suave, juego de activación, movilidad articular.',
             sol='<p>De menos a más intensidad.</p><p class="sol-ok">Trote suave, movilidad articular, estiramientos dinámicos y juego de activación.</p>'),
        dict(t='Calma', enun='Acabáis un partido muy intenso. ¿Qué hacéis antes de volver al aula?',
             sol='<p>Bajar las pulsaciones poco a poco.</p><p class="sol-ok">Caminar, estirar suave, respirar hondo, beber agua y asearse.</p>'),
        dict(t='Material', enun='Es junio y la clase es en la pista al sol. ¿Qué llevas?',
             sol='<p>Calor y sol fuerte.</p><p class="sol-ok">Gorra, crema solar, botella de agua y ropa transpirable.</p>'),
    ],
    test=[
        dict(q='El calentamiento sirve para…', o=[
            ('preparar el cuerpo y evitar lesiones', True, 'De menos a más.'),
            ('cansarse antes de empezar', False, 'No.'),
            ('nada', False, 'Es importante.'),
            ('terminar la clase', False, 'Eso es la vuelta a la calma.')]),
        dict(q='La movilidad articular consiste en…', o=[
            ('mover suavemente las articulaciones', True, 'Tobillos, rodillas, hombros…'),
            ('correr muy rápido', False, 'No.'),
            ('saltar muy alto', False, 'No.'),
            ('quedarse quieto', False, 'No.')]),
        dict(q='En la vuelta a la calma…', o=[
            ('las pulsaciones bajan poco a poco', True, 'Caminar y estirar.'),
            ('se hace un sprint', False, 'No.'),
            ('se empieza el partido', False, 'No.'),
            ('no se bebe agua', False, 'Sí se bebe.')]),
        dict(q='Después de clase de EF conviene…', o=[
            ('asearse y cambiarse de camiseta', True, 'Higiene.'),
            ('seguir con la camiseta sudada', False, 'No.'),
            ('no beber', False, 'No.'),
            ('ir corriendo al aula', False, 'Vuelta a la calma.')]),
    ],
    trucos=['Movilidad de abajo arriba: tobillos, rodillas, caderas, hombros y cuello.', 'Estirar sin dolor y sin rebotes.'],
    errores=['Empezar a jugar en frío.', 'Estirar con rebotes.', 'Olvidar la botella de agua.'],
    videos=[('XtR8tTCMCTg', 'El calentamiento (definición, objetivos y fases)', 'Javi Cas')],
    mas=r'''<p>Diseña con un compañero una tarjeta con un calentamiento de 10 minutos para tu deporte favorito. En ESO verás calentamientos específicos.</p>''',
)
