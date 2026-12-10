import math
from dib import *
from mat4e.dibujos import D as D4


def _t2():
    s = ejes(30, 20, 220, 170, 'Re', 'Im')
    px, py = 30 + 3 * 40, 190 - 2 * 40
    s += L(30, 190, px, py, AC, 3, flecha=True) + C(px, py, 5, AC, AC) + T(px + 8, py - 6, '3 + 2i', AC, 14, 'start', True)
    s += L(px, py, px, 190, MU, 1.2, '4 4') + L(30, py, px, py, MU, 1.2, '4 4')
    s += caja(290, 30, 210, 140, 'Números complejos', ['i² = −1', 'a + bi', 'módulo: √(a² + b²)', 'forma polar: r·(cos α + i sen α)'], C3, 12)
    return lienzo(520, 210, s, 'El plano complejo')


def _t3():
    s = ejes(30, 20, 230, 170)
    s += fn_curva(40, 30, 210, 150, lambda t: t * t - 4, (-3, 3), (-5, 5), AC)
    y0 = 30 + 150 / 2
    s += L(40, y0, 250, y0, MU, 1.2, '4 4')
    x2a = 40 + (-2 + 3) / 6 * 210
    x2b = 40 + (2 + 3) / 6 * 210
    s += L(40, y0 + 2, x2a, y0 + 2, C6, 5) + L(x2b, y0 + 2, 250, y0 + 2, C6, 5)
    s += T(145, 200, 'x² − 4 > 0  →  x < −2  o  x > 2', C6, 13, 'middle', True)
    s += caja(290, 30, 210, 130, 'Métodos', ['sustitución', 'reducción', 'Gauss (3 × 3)', 'tabla de signos'], C3, 12)
    return lienzo(520, 215, s, 'Ecuaciones, inecuaciones y sistemas')


def _t5():
    cx, cy, r = 110, 110, 80
    s = C(cx, cy, r, MU, 'none', 1, 2) + L(cx - r - 10, cy, cx + r + 10, cy, MU, 1.4) + L(cx, cy - r - 10, cx, cy + r + 10, MU, 1.4)
    a = math.radians(40)
    px, py = cx + r * math.cos(a), cy - r * math.sin(a)
    s += L(cx, cy, px, py, AC, 3) + L(px, py, px, cy, C4, 3) + L(cx, cy, px, cy, C2, 3)
    s += T(px + 6, (py + cy) / 2, 'sen α', C4, 13, 'start', True) + T((cx + px) / 2, cy + 18, 'cos α', C2, 13, 'middle', True) + T(cx + 22, cy - 8, 'α', FG, 14, 'start', True)
    s += caja(240, 30, 260, 150, 'Fórmulas', ['sen² α + cos² α = 1', 'sen(a + b) = sen a cos b', '+ cos a sen b', 'cos 2a = cos² a − sen² a'], C3, 12)
    return lienzo(520, 215, s, 'Circunferencia goniométrica')


def _t6():
    s = ejes(30, 20, 220, 170)
    s += L(40, 180, 160, 100, AC, 3, flecha=True) + L(40, 180, 200, 160, C4, 3, flecha=True) + L(40, 180, 230, 92, C6, 3, '5 4', flecha=True)
    s += T(90, 130, 'u', AC, 15, 'end', True) + T(130, 186, 'v', C4, 15, 'middle', True) + T(236, 90, 'u + v', C6, 14, 'start', True)
    s += caja(290, 30, 210, 140, 'Producto escalar', ['u · v = |u||v| cos α', 'si u · v = 0,', 'son perpendiculares'], C3, 12)
    return lienzo(520, 210, s, 'Vectores en el plano')


def _t7():
    s = ejes(30, 20, 220, 170)
    s += L(40, 170, 240, 50, AC, 3) + L(40, 60, 240, 180, C4, 3) + L(40, 130, 240, 10, AC, 2, '6 4')
    s += T(244, 50, 'r', AC, 14, 'start', True) + T(244, 18, 'paralela', AC, 12, 'start', True) + T(244, 186, 'secante', C4, 12, 'start', True)
    s += caja(320, 30, 180, 140, 'Ecuaciones', ['vectorial', 'paramétricas', 'continua', 'general: Ax + By + C = 0', 'explícita: y = mx + n'], C3, 11)
    return lienzo(520, 210, s, 'Rectas en el plano')


def _t8():
    s = C(80, 100, 50, AC, 'none', 1, 2.6) + T(80, 180, 'circunferencia', AC, 12, 'middle', True)
    s += E(210, 100, 70, 40, C4, 'none', 1, 2.6) + C(170, 100, 3, C4, C4) + C(250, 100, 3, C4, C4) + T(210, 180, 'elipse', C4, 12, 'middle', True)
    s += fn_curva(300, 30, 100, 130, lambda t: t * t, (-2, 2), (0, 4.2), C6) + T(350, 180, 'parábola', C6, 12, 'middle', True)
    s += fn_curva(420, 30, 90, 130, lambda t: 1 / t if abs(t) > .2 else None, (.25, 3), (0, 4), C3) + T(465, 180, 'hipérbola', C3, 12, 'middle', True)
    return lienzo(520, 200, s, 'Las cónicas')


