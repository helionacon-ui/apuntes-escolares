from dib import *
from lcl4e.dibujos import D as L4


def _t6():
    s = ''
    cats = [('sustantivo', C2), ('adjetivo', C4), ('verbo', C5), ('adverbio', C6), ('pronombre', C3), ('determinante', AM), ('preposición', GR), ('conjunción', MU)]
    for k, (t, c) in enumerate(cats):
        x, y = 20 + (k % 4) * 124, 30 + (k // 4) * 70
        s += R(x, y, 112, 50, c, c, .14, 10, 2) + T(x + 56, y + 30, t, c, 13, 'middle', True)
    s += T(260, 190, 'variables: cambian de forma · invariables: no cambian', AC, 13, 'middle', True)
    return lienzo(520, 210, s, 'Categorías gramaticales')


def _t10():
    s = cadena(20, 40, [('primeros|poemas', C6), ('guerra', C5), ('cárcel', GR)], None, 140, 56, 30, 13)
    s += caja(20, 120, 480, 70, 'Miguel Hernández (Orihuela, 1910-1942)', ['temas: el amor, la vida, la muerte · del soneto al verso más libre'], C3, 12)
    return lienzo(520, 210, s, 'La poesía de Miguel Hernández')


def _t11():
    s = casa(30, 60, 130, 110, MU) + T(95, 200, 'una casa cerrada', MU, 12, 'middle', True)
    s += caja(190, 20, 310, 170, 'La casa de Bernarda Alba', ['autoridad frente a libertad', 'el qué dirán', 'símbolos: el color, el agua,', 'el bastón, los muros', 'drama rural de Lorca (1936)'], C3, 12)
    return lienzo(520, 215, s, 'Teatro: Lorca')


D = {1: L4[1], 2: L4[2], 3: L4[3], 4: L4[4], 5: L4[5], 6: ('Categorías', _t6(), 'Cada palabra pertenece a una categoría.'),
     7: L4[6], 8: L4[7], 9: L4[8], 10: ('Miguel Hernández', _t10(), 'Su poesía sigue su vida: amor, guerra y cárcel.'),
     11: ('Bernarda Alba', _t11(), 'Una casa cerrada como símbolo de la falta de libertad.'), 12: L4[12]}
