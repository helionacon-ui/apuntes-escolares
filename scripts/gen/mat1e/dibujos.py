import math
from dib import *
from mat2e.dibujos import D as D2


def _t8():
    s = L(40, 150, 200, 150, FG, 3) + L(40, 150, 40 + 150 * math.cos(math.radians(50)), 150 - 150 * math.sin(math.radians(50)), FG, 3)
    s += P(f'M90 150A50 50 0 0 0 {40 + 50 * math.cos(math.radians(50)):.1f} {150 - 50 * math.sin(math.radians(50)):.1f}', C4, 2.4) + T(104, 134, '50°', C4, 14, 'start', True)
    s += T(120, 186, 'transportador: se mide en grados', MU, 12, 'middle', True)
    s += poligono(270, 90, 46, 3, AC) + poligono(365, 90, 44, 6, C6) + T(270, 160, 'triángulo: 180°', AC, 12, 'middle', True) + T(365, 160, 'hexágono', C6, 12, 'middle', True)
    s += T(468, 60, 'agudo < 90°', MU, 11, 'middle') + T(468, 80, 'recto = 90°', MU, 11, 'middle') + T(468, 100, 'obtuso > 90°', MU, 11, 'middle')
    return lienzo(520, 200, s, 'Ángulos y polígonos')


D = {
    1: D2[1],
    2: D2[2],
    3: D2[3],
    4: D2[4],
    5: D2[5],
    6: D2[6],
    7: D2[8],
    8: ('Ángulos y polígonos', _t8(), 'Los ángulos de un triángulo siempre suman 180°.'),
    9: D2[9],
    10: D2[10],
    11: D2[11],
    12: D2[12],
}
