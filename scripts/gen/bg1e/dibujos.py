from dib import *
from bg4e.dibujos import D as D4


def _t2():
    s = sol(50, 100, 34)
    for k, (r, c) in enumerate([(70, MU), (100, C4), (130, C2), (165, C5)]):
        s += E(50, 100, r, r * .45, MU, 'none', 1, 1, 0)
        s += C(50 + r, 100, 6 + (k == 2) * 2, c, c, .7)
    s += T(180, 84, 'Tierra', C2, 12, 'middle', True)
    s += caja(270, 20, 230, 150, 'Movimientos', ['rotación: 24 h', '(día y noche)', 'traslación: 365 días', '(estaciones)'], C3, 12)
    return lienzo(520, 200, s, 'El sistema solar')


def _t3():
    s = PG([(40, 140), (70, 80), (110, 70), (140, 130), (100, 160)], C3, C3, .25) + T(90, 186, 'mineral: cristal', C3, 12, 'middle', True)
    s += R(180, 70, 100, 90, MU, GR, .3, 8) + ''.join(C(200 + (k % 4) * 22, 90 + (k // 4) * 22, 6, COLS[k % 5], COLS[k % 5], .6) for k in range(12)) + T(230, 186, 'roca: varios minerales', MU, 12, 'middle', True)
    s += caja(310, 20, 190, 150, 'Tipos de roca', ['magmáticas: granito', 'sedimentarias: caliza', 'metamórficas: mármol', 'en Cartagena: volcánicas'], C4, 12)
    return lienzo(520, 200, s, 'Minerales y rocas')


def _t4():
    s = ''
    for k, (t, c) in enumerate([('troposfera: el tiempo', C2), ('estratosfera: ozono', C6), ('mesosfera', C3), ('termosfera', C4)]):
        s += R(20, 150 - k * 34, 230, 34, c, c, .15 + k * .05, 0) + T(32, 172 - k * 34, t, c, 12, 'start', True)
    s += nube(330, 30, .8, GR, True) + flecha(380, 110, 440, 60, C2, 2, None) + gota(450, 120, 1.2) + T(400, 190, 'ciclo del agua', C2, 13, 'middle', True)
    return lienzo(520, 200, s, 'Atmósfera e hidrosfera')


def _t6():
    s = cadena(20, 30, [('Reino', AC), ('Filo', C2), ('Clase', C6), ('Orden', C3), ('Familia', C4), ('Género', C5), ('Especie', MU)], None, 62, 40, 10, 11)
    s += T(260, 110, 'Homo sapiens: género + especie', FG, 14, 'middle', True)
    s += T(260, 140, 'cinco reinos: animales · plantas · hongos · protoctistas · moneras', MU, 12, 'middle', True)
    return lienzo(520, 160, s, 'Clasificar seres vivos')


def _t7():
    s = R(30, 60, 100, 50, C6, C6, .15, 25) + T(80, 90, 'bacteria', C6, 13, 'middle', True)
    s += P('M200 110v-30M190 80h20a10 10 0 0 0 -20 0', C4, 3) + P('M175 80q25 -40 50 0z', C4, 2, C4, .3) + T(200, 140, 'hongo', C4, 13, 'middle', True)
    s += poligono(300, 84, 22, 6, C5) + ''.join(L(300, 84, 300 + 32 * __import__('math').cos(a), 84 + 32 * __import__('math').sin(a), C5, 1.6) for a in (0, 1.05, 2.1, 3.14, 4.2, 5.25)) + T(300, 140, 'virus', C5, 13, 'middle', True)
    s += caja(360, 30, 140, 120, 'Útiles', ['yogur, pan', 'antibióticos', 'descomponer'], C3, 12)
    return lienzo(520, 170, s, 'Microorganismos')


def _t8():
    s = hoja(80, 120, 1.6) + sol(40, 40, 16) + flecha(60, 56, 82, 82, AM, 2)
    s += T(205, 60, 'CO₂ + agua + luz', C2, 12, 'start', True) + T(205, 86, '→ glucosa + O₂', C6, 12, 'start', True)
    s += caja(330, 20, 170, 150, 'Partes', ['raíz: absorbe', 'tallo: transporta', 'hoja: fotosíntesis', 'flor: reproduce'], C6, 12)
    return lienzo(520, 190, s, 'Fotosíntesis')


def _t9():
    s = P('M40 120q20 -40 40 0t40 0', C4, 3) + T(80, 150, 'gusano', C4, 12, 'middle', True)
    s += P('M150 120a30 20 0 0 1 60 0z', C3, 2.4, C3, .3) + T(180, 150, 'molusco', C3, 12, 'middle', True)
    s += C(260, 110, 14, C5, C5, .3) + ''.join(L(260, 110, 260 + dx, 110 + dy, C5, 2) for dx, dy in ((-24, -14), (24, -14), (-24, 14), (24, 14), (-26, 0), (26, 0))) + T(260, 150, 'artrópodo', C5, 12, 'middle', True)
    s += PG([(340, 90), (346, 106), (362, 106), (350, 116), (356, 132), (340, 122), (324, 132), (330, 116), (318, 106), (334, 106)], AM, AM, .4) + T(340, 150, 'equinodermo', AM, 12, 'middle', True)
    s += T(430, 110, 'Mar Menor:', C2, 12, 'middle', True) + T(430, 128, 'medusas', C2, 12, 'middle', True)
    return lienzo(520, 170, s, 'Invertebrados')


def _t10():
    s = pez(60, 70, 1.2) + T(60, 120, 'peces', C2, 12, 'middle', True)
    s += P('M150 80q20 -20 40 0t-20 20z', C6, 2, C6, .3) + T(170, 120, 'anfibios', C6, 12, 'middle', True)
    s += P('M230 80q30 -10 60 0', C4, 6) + T(260, 120, 'reptiles', C4, 12, 'middle', True)
    s += pajaro(340, 70, 2) + T(350, 120, 'aves', MU, 12, 'middle', True)
    s += persona(440, 40, AC, .8) + T(440, 120, 'mamíferos', AC, 12, 'middle', True)
    s += T(260, 160, 'todos tienen columna vertebral', FG, 13, 'middle', True)
    return lienzo(520, 175, s, 'Los cinco grupos de vertebrados')


D = {
    1: D4[1],
    2: ('El universo', _t2(), 'La Tierra gira sobre sí misma y alrededor del Sol.'),
    3: ('Rocas', _t3(), 'Una roca está formada por uno o varios minerales.'),
    4: ('Aire y agua', _t4(), 'El tiempo atmosférico ocurre en la capa más baja.'),
    5: D4[2],
    6: ('Clasificar', _t6(), 'De lo más general a lo más concreto.'),
    7: ('Microorganismos', _t7(), 'Muchos son útiles; algunos causan enfermedades.'),
    8: ('Las plantas', _t8(), 'Fabrican su alimento con la luz del Sol.'),
    9: ('Invertebrados', _t9(), 'La mayoría de los animales no tienen huesos.'),
    10: ('Vertebrados', _t10(), 'Peces, anfibios, reptiles, aves y mamíferos.'),
    11: D4[11],
    12: D4[12],
}
