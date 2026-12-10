from dib import *
from eco4e.dibujos import D as E4


def _t2():
    s = C(130, 110, 38, AC, AC, .2, 2.4) + T(130, 115, 'empresa', AC, 13, 'middle', True) + C(130, 110, 90, MU, 'none', 1, 1.6, '5 4')
    for k, (t, x, y) in enumerate([('competidores', 130, 18), ('clientes', 40, 110), ('proveedores', 220, 110), ('leyes', 130, 205)]):
        s += T(x, y, t, C4, 12, 'middle', True)
    s += caja(270, 20, 230, 180, 'Estrategia', ['DAFO: debilidades,', 'amenazas, fortalezas,', 'oportunidades', 'RSC: cuidar a personas', 'y entorno'], C3, 12)
    return lienzo(520, 220, s, 'El entorno')


def _t3():
    s = mapa_esp(30, 30, 1, C2, True)
    s += caja(270, 20, 230, 170, 'Localizar y crecer', ['cerca de clientes,', 'materias primas o puerto', 'crecimiento interno', 'o externo (fusiones)', 'pymes y multinacionales'], C3, 12)
    return lienzo(520, 210, s, 'Localización')


def _t6():
    s = C(90, 110, 60, C2, C2, .2, 2) + C(170, 110, 60, C5, C5, .2, 2)
    s += T(70, 110, 'lo que', C2, 12, 'middle', True) + T(70, 126, 'ofreces', C2, 12, 'middle', True) + T(190, 110, 'lo que', C5, 12, 'middle', True) + T(190, 126, 'necesitan', C5, 12, 'middle', True)
    s += T(130, 200, 'el encaje', AC, 13, 'middle', True)
    s += caja(270, 20, 230, 170, 'Propuesta de valor', ['qué problema resuelves', 'segmento de clientes', 'tamaño del mercado', 'competencia'], C3, 12)
    return lienzo(520, 215, s, 'Propuesta de valor')


def _t7():
    s = ''
    for k, (p, t, c) in enumerate([('producto', 'qué vendes', C2), ('precio', 'cuánto', C4), ('distribución', 'dónde', C6), ('promoción', 'cómo lo cuentas', C5)]):
        x, y = 20 + (k % 2) * 180, 30 + (k // 2) * 85
        s += R(x, y, 165, 70, c, c, .14, 10, 2) + T(x + 82, y + 32, p, c, 15, 'middle', True) + T(x + 82, y + 54, t, FG, 12, 'middle')
    s += caja(390, 30, 110, 155, 'Las 4 P', ['marketing', 'mix'], C3, 13)
    return lienzo(520, 205, s, 'Marketing mix')


def _t8():
    s = R(110, 20, 100, 36, AC, AC, .2, 6, 2) + T(160, 43, 'dirección', AC, 13, 'middle', True)
    for k, t in enumerate(['producción', 'comercial', 'finanzas']):
        x = 20 + k * 100
        s += L(160, 56, x + 45, 100, MU, 1.6) + R(x, 100, 90, 34, C2, C2, .15, 6, 2) + T(x + 45, 122, t, C2, 12, 'middle', True)
    s += T(160, 175, 'organigrama', MU, 12, 'middle', True)
    s += caja(330, 20, 170, 170, 'Personas', ['selección', 'formación', 'motivación', 'contrato y nómina'], C3, 12)
    return lienzo(520, 210, s, 'Organización')


def _t9():
    s = ejes(50, 20, 250, 170, 'unidades', '€')
    s += L(60, 130, 290, 70, C5, 3) + L(60, 180, 290, 40, C6, 3) + L(60, 130, 290, 130, MU, 1.4, '5 4')
    qx = 60 + (50 / (140 / 230 - 60 / 230)) * 1
    s += C(203, 93, 6, AC, AC) + L(203, 93, 203, 180, AC, 1.2, '4 4') + T(203, 200, 'umbral', AC, 12, 'middle', True)
    s += T(292, 66, 'costes', C5, 12, 'end', True) + T(292, 36, 'ingresos', C6, 12, 'end', True) + T(70, 146, 'costes fijos', MU, 11, 'start')
    s += caja(320, 30, 180, 150, 'Umbral', ['Q* = CF / (p − cv)', 'a partir de ahí,', 'hay beneficios'], C3, 12)
    return lienzo(520, 215, s, 'Umbral de rentabilidad')


def _t10():
    s = grafico_barras(30, 40, 220, 120, [100, 40, 45, 50], ['pago', 'cobro 1', 'cobro 2', 'cobro 3'], [C5, C6, C6, C6], 110)
    s += caja(280, 30, 220, 150, 'Inversión', ['VAN > 0: interesa', 'TIR: rentabilidad', 'financiación propia', 'o ajena (préstamo)'], C3, 12)
    return lienzo(520, 200, s, 'Flujos de caja (ejemplo)')


def _t11():
    s = R(30, 30, 110, 160, C2, C2, .14, 6, 2) + T(85, 55, 'ACTIVO', C2, 14, 'middle', True) + lineas(85, 85, ['no corriente', 'corriente'], FG, 12, 'middle', 30)
    s += R(150, 30, 110, 70, C5, C5, .14, 6, 2) + T(205, 55, 'PATRIMONIO', C5, 12, 'middle', True) + T(205, 80, 'NETO', C5, 12, 'middle', True)
    s += R(150, 110, 110, 80, C4, C4, .14, 6, 2) + T(205, 140, 'PASIVO', C4, 14, 'middle', True) + T(205, 165, 'deudas', FG, 12, 'middle')
    s += caja(290, 30, 210, 160, 'Cuentas', ['activo = PN + pasivo', 'cuenta de resultados:', 'ingresos − gastos', '= beneficio'], C3, 12)
    return lienzo(520, 210, s, 'El balance')


def _t12():
    s = R(30, 40, 110, 140, C2, C2, .14, 6, 2) + T(85, 115, 'AC', C2, 16, 'middle', True)
    s += R(150, 80, 110, 100, C4, C4, .14, 6, 2) + T(205, 135, 'PC', C4, 16, 'middle', True)
    s += L(150, 40, 150, 80, C6, 3) + T(160, 64, 'FM > 0', C6, 13, 'start', True)
    s += caja(290, 30, 210, 160, 'Ratios', ['fondo de maniobra:', 'AC − PC', 'liquidez = AC / PC', 'ROE = beneficio / PN'], C3, 12)
    return lienzo(520, 210, s, 'Fondo de maniobra')


D = {1: E4[4], 2: ('Entorno', _t2(), 'La empresa vive rodeada de clientes, competidores y leyes.'), 3: ('Localización', _t3(), 'Dónde instalarse y cómo crecer.'),
     4: E4[1], 5: E4[10], 6: ('Valor', _t6(), 'Lo que ofreces debe encajar con lo que necesitan.'), 7: ('Marketing', _t7(), 'Cuatro decisiones de marketing.'),
     8: ('Organización', _t8(), 'Departamentos y personas.'), 9: ('Umbral', _t9(), 'Donde los ingresos alcanzan a los costes.'), 10: ('Inversión', _t10(), 'Se invierte hoy para cobrar después.'),
     11: ('Balance', _t11(), 'Lo que se tiene y de dónde sale.'), 12: ('Ratios', _t12(), 'Si el activo corriente supera al pasivo corriente, hay margen.')}
