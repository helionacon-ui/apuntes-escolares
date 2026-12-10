import math
from dib import *
from fq2e.dibujos import D as F2


def _t1():
    s = C(110, 110, 40, C2, C2, .3, 2.4) + T(110, 115, 'M', C2, 15, 'middle', True)
    for k in range(8):
        a = k * math.pi / 4
        s += L(110 + 95 * math.cos(a), 110 + 95 * math.sin(a), 110 + 48 * math.cos(a), 110 + 48 * math.sin(a), AC, 2, flecha=True)
    s += caja(250, 30, 250, 150, 'Gravitación', ['F = G · M · m / r²', 'g = G · M / r²', 'el campo apunta', 'hacia la masa'], C3, 12)
    return lienzo(520, 220, s, 'Campo gravitatorio')


def _t2():
    s = C(100, 110, 36, C2, C2, .3, 2.4) + C(100, 110, 80, MU, 'none', 1, 1.6, '5 4') + C(180, 110, 7, C4, C4)
    s += L(180, 110, 180, 50, C6, 2.4, flecha=True) + T(186, 60, 'v', C6, 14, 'start', True) + L(180, 110, 140, 110, C5, 2.4, flecha=True) + T(150, 102, 'F', C5, 13, 'middle', True)
    s += caja(250, 30, 250, 150, 'Satélites', ['v orbital = √(G·M / r)', 'Ep = −G·M·m / r', 'v escape = √(2·G·M / R)', 'geoestacionario: 24 h'], C3, 12)
    return lienzo(520, 220, s, 'Satélite en órbita')


def _t3():
    s = C(80, 110, 22, C5, C5, .3, 2.4) + T(80, 117, '+', C5, 22, 'middle', True) + C(220, 110, 22, C2, C2, .3, 2.4) + T(220, 117, '−', C2, 22, 'middle', True)
    for dy in (-50, -25, 0, 25, 50):
        s += P(f'M102 110 Q150 {110 + dy * 2.4} 198 110', AC, 1.6)
    s += L(140, 110, 160, 110, AC, 2, flecha=True)
    s += caja(270, 30, 230, 150, 'Campo eléctrico', ['F = k · q · q′ / r²', 'E = F / q', 'líneas: salen de +', 'y entran en −'], C3, 12)
    return lienzo(520, 220, s, 'Líneas de campo')


def _t4():
    s = ''
    for i in range(4):
        for j in range(5):
            s += C(40 + j * 45, 40 + i * 40, 2.5, MU, MU) + C(40 + j * 45, 40 + i * 40, 7, MU, 'none', 1, 1.2)
    s += C(110, 120, 8, C5, C5) + L(110, 120, 180, 120, C6, 2.6, flecha=True) + T(180, 112, 'v', C6, 14, 'start', True)
    s += L(110, 120, 110, 178, C5, 2.6, flecha=True) + T(118, 176, 'F', C5, 14, 'start', True)
    s += T(130, 205, 'B sale del papel (⊙), carga +', MU, 12, 'middle', True)
    s += caja(270, 30, 230, 150, 'Lorentz', ['F = q · v × B', 'perpendicular a v', 'trayectoria circular', 'r = m·v / (q·B)'], C3, 12)
    return lienzo(520, 220, s, 'Carga en un campo magnético')


def _t5():
    s = iman(60, 90, 1) + flecha(130, 105, 170, 105, AC, 2.4)
    for k in range(4):
        s += E(200 + k * 14, 105, 10, 40, C4, 'none', 1, 2.4)
    s += L(242, 70, 260, 50, C4, 2) + L(242, 140, 260, 160, C4, 2) + C(270, 105, 16, FG, 'none', 1, 2) + T(270, 110, 'A', FG, 13, 'middle', True)
    s += L(260, 50, 270, 89, FG, 1.6) + L(260, 160, 270, 121, FG, 1.6)
    s += caja(310, 30, 190, 150, 'Faraday-Lenz', ['ε = −dΦ / dt', 'si el flujo cambia,', 'aparece corriente', 'alternador'], C3, 12)
    return lienzo(520, 200, s, 'Inducción')


def _t6():
    s = L(40, 30, 40, 190, FG, 3) + P('M40 110 ' + ' '.join(f'L{60 + k * 10} {110 + (12 if k % 2 else -12)}' for k in range(8)) + ' L150 110', C4, 2.2)
    s += R(150, 92, 40, 36, AC, AC, .3, 4, 2)
    s += fn_curva(220, 40, 160, 140, lambda t: math.sin(t), (0, 4 * math.pi), (-1.2, 1.2), C2)
    s += L(220, 110, 380, 110, MU, 1)
    s += caja(390, 30, 120, 150, 'MAS', ['x = A sen(ωt + φ)', 'T = 2π √(m/k)'], C3, 11)
    return lienzo(520, 210, s, 'Movimiento armónico simple')


