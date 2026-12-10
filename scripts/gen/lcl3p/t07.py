from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Pasado', ['ayer', 'jugué'], AC), ('Presente', ['hoy', 'juego'], C3), ('Futuro', ['mañana', 'jugaré'], C6)], label='Tiempos del verbo', bw=120, gap=30, h=78, size=14)
    rows = [('1.ª conjugación', '-ar: cantar, saltar', AC), ('2.ª conjugación', '-er: comer, correr', C3), ('3.ª conjugación', '-ir: vivir, escribir', C6)]
    f2 = tabla(rows, x2=150, size=15, label='Las tres conjugaciones')
    return [('Pasado, presente y futuro', f1, 'El verbo cambia según cuándo ocurre la acción.'),
            ('El infinitivo', f2, 'El infinitivo es el nombre del verbo, como aparece en el diccionario.')]


T = dict(
    n=7, id='verbo', titulo='El verbo', bloque='Reflexión sobre la lengua', saberes=['D2'],
    objetivo='Reconocer el verbo como palabra que expresa acciones, conocer el infinitivo y las tres conjugaciones, distinguir persona, número y tiempo (pasado, presente y futuro).',
    flash=[
        'El verbo dice lo que hace alguien o lo que pasa.',
        'Infinitivo: -ar, -er, -ir.',
        'Persona: yo, tú, él… Número: singular o plural.',
        'Tiempos: pasado, presente y futuro.',
        'Raíz (cant-) + desinencia (-amos).',
    ],
    cero=[
        '«Nadar», «comer» y «subir» son infinitivos.',
        '«Ayer fuimos a la Manga» está en pasado.',
        'En «cantamos», la raíz es cant- y la desinencia -amos.',
    ],
    fondo=[
        ('Qué es el verbo', r'''<p>El <b>verbo</b> expresa <b>acciones</b> (correr, pintar) o <b>estados</b> (estar, ser). Su forma básica es el <b>infinitivo</b>, que termina en <b>-ar</b> (1.ª conjugación), <b>-er</b> (2.ª) o <b>-ir</b> (3.ª).</p>'''),
        ('Persona y número', r'''<p>Cada forma verbal tiene una <b>raíz</b> (que lleva el significado) y una <b>desinencia</b> (que cambia). La desinencia indica la <b>persona</b> (1.ª yo/nosotros, 2.ª tú/vosotros, 3.ª él/ellos) y el <b>número</b> (singular o plural).</p>'''),
        ('El tiempo', r'''<p>El verbo nos dice <b>cuándo</b> pasa algo: en <b>pasado</b> (ayer salté), <b>presente</b> (hoy salto) o <b>futuro</b> (mañana saltaré). Palabras como «ayer», «hoy» y «mañana» ayudan a elegir el tiempo.</p>
<div class="box tip"><b>Truco</b> Para encontrar el verbo, cambia la frase a «ayer» o «mañana»: la palabra que cambia es el verbo.</div>'''),
    ],
    reel='l3p-t7-verbo', sim=('verbo', 'Conjuga el verbo', 'Elige un verbo, una persona y un tiempo, y mira cómo cambia la desinencia.'),
    ejemplos=[
        dict(t='Conjugación', enun='¿De qué conjugación son «bailar», «beber» y «partir»?',
             sol='<p>Mira la terminación.</p><p class="sol-ok">bailar 1.ª, beber 2.ª, partir 3.ª</p>'),
        dict(t='Persona', enun='En «vosotros corréis», ¿qué persona y número es?',
             sol='<p>Vosotros = 2.ª plural.</p><p class="sol-ok">Segunda persona del plural.</p>'),
        dict(t='Tiempo', enun='Pasa a futuro: «Hoy visito el Museo Arqueológico».',
             sol='<p>Mañana…</p><p class="sol-ok">Mañana visitaré el Museo Arqueológico.</p>'),
    ],
    test=[
        dict(q='¿Cuál es un verbo en infinitivo?', o=[
            ('escribir', True, 'Termina en -ir.'),
            ('escritor', False, 'Es sustantivo.'),
            ('escrito', False, 'No es infinitivo.'),
            ('escribo', False, 'Está conjugado.')]),
        dict(q='«Comeremos» está en…', o=[
            ('futuro', True, 'Algo que pasará.'),
            ('pasado', False, 'No.'),
            ('presente', False, 'No.'),
            ('infinitivo', False, 'Está conjugado.')]),
        dict(q='En «saltáis», la persona es…', o=[
            ('2.ª del plural (vosotros)', True, 'Vosotros saltáis.'),
            ('1.ª del singular', False, 'Sería salto.'),
            ('3.ª del plural', False, 'Sería saltan.'),
            ('2.ª del singular', False, 'Sería saltas.')]),
        dict(q='«Temer» es de la conjugación…', o=[
            ('segunda', True, 'Termina en -er.'),
            ('primera', False, 'Esa es -ar.'),
            ('tercera', False, 'Esa es -ir.'),
            ('cuarta', False, 'No existe.')]),
    ],
    trucos=['-ar 1.ª, -er 2.ª, -ir 3.ª.', 'Ayer / hoy / mañana: la palabra que cambia es el verbo.'],
    errores=['Decir «andé» en vez de «anduve».', 'Mezclar tiempos en un mismo relato sin motivo.', 'Confundir el verbo con el sustantivo («la carrera» / «corre»).'],
    videos=[('7tt3EIQ3KRQ', 'Los verbos para niños', 'Smile and Learn - Español')],
    mas=r'''<p>Escribe un diario de tres días: uno en pasado, uno en presente y uno en futuro.</p>''',
)
