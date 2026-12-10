from svgs import *
from ._fig import tabla


def figs():
    rows = [('Sujeto', 'concuerda con el verbo: [Los alumnos] leen', AC), ('CD', 'se sustituye por lo, la, los, las', C2), ('CI', 'se sustituye por le, les', C3),
            ('Atributo', 'con ser, estar, parecer; se sustituye por lo', C4), ('C. Pred.', 'concuerda con S o CD: Llegó cansada', C5),
            ('C. Rég.', 'preposición exigida: Confío en ti', C6), ('CC', 'tiempo, lugar, modo, causa…', MU), ('C. Agente', 'en pasiva: por + quien hace', FG)]
    f1 = tabla(rows, x2=105, size=12, label='Funciones sintácticas y pruebas')
    rows2 = [('Copulativa', 'ser, estar, parecer + atributo', AC), ('Predicativa', 'verbo pleno', C2), ('Transitiva', 'con CD', C3),
             ('Intransitiva', 'sin CD', C4), ('Reflexiva', 'el sujeto recibe la acción: me peino', C5), ('Impersonal', 'sin sujeto: llueve, hay', C6),
             ('Pasiva', 'ser + participio; o se + verbo', MU)]
    f2 = tabla(rows2, x2=110, size=12, label='Clases de oraciones')
    return [('Funciones', f1, 'Cada función tiene una prueba para reconocerla.'),
            ('Clasificación', f2, 'Se clasifican por el verbo y por la estructura del predicado.')]


T = dict(
    n=6, id='oracion-simple', titulo='La oración simple', bloque='Reflexión sobre la lengua', saberes=['D2', 'D1'],
    objetivo='Reconocer las categorías y los sintagmas, identificar el sujeto y las funciones del predicado con sus pruebas, y clasificar la oración simple.',
    flash=[
        'Primero el verbo; luego el sujeto (concordancia en número y persona).',
        'CD → lo/la/los/las; CI → le/les; Atributo → lo (con ser, estar, parecer).',
        'C. Predicativo: concuerda con el sujeto o el CD y depende también del verbo.',
        'C. de Régimen: preposición exigida por el verbo (hablar de, confiar en).',
        'Impersonales: llover, haber, hacer (tiempo) y se impersonal.',
    ],
    cero=[
        'Una oración tiene un verbo conjugado que organiza todo lo demás.',
        'El sujeto es quien concuerda con el verbo; el predicado, el resto.',
        'Cada palabra o grupo cumple una función, como los jugadores de un equipo.',
    ],
    fondo=[
        ('Sintagmas', r'''<p>Un <b>sintagma</b> es un grupo de palabras con un núcleo: nominal (SN, núcleo sustantivo o pronombre), verbal (SV), adjetival (SAdj), adverbial (SAdv) y preposicional (SPrep: preposición + término). Analizar es decir qué sintagma es y qué función cumple.</p>'''),
        ('Sujeto y predicado', r'''<p>Para encontrar el sujeto, cambia el número del verbo: el grupo que cambia con él es el sujeto. En «Me gustan las playas de La Manga», el sujeto es «las playas de La Manga» (gustan / gusta). Puede ser <b>elíptico</b> («Llegamos tarde»: nosotros). En el predicado están los complementos: <b>CD</b>, <b>CI</b>, <b>Atributo</b>, <b>C. Predicativo</b>, <b>C. Régimen</b>, <b>CC</b> y, en pasiva, <b>C. Agente</b>.</p>'''),
        ('Clasificación', r'''<p>Según el verbo: <b>copulativas</b> (ser, estar, parecer con atributo) y <b>predicativas</b>. Las predicativas pueden ser transitivas (con CD), intransitivas, reflexivas, recíprocas, pronominales, impersonales o pasivas. Según la actitud del hablante: enunciativas, interrogativas, exclamativas, imperativas, desiderativas y dubitativas.</p>
<div class="box trap"><b>Cuidado</b> En «Estoy en casa», «estar» no es copulativo: «en casa» es CC de lugar (no se sustituye por «lo»).</div>'''),
    ],
    reel='l4-t6-oracion', sim=('funciones', 'Analiza paso a paso', 'Elige una oración y avanza: verbo, sujeto, complementos y clasificación, con la prueba que justifica cada función.'),
    ejemplos=[
        dict(t='Análisis', enun='Analiza: «Mi hermana regaló un libro a sus amigas».',
             sol='<p>S: «Mi hermana». V: regaló. CD: «un libro» (lo regaló). CI: «a sus amigas» (les regaló).</p><p class="sol-ok">Predicativa, transitiva, activa, enunciativa.</p>'),
        dict(t='Atributo o predicativo', enun='Compara «La sopa está fría» y «Sirvieron la sopa fría».',
             sol='<p>En la primera, «fría» es atributo (está → «lo está»). En la segunda, es C. Predicativo del CD (concuerda con «la sopa» y con verbo pleno).</p><p class="sol-ok">Atributo / C. Predicativo.</p>'),
        dict(t='Impersonal', enun='¿Tiene sujeto «Hay muchas aves en las Salinas de San Pedro»?',
             sol='<p>«Haber» con sentido de existencia es impersonal: «muchas aves» es CD (las hay).</p><p class="sol-ok">No tiene sujeto. Impersonal.</p>'),
    ],
    test=[
        dict(q='En «A Lucía le encantan los videojuegos», el sujeto es…', o=[
            ('los videojuegos', True, 'encantan / encanta.'),
            ('A Lucía', False, 'Es CI.'),
            ('le', False, 'Es CI duplicado.'),
            ('elíptico', False, 'Hay sujeto expreso.')]),
        dict(q='«Confío en mis compañeros»: «en mis compañeros» es…', o=[
            ('C. de Régimen', True, 'El verbo exige «en».'),
            ('CC de lugar', False, 'No indica lugar.'),
            ('CD', False, 'No admite «lo».'),
            ('CI', False, 'No admite «le».')]),
        dict(q='«Las notas fueron publicadas por el tutor» es…', o=[
            ('pasiva', True, 'ser + participio y C. Agente.'),
            ('copulativa', False, 'Parece, pero «publicadas por el tutor» es pasiva.'),
            ('reflexiva', False, 'No.'),
            ('impersonal', False, 'Tiene sujeto: las notas.')]),
        dict(q='En «Llegaron agotados», «agotados» es…', o=[
            ('C. Predicativo', True, 'Concuerda con el sujeto y el verbo es pleno.'),
            ('Atributo', False, '«Llegar» no es copulativo.'),
            ('CD', False, 'No.'),
            ('CC de modo', False, 'Concuerda en género y número: es predicativo.')]),
    ],
    trucos=['Empieza siempre por el verbo y la concordancia.', 'Usa las pruebas de sustitución con pronombres.', 'Si el complemento concuerda en género y número con el sujeto o el CD, piensa en predicativo.'],
    errores=['Tomar como sujeto el primer sustantivo.', 'Confundir CI y CD de persona (a + persona).', 'Considerar sujeto el SN de «hay».'],
    videos=[('05kVG3IV4bI', 'Oración simple: análisis sintáctico en 10 pasos', 'academia JAF')],
    mas=r'''<p>Escribe un tuit de 280 caracteres sobre tu lugar favorito de la Región usando al menos un CD, un CI, un CC y un predicativo. Después, analízalo.</p>''',
)
