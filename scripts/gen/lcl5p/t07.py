from svgs import *
from ._fig import tabla, rejilla


def figs():
    f1 = rejilla(['Presente', 'Pret. perfecto simple', 'Futuro'], [('yo', ['canto', 'canté', 'cantaré']), ('tú', ['cantas', 'cantaste', 'cantarás']), ('él / ella', ['canta', 'cantó', 'cantará']),
                                                            ('nosotros', ['cantamos', 'cantamos', 'cantaremos']), ('vosotros', ['cantáis', 'cantasteis', 'cantaréis']), ('ellos', ['cantan', 'cantaron', 'cantarán'])],
                 w0=96, cw=150, rh=28, size=14.5, label='Verbo cantar, modo indicativo')
    rows = [('1.ª conjugación', '-ar: cantar, saltar', AC), ('2.ª conjugación', '-er: comer, correr', C2), ('3.ª conjugación', '-ir: vivir, escribir', C3),
            ('Infinitivo', 'cantar', C4), ('Gerundio', 'cantando', C5), ('Participio', 'cantado', C6)]
    f2 = tabla(rows, x2=150, size=14, label='Conjugaciones y formas no personales')
    return [('Conjugar un verbo', f1, 'La raíz (cant-) no cambia; la desinencia (-o, -aste, -arán) dice persona, número y tiempo.'),
            ('Tres familias de verbos', f2, 'El infinitivo es el nombre del verbo: así se busca en el diccionario.')]


T = dict(
    n=7, id='verbo', titulo='El verbo', bloque='Reflexión sobre la lengua', saberes=['D2'],
    objetivo='Reconocer la raíz y la desinencia de un verbo, identificar su persona, número, tiempo y modo, conjugar verbos regulares en los tiempos más usados y distinguir las formas no personales.',
    flash=[
        'Verbo = raíz + desinencia: cant-amos.',
        'Persona: 1.ª, 2.ª, 3.ª. Número: singular o plural.',
        'Tiempo: presente, pasado o futuro.',
        'Modos: indicativo (hechos), subjuntivo (deseos, dudas), imperativo (órdenes).',
        'Formas no personales: infinitivo, gerundio y participio.',
    ],
    cero=[
        'El verbo es el corazón de la oración: dice lo que pasa.',
        '«Mañana iré a la playa» habla del futuro.',
        '«¡Cierra la puerta!» es una orden: modo imperativo.',
    ],
    fondo=[
        ('Raíz y desinencia', r'''<p>En <b>salt-ábamos</b>, la <b>raíz</b> <i>salt-</i> lleva el significado y la <b>desinencia</b> <i>-ábamos</i> nos dice quién lo hace y cuándo.</p>
<p>Hay tres <b>conjugaciones</b> según cómo acaba el infinitivo: <b>-ar</b> (1.ª), <b>-er</b> (2.ª) e <b>-ir</b> (3.ª).</p>'''),
        ('Persona, número y tiempo', r'''<ul><li><b>Persona</b>: 1.ª (yo, nosotros), 2.ª (tú, vosotros), 3.ª (él, ella, ellos).</li><li><b>Número</b>: singular (uno) o plural (varios).</li><li><b>Tiempo</b>: presente (<i>como</i>), pasado (<i>comí, comía, he comido</i>) o futuro (<i>comeré</i>).</li></ul>
<p>Los tiempos <b>compuestos</b> se forman con el verbo <b>haber</b> + participio: <i>he cantado, había comido</i>.</p>'''),
        ('Los modos', r'''<ul><li><b>Indicativo</b>: hechos reales. <i>Juego al fútbol.</i></li><li><b>Subjuntivo</b>: deseos, dudas, posibilidades. <i>Ojalá juegue mañana.</i></li><li><b>Imperativo</b>: órdenes y peticiones. <i>¡Juega limpio!</i></li></ul>'''),
        ('Formas no personales y verbos irregulares', r'''<p>El <b>infinitivo</b> (-ar, -er, -ir), el <b>gerundio</b> (-ando, -iendo) y el <b>participio</b> (-ado, -ido) no indican persona.</p>
<p>Algunos verbos son <b>irregulares</b>: cambian la raíz o la desinencia. <i>Ir → voy, fui; tener → tengo, tuve; hacer → hice</i>.</p>
<div class="box trap"><b>Cuidado</b> Se dice <b>hiciste</b>, no «hicistes»; <b>andó</b> no existe: es <b>anduvo</b>.</div>'''),
    ],
    reel='l5p-t7-verbo', sim=('verbo', 'Conjugador', 'Escribe un verbo regular en infinitivo y elige el tiempo. Verás todas las personas con la raíz y la desinencia de colores.'),
    ejemplos=[
        dict(t='Analizar', enun='Analiza «comeremos».',
             sol='<p>Raíz com-, desinencia -eremos.</p><p class="sol-ok">Verbo comer, 2.ª conjugación, 1.ª persona del plural, futuro, modo indicativo.</p>'),
        dict(t='Conjugar', enun='Conjuga «vivir» en pretérito perfecto simple, 3.ª persona del plural.',
             sol='<p>Raíz viv- + -ieron.</p><p class="sol-ok">Vivieron.</p>'),
        dict(t='Modo', enun='¿Qué modo es «Ojalá llueva»?',
             sol='<p>Expresa un deseo.</p><p class="sol-ok">Subjuntivo.</p>'),
    ],
    test=[
        dict(q='«Bailábamos» está en…', o=[
            ('1.ª persona del plural, pasado', True, 'Nosotros, pretérito imperfecto.'),
            ('3.ª persona del singular, presente', False, 'No.'),
            ('2.ª persona del plural, futuro', False, 'No.'),
            ('1.ª persona del singular, presente', False, 'No.')]),
        dict(q='«Escribir» pertenece a la…', o=[
            ('3.ª conjugación', True, 'Acaba en -ir.'),
            ('1.ª conjugación', False, 'Esa es -ar.'),
            ('2.ª conjugación', False, 'Esa es -er.'),
            ('ninguna', False, 'Todos los verbos tienen conjugación.')]),
        dict(q='«Corriendo» es un…', o=[
            ('gerundio', True, 'Acaba en -iendo.'),
            ('participio', False, 'Sería «corrido».'),
            ('infinitivo', False, 'Sería «correr».'),
            ('imperativo', False, 'Sería «corre».')]),
        dict(q='¿Cuál es la forma correcta?', o=[
            ('dijiste', True, 'La 2.ª persona del pretérito no lleva -s final.'),
            ('dijistes', False, 'Es un error frecuente.'),
            ('decistes', False, 'No.'),
            ('dicistes', False, 'No.')]),
    ],
    trucos=['Pon «yo, tú, él…» delante para encontrar la persona.', 'Para saber la conjugación, busca el infinitivo.'],
    errores=['Añadir -s a la 2.ª persona del pretérito: «cantastes».', 'Confundir el participio con un adjetivo.', 'Conjugar como regulares verbos irregulares: «andé».'],
    videos=[('7tt3EIQ3KRQ', 'Los verbos para niños', 'Smile and Learn - Español')],
    mas=r'''<p>Escribe un pequeño texto sobre lo que harás en verano usando solo verbos en futuro. En ESO verás todos los tiempos verbales y las perífrasis.</p>''',
)
