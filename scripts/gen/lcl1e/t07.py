from svgs import *
from ._fig import tabla


def figs():
    rows = [('Aguda', 'tilde en vocal, -n, -s: café, avión', AC), ('Llana', 'tilde si NO: árbol, lápiz', C2),
            ('Esdrújula', 'siempre: música, pájaro', C3), ('Sobresdrújula', 'siempre: dígaselo', C4),
            ('Hiato', 'í/ú tónica + abierta: día, baúl', C5), ('Monosílabos', 'no: fue, dio · sí: tú/tu, él/el', C6)]
    f1 = tabla(rows, x2=130, size=13, label='Reglas de acentuación')
    rows2 = [('b', '-bir (escribir), -aba, br, bl', AC), ('v', 'tras n, -ivo/-iva, voy, tuve', C2),
             ('g / j', '-gen, -gía · -aje, -jero, dije', C3), ('h', 'hie-, hue-: hielo, huevo', C4), ('ll / y', 'rey, muy · -illo, -illa', C5)]
    f2 = tabla(rows2, x2=70, size=13, label='Algunas reglas de letras')
    return [('Acentuación', f1, 'Primero separa sílabas y busca la tónica; después aplica la regla.'),
            ('Letras', f2, 'Ante la duda, el diccionario de la RAE (dle.rae.es) es gratuito y no pide cuenta.')]


