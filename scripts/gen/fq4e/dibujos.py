import math
from dib import *


def _t1():
    s = atomo(90, 100, 60, AC) + rotulo(90, 100, 190, 40, 'núcleo: p⁺ y n⁰', C4) + rotulo(150, 100, 190, 150, 'electrones e⁻', AC)
    s += ''.join(R(330 + i * 28, 40 + j * 28, 26, 26, COLS[i % 7], COLS[i % 7], .2, 2, 1.2) for i in range(6) for j in range(4) if not (j == 0 and 0 < i < 5))
    s += T(410, 170, 'grupos ↓ · periodos →', MU, 12, 'middle', True)
    return lienzo(520, 190, s, 'Átomo y tabla periódica')


def _t2():
    s = C(60, 70, 22, C4, C4, .2) + T(60, 75, 'Na', C4, 13, 'middle', True) + flecha(86, 60, 130, 60, MU, 2, 'e⁻') + C(156, 70, 26, C2, C2, .2) + T(156, 75, 'Cl', C2, 13, 'middle', True)
    s += T(108, 130, 'iónico: cede y gana', FG, 12, 'middle', True)
    s += C(250, 70, 22, C6, C6, .2) + C(280, 70, 22, C6, C6, .2) + C(265, 70, 4, FG, FG) + C(265, 80, 4, FG, FG) + T(265, 130, 'covalente: comparten', FG, 12, 'middle', True)
    s += ''.join(C(380 + (k % 4) * 28, 50 + (k // 4) * 28, 10, AM, AM, .35) for k in range(8)) + T(422, 130, 'metálico: mar de e⁻', FG, 12, 'middle', True)
    s += T(260, 175, 'NaCl · H₂O · CO₂ · Fe', MU, 14, 'middle', True)
    return lienzo(520, 190, s, 'Tipos de enlace')


def _t3():
    s = caja(20, 20, 200, 80, '1 mol', ['6,02·10²³ partículas'], AC, 14)
    s += T(120, 132, 'n = m / M', C4, 18, 'middle', True) + T(120, 160, '18 g de agua = 1 mol', MU, 13, 'middle', True)
    s += vaso(300, 40, 70, 110, .7, C2) + ''.join(C(318 + (k % 3) * 16, 110 + (k // 3) * 14, 3, C4, C4) for k in range(6))
    s += T(430, 70, 'c = n / V', C2, 16, 'middle', True) + T(430, 100, 'mol/L', MU, 13, 'middle', True)
    return lienzo(520, 190, s, 'El mol y la concentración')


def _t4():
    s = ''
    for k in range(4):
        x = 60 + k * 50
        s += C(x, 80, 13, FG, GR, .35) + T(x, 85, 'C', FG, 12, 'middle', True)
        if k:
            s += L(x - 37, 80, x - 13, 80, FG, 2.4)
        s += C(x, 44, 7, C2, C2, .3) + C(x, 116, 7, C2, C2, .3) + L(x, 51, x, 67, FG, 1.6) + L(x, 93, x, 109, FG, 1.6)
    s += C(27, 80, 7, C2, C2, .3) + C(243, 80, 7, C2, C2, .3) + T(135, 160, 'butano C₄H₁₀', FG, 14, 'middle', True)
    s += caja(290, 30, 210, 120, 'Grupos', ['alcanos: –C–C–', 'alcoholes: –OH', 'ácidos: –COOH'], C3, 13)
    return lienzo(520, 180, s, 'Cadenas de carbono')


def _t5():
    s = molecula(60, 80, [(0, 0, 12, C2, 'H'), (26, 0, 12, C2, 'H')], [(0, 1)]) + T(110, 86, '+', FG, 18) + molecula(135, 80, [(0, 0, 15, C4, 'O'), (26, 0, 15, C4, 'O')], [(0, 1)])
    s += flecha(184, 80, 234, 80, MU, 2.4) + molecula(260, 80, [(0, 0, 15, C4, 'O'), (-14, 18, 12, C2, 'H'), (14, 18, 12, C2, 'H')], [(0, 1), (0, 2)])
    s += T(260, 140, '2H₂ + O₂ → 2H₂O', FG, 16, 'middle', True) + T(260, 170, 'los átomos se reorganizan; la masa se conserva', MU, 12, 'middle', True)
    s += caja(350, 30, 150, 80, 'Más rápido', ['más T, más', 'superficie'], C6, 12)
    return lienzo(520, 185, s, 'Una reacción química')


def _t6():
    s = cadena(20, 40, [('g de A', C4), ('mol de A', AC), ('mol de B', C3), ('g de B', C6)], None, 100, 46, 26, 14)
    s += T(115, 112, '÷ M', MU, 12, 'middle', True) + T(240, 112, '× proporción', MU, 12, 'middle', True) + T(365, 112, '× M', MU, 12, 'middle', True)
    s += T(260, 160, 'la ecuación ajustada es la receta', FG, 13, 'middle', True)
    return lienzo(520, 180, s, 'Cálculos estequiométricos')


def _t7():
    cols = ['#e11d48', '#f97316', '#eab308', '#84cc16', '#22c55e', '#14b8a6', '#0ea5e9', '#2563eb', '#7c3aed']
    s = ''.join(R(30 + k * 50, 50, 50, 30, cols[k], cols[k], .7, 0, 0) for k in range(9))
    s += T(30, 100, '0', MU, 12, 'start') + T(255, 100, '7', MU, 12) + T(480, 100, '14', MU, 12, 'end')
    s += T(80, 36, 'limón', C4, 12, 'middle', True) + T(255, 36, 'agua 7', C6, 12, 'middle', True) + T(430, 36, 'lejía', AC, 12, 'middle', True)
    s += T(130, 140, 'ácido', C5, 14, 'middle', True) + T(255, 140, 'neutro', C6, 14, 'middle', True) + T(380, 140, 'básico', C2, 14, 'middle', True)
    s += T(255, 178, 'combustión: combustible + O₂ → CO₂ + H₂O', FG, 13, 'middle', True)
    return lienzo(520, 195, s, 'Escala de pH')


def _t8():
    s = ejes(20, 20, 220, 150, 't', 'x') + L(30, 160, 220, 50, AC, 3) + T(160, 70, 'MRU', AC, 14, 'middle', True)
    s += ejes(280, 20, 220, 150, 't', 'v') + L(290, 160, 480, 50, C4, 3) + T(420, 70, 'MRUA', C4, 14, 'middle', True)
    s += T(130, 205, 'x = x₀ + v·t', AC, 13, 'middle', True) + T(390, 205, 'v = v₀ + a·t', C4, 13, 'middle', True)
    return lienzo(520, 215, s, 'Gráficas del movimiento')


def _t9():
    s = esfera(80, 50, 14, C4) + flecha(80, 70, 80, 150, C5, 2.4, None) + T(100, 120, 'g = 9,8 m/s²', C5, 13, 'start', True)
    s += C(310, 100, 60, MU, 'none', 1, 2, '5 4') + C(370, 100, 8, AC, AC) + flecha(370, 100, 370, 40, C6, 2.4) + flecha(370, 100, 320, 100, C4, 2.4)
    s += T(390, 50, 'v', C6, 14, 'start', True) + T(330, 92, 'aₙ', C4, 13, 'middle', True)
    s += T(310, 190, 'noria: movimiento circular', MU, 12, 'middle', True) + T(440, 150, 'F = G·m·M / d²', FG, 13, 'middle', True)
    return lienzo(520, 205, s, 'Caída libre, giro y gravedad')


def _t10():
    s = R(60, 80, 70, 50, MU, GR, .3) + flecha(20, 105, 58, 105, AC, 3) + flecha(132, 105, 200, 105, C4, 3)
    s += T(40, 88, 'F', AC, 14, 'middle', True) + T(170, 88, 'a', C4, 14, 'middle', True) + T(110, 160, '2.ª: F = m·a', FG, 14, 'middle', True)
    s += persona(290, 60, C3, 1, 'lado') + R(320, 70, 12, 60, MU, MU, .5, 0) + flecha(316, 80, 300, 80, C6, 2) + flecha(336, 100, 352, 100, C3, 2)
    s += T(330, 160, '3.ª: acción y reacción', FG, 14, 'middle', True)
    s += T(450, 60, '1.ª: inercia', C2, 14, 'middle', True)
    return lienzo(520, 180, s, 'Leyes de Newton')


def _t11():
    s = R(20, 20, 200, 160, C2, C2, .12, 4) + ''.join(T(120, 52 + k * 36, f'{1 + k} atm a {k * 10} m', C2, 12, 'middle', True) for k in range(4))
    s += P('M250 180l30 -120h20l30 120z', MU, 2, GR, .3) + flecha(290, 40, 290, 60, C4, 2.4) + T(290, 30, 'P = F / S', C4, 14, 'middle', True)
    s += caja(370, 30, 130, 130, 'Arquímedes', ['empuje = peso', 'del fluido', 'desalojado'], C6, 12)
    return lienzo(520, 195, s, 'Presión en fluidos')


def _t12():
    s = cadena(20, 30, [('química', C4), ('cinética', AC), ('eléctrica', AM)], None, 110, 44, 30, 14) + T(220, 100, 'la energía se transforma, no se pierde', FG, 13, 'middle', True)
    s += termometro(50, 112, 64, .8, C4) + flecha(80, 150, 140, 150, C4, 2.4, 'calor') + termometro(160, 112, 64, .3, C2)
    s += caja(270, 120, 230, 70, 'Trabajo', ['W = F · d'], C3, 14)
    return lienzo(520, 210, s, 'Energía, trabajo y calor')


D = {
    1: ('El átomo', _t1(), 'Protones y neutrones en el núcleo; electrones alrededor. La tabla los ordena por Z.'),
    2: ('Enlaces', _t2(), 'Ceder, compartir o poner en común electrones.'),
    3: ('El mol', _t3(), 'Contamos átomos por moles y medimos disoluciones en mol/L.'),
    4: ('El carbono', _t4(), 'Cadenas de carbono con hidrógeno y grupos funcionales.'),
    5: ('Reacciones', _t5(), 'Se rompen y forman enlaces; los átomos son los mismos.'),
    6: ('Estequiometría', _t6(), 'Siempre se pasa por moles.'),
    7: ('Ácidos y bases', _t7(), 'pH < 7 ácido, 7 neutro, > 7 básico.'),
    8: ('Movimiento', _t8(), 'MRU: velocidad constante; MRUA: la velocidad cambia al mismo ritmo.'),
    9: ('Gravedad y giro', _t9(), 'Todo cae con la misma g si no hay aire.'),
    10: ('Fuerzas', _t10(), 'Más fuerza, más aceleración; y toda acción tiene su reacción.'),
    11: ('Presión', _t11(), 'Cada 10 m bajo el mar, una atmósfera más.'),
    12: ('Energía', _t12(), 'El calor pasa del cuerpo caliente al frío.'),
}
