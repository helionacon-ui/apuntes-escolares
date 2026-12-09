from svgs import *


def figs():
    b = txt(105, 22, 'VARIABLES', AC, 14, bold=True) + txt(315, 22, 'INVARIABLES', C4, 14, bold=True)
    v = [('Sustantivo', 'género, número'), ('Adjetivo', 'género, número, grado'), ('Determinante', 'género, número'), ('Pronombre', 'persona, género, número, caso'), ('Verbo', 'persona, número, tiempo, modo, aspecto, voz')]
    inv = [('Adverbio', 'modo, lugar, tiempo…'), ('Preposición', 'a, ante, bajo, con…'), ('Conjunción', 'coord. / subord.'), ('Interjección', '¡ay!, ¡ojalá!')]
    for k, (n, r) in enumerate(v):
        y = 34 + k * 38
        b += f'<rect x="8" y="{y}" width="200" height="32" rx="6" fill="{AC}" opacity=".1" stroke="{AC}"/>' + txt(16, y + 14, n, AC, 12.5, 'start', True) + txt(16, y + 27, r, FG, 10, 'start')
    for k, (n, r) in enumerate(inv):
        y = 34 + k * 38
        b += f'<rect x="216" y="{y}" width="196" height="32" rx="6" fill="{C4}" opacity=".1" stroke="{C4}"/>' + txt(224, y + 14, n, C4, 12.5, 'start', True) + txt(224, y + 27, r, FG, 10, 'start')
    f1 = svg(420, 230, b, 'Categorías gramaticales variables e invariables con sus rasgos')
    pal = [('Los', 'det. art.', 'm. pl.'), ('peces', 'sust. común', 'm. pl.'), ('muertos', 'adj. (part.)', 'm. pl.'), ('aparecieron', 'verbo', '3.ª pl. pret. perf. simple ind.'), ('ayer', 'adverbio', 'tiempo'), ('en', 'prep.', ''), ('la', 'det. art.', 'f. sg.'), ('orilla', 'sust. común', 'f. sg.')]
    b, x = '', 8
    for k, (p, c, r) in enumerate(pal):
        w = max(48, 9.5 * len(p) + 10)
        if x + w > 414:
            x = 8
        y = 14 if k < 4 else 118
        if k == 4:
            x = 8
        b += txt(x + w / 2, y + 18, p, FG, 15, bold=True) + f'<rect x="{x}" y="{y + 26}" width="{w}" height="3" fill="{AC}"/>' + txt(x + w / 2, y + 46, c, AC, 11, bold=True)
        for j, part in enumerate(r.split(' ', 2) if len(r) > 16 else [r]):
            b += txt(x + w / 2, y + 62 + j * 13, part, MU, 10.5)
        x += w + 8
    f2 = svg(420, 220, b, 'Análisis morfológico de la oración Los peces muertos aparecieron ayer en la orilla')
    return [('Categorías', f1, 'Las variables cambian de forma (flexión); las invariables no.'),
            ('Análisis de una oración', f2, 'Para cada palabra: categoría, subclase y rasgos morfológicos.')]


