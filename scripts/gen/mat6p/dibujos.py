from dib import *


def _t1():
    s = recta(30, 70, 460, -5, 5, 1, puntos=[(-1, C2, 'sótano −1'), (0, FG, ''), (3, C4, '3.ª planta')])
    cab = ['M', 'CM', 'DM', 'UM', 'C', 'D', 'U']
    cif = '1000000'
    for k, (c, d) in enumerate(zip(cab, cif)):
        col = COLS[k % 7]
        s += R(70 + k * 54, 130, 48, 26, col, col, .2, 5) + T(94 + k * 54, 149, c, col, 13, 'middle', True) + T(94 + k * 54, 186, d, FG, 26, 'middle', True)
    return lienzo(520, 205, s, 'Números negativos y el millón')


def _t2():
    s = R(40, 40, 200, 60, C5, C5, .1, 10) + T(140, 80, '2 + 3 × 4', FG, 26, 'middle', True)
    s += P('M120 100q30 30 60 0', C4, 2.4) + T(150, 140, 'primero × : 12', C4, 14, 'middle', True)
    s += T(150, 170, 'después + : 2 + 12 = 14', C6, 14, 'middle', True)
    s += lineas(390, 50, ['1.º paréntesis', '2.º potencias', '3.º × y :', '4.º + y −'], FG, 15, 'middle', 30, True)
    return lienzo(520, 200, s, 'Jerarquía de las operaciones')


def _t3():
    s = ''
    for k, (f, c) in enumerate(((1, 12), (2, 6), (3, 4))):
        x = 30 + k * 160
        for i in range(f):
            for j in range(c):
                s += R(x + j * 11, 40 + i * 14, 9, 12, AC, AC, .35, 1, 1)
        s += T(x + 66, 130, f'{f} × {c}', AC, 15, 'middle', True)
    s += T(260, 165, 'divisores de 12: 1, 2, 3, 4, 6, 12', FG, 15, 'middle', True)
    s += T(260, 195, '13 cromos solo en 1 × 13: el 13 es primo', C4, 14, 'middle', True)
    return lienzo(520, 210, s, 'Divisores de 12 en rectángulos')


def _t4():
    s = fraccion_barra(30, 40, 200, 34, 2, 1, C2) + T(250, 64, '1/2', C2, 18, 'start', True)
    s += fraccion_barra(30, 90, 200, 34, 4, 2, C3) + T(250, 114, '2/4', C3, 18, 'start', True)
    s += fraccion_barra(30, 140, 200, 34, 8, 4, C4) + T(250, 164, '4/8', C4, 18, 'start', True)
    s += T(400, 100, '1/2 = 2/4 = 4/8', FG, 20, 'middle', True) + T(400, 130, 'fracciones equivalentes', MU, 13, 'middle', True)
    return lienzo(520, 195, s, 'Fracciones equivalentes')


def _t5():
    s = ''
    cab = [('U', AC), (',', FG), ('d', C2), ('c', C6), ('m', C3)]
    for k, (c, col) in enumerate(cab):
        s += T(80 + k * 50, 50, c, col, 16, 'middle', True)
    for k, d in enumerate('2,35'):
        s += T(80 + k * 50, 100, d, FG, 34, 'middle', True)
    s += T(150, 150, '2 euros y 35 céntimos', MU, 14, 'middle', True)
    s += termometro(380, 30, 110, .7, C4, '36,8 °C')
    return lienzo(520, 175, s, 'Unidades, décimas y centésimas')


