from dib import *


def _t1():
    cab = ['CM', 'DM', 'UM', 'C', 'D', 'U']
    cif = ['2', '5', '4', '3', '1', '8']
    s = ''
    for k, (c, d) in enumerate(zip(cab, cif)):
        col = COLS[k % 7]
        s += R(30 + k * 76, 30, 70, 34, col, col, .2, 6) + T(65 + k * 76, 53, c, col, 15, 'middle', True)
        s += R(30 + k * 76, 70, 70, 60, col, 'none', 1, 6) + T(65 + k * 76, 112, d, FG, 34, 'middle', True)
    s += rotulo(65, 132, 110, 170, 'el 2 vale 200 000', C3) + T(260, 205, 'doscientos cincuenta y cuatro mil trescientos dieciocho', MU, 13)
    return lienzo(520, 215, s, 'Tabla de valor de posición del número 254 318')


def _t2():
    s = recta(30, 110, 460, 4300, 4500, 50, marcas=[4300, 4350, 4400, 4450, 4500], puntos=[(4386, C4, '4 386')])
    s += T(260, 50, '4 386 está más cerca de 4 400: redondeo a 4 400', FG, 15, 'middle', True)
    s += T(260, 180, 'Estimar: 4 400 + 2 800 ≈ 7 200 antes de calcular', AC, 15, 'middle', True)
    return lienzo(520, 200, s, 'Redondear en la recta numérica')


def _t3():
    s = ''
    for i in range(2):
        for j in range(6):
            s += E(60 + j * 40, 70 + i * 44, 14, 18, AM, 'var(--surface,#fff)', 1, 2)
    s += R(34, 44, 246, 96, C4, C4, .1, 10)
    s += T(157, 170, '2 filas × 6 huevos = 12', FG, 16, 'middle', True)
    s += cuadro_mult() if False else ''
    s += lineas(400, 60, ['  4 3', '×   5', '———', '2 1 5'], FG, 22, 'middle', 26, True)
    return lienzo(520, 200, s, 'Multiplicar: filas por columnas y en columna')


def _t4():
    s = bolas(40, 40, 12, C5, 10, 12, 4)
    for k in range(3):
        s += R(30 + k * 150, 110, 130, 70, AC, AC, .08, 12) + persona(60 + k * 150, 120, AC, .6) + bolas(80 + k * 150, 130, 4, C5, 8, 4, 3)
    s += T(260, 205, '12 : 3 = 4 para cada uno, y no sobra nada (resto 0)', FG, 14, 'middle', True)
    return lienzo(520, 215, s, 'Repartir 12 caramelos entre 3')


def _t5():
    s = ''.join(sector(110, 100, 70, k * 45, (k + 1) * 45, C4 if k < 3 else GR, .45 if k < 3 else .08) for k in range(8))
    s += T(110, 196, 'como 3 de 8 trozos: 3/8', C4, 15, 'middle', True)
    s += T(330, 70, '3', C4, 40, 'middle', True) + L(300, 82, 360, 82, FG, 3) + T(330, 122, '8', AC, 40, 'middle', True)
    s += T(380, 66, '← partes que tomo', C4, 13, 'start', True) + T(380, 118, '← partes iguales', AC, 13, 'start', True)
    return lienzo(520, 210, s, 'Una pizza en 8 trozos con 3 comidos')


def _t6():
    s = fraccion_barra(30, 40, 460, 40, 10, 9, C2) + T(260, 105, '0,9 = 9 décimas', C2, 15, 'middle', True)
    s += moneda(60, 160, '50c') + moneda(106, 160, '20c') + moneda(152, 160, '20c') + T(250, 166, '= 0,90 €', FG, 18, 'middle', True)
    s += T(420, 166, 'una barra de pan', MU, 14)
    return lienzo(520, 195, s, 'Décimas y céntimos')


def _t7():
    s = cadena(20, 40, [('km', C3), ('m', AC), ('dm', C2), ('cm', C6), ('mm', C4)], None, 72, 46, 26, 18)
    s += T(260, 120, '× 10 en cada salto hacia la derecha', FG, 15, 'middle', True)
    s += balanza(110, 140, '1 kg', '', 0, w=110) + vaso(380, 140, 50, 60, .8, C2, '1 litro')
    return lienzo(520, 240, s, 'Unidades de longitud, masa y capacidad')


def _t8():
    s = reloj(90, 100, 70, 9, 0) + T(90, 200, '9:00 entramos', AC, 14, 'middle', True)
    s += flecha(170, 100, 250, 100, C4, 2.4, '5 horas')
    s += reloj(330, 100, 70, 2, 0) + T(330, 200, '14:00 salimos', C4, 14, 'middle', True)
    s += R(420, 70, 90, 54, FG, FG, .08, 8) + T(465, 106, '20:30', FG, 24, 'middle', True)
    return lienzo(520, 215, s, 'Duración entre dos horas')


