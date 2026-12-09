from svgs import *


def figs():
    tipos = [('Copulativas', 'y, e, ni', 'Estudia y trabaja.', C6), ('Disyuntivas', 'o, u', '¿Vienes o te quedas?', C3), ('Adversativas', 'pero, sino, mas', 'Llovió, pero salimos.', C4), ('Distributivas', 'unos…, otros…', 'Unos ríen, otros lloran.', C5), ('Explicativas', 'es decir, o sea', 'Es ovíparo, es decir, pone huevos.', AC), ('Yuxtapuestas', ', ; :', 'Llegué tarde: había atasco.', MU)]
    b = ''
    for k, (n, nx, e, c) in enumerate(tipos):
        y = 8 + k * 35
        b += f'<rect x="8" y="{y}" width="404" height="30" rx="6" fill="{c}" opacity=".1" stroke="{c}"/>' + txt(16, y + 20, n, c, 12.5, 'start', True) + txt(120, y + 20, nx, FG, 12, 'start', True) + txt(225, y + 20, e, MU, 11.5, 'start')
    f1 = svg(420, 220, b, 'Clases de oraciones coordinadas y yuxtapuestas con sus nexos y ejemplos')
    fun = [('Sujeto', 'Me preocupa [que no llueva].', '→ eso me preocupa'), ('CD', 'Dijo [que vendría].', '→ lo dijo'), ('Atributo', 'El problema es [que no hay agua].', '→ lo es'), ('C. régimen', 'Se olvidó [de que había examen].', '→ se olvidó de eso'), ('CN', 'La idea [de que vuelvan] me alegra.', '→ la idea de eso'), ('C. adjetivo', 'Estoy seguro [de que aprobará].', '→ seguro de eso')]
    b = ''
    for k, (f, e, p) in enumerate(fun):
        y = 8 + k * 35
        c = [C4, AC, C6, C3, C5, C2][k]
        b += f'<rect x="8" y="{y}" width="404" height="30" rx="6" fill="{c}" opacity=".1" stroke="{c}"/>' + txt(16, y + 20, f, c, 12.5, 'start', True) + txt(105, y + 20, e, FG, 12, 'start') + txt(408, y + 20, p, MU, 11, 'end')
    f2 = svg(420, 220, b, 'Funciones de las subordinadas sustantivas con la prueba de sustitución por eso')
    return [('Coordinación', f1, 'Las coordinadas tienen el mismo nivel sintáctico; el nexo indica la relación de significado.'),
            ('Sustantivas', f2, 'La subordinada sustantiva hace la función de un sustantivo: se puede cambiar por «eso».')]


