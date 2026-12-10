from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('Igual', 'contento = alegre', AC), ('Contrario', 'alto ↔ bajo', C4), ('Pequeño', 'casa → casita, casica', C3)]
    f1 = tabla(rows, w=360, x2=110, size=16, label='Jugar con palabras')
    f2 = flujo([('mar', [''], AC), ('marinero', [''], C3), ('marea', [''], C4), ('marino', [''], C6)], label='Familia de «mar»', bw=88, gap=16, h=52, size=15)
    return [('Sinónimos, antónimos y diminutivos', f1, 'En la Región de Murcia es muy nuestro el diminutivo -ico.'),
            ('Una familia de palabras', f2, 'Todas comparten un trozo y tienen que ver con el mar.')]


T = dict(
    n=9, id='vocabulario', titulo='Palabras nuevas', bloque='Reflexión sobre la lengua', saberes=['D4'],
    objetivo='Aprender palabras nuevas, buscar palabras que significan lo mismo o lo contrario, formar diminutivos y familias de palabras y ordenar palabras como en el diccionario.',
    flash=[
        'Sinónimos: significan lo mismo.',
        'Antónimos: significan lo contrario.',
        'Diminutivos: -ito, -ita, -ico, -ica.',
        'Familia: palabras con un trozo común.',
        'El diccionario va en orden alfabético.',
    ],
    cero=[
        'Bonito y precioso son sinónimos.',
        'Frío y caliente son antónimos.',
        'En Murcia decimos «poquico» y «bonico».',
    ],
    fondo=[
        ('Igual y contrario', '<p>Los <b>sinónimos</b> significan lo mismo: <b>cara</b> y <b>rostro</b>, <b>andar</b> y <b>caminar</b>. Los <b>antónimos</b> significan lo contrario: <b>abrir</b> y <b>cerrar</b>, <b>lleno</b> y <b>vacío</b>.</p>'),
        ('Diminutivos y familias', '<p>Los <b>diminutivos</b> hacen las cosas más pequeñas o más cariñosas: perr<b>ito</b>, mes<b>ita</b>. En la Región de Murcia usamos mucho <b>-ico</b>: gat<b>ico</b>, bon<b>ico</b>. Las <b>familias de palabras</b> comparten un trozo: pan, <b>pan</b>adero, <b>pan</b>adería.</p>'),
        ('El diccionario', '<p>En el <b>diccionario</b> las palabras están en <b>orden alfabético</b>. Si empiezan por la misma letra, miramos la segunda: <b>ca</b>ma va antes que <b>co</b>che.</p>\n<div class="box tip"><b>Reto</b> Cada semana, aprende tres palabras nuevas y úsalas en casa.</div>'),
    ],
    reel='l2p-t9-palabras', sim=('lexico', 'Juega con palabras', 'Busca sinónimos, antónimos, diminutivos y familias.'),
    ejemplos=[
        dict(t='Antónimo', enun='¿Lo contrario de «subir»?',
             sol='<p>Piensa en la escalera.</p><p class="sol-ok">bajar</p>'),
        dict(t='Diminutivo', enun='Diminutivo de «pájaro» con -ico.',
             sol='<p>Añade -ico.</p><p class="sol-ok">pajarico</p>'),
        dict(t='Familia', enun='Escribe dos palabras de la familia de «flor».',
             sol='<p>Comparten «flor».</p><p class="sol-ok">florero, floristería</p>'),
    ],
    test=[
        dict(q='Sinónimo de «bonito»:', o=[
            ('precioso', True, 'Significa lo mismo.'),
            ('feo', False, 'Antónimo.'),
            ('grande', False, 'No.'),
            ('rápido', False, 'No.')]),
        dict(q='Antónimo de «frío»:', o=[
            ('caliente', True, 'Contrario.'),
            ('helado', False, 'Sinónimo.'),
            ('agua', False, 'No.'),
            ('nieve', False, 'No.')]),
        dict(q='Diminutivo de «mesa»:', o=[
            ('mesita', True, 'Pequeña.'),
            ('mesón', False, 'Grande.'),
            ('mesas', False, 'Plural.'),
            ('mesera', False, 'No.')]),
        dict(q='¿Qué palabra va primero en el diccionario?', o=[
            ('barco', True, 'ba-'),
            ('bote', False, 'bo-, después.'),
            ('casa', False, 'c-, después.'),
            ('dedo', False, 'd-, después.')]),
    ],
    trucos=['Igual = sinónimo. Contrario = antónimo.', '-ito, -ita, -ico, -ica: más pequeño.'],
    errores=['Confundir sinónimos y antónimos.', 'Meter en una familia palabras que solo se parecen: «pantalón» no es de «pan».', 'Ordenar solo por la primera letra cuando es la misma.'],
    videos=[('SsPaMzs1xg0', 'Los sinónimos y antónimos para niños', 'Semillitas Inquietas')],
    mas='<p>Jugad en familia a decir contrarios lo más rápido posible: alto, bajo; día, noche…</p>',
)
