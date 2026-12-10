from dib import *
from ing4e.dibujos import D as D4


def _t1():
    s = persona(60, 40, AC, 1, 'saluda') + bocadillo(90, 10, 220, 40, "Hi! I'm Leo. I'm twelve.", AC, 13)
    s += caja(20, 110, 230, 80, 'to be', ['I am · you are · he is'], C4, 13) + caja(270, 110, 230, 80, 'have got', ['I have got a dog', 'she has got a cat'], C6, 13)
    return lienzo(520, 200, s, 'Be y have got')


def _t2():
    s = reloj(70, 80, 40, 7, 30, AC) + T(70, 150, 'I get up at 7:30', AC, 13, 'middle', True)
    s += caja(160, 30, 160, 100, 'he / she / it', ['plays', 'watches', 'goes'], C4, 13)
    s += caja(340, 30, 160, 100, 'Preguntas', ['Do you…?', 'Does she…?'], C6, 13)
    s += T(330, 160, 'always · usually · sometimes · never', MU, 12, 'middle', True)
    return lienzo(520, 180, s, 'Present simple')


def _t3():
    s = nube(60, 40, 1, GR, True) + T(90, 140, "It's raining.", C2, 14, 'middle', True)
    s += persona(240, 50, C4, 1, pierna='corre') + T(240, 150, "She's running.", C4, 14, 'middle', True)
    s += caja(330, 30, 170, 110, 'am / is / are', ['+ verbo -ing', 'ahora mismo'], C3, 13)
    return lienzo(520, 170, s, 'Present continuous')


def _t4():
    s = manzana(50, 70) + T(50, 120, 'There is', C5, 13, 'middle', True) + T(50, 138, 'an apple', C5, 12, 'middle')
    s += manzana(118, 70, .8) + manzana(160, 70, .8) + manzana(202, 70, .8) + T(160, 120, 'There are', C4, 13, 'middle', True) + T(160, 138, 'three apples', C4, 12, 'middle')
    s += vaso(255, 40, 50, 70, .7, C2) + T(280, 130, 'some water', C2, 12, 'middle', True)
    s += caja(340, 30, 160, 110, 'Cantidad', ['How many? (contables)', 'How much? (no)'], C3, 12)
    return lienzo(520, 165, s, 'There is / there are')


def _t5():
    s = L(30, 90, 490, 90, FG, 2.4, flecha=True) + C(120, 90, 7, AC, AC) + T(120, 70, 'yesterday', AC, 13, 'middle', True) + L(400, 80, 400, 100, C5, 3) + T(400, 120, 'now', C5, 13, 'middle', True)
    s += T(260, 150, 'play → played · was / were', FG, 15, 'middle', True)
    s += T(260, 176, 'Did you play? · I didn’t play.', MU, 13, 'middle', True)
    return lienzo(520, 190, s, 'Past simple')


def _t6():
    pares = [('go', 'went'), ('see', 'saw'), ('have', 'had'), ('eat', 'ate'), ('buy', 'bought')]
    s = ''
    for k, (a, b) in enumerate(pares):
        y = 30 + k * 30
        s += T(60, y + 5, a, FG, 15, 'end', True) + flecha(70, y, 130, y, MU, 2) + T(140, y + 5, b, C4, 15, 'start', True)
    s += libro(260, 50, 110, 80, C3) + T(315, 160, 'Once upon a time…', C3, 13, 'middle', True)
    s += T(450, 90, 'First…', MU, 12, 'middle', True) + T(450, 110, 'Then…', MU, 12, 'middle', True) + T(450, 130, 'Finally…', MU, 12, 'middle', True)
    return lienzo(520, 190, s, 'Verbos irregulares e historias')


def _t10():
    s = caja(20, 20, 150, 100, 'Subject', ['I · you · he', 'she · it · we'], AC, 12) + caja(185, 20, 150, 100, 'Possessive', ['my · your', 'his · her'], C4, 12) + caja(350, 20, 150, 100, 'Prepositions', ['in · on · at', 'under · next to'], C6, 12)
    s += T(260, 160, 'at 5 o’clock · on Monday · in July', FG, 13, 'middle', True)
    return lienzo(520, 180, s, 'Palabras pequeñas')


def _t11():
    s = R(20, 30, 150, 130, C5, C5, .1, 6) + R(20, 30, 150, 30, C5, C5, .3, 6, 0) + T(95, 52, 'MAY', C5, 14, 'middle', True) + T(95, 110, '15th', FG, 28, 'middle', True) + T(95, 144, 'the fifteenth', MU, 11, 'middle')
    s += persona(220, 50, AC, .8) + persona(260, 50, C5, .8) + persona(240, 100, C6, .5) + T(240, 160, 'family', AC, 12, 'middle', True)
    s += casa(320, 60, 80, 70, C4) + T(360, 160, 'home', C4, 12, 'middle', True) + castillo(420, 70, 80, 60, MU) + T(460, 160, 'town', MU, 12, 'middle', True)
    return lienzo(520, 180, s, 'Fechas, familia, casa y ciudad')


D = {
    1: ('Presentarse', _t1(), 'Be es ser y estar; have got es tener.'),
    2: ('Rutinas', _t2(), 'Con he, she e it el verbo lleva -s.'),
    3: ('Ahora mismo', _t3(), 'Am/is/are + -ing para lo que está pasando.'),
    4: ('Hay', _t4(), 'There is para uno; there are para varios.'),
    5: ('El pasado', _t5(), 'Los verbos regulares añaden -ed.'),
    6: ('Irregulares', _t6(), 'Se aprenden de memoria y sirven para contar historias.'),
    7: D4[5],
    8: D4[6],
    9: D4[4],
    10: ('Pronombres y preposiciones', _t10(), 'Las palabras pequeñas son las que más fallan.'),
    11: ('Vocabulario', _t11(), 'Las fechas se dicen con ordinales.'),
    12: D4[12],
}
