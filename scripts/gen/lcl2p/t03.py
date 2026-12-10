from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('sol', '1 sílaba · 👏', AC), ('ca-sa', '2 sílabas · 👏👏', C3), ('pe-lo-ta', '3 sílabas · 👏👏👏', C4), ('ma-ri-po-sa', '4 sílabas · 👏👏👏👏', C6)]
    f1 = tabla(rows, w=380, x2=130, size=16, label='Contar sílabas')
    f2 = flujo([('pa', [''], AC), ('+ to', [''], C3), ('= pato', [''], C6)], label='Sílabas que forman palabras', bw=100, gap=28, h=56, size=18)
    return [('Palmadas', f1, 'Cada golpe de voz es una sílaba.'),
            ('Juntar sílabas', f2, 'Cambia el orden: to + pa… ¡no existe!')]


T = dict(
    n=3, id='silabas', titulo='Sílabas y palabras', bloque='Comunicación', saberes=['B3', 'D5'],
    objetivo='Separar las palabras en sílabas con palmadas, contar sílabas, formar palabras nuevas juntando sílabas y leer palabras con sílabas directas, inversas y trabadas.',
    flash=[
        'Una sílaba es un golpe de voz.',
        'Da una palmada por sílaba.',
        'Cada sílaba tiene al menos una vocal.',
        'Juntando sílabas formamos palabras.',
        'pla, bra, tre: sílabas trabadas.',
    ],
    cero=[
        'Tu nombre tiene sílabas: Lu-cí-a tiene 3.',
        'Car-ta-ge-na tiene 4.',
        'Pan tiene solo 1.',
    ],
    fondo=[
        ('La sílaba', '<p>Cuando decimos una palabra despacio, la partimos en trocitos: <b>me-sa</b>. Cada trocito es una <b>sílaba</b>. Si damos una <b>palmada</b> por cada una, sabemos cuántas tiene.</p>'),
        ('Palabras largas y cortas', '<p>Hay palabras de <b>una</b> sílaba (sol, mar, pan), de <b>dos</b> (ca-sa), de <b>tres</b> (to-ma-te) y de <b>más</b> (bi-ci-cle-ta). Cada sílaba tiene al menos <b>una vocal</b>.</p>'),
        ('Sílabas difíciles', '<p>Algunas sílabas llevan dos consonantes juntas: <b>pla</b>-to, <b>bra</b>-zo, <b>flo</b>-res, <b>tre</b>-n. Se llaman <b>trabadas</b>. Otras empiezan por vocal: <b>al</b>-to, <b>es</b>-ta.</p>\n<div class="box tip"><b>Juego</b> Di una palabra y tu familia dice otra que empiece por la última sílaba: pe-lo-<b>ta</b> → <b>ta</b>-za…</div>'),
    ],
    reel='l2p-t3-silabas', sim=('silabas', 'Palmadas', 'Elige o escribe una palabra y mira sus sílabas de colores.'),
    ejemplos=[
        dict(t='Contar', enun='¿Cuántas sílabas tiene «zapato»?',
             sol='<p>za-pa-to.</p><p class="sol-ok">3 sílabas.</p>'),
        dict(t='Formar', enun='Junta las sílabas: lu + na.',
             sol='<p>Lee seguido.</p><p class="sol-ok">luna</p>'),
        dict(t='Nueva palabra', enun='Cambia la primera sílaba de «gato» por «pa».',
             sol='<p>pa + to.</p><p class="sol-ok">pato</p>'),
    ],
    test=[
        dict(q='¿Cuántas sílabas tiene «mar»?', o=[
            ('1', True, 'Un golpe de voz.'),
            ('2', False, 'No.'),
            ('3', False, 'No.'),
            ('0', False, 'No.')]),
        dict(q='¿Cómo se separa «camisa»?', o=[
            ('ca-mi-sa', True, 'Tres sílabas.'),
            ('cam-isa', False, 'No.'),
            ('c-a-m-i-s-a', False, 'Son letras.'),
            ('cami-sa', False, 'Falta una separación.')]),
        dict(q='Cada sílaba tiene al menos…', o=[
            ('una vocal', True, 'Siempre.'),
            ('dos consonantes', False, 'No.'),
            ('una h', False, 'No.'),
            ('tres letras', False, 'No.')]),
        dict(q='¿Qué palabra tiene 4 sílabas?', o=[
            ('mariposa', True, 'ma-ri-po-sa.'),
            ('sol', False, '1.'),
            ('perro', False, '2.'),
            ('tomate', False, '3.')]),
    ],
    trucos=['Una palmada, una sílaba.', 'Sin vocal no hay sílaba.'],
    errores=['Separar letras en vez de sílabas.', 'Romper las sílabas trabadas: p-la-to.', 'Olvidar sílabas al escribir palabras largas.'],
    videos=[('5kssWqmNwp8', 'Las sílabas para niños', 'Profesor Conejo')],
    mas='<p>Busca en un cuento palabras de 1, 2, 3 y 4 sílabas y haz cuatro listas.</p>',
)
