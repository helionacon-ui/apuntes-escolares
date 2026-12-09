from svgs import *
from ._fig import tabla, caja


def arbol():
    b = arrow_defs()
    b += caja(170, 6, 160, 38, 'Indoeuropeo', [], MU)
    hijos = [('Griego', C3), ('Itálico', C4), ('Germánico', C2), ('Celta', C5), ('Indoiranio', AC)]
    for k, (n, c) in enumerate(hijos):
        x = 10 + k * 98
        b += caja(x, 70, 90, 34, n, [], c) + line(250, 44, x + 45, 68, MU, 1.2, arrow=True)
    b += caja(118, 128, 90, 34, 'Latín', [], C4) + line(153, 104, 163, 126, MU, 1.2, arrow=True)
    rom = ['castellano', 'catalán', 'gallego', 'portugués', 'francés', 'italiano', 'rumano']
    for k, n in enumerate(rom):
        x = 4 + k * 70
        b += txt(x + 32, 214, n, C4, 11.5) + line(163, 162, x + 32, 200, LN, 1)
    b += txt(250, 236, 'lenguas romances (del latín vulgar)', MU, 11)
    return svg(500, 244, b, 'Del indoeuropeo a las lenguas romances')


def figs():
    rows = [('c, g', 'siempre /k/, /g/: Cicero = Kíkero', AC), ('v (u)', 'como u semiconsonante: vinum = uínum', C2), ('qu', '/kw/: quis = kuís', C3),
            ('ae, oe', 'diptongos /ai/, /oi/: rosae = rósai', C4), ('ph, th, ch', 'griegas: /f/, /t/, /k/', C5), ('Acento', 'nunca en la última; mira la penúltima sílaba', C6)]
    return [('Familia indoeuropea', arbol(), 'Del latín hablado (vulgar) de cada región salieron las lenguas romances. Por eso pater, padre, pare, pai, père y padre se parecen.'),
            ('Pronunciación clásica', tabla(rows, x2=110, size=12, label='Pronunciación clásica'), 'En clase se usa la pronunciación clásica restituida; la tradicional española pronuncia c y g como en castellano.')]