T = dict(
    n=8, id='coordinadas-sustantivas', titulo='Oración compuesta I: coordinación y subordinadas sustantivas', bloque='Reflexión sobre la lengua', saberes=['D5'],
    objetivo='Distinguir oraciones simples y compuestas, clasificar coordinadas y yuxtapuestas, y analizar subordinadas sustantivas indicando su nexo y su función.',
    flash=[
        'Oración compuesta: dos o más verbos en forma personal (o infinitivos con función nominal).',
        'Coordinadas: copulativas, disyuntivas, adversativas, distributivas, explicativas. Yuxtapuestas: sin nexo.',
        'Sustantivas: nexo «que», «si», interrogativos (qué, quién, cómo…) o infinitivo. Prueba: «eso».',
        'Funciones: sujeto, CD, atributo, CRég, CN, CAdj, (CI o CC: raras).',
        'Estilo indirecto: «Preguntó si había clase» (sustantiva de CD con «si» interrogativo).',
    ],
    cero=[
        'Cuando en una oración hay dos verbos conjugados, hay dos proposiciones. Pueden ir al mismo nivel (coordinadas) o una dentro de otra (subordinadas).',
        'Las subordinadas sustantivas son las más fáciles de reconocer: ocupan el lugar de un sustantivo y se pueden cambiar por «eso».',
        'Si la cambias por «eso» y ves qué función hace «eso», ya sabes la función de la subordinada.',
    ],
    fondo=[
        ('Coordinación y yuxtaposición', r'''<p>Coordinadas: «[Estudia por la mañana] <u>y</u> [trabaja por la tarde]». Adversativas: restrictivas (pero, aunque = pero) y exclusivas (sino: «No vino él, <u>sino</u> su hermana»). Yuxtapuestas: unidas por signos de puntuación, aunque haya relación de causa o consecuencia.</p>'''),
        ('Subordinadas sustantivas', r'''<p>Nexos: conjunción «que» (no tiene función dentro de la subordinada), «si» interrogativo, pronombres y adverbios interrogativos (sí tienen función: «No sé <u>quién</u> vendrá»: «quién» es sujeto de «vendrá»). Infinitivo: «Me gusta <u>leer</u>» (sujeto).</p>
<div class="box key"><b>Idea clave</b> Analiza primero la oración principal tomando la subordinada como un bloque; después, por dentro.</div>'''),
        ('Cómo presentarlo en el examen', r'''<p>Indica: tipo de oración compuesta, nexo y su categoría, función de la subordinada y análisis interno de cada proposición (sujeto, predicado y complementos). Usa corchetes o cajas, pero de forma clara.</p>
<div class="box trap"><b>Cuidado</b> El «que» de las sustantivas no se puede sustituir por «el cual»: si se puede, es relativo (tema 9).</div>'''),
    ],
    reel='l-t8-sustantivas', sim=('sustantivas', '¿Qué función hace la subordinada?', 'Elige una oración: cambia la subordinada por «eso» y decide su función. El simulador comprueba tu respuesta y analiza el nexo.'),
    ejemplos=[
        dict(t='Sustantiva de CD', enun=r'Analiza: «Los científicos advierten de que la laguna necesita tiempo» y «Los científicos dicen que la laguna necesita tiempo».',
             sol=r'''<p>1) «de que la laguna necesita tiempo»: subordinada sustantiva de <b>complemento de régimen</b> («advierten de eso»). 2) «que la laguna necesita tiempo»: sustantiva de <b>CD</b> («lo dicen»). En ambas, «que» es conjunción sin función; S de la subordinada: «la laguna»; N: «necesita»; CD: «tiempo».</p>'''),
        dict(t='Interrogativa indirecta', enun=r'Analiza: «Nadie sabe cuándo abrirán la playa».',
             sol=r'''<p>S: «Nadie». PV: N «sabe» + CD: [cuándo abrirán la playa] (sustantiva de CD, «nadie lo sabe»). Dentro: «cuándo» adverbio interrogativo, CCT; N «abrirán»; CD «la playa»; sujeto omitido (ellos).</p>'''),
        dict(t='Coordinadas y sustantiva', enun=r'Clasifica: «No quiero que te vayas, pero entiendo tu decisión».',
             sol=r'''<p>Dos proposiciones coordinadas adversativas unidas por «pero». En la primera, «que te vayas» es sustantiva de CD de «quiero» («no lo quiero»). La segunda es una proposición simple: N «entiendo» + CD «tu decisión».</p>'''),
    ],
    test=[
        dict(q='En «Es importante que vengas», la subordinada es…', o=[
            ('Sujeto', True, '«Eso es importante».'),
            ('Atributo', False, 'El atributo es «importante».'),
            ('CD', False, '«Ser» no lleva CD.'),
            ('CC', False, 'No.')]),
        dict(q='«Me pregunto si lloverá»: «si» es…', o=[
            ('Conjunción interrogativa (sustantiva de CD)', True, 'Interrogativa indirecta total.'),
            ('Conjunción condicional', False, 'No expresa condición.'),
            ('Adverbio de afirmación', False, 'Lleva tilde y no es el caso.'),
            ('Pronombre relativo', False, 'No.')]),
        dict(q='«No es tonto, sino muy listo» es coordinada…', o=[
            ('Adversativa exclusiva', True, '«Sino» excluye lo anterior.'),
            ('Copulativa', False, 'No suma.'),
            ('Disyuntiva', False, 'No ofrece opciones.'),
            ('Explicativa', False, 'No aclara.')]),
        dict(q='Tengo miedo [de que se pierda]: la subordinada es…', o=[
            ('Complemento del nombre', True, 'Complementa a «miedo».'),
            ('CRég', False, 'No depende del verbo.'),
            ('CD', False, 'El CD es «miedo de que se pierda».'),
            ('CCCausa', False, 'No.')]),
    ],
    trucos=['Cuenta los verbos conjugados: ese es el número de proposiciones.', 'Sustituye por «eso» y mira qué preposición queda delante.', 'Analiza de fuera hacia dentro.'],
    errores=['Dar función al «que» conjunción.', 'Confundir sustantiva de CRég con CN.', 'Olvidar el sujeto omitido de la subordinada.'],
    videos=[('gAIRO1kusAw', 'Oración subordinada sustantiva (curso de análisis sintáctico)', 'LenGuay'),
            ('kkUAwRWTqrI', 'Subordinadas sustantivas: análisis sintáctico', 'Susi Profe')],
    mas=r'''<p>El estilo indirecto de las noticias («El alcalde aseguró que…») está lleno de sustantivas de CD: practica analizando titulares.</p>''',
)
