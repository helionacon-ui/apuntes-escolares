from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Amarillo', 'como el sol', C3), ('Rojo', 'como una fresa', C4), ('Azul', 'como el mar', C2)], w=360, x2=106, size=16, label='Colores primarios')
    f2 = tabla([('Amarillo + azul', 'verde', C6), ('Amarillo + rojo', 'naranja', C4), ('Rojo + azul', 'morado', AC), ('+ blanco', 'más claro', C3)], w=360, x2=174, size=16, label='Mezclas')
    return [('Colores primarios', f1, 'Mezclándolos salen los demás.'),
            ('Mezclas', f2, 'El negro oscurece: usa muy poquito.')]


T = dict(
    n=3, id='color', titulo='Los colores', bloque='Crear con imágenes', saberes=['B2', 'B3'],
    objetivo='Conocer los colores primarios y los que salen al mezclarlos, distinguir colores cálidos y fríos y usarlos para expresar emociones.',
    flash=[
        'Primarios: amarillo, rojo y azul.',
        'Amarillo + azul = verde.',
        'Amarillo + rojo = naranja.',
        'Rojo + azul = morado.',
        'Cálidos y fríos.',
    ],
    cero=[
        'El cielo de Cartagena en verano es azul intenso.',
        'Los limones de la huerta son amarillos.',
        'El atardecer tiene colores cálidos.',
    ],
    fondo=[
        ('Primarios', '<p>Los colores <b>primarios</b> son <b>amarillo</b>, <b>rojo</b> y <b>azul</b>. Con ellos podemos hacer muchos otros mezclándolos.</p>'),
        ('Mezclar', '<p><b>Amarillo + azul = verde</b>. <b>Amarillo + rojo = naranja</b>. <b>Rojo + azul = morado</b>. Si añadimos <b>blanco</b>, el color se aclara; con <b>negro</b>, se oscurece.</p>'),
        ('Cálidos y fríos', '<p>Los colores <b>cálidos</b> (rojo, naranja, amarillo) recuerdan al fuego y al sol. Los <b>fríos</b> (azul, verde, morado) recuerdan al agua y al hielo. Los colores también expresan emociones.</p>\n<div class="box tip"><b>Experimento</b> Con témperas, mezcla amarillo y azul en un plato: ¡aparece el verde!</div>'),
    ],
    reel='a2p-t3-color', sim=('paleta', 'Mezcla colores', 'Elige dos colores y mira qué color sale al mezclarlos.'),
    ejemplos=[
        dict(t='Mezcla', enun='¿Qué sale de amarillo y rojo?',
             sol='<p>Piensa en una naranja.</p><p class="sol-ok">Naranja.</p>'),
        dict(t='Cálido', enun='Pinta un fuego. ¿Colores cálidos o fríos?',
             sol='<p>Fuego: calor.</p><p class="sol-ok">Cálidos: rojo, naranja y amarillo.</p>'),
        dict(t='Aclarar', enun='Quieres un azul más clarito. ¿Qué añades?',
             sol='<p>Aclarar.</p><p class="sol-ok">Blanco.</p>'),
    ],
    test=[
        dict(q='¿Cuál es un color primario?', o=[
            ('azul', True, 'Amarillo, rojo, azul.'),
            ('verde', False, 'Sale de mezclar.'),
            ('naranja', False, 'Sale de mezclar.'),
            ('morado', False, 'Sale de mezclar.')]),
        dict(q='Amarillo + azul =', o=[
            ('verde', True, 'Mezcla.'),
            ('rojo', False, 'No.'),
            ('naranja', False, 'No.'),
            ('blanco', False, 'No.')]),
        dict(q='¿Cuál es un color frío?', o=[
            ('azul', True, 'Como el agua.'),
            ('rojo', False, 'Cálido.'),
            ('naranja', False, 'Cálido.'),
            ('amarillo', False, 'Cálido.')]),
        dict(q='Para aclarar un color añado…', o=[
            ('blanco', True, 'Lo aclara.'),
            ('negro', False, 'Oscurece.'),
            ('rojo', False, 'Cambia el color.'),
            ('agua sucia', False, 'No.')]),
    ],
    trucos=['Amarillo, rojo, azul: primarios.', 'Blanco aclara, negro oscurece.'],
    errores=['Mezclar demasiados colores: sale marrón.', 'Echar mucho negro.', 'No lavar el pincel entre colores.'],
    videos=[('HV33Wrfh7f8', 'Los colores primarios y secundarios', 'Happy Learning Español')],
    mas='<p>Pinta un paisaje solo con colores cálidos y otro solo con fríos.</p>',
)
