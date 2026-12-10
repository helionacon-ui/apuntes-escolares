from dib import *
from lat4e.dibujos import D as L4
from gh1e.dibujos import D as G1
from gri1.dibujos import _tabla


def _t3():
    return lienzo(520, 200, _tabla([['', 'singular', 'plural'], ['yo / nosotros', 'ego', 'nos'], ['tú / vosotros', 'tu', 'vos'], ['este', 'hic', 'hi']], 'Pronombres', C6), 'Pronombres latinos')


def _t5():
    s = caja(20, 30, 150, 140, 'Infinitivo', ['amare', 'amar'], C2, 13) + caja(185, 30, 150, 140, 'Participio', ['amatus', 'amado', 'ablativo absoluto'], C4, 13)
    s += caja(350, 30, 150, 140, 'Gerundio', ['amandi', 'de amar'], C6, 13)
    return lienzo(520, 190, s, 'Formas nominales')


def _t7():
    s = cadena(20, 40, [('et, sed|coordinadas', C2), ('qui, quae, quod|de relativo', C4), ('ut, ne|completivas', C6)], None, 145, 56, 22, 12)
    s += T(260, 150, 'busca primero los verbos: cada uno es una oración', AC, 13, 'middle', True)
    return lienzo(520, 180, s, 'Oración compuesta')


def _t8():
    s = ''
    for k, (nx, sig, c) in enumerate([('cum', 'cuando, como', C2), ('si', 'condición', C4), ('quia', 'causa', C5), ('ut', 'finalidad', C6)]):
        x = 20 + k * 124
        s += R(x, 40, 112, 80, c, c, .14, 10, 2) + T(x + 56, 72, nx, c, 18, 'middle', True) + T(x + 56, 100, sig, FG, 12, 'middle')
    s += T(260, 160, 'la conjunción indica el tipo de adverbial', AC, 13, 'middle', True)
    return lienzo(520, 185, s, 'Subordinadas adverbiales')


def _t10():
    s = R(30, 50, 120, 50, C2, C2, .14, 10, 2) + T(90, 81, 'aqua', C2, 16, 'middle', True)
    s += flecha(155, 65, 290, 35, C6, 2.4) + flecha(155, 85, 290, 115, C4, 2.4)
    s += etiqueta(360, 32, 'agua: patrimonial', C6) + etiqueta(360, 118, 'acuático: cultismo', C4)
    s += caja(30, 145, 460, 50, 'Latinismos', ['curriculum · ultimátum · a priori · in situ'], C3, 12)
    return lienzo(520, 210, s, 'El léxico latino')


def _t11():
    s = ''
    for k, (g, a, c) in enumerate([('épica', 'Virgilio', C2), ('lírica', 'Catulo, Horacio', C4), ('historia', 'César, Livio', C5), ('teatro', 'Plauto', C6)]):
        x = 20 + k * 124
        s += R(x, 40, 112, 90, c, c, .14, 10, 2) + T(x + 56, 74, g, c, 15, 'middle', True) + T(x + 56, 104, a, FG, 12, 'middle')
    s += libro(210, 150, 100, 50, AC)
    return lienzo(520, 210, s, 'Géneros latinos')


D = {1: L4[8], 2: L4[3], 3: ('Pronombres', _t3(), 'Los pronombres también se declinan.'), 4: L4[4],
     5: ('Formas nominales', _t5(), 'Verbos que funcionan como nombres o adjetivos.'), 6: L4[2],
     7: ('Compuesta', _t7(), 'Cada verbo marca una oración.'), 8: ('Adverbiales', _t8(), 'La conjunción da la pista.'),
     9: L4[9], 10: ('Léxico', _t10(), 'Del latín salen palabras patrimoniales y cultismos.'), 11: ('Literatura', _t11(), 'Los grandes géneros y autores latinos.'), 12: G1[12]}
