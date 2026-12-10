from svgs import *
from ._fig import tabla


def figs():
    rows = [('Sustantivo', 'núcleo del SN; género y número: casa, Murcia', AC), ('Adjetivo', 'cualidad; concuerda: azul, pequeña', C2), ('Determinante', 'acompaña al sustantivo: el, este, mi, tres, algún', C3),
            ('Pronombre', 'sustituye al SN: él, lo, esto, que, quién', C4), ('Verbo', 'núcleo del predicado; persona, número, tiempo, modo', C5), ('Adverbio', 'invariable; tiempo, lugar, modo: ayer, aquí, bien', C6),
            ('Preposición / conjunción', 'enlaces: a, con, de / y, pero, que, si', MU), ('Interjección', 'enunciado completo: ¡ay!, ¡olé!', AC)]
    f1 = tabla(rows, x2=150, size=12.5, label='Las categorías gramaticales')
    b = ''
    parts = [('in', 'prefijo', C2), ('mort', 'raíz', AC), ('al', 'sufijo', C4), ('idad', 'sufijo', C6), ('es', 'morf. número', C5)]
    x = 80
    for s, n, c in parts:
        w = 26 + 14 * len(s)
        b += f'<rect x="{x}" y="40" width="{w}" height="40" rx="6" fill="{c}" opacity=".18" stroke="{c}"/>' + txt(x + w / 2, 67, s, c, 18, 'middle', True) + txt(x + w / 2, 100, n, FG, 11.5, 'middle')
        x += w + 8
    b += txt(270, 140, 'Derivación (pre-, -ción) · composición (sacacorchos) · parasíntesis (en-roj-ecer)', FG, 12.5, 'middle')
    b += txt(270, 162, 'Siglas (ONU) · acrónimos (Renfe) · acortamientos (bici)', FG, 12.5, 'middle')
    f2 = svg(540, 180, b, 'Estructura de la palabra y procedimientos de formación')
    return [('Categorías', f1, 'La categoría depende de cómo funciona la palabra en la oración.'),
            ('Formación de palabras', f2, '«Inmortalidades»: prefijo, raíz, dos sufijos y el morfema de número.')]