T = dict(
    n=1, id='origen', titulo='El latín: origen, alfabeto, pronunciación y acento', bloque='La lengua latina', saberes=['A1', 'B1'],
    objetivo='Situar el latín en la familia indoeuropea y en el origen de las lenguas romances, leer en voz alta con la pronunciación clásica, distinguir sílabas largas y breves y colocar el acento de las palabras latinas.',
    flash=[
        'El latín es una lengua indoeuropea del grupo itálico, hablada al principio en el Lacio.',
        'Del latín vulgar nacen las lenguas romances: castellano, catalán, gallego, portugués, francés, italiano, rumano…',
        'Pronunciación clásica: c = /k/, g = /g/, v = /u/, qu = /kw/, ae = /ai/.',
        'Acento: las palabras de dos sílabas, en la primera; las de más, en la penúltima si es larga, y si es breve, en la antepenúltima.',
        'Una sílaba es larga por naturaleza (vocal larga, diptongo) o por posición (vocal seguida de dos consonantes).',
    ],
    cero=[
        'El latín era la lengua de los romanos. Ya no lo habla nadie como lengua materna, pero está vivo dentro del castellano.',
        'Casi tres de cada cuatro palabras del castellano vienen del latín.',
        'Leer latín en voz alta es fácil: se pronuncia casi todo como se escribe.',
    ],
    fondo=[
        ('Del indoeuropeo a las lenguas romances', r'''<p>Hace miles de años se hablaba una lengua, el <b>indoeuropeo</b>, de la que no hay textos escritos pero que se reconstruye comparando sus descendientes: griego, lenguas itálicas, germánicas (inglés, alemán), celtas, eslavas, indoiranias (sánscrito, persa). El <b>latín</b> era la lengua itálica del Lacio, la región de Roma. Con la expansión romana se extendió por el Mediterráneo y Europa occidental. Junto al <b>latín culto</b> de los escritores existía el <b>latín vulgar</b>, el hablado por el pueblo, que en cada región evolucionó de forma distinta hasta dar las <b>lenguas romances</b>. En la Edad Media y la Moderna el latín siguió siendo la lengua de la ciencia, la Iglesia y la universidad.</p>'''),
        ('El alfabeto y la pronunciación', r'''<p>El alfabeto latino procede del griego a través de los etruscos y es, con pocos cambios, el nuestro. No tenía letras distintas para i/j ni u/v (se escribía VINVM). En la <b>pronunciación clásica</b>: <b>c</b> y <b>g</b> siempre suenan /k/ y /g/ (Cicero = /kíkero/, gens = /guens/); <b>v</b> es una u semiconsonante (vinum = /uínum/); <b>qu</b> = /kw/; <b>ae</b> y <b>oe</b> son diptongos /ai/ y /oi/; <b>ph</b>, <b>th</b>, <b>ch</b> e <b>y</b> aparecen en palabras griegas; la <b>h</b> se aspiraba suavemente; <b>ll</b> son dos eles (puel-la).</p>'''),
        ('Cantidad y acento', r'''<p>Las vocales latinas podían ser <b>largas</b> (ā) o <b>breves</b> (ă), y eso distinguía palabras: mălum «mal», mālum «manzana». Una sílaba es <b>larga</b> si tiene vocal larga o diptongo (larga por naturaleza) o si su vocal va seguida de dos consonantes o de x (larga por posición: puel-la); si no, es breve. El <b>acento</b> sigue reglas fijas: nunca va en la última sílaba; las palabras de dos sílabas lo llevan en la primera (rósa); las de tres o más lo llevan en la <b>penúltima si es larga</b> (amīcus → amícus; puella → puélla) y en la <b>antepenúltima si la penúltima es breve</b> (dominus → dóminus). Los diccionarios marcan la cantidad cuando no se deduce.</p>
<div class="box trap"><b>Cuidado</b> Una vocal seguida de oclusiva + l o r (p, b, t, d, c, g + l, r) no siempre hace larga la sílaba: ten-ĕ-brae puede ser breve. Si el diccionario marca la cantidad, manda el diccionario.</div>'''),
        ('Una lengua flexiva', r'''<p>El latín es una lengua <b>flexiva</b>: las palabras cambian su terminación (<b>desinencia</b>) según su función. En castellano decimos «la niña ve al poeta» y «el poeta ve a la niña» cambiando el orden y añadiendo «a»; en latín, <i>puella poetam videt</i> y <i>poeta puellam videt</i>: la terminación -m indica el complemento directo, y el orden es libre (aunque el verbo suele ir al final). Esas formas son los <b>casos</b>, que estudiaremos en el tema siguiente. Por eso traducir latín es como resolver un rompecabezas: primero hay que identificar las terminaciones.</p>'''),
    ],
    reel='lat1-t1-origen', sim=('acento', '¿Dónde va el acento?', 'Te doy una palabra latina dividida en sílabas y con la cantidad de la penúltima: elige la sílaba tónica y comprueba la regla.'),
    ejemplos=[
        dict(t='Acentuar', enun=r'''<p>Acentúa: <i>Rōmānus, dominus, fenestra, agricŏla, Carthāgo</i>.</p>''',
             sol=r'''<p>Ro-<b>má</b>-nus (penúltima larga, ā). <b>Dó</b>-mi-nus (penúltima mĭ breve → antepenúltima). Fe-<b>nés</b>-tra (larga por posición: -ne- + s + t). A-<b>grí</b>-co-la (penúltima cŏ breve). Car-<b>thá</b>-go (ā larga).</p>'''),
        dict(t='Leer en voz alta', enun=r'''<p>¿Cómo se pronuncia, en la pronunciación clásica, <i>Caesar Galliam vicit</i>?</p>''',
             sol=r'''<p>/<b>kái</b>-sar <b>gál</b>-li-am <b>uí</b>-kit/: c = k, ae = ai, ll son dos eles, v = u.</p>'''),
        dict(t='Familias de palabras', enun=r'''<p>Compara latín <i>pater, mater, frater</i> con el castellano, el inglés y el alemán. ¿Qué demuestra?</p>''',
             sol=r'''<p>Castellano padre, madre, fraile/hermano; inglés father, mother, brother; alemán Vater, Mutter, Bruder. El parecido regular (p latina ↔ f/v germánica) demuestra un <b>origen común indoeuropeo</b>; el castellano desciende del latín directamente, el inglés y el alemán son lenguas «primas».</p>'''),
    ],
    test=[
        dict(q='El latín pertenece al grupo…', o=[
            ('Itálico de la familia indoeuropea', True, 'Junto al osco y el umbro.'),
            ('Germánico', False, 'Ese es el del inglés y el alemán.'),
            ('Celta', False, 'No.'),
            ('Semítico', False, 'No es indoeuropeo.')]),
        dict(q='En la pronunciación clásica, «Cicero» se lee…', o=[
            ('/kíkero/', True, 'c siempre /k/.'),
            ('/zízero/', False, 'Es la pronunciación española tradicional.'),
            ('/chíchero/', False, 'Es la italiana eclesiástica.'),
            ('/síero/', False, 'No.')]),
        dict(q='Si la penúltima sílaba de una palabra de cuatro sílabas es breve, el acento va en…', o=[
            ('La antepenúltima', True, 'dóminus.'),
            ('La penúltima', False, 'Solo si es larga.'),
            ('La última', False, 'Nunca en la última.'),
            ('La primera siempre', False, 'No.')]),
        dict(q='¿Qué lengua NO es romance?', o=[
            ('El inglés', True, 'Es germánica, aunque tiene mucho léxico latino.'),
            ('El rumano', False, 'Sí lo es.'),
            ('El gallego', False, 'Sí.'),
            ('El italiano', False, 'Sí.')]),
    ],
    trucos=['Para acentuar, mira solo la penúltima sílaba: ¿larga o breve?', 'Dos consonantes seguidas hacen larga la sílaba anterior.', 'Lee los textos en voz alta: la pronunciación ayuda a reconocer las palabras.'],
    errores=['Poner el acento en la última sílaba.', 'Pronunciar ae como dos sílabas a-e.', 'Pensar que el inglés es una lengua romance.'],
    videos=[('8svy6BE4Wxc', 'Cómo pronunciar latín clásico (versión fácil)', 'Paco Álvarez philologus'), ('sXBZe8ZEOD8', 'El acento del latín', 'Paco Álvarez philologus')],
    mas=r'''<p>Busca en un diccionario etimológico diez palabras de tu día a día y comprueba cuántas vienen del latín. Fíjate también en las inscripciones latinas de edificios y monumentos de tu ciudad: con lo que sabes ya puedes leerlas en voz alta.</p>''',
)
