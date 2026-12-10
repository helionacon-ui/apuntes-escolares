from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Principio', ['quién y dónde'], AC), ('Problema', ['qué pasa'], C4), ('Final', ['cómo se arregla'], C6)], label='Partes del cuento', bw=120, gap=28, h=64, size=15)
    rows = [('Había una vez…', 'para empezar', AC), ('Un día…', 'llega el problema', C4), ('Y colorín colorado…', 'para acabar', C6)]
    f2 = tabla(rows, w=380, x2=170, size=15, label='Palabras de cuento')
    return [('Tres partes', f1, 'En el principio conocemos a los personajes.'),
            ('Fórmulas para contar', f2, 'Puedes inventar tus propias fórmulas.')]


T = dict(
    n=11, id='cuento', titulo='Los cuentos', bloque='Educación literaria', saberes=['C2', 'C1'],
    objetivo='Escuchar y leer cuentos, reconocer el principio, el problema y el final, los personajes y el lugar, y contar o inventar cuentos sencillos.',
    flash=[
        'Principio: quién y dónde.',
        'Problema: qué pasa.',
        'Final: cómo se arregla.',
        'Personajes: quién sale.',
        '«Había una vez…»',
    ],
    cero=[
        'Los cuentos de antes de dormir.',
        'Muchos cuentos tienen animales que hablan.',
        'Tú también puedes inventar cuentos.',
    ],
    fondo=[
        ('¿Qué es un cuento?', '<p>Un <b>cuento</b> es una historia corta e inventada. Tiene <b>personajes</b> (quién sale), un <b>lugar</b> (dónde pasa) y un <b>tiempo</b> (cuándo pasa).</p>'),
        ('Las tres partes', '<p>En el <b>principio</b> conocemos a los personajes. En el <b>problema</b> (o nudo) pasa algo que hay que resolver. En el <b>final</b> se arregla el problema. Muchos empiezan con «<b>Había una vez…</b>».</p>'),
        ('Inventar cuentos', '<p>Para inventar un cuento, elige un <b>personaje</b> (una tortuga), un <b>lugar</b> (el Mar Menor) y un <b>problema</b> (se pierde). ¡Después piensa cómo lo arregla!</p>\n<div class="box tip"><b>Juego</b> Contad un cuento en familia: cada uno añade una frase.</div>'),
    ],
    reel='l2p-t11-cuento', sim=('cuento', 'La tortuga del Mar Menor', 'Lee el cuento y di de qué parte es cada trozo.'),
    ejemplos=[
        dict(t='Partes', enun='«Había una vez un conejo que vivía en el bosque.» ¿Qué parte es?',
             sol='<p>Presenta al personaje.</p><p class="sol-ok">El principio.</p>'),
        dict(t='Problema', enun='«Un día, el conejo perdió su zanahoria.» ¿Qué parte es?',
             sol='<p>Pasa algo.</p><p class="sol-ok">El problema.</p>'),
        dict(t='Final', enun='Inventa un final para el conejo.',
             sol='<p>Resuelve el problema.</p><p class="sol-ok">Por ejemplo: «Su amiga la ardilla le ayudó a encontrarla».</p>'),
    ],
    test=[
        dict(q='Las partes del cuento son…', o=[
            ('principio, problema y final', True, 'En ese orden.'),
            ('título y dibujo', False, 'No.'),
            ('pregunta y respuesta', False, 'No.'),
            ('rima y verso', False, 'Es de la poesía.')]),
        dict(q='Quien sale en el cuento es…', o=[
            ('un personaje', True, 'Puede ser una persona o un animal.'),
            ('el lugar', False, 'No.'),
            ('el final', False, 'No.'),
            ('el título', False, 'No.')]),
        dict(q='«Había una vez…» suele ir…', o=[
            ('al principio', True, 'Para empezar.'),
            ('al final', False, 'No.'),
            ('en medio', False, 'No.'),
            ('nunca', False, 'No.')]),
        dict(q='En el final…', o=[
            ('se arregla el problema', True, 'Termina la historia.'),
            ('aparecen los personajes', False, 'Eso es el principio.'),
            ('empieza el problema', False, 'No.'),
            ('no pasa nada', False, 'No.')]),
    ],
    trucos=['Principio, problema, final.', 'Quién, dónde y qué pasa.'],
    errores=['Contar el final antes del principio.', 'Olvidar decir dónde pasa.', 'Inventar un problema y no resolverlo.'],
    videos=[('_53UbNowuP4', 'Partes del cuento: inicio, nudo y desenlace', 'Andrea De Anda')],
    mas='<p>Dibuja un cuento en tres viñetas: principio, problema y final.</p>',
)