T = dict(
    n=6, id='palabras', titulo='Las palabras: categorías, formación y significado', bloque='Reflexión sobre la lengua', saberes=['D1', 'D2'],
    objetivo='Reconocer las categorías gramaticales por su forma y su función, segmentar palabras en lexema y morfemas, explicar los procedimientos de formación y las relaciones semánticas.',
    flash=[
        'Variables: sustantivo, adjetivo, determinante, pronombre, verbo. Invariables: adverbio, preposición, conjunción, interjección.',
        'Determinante: acompaña al sustantivo. Pronombre: lo sustituye.',
        'Palabra = lexema (raíz) + morfemas (flexivos y derivativos).',
        'Derivación, composición, parasíntesis; siglas, acrónimos, acortamientos, préstamos.',
        'Sinonimia, antonimia, polisemia, homonimia, hiperonimia; denotación y connotación.',
    ],
    cero=[
        'Las palabras se agrupan en clases según cómo se comportan.',
        'Muchas palabras se forman a partir de otras: pan → panadero → panadería.',
        'Una misma palabra puede tener varios significados según el contexto.',
    ],
    fondo=[
        ('Categorías gramaticales', r'''<p>Cada categoría tiene rasgos <b>morfológicos</b> (variable o no; qué morfemas admite), <b>sintácticos</b> (qué función cumple) y <b>semánticos</b>. «Este» es determinante en «este libro» y pronombre en «quiero este». «Bajo» puede ser adjetivo (un muro bajo), adverbio (habla bajo), preposición (bajo la mesa) o verbo (yo bajo). Por eso la categoría se decide en contexto.</p>'''),
        ('Estructura de la palabra', r'''<p>El <b>lexema</b> aporta el significado léxico; los <b>morfemas flexivos</b> indican género, número, persona, tiempo…; los <b>derivativos</b> (prefijos y sufijos) forman palabras nuevas. En «panaderías»: pan (lexema) + -ad- (interfijo) + -er- y -ía (sufijos) + -s (número). Los morfemas apreciativos (-ico, -ito, -azo) dan matices de tamaño o afecto: el -ico es típico de Murcia.</p>'''),
        ('Formación de palabras', r'''<p><b>Derivación</b>: lexema + afijos (in-útil, carpint-ero). <b>Composición</b>: dos lexemas (sacapuntas, agridulce, hispano-francés). <b>Parasíntesis</b>: prefijo y sufijo a la vez, sin que exista la forma intermedia (en-roj-ecer: no existe «enrojo» ni «rojecer»), o composición + derivación (quinceañero). Otros procedimientos: <b>siglas</b> (DNI), <b>acrónimos</b> (ovni), <b>acortamientos</b> (profe), <b>préstamos</b> (fútbol, chef) y <b>neologismos</b>.</p>'''),
        ('Significado', r'''<p>La <b>denotación</b> es el significado objetivo; la <b>connotación</b>, los valores añadidos (rata: animal / tacaño). Relaciones: sinonimia, antonimia (graduales, complementarios, recíprocos), <b>polisemia</b> (una palabra, varios significados relacionados: banco de peces / de sentarse / de dinero, aunque algunos los tratan como homónimos), <b>homonimia</b> (formas iguales de origen distinto: vino de beber / vino de venir), e <b>hiperonimia</b>/hiponimia (flor → rosa).</p>
<div class="box trap"><b>Cuidado</b> En la parasíntesis no basta con tener prefijo y sufijo: «in-útil-mente» es derivación sucesiva porque existe «inútil».</div>'''),
    ],
    reel='l1e-t6-palabras', sim=('palabras', 'Desmonta palabras', 'Elige una palabra: verás su lexema, sus morfemas y el procedimiento de formación.'),
    ejemplos=[
        dict(t='Categorías', enun='Clasifica las palabras de: «Aquel chico nunca come bastante fruta».',
             sol=r'''<p class="sol-ok">Aquel: determinante demostrativo; chico: sustantivo; nunca: adverbio de negación; come: verbo; bastante: determinante indefinido; fruta: sustantivo.</p>'''),
        dict(t='Formación', enun='Explica cómo se forman: «desordenado», «abrelatas», «aterrizar», «AVE».',
             sol=r'''<p class="sol-ok">desordenado: derivación (des- + orden + -ado); abrelatas: composición (verbo + sustantivo); aterrizar: parasíntesis (a- + tierra + -izar); AVE: sigla (Alta Velocidad Española) que se lee como palabra (acrónimo).</p>'''),
        dict(t='Relaciones semánticas', enun='Indica la relación: a) caliente/frío; b) vino (bebida)/vino (de venir); c) mueble/silla; d) empezar/comenzar.',
             sol=r'''<p class="sol-ok">a) antonimia gradual; b) homonimia; c) hiperonimia; d) sinonimia.</p>'''),
    ],
    test=[
        dict(q='En «Dame ese», «ese» es…', o=[('pronombre', True, 'No acompaña a un sustantivo.'), ('determinante', False, 'No acompaña.'), ('adverbio', False, 'No.'), ('adjetivo', False, 'No.')]),
        dict(q='«Embellecer» se forma por…', o=[('parasíntesis', True, 'em- + bell + -ecer a la vez.'), ('composición', False, 'No hay dos lexemas.'), ('derivación simple', False, 'No existe «embello».'), ('acortamiento', False, 'No.')]),
        dict(q='«Banco» (asiento) y «banco» (entidad) son ejemplo de…', o=[('polisemia u homonimia según el criterio', True, 'Se discute.'), ('sinonimia', False, 'No.'), ('antonimia', False, 'No.'), ('hiperonimia', False, 'No.')]),
        dict(q='Los morfemas flexivos del verbo indican…', o=[('persona, número, tiempo y modo', True, 'Desinencias.'), ('el significado léxico', False, 'Es el lexema.'), ('el tamaño', False, 'Son los apreciativos.'), ('la categoría', False, 'No.')]),
    ],
    trucos=['Para distinguir determinante y pronombre: ¿lleva sustantivo detrás?', 'Para la parasíntesis, prueba a quitar el prefijo o el sufijo: no debe existir la palabra.', 'Define con palabras de la misma categoría.'],
    errores=['Llamar adjetivo a cualquier palabra que acompaña al sustantivo.', 'Confundir siglas con acrónimos.', 'Definir una palabra con otra de su familia.'],
    videos=[('59zlV_wZ1fM', 'Tipos de palabras o categorías gramaticales', 'José Luis Usero'), ('CeD0Yf9-ZhA', '¿Cómo saber si es una palabra simple, derivada, compuesta o parasintética?', 'AnaProfedeLengua')],
    mas=r'''<p>El Diccionario de la lengua española (dle.rae.es) incluye murcianismos como «bajoca» o «acarrear». Busca cinco y comprueba qué marca de uso llevan.</p>''',
)
