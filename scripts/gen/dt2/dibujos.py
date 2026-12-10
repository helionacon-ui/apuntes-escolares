import math
from dib import *
from dt1.dibujos import D as D1


def _t1():
    s = C(90, 110, 55, AC, 'none', 1, 2.4) + C(230, 110, 45, C4, 'none', 1, 2.4)
    s += L(165, 30, 165, 200, C6, 2.6, '8 5') + T(170, 40, 'eje radical', C6, 12, 'start', True)
    s += caja(300, 30, 200, 150, 'Potencia', ['pot = d² − r²', 'eje radical: puntos', 'con igual potencia', 'centro radical:', 'corte de tres ejes'], C3, 12)
    return lienzo(520, 215, s, 'Eje radical')


def _t3():
    o = (60, 110)
    s = C(o[0], o[1], 4, FG, FG) + T(o[0], o[1] + 20, 'O', FG, 13)
    s += L(o[0], o[1], 260, 60, MU, 1.4) + C(130, 92.5, 5, AC, AC) + C(220, 70, 5, C4, C4)
    s += T(130, 84, 'P', AC, 13) + T(220, 62, "P′", C4, 13) + T(150, 170, 'OP · OP′ = k', AC, 15, 'middle', True)
    s += caja(290, 30, 210, 150, 'Inversión', ['P y P′ alineados con O', 'circunferencia por O', '→ recta', 'conserva ángulos'], C3, 12)
    return lienzo(520, 210, s, 'Inversión')


def _t4():
    s = L(20, 170, 270, 170, C6, 2.4) + T(24, 190, 'eje', C6, 12, 'start', True) + C(140, 30, 5, C5, C5) + T(148, 30, 'centro', C5, 12, 'start', True)
    s += PG([(70, 170), (120, 110), (180, 140)], AC, AC, .2, 2) + PG([(70, 170), (130, 80), (215, 125)], C4, 'none', 1, 2)
    s += L(140, 30, 130, 80, MU, 1, '3 3') + L(140, 30, 215, 125, MU, 1, '3 3')
    s += caja(300, 30, 200, 150, 'Homología', ['centro, eje y', 'recta límite', 'afinidad: centro', 'en el infinito'], C3, 12)
    return lienzo(520, 210, s, 'Homología')


def _t8():
    s = cubo(30, 60, 70, C2) + T(70, 190, 'hexaedro', C2, 12, 'middle', True)
    s += piramide3d(190, 160, 90, C4) + T(190, 190, 'tetraedro', C4, 12, 'middle', True)
    s += caja(300, 30, 200, 150, 'Poliedros regulares', ['tetraedro, hexaedro,', 'octaedro, dodecaedro,', 'icosaedro', 'sección: corte por', 'un plano'], C3, 12)
    return lienzo(520, 210, s, 'Poliedros')


def _t9():
    s = cono3d(60, 150, 34, 90, C4) + cilindro(150, 70, 32, 80, C2) + esfera(250, 115, 40, C3)
    s += T(60, 190, 'cono', C4, 12, 'middle', True) + T(150, 190, 'cilindro', C2, 12, 'middle', True) + T(250, 190, 'esfera', C3, 12, 'middle', True)
    s += caja(320, 30, 180, 150, 'Superficies', ['radiadas: cono y', 'cilindro', 'de revolución:', 'giran sobre un eje'], C6, 12)
    return lienzo(520, 210, s, 'Superficies')


D = {1: ('Potencia', _t1(), 'El eje radical reúne los puntos de igual potencia.'), 2: D1[5], 3: ('Inversión', _t3(), 'Cada punto tiene su inverso en la misma recta.'),
     4: ('Homología', _t4(), 'Una figura y su homóloga se corresponden desde un centro.'), 5: D1[6], 6: D1[8], 7: D1[7],
     8: ('Poliedros', _t8(), 'Cinco poliedros regulares.'), 9: ('Superficies', _t9(), 'Cono, cilindro y esfera.'), 10: D1[9], 11: D1[10], 12: D1[11]}
