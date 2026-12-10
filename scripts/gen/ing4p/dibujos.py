import math
from dib import *


def _t1():
    s = persona(70, 50, AC, 1.1, 'saluda') + bocadillo(110, 10, 200, 40, 'I’m Leo. I’m nine.', AC, 14)
    s += caja(260, 80, 120, 80, 'be', ['I am', 'she is', 'we are'], C4, 14) + caja(390, 80, 120, 80, 'have got', ['I have got', 'he has got'], C6, 14)
    s += T(150, 190, 'I’m = I am · she’s = she is', MU, 13, 'middle', True)
    return lienzo(520, 205, s, 'Presentarse con be y have got')


def _t2():
    s = etiqueta(90, 40, 'thirteen = 13', AC, 15) + etiqueta(260, 40, 'thirty = 30', C4, 15) + T(430, 46, 'escucha el final', MU, 13)
    s += C(80, 110, 26, '#2563eb', '#2563eb', .3) + T(160, 116, 'a blue sea', FG, 17, 'start', True) + T(330, 116, 'color + nombre', MU, 13, 'start')
    s += T(260, 180, 'A B C D E F G … spell your name: L-E-O', C3, 16, 'middle', True)
    return lienzo(520, 200, s, 'Números, colores y alfabeto')


def _t3():
    s = R(30, 30, 160, 90, C6, C6, .3, 4) + T(110, 80, 'board', '#fff', 16, 'middle', True)
    s += R(230, 90, 100, 14, 'var(--c4,#8a5a2b)', 'var(--c4,#8a5a2b)', .4, 2) + L(240, 104, 240, 150, FG, 3) + L(320, 104, 320, 150, FG, 3) + T(280, 170, 'desk', FG, 14, 'middle', True)
    s += persona(430, 50, AC, 1, 'arriba') + bocadillo(360, 150, 150, 40, 'Stand up!', C4, 14)
    return lienzo(520, 205, s, 'La clase en inglés')


def _t4():
    s = cara(110, 100, 50, 'feliz') + P('M64 80q46 -60 92 0', C4, 6) + rotulo(128, 90, 200, 110, 'eye', AC) + rotulo(110, 130, 200, 150, 'mouth', C5) + rotulo(130, 58, 200, 40, 'hair', C4)
    s += E(330, 100, 26, 20, C3, C3, .3) + C(330, 70, 12, C3, C3, .3) + ''.join(P(f'M{330 + sg * 22} {88 + k * 8}q{sg * 26} {-20 + k * 6} {sg * 40} {6 + k * 10}', C3, 2.4) for sg in (-1, 1) for k in range(4))
    s += T(330, 190, 'A spider has got eight legs', C3, 14, 'middle', True) + T(460, 90, 'foot → feet', C6, 15, 'middle', True)
    return lienzo(520, 205, s, 'La cara y el cuerpo en inglés')


def _t5():
    s = cadena(20, 40, ['get up|7:30', 'brush|my teeth', 'go to|school', 'have|lunch'], None, 110, 54, 16, 13)
    s += reloj(80, 150, 40, 7, 30) + T(300, 160, 'I brush my teeth.', AC, 16, 'middle', True) + T(300, 190, 'She brushes her teeth.', C4, 16, 'middle', True)
    return lienzo(520, 205, s, 'Mi rutina diaria')


def _t6():
    s = C(60, 80, 24, AM, AM, .4) + T(60, 130, 'a lemon', FG, 14, 'middle', True) + C(160, 80, 24, C4, C4, .4) + T(160, 130, 'an orange', C4, 14, 'middle', True)
    s += manzana(260, 80) + T(260, 130, 'an apple', C5, 14, 'middle', True)
    s += cara(360, 80, 24, 'feliz') + T(360, 130, 'I like…', C6, 14, 'middle', True) + cara(450, 80, 24, 'triste', C2) + T(450, 130, 'I don’t like…', C2, 14, 'middle', True)
    s += T(260, 180, 'an + vocal: an orange, an apple', FG, 14, 'middle', True)
    return lienzo(520, 195, s, 'Comida y gustos')


def _t7():
    s = casa(30, 90, 140, 100) + T(100, 210, 'my house', C4, 14, 'middle', True)
    s += R(230, 100, 60, 24, AC, AC, .25, 4) + T(260, 150, 'a bed', AC, 14, 'middle', True)
    s += R(320, 90, 30, 30, C6, C6, .25, 4) + R(360, 90, 30, 30, C6, C6, .25, 4) + T(355, 150, 'two chairs', C6, 14, 'middle', True)
    s += T(260, 190, 'There is a bed.', AC, 15, 'start', True) + T(380, 190, '', FG) + T(380, 210, 'There are two chairs.', C6, 15, 'middle', True)
    return lienzo(520, 225, s, 'There is y there are')


