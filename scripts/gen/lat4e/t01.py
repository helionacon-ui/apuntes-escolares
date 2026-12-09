from svgs import *
from ._fig import tabla


def figs():
    b = ''
    ramas = [('Indoeuropeo', 210, 20, MU), ('Itálico', 110, 75, C4), ('Germánico', 230, 75, C2), ('Griego', 340, 75, C5), ('Latín', 110, 130, AC)]
    for t, x, y, c in ramas:
        b += f'<rect x="{x - 50}" y="{y}" width="100" height="30" rx="6" fill="{c}" opacity=".2" stroke="{c}"/>' + txt(x, y + 20, t, c, 12.5, 'middle', True)
    b += line(210, 50, 110, 75, MU, 1.2) + line(210, 50, 230, 75, MU, 1.2) + line(210, 50, 340, 75, MU, 1.2) + line(110, 105, 110, 130, C4, 1.2)
    for i, t in enumerate(['castellano', 'catalán', 'gallego', 'portugués', 'francés', 'italiano', 'rumano']):
        x = 20 + i * 58
        b += line(110, 160, x + 25, 190, AC, 1) + txt(x + 25, 205, t, FG, 10.5, 'middle')
    f1 = svg(440, 215, b, 'Del indoeuropeo a las lenguas romances')
    rows = [('c', 'siempre /k/: Cicero = «Kíkero»', AC), ('g', 'siempre suave: genus = «guénus»', C2), ('v', 'como /u/: vinum = «uínum»', C4),
            ('ae', 'diptongo /ai/: rosae = «rósai»', C5), ('Acento', 'nunca en la última; penúltima larga → ahí', C6)]
    f2 = tabla(rows, x2=90, size=12.5, label='Pronunciación clásica')
    return [('Familia de lenguas', f1, 'El latín pertenece a la familia indoeuropea y dio origen a las lenguas romances.'),
            ('Pronunciar', f2, 'La pronunciación clásica es la de la época de Cicerón.')]


T = dict(
    n=1, id='origen', titulo='El latín: origen, alfabeto y pronunciación', bloque='El texto latino', saberes=['A1', 'B1'],
    objetivo='Situar el latín en la familia indoeuropea, reconocer las lenguas romances, leer en voz alta con la pronunciación clásica y aplicar la regla del acento.',
    flash=[
        'El latín es una lengua indoeuropea, nacida en el Lacio (Roma).',
        'Lenguas romances: castellano, catalán, gallego, portugués, francés, italiano, rumano…',
        'Alfabeto latino: el que usamos hoy, con pequeñas diferencias.',
        'Pronunciación clásica: c = /k/, g suave, v = /u/, ae = /ai/.',
        'Acento: nunca en la última; si la penúltima es larga, ahí; si es breve, en la antepenúltima.',
    ],
    cero=[
        'El castellano viene del latín, la lengua de los antiguos romanos.',
        'Escribimos con el alfabeto latino.',
        'Leer latín es más fácil de lo que parece: casi todo suena como se escribe.',
    ],
    fondo=[
        ('Una lengua indoeuropea', r'''<p>El latín se hablaba en el <b>Lacio</b>, la región de Roma. Pertenece a la gran familia <b>indoeuropea</b>, junto con el griego, las lenguas germánicas (inglés, alemán) y otras. Con la expansión de Roma se extendió por el Mediterráneo; el <b>latín vulgar</b> hablado evolucionó en cada territorio y dio lugar a las <b>lenguas romances</b>.</p>'''),
        ('El alfabeto', r'''<p>Los romanos tomaron su alfabeto de los etruscos, que a su vez lo habían adaptado del griego. Tenía 23 letras; la J, la U y la W se añadieron mucho después. Se escribía en mayúsculas y sin separar bien las palabras en muchas inscripciones, como las que se conservan en Cartagena.</p>'''),
        ('Pronunciación y acento', r'''<p>En la pronunciación clásica, la <b>c</b> siempre suena /k/ y la <b>g</b> siempre suave; la <b>v</b> suena /u/; <b>ae</b> suena /ai/ y <b>oe</b> /oi/. Para el acento: las palabras de dos sílabas llevan el acento en la penúltima; en las de más sílabas, si la penúltima es larga va ahí (a-mī-cus), y si es breve, en la antepenúltima (dó-mi-nus). En latín no se escriben tildes.</p>
<div class="box trap"><b>Cuidado</b> «Caesar» se pronuncia «Káisar»: de ahí viene el alemán <i>Kaiser</i>.</div>'''),
    ],
    reel='la4-t1-origen', sim=('acento', '¿Dónde va el acento?', 'Te doy una palabra latina dividida en sílabas y con la cantidad de la penúltima: elige la sílaba tónica y comprueba la regla.'),
    ejemplos=[
        dict(t='Pronunciar', enun='¿Cómo se pronuncian Cicero, Caesar y vinum?',
             sol='<p>«Kíkero», «Káisar», «uínum».</p><p class="sol-ok">c = /k/, ae = /ai/, v = /u/.</p>'),
        dict(t='Acento', enun='Acentúa: ro-sa, a-mī-cus (penúltima larga), dó-mi-nus (penúltima breve).',
             sol='<p>Rósa (dos sílabas: penúltima); amícus (penúltima larga); dóminus (penúltima breve → antepenúltima).</p><p class="sol-ok">Regla de la penúltima.</p>'),
        dict(t='Familias', enun='¿Es el inglés una lengua romance?',
             sol='<p>No: es germánica, aunque tiene muchísimo léxico de origen latino (por el francés y por préstamos cultos).</p><p class="sol-ok">Germánica.</p>'),
    ],
    test=[
        dict(q='El latín se hablaba originalmente en…', o=[
            ('el Lacio', True, 'Región de Roma.'),
            ('Grecia', False, 'Allí, el griego.'),
            ('Hispania', False, 'Llegó después.'),
            ('Egipto', False, 'No.')]),
        dict(q='Una lengua romance es…', o=[
            ('el rumano', True, 'Viene del latín.'),
            ('el inglés', False, 'Germánica.'),
            ('el euskera', False, 'No es indoeuropea.'),
            ('el griego', False, 'Otra rama.')]),
        dict(q='En latín clásico, «c» suena siempre…', o=[
            ('/k/', True, 'Cicero = Kíkero.'),
            ('/θ/', False, 'Pronunciación posterior.'),
            ('/s/', False, 'No.'),
            ('/ch/', False, 'Eso es en italiano.')]),
        dict(q='Si la penúltima sílaba es breve, el acento va en…', o=[
            ('la antepenúltima', True, 'Dó-mi-nus.'),
            ('la penúltima', False, 'Solo si es larga.'),
            ('la última', False, 'Nunca en latín.'),
            ('la primera siempre', False, 'No.')]),
    ],
    trucos=['c y g siempre «duras».', 'Nunca acento en la última.', 'Penúltima larga = acento ahí.'],
    errores=['Pronunciar «Cícero» con /θ/.', 'Pensar que el inglés es romance.', 'Poner tildes al escribir latín.'],
    videos=[('8svy6BE4Wxc', 'Cómo pronunciar latín clásico (versión fácil)', 'Paco Álvarez philologus'), ('sXBZe8ZEOD8', 'El acento del latín', 'Paco Álvarez philologus')],
    mas=r'''<p>Busca una inscripción latina de Cartagena (por ejemplo, en el Museo del Teatro Romano) e intenta leerla en voz alta con la pronunciación clásica.</p>''',
)
