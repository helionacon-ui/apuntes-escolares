from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Personaje', 'a quién soy', AC), ('Voz y gestos', 'cómo hablo y me muevo', C3), ('Vestuario', 'disfraces', C4), ('Decorado', 'el lugar', C6)], w=360, x2=145, size=16, label='Hacemos teatro')
    f2 = tabla([('De guante', 'la mano dentro', AC), ('De hilos', 'marionetas', C3), ('De dedo', 'pequeñitos', C4), ('De calcetín', 'reciclados', C6)], w=360, x2=135, size=16, label='Títeres')
    return [('Hacemos teatro', f1, 'Todos ayudamos en la obra.'),
            ('Títeres', f2, 'Con un calcetín viejo puedes hacer un títere.')]


T = dict(
    n=12, id='teatro', titulo='Teatro y títeres', bloque='Expresión corporal', saberes=['B7', 'B1', 'A3'],
    objetivo='Jugar a representar personajes con la voz, los gestos y el cuerpo, hacer títeres y preparar una pequeña obra en grupo, paso a paso.',
    flash=[
        'Personaje: a quién represento.',
        'Voz, cara y cuerpo.',
        'Vestuario y decorado.',
        'Títeres de guante, de hilos, de dedo.',
        'Idea, ensayo y función.',
    ],
    cero=[
        'En muchas fiestas hay teatro de títeres en la calle.',
        'Con un calcetín y dos botones haces un títere.',
        'Al final de la obra, el público aplaude.',
    ],
    fondo=[
        ('Hacer teatro', '<p>En el <b>teatro</b> representamos <b>personajes</b>. Usamos la <b>voz</b> (fuerte, suave, rápida, lenta), la <b>cara</b> (contento, triste, sorprendido) y el <b>cuerpo</b>. Nos ayudan el <b>vestuario</b> y el <b>decorado</b>.</p>'),
        ('Títeres', '<p>Los <b>títeres</b> son muñecos que movemos: de <b>guante</b> (la mano dentro), de <b>hilos</b> (marionetas), de <b>dedo</b> y de <b>calcetín</b>.</p>'),
        ('Nuestra obra', '<p>Para hacer una obra en grupo: 1) elegimos una <b>idea</b>, 2) repartimos personajes, 3) hacemos títeres o disfraces, 4) <b>ensayamos</b> y 5) hacemos la <b>función</b>. ¡Y el público aplaude!</p>\n<div class="box tip"><b>Taller</b> Haz un títere con un calcetín viejo y representa un cuento con tu familia.</div>'),
    ],
    reel='a2p-t12-teatro', sim=('titeres', 'Teatro y títeres', 'Responde sobre teatro, títeres y personajes.'),
    ejemplos=[
        dict(t='Gesto', enun='¿Cómo pones la cara de un personaje sorprendido?',
             sol='<p>Gesto.</p><p class="sol-ok">Ojos muy abiertos y boca abierta.</p>'),
        dict(t='Títere', enun='¿Cómo se mueve una marioneta?',
             sol='<p>Desde arriba.</p><p class="sol-ok">Con hilos.</p>'),
        dict(t='Pasos', enun='¿Qué hacemos antes de la función?',
             sol='<p>Practicar.</p><p class="sol-ok">Ensayar muchas veces.</p>'),
    ],
    test=[
        dict(q='Un títere de guante se mueve con…', o=[
            ('la mano dentro', True, 'Guante.'),
            ('hilos', False, 'Es la marioneta.'),
            ('pilas', False, 'No.'),
            ('agua', False, 'No.')]),
        dict(q='La ropa de los personajes es…', o=[
            ('el vestuario', True, 'Disfraces.'),
            ('el decorado', False, 'Es el lugar.'),
            ('el guion', False, 'No.'),
            ('el telón', False, 'No.')]),
        dict(q='Antes de la función…', o=[
            ('ensayamos', True, 'Practicamos.'),
            ('nos vamos', False, 'No.'),
            ('dormimos', False, 'No.'),
            ('nada', False, 'No.')]),
        dict(q='El público, al final…', o=[
            ('aplaude', True, 'Da las gracias.'),
            ('grita', False, 'No.'),
            ('se duerme', False, 'No.'),
            ('se va corriendo', False, 'No.')]),
    ],
    trucos=['Voz, cara y cuerpo.', 'Idea, ensayo, función.'],
    errores=['Dar la espalda al público.', 'Hablar tan bajito que no se oye.', 'Reírse de los compañeros cuando actúan.'],
    videos=[('LdHpjlkcr9U', 'Nociones básicas del teatro de títeres para niños y niñas', 'Profe Ariel')],
    mas='<p>Organizad en casa una función de títeres con calcetines viejos.</p>',
)
