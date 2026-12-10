from dib import *
from bg4e.dibujos import D as B4
from bg3e.dibujos import D as B3
from bg1e.dibujos import D as B1


def _t1():
    s = molecula(90, 100, [(0, 0, 26, C5, 'O'), (-40, 28, 16, C2, 'H'), (40, 28, 16, C2, 'H')], [(0, 1), (0, 2)])
    s += T(90, 170, 'H₂O: molécula polar', C5, 13, 'middle', True)
    s += caja(220, 20, 280, 170, 'Bioelementos', ['C, H, O, N, P, S: 99 %', 'agua: disolvente,', 'regula la temperatura', 'sales: pH y', 'presión osmótica'], C3, 12)
    return lienzo(520, 210, s, 'El agua')


def _t2():
    s = poligono(70, 80, 34, 6, C4) + poligono(130, 80, 34, 6, C4) + L(104, 80, 96, 80, C4, 3) + T(100, 140, 'glúcidos: energía', C4, 12, 'middle', True)
    s += C(60, 175, 12, C6, C6, .4) + P('M60 187 Q55 200 62 212 M66 187 Q72 200 66 212', C6, 2) + T(130, 200, 'lípido', C6, 12, 'middle', True)
    s += caja(220, 20, 280, 170, 'Biomoléculas', ['glucosa, sacarosa,', 'almidón, celulosa', 'grasas: reserva', 'fosfolípidos: membranas', 'esteroides: hormonas'], C3, 12)
    return lienzo(520, 225, s, 'Glúcidos y lípidos')


def _t3():
    s = ''
    for k in range(7):
        s += C(40 + k * 30, 60, 12, COLS[k % len(COLS)], COLS[k % len(COLS)], .5)
    s += T(130, 35, 'aminoácidos en cadena', FG, 12, 'middle', True)
    s += P('M40 130 C60 100 80 160 100 130 C120 100 140 160 160 130 C180 100 200 160 220 130', AC, 3) + T(130, 185, 'se pliegan: la forma da la función', AC, 12, 'middle', True)
    s += caja(260, 20, 240, 170, 'Proteínas', ['enzimas: aceleran', 'reacciones', 'llave y cerradura', 'vitaminas: en', 'pequeñas cantidades'], C3, 12)
    return lienzo(520, 210, s, 'Proteínas')


def _t7():
    s = cadena(20, 30, [('glucosa', C4), ('glucólisis', C2), ('Krebs', C6), ('cadena|respiratoria', C3)], None, 105, 52, 22, 13)
    s += caja(20, 110, 230, 80, 'Respiración', ['con O₂ · mitocondria', 'mucho ATP'], C2, 12) + caja(270, 110, 230, 80, 'Fermentación', ['sin O₂ · láctica o alcohólica', 'poco ATP'], C5, 12)
    return lienzo(520, 210, s, 'Catabolismo')


def _t8():
    s = sol(50, 50, 22, AM) + hoja(140, 110, 1.4, C6)
    s += T(260, 40, '6 CO₂ + 6 H₂O + luz', FG, 13, 'middle', True) + T(260, 64, '→ C₆H₁₂O₆ + 6 O₂', C6, 13, 'middle', True)
    s += caja(330, 90, 170, 100, 'Fotosíntesis', ['fase luminosa: tilacoides', 'ciclo de Calvin:', 'estroma'], C3, 11)
    return lienzo(520, 210, s, 'Anabolismo')


def _t9():
    s = cadena(30, 50, [('ADN', C2), ('ARN', C4), ('proteína', C6)], None, 120, 54, 60, 15)
    s += T(150, 130, 'transcripción', C4, 12, 'middle', True) + T(330, 130, 'traducción', C6, 12, 'middle', True)
    s += T(90, 38, 'se copia: replicación', C2, 12, 'middle', True)
    s += T(260, 175, 'codón: 3 bases → 1 aminoácido', AC, 13, 'middle', True)
    return lienzo(520, 195, s, 'Del gen a la proteína')


D = {1: ('Agua', _t1(), 'El agua es polar: por eso disuelve tantas sustancias.'), 2: ('Glúcidos y lípidos', _t2(), 'Energía, reserva y membranas.'),
     3: ('Proteínas', _t3(), 'Una cadena de aminoácidos que se pliega.'), 4: B4[4], 5: B4[2], 6: B4[3],
     7: ('Respiración', _t7(), 'De la glucosa al ATP.'), 8: ('Fotosíntesis', _t8(), 'La luz se convierte en energía química.'),
     9: ('Expresión génica', _t9(), 'El ADN se copia en ARN y se traduce a proteína.'), 10: B4[7], 11: B1[7], 12: B3[10]}
