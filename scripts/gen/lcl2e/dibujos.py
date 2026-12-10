from dib import *
from lcl4e.dibujos import D as D4
from lcl3e.dibujos import D as D3


def _t4():
    s = caja(20, 20, 150, 110, 'Narrar', ['inicio', 'nudo', 'desenlace'], AC, 13)
    s += caja(185, 20, 150, 110, 'Describir', ['cómo es', 'adjetivos', 'de lo general', 'a lo concreto'], C4, 12)
    s += caja(350, 20, 150, 110, 'Dialogar', ['raya (—)', 'turnos de', 'palabra'], C6, 13)
    s += T(260, 166, '—¿Vamos a la playa de Calblanque? —preguntó Leo.', FG, 13, 'middle', True)
    return lienzo(520, 185, s, 'Formas del discurso')


def _t5():
    s = caja(20, 20, 150, 110, 'Instrucciones', ['receta', 'pasos', 'ordenados'], C6, 12)
    s += caja(185, 20, 150, 110, 'Normas', ['del instituto', 'avisos'], C4, 12)
    s += caja(350, 20, 150, 110, 'Noticia', ['qué, quién,', 'cuándo, dónde,', 'cómo, por qué'], AC, 12)
    s += T(260, 166, 'la noticia: titular, entradilla y cuerpo', MU, 13, 'middle', True)
    return lienzo(520, 185, s, 'Textos de cada día')


def _t7():
    s = cadena(20, 30, [('ca', MU), ('mión', C4)], None, 70, 44, 10, 16) + T(80, 96, 'aguda en -n: tilde', C4, 12, 'middle', True)
    s += cadena(200, 30, [('ár', C4), ('bol', MU)], None, 70, 44, 10, 16) + T(275, 96, 'llana en -l: tilde', C4, 12, 'middle', True)
    s += cadena(370, 30, [('mú', C4), ('si', MU), ('ca', MU)], None, 36, 44, 10, 15) + T(436, 96, 'esdrújula: siempre', C4, 12, 'middle', True)
    s += T(260, 146, 'la coma, el punto y los signos ¿? ¡! cambian el sentido', FG, 13, 'middle', True)
    s += T(260, 172, 'b/v, g/j, h: se aprenden leyendo y escribiendo', MU, 12, 'middle', True)
    return lienzo(520, 190, s, 'Tildes y puntuación')


def _t9():
    s = caja(20, 20, 150, 110, 'Narrativa', ['cuento, novela', 'narrador'], AC, 13) + caja(185, 20, 150, 110, 'Lírica', ['poema', 'sentimientos'], C3, 13) + caja(350, 20, 150, 110, 'Teatro', ['diálogo', 'para representar'], C4, 13)
    s += T(260, 166, 'narrador: 1.ª persona (yo) o 3.ª persona (él, ella)', MU, 13, 'middle', True)
    return lienzo(520, 185, s, 'Géneros literarios')


def _t10():
    s = lineas(140, 50, ['En la huerta florida (A)', 'canta el ruiseñor; (B)', 'la mañana encendida (A)', 'brilla con su color. (B)'], FG, 14, 'middle', 26)
    s += caja(300, 30, 200, 130, 'Medir el verso', ['contar sílabas', 'sinalefa: «la_huerta»', 'rima: A B A B', 'recursos: metáfora…'], C3, 12)
    return lienzo(520, 185, s, 'Verso y rima')


def _t11():
    s = R(30, 40, 260, 120, C5, C5, .1, 4) + P('M30 40q50 40 0 120M290 40q-50 40 0 120', C5, 2.4, C5, .3) + persona(130, 60, AC, .8) + persona(190, 60, C4, .8)
    s += caja(320, 30, 180, 130, 'Texto teatral', ['diálogo', 'acotaciones', '(entre paréntesis)', 'actos y escenas'], C4, 12)
    return lienzo(520, 185, s, 'El teatro')


def _t12():
    s = persona(60, 60, MU, 1) + persona(130, 80, C4, .7) + persona(170, 80, C6, .7) + bocadillo(80, 10, 140, 36, 'Érase una vez…', MU, 13)
    s += caja(230, 30, 270, 130, 'Tradición oral', ['cuentos y leyendas', 'romances', 'refranes y adivinanzas', 'se transmite de voz en voz'], C3, 12)
    return lienzo(520, 190, s, 'Literatura oral')


D = {
    1: D4[1],
    2: D3[2],
    3: D4[2],
    4: ('Narrar, describir y dialogar', _t4(), 'Tres maneras de construir un texto.'),
    5: ('Textos cotidianos', _t5(), 'Cada texto útil tiene su forma.'),
    6: D3[5],
    7: ('Ortografía', _t7(), 'La tilde depende de dónde cae la sílaba tónica y de cómo acaba la palabra.'),
    8: D4[6],
    9: ('Géneros', _t9(), 'Contar, sentir o representar.'),
    10: ('La lírica', _t10(), 'Se cuentan sílabas y se busca la rima.'),
    11: ('Teatro', _t11(), 'Los personajes hablan; las acotaciones indican cómo.'),
    12: ('Tradición oral', _t12(), 'Historias que pasan de abuelos a nietos.'),
}