T = dict(
    n=6, id='morfologia', titulo='Morfología: las categorías gramaticales', bloque='Reflexión sobre la lengua', saberes=['D1'],
    objetivo='Identificar la categoría gramatical de cada palabra de un texto, indicar su subclase y sus rasgos morfológicos, y distinguir los casos dudosos (que, se, lo, como, participios y adjetivos).',
    flash=[
        'Sustantivo: común/propio, concreto/abstracto, contable/no contable. Rasgos: género y número.',
        'Determinantes: artículos, demostrativos, posesivos, numerales, indefinidos, interrogativos/exclamativos.',
        'Pronombres: personales (tónicos y átonos), demostrativos, posesivos, indefinidos, relativos, interrogativos.',
        'Verbo: persona, número, tiempo, modo, aspecto (perfectivo/imperfectivo) y voz. Formas no personales: infinitivo, gerundio, participio.',
        '«Que»: pronombre relativo (sustituible por «el cual»), conjunción, o interrogativo/exclamativo con tilde.',
    ],
    cero=[
        'Cada palabra pertenece a una familia gramatical: sustantivos para nombrar, adjetivos para calificar, verbos para las acciones… Es su categoría.',
        'Algunas cambian de forma (niño, niña, niños): son variables, y esos cambios son sus rasgos. Otras, como «ayer» o «con», nunca cambian.',
        'El análisis morfológico consiste en etiquetar cada palabra con su categoría, subclase y rasgos. Es mecánico si sigues un orden.',
    ],
    fondo=[
        ('Sustantivo, adjetivo y determinante', r'''<p>El determinante acompaña al sustantivo; el pronombre lo sustituye: «<u>este</u> libro» (determinante) frente a «quiero <u>este</u>» (pronombre). Adjetivos: calificativos (explicativos o especificativos) y relacionales («agricultura <u>intensiva</u>», «agua <u>marina</u>»). Grado: positivo, comparativo, superlativo (-ísimo).</p>'''),
        ('El verbo', r'''<p>Analiza: raíz + vocal temática + desinencias. Ejemplo: «aparecieron»: 3.ª persona del plural del pretérito perfecto simple de indicativo, aspecto perfectivo, voz activa, 2.ª conjugación. Las perífrasis («tiene que llegar», «va a llover», «está lloviendo») funcionan como un núcleo verbal.</p>'''),
        ('Palabras con varias categorías', r'''<ul><li><b>Que</b>: relativo («el texto <u>que</u> leí»), conjunción completiva («dijo <u>que</u> vendría»), comparativa («más alto <u>que</u> tú»).</li><li><b>Se</b>: pronombre personal (reflexivo, recíproco, variante de «le»), marca de pasiva refleja o de impersonal, o parte de un verbo pronominal.</li><li><b>Como</b>: adverbio relativo, conjunción causal o condicional, preposición («trabaja como camarero»).</li><li><b>Lo</b>: artículo neutro («<u>lo</u> bueno») o pronombre átono («<u>lo</u> vi»).</li></ul>'''),
    ],
    reel='l-t6-morfologia', sim=('morfo', 'Analizador morfológico', 'Elige una oración y pulsa cada palabra: verás su categoría, su subclase y sus rasgos. Activa el modo reto para comprobar si aciertas tú antes.'),
    ejemplos=[
        dict(t='Análisis completo', enun=r'Analiza morfológicamente: «Nadie se lo había contado».',
             sol=r'''<p>«Nadie»: pronombre indefinido, invariable. «Se»: pronombre personal átono, 3.ª persona, variante de «le» (dativo). «Lo»: pronombre personal átono, 3.ª persona, masculino/neutro singular, acusativo. «Había contado»: verbo «contar», 3.ª singular, pretérito pluscuamperfecto de indicativo, aspecto perfectivo, voz activa, 1.ª conjugación.</p>'''),
        dict(t='Distinguir el «que»', enun=r'Clasifica cada «que»: «Creo que el libro que me prestaste es mejor que el otro».',
             sol=r'''<p>1.º conjunción completiva (introduce una subordinada sustantiva de CD). 2.º pronombre relativo (= «el cual»), antecedente «libro». 3.º conjunción comparativa.</p>'''),
        dict(t='Adjetivo o participio', enun=r'¿Qué categoría tiene «muertos» en «aparecieron peces muertos» y «muerto» en «el pez había muerto»?',
             sol=r'''<p>«Muertos»: adjetivo (participio adjetivado), concuerda en género y número con «peces». «Muerto» en «había muerto»: participio verbal, forma parte del tiempo compuesto e invariable.</p>'''),
    ],
    test=[
        dict(q='En «quiero ese», «ese» es…', o=[
            ('Pronombre demostrativo', True, 'No acompaña a un sustantivo.'),
            ('Determinante demostrativo', False, 'No hay sustantivo detrás.'),
            ('Adjetivo', False, 'No.'),
            ('Adverbio', False, 'No.')]),
        dict(q='«Hubiéramos salido» es…', o=[
            ('1.ª pl. pret. pluscuamperfecto de subjuntivo', True, 'Haber en pretérito imperfecto de subjuntivo + participio.'),
            ('1.ª pl. condicional compuesto', False, 'Sería «habríamos salido».'),
            ('1.ª pl. pret. perfecto de subjuntivo', False, 'Sería «hayamos salido».'),
            ('3.ª pl.', False, 'Es primera persona.')]),
        dict(q='En «lo importante es participar», «lo» es…', o=[
            ('Artículo neutro', True, 'Sustantiva el adjetivo.'),
            ('Pronombre átono', False, 'No sustituye a un CD.'),
            ('Determinante posesivo', False, 'No.'),
            ('Adverbio', False, 'No.')]),
        dict(q='«Relacional» es el adjetivo de…', o=[
            ('Agricultura intensiva → «sector agrícola»', True, 'Indica relación con un ámbito.'),
            ('Agua limpia', False, 'Calificativo.'),
            ('Mucha gente', False, 'Eso es un determinante.'),
            ('Muy grande', False, 'Calificativo con adverbio.')]),
    ],
    trucos=['Si puedes poner «el cual», es pronombre relativo.', 'Determinante si va con sustantivo; si va solo, pronombre.', 'Rasgos del verbo siempre en el mismo orden: persona, número, tiempo, modo.'],
    errores=['Llamar adjetivos a los determinantes.', 'Olvidar el aspecto y la voz en el verbo.', 'Analizar las perífrasis como dos verbos.'],
    videos=[('59zlV_wZ1fM', 'Tipos de palabras o categorías gramaticales', 'José Luis Usero'),
            ('KR8CKe1QXPg', 'Categorías gramaticales: el sustantivo y el sintagma nominal', 'LenGuay')],
    mas=r'''<p>El <a href="https://www.rae.es/dpd/" rel="noopener" target="_blank">Diccionario panhispánico de dudas</a> resuelve los casos difíciles de cada categoría (leísmo, «el cual», «que» con tilde…).</p>''',
)
