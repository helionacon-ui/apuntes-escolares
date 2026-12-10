import math
from dib import *
from mat2.dibujos import D as M2
from mat1.dibujos import D as M1
from mccss1.dibujos import D as MC1


def _t3():
    s = ejes(30, 20, 250, 170)
    s += PG([(40, 180), (40, 80), (130, 60), (220, 120), (220, 180)], C2, C2, .2, 2.4)
    for p in [(40, 80), (130, 60), (220, 120), (220, 180), (40, 180)]:
        s += C(p[0], p[1], 5, C5, C5)
    s += L(60, 60, 200, 30, C4, 1.8, '6 4') + T(150, 160, 'región factible', C2, 13, 'middle', True)
    s += caja(300, 30, 200, 150, 'Programación lineal', ['restricciones →', 'región factible', 'el óptimo está', 'en un vértice'], C3, 12)
    return lienzo(520, 210, s, 'Programación lineal')


def _t9():
    import random
    random.seed(5)
    s = C(110, 115, 85, C2, C2, .1, 2) + T(110, 18, 'población', C2, 13, 'middle', True)
    for k in range(40):
        a, r = random.uniform(0, 6.28), 80 * math.sqrt(random.random())
        s += C(110 + r * math.cos(a), 110 + r * math.sin(a), 3, MU, MU, .6)
    s += C(130, 120, 30, C5, C5, .2, 2) + T(130, 125, 'muestra', C5, 12, 'middle', True)
    s += caja(250, 30, 250, 150, 'Muestreo', ['aleatorio simple', 'estratificado', 'media muestral: x̄', 'σ / √n: error típico'], C3, 12)
    return lienzo(520, 210, s, 'Población y muestra')


def _t10():
    s = fn_curva(30, 30, 300, 120, lambda t: math.exp(-t * t / 2), (-3.2, 3.2), (0, 1.05), AC)
    s += L(30, 150, 330, 150, FG, 2) + L(180, 30, 180, 150, MU, 1.2, '4 4')
    s += L(90, 170, 270, 170, C5, 4) + L(90, 162, 90, 178, C5, 3) + L(270, 162, 270, 178, C5, 3) + T(180, 195, 'x̄ ± z · σ/√n', C5, 14, 'middle', True)
    s += caja(350, 30, 150, 150, 'Confianza', ['95 % → z = 1,96', 'más muestra,', 'intervalo más', 'estrecho'], C3, 12)
    return lienzo(520, 210, s, 'Intervalo de confianza')


D = {1: M2[1], 2: M2[3], 3: ('Optimizar', _t3(), 'El máximo o el mínimo se alcanza en un vértice.'), 4: M1[10], 5: M1[11], 6: M2[10],
     7: M2[11], 8: MC1[12], 9: ('Muestreo', _t9(), 'La muestra debe representar a la población.'), 10: ('Intervalos', _t10(), 'Un intervalo alrededor de la media muestral.')}
