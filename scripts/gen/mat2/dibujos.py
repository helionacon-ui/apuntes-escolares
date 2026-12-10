import math
from dib import *
from mat1.dibujos import D as M1
from mccss1.dibujos import D as MC1


def _matriz(x, y, filas, c=AC, cw=34, size=15):
    h = len(filas) * 28
    w = len(filas[0]) * cw
    s = P(f'M{x + 8} {y}L{x} {y}L{x} {y + h}L{x + 8} {y + h}', c, 2.4) + P(f'M{x + w - 8} {y}L{x + w} {y}L{x + w} {y + h}L{x + w - 8} {y + h}', c, 2.4)
    for i, fila in enumerate(filas):
        for j, v in enumerate(fila):
            s += T(x + cw / 2 + j * cw, y + 20 + i * 28, str(v), FG, size, 'middle', True)
    return s


def _t1():
    s = _matriz(20, 50, [[1, 2], [3, 4]]) + T(100, 85, '·', FG, 22) + _matriz(115, 50, [[5], [6]], C4) + T(170, 85, '=', FG, 18) + _matriz(185, 50, [[17], [39]], C6, 40)
    s += T(130, 150, 'fila × columna: 1·5 + 2·6 = 17', C6, 13, 'middle', True)
    s += caja(280, 30, 220, 150, 'Matrices', ['tabla de números m × n', 'A · B ≠ B · A', 'traspuesta: filas ↔ columnas', 'identidad I'], C3, 12)
    return lienzo(520, 200, s, 'Producto de matrices')


def _t2():
    s = _matriz(30, 50, [['a', 'b'], ['c', 'd']])
    s += L(32, 54, 96, 104, C6, 1.6, '4 3') + L(96, 54, 32, 104, C5, 1.6, '4 3')
    s += T(130, 85, '= a·d − b·c', FG, 16, 'start', True)
    s += T(130, 150, 'si |A| ≠ 0, existe A⁻¹', C6, 13, 'middle', True)
    s += caja(290, 30, 210, 150, 'Determinantes', ['Sarrus para 3 × 3', 'rango: nº de filas', 'independientes', 'A⁻¹ = adj(A)ᵀ / |A|'], C3, 12)
    return lienzo(520, 200, s, 'Determinante 2 × 2')


def _t3():
    s = caja(20, 20, 150, 90, 'SCD', ['rg A = rg A* = n', 'una solución'], C6, 12)
    s += caja(185, 20, 150, 90, 'SCI', ['rg A = rg A* < n', 'infinitas'], C2, 12)
    s += caja(350, 20, 150, 90, 'SI', ['rg A ≠ rg A*', 'ninguna'], C5, 12)
    s += T(260, 150, 'Rouché-Frobenius: se comparan los rangos', AC, 14, 'middle', True)
    s += T(260, 176, 'Cramer o Gauss para resolver', MU, 12, 'middle', True)
    return lienzo(520, 195, s, 'Tipos de sistemas')


def _ejes3d(o=(110, 140), l=90):
    s = ''
    for a, c, lab in [(90, FG, 'z'), (215, C4, 'x'), (345, C2, 'y')]:
        r = math.radians(a)
        s += L(o[0], o[1], o[0] + l * math.cos(r), o[1] - l * math.sin(r), c, 2, flecha=True)
        s += T(o[0] + (l + 12) * math.cos(r), o[1] - (l + 12) * math.sin(r) + 5, lab, c, 14, 'middle', True)
    return s


def _t4():
    s = _ejes3d() + L(110, 140, 170, 80, AC, 3, flecha=True) + T(176, 76, 'v = (a, b, c)', AC, 13, 'start', True)
    s += caja(290, 30, 210, 150, 'Productos', ['escalar: u · v (número)', 'vectorial: u × v', '(perpendicular a ambos)', 'mixto: volumen'], C3, 12)
    return lienzo(520, 210, s, 'Vectores en el espacio')


def _t5():
    s = PG([(30, 140), (170, 140), (240, 80), (100, 80)], C2, C2, .15, 2) + T(200, 132, 'plano π', C2, 13, 'start', True)
    s += L(90, 40, 170, 190, C5, 2.6) + C(133, 120, 4, C5, C5) + T(96, 36, 'recta r', C5, 13, 'start', True)
    s += caja(280, 30, 220, 150, 'Posiciones', ['recta y plano: secante,', 'paralela o contenida', 'dos planos: secantes,', 'paralelos o iguales'], C3, 12)
    return lienzo(520, 210, s, 'Rectas y planos')