T = dict(
    n=7, id='ortografia', titulo='Ortografía: tildes, letras y puntuación', bloque='Reflexión sobre la lengua', saberes=['D4', 'B5'],
    objetivo='Separar palabras en sílabas, localizar la sílaba tónica y aplicar las reglas de acentuación (generales, diptongos, hiatos y tilde diacrítica), usar correctamente las letras dudosas y los principales signos de puntuación.',
    flash=[
        'Agudas: tilde en vocal, -n, -s. Llanas: al revés. Esdrújulas: siempre.',
        'Diptongo: abierta + cerrada átona o dos cerradas (cie-lo, ciu-dad).',
        'Hiato con cerrada tónica: siempre tilde (dí-a, re-ír).',
        'Tilde diacrítica: tú/tu, él/el, mí/mi, sí/si, té/te, dé/de, sé/se, más/mas.',
        'Interrogativos y exclamativos con tilde: qué, cómo, dónde, cuándo, quién.',
    ],
    cero=[
        'La sílaba tónica es la que suena más fuerte.',
        'La tilde es la raya que a veces se escribe sobre esa sílaba.',
        'Un error de tilde puede cambiar el sentido: papa / papá.',
    ],
    fondo=[
        ('Sílabas y acento', r'''<p>Todas las palabras de dos o más sílabas tienen una sílaba <b>tónica</b>. Según dónde esté son <b>agudas</b> (última: <i>can-ción</i>), <b>llanas</b> (penúltima: <i>me-sa</i>), <b>esdrújulas</b> (antepenúltima: <i>pá-ja-ro</i>) y <b>sobresdrújulas</b>. Las vocales abiertas son <i>a, e, o</i>; las cerradas, <i>i, u</i>. Un <b>diptongo</b> son dos vocales en la misma sílaba (<i>cie-lo</i>); un <b>hiato</b>, en sílabas distintas (<i>po-e-ta</i>).</p>'''),
        ('Reglas de la tilde', r'''<p><b>Agudas</b>: llevan tilde si acaban en vocal, -n o -s (<i>sofá, jamón, anís</i>). <b>Llanas</b>: si no acaban en vocal, -n o -s (<i>fácil, cárcel, móvil</i>). <b>Esdrújulas y sobresdrújulas</b>: siempre (<i>teléfono, cómpramelo</i>). En el diptongo, la tilde va en la abierta (<i>adiós</i>) o en la segunda cerrada (<i>cuídate</i>). Si la vocal cerrada tónica forma <b>hiato</b>, lleva tilde siempre (<i>María, maíz, oído</i>). Los <b>monosílabos</b> no llevan tilde (<i>fue, dio, vio, fe</i>), salvo la <b>diacrítica</b>. Desde 2010 <i>solo</i> y los demostrativos se escriben normalmente sin tilde.</p>'''),
        ('Puntuación', r'''<p><b>Coma</b>: en enumeraciones, tras el vocativo (<i>Lucía, ven</i>), para aislar incisos y antes de <i>pero</i>. Nunca entre sujeto y verbo. <b>Punto</b>: cierra oraciones (seguido), párrafos (aparte) o el texto (final). <b>Dos puntos</b>: antes de una enumeración anunciada, una cita o tras el saludo de una carta. Los signos de <b>interrogación y exclamación</b> se abren y se cierran (¿…?, ¡…!).</p>
<div class="box trap"><b>Cuidado</b> <i>Porque</i> (causa), <i>por qué</i> (pregunta), <i>porqué</i> (sustantivo: el porqué) y <i>por que</i> (preposición + relativo) no son lo mismo.</div>'''),
    ],
    reel='l1e-t7-ortografia', sim=('tilde', '¿Lleva tilde?', 'Escribe una palabra sin tilde, pulsa la sílaba que suena más fuerte y el simulador te dirá si es aguda, llana o esdrújula y cómo se escribe.'),
    ejemplos=[
        dict(t='Clasificar', enun='Pon tilde si hace falta: arbol, cancion, examen, pajaro, reloj, Murcia.',
             sol='<p>Separa, busca la tónica y aplica la regla.</p><p class="sol-ok">árbol (llana en -l), canción (aguda en -n), examen (llana en -n: sin tilde), pájaro (esdrújula), reloj (aguda en -j: sin tilde), Murcia (llana en vocal: sin tilde).</p>'),
        dict(t='Hiatos', enun='¿Por qué llevan tilde «día» y «baúl» si son una llana en vocal y una aguda en -l?',
             sol='<p>Regla del hiato.</p><p class="sol-ok">Porque la vocal cerrada tónica (í, ú) junto a una abierta forma hiato, y en ese caso siempre lleva tilde.</p>'),
        dict(t='Diacrítica', enun='Completa: «¿Quieres ___ (te/té)? — ___ (Si/Sí), gracias. ___ (Tu/Tú) hermano ya ___ (se/sé) ha ido».',
             sol='<p>La tilde diferencia significados.</p><p class="sol-ok">té, Sí, Tu, se.</p>'),
    ],
    test=[
        dict(q='«Lapiz» debe escribirse…', o=[
            ('lápiz', True, 'Llana acabada en -z.'),
            ('lapíz', False, 'La tónica es la primera.'),
            ('lapiz', False, 'Llana que no acaba en vocal, -n ni -s.'),
            ('lápis', False, 'Se escribe con z.')]),
        dict(q='¿Qué palabra está bien escrita?', o=[
            ('examen', True, 'Llana en -n: sin tilde.'),
            ('exámen', False, 'No lleva tilde.'),
            ('cancion', False, 'Aguda en -n: canción.'),
            ('telefono', False, 'Esdrújula: teléfono.')]),
        dict(q='En «Raúl» la tilde se debe a…', o=[
            ('un hiato con vocal cerrada tónica', True, 'Ra-úl.'),
            ('ser aguda en -l', False, 'Las agudas en -l no llevan tilde.'),
            ('la tilde diacrítica', False, 'No.'),
            ('ser esdrújula', False, 'No.')]),
        dict(q='¿Cuál lleva tilde diacrítica correctamente?', o=[
            ('Él vino ayer.', True, 'Pronombre personal.'),
            ('Él coche es rojo.', False, 'Artículo: el.'),
            ('Tú casa es grande.', False, 'Posesivo: tu.'),
            ('Mí perro ladra.', False, 'Posesivo: mi.')]),
    ],
    trucos=['Agudas: tilde con N, S o vocal. Llanas: al revés.', 'Esdrújula = siempre.', 'Si dudas, consulta dle.rae.es.'],
    errores=['*exámen, *joven con tilde (jóvenes sí).', '*fué, *dió (monosílabos sin tilde).', 'Coma entre sujeto y verbo.'],
    videos=[('Bflta3G7rJY', 'Reglas generales de acentuación: agudas, llanas y esdrújulas', 'MarTeLoExplica | Clases Online')],
    mas=r'''<p>Coge un texto tuyo antiguo y busca todas las palabras con tilde: explica la regla de cada una. Haz una lista con tus diez errores más frecuentes y repásala antes de cada examen.</p>''',
)
