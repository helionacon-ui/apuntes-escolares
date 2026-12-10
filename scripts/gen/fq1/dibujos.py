import math
from dib import *
from fq4e.dibujos import D as F4


def _t2():
    s = ''
    for k, (h, n) in enumerate([(120, 6), (70, 6)]):
        x = 40 + k * 150
        s += R(x, 40, 90, 140, FG, 'none', 1, 4, 2.4) + R(x + 4, 180 - h - 8, 82, 8, C4, C4, .8, 2, 1)
        s += L(x + 45, 180 - h - 8, x + 45, 22, C4, 3)
        import random
        random.seed(k)
        for i in range(10):
            s += C(x + 12 + random.uniform(0, 66), 180 - random.uniform(6, h - 14), 4, AC, AC, .8)
    s += flecha(140, 110, 180, 110, C6, 2.4, 'comprimir', 0, 11)
    s += T(85, 200, 'V grande, P baja', MU, 12, 'middle', True) + T(235, 200, 'V pequeño, P alta', MU, 12, 'middle', True)
    s += caja(320, 30, 180, 150, 'Gases ideales', ['P · V = n · R · T', 'Boyle: P · V = cte', 'disolución:', 'M = moles / litros'], C3, 12)
    return lienzo(520, 215, s, 'Gas en un cilindro')


def _t8():
    s = ejes(30, 20, 300, 170, 'x', 'y')
    v, a = 1, math.radians(55)
    s += fn_curva(40, 30, 280, 150, lambda t: 4 * t * (1 - t), (0, 1), (0, 1.1), AC)
    s += L(40, 180, 80, 120, C4, 3, flecha=True) + T(66, 118, 'v₀', C4, 14, 'end', True)
    s += L(40, 180, 82, 180, C6, 2.4, flecha=True) + T(62, 196, 'vₓ', C6, 12, 'middle', True)
    s += L(180, 46, 230, 46, C6, 2.4, flecha=True) + T(240, 50, 'vₓ constante', C6, 12, 'start', True)
    s += L(180, 46, 180, 90, C5, 2.4, flecha=True) + T(176, 100, 'g', C5, 14, 'end', True)
    s += T(180, 205, 'alcance', MU, 12, 'middle', True)
    s += caja(350, 30, 150, 140, 'Tiro parabólico', ['horizontal: MRU', 'vertical: MRUA', 'circular:', 'aₙ = v² / R'], C3, 12)
    return lienzo(520, 215, s, 'Composición de movimientos')


def _t12():
    s = R(40, 90, 150, 90, FG, C2, .12, 8, 2.4) + T(115, 140, 'sistema', FG, 14, 'middle', True)
    s += flecha(115, 30, 115, 86, C5, 3, None) + T(124, 46, 'Q > 0 (entra calor)', C5, 12, 'start', True)
    s += flecha(194, 135, 260, 135, C4, 3, None) + T(200, 125, 'W (trabajo)', C4, 12, 'start', True)
    s += T(115, 205, 'ΔU = Q − W', AC, 18, 'middle', True)
    s += caja(300, 30, 200, 150, 'Calor', ['Q = m · c · ΔT', 'cambio de estado:', 'Q = m · L', 'el calor va de lo', 'caliente a lo frío'], C3, 12)
    return lienzo(520, 220, s, 'Primer principio')


D = {
    1: F4[3], 2: ('Gases', _t2(), 'Al comprimir un gas, las partículas chocan más: sube la presión.'),
    3: F4[1], 4: F4[2], 5: F4[6], 6: F4[4], 7: F4[8],
    8: ('Movimientos', _t8(), 'Un tiro es un MRU en horizontal más un MRUA en vertical.'),
    9: F4[10], 10: F4[9], 11: F4[12],
    12: ('Termodinámica', _t12(), 'La energía interna cambia con el calor que entra y el trabajo que sale.'),
}
