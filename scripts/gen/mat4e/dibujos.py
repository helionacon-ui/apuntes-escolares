import math
from dib import *


def _t1():
    s = R(20, 20, 300, 170, MU, 'none', 1, 14) + T(36, 42, 'ℝ reales', MU, 14, 'start', True)
    s += R(40, 56, 170, 120, AC, AC, .08, 12) + T(52, 76, 'ℚ racionales', AC, 13, 'start', True)
    s += R(58, 90, 100, 76, C2, C2, .1, 10) + T(70, 108, 'ℤ enteros', C2, 12, 'start', True) + T(108, 140, 'ℕ: 0, 1, 2…', C6, 12, 'middle', True)
    s += T(265, 90, 'irracionales', C4, 13, 'middle', True) + lineas(265, 116, ['√2', 'π', '1,0100100…'], C4, 13)
    s += recta(350, 120, 150, 1, 2, 1, puntos=[(1.414, C4, '√2')]) + T(425, 170, 'cada punto, un real', MU, 12, 'middle', True)
    return lienzo(520, 205, s, 'Conjuntos de números y la recta real')


def _t2():
    s = cadena(20, 30, [('2⁵ = 32', AC), ('⁵√32 = 2', C6), ('log₂ 32 = 5', C4)], None, 140, 50, 30, 16)
    s += T(260, 112, 'tres preguntas sobre la misma igualdad', MU, 13, 'middle', True)
    s += lineas(260, 140, ['¿cuánto da?   ·   ¿qué base?   ·   ¿qué exponente?'], FG, 13)
    s += T(260, 178, 'Escala Richter: cada grado ×10 → logaritmo en base 10', C3, 13, 'middle', True)
    return lienzo(520, 195, s, 'Potencia, raíz y logaritmo')


def _t3():
    s = T(130, 40, 'x² − 5x + 6', FG, 20, 'middle', True) + flecha(130, 52, 130, 92, AC, 2.4) + T(140, 78, 'factorizar', AC, 12, 'start', True)
    s += T(130, 120, '(x − 2)(x − 3)', AC, 20, 'middle', True) + T(130, 160, 'raíces: x = 2 y x = 3', C6, 14, 'middle', True)
    s += ejes(290, 20, 210, 160) + fn_curva(300, 30, 190, 150, lambda t: t * t - 5 * t + 6, (0.5, 4.5), (-1, 3), C4)
    x2 = 300 + (2 - .5) / 4 * 190
    x3 = 300 + (3 - .5) / 4 * 190
    y0 = 30 + 150 - (0 + 1) / 4 * 150
    s += L(290, y0, 500, y0, MU, 1.2, '4 4') + C(x2, y0, 5, C6, C6) + C(x3, y0, 5, C6, C6) + T(x2 - 4, y0 + 22, '2', C6, 13) + T(x3 + 4, y0 + 22, '3', C6, 13)
    return lienzo(520, 200, s, 'Factorizar y raíces de un polinomio')


def _t4():
    s = T(130, 36, 'ax² + bx + c = 0', FG, 17, 'middle', True)
    s += T(130, 76, 'Δ = b² − 4ac', AC, 17, 'middle', True)
    for k, (t, c, f_) in enumerate([('Δ > 0: 2 soluciones', C6, lambda t: t * t - 1), ('Δ = 0: 1 solución', C3, lambda t: t * t), ('Δ < 0: ninguna', C4, lambda t: t * t + 1)]):
        x0 = 20 + k * 170
        s += L(x0, 156, x0 + 150, 156, MU, 1.4) + fn_curva(x0 + 20, 100, 110, 80, f_, (-1.5, 1.5), (-1.5, 3.5), c, w_=2.6)
        s += T(x0 + 75, 196, t, c, 12, 'middle', True)
    return lienzo(520, 205, s, 'El discriminante decide')


