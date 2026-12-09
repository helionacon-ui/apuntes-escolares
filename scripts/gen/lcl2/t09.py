from svgs import *


def figs():
    b = arrow_defs()
    b += txt(10, 34, 'El', FG, 15, 'start', True) + txt(32, 34, 'libro', C6, 15, 'start', True) + txt(80, 34, '[que', C4, 15, 'start', True) + txt(120, 34, 'me prestaste]', FG, 15, 'start', True) + txt(230, 34, 'es precioso.', FG, 15, 'start', True)
    b += f'<path d="M98 16 C 85 2, 66 2, 56 16" fill="none" stroke="{C4}" stroke-width="2" marker-end="url(#arb)"/>' + txt(110, 12, '← antecedente', C4, 11, 'start')
    b += txt(98, 58, '«que» = el cual → CD de «prestaste»', C4, 12, 'start')
    b += line(80, 66, 222, 66, AC, 2) + txt(150, 84, 'sub. de relativo (adjetiva): CN de «libro»', AC, 12, bold=True)
    rel = [('Especificativa', 'Los alumnos que aprobaron celebraron.', 'solo esos alumnos'), ('Explicativa', 'Los alumnos, que aprobaron, celebraron.', 'todos; entre comas'), ('Sin antecedente', 'Quien lo sepa, que hable.', 'hace de sustantivo (S)'), ('Adverbio relativo', 'La casa donde nací.', 'donde = en la que')]
    for k, (n, e, c) in enumerate(rel):
        y = 104 + k * 30
        col = [C6, C3, C5, AC][k]
        b += f'<rect x="8" y="{y}" width="404" height="26" rx="5" fill="{col}" opacity=".1" stroke="{col}"/>' + txt(14, y + 17, n, col, 11, 'start', True) + txt(118, y + 17, e, FG, 10.5, 'start') + txt(408, y + 17, c, MU, 9.5, 'end')
    f1 = svg(420, 228, b, 'Subordinada de relativo con antecedente y clases de relativas')
    adv = [('Tiempo', 'cuando, mientras, en cuanto', C6), ('Causa', 'porque, ya que, puesto que', C4), ('Finalidad', 'para que, a fin de que', AC), ('Condición', 'si, siempre que, con tal de que', C3), ('Concesión', 'aunque, a pesar de que, por más que', C5), ('Consecuencia', 'así que, luego, tan… que', C2), ('Comparación', 'más / menos… que, tan… como', MU)]
    b = ''
    for k, (n, nx, c) in enumerate(adv):
        y = 8 + k * 30
        b += f'<rect x="8" y="{y}" width="404" height="25" rx="5" fill="{c}" opacity=".1" stroke="{c}"/>' + txt(16, y + 17, n, c, 12.5, 'start', True) + txt(130, y + 17, nx, FG, 12, 'start')
    f2 = svg(420, 222, b, 'Subordinadas adverbiales o construcciones con sus nexos principales')
    return [('Relativas', f1, 'El relativo tiene doble papel: une las oraciones y tiene una función dentro de la subordinada.'),
            ('Adverbiales', f2, 'Las adverbiales (o construcciones) expresan circunstancias. El nexo suele bastar para clasificarlas.')]


