from dib import *
from gri1.dibujos import D as G1, _tabla
from lit1.dibujos import D as LU


def _t6():
    return lienzo(520, 200, _tabla([['voz', 'presente', 'significado'], ['activa', 'λύω', 'desato'], ['media', 'λύομαι', 'me desato'], ['pasiva', 'λύομαι', 'soy desatado']], 'Voces del verbo', C4), 'Voz media y pasiva')


def _t7():
    s = caja(20, 30, 230, 140, 'Participio', ['λύων: que desata', 'concertado o absoluto', '(genitivo absoluto)'], C2, 12)
    s += caja(270, 30, 230, 140, 'Infinitivo', ['λύειν: desatar', 'sujeto en acusativo'], C6, 12)
    return lienzo(520, 190, s, 'Formas nominales')


def _t9():
    s = cadena(20, 40, [('καί, ἀλλά|coordinadas', C2), ('ὅς, ἥ, ὅ|de relativo', C4), ('ὅτι, ἵνα|subordinadas', C6)], None, 145, 56, 22, 12)
    s += T(260, 150, 'cada verbo conjugado, una oración', AC, 13, 'middle', True)
    return lienzo(520, 180, s, 'Oración compuesta')


D = {1: G1[1], 2: G1[3], 3: G1[7], 4: G1[8], 5: G1[5], 6: ('Voces', _t6(), 'Media y pasiva comparten muchas formas.'),
     7: ('Participio', _t7(), 'Formas que funcionan como adjetivo o nombre.'), 8: G1[9], 9: ('Compuesta', _t9(), 'Conjunciones y relativos unen oraciones.'),
     10: G1[10], 11: LU[1], 12: G1[12]}
