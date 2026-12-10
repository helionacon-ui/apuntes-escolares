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
    objetivo='Conocer las partes de una sesión de actividad física, calentar y volver a la calma correctamente y cuidar la higiene y la postura.',
    flash=[
        'Sesión: calentamiento, parte principal y vuelta a la calma.',
        'Calentar: preparar el cuerpo poco a poco.',
        'Vuelta a la calma: bajar el ritmo y estirar.',
        'Ropa cómoda y zapatillas atadas.',
        'Después: lavarse y cambiarse de camiseta.',
    ],
    cero=[
        'Antes del partido, trotamos y movemos las articulaciones.',
        'Al acabar, andamos despacio y estiramos.',
        'Llevar una camiseta de recambio es higiene.',
    ],
    fondo=[
        ('Las partes de la sesión', '<p>Una clase de Educación Física tiene tres partes: <b>calentamiento</b> (preparar el cuerpo), <b>parte principal</b> (el juego o la actividad) y <b>vuelta a la calma</b> (relajarse y estirar).</p>'),
        ('Calentar bien', '<p>Empieza <b>suave</b>: trotar, mover cuello, hombros, brazos, cadera, rodillas y tobillos, y algún juego tranquilo. El calentamiento evita lesiones y prepara el corazón.</p>'),
        ('Higiene y postura', '<p>Ropa y calzado <b>deportivos</b>, zapatillas bien atadas, agua para beber. Al terminar, lávate las manos y la cara y cámbiate la camiseta. Lleva la mochila en los dos hombros.</p>\n<div class="box tip"><b>Truco</b> Calienta de la cabeza a los pies para no olvidar ninguna articulación.</div>'),
    ],
    reel='e4p-t4-calentamiento', sim=('calentamiento', 'Ordena la sesión', 'Pulsa las fases de la sesión en orden: calentamiento, parte principal y vuelta a la calma.'),
    ejemplos=[
        dict(t='Orden', enun='Ordena: estirar, jugar a balón tiro, trotar suave.',
             sol='<p>Calentar, jugar, calmarse.</p><p class="sol-ok">Trotar suave, jugar a balón tiro y estirar.</p>'),
        dict(t='Por qué', enun='¿Para qué sirve calentar?',
             sol='<p>Preparar.</p><p class="sol-ok">Para preparar los músculos y el corazón y evitar lesiones.</p>'),
        dict(t='Higiene', enun='¿Qué llevas en la bolsa de Educación Física?',
             sol='<p>Después de sudar.</p><p class="sol-ok">Una camiseta de recambio, una toalla pequeña y una botella de agua.</p>'),
    ],
    test=[
        dict(q='La primera parte de la sesión es…', o=[
            ('el calentamiento', True, 'Preparar el cuerpo.'),
            ('la vuelta a la calma', False, 'Es la última.'),
            ('el partido', False, 'Es la principal.'),
            ('la ducha', False, 'Después.')]),
        dict(q='Al calentar empezamos…', o=[
            ('suave', True, 'Y aumentamos poco a poco.'),
            ('a tope', False, 'No.'),
            ('con un sprint', False, 'No.'),
            ('sentados sin moverse', False, 'No.')]),
        dict(q='En la vuelta a la calma…', o=[
            ('bajamos el ritmo y estiramos', True, 'Para relajar.'),
            ('corremos más', False, 'No.'),
            ('saltamos lo más alto posible', False, 'No.'),
            ('empezamos el juego', False, 'No.')]),
        dict(q='Después de la clase…', o=[
            ('me lavo y me cambio de camiseta', True, 'Higiene.'),
            ('me quedo sudado', False, 'No.'),
            ('no bebo agua', False, 'Hay que beber.'),
            ('me pongo el abrigo sin secarme', False, 'Mejor secarse.')]),
    ],
    trucos=['Calentar de cabeza a pies.', 'Sesión: antes, durante, después.'],
    errores=['Empezar a correr a tope sin calentar.', 'Llevar zapatillas sin atar.', 'Olvidar el agua.'],
    videos=[('XtR8tTCMCTg', 'El calentamiento (definición, objetivos y fases)', 'Javi Cas')],
    mas='<p>Inventa un calentamiento de cinco ejercicios y enséñaselo a tu familia.</p>',
)