def _t8():
    s = pajaro(80, 70, 3) + T(80, 120, 'can fly', C6, 14, 'middle', True) + check(80, 150)
    s += E(260, 80, 20, 32, FG, FG, .8) + E(260, 86, 12, 22, FG, 'var(--surface,#fff)', 1) + T(260, 140, 'can’t fly', C5, 14, 'middle', True) + check(260, 168, False) + T(260, 200, 'but it can swim', C6, 13, 'middle', True)
    s += pez(400, 70) + T(430, 120, 'can swim', C6, 14, 'middle', True)
    return lienzo(520, 210, s, 'Can y can’t con animales')


def _t9():
    s = sol(60, 60, 20) + T(60, 120, 'hot and sunny', AM, 13, 'middle', True)
    s += nube(150, 70, .9, GR, True) + T(180, 120, 'raining', C2, 13, 'middle', True)
    s += P('M300 50v60h-20v20h40v-80z', C3, 2.4, C3, .3) + T(300, 160, 'boots', C3, 13, 'middle', True)
    s += persona(430, 50, C4, 1) + bocadillo(360, 150, 150, 40, 'I’m wearing…', C4, 14)
    return lienzo(520, 205, s, 'Tiempo y ropa')


def _t10():
    s = balon(60, 80, 22) + T(60, 130, 'play football', AC, 13, 'middle', True)
    s += onda(140, 80, 90, 8, 2, C2) + persona(185, 50, C2, .6) + T(185, 130, 'go swimming', C2, 13, 'middle', True)
    s += persona(320, 50, C3, 1, 'arriba') + T(320, 130, 'do karate', C3, 13, 'middle', True)
    s += libro(400, 60, 90, 50, C4) + T(445, 130, 'reading', C4, 13, 'middle', True)
    s += T(260, 180, 'play + pelota · go + -ing · do + artes marciales', FG, 14, 'middle', True)
    return lienzo(520, 195, s, 'Deportes con play, go y do')


def _t11():
    s = ''
    for i in range(3):
        for j in range(4):
            s += R(40 + j * 90, 30 + i * 50, 80, 40, LN, 'none', 1, 4, 1.2)
    s += R(40, 30, 80, 40, C3, C3, .2, 4) + T(80, 56, 'museum', C3, 12, 'middle', True) + R(220, 80, 80, 40, AC, AC, .2, 4) + T(260, 106, 'library', AC, 12, 'middle', True)
    s += C(80, 155, 8, C4, C4) + P('M80 155H260V125', C4, 3, dash='6 5', flecha=True)
    s += lineas(450, 60, ['Go straight on.', 'Turn left.', 'It’s on the right.'], FG, 14, 'middle', 24, True)
    return lienzo(520, 200, s, 'Pedir y dar direcciones')


def _t12():
    meses = ['Dec Jan Feb', 'Mar Apr May', 'Jun Jul Aug', 'Sep Oct Nov']
    n = [('winter', C2), ('spring', C6), ('summer', AM), ('autumn', C4)]
    s = ''
    for k, ((t, c), m) in enumerate(zip(n, meses)):
        s += sector(260, 110, 90, k * 90 - 45, k * 90 + 45, c, .3)
        a = math.radians(k * 90 - 90)
        s += T(260 + 55 * math.cos(a), 110 + 55 * math.sin(a) + 5, t, c, 14, 'middle', True)
        s += T(260 + 125 * math.cos(a) * (1.5 if k % 2 else 1), 110 + 105 * math.sin(a) + 5, m, MU, 12)
    return lienzo(520, 225, s, 'Las estaciones y los meses')


D = {
    1: ('Presentarse', _t1(), 'Be = ser o estar; have got = tener.'),
    2: ('Números, colores, letras', _t2(), 'En inglés el color va antes del nombre.'),
    3: ('In the classroom', _t3(), 'Si no entiendes: Can you repeat, please?'),
    4: ('Body and face', _t4(), 'Algunos plurales cambian: foot → feet.'),
    5: ('My day', _t5(), 'Con he / she el verbo lleva -s o -es.'),
    6: ('Food', _t6(), 'Delante de vocal se dice an: an apple.'),
    7: ('There is / there are', _t7(), 'There is para uno; there are para varios.'),
    8: ('What can they do?', _t8(), 'Can = poder o saber hacer; can’t = no puede.'),
    9: ('Weather and clothes', _t9(), 'Para lo que pasa ahora: I’m wearing…, It’s raining.'),
    10: ('Free time', _t10(), 'Play football, go swimming, do karate.'),
    11: ('My town', _t11(), 'Library es biblioteca, no librería.'),
    12: ('The year', _t12(), 'Los meses van con mayúscula en inglés.'),
}