def _t5():
    s = ejes(20, 20, 230, 170)
    s += fn_curva(30, 20, 210, 170, lambda t: 6 - t, (0, 6), (0, 6), AC) + fn_curva(30, 20, 210, 170, lambda t: 2 * t - 3, (1.5, 4.5), (0, 6), C4)
    px, py = 30 + 3 / 6 * 210, 20 + 170 - 3 / 6 * 170
    s += C(px, py, 6, C6, C6) + T(px + 12, py - 8, '(3, 3)', C6, 14, 'start', True)
    s += lineas(390, 50, ['x + y = 6', '2x − y = 3'], FG, 16, 'middle', 26, True)
    s += caja(290, 110, 210, 70, 'Tipos', ['se cortan · paralelas · coinciden'], C3, 13)
    return lienzo(520, 205, s, 'Un sistema = dos rectas que se cortan')


def _t6():
    s = T(260, 30, '2x − 1 > 5   →   x > 3', FG, 18, 'middle', True)
    s += recta(60, 90, 400, 0, 6, 1)
    s += C(60 + 3 / 6 * 400, 90, 7, C6, 'var(--surface,#fff)', 1, 2.6) + L(60 + 3 / 6 * 400 + 8, 82, 480, 82, C6, 5)
    s += T(400, 70, '(3, +∞)', C6, 14, 'middle', True) + T(260, 150, 'punto hueco: el 3 no entra', MU, 13, 'middle', True)
    s += T(260, 180, 'al multiplicar por un negativo, el signo da la vuelta', C4, 13, 'middle', True)
    return lienzo(520, 195, s, 'Solución de una inecuación')


def _t7():
    s = ejes(20, 20, 300, 170, 't', 'y')
    s += curva([(30, 170), (90, 120), (140, 60), (180, 80), (240, 150), (300, 110)], AC)
    s += T(85, 104, 'crece', C6, 13, 'middle', True) + T(140, 46, 'máximo', C3, 13, 'middle', True) + T(205, 150, 'decrece', C4, 13, 'end', True) + T(244, 174, 'mínimo', C3, 13, 'middle', True)
    s += caja(350, 30, 150, 140, 'Familias', ['lineal: recta', 'cuadrática:', 'parábola', 'exponencial:', 'crece cada vez más'], C2, 12)
    return lienzo(520, 210, s, 'Leer la historia de una gráfica')


def _t8():
    s = grafico_barras(30, 30, 230, 140, [100, 110, 121, 133.1], ['hoy', '1 año', '2 años', '3 años'], [AC, C2, C6, C3], 140)
    s += T(150, 200, 'interés compuesto al 10 %', MU, 12, 'middle', True)
    s += caja(300, 30, 200, 70, 'Subir 10 %', ['× 1,10'], C6, 14) + caja(300, 110, 200, 70, 'Bajar 10 %', ['× 0,90'], C4, 14)
    return lienzo(520, 210, s, 'Porcentajes con índice de variación')


def _t9():
    s = PG([(40, 170), (260, 170), (260, 40)], AC, AC, .1) + R(244, 154, 16, 16, FG, 'none', 1, 0, 1.4)
    s += P('M84 170a44 44 0 0 0 -4 -17', C4, 2) + T(92, 160, 'α', C4, 16, 'start', True)
    s += T(150, 192, 'contiguo', C2, 13, 'middle', True) + T(274, 110, 'opuesto', C3, 13, 'start', True) + T(130, 92, 'hipotenusa', AC, 13, 'end', True)
    s += lineas(425, 60, ['sen α = opuesto / hip.', 'cos α = contiguo / hip.', 'tg α = opuesto / contiguo'], FG, 13, 'middle', 30, True)
    s += T(390, 170, 'altura de la torre: tg α × distancia', MU, 12, 'middle', True)
    return lienzo(520, 205, s, 'Razones trigonométricas')