def _t8():
    s = L(20, 110, 280, 110, C2, 2) + T(270, 100, 'aire', MU, 12, 'end') + T(270, 130, 'agua', C2, 12, 'end') + R(20, 110, 260, 90, C2, C2, .12, 0, 0)
    s += L(150, 30, 150, 190, MU, 1.2, '4 4')
    s += L(80, 40, 150, 110, AM, 3, flecha=True) + L(150, 110, 190, 190, AM, 3, flecha=True)
    s += T(130, 70, 'i', FG, 14) + T(172, 160, 'r', FG, 14)
    s += caja(300, 30, 200, 150, 'Snell', ['n₁ sen i = n₂ sen r', 'al entrar en el agua,', 'la luz se acerca', 'a la normal'], C3, 12)
    return lienzo(520, 210, s, 'Refracción')


def _t9():
    s = L(20, 110, 300, 110, MU, 1.4) + E(150, 110, 10, 70, C2, C2, .25, 2.4)
    s += L(40, 110, 40, 70, AC, 3, flecha=True) + L(40, 70, 150, 70, AM, 2) + L(150, 70, 280, 160, AM, 2) + L(40, 70, 280, 160, AM, 2)
    s += L(280, 110, 280, 160, C5, 3, flecha=True) + C(95, 110, 3, FG, FG) + C(205, 110, 3, FG, FG) + T(95, 128, 'F', FG, 12) + T(205, 128, "F′", FG, 12)
    s += T(200, 196, 'imagen real, invertida', C5, 12, 'middle', True)
    s += caja(320, 30, 180, 150, 'Lentes', ['1/s′ − 1/s = 1/f′', 'P = 1/f′ (dioptrías)', 'miopía: divergente', 'hipermetropía: convergente'], C3, 11)
    return lienzo(520, 210, s, 'Lente convergente')


def _t10():
    s = T(130, 50, 'Δt = γ · Δt₀', AC, 18, 'middle', True) + T(130, 90, 'L = L₀ / γ', C4, 18, 'middle', True) + T(130, 130, 'E = m · c²', C5, 18, 'middle', True)
    s += T(130, 175, 'nada viaja más rápido que la luz', MU, 12, 'middle', True)
    s += caja(270, 30, 230, 150, 'Einstein (1905)', ['las leyes físicas son', 'iguales en todo sistema', 'inercial', 'c es la misma para todos'], C3, 12)
    return lienzo(520, 200, s, 'Relatividad especial')


def _t11():
    s = R(40, 110, 140, 60, MU, GR, .4, 4, 2) + T(110, 190, 'metal', MU, 12, 'middle', True)
    s += P('M60 30 ' + ' '.join(f'L{60 + k * 6} {30 + k * 8 + (6 if k % 2 else -6)}' for k in range(10)) , C3, 2.2) + T(40, 30, 'luz', C3, 13, 'middle', True)
    s += C(150, 100, 6, C2, C2) + L(150, 100, 200, 50, C2, 2.2, flecha=True) + T(206, 48, 'e⁻', C2, 13, 'start', True)
    s += caja(260, 30, 240, 150, 'Cuántica', ['E = h · f (fotón)', 'efecto fotoeléctrico', 'dualidad onda-partícula', 'λ = h / p (De Broglie)'], C3, 12)
    return lienzo(520, 210, s, 'Efecto fotoeléctrico')


def _t12():
    s = ''
    import random
    random.seed(2)
    for k in range(14):
        c = C5 if k % 2 else C2
        a, r = random.uniform(0, 6.28), 26 * math.sqrt(random.random())
        s += C(80 + r * math.cos(a), 110 + r * math.sin(a), 9, c, c, .6)
    s += flecha(120, 90, 200, 50, C4, 2.4, 'α', 0, 13) + flecha(120, 110, 200, 110, C6, 2.4, 'β', 0, 13) + flecha(120, 130, 200, 170, AM, 2.4, 'γ', 0, 13, 1)
    s += caja(260, 30, 240, 150, 'Núcleo', ['protones y neutrones', 'N = N₀ · e^(−λt)', 'fisión y fusión', 'quarks y leptones'], C3, 12)
    return lienzo(520, 210, s, 'Radiactividad')


D = {1: ('Gravitación', _t1(), 'El campo gravitatorio apunta hacia la masa.'), 2: ('Satélites', _t2(), 'La gravedad hace de fuerza central.'),
     3: ('Campo eléctrico', _t3(), 'Las líneas van de la carga positiva a la negativa.'), 4: ('Magnetismo', _t4(), 'La fuerza es perpendicular a la velocidad.'),
     5: ('Inducción', _t5(), 'Mover un imán cerca de una bobina genera corriente.'), 6: ('MAS', _t6(), 'Un muelle oscila siguiendo un seno.'),
     7: F2[10], 8: ('Refracción', _t8(), 'La luz cambia de dirección al cambiar de medio.'), 9: ('Lentes', _t9(), 'Tres rayos bastan para encontrar la imagen.'),
     10: ('Relatividad', _t10(), 'El tiempo y el espacio dependen del observador.'), 11: ('Cuántica', _t11(), 'La luz arranca electrones de un metal.'),
     12: ('Núcleo', _t12(), 'Tres tipos de radiación: alfa, beta y gamma.')}
