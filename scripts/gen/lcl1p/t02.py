from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('Vocales', 'a · e · i · o · u', AC), ('Consonantes', 'b, c, d, f, g, h, j, k, l…', C4), ('Total', '27 letras', C6)]
    f1 = tabla(rows, w=380, x2=130, size=16, label='El abecedario')
    rows2 = [('ch', 'chocolate', C2), ('ll', 'lluvia', C3), ('rr', 'perro', C4), ('qu', 'queso', C6)]
    f2 = tabla(rows2, w=300, x2=60, size=17, label='Dos letras, un sonido')
    return [('Vocales y consonantes', f1, 'La ñ es una letra muy nuestra: niño, España, montaña.'),
            ('Dígrafos', f2, 'Son dos letras que suenan como una.')]


T = dict(
    n=2, id='abecedario', titulo='Las letras y el abecedario', bloque='Reflexión sobre la lengua', saberes=['D4', 'B3'],
    objetivo='Conocer las letras del abecedario en orden, distinguir vocales y consonantes y leer las letras que van juntas (ch, ll, rr, qu, gu).',
    flash=[
        '27 letras en el abecedario.',
        '5 vocales: a, e, i, o, u.',
        'Las demás son consonantes.',
        'ch, ll, rr, qu: dos letras, un sonido.',
        'Mayúsculas y minúsculas.',
    ],
    cero=[
        'Tu nombre empieza por una letra mayúscula.',
        'La ñ está en «España» y en «niño».',
        'En las listas de clase, los nombres van por orden alfabético.',
    ],
    fondo=[
        ('El abecedario', '<p>El <b>abecedario</b> tiene <b>27 letras</b>: a, b, c, d, e, f, g, h, i, j, k, l, m, n, ñ, o, p, q, r, s, t, u, v, w, x, y, z. Cada letra tiene <b>mayúscula</b> (A) y <b>minúscula</b> (a).</p>'),
        ('Vocales y consonantes', '<p>Las <b>vocales</b> son a, e, i, o, u: suenan solas. Las demás son <b>consonantes</b>: necesitan una vocal para sonar bien (ma, pe, si). La <b>h</b> no suena: hola, huevo.</p>'),
        ('Letras que van juntas', '<p>Hay parejas de letras que hacen un solo sonido: <b>ch</b> (chupete), <b>ll</b> (llave), <b>rr</b> (carro), <b>qu</b> (queso) y <b>gu</b> (guitarra).</p>\n<div class="box tip"><b>Canta</b> Canta el abecedario despacio y señala cada letra.</div>'),
    ],
    reel='l1p-t2-letras', sim=('abc', '¿Qué letra va?', 'Mira el abecedario y di qué letra va antes o después.'),
    ejemplos=[
        dict(t='Orden', enun='¿Qué letra va después de la m?',
             sol='<p>m, n, ñ…</p><p class="sol-ok">La n.</p>'),
        dict(t='Vocales', enun='¿Cuántas vocales tiene «pelota»?',
             sol='<p>p-e-l-o-t-a.</p><p class="sol-ok">3 vocales: e, o, a.</p>'),
        dict(t='Ordenar', enun='Ordena: sol, árbol, luna.',
             sol='<p>Mira la primera letra: a, l, s.</p><p class="sol-ok">árbol, luna, sol.</p>'),
    ],
    test=[
        dict(q='¿Cuál es una vocal?', o=[
            ('e', True, 'a, e, i, o, u.'),
            ('m', False, 'Consonante.'),
            ('p', False, 'Consonante.'),
            ('s', False, 'Consonante.')]),
        dict(q='¿Qué letra no suena?', o=[
            ('h', True, 'Hola, huevo.'),
            ('m', False, 'Suena.'),
            ('a', False, 'Suena.'),
            ('r', False, 'Suena.')]),
        dict(q='¿Qué letra va antes de la c?', o=[
            ('b', True, 'a, b, c.'),
            ('d', False, 'Va después.'),
            ('a', False, 'Va dos antes.'),
            ('e', False, 'No.')]),
        dict(q='«ll» suena en…', o=[
            ('lluvia', True, 'll-u-via.'),
            ('luna', False, 'Una sola l.'),
            ('lápiz', False, 'Una sola l.'),
            ('sol', False, 'No.')]),
    ],
    trucos=['a, e, i, o, u: las cinco vocales.', 'ch, ll, rr, qu, gu: parejas que suenan como una.'],
    errores=['Olvidar la ñ en el abecedario.', 'Escribir la h donde no va o quitarla donde sí va.', 'Confundir la b y la d al escribir.'],
    videos=[('hlhWGi8Owl4', 'Aprende el abecedario con las letras de Smile and Learn', 'Smile and Learn - Español')],
    mas='<p>Haz con tu familia una lista de cosas de casa, una por cada letra del abecedario.</p>',
)
