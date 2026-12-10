from dib import *


def _t1():
    s = persona(90, 60, AC, 1.1, 'saluda') + bocadillo(130, 16, 210, 44, 'Hello! My name is Leo.', AC, 15)
    s += persona(430, 60, C4, 1.1, 'saluda') + bocadillo(250, 100, 150, 44, 'Hi, Leo! I’m Ana.', C4, 15)
    s += T(260, 205, 'Hello / Hi = hola   ·   Goodbye / Bye = adiós', FG, 15, 'middle', True)
    return lienzo(520, 220, s, 'Dos niños se presentan en inglés')


def _t2():
    s = ''
    nums = ['one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten']
    for k, w in enumerate(nums):
        x = 30 + (k % 5) * 95
        y = 30 + (k // 5) * 80
        s += bolas(x, y, k + 1, COLS[k % 7], 5, 5, 2) + T(x + 30, y + 52, f'{k + 1} {w}', COLS[k % 7], 14, 'middle', True)
    s += T(260, 200, 'How many? = ¿cuántos?', FG, 15, 'middle', True)
    return lienzo(520, 215, s, 'Números del 1 al 10 en inglés')


def _t3():
    cols = [('red', C5), ('blue', AC), ('yellow', AM), ('green', C6), ('orange', C4), ('purple', C3)]
    s = ''
    for k, (n, c) in enumerate(cols):
        s += P(f'M{40 + k * 15} 170a{200 - k * 15} {170 - k * 15} 0 0 1 {400 - k * 30} 0', c, 12)
        s += etiqueta(486, 40 + k * 28, n, c, 13)
    s += T(240, 196, 'The rainbow has got many colours', FG, 14, 'middle', True)
    return lienzo(520, 210, s, 'Un arcoíris con los colores en inglés')


def _t4():
    s = libro(30, 50, 100, 60) + T(80, 140, 'book', AC, 16, 'middle', True)
    s += lapiz(170, 90, 90, -20) + T(220, 140, 'pencil', AM, 16, 'middle', True)
    s += R(300, 50, 80, 70, C4, C4, .2, 14) + P('M315 50q25 -30 50 0', C4, 3) + T(340, 140, 'bag', C4, 16, 'middle', True)
    s += regla(400, 80, 100, 5) + T(450, 140, 'ruler', AM, 16, 'middle', True)
    s += bocadillo(150, 160, 220, 40, 'Open your book, please!', C3, 15)
    return lienzo(520, 215, s, 'Cosas de clase en inglés')


def _t5():
    s = persona(60, 40, C3, 1, 'abajo', C3) + T(60, 140, 'mum', C3, 15, 'middle', True)
    s += persona(140, 40, AC, 1.1) + T(140, 145, 'dad', AC, 15, 'middle', True)
    s += persona(230, 70, C5, .7) + T(230, 140, 'sister', C5, 15, 'middle', True) + persona(300, 70, C6, .7) + T(300, 140, 'brother', C6, 15, 'middle', True)
    s += persona(400, 40, GR, 1) + T(400, 140, 'grandma', MU, 15, 'middle', True) + persona(470, 40, GR, 1) + T(470, 140, 'grandpa', MU, 15, 'middle', True)
    s += T(260, 190, 'This is my family!', FG, 17, 'middle', True)
    return lienzo(520, 210, s, 'La familia en inglés')


def _t6():
    s = persona(260, 50, AC, 1.8, 'lado')
    s += rotulo(260, 40, 340, 30, 'head', C4) + rotulo(282, 86, 380, 80, 'arm', C6) + rotulo(260, 120, 340, 130, 'body', AC)
    s += rotulo(238, 170, 150, 170, 'leg', C3) + rotulo(282, 186, 360, 200, 'foot', C5) + rotulo(218, 86, 140, 80, 'hand', C2)
    return lienzo(520, 215, s, 'Partes del cuerpo en inglés')


def _t7():
    s = C(80, 90, 30, C4, C4, .2) + P('M58 70l-6 -20 18 10M102 70l6 -20 -18 10', C4, 2.4) + T(80, 150, 'cat', C4, 16, 'middle', True)
    s += pez(170, 90) + T(210, 150, 'fish', C2, 16, 'middle', True)
    s += pajaro(320, 80, 3) + T(320, 150, 'bird', FG, 16, 'middle', True)
    s += E(430, 100, 46, 30, MU, GR, .25) + C(470, 76, 16, MU, GR, .25) + L(400, 128, 400, 150, MU, 4) + L(460, 128, 460, 150, MU, 4) + T(430, 170, 'big', MU, 16, 'middle', True)
    s += T(260, 200, 'It’s a cat. It’s small.', FG, 15, 'middle', True)
    return lienzo(520, 215, s, 'Animales en inglés')


def _t8():
    s = manzana(60, 80) + T(60, 140, 'apple', C5, 15, 'middle', True)
    s += C(160, 80, 26, AM, AM, .35) + T(160, 140, 'lemon', AM, 15, 'middle', True)
    s += C(260, 80, 26, C4, C4, .35) + T(260, 140, 'orange', C4, 15, 'middle', True)
    s += vaso(340, 50, 44, 60, .8, C2) + T(362, 140, 'water', C2, 15, 'middle', True)
    s += cara(450, 80, 26, 'feliz') + T(450, 140, 'I like it!', AM, 15, 'middle', True)
    s += T(260, 190, 'I like oranges. I don’t like…', FG, 15, 'middle', True)
    return lienzo(520, 205, s, 'Comida en inglés')


def _t9():
    s = balon(70, 90, 26) + T(70, 150, 'ball', FG, 15, 'middle', True)
    s += PG([(170, 40), (210, 80), (170, 120), (130, 80)], C5, C5, .3) + P('M170 120q10 30 -10 50', C5, 2) + T(170, 190, 'kite', C5, 15, 'middle', True)
    s += C(290, 80, 26, C4, C4, .2) + C(272, 56, 10, C4, C4, .2) + C(308, 56, 10, C4, C4, .2) + T(290, 150, 'teddy bear', C4, 15, 'middle', True)
    s += coche(370, 100, .9) + T(410, 150, 'car', C4, 15, 'middle', True)
    return lienzo(520, 205, s, 'Juguetes en inglés')


def _t10():
    s = sol(70, 70, 24) + T(70, 140, 'sunny', AM, 15, 'middle', True)
    s += nube(160, 80, 1, GR, True) + T(195, 150, 'rainy', C2, 15, 'middle', True)
    s += R(300, 50, 60, 70, C3, C3, .25, 10) + T(330, 150, 'coat', C3, 15, 'middle', True)
    s += P('M400 70h70v20h-25v40h-20v-40h-25z', C6, 2.4, C6, .3) + T(435, 150, 'T-shirt', C6, 15, 'middle', True)
    s += T(260, 195, 'It’s sunny. I’m wearing a T-shirt.', FG, 15, 'middle', True)
    return lienzo(520, 210, s, 'El tiempo y la ropa en inglés')


def _t11():
    s = R(40, 30, 440, 160, FG, 'none', 1, 4) + L(260, 30, 260, 190, FG, 2) + L(40, 110, 480, 110, FG, 2)
    s += T(150, 60, 'bedroom', AC, 15, 'middle', True) + R(90, 75, 80, 25, AC, AC, .25, 4)
    s += T(370, 60, 'bathroom', C2, 15, 'middle', True) + E(370, 90, 30, 10, C2, C2, .25)
    s += T(150, 140, 'kitchen', C4, 15, 'middle', True) + R(110, 155, 70, 30, C4, C4, .25, 3)
    s += T(370, 140, 'living room', C6, 15, 'middle', True) + R(320, 158, 100, 24, C6, C6, .25, 8)
    return lienzo(520, 205, s, 'Las habitaciones de la casa')


def _t12():
    est = [('spring', C6, ''), ('summer', AM, ''), ('autumn', C4, ''), ('winter', C2, '')]
    s = ''
    for k, (n, c, _) in enumerate(est):
        x = 20 + k * 125
        s += R(x, 40, 110, 110, c, c, .12, 12)
        s += T(x + 55, 175, n, c, 16, 'middle', True)
    s += flor(75, 90, .8) + sol(200, 95, 20) + hoja(300, 120, .8, C4) + nube(392, 96, .7, GR) + T(440, 140, '*', C2, 44, 'middle', True)
    s += T(260, 205, 'Monday, Tuesday… con mayúscula', MU, 13)
    return lienzo(520, 215, s, 'Las cuatro estaciones en inglés')


D = {
    1: ('Saludar y presentarse', _t1(), 'Para decir tu nombre: My name is… o I’m…'),
    2: ('Contar en inglés', _t2(), 'Cuenta las bolitas y di el número en voz alta.'),
    3: ('Los colores', _t3(), 'What colour is it? It’s red.'),
    4: ('En mi clase', _t4(), 'It’s a pencil. It’s a book.'),
    5: ('Mi familia', _t5(), 'This is my mum. This is my brother.'),
    6: ('Mi cuerpo', _t6(), 'Señala cada parte y dila en inglés.'),
    7: ('Animales', _t7(), 'Big = grande, small = pequeño.'),
    8: ('Lo que me gusta comer', _t8(), 'I like… = me gusta. I don’t like… = no me gusta.'),
    9: ('Juguetes', _t9(), 'I’ve got a ball = tengo una pelota.'),
    10: ('¿Qué tiempo hace?', _t10(), 'Elige la ropa según el tiempo.'),
    11: ('Mi casa', _t11(), 'Where is the bed? It’s in the bedroom.'),
    12: ('Las estaciones', _t12(), 'Spring, summer, autumn, winter.'),
}