def _t9():
    s = L(30, 60, 200, 60, AC, 3) + L(30, 100, 200, 100, AC, 3) + T(115, 130, 'paralelas', AC, 14, 'middle', True)
    s += L(260, 40, 260, 140, C4, 3) + L(220, 90, 300, 90, C4, 3) + R(260, 74, 16, 16, C4, 'none', 1, 0, 1.6) + T(260, 160, 'perpendiculares', C4, 14, 'middle', True)
    s += L(360, 140, 480, 140, C6, 3) + L(360, 140, 450, 60, C6, 3) + P('M400 140a40 40 0 0 0 -10 -28', C6, 2) + T(430, 160, 'ángulo agudo', C6, 14, 'middle', True)
    s += T(260, 200, 'La esquina de un folio es un ángulo recto (90°)', FG, 14, 'middle', True)
    return lienzo(520, 210, s, 'Rectas y ángulos')


def _t10():
    s = poligono(60, 80, 38, 3, C4) + poligono(150, 80, 38, 4, AC, -45) + poligono(240, 80, 38, 5, C6) + poligono(330, 80, 38, 6, C3) + poligono(420, 80, 38, 8, C5, -112.5)
    s += ''.join(T(60 + k * 90, 140, n, COLS[[3, 0, 5, 2, 4][k]], 13, 'middle', True) for k, n in enumerate(('3 lados', '4 lados', '5 lados', '6 lados', '8 lados')))
    s += T(260, 190, 'triángulo · cuadrado · pentágono · hexágono · octógono (STOP)', MU, 13)
    return lienzo(520, 205, s, 'Polígonos según sus lados')


def _t11():
    s = ''
    for i in range(3):
        for j in range(5):
            s += R(40 + j * 30, 50 + i * 30, 30, 30, C6, C6, .2, 0, 1.4)
    s += R(40, 50, 150, 90, C4, 'none', 1, 0, 4) + T(115, 170, 'área: 15 cuadritos', C6, 14, 'middle', True) + T(115, 36, 'perímetro: 5 + 3 + 5 + 3 = 16', C4, 13, 'middle', True)
    s += cubo(260, 90, 50) + cilindro(390, 70, 24, 60) + piramide3d(430, 150, 50)
    s += T(370, 190, 'cuerpos: ocupan espacio', MU, 13)
    return lienzo(520, 205, s, 'Perímetro, área y cuerpos')


def _t12():
    s = grafico_barras(30, 30, 240, 130, [5, 8, 3, 4], ['baloncesto', 'fútbol', 'tenis', 'natación'], None, 12)
    s += etiqueta(150, 200, 'moda: fútbol (lo que más se repite)', C6, 12)
    s += P('M340 70h120l-10 100h-100z', MU, 2.4, GR, .15) + bolas(360, 120, 6, '#2563eb', 9, 4, 3) + T(400, 196, 'bola roja: imposible', C5, 13, 'middle', True)
    return lienzo(520, 215, s, 'Gráfico de barras y una bolsa de bolas')


def cuadro_mult():
    return ''


D = {
    1: ('Cada cifra en su casilla', _t1(), 'El valor de una cifra depende de la casilla donde está.'),
    2: ('Redondear y estimar', _t2(), 'Redondear es buscar la decena, centena o millar más cercano.'),
    3: ('Multiplicar', _t3(), 'Filas por columnas: la caja de huevos es una multiplicación.'),
    4: ('Repartir a partes iguales', _t4(), 'Dividir es repartir para que todos tengan lo mismo.'),
    5: ('Fracciones', _t5(), 'El de abajo dice en cuántas partes iguales se divide; el de arriba, cuántas tomas.'),
    6: ('Décimas y dinero', _t6(), 'Un euro tiene 100 céntimos: 0,90 € son 90 céntimos.'),
    7: ('Medir', _t7(), 'Para pasar a la unidad de la derecha, multiplica por 10 en cada salto.'),
    8: ('¿Cuánto dura?', _t8(), 'De 9:00 a 14:00 pasan 5 horas.'),
    9: ('Rectas y ángulos', _t9(), 'Paralelas nunca se cortan; perpendiculares se cortan en ángulo recto.'),
    10: ('Polígonos', _t10(), 'Cuenta los lados para saber su nombre.'),
    11: ('Perímetro y área', _t11(), 'Perímetro: el borde. Área: lo de dentro.'),
    12: ('Datos y azar', _t12(), 'La barra más alta es la moda. Lo que no puede pasar es imposible.'),
}
