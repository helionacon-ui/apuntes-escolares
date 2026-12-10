from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Planteamiento', ['personajes', 'y lugar'], AC), ('Nudo', ['el problema', 'o la aventura'], C3), ('Desenlace', ['cómo', 'termina'], C6)], label='Partes de un cuento', bw=130, gap=26, h=78, size=14)
    rows = [('Cuento', 'historia inventada y breve', AC), ('Fábula', 'animales y una moraleja', C3), ('Leyenda', 'mezcla historia y fantasía', C4), ('Cómic', 'viñetas y bocadillos', C6)]
    f2 = tabla(rows, x2=110, size=15, label='Textos narrativos')
    return [('Cómo se cuenta una historia', f1, '«Érase una vez…» suele abrir el planteamiento.'),
            ('Tipos de relatos', f2, 'La moraleja es la enseñanza de la fábula.')]


T = dict(
    n=11, id='relatos', titulo='Cuentos, fábulas y leyendas', bloque='Educación literaria', saberes=['C2'],
    objetivo='Reconocer el narrador, los personajes, el lugar y el tiempo de un relato, distinguir sus partes (planteamiento, nudo y desenlace) y diferenciar cuento, fábula, leyenda y cómic.',
    flash=[
        'Partes: planteamiento, nudo y desenlace.',
        'Personajes: protagonista y secundarios.',
        'Narrador: quien cuenta la historia.',
        'Fábula: animales y moraleja.',
        'Leyenda: historia antigua con algo de verdad y mucho de fantasía.',
    ],
    cero=[
        'En «La liebre y la tortuga» la moraleja es que la constancia gana.',
        'En Cartagena se cuentan leyendas sobre los fundadores de la ciudad.',
        'En un cómic, lo que dicen los personajes va en bocadillos.',
    ],
    fondo=[
        ('Elementos del relato', r'''<p>Todo relato tiene un <b>narrador</b> (quien cuenta), unos <b>personajes</b> (el <b>protagonista</b> y los secundarios), un <b>lugar</b> y un <b>tiempo</b>. Su estructura es <b>planteamiento</b> (presenta), <b>nudo</b> (surge un problema) y <b>desenlace</b> (se resuelve).</p>'''),
        ('Fábulas y leyendas', r'''<p>Las <b>fábulas</b> son relatos breves protagonizados por animales que actúan como personas y terminan con una <b>moraleja</b>. Las <b>leyendas</b> son historias tradicionales que mezclan hechos o lugares reales con fantasía, y se transmiten de generación en generación.</p>'''),
        ('El cómic', r'''<p>El <b>cómic</b> cuenta una historia con <b>viñetas</b> (dibujos ordenados). El texto va en <b>bocadillos</b> (lo que dicen), <b>cartelas</b> (lo que cuenta el narrador) y <b>onomatopeyas</b> (¡crash!, ¡boom!).</p>
<div class="box tip"><b>Idea</b> Pregunta a tus abuelos qué leyendas o cuentos les contaban de pequeños.</div>'''),
    ],
    reel='l3p-t11-relatos', sim=('cuento', 'Las partes del cuento', 'Lee el cuento y decide qué fragmento es el planteamiento, el nudo y el desenlace.'),
    ejemplos=[
        dict(t='Partes', enun='«Un niño pierde su cometa en la playa (1). Busca por todas partes y no la encuentra (2). Un pescador se la devuelve (3).» Nombra las partes.',
             sol='<p>Presenta, problema, solución.</p><p class="sol-ok">1 planteamiento, 2 nudo, 3 desenlace.</p>'),
        dict(t='Moraleja', enun='Una hormiga guarda comida en verano y una cigarra solo canta. En invierno, la cigarra pasa hambre. ¿Moraleja?',
             sol='<p>¿Qué enseña?</p><p class="sol-ok">Hay que trabajar y prepararse para el futuro.</p>'),
        dict(t='Personajes', enun='En «Caperucita Roja», ¿quién es la protagonista?',
             sol='<p>A quien le pasa la historia.</p><p class="sol-ok">Caperucita.</p>'),
    ],
    test=[
        dict(q='El problema del cuento aparece en…', o=[
            ('el nudo', True, 'Es la parte central.'),
            ('el planteamiento', False, 'Presenta.'),
            ('el desenlace', False, 'Resuelve.'),
            ('el título', False, 'No.')]),
        dict(q='La fábula termina con…', o=[
            ('una moraleja', True, 'Una enseñanza.'),
            ('un poema', False, 'No.'),
            ('una receta', False, 'No.'),
            ('un dibujo', False, 'No.')]),
        dict(q='En un cómic, lo que dice un personaje va en…', o=[
            ('un bocadillo', True, 'Globo de texto.'),
            ('una cartela', False, 'Es del narrador.'),
            ('el título', False, 'No.'),
            ('la portada', False, 'No.')]),
        dict(q='Una leyenda es…', o=[
            ('una historia tradicional que mezcla realidad y fantasía', True, 'Pasa de padres a hijos.'),
            ('una noticia', False, 'No.'),
            ('un poema corto', False, 'No.'),
            ('una carta', False, 'No.')]),
    ],
    trucos=['Planteamiento-nudo-desenlace = principio, problema, final.', 'Fábula = animales + moraleja.'],
    errores=['Confundir narrador y protagonista.', 'Escribir un cuento sin problema (sin nudo).', 'Creer que las leyendas son ciertas del todo.'],
    videos=[('IsYlbCZai5U', 'Diferencias entre mitos, leyendas, cuentos y fábulas', 'Eslabón Digital Docente')],
    mas=r'''<p>Inventa una fábula con animales del Mar Menor y escribe su moraleja.</p>''',
)
