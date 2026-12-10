import math
from dib import *
from mat4e.dibujos import D as D4
from mat1.dibujos import D as D1


def _t1():
    s = recta(30, 70, 280, 0, 3, 1, puntos=[(1.414, C4, '√2'), (2.5, AC, '5/2')])
    s += T(170, 130, 'IVA: precio × 1,21', FG, 14, 'middle', True) + T(170, 156, 'descuento 15 %: × 0,85', C6, 14, 'middle', True)
    s += caja(340, 30, 160, 130, 'Índice', ['subir r %:', '× (1 + r/100)', 'bajar r %:', '× (1 − r/100)'], C3, 12)
    return lienzo(520, 185, s, 'Reales y porcentajes')


def _t2():
    s = grafico_barras(30, 30, 260, 130, [1000, 1030, 1061, 1093, 1126], ['0', '1', '2', '3', '4'], [C2, C2, C6, C6, AC], 1200)
    s += T(160, 196, 'años con interés compuesto del 3 %', MU, 12, 'middle', True)
    s += caja(320, 30, 180, 140, 'Fórmulas', ['C = C₀ (1 + r)ᵗ', 'TAE: coste real', 'préstamo: cuotas', 'con intereses'], C3, 12)
    return lienzo(520, 210, s, 'Matemática financiera')


def _t6():
    s = ejes(70, 20, 220, 170, 'año', 'población')
    pts = [(1, 2), (3, 4.5), (5, 5.5)]
    for x, y in pts:
        s += C(80 + x * 36, 190 - y * 25, 5, AC, AC)
    s += fn_curva(80, 15, 216, 175, lambda t: -0.1875 * t * t + 2 * t + 0.1875 + 0, (0, 6), (0, 7), C4, w_=2.4, dash='6 4')
    s += C(80 + 4 * 36, 190 - 5.19 * 25, 6, C6, 'none', 1, 2.4) + T(80 + 4 * 36 + 10, 190 - 5.19 * 25 + 22, '¿x = 4?', C6, 12, 'start', True)
    s += caja(320, 30, 180, 140, 'Interpolar', ['estimar un valor', 'entre datos conocidos', 'con una recta o', 'una parábola'], C3, 12)
    return lienzo(520, 210, s, 'Interpolación')


def _t12():
    s = grafico_barras(30, 30, 200, 120, [1, 4, 6, 4, 1], ['0', '1', '2', '3', '4'], [C2] * 5, 6)
    s += T(130, 186, 'binomial B(4; 0,5)', C2, 12, 'middle', True)
    s += fn_curva(260, 30, 240, 130, lambda t: math.exp(-t * t / 2), (-3.2, 3.2), (0, 1.05), AC)
    s += L(260, 160, 500, 160, FG, 2) + L(380, 30, 380, 160, MU, 1.2, '4 4') + T(380, 178, 'μ', AC, 14, 'middle', True)
    s += T(380, 200, 'normal: campana simétrica', AC, 12, 'middle', True)
    return lienzo(520, 210, s, 'Binomial y normal')


D = {
    1: ('Números y porcentajes', _t1(), 'Los porcentajes se encadenan multiplicando índices.'),
    2: ('Finanzas', _t2(), 'Con interés compuesto, cada año se gana sobre lo ganado.'),
    3: D4[3],
    4: D4[5],
    5: D4[6],
    6: ('Interpolación', _t6(), 'Se estima un valor intermedio a partir de datos cercanos.'),
    7: D1[10],
    8: D1[11],
    9: D4[11],
    10: D1[12],
    11: D4[12],
    12: ('Distribuciones', _t12(), 'La binomial cuenta éxitos; la normal es una campana alrededor de la media.'),
}
