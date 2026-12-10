from dib import *
from mat3e.dibujos import D as D3


def _t1():
    s = recta(30, 60, 300, -5, 5, 1, puntos=[(-2, C2, '−2 °C'), (3, C4, '+3')])
    s += termometro(390, 20, 120, .3, C2) + T(420, 60, 'bajo cero:', C2, 12, 'start', True) + T(420, 78, 'negativos', C2, 12, 'start', True)
    s += T(180, 130, 'divisores de 12: 1, 2, 3, 4, 6, 12', FG, 13, 'middle', True) + T(180, 156, 'múltiplos de 3: 3, 6, 9, 12…', MU, 13, 'middle', True)
    return lienzo(520, 175, s, 'Enteros y divisibilidad')


def _t4():
    s = ''
    for k in range(3):
        s += manzana(50 + k * 50, 60, .8, C5)
    s += T(100, 110, '1 kg → 2 €', FG, 14, 'middle', True) + T(100, 136, '3 kg → 6 €', FG, 14, 'middle', True)
    s += R(200, 40, 140, 100, AC, AC, .1, 8) + T(270, 70, '×3', AC, 18, 'middle', True) + T(270, 100, 'directa:', MU, 12, 'middle', True) + T(270, 118, 'las dos crecen igual', MU, 12, 'middle', True)
    s += caja(360, 30, 140, 110, '25 %', ['25 de cada 100', '= 1/4'], C4, 14)
    s += T(260, 176, 'regla de tres: 1 kg es a 2 € como 3 kg es a x', MU, 12, 'middle', True)
    return lienzo(520, 190, s, 'Proporcionalidad y porcentajes')


def _t5():
    s = R(30, 40, 120, 60, AC, AC, .14, 8) + T(90, 78, '2x + 3', AC, 22, 'middle', True)
    s += T(90, 130, '«el doble de un número', MU, 12, 'middle', True) + T(90, 148, 'más tres»', MU, 12, 'middle', True)
    s += caja(190, 30, 310, 120, 'Polinomio 3x² − 5x + 2', ['términos: 3x², −5x, 2', 'grado 2', 'coeficientes: 3, −5, 2'], C3, 13)
    return lienzo(520, 175, s, 'Del lenguaje al álgebra')


def _t8():
    s = ejes(30, 20, 240, 160, 'litros', '€')
    s += L(40, 180, 260, 50, AC, 3) + T(200, 80, 'y = 1,5x', AC, 14, 'middle', True)
    s += L(40, 150, 260, 150, C4, 2.4, '6 4') + T(250, 142, 'y = 3 (constante)', C4, 12, 'end', True)
    s += caja(300, 30, 200, 130, 'Recta y = mx + n', ['m: pendiente', '(cuánto sube)', 'n: dónde corta', 'el eje y'], C3, 12)
    return lienzo(520, 205, s, 'Funciones lineales')


D = {
    1: ('Números enteros', _t1(), 'Los negativos están a la izquierda del cero; los divisores reparten sin que sobre nada.'),
    2: D3[1],
    3: D3[2],
    4: ('Proporcionalidad', _t4(), 'Si una magnitud se multiplica por 3, la otra también.'),
    5: ('Álgebra', _t5(), 'Las letras representan números que no conocemos.'),
    6: D3[4],
    7: D3[5],
    8: ('Funciones y rectas', _t8(), 'La pendiente dice cuánto sube la recta por cada paso a la derecha.'),
    9: D3[9],
    10: D3[10],
    11: D3[11],
    12: D3[12],
}