def _t6():
    s = PG([(30, 160), (190, 160), (250, 110), (90, 110)], C2, C2, .15, 2)
    s += C(140, 40, 5, AC, AC) + L(140, 40, 140, 135, AC, 2, '5 4') + C(140, 135, 4, AC, AC) + T(148, 40, 'P', AC, 14, 'start', True) + T(148, 95, 'd(P, π)', AC, 13, 'start', True)
    s += caja(280, 30, 220, 150, 'Medir', ['d(P, π) = |Ax+By+Cz+D|', '/ √(A²+B²+C²)', 'ángulos con vectores', 'simétrico: mismo d al otro lado'], C3, 11)
    return lienzo(520, 200, s, 'Distancia de un punto a un plano')


def _t9():
    s = cadena(30, 40, [('f(x) = 3x²', C2), ('F(x) = x³ + C', C6)], None, 150, 50, 60, 14)
    s += T(260, 120, "derivar ←   → integrar", AC, 14, 'middle', True)
    s += caja(30, 140, 460, 55, 'Métodos', ['inmediatas · cambio de variable · por partes · racionales'], C3, 12)
    return lienzo(520, 210, s, 'Primitivas')


def _t10():
    s = ejes(30, 20, 280, 170)
    f = lambda t: 1 + .25 * t * t
    pts = ' '.join(f'L{40 + t / 4 * 260:.1f} {180 - f(t) / 5.5 * 150:.1f}' for t in [1 + k * .05 for k in range(41)])
    s += P(f'M{40 + 65:.1f} 180 {pts} L{40 + 195:.1f} 180Z', C2, 1, C2, .25)
    s += fn_curva(40, 30, 260, 150, f, (0, 4), (0, 5.5), AC)
    s += T(170, 165, 'área', C2, 14, 'middle', True) + T(105, 200, 'a', FG, 13) + T(235, 200, 'b', FG, 13)
    s += caja(330, 30, 170, 150, 'Barrow', ['∫ₐᵇ f = F(b) − F(a)', 'área entre curvas:', '∫ (arriba − abajo)'], C3, 12)
    return lienzo(520, 215, s, 'Área bajo una curva')


def _t11():
    s = C(40, 110, 6, FG, FG)
    s += flecha(46, 105, 150, 50, C2, 2, '0,6', 0, 12) + flecha(46, 115, 150, 170, C5, 2, '0,4', 0, 12, 1)
    s += etiqueta(175, 50, 'A', C2) + etiqueta(175, 170, 'B', C5)
    s += flecha(195, 45, 290, 25, C6, 1.8, '0,1', 0, 11) + flecha(195, 175, 290, 195, C6, 1.8, '0,3', 0, 11, 1)
    s += T(300, 30, 'defectuosa', C6, 12, 'start', True) + T(300, 200, 'defectuosa', C6, 12, 'start', True)
    s += caja(380, 70, 130, 80, 'Bayes', ['P(A | D) =', 'P(A)·P(D|A) / P(D)'], C3, 11)
    return lienzo(520, 215, s, 'Probabilidad total y Bayes')


D = {1: ('Matrices', _t1(), 'Se multiplica fila por columna.'), 2: ('Determinantes', _t2(), 'Diagonal principal menos diagonal secundaria.'),
     3: ('Sistemas', _t3(), 'Los rangos dicen cuántas soluciones hay.'), 4: ('Vectores 3D', _t4(), 'Tres coordenadas para cada vector.'),
     5: ('Rectas y planos', _t5(), 'Una recta puede cortar a un plano en un punto.'), 6: ('Distancias', _t6(), 'La distancia se mide en perpendicular.'),
     7: M1[10], 8: M1[11], 9: ('Primitivas', _t9(), 'Integrar es deshacer una derivada.'), 10: ('Áreas', _t10(), 'La integral definida mide el área.'),
     11: ('Bayes', _t11(), 'Con un árbol se calcula la probabilidad total.'), 12: MC1[12]}
