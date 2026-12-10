from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Sujeto', ['Las gaviotas', '¿quién?'], AC), ('Predicado', ['vuelan sobre', 'el puerto'], C6)], label='La oración', bw=180, gap=40, h=78, size=15)
    rows = [('Enunciativa', 'Hoy llueve.', AC), ('Interrogativa', '¿Llueve hoy?', C2), ('Exclamativa', '¡Cómo llueve!', C3), ('Imperativa', 'Coge el paraguas.', C4)]
    f2 = tabla(rows, x2=140, size=15, label='Clases de oraciones')
    return [('Sujeto y predicado', f1, 'El núcleo del predicado es el verbo.'),
            ('Lo que queremos decir', f2, 'Los signos ¿? y ¡! se abren y se cierran.')]


T = dict(
    n=8, id='oracion', titulo='La oración', bloque='Reflexión sobre la lengua', saberes=['D3'],
    objetivo='Reconocer la oración como unidad con sentido completo, distinguir sujeto y predicado, identificar su concordancia y clasificar oraciones según la intención del hablante.',
    flash=[
        'Oración: palabras con sentido completo y un verbo.',
        'Sujeto: de quién se habla.',
        'Predicado: lo que se dice del sujeto (lleva el verbo).',
        'Sujeto y verbo concuerdan en número y persona.',
        'Enunciativas, interrogativas, exclamativas e imperativas.',
    ],
    cero=[
        '«El barco llega al puerto» es una oración.',
        '«El barco» (sin verbo) no lo es.',
        'Preguntando «¿quién llega?» encuentras el sujeto.',
    ],
    fondo=[
        ('Sujeto y predicado', r'''<p>Una <b>oración</b> es un grupo de palabras con sentido completo que tiene un <b>verbo</b>. Se divide en <b>sujeto</b> (de quién se dice algo) y <b>predicado</b> (lo que se dice del sujeto). Para hallar el sujeto, pregunta al verbo «¿quién?».</p>'''),
        ('La concordancia', r'''<p>El sujeto y el verbo <b>concuerdan</b>: si el sujeto es plural, el verbo también. «Los niños <b>juegan</b>», no «los niños juega». A veces el sujeto no aparece porque se sobreentiende: «Vamos al parque» (nosotros).</p>'''),
        ('Clases de oraciones', r'''<p>Según lo que queremos expresar, hay oraciones <b>enunciativas</b> (informan), <b>interrogativas</b> (preguntan, con ¿?), <b>exclamativas</b> (expresan emoción, con ¡!) e <b>imperativas</b> (ordenan o piden).</p>
<div class="box tip"><b>Truco</b> Cambia el sujeto a plural: el verbo cambiará contigo.</div>'''),
    ],
    reel='l3p-t8-oracion', sim=('sujeto', 'Sujeto y predicado', 'Toca dónde termina el sujeto y empieza el predicado.'),
    ejemplos=[
        dict(t='Sujeto', enun='Busca el sujeto: «Mi abuelo cultiva tomates en la huerta».',
             sol='<p>¿Quién cultiva?</p><p class="sol-ok">Mi abuelo</p>'),
        dict(t='Concordancia', enun='Corrige: «Los pájaros canta en el árbol».',
             sol='<p>Plural con plural.</p><p class="sol-ok">Los pájaros cantan en el árbol.</p>'),
        dict(t='Clases', enun='Escribe una oración exclamativa sobre la playa.',
             sol='<p>Emoción y signos ¡!</p><p class="sol-ok">¡Qué agua tan clara!</p>'),
    ],
    test=[
        dict(q='En «Lucía pinta un mural», el sujeto es…', o=[
            ('Lucía', True, '¿Quién pinta?'),
            ('pinta', False, 'Es el verbo.'),
            ('un mural', False, 'Es parte del predicado.'),
            ('pinta un mural', False, 'Es el predicado.')]),
        dict(q='¿Cuál es una oración?', o=[
            ('El sol brilla.', True, 'Tiene verbo y sentido.'),
            ('El sol amarillo', False, 'No tiene verbo.'),
            ('Muy brillante', False, 'No.'),
            ('Sol y luna', False, 'No.')]),
        dict(q='«Cierra la puerta» es una oración…', o=[
            ('imperativa', True, 'Da una orden.'),
            ('interrogativa', False, 'No pregunta.'),
            ('exclamativa', False, 'No.'),
            ('enunciativa', False, 'No informa.')]),
        dict(q='En «Comemos paella», el sujeto es…', o=[
            ('nosotros (se sobreentiende)', True, 'Sujeto omitido.'),
            ('paella', False, 'No.'),
            ('comemos', False, 'Es el verbo.'),
            ('no tiene', False, 'Está implícito.')]),
    ],
    trucos=['¿Quién + verbo? → sujeto.', 'El predicado empieza casi siempre en el verbo.'],
    errores=['No hacer concordar sujeto y verbo.', 'Olvidar el signo de apertura ¿ o ¡.', 'Pensar que el sujeto siempre va al principio.'],
    videos=[('AFNypXZFLX4', 'La oración: el sujeto y el predicado', 'SmartFun')],
    mas=r'''<p>Recorta titulares de periódico y busca en ellos el sujeto y el verbo.</p>''',
)