def _t9():
    s = ejes(30, 20, 300, 170)
    s += fn_curva(40, 30, 280, 150, lambda t: 2 ** t, (-3, 3), (0, 8.5), AC) + fn_curva(40, 30, 280, 150, lambda t: math.log2(t) + 4 if t > .05 else None, (.06, 3), (0, 8.5), C4)
    s += fn_curva(40, 30, 280, 150, lambda t: 2 * math.sin(2 * t) + 4, (-3, 3), (0, 8.5), C6)
    s += T(300, 40, 'exponencial', AC, 12, 'end', True) + T(318, 100, 'logaritmo', C4, 12, 'end', True) + T(60, 120, 'seno', C6, 12, 'start', True)
    s += caja(360, 30, 140, 140, 'Elementales', ['polinómicas', 'racionales', 'exponenciales', 'logarítmicas', 'trigonométricas'], C3, 11)
    return lienzo(520, 210, s, 'Familias de funciones')


def _t10():
    s = ejes(30, 20, 260, 170)
    s += fn_curva(40, 30, 240, 150, lambda t: 1 + 3 / t if t > 0 else None, (.4, 8), (0, 9), AC)
    yasi = 30 + 150 - (1 / 9) * 150
    s += L(40, yasi, 280, yasi, C4, 1.6, '6 4') + T(150, yasi + 16, 'asíntota y = 1', C4, 12, 'middle', True)
    s += T(160, 60, 'lím f(x) = 1', AC, 14, 'start', True) + T(160, 78, 'x → +∞', MU, 11, 'start')
    s += caja(320, 30, 180, 140, 'Continuidad', ['existe f(a)', 'existe el límite', 'y coinciden:', '«sin levantar', 'el lápiz»'], C3, 11)
    return lienzo(520, 210, s, 'Límites y asíntotas')


def _t11():
    s = ejes(30, 20, 260, 170)
    s += fn_curva(40, 30, 240, 150, lambda t: -(t - 3) ** 2 + 8, (0, 6), (-2, 9), AC)
    px, py = 40 + 1.5 / 6 * 240, 30 + 150 - (-(1.5 - 3) ** 2 + 8 + 2) / 11 * 150
    sl = 3
    s += L(px - 40, py + 40 * sl * 150 / 11 / 40, px + 40, py - 40 * sl * 150 / 11 / 40, C4, 2.4)
    s += C(px, py, 5, C4, C4) + T(px - 10, py - 12, 'tangente', C4, 12, 'end', True)
    mx = 40 + 3 / 6 * 240
    s += C(mx, 30 + 150 - 10 / 11 * 150, 5, C6, C6) + T(mx, 30 + 150 - 10 / 11 * 150 - 10, "máximo: f'(x) = 0", C6, 12, 'middle', True)
    s += caja(320, 30, 180, 140, 'Derivada', ['pendiente de la', 'tangente', "f' > 0: crece", "f' < 0: decrece"], C3, 12)
    return lienzo(520, 210, s, 'La derivada')


def _t12():
    import random
    random.seed(3)
    s = ejes(50, 20, 240, 170, 'horas de estudio', 'nota')
    for k in range(18):
        x = random.uniform(0, 10)
        y = .7 * x + 2 + random.uniform(-1.2, 1.2)
        s += C(58 + x * 22, 190 - y * 15, 4, AC, AC, .7)
    s += L(58, 190 - 2 * 15, 278, 190 - (.7 * 10 + 2) * 15, C4, 2.4) + T(282, 190 - 9 * 15 - 6, 'recta de regresión', C4, 12, 'end', True)
    s += caja(320, 30, 180, 140, 'Correlación', ['r cerca de 1:', 'relación fuerte', 'r cerca de 0:', 'no hay relación lineal'], C3, 11)
    return lienzo(520, 215, s, 'Nube de puntos')


D = {
    1: D4[1],
    2: ('Complejos', _t2(), 'Cada número complejo es un punto (o un vector) del plano.'),
    3: ('Ecuaciones e inecuaciones', _t3(), 'La gráfica ayuda a ver dónde una expresión es positiva.'),
    4: D4[9],
    5: ('Trigonometría', _t5(), 'En la circunferencia de radio 1, el seno es la altura y el coseno la base.'),
    6: ('Vectores', _t6(), 'Se suman encadenándolos; el producto escalar mide el ángulo.'),
    7: ('Rectas', _t7(), 'Una recta se puede escribir de varias formas equivalentes.'),
    8: ('Cónicas', _t8(), 'Cortes de un cono: circunferencia, elipse, parábola e hipérbola.'),
    9: ('Funciones', _t9(), 'Cada familia tiene una forma de gráfica reconocible.'),
    10: ('Límites', _t10(), 'El límite dice a qué valor se acerca la función.'),
    11: ('Derivadas', _t11(), 'La derivada es la pendiente de la tangente; en un máximo vale cero.'),
    12: ('Dos variables', _t12(), 'La recta de regresión resume la tendencia de la nube.'),
}