def _t6():
    s = ''.join(R(30 + (k % 10) * 20, 30 + (k // 10) * 16, 18, 14, C5 if k < 30 else LN, C5 if k < 30 else 'none', .5, 2, 1) for k in range(100))
    s += T(130, 210, '30 de cada 100 = 30 %', C5, 15, 'middle', True)
    s += R(300, 50, 170, 90, C4, C4, .12, 10) + T(385, 88, '−30 %', C4, 30, 'middle', True) + T(385, 124, '50 € → 35 €', FG, 16, 'middle', True)
    s += T(385, 180, '1 entrada 4 € → 5 entradas 20 €', MU, 13, 'middle', True)
    return lienzo(520, 220, s, 'Porcentaje como cuadrícula de 100')


def _t7():
    s = ''
    units = ['km', 'hm', 'dam', 'm', 'dm', 'cm', 'mm']
    for k, u in enumerate(units):
        x = 20 + k * 70
        s += R(x, 30 + k * 18, 62, 36, COLS[k % 7], COLS[k % 7], .2, 6) + T(x + 31, 54 + k * 18, u, COLS[k % 7], 16, 'middle', True)
    s += flecha(30, 190, 210, 190, C6, 2.4, '× 10 al bajar') + flecha(500, 195, 300, 195, C4, 2.4, ': 10 al subir')
    return lienzo(520, 210, s, 'Escalera de unidades de longitud')


def _t8():
    s = reloj(90, 100, 70, 3, 0) + P('M90 100L90 48A52 52 0 0 1 142 100z', C4, 1.6, C4, .2) + T(90, 200, '3:00 → ángulo recto (90°)', C4, 13, 'middle', True)
    s += L(250, 160, 400, 160, FG, 3) + L(250, 160, 360, 70, FG, 3) + P('M300 160A50 50 0 0 0 289 129', C6, 2.4) + T(320, 150, '40°', C6, 14, 'middle', True)
    s += T(440, 70, 'agudo < 90°', C6, 13, 'middle', True) + T(440, 100, 'recto = 90°', C4, 13, 'middle', True) + T(440, 130, 'obtuso > 90°', C3, 13, 'middle', True)
    return lienzo(520, 210, s, 'Ángulos en el reloj')


def _t9():
    s = C(110, 100, 70, AC, AC, .08) + L(110, 100, 180, 100, C4, 3) + T(145, 92, 'radio', C4, 13, 'middle', True)
    s += L(40, 100, 110, 100, C6, 3, '6 4') + T(75, 120, '', FG) + T(110, 192, 'diámetro = 2 × radio', C6, 13, 'middle', True) + C(110, 100, 4, FG, FG)
    s += poligono(330, 100, 50, 6, C3) + T(330, 180, 'hexágono', C3, 13, 'middle', True) + poligono(450, 100, 46, 8, C5, -112.5) + T(450, 180, 'octógono', C5, 13, 'middle', True)
    return lienzo(520, 205, s, 'Circunferencia y polígonos')


def _t10():
    s = R(30, 50, 160, 90, AC, AC, .15) + T(110, 100, 'b × a', AC, 18, 'middle', True) + T(110, 160, 'rectángulo', AC, 13, 'middle', True)
    s += PG([(230, 140), (390, 140), (310, 50)], C4, C4, .15) + L(310, 50, 310, 140, C4, 1.6, '5 4') + T(310, 120, '(b × a) : 2', C4, 15, 'middle', True) + T(310, 160, 'triángulo', C4, 13, 'middle', True)
    s += C(460, 95, 40, C6, C6, .15) + T(460, 100, 'π × r²', C6, 15, 'middle', True) + T(460, 160, 'círculo', C6, 13, 'middle', True)
    return lienzo(520, 180, s, 'Áreas de figuras planas')


def _t11():
    s = ''
    for i in range(3):
        for j in range(4):
            s += cubo(30 + j * 22 + i * 10, 120 - i * 22 + j * 0, 20, AC) if False else ''
    s += cubo(40, 80, 80, AC) + T(110, 190, 'volumen = largo × ancho × alto', AC, 13, 'middle', True)
    for i in range(5):
        s += L(260, 40 + i * 30, 400, 40 + i * 30, LN, 1.2) + L(260 + i * 35, 40, 260 + i * 35, 160, LN, 1.2)
        s += T(277 + i * 35, 178, 'ABCD'[i] if i < 4 else '', MU, 13) + T(248, 58 + i * 30, str(i + 1) if i < 4 else '', MU, 13)
    s += C(277 + 35, 58 + 90, 9, C4, C4, .7) + T(460, 150, 'B4', C4, 22, 'middle', True)
    return lienzo(520, 200, s, 'Volumen y coordenadas')


def _t12():
    s = grafico_barras(30, 30, 230, 130, [3, 5, 6, 8], ['Lengua', 'Mates', 'Inglés', 'Medio'], None, 12, 10) + L(30, 160 - 130 * 5.5 / 10, 260, 160 - 130 * 5.5 / 10, C5, 2, '6 4')
    s += T(150, 190, 'notas: media = (3+5+6+8) : 4 = 5,5', FG, 13, 'middle', True)
    s += moneda(380, 80, 'cara', 30) + moneda(460, 80, 'cruz', 30) + T(420, 150, 'probabilidad 1/2', C3, 15, 'middle', True)
    return lienzo(520, 205, s, 'Media y probabilidad')


D = {
    1: ('Números enormes y bajo cero', _t1(), 'Un millón tiene seis ceros. Bajo el cero están los números negativos, como los sótanos.'),
    2: ('¿Qué se hace primero?', _t2(), 'Primero paréntesis, luego potencias, luego multiplicar y dividir, y al final sumar y restar.'),
    3: ('Divisores con cromos', _t3(), 'Si puedes hacer un rectángulo, ese número es divisor. Un primo solo tiene dos divisores.'),
    4: ('La misma cantidad', _t4(), 'Si multiplicas arriba y abajo por el mismo número, la fracción vale lo mismo.'),
    5: ('Los decimales', _t5(), 'Después de la coma van las décimas, las centésimas y las milésimas.'),
    6: ('Porcentajes', _t6(), 'Un 30 % son 30 de cada 100.'),
    7: ('La escalera de medidas', _t7(), 'Al bajar un peldaño multiplicas por 10; al subir, divides entre 10.'),
    8: ('Ángulos y horas', _t8(), 'A las 3 en punto las agujas forman un ángulo recto.'),
    9: ('Circunferencia', _t9(), 'El diámetro pasa por el centro y mide dos radios.'),
    10: ('Fórmulas de área', _t10(), 'El área del triángulo es la mitad de la del rectángulo que lo contiene.'),
    11: ('Volumen y coordenadas', _t11(), 'El volumen cuenta cubitos; las coordenadas dicen la casilla: columna y fila.'),
    12: ('Estadística y azar', _t12(), 'La media reparte por igual; en una moneda, cara y cruz tienen 1/2.'),
}
