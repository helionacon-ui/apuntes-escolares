from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('Común', 'perro, ciudad, mesa', AC), ('Propio', 'Toby, Murcia, Ana · con mayúscula', C4)]
    f1 = tabla(rows, w=400, x2=90, size=16, label='Nombres')
    rows2 = [('el niño', 'masculino · uno', AC), ('la niña', 'femenino · uno', C4), ('los niños', 'masculino · varios', C3), ('las niñas', 'femenino · varias', C6)]
    f2 = tabla(rows2, w=360, x2=120, size=16, label='Género y número')
    return [('Comunes y propios', f1, 'Los nombres propios se escriben con mayúscula.'),
            ('Uno o varios', f2, 'Para el plural añadimos -s o -es.')]


T = dict(
    n=6, id='nombres', titulo='Los nombres', bloque='Reflexión sobre la lengua', saberes=['D1'],
    objetivo='Reconocer los nombres de personas, animales, cosas y lugares, distinguir nombres comunes y propios, y cambiar el género (masculino y femenino) y el número (singular y plural).',
    flash=[
        'Los nombres nombran personas, animales, cosas y lugares.',
        'Común: perro. Propio: Toby.',
        'Propio con mayúscula.',
        'Masculino (el) y femenino (la).',
        'Singular (uno) y plural (varios).',
    ],
    cero=[
        'Tu nombre es un nombre propio.',
        '«Cartagena» y «Murcia» son nombres propios.',
        'Un gato, dos gatos.',
    ],
    fondo=[
        ('¿Qué es un nombre?', '<p>Los <b>nombres</b> (o sustantivos) son las palabras que usamos para llamar a las <b>personas</b> (niña), los <b>animales</b> (delfín), las <b>cosas</b> (lápiz) y los <b>lugares</b> (playa).</p>'),
        ('Comunes y propios', '<p>Los nombres <b>comunes</b> sirven para todos: perro, río, ciudad. Los <b>propios</b> son el nombre de uno solo: <b>Toby</b>, el río <b>Segura</b>, <b>Lorca</b>. Los propios se escriben con <b>mayúscula</b>.</p>'),
        ('Género y número', '<p>Los nombres pueden ser <b>masculinos</b> (el gato) o <b>femeninos</b> (la gata), <b>singular</b> (uno: la flor) o <b>plural</b> (varios: las flores). Para el plural añadimos <b>-s</b> (casa → casas) o <b>-es</b> (flor → flores).</p>\n<div class="box tip"><b>Juego</b> Di un nombre y tu familia lo dice en plural lo más rápido posible.</div>'),
    ],
    reel='l1p-t6-nombres', sim=('genero', 'Juega con los nombres', 'Cambia nombres a femenino o plural y busca los propios.'),
    ejemplos=[
        dict(t='Propio', enun='Busca el nombre propio: «Mi perro Rufo come pienso».',
             sol='<p>El que se escribe con mayúscula.</p><p class="sol-ok">Rufo.</p>'),
        dict(t='Plural', enun='Escribe en plural: el árbol.',
             sol='<p>Acaba en consonante: -es.</p><p class="sol-ok">los árboles.</p>'),
        dict(t='Femenino', enun='Escribe en femenino: el abuelo.',
             sol='<p>Cambia la -o por -a.</p><p class="sol-ok">la abuela.</p>'),
    ],
    test=[
        dict(q='¿Qué palabra es un nombre?', o=[
            ('mesa', True, 'Es una cosa.'),
            ('saltar', False, 'Es una acción.'),
            ('bonito', False, 'Dice cómo es.'),
            ('muy', False, 'No.')]),
        dict(q='¿Cuál es un nombre propio?', o=[
            ('Lorca', True, 'Una ciudad concreta.'),
            ('pueblo', False, 'Común.'),
            ('niño', False, 'Común.'),
            ('río', False, 'Común.')]),
        dict(q='El plural de «pez» es…', o=[
            ('peces', True, 'La z cambia a c.'),
            ('pezs', False, 'No.'),
            ('pezes', False, 'No.'),
            ('pez', False, 'Es singular.')]),
        dict(q='«La gata» es…', o=[
            ('femenino y singular', True, 'Una sola.'),
            ('masculino', False, 'No.'),
            ('plural', False, 'No.'),
            ('propio', False, 'No.')]),
    ],
    trucos=['Propio = mayúscula.', 'Plural: -s o -es.'],
    errores=['Escribir nombres propios con minúscula.', 'Decir «pezs» o «lápizs».', 'Confundir nombres con acciones.'],
    videos=[('5fYFTE1bKhU', 'El sustantivo para niños', 'Aprendemos con Miss Julissa')],
    mas='<p>Escribe los nombres propios de tu familia y de tus mascotas con mayúscula.</p>',
)