def _t10():
    s = ejes(20, 20, 260, 170)
    s += C(60, 150, 5, FG, FG) + T(48, 172, 'A(1, 1)', FG, 13, 'start', True) + C(220, 70, 5, FG, FG) + T(226, 64, 'B(5, 3)', FG, 13, 'start', True)
    s += L(60, 150, 214, 73, AC, 3, flecha=True) + T(130, 100, 'AB = (4, 2)', AC, 14, 'end', True)
    s += caja(310, 30, 190, 140, 'Recta', ['punto + vector', 'pendiente m = 2/4', 'y − 1 = ½(x − 1)'], C4, 13)
    return lienzo(520, 205, s, 'Vectores y rectas en el plano')


def _t11():
    s = grafico_barras(30, 30, 260, 130, [2, 5, 8, 4, 1], ['4', '5', '6', '7', '8'], [C2] * 5, 8)
    xm = 30 + (5.9 - 3.5) / 5 * 260
    s += L(xm, 24, xm, 160, C5, 2.4, '6 4') + T(xm + 26, 60, 'media ≈ 5,9', C5, 12, 'start', True)
    s += T(160, 198, 'notas de una clase', MU, 12, 'middle', True)
    s += caja(320, 30, 180, 140, 'Resumir', ['media, mediana, moda', 'rango', 'desviación típica'], C3, 13)
    return lienzo(520, 210, s, 'Medidas de centralización y dispersión')


def _t12():
    s = C(40, 100, 6, FG, FG) + L(46, 96, 130, 50, AC, 2) + L(46, 104, 130, 150, C4, 2)
    s += T(88, 64, '1/2', AC, 13, 'middle', True) + T(88, 142, '1/2', C4, 13, 'middle', True) + etiqueta(150, 54, 'C', AC) + etiqueta(150, 154, 'X', C4)
    for yy, c in ((50, AC), (150, C4)):
        s += L(168, yy, 240, yy - 26, c, 1.6) + L(168, yy, 240, yy + 26, c, 1.6) + T(254, yy - 22, 'C', c, 13, 'start', True) + T(254, yy + 32, 'X', c, 13, 'start', True)
    s += T(150, 196, 'P(CC) = 1/2 · 1/2 = 1/4', FG, 14, 'middle', True)
    s += caja(310, 30, 190, 120, 'Laplace', ['casos favorables', '────────', 'casos posibles'], C6, 13)
    return lienzo(520, 210, s, 'Diagrama de árbol')


D = {
    1: ('Los números reales', _t1(), 'Los conjuntos van uno dentro de otro; los irracionales completan la recta.'),
    2: ('Tres operaciones hermanas', _t2(), 'Potencia, raíz y logaritmo responden tres preguntas distintas sobre la misma igualdad.'),
    3: ('Factorizar', _t3(), 'Las raíces del polinomio son los puntos donde su gráfica corta el eje x.'),
    4: ('Ecuación de segundo grado', _t4(), 'Según el signo de Δ, la parábola corta el eje dos veces, una o ninguna.'),
    5: ('Sistemas', _t5(), 'La solución del sistema es el punto donde se cortan las dos rectas.'),
    6: ('Inecuaciones', _t6(), 'La solución es un intervalo: se pinta en la recta.'),
    7: ('Funciones', _t7(), 'Crecimiento, máximos y mínimos se leen de izquierda a derecha.'),
    8: ('Porcentajes', _t8(), 'Con interés compuesto cada año se gana sobre lo ya ganado.'),
    9: ('Trigonometría', _t9(), 'Los cocientes entre lados solo dependen del ángulo α.'),
    10: ('Geometría analítica', _t10(), 'Un vector lleva de A a B; con un punto y un vector se escribe la recta.'),
    11: ('Estadística', _t11(), 'La media resume; la dispersión dice si los datos están juntos.'),
    12: ('Probabilidad', _t12(), 'En un árbol se multiplica a lo largo de cada rama.'),
}