T = dict(
    n=9, id='relativas-adverbiales', titulo='Oración compuesta II: relativas y adverbiales', bloque='Reflexión sobre la lengua', saberes=['D5'],
    objetivo='Analizar subordinadas de relativo (con y sin antecedente) indicando la función del relativo, y clasificar y analizar las subordinadas adverbiales o construcciones: causales, finales, condicionales, concesivas, consecutivas y comparativas.',
    flash=[
        'Relativos: que, quien, el cual, cuyo (pronombres/determinante); donde, cuando, como (adverbios).',
        'Con antecedente: funcionan como un adjetivo (CN). Especificativas (sin comas) y explicativas (entre comas).',
        'Sin antecedente (libres o semilibres): funcionan como un sustantivo («Quien avisa no es traidor»).',
        'El relativo SIEMPRE tiene función dentro de su oración (S, CD, CC…). La conjunción «que», no.',
        'Adverbiales: tiempo, lugar, modo; y construcciones causales, finales, condicionales, concesivas, consecutivas y comparativas.',
    ],
    cero=[
        'En «el libro que me prestaste», la parte «que me prestaste» describe el libro como lo haría un adjetivo («el libro prestado»). Es una subordinada de relativo.',
        'El «que» relativo se reconoce porque puedes cambiarlo por «el cual» y porque recuerda a una palabra anterior, el antecedente.',
        'Las adverbiales cuentan circunstancias de la acción principal: cuándo, por qué, para qué, con qué condición, a pesar de qué…',
    ],
    fondo=[
        ('Subordinadas de relativo', r'''<p>Para analizar el relativo, sustitúyelo por su antecedente: «el libro <u>que</u> me prestaste» → «me prestaste <u>el libro</u>» → «que» es CD. «La chica <u>cuyo</u> padre trabaja aquí»: «cuyo» es determinante posesivo relativo (dentro del sujeto «cuyo padre»).</p>
<p>Sin antecedente: «<u>Quien</u> lo sepa…» (sujeto de la principal); semilibres con artículo: «<u>Los que</u> llegaron tarde…».</p>'''),
        ('Adverbiales y construcciones', r'''<ul><li><b>Causal</b>: «No salimos <u>porque</u> llovía».</li><li><b>Final</b>: «Te lo digo <u>para que</u> lo sepas».</li><li><b>Condicional</b>: «<u>Si</u> estudias, aprobarás» (prótasis + apódosis).</li><li><b>Concesiva</b>: «<u>Aunque</u> llueva, iremos» (la objeción no impide la acción).</li><li><b>Consecutiva</b>: «Hacía <u>tanto</u> calor <u>que</u> cerraron la playa».</li><li><b>Comparativa</b>: «Lee <u>más que</u> yo».</li></ul>'''),
        ('Casos difíciles', r'''<div class="box trap"><b>Cuidado</b> «Donde», «cuando» y «como» con antecedente son relativas («la ciudad <u>donde</u> nací»); sin antecedente son adverbiales o relativas libres según el análisis que siga tu profesor: explica siempre tu criterio.</div><p>«Aunque» puede ser concesivo (+ subjuntivo/indicativo, con objeción) o adversativo (= pero: «Es caro, aunque merece la pena»).</p>'''),
    ],
    reel='l-t9-relativas', sim=('nexos', 'Clasificador de nexos', 'Escribe o elige un nexo y una oración: el simulador identifica el tipo de subordinada, te da la prueba para comprobarlo y un ejemplo.'),
    ejemplos=[
        dict(t='Relativa con antecedente', enun=r'Analiza: «Los vecinos que viven junto a la rambla temen las riadas».',
             sol=r'''<p>S: «Los vecinos que viven junto a la rambla» (N: vecinos; CN: sub. de relativo especificativa). Dentro de la relativa: «que» pronombre relativo, antecedente «vecinos», función <b>sujeto</b> de «viven»; CCL «junto a la rambla». PV: N «temen» + CD «las riadas».</p>'''),
        dict(t='Concesiva', enun=r'Analiza: «Aunque el examen fue difícil, la mayoría aprobó».',
             sol=r'''<p>Subordinada adverbial (construcción) <b>concesiva</b>: «aunque el examen fue difícil» (nexo: conjunción concesiva; S: «el examen»; PN: «fue» + atributo «difícil»). Principal: S «la mayoría», PV «aprobó».</p>'''),
        dict(t='Relativa sin antecedente y final', enun=r'Analiza: «Quien quiera participar debe inscribirse para que le asignen grupo».',
             sol=r'''<p>Sujeto: [Quien quiera participar] (relativa libre sustantivada; «quien» sujeto de «quiera»; CD: «participar», infinitivo). PV: «debe inscribirse» (perífrasis de obligación) + CCFin: [para que le asignen grupo] (final; «le» CI; «grupo» CD; sujeto omitido: ellos).</p>'''),
    ],
    test=[
        dict(q='En «la ciudad donde nací», «donde» es…', o=[
            ('Adverbio relativo (CCL de «nací»)', True, '= en la que.'),
            ('Conjunción', False, 'Tiene función.'),
            ('Preposición', False, 'No.'),
            ('Adverbio interrogativo', False, 'No hay pregunta.')]),
        dict(q='«Habló tanto que se quedó afónico» es…', o=[
            ('Consecutiva', True, 'Tanto… que.'),
            ('Comparativa', False, 'No compara.'),
            ('Causal', False, 'La causa es hablar, pero la estructura es consecutiva.'),
            ('Relativa', False, '«Que» no es relativo.')]),
        dict(q='Los alumnos, que estaban cansados, se fueron: la relativa es…', o=[
            ('Explicativa', True, 'Entre comas: todos estaban cansados.'),
            ('Especificativa', False, 'Iría sin comas.'),
            ('Sustantiva', False, 'Tiene antecedente.'),
            ('Adverbial', False, 'No.')]),
        dict(q='«Si me avisas, te espero»: «si me avisas» es…', o=[
            ('Condicional (prótasis)', True, 'Expresa la condición.'),
            ('Interrogativa indirecta', False, 'No depende de un verbo de lengua.'),
            ('Concesiva', False, 'No.'),
            ('Causal', False, 'No.')]),
    ],
    trucos=['¿Se puede poner «el cual»? Relativo. ¿No? Conjunción.', 'Sustituye el relativo por su antecedente para sacar su función.', 'Concesiva = «a pesar de que».'],
    errores=['Olvidar la función del relativo.', 'Confundir «porque» (causal) y «por que» (relativo o preposición + que).', 'Llamar causal a la consecutiva.'],
    videos=[('yV7Psit4ins', 'Subordinada de relativo con antecedente', 'LenGuay'),
            ('e85a3uF8MjY', 'Oraciones subordinadas adverbiales', 'Susi Profe')],
    mas=r'''<p>En la PAU de Murcia de 2026 se preguntó por la subordinación de relativo (junio) y por la concesiva (julio): conviene dominar las dos.</p>''',
)
