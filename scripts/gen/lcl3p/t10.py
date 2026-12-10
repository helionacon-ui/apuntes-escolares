from svgs import *
from ._fig import tabla


def figs():
    rows = [('Aguda', 'tónica la última: camión, reloj', AC), ('Llana', 'la penúltima: árbol, mesa', C3), ('Esdrújula', 'la antepenúltima: pájaro', C6)]
    f1 = tabla(rows, x2=120, size=15, label='Según la sílaba tónica')
    rows2 = [('Agudas', 'tilde si acaban en n, s o vocal', AC), ('Llanas', 'tilde si NO acaban en n, s o vocal', C3), ('Esdrújulas', 'tilde siempre', C6)]
    f2 = tabla(rows2, x2=120, size=15, label='Reglas de la tilde')
    return [('Agudas, llanas y esdrújulas', f1, 'La sílaba tónica es la que suena más fuerte.'),
            ('Cuándo se pone tilde', f2, 'Ca-mión lleva tilde; re-loj, no.')]


T = dict(
    n=10, id='ortografia', titulo='Ortografía', bloque='Reflexión sobre la lengua', saberes=['D5'],
    objetivo='Dividir palabras en sílabas, distinguir agudas, llanas y esdrújulas y aplicar las reglas de la tilde, usar la mayúscula y los signos de puntuación y escribir bien palabras con b/v, g/j, h, r/rr y c/z.',
    flash=[
        'Sílaba tónica: la que suena más fuerte.',
        'Agudas, llanas y esdrújulas.',
        'Esdrújulas: siempre con tilde.',
        'Mayúscula al empezar y en nombres propios.',
        'mb, mp, -aba, br, bl: con b.',
    ],
    cero=[
        '«Murciélago» es esdrújula y lleva tilde.',
        '«Cartagena» es llana y acaba en vocal: sin tilde.',
        '«Cambio» se escribe con mb.',
    ],
    fondo=[
        ('La tilde', r'''<p>La <b>sílaba tónica</b> es la que pronunciamos con más fuerza. Las palabras son <b>agudas</b> (tónica la última), <b>llanas</b> (la penúltima) o <b>esdrújulas</b> (la antepenúltima). Las agudas llevan tilde si acaban en <b>n, s o vocal</b>; las llanas, si <b>no</b> acaban así; las esdrújulas, <b>siempre</b>.</p>'''),
        ('Reglas útiles', r'''<p>Se escribe <b>m antes de p y b</b> (campo, tambor). Con <b>b</b>: los grupos br, bl y las terminaciones -aba del pasado (cantaba). Con <b>v</b>: después de n (enviar) y los adjetivos en -avo, -ivo (activo). <b>r</b> suena fuerte al inicio y tras n, l, s (rosa, Enrique); entre vocales se escribe <b>rr</b> (perro).</p>'''),
        ('Puntuación', r'''<p>El <b>punto</b> cierra una oración y la siguiente empieza con <b>mayúscula</b>. La <b>coma</b> separa elementos de una lista. Los signos <b>¿?</b> y <b>¡!</b> se ponen al principio y al final.</p>
<div class="box tip"><b>Truco</b> Da una palmada por sílaba y di la palabra alargando cada vez una sílaba distinta: la que suena natural es la tónica.</div>'''),
    ],
    reel='l3p-t10-ortografia', sim=('tilde', '¿Lleva tilde?', 'Elige o escribe una palabra sin tilde, pulsa su sílaba tónica y comprueba si debe llevarla.'),
    ejemplos=[
        dict(t='Clasificar', enun='¿Aguda, llana o esdrújula? sofá, lápiz, música.',
             sol='<p>Busca la sílaba fuerte.</p><p class="sol-ok">sofá aguda, lápiz llana, música esdrújula.</p>'),
        dict(t='Tilde', enun='¿Lleva tilde? «cancion», «arbol», «pared».',
             sol='<p>Aplica las reglas.</p><p class="sol-ok">canción (aguda en n), árbol (llana en l), pared sin tilde (aguda en d).</p>'),
        dict(t='mb / mp', enun='Completa: ca_po, ta_bién, si_pático.',
             sol='<p>m antes de p y b.</p><p class="sol-ok">campo, también, simpático</p>'),
    ],
    test=[
        dict(q='«Teléfono» es…', o=[
            ('esdrújula', True, 'te-LÉ-fo-no.'),
            ('aguda', False, 'No.'),
            ('llana', False, 'No.'),
            ('monosílaba', False, 'No.')]),
        dict(q='¿Qué palabra está bien escrita?', o=[
            ('ratón', True, 'Aguda en n.'),
            ('raton', False, 'Le falta la tilde.'),
            ('ráton', False, 'Tilde en sitio equivocado.'),
            ('ratonn', False, 'No.')]),
        dict(q='Delante de p y b se escribe…', o=[
            ('m', True, 'Siempre.'),
            ('n', False, 'No.'),
            ('ñ', False, 'No.'),
            ('cualquiera', False, 'No.')]),
        dict(q='Las esdrújulas llevan tilde…', o=[
            ('siempre', True, 'Sin excepción.'),
            ('nunca', False, 'No.'),
            ('si acaban en n', False, 'Esa regla es de agudas.'),
            ('solo a veces', False, 'Siempre.')]),
    ],
    trucos=['Esdrújula = siempre tilde.', 'Agudas con tilde: n, s, vocal.'],
    errores=['Escribir «arbol» sin tilde.', 'Poner n antes de b: «canbio».', 'Olvidar la mayúscula después del punto.'],
    videos=[('817UeqYCx3Q', 'Palabras agudas, llanas y esdrújulas, y la sílaba tónica', 'SmartFun')],
    mas=r'''<p>Haz un dictado de cinco frases con tu familia y corrígelo con las reglas de este tema.</p>''',
)
