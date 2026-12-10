from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Calentar', 'mover y trotar suave', C3), ('Jugar', 'la parte principal', AC), ('Calma', 'andar y respirar', C6)], w=360, x2=106, size=16, label='La clase paso a paso')
    f2 = tabla([('Agua', 'antes, durante y después', C2), ('Desayuno', 'para tener energía', C3), ('Higiene', 'lavarse y cambiarse', AC), ('Ropa', 'cómoda y zapatillas', C4)], w=360, x2=106, size=16, label='Hábitos sanos')
    return [('La clase paso a paso', f1, 'Calentar evita hacernos daño.'),
            ('Hábitos sanos', f2, 'Moverse cada día nos hace fuertes.')]


T = dict(
    n=10, id='salud', titulo='Me muevo sano', bloque='Salud', saberes=['A1', 'B1'],
    objetivo='Seguir los pasos de una clase (calentar, jugar y volver a la calma) y tener hábitos sanos: agua, desayuno, ropa adecuada e higiene.',
    flash=[
        'Calentar antes de jugar.',
        'Volver a la calma al final.',
        'Beber agua.',
        'Ropa cómoda y zapatillas.',
        'Lavarse después.',
    ],
    cero=[
        'Antes de un partido, los jugadores calientan.',
        'En verano en Murcia hace calor: bebe mucha agua.',
        'Después de jugar, lávate las manos y la cara.',
    ],
    fondo=[
        ('La clase', '<p>En Educación Física primero <b>calentamos</b> (movemos las articulaciones y trotamos suave), después <b>jugamos</b> y al final hacemos la <b>vuelta a la calma</b> (andamos y respiramos despacio).</p>'),
        ('Agua y comida', '<p>Bebemos <b>agua</b> antes, durante y después de movernos. Un buen <b>desayuno</b> nos da energía para jugar.</p>'),
        ('Ropa e higiene', '<p>Usamos <b>ropa cómoda</b> y <b>zapatillas</b> bien atadas. Al terminar nos <b>lavamos</b> y, si podemos, nos cambiamos la camiseta. Y nos movemos <b>cada día</b>: jugar, andar, ir en bici…</p>\n<div class="box tip"><b>Reto</b> Apunta cada día de la semana cuánto has jugado moviéndote.</div>'),
    ],
    reel='e1p-t10-salud', sim=('habitos', 'La clase paso a paso', 'Ordena los pasos de una clase de Educación Física.'),
    ejemplos=[
        dict(t='Calentar', enun='¿Por qué calentamos?',
             sol='<p>Preparar.</p><p class="sol-ok">Para preparar el cuerpo y no hacernos daño.</p>'),
        dict(t='Agua', enun='¿Cuándo bebemos agua?',
             sol='<p>Siempre.</p><p class="sol-ok">Antes, durante y después del ejercicio.</p>'),
        dict(t='Ropa', enun='¿Qué ropa llevamos a Educación Física?',
             sol='<p>Cómoda.</p><p class="sol-ok">Ropa de deporte y zapatillas bien atadas.</p>'),
    ],
    test=[
        dict(q='Lo primero de la clase es…', o=[
            ('calentar', True, 'Preparar el cuerpo.'),
            ('jugar muy fuerte', False, 'No.'),
            ('ducharse', False, 'No.'),
            ('irse', False, 'No.')]),
        dict(q='Al final de la clase…', o=[
            ('vuelta a la calma', True, 'Respirar.'),
            ('correr al máximo', False, 'No.'),
            ('saltar', False, 'No.'),
            ('nada', False, 'No.')]),
        dict(q='La mejor bebida al hacer deporte es…', o=[
            ('el agua', True, 'Hidrata.'),
            ('el refresco', False, 'No.'),
            ('el batido', False, 'No.'),
            ('nada', False, 'No.')]),
        dict(q='Las zapatillas deben ir…', o=[
            ('bien atadas', True, 'Seguridad.'),
            ('desatadas', False, 'No.'),
            ('sin calcetines', False, 'No.'),
            ('en la mano', False, 'No.')]),
    ],
    trucos=['Calentar, jugar, calma.', 'Agua y zapatillas atadas.'],
    errores=['Empezar a correr sin calentar.', 'No beber agua cuando hace calor.', 'Jugar con los cordones desatados.'],
    videos=[('hz7Nhi3klfo', 'Plato saludable en Educación Física', 'Mi Educación Física')],
    mas='<p>Haz un calentamiento en casa con tu familia antes de salir a jugar.</p>',
)
