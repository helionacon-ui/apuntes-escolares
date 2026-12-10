import math
from dib import *
from tec4e.dibujos import D as T4


def _t4():
    s = cadena(20, 30, [('moldeo', C4), ('conformado', C2), ('arranque|de viruta', C6), ('unión', C3)], None, 105, 52, 22, 13)
    s += caja(20, 110, 480, 80, 'Fabricar de forma sostenible', ['menos material y energía · piezas reparables · reciclar al final de su vida'], C6, 12)
    return lienzo(520, 210, s, 'Técnicas de fabricación')


def _t6():
    cx, cy, r = 90, 110, 40
    a = math.radians(40)
    px, py = cx + r * math.cos(a), cy - r * math.sin(a)
    s = C(cx, cy, r, MU, 'none', 1, 1.6, '4 4') + L(cx, cy, px, py, C4, 6) + C(cx, cy, 6, FG, FG)
    bx = px + math.sqrt(130 ** 2 - (py - cy) ** 2)
    s += L(px, py, bx, cy, C2, 6) + R(bx - 10, cy - 18, 60, 36, FG, GR, .5, 4, 2) + L(160, cy + 22, 320, cy + 22, MU, 2)
    s += T(90, 180, 'manivela (gira)', C4, 12, 'middle', True) + T(200, 70, 'biela', C2, 12, 'middle', True) + T(bx + 20, cy + 44, 'émbolo (va y viene)', FG, 12, 'middle', True)
    s += caja(350, 30, 150, 150, 'Transformar', ['biela-manivela', 'piñón-cremallera', 'leva', 'tornillo-tuerca'], C3, 12)
    return lienzo(520, 210, s, 'Biela-manivela')


def _t12():
    s = cadena(20, 30, [('fuente', C4), ('central', GR), ('red', C2), ('hogar', C6)], None, 100, 46, 28, 13)
    s += caja(20, 100, 280, 100, 'Fuentes', ['renovables: sol, viento, agua', 'no renovables: gas, carbón, uranio'], C4, 12)
    s += caja(320, 100, 180, 100, 'Ahorrar', ['kWh = kW × horas', 'eficiencia A', 'apagar en espera'], C6, 12)
    return lienzo(520, 225, s, 'De la central a casa')


D = {1: T4[1], 2: T4[2], 3: T4[3], 4: ('Fabricar', _t4(), 'Hay muchas formas de dar forma a una pieza.'), 5: T4[4],
     6: ('Mecanismos', _t6(), 'La biela-manivela convierte el giro en ida y vuelta.'), 7: T4[5], 8: T4[6], 9: T4[7], 10: T4[9], 11: T4[8],
     12: ('Energía', _t12(), 'La electricidad viaja de la central a casa por la red.')}
