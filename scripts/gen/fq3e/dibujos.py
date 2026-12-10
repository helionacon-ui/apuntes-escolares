from dib import *
from fq4e.dibujos import D as D4


def _t1():
    s = regla(30, 50, 220, 10) + T(140, 110, '3 cm: número + unidad', AC, 14, 'middle', True)
    s += caja(280, 20, 220, 150, 'Sistema Internacional', ['longitud: metro (m)', 'masa: kilogramo (kg)', 'tiempo: segundo (s)', 'temperatura: kelvin (K)'], C3, 12)
    s += T(140, 160, 'cifras con sentido y error', MU, 12, 'middle', True)
    return lienzo(520, 190, s, 'Medir')


def _t2():
    s = ''
    for k, (t, c, dens) in enumerate([('sólido', C4, 0), ('líquido', C2, 1), ('gas', C6, 2)]):
        x = 30 + k * 160
        s += R(x, 30, 130, 110, c, c, .08, 6)
        for i in range(12):
            if dens == 0:
                px, py = x + 25 + (i % 4) * 26, 60 + (i // 4) * 26
            elif dens == 1:
                px, py = x + 20 + (i % 5) * 22 + (i // 5) * 6, 80 + (i // 5) * 20
            else:
                px, py = x + 18 + (i * 37) % 100, 44 + (i * 23) % 86
            s += C(px, py, 7, c, c, .5)
        s += T(x + 65, 162, t, c, 14, 'middle', True)
    s += T(260, 192, 'gases: al calentar, más presión o más volumen', MU, 12, 'middle', True)
    return lienzo(520, 205, s, 'Estados de la materia')


def _t9():
    s = R(40, 90, 80, 50, MU, GR, .3) + flecha(10, 115, 38, 115, AC, 3) + T(80, 166, 'mover', MU, 12, 'middle', True)
    s += P('M200 140q30 -60 60 0', C4, 3) + flecha(230, 50, 230, 82, AC, 3) + T(230, 166, 'deformar', MU, 12, 'middle', True)
    s += P('M330 70v60', FG, 2) + P('M330 130q10 6 0 12q-10 6 0 12q10 6 0 12', FG, 2) + R(318, 166, 24, 16, C2, C2, .4)
    s += T(400, 100, 'muelle:', C2, 13, 'start', True) + T(400, 120, 'F = k · Δx', C2, 14, 'start', True)
    s += T(260, 30, 'se mide en newtons (N)', FG, 13, 'middle', True)
    return lienzo(520, 195, s, 'Efectos de las fuerzas')


def _t10():
    s = P('M40 50H240V150H40Z', FG, 2.4) + pila(110, 137, 60, 26) + bombilla(240, 100, .6)
    s += flecha(60, 44, 120, 44, C4, 2, 'e⁻') + T(140, 186, 'los electrones circulan', MU, 12, 'middle', True)
    s += R(290, 40, 210, 110, C3, C3, .1, 12) + T(395, 92, 'V = I · R', C3, 24, 'middle', True) + T(395, 128, 'ley de Ohm', MU, 12, 'middle', True)
    return lienzo(520, 200, s, 'Circuito eléctrico')


D = {
    1: ('Medir', _t1(), 'Toda medida lleva número y unidad.'),
    2: ('Estados', _t2(), 'Lo que cambia es lo juntas que están y cuánto se mueven las partículas.'),
    3: D4[3],
    4: D4[1],
    5: D4[2],
    6: D4[5],
    7: D4[7],
    8: D4[8],
    9: ('Fuerzas', _t9(), 'Una fuerza mueve, frena o deforma; en un muelle, el alargamiento es proporcional.'),
    10: ('Electricidad', _t10(), 'Sin circuito cerrado no hay corriente.'),
    11: D4[9],
    12: D4[12],
}
