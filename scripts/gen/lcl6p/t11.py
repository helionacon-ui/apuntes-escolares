from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Planteamiento', ['personajes,', 'lugar, tiempo'], AC), ('Nudo', ['aparece', 'un problema'], C4), ('Desenlace', ['se resuelve', 'el problema'], C6)],
               label='Estructura de un relato', bw=124, gap=36, h=80, size=14)
    rows = [('Cuento', 'breve, pocos personajes', AC), ('Fábula', 'animales y una moraleja', C2), ('Leyenda', 'mezcla historia y fantasía', C3), ('Novela', 'larga, con capítulos', C4),
            ('Teatro', 'diálogo y acotaciones para representar', C5)]
    f2 = tabla(rows, x2=90, size=14.5, label='Géneros para contar historias')
    return [('Toda historia tiene tres partes', f1, 'En el nudo está la emoción: sin problema no hay historia.'),
            ('Formas de contar', f2, 'En el teatro no hay narrador: la historia avanza con lo que dicen y hacen los personajes.')]


T = dict(
    n=11, id='narrativa-teatro', titulo='Cuentos, leyendas y teatro', bloque='Educación literaria', saberes=['C2', 'C1'],
    objetivo='Reconocer los elementos de un relato (narrador, personajes, lugar y tiempo), distinguir cuento, fábula, leyenda y novela, y leer y representar textos teatrales.',
    flash=[
        'Narrador: quien cuenta. En 1.ª persona (protagonista) o en 3.ª persona (de fuera).',
        'Personajes principales y secundarios.',
        'Fábula: animales que enseñan una moraleja.',
        'Leyenda: relato tradicional ligado a un lugar.',
        'Teatro: diálogo, acotaciones, actos y escenas.',
    ],
    cero=[
        'Los cuentos populares se contaban de boca en boca antes de escribirse.',
        'Muchos pueblos de la Región tienen leyendas sobre castillos o cuevas.',
        'Una obra de teatro está escrita para representarla.',
    ],
    fondo=[
        ('Los elementos del relato', r'''<ul><li><b>Narrador</b>: la voz que cuenta. Si es un personaje, habla en <b>primera persona</b> («Yo vi…»). Si está fuera, en <b>tercera</b> («Ella vio…»).</li><li><b>Personajes</b>: el <b>protagonista</b>, los secundarios y, a veces, un antagonista que se opone.</li><li><b>Lugar</b> y <b>tiempo</b>: dónde y cuándo pasa.</li></ul>'''),
        ('Cuento, fábula, leyenda y novela', r'''<p>El <b>cuento</b> es una historia breve. La <b>fábula</b> tiene animales que hablan y termina con una <b>moraleja</b> (una enseñanza), como las de Esopo o las de Samaniego. La <b>leyenda</b> mezcla hechos reales y fantásticos y explica el origen de un lugar o una costumbre. La <b>novela</b> es más larga y se divide en capítulos.</p>
<p>En Cartagena se cuentan historias sobre el origen púnico y romano de la ciudad; en Lorca, leyendas sobre su castillo.</p>'''),
        ('El teatro', r'''<p>Un texto teatral se escribe para ser <b>representado</b>. Tiene:</p>
<ul><li><b>Diálogo</b>: lo que dicen los personajes, con su nombre delante.</li><li><b>Acotaciones</b>: entre paréntesis, explican el decorado, los gestos o cómo se dice algo.</li><li><b>Actos</b> y <b>escenas</b>: las partes de la obra.</li></ul>
<p>En la representación participan actores, director, escenógrafos, técnicos de luz y sonido… ¡y el público!</p>'''),
        ('Leer y opinar', r'''<p>Después de leer un libro, piensa: ¿qué personaje te gustó más y por qué?, ¿cambiarías el final?, ¿a quién se lo recomendarías?</p>
<div class="box key"><b>Idea clave</b> No hay una sola lectura correcta: cada lector aporta su experiencia, siempre que la explique con el texto.</div>'''),
    ],
    reel='l6p-t11-relatos', sim=('escena', 'Partes del texto teatral', 'Lee cada fragmento y di si es diálogo, acotación, aparte o monólogo.'),
    ejemplos=[
        dict(t='Narrador', enun='¿En qué persona está el narrador? «Aquella noche no pude dormir: oía pasos en el desván».',
             sol='<p>Usa «pude», «oía»: yo.</p><p class="sol-ok">Primera persona: narrador protagonista.</p>'),
        dict(t='Fábula', enun='Inventa una moraleja para una fábula en la que una hormiga ahorra comida y una cigarra no.',
             sol='<p>La enseñanza de la historia.</p><p class="sol-ok">«Quien trabaja a tiempo no pasa necesidad».</p>'),
        dict(t='Teatro', enun='Escribe una acotación para que un personaje entre corriendo y asustado.',
             sol='<p>Entre paréntesis y en presente.</p><p class="sol-ok">(Entra corriendo, mirando hacia atrás con cara de miedo).</p>'),
    ],
    test=[
        dict(q='La moraleja aparece en…', o=[
            ('la fábula', True, 'Es la enseñanza final.'),
            ('la noticia', False, 'No es literaria.'),
            ('la receta', False, 'No.'),
            ('el poema siempre', False, 'No siempre.')]),
        dict(q='En teatro, las acotaciones sirven para…', o=[
            ('explicar decorado, gestos y movimientos', True, 'Van entre paréntesis.'),
            ('contar la historia como un narrador', False, 'En teatro no hay narrador.'),
            ('poner el título', False, 'No.'),
            ('decir la moraleja', False, 'No.')]),
        dict(q='Una leyenda es…', o=[
            ('un relato tradicional que mezcla realidad y fantasía', True, 'Suele estar ligada a un lugar.'),
            ('una noticia de hoy', False, 'No.'),
            ('un poema con rima', False, 'No.'),
            ('un texto instructivo', False, 'No.')]),
        dict(q='El protagonista es…', o=[
            ('el personaje principal', True, 'La historia gira a su alrededor.'),
            ('el autor', False, 'El autor escribe; no está en la historia.'),
            ('el narrador siempre', False, 'A veces sí, pero no siempre.'),
            ('el lector', False, 'No.')]),
    ],
    trucos=['Busca el nudo preguntándote: ¿qué problema tiene el protagonista?', 'Lee el teatro en voz alta, repartiendo los papeles.'],
    errores=['Confundir el autor con el narrador.', 'Olvidar los paréntesis en las acotaciones.', 'Resumir un cuento sin contar el desenlace.'],
    videos=[('IsYlbCZai5U', 'Diferencias entre mitos, leyendas, cuentos y fábulas', 'Eslabón Digital Docente')],
    mas=r'''<p>Escribe con tu grupo una escena corta y representadla en clase. En ESO estudiarás los géneros literarios y la estructura de la novela.</p>''',
)
