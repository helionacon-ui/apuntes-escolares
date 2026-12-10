import math
from dib import *
from fq4e.dibujos import D as F4


def _perfil(dh, ea_txt, titulo):
    s = ejes(60, 20, 250, 170, 'avance', 'energía')
    y0, y1 = 130, 130 + dh
    s += P(f'M70 {y0} L110 {y0} C150 {y0} 160 50 180 50 C200 50 210 {y1} 250 {y1} L300 {y1}', AC, 3)
    s += T(90, y0 - 8, 'reactivos', FG, 12, 'middle', True) + T(240, y1 + 18, 'productos', FG, 12, 'middle', True)
    s += L(120, y0, 120, 52, C5, 1.6, flecha=True) + T(114, 80, ea_txt, C5, 12, 'end', True)
    return s


def _t2():
    s = ''
    for i in range(4):
        for j in range(7):
            s += R(30 + j * 30, 40 + i * 30, 26, 26, C2, C2, .1 + .05 * (6 - j) + .05 * i, 3, 1)
    s += flecha(30, 170, 236, 170, C5, 2.6) + T(133, 192, 'aumenta la electronegatividad', C5, 11, 'middle', True) + flecha(250, 40, 250, 150, C4, 2.6)
    s += T(258, 100, 'radio', C4, 12, 'start', True)
    s += caja(310, 30, 190, 150, 'Propiedades', ['radio atómico', 'energía de ionización', 'afinidad electrónica', 'electronegatividad'], C3, 12)
    return lienzo(520, 210, s, 'Propiedades periódicas')


def _t4():
    s = _perfil(40, '', 'x') + L(305, 130, 305, 170, C6, 2.4, flecha=True) + T(300, 120, 'ΔH < 0', C6, 13, 'end', True)
    s += caja(320, 30, 180, 150, 'Termoquímica', ['exotérmica: ΔH < 0', 'endotérmica: ΔH > 0', 'Hess: ΔH se suma', 'por etapas'], C3, 12)
    return lienzo(520, 215, s, 'Reacción exotérmica')


def _t5():
    s = R(30, 60, 90, 90, C2, 'none', 1, 4, 2)
    for i in range(3):
        for j in range(3):
            s += C(50 + j * 25, 80 + i * 25, 7, C2, C2, .7)
    s += flecha(130, 105, 170, 105, AC, 2.4)
    import random
    random.seed(4)
    s += R(180, 60, 90, 90, C5, 'none', 1, 4, 2)
    for k in range(9):
        s += C(192 + random.uniform(0, 66), 72 + random.uniform(0, 66), 7, C5, C5, .7)
    s += T(150, 180, 'el desorden (S) tiende a crecer', AC, 13, 'middle', True)
    s += caja(300, 30, 200, 150, 'Espontaneidad', ['ΔG = ΔH − T·ΔS', 'ΔG < 0: espontánea', 'ΔG > 0: no espontánea'], C3, 12)
    return lienzo(520, 200, s, 'Entropía')


def _t6():
    s = _perfil(40, 'Eₐ', 'x') + P('M110 130 C150 130 160 95 180 95 C200 95 210 170 250 170', C6, 2.4, dash='6 4')
    s += T(180, 150, 'con catalizador', C6, 12, 'middle', True)
    s += caja(320, 30, 180, 150, 'Velocidad', ['v = k · [A]ᵐ · [B]ⁿ', 'sube con: temperatura,', 'concentración,', 'superficie, catalizador'], C3, 12)
    return lienzo(520, 215, s, 'Energía de activación')


def _t7():
    s = flecha(90, 85, 250, 85, C2, 2.6) + flecha(250, 115, 90, 115, C5, 2.6)
    s += T(80, 105, 'A + B', FG, 15, 'end', True) + T(260, 105, 'C + D', FG, 15, 'start', True)
    s += T(170, 150, 'v directa = v inversa', AC, 14, 'middle', True)
    s += caja(340, 30, 160, 150, 'Equilibrio', ['Kc = [C][D] / [A][B]', 'Le Chatelier:', 'el sistema se opone', 'al cambio'], C3, 12)
    return lienzo(520, 190, s, 'Equilibrio dinámico')


def _t8():
    s = vaso(50, 50, 100, 120, .7, C2) + R(60, 152, 80, 14, FG, MU, .6, 3, 1) + T(100, 196, 'precipitado', MU, 12, 'middle', True)
    s += caja(220, 30, 280, 150, 'Solubilidad', ['AgCl ⇌ Ag⁺ + Cl⁻', 'Kps = [Ag⁺][Cl⁻]', 'si Q > Kps, precipita', 'efecto del ion común'], C3, 12)
    return lienzo(520, 210, s, 'Precipitación')


def _t10():
    s = cadena(30, 40, [('oxidación|pierde e⁻', C5), ('reducción|gana e⁻', C2)], None, 170, 56, 60, 13)
    s += flecha(200, 115, 260, 115, AC, 2, 'e⁻', 0, 13)
    s += T(260, 165, 'el oxidante se reduce; el reductor se oxida', FG, 13, 'middle', True)
    return lienzo(520, 190, s, 'Reacciones redox')


def _t11():
    s = vaso(40, 80, 90, 100, .6, C2) + vaso(200, 80, 90, 100, .6, C5)
    s += R(75, 50, 18, 110, MU, GR, .7, 2, 1.6) + R(235, 50, 18, 110, C4, C4, .5, 2, 1.6) + T(84, 40, 'Zn (−)', FG, 12, 'middle', True) + T(244, 40, 'Cu (+)', FG, 12, 'middle', True)
    s += P('M130 120 L130 100 L200 100 L200 120', MU, 4, 'none') + T(165, 70, 'puente salino', MU, 11, 'middle', True)
    s += flecha(90, 30, 240, 30, C6, 2, None, -14) + T(165, 14, 'e⁻', C6, 12, 'middle', True)
    s += caja(320, 30, 180, 150, 'Pila', ['ánodo: oxidación', 'cátodo: reducción', 'E = E(cát) − E(án)', 'electrólisis: al revés'], C3, 12)
    return lienzo(520, 210, s, 'Pila Daniell')


D = {1: F4[1], 2: ('Tabla periódica', _t2(), 'Las propiedades cambian de forma regular en la tabla.'), 3: F4[2],
     4: ('Entalpía', _t4(), 'En una reacción exotérmica los productos tienen menos energía.'), 5: ('Entropía', _t5(), 'El desorden tiende a aumentar.'),
     6: ('Cinética', _t6(), 'El catalizador baja la barrera de energía.'), 7: ('Equilibrio', _t7(), 'Las dos reacciones van a la misma velocidad.'),
     8: ('Solubilidad', _t8(), 'Cuando se supera Kps, aparece un sólido.'), 9: F4[7], 10: ('Redox', _t10(), 'Los electrones pasan del reductor al oxidante.'),
     11: ('Electroquímica', _t11(), 'Los electrones van del cinc al cobre por el cable.'), 12: F4[4]}
