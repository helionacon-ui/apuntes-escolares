import math
from dib import *
from tec4e.dibujos import D as T4


def _t2():
    s = ejes(60, 20, 240, 170, 'deformación', 'tensión')
    s += P('M70 180 L130 80 C150 70 170 66 200 62 C230 60 250 70 270 100', AC, 3)
    s += C(130, 80, 5, C5, C5) + T(124, 76, 'límite elástico', C5, 12, 'end', True) + C(270, 100, 5, FG, FG) + T(276, 104, 'rotura', FG, 12, 'start', True)
    s += T(110, 150, 'zona elástica', C2, 11, 'start', True)
    s += caja(340, 30, 160, 150, 'Ensayos', ['tracción', 'dureza (Brinell)', 'resiliencia (Charpy)', 'σ = F / S'], C3, 12)
    return lienzo(520, 215, s, 'Ensayo de tracción')


def _t3():
    s = ejes(60, 20, 240, 170, '% B', 'T')
    s += P('M70 50 C140 80 200 130 290 150', C5, 2.6) + P('M70 50 C120 110 200 150 290 150', C2, 2.6)
    s += T(110, 40, 'líquido', C5, 12, 'start', True) + T(230, 175, 'sólido', C2, 12, 'middle', True)
    s += caja(320, 30, 180, 150, 'Tratamientos', ['temple: duro', 'revenido: menos frágil', 'recocido: blando', 'cementación'], C3, 12)
    return lienzo(520, 215, s, 'Diagrama de fases')


def _t4():
    s = L(40, 80, 280, 80, FG, 6) + PG([(40, 80), (30, 100), (50, 100)], MU, MU, .5) + PG([(280, 80), (270, 100), (290, 100)], MU, MU, .5)
    s += L(160, 30, 160, 74, C5, 2.6, flecha=True) + T(168, 36, 'F', C5, 14, 'start', True)
    s += P('M40 130 L160 180 L280 130', C4, 2.6) + L(40, 130, 280, 130, MU, 1) + T(160, 200, 'momento flector (máximo en el centro)', C4, 11, 'middle', True)
    s += caja(320, 30, 180, 150, 'Estructuras', ['vigas y apoyos', 'cortante V', 'flector M', 'M máx = F·L/4'], C3, 12)
    return lienzo(520, 215, s, 'Viga apoyada')


def _t5():
    s = R(40, 30, 220, 40, C5, C5, .2, 6, 2) + T(150, 55, 'foco caliente', C5, 13, 'middle', True)
    s += C(150, 115, 26, GR, GR, .3, 2) + T(150, 120, 'motor', FG, 12, 'middle', True)
    s += R(40, 160, 220, 40, C2, C2, .2, 6, 2) + T(150, 185, 'foco frío', C2, 13, 'middle', True)
    s += L(150, 70, 150, 89, C5, 2.4, flecha=True) + L(150, 141, 150, 160, C2, 2.4, flecha=True) + L(176, 115, 240, 115, C6, 2.4, flecha=True) + T(244, 120, 'W', C6, 14, 'start', True)
    s += caja(300, 30, 200, 150, 'Rendimiento', ['η = W / Q₁', 'Carnot:', 'η = 1 − T₂ / T₁', 'nunca llega al 100 %'], C3, 12)
    return lienzo(520, 215, s, 'Máquina térmica')


def _t6():
    s = cadena(20, 40, [('admisión', C2), ('compresión', C4), ('explosión', C5), ('escape', GR)], None, 105, 50, 22, 13)
    s += T(260, 130, 'motor de cuatro tiempos', AC, 14, 'middle', True) + T(260, 158, 'gasolina: bujía · diésel: autoignición', MU, 12, 'middle', True)
    return lienzo(520, 180, s, 'Ciclo de cuatro tiempos')


def _t7():
    s = R(40, 160, 220, 40, C5, C5, .2, 6, 2) + T(150, 185, 'exterior (calor)', C5, 13, 'middle', True)
    s += C(150, 115, 26, GR, GR, .3, 2) + T(150, 120, 'compresor', FG, 11, 'middle', True)
    s += R(40, 30, 220, 40, C2, C2, .2, 6, 2) + T(150, 55, 'interior (frío)', C2, 13, 'middle', True)
    s += L(150, 70, 150, 89, C2, 2.4, flecha=True) + L(150, 141, 150, 160, C5, 2.4, flecha=True)
    s += caja(300, 30, 200, 150, 'Frigorífica', ['saca calor de dentro', 'COP = Q / W', 'bomba de calor:', 'calienta la casa'], C3, 12)
    return lienzo(520, 215, s, 'Máquina frigorífica')


def _t8():
    s = R(40, 80, 200, 50, FG, 'none', 1, 4, 2.4) + R(110, 84, 12, 42, C2, C2, .6, 2, 1) + L(122, 105, 280, 105, FG, 4)
    s += flecha(60, 150, 100, 150, C2, 2.4) + T(80, 172, 'aire', C2, 12, 'middle', True) + T(140, 70, 'cilindro', MU, 12, 'middle', True)
    s += caja(300, 30, 200, 150, 'Neumática', ['F = p · S', 'compresor', 'válvulas 3/2, 5/2', 'hidráulica: aceite'], C3, 12)
    return lienzo(520, 200, s, 'Cilindro neumático')


def _t9():
    s = L(30, 110, 290, 110, MU, 1.2) + fn_curva(30, 40, 260, 140, lambda t: math.sin(t), (0, 4 * math.pi), (-1.2, 1.2), C2)
    s += fn_curva(30, 40, 260, 140, lambda t: .6 * math.sin(t - .8), (0, 4 * math.pi), (-1.2, 1.2), C5)
    s += T(40, 40, 'V', C2, 14, 'start', True) + T(40, 190, 'I (retrasada)', C5, 12, 'start', True)
    s += caja(310, 30, 190, 150, 'Alterna', ['50 Hz en Europa', 'Z = √(R² + X²)', 'P = V · I · cos φ', 'transformador'], C3, 12)
    return lienzo(520, 210, s, 'Corriente alterna')


def _t10():
    s = ''
    for k, (n, tabla, c) in enumerate([('AND', '1 si ambas son 1', C2), ('OR', '1 si alguna es 1', C4), ('NOT', 'invierte', C5)]):
        x = 20 + k * 165
        s += R(x, 40, 150, 70, c, c, .14, 10, 2) + T(x + 75, 72, n, c, 18, 'middle', True) + T(x + 75, 96, tabla, FG, 12, 'middle')
    s += T(260, 150, 'álgebra de Boole · tabla de verdad · Karnaugh', AC, 13, 'middle', True)
    return lienzo(520, 180, s, 'Puertas lógicas')


D = {1: T4[3], 2: ('Ensayos', _t2(), 'Primero se estira de forma elástica; después, se deforma y se rompe.'), 3: ('Fases', _t3(), 'El diagrama dice si la aleación es sólida o líquida.'),
     4: ('Vigas', _t4(), 'El flector es máximo donde carga la fuerza.'), 5: ('Termodinámica', _t5(), 'Parte del calor se convierte en trabajo.'),
     6: ('Motores', _t6(), 'Cuatro tiempos en dos vueltas del cigüeñal.'), 7: ('Frío', _t7(), 'Se lleva calor de dentro afuera gastando trabajo.'),
     8: ('Neumática', _t8(), 'El aire a presión mueve el émbolo.'), 9: ('Alterna', _t9(), 'Tensión e intensidad pueden ir desfasadas.'),
     10: ('Digital', _t10(), 'Tres puertas básicas para construir circuitos.'), 11: T4[8], 12: T4[12]}
