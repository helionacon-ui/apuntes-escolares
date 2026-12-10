from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('¿Quién?', ['Los niños'], AC), ('¿Qué hace?', ['juegan'], C3), ('¿Dónde?', ['en el patio'], C6)], label='Una frase ordenada', bw=120, gap=28, h=64, size=15)
    rows = [('.', 'contamos algo: Llueve.', AC), ('¿ ?', 'preguntamos: ¿Llueve?', C4), ('¡ !', 'nos sorprendemos: ¡Llueve!', C3)]
    f2 = tabla(rows, w=360, x2=60, size=17, label='Tipos de frases')
    return [('El orden de las palabras', f1, 'Si cambiamos el orden, a veces no se entiende.'),
            ('Signos que cambian la frase', f2, 'En castellano los signos de pregunta y exclamación se abren y se cierran.')]


T = dict(
    n=8, id='oracion', titulo='La frase', bloque='Reflexión sobre la lengua', saberes=['D3'],
    objetivo='Ordenar palabras para formar frases con sentido, reconocer quién hace la acción y qué hace, y escribir frases que cuentan, preguntan o exclaman con sus signos.',
    flash=[
        'Una frase tiene sentido completo.',
        '¿Quién? + ¿Qué hace?',
        'Las palabras van en orden.',
        '¿ ? para preguntar.',
        '¡ ! para exclamar.',
    ],
    cero=[
        '«Llueve.» ya es una frase.',
        '«¿Vienes a jugar?» es una pregunta.',
        '«¡Qué gol!» es una exclamación.',
    ],
    fondo=[
        ('Frases con sentido', '<p>Una <b>frase</b> es un grupo de palabras <b>ordenadas</b> que dice algo completo. «Perro el corre» no se entiende; «El perro corre», sí.</p>'),
        ('Quién y qué hace', '<p>En muchas frases hay una parte que dice <b>quién</b> (Mi hermano) y otra que dice <b>qué hace</b> (come una manzana). Las dos <b>concuerdan</b>: si son varios, la acción va en plural: «Mis hermanos comen».</p>'),
        ('Contar, preguntar, exclamar', '<p>Con <b>punto</b> contamos algo. Con <b>¿?</b> preguntamos. Con <b>¡!</b> mostramos sorpresa o alegría. ¡Ojo! En castellano se ponen al <b>principio</b> y al <b>final</b>.</p>\n<div class="box tip"><b>Juego</b> Di la misma frase de tres formas: «Hace sol.» «¿Hace sol?» «¡Hace sol!»</div>'),
    ],
    reel='l2p-t8-frase', sim=('ordena', 'Ordena la frase', 'Pulsa las palabras en el orden correcto para formar la frase.'),
    ejemplos=[
        dict(t='Ordenar', enun='Ordena: «come / La vaca / hierba».',
             sol='<p>¿Quién? La vaca. ¿Qué hace? Come hierba.</p><p class="sol-ok">La vaca come hierba.</p>'),
        dict(t='Pregunta', enun='Escribe como pregunta: «Te gusta el helado».',
             sol='<p>Signos ¿ y ?</p><p class="sol-ok">¿Te gusta el helado?</p>'),
        dict(t='Concordar', enun='Corrige: «Los pájaros canta».',
             sol='<p>Varios pájaros: plural.</p><p class="sol-ok">Los pájaros cantan.</p>'),
    ],
    test=[
        dict(q='¿Cuál es una frase con sentido?', o=[
            ('El sol brilla.', True, 'Ordenada y completa.'),
            ('Brilla sol el.', False, 'Desordenada.'),
            ('El sol.', False, 'Falta qué hace.'),
            ('sol brilla el', False, 'Desordenada.')]),
        dict(q='Para preguntar usamos…', o=[
            ('¿ ?', True, 'Al principio y al final.'),
            ('¡ !', False, 'Es para exclamar.'),
            ('. .', False, 'No.'),
            (', ,', False, 'No.')]),
        dict(q='En «Mi tía canta», ¿quién?', o=[
            ('Mi tía', True, 'Es quien canta.'),
            ('canta', False, 'Es qué hace.'),
            ('Mi', False, 'Solo es una parte.'),
            ('nadie', False, 'No.')]),
        dict(q='«Los niños ___ al fútbol.»', o=[
            ('juegan', True, 'Plural, como los niños.'),
            ('juega', False, 'Singular.'),
            ('jugar', False, 'No.'),
            ('jugó', False, 'No concuerda.')]),
    ],
    trucos=['Quién + qué hace.', '¿Pregunta? ¡Exclamación! Signos al principio y al final.'],
    errores=['Olvidar el signo de apertura ¿ o ¡.', 'Poner la acción en singular con varios: «los perros ladra».', 'Escribir frases sin punto.'],
    videos=[('AFNypXZFLX4', 'La oración: el sujeto y el predicado', 'SmartFun')],
    mas='<p>Recorta palabras de revistas viejas y forma frases divertidas pegándolas en orden.</p>',
)
