from dib import *


def _t1():
    s = persona(70, 50, AC, 1.1, 'saluda') + bocadillo(110, 10, 220, 40, 'Hi! I’m Marta. I’m eleven.', AC, 14)
    s += caja(200, 80, 140, 90, 'be', ['I am · you are', 'he / she is'], C4, 13) + caja(360, 80, 140, 90, 'have got', ['I have got', 'she has got'], C6, 13)
    return lienzo(520, 185, s, 'Be y have got')


def _t2():
    s = R(30, 30, 170, 140, C4, 'var(--surface,#fff)', 1, 6) + R(30, 30, 170, 34, C4, C4, .3, 6) + T(115, 54, 'MAY', C4, 16, 'middle', True)
    s += T(115, 120, '1st', FG, 40, 'middle', True) + T(115, 155, 'the first of May', MU, 13, 'middle', True)
    s += reloj(330, 100, 64, 3, 0) + T(330, 190, 'three o’clock', AC, 14, 'middle', True)
    s += lineas(460, 70, ['1st first', '2nd second', '3rd third', '4th fourth'], FG, 13, 'middle', 22, True)
    return lienzo(520, 205, s, 'Fechas y horas en inglés')


def _t3():
    s = R(30, 40, 200, 60, AC, AC, .14, 10) + T(130, 78, 'I play', AC, 22, 'middle', True)
    s += R(290, 40, 200, 60, C4, C4, .14, 10) + T(390, 78, 'She plays', C4, 22, 'middle', True)
    s += flecha(230, 70, 290, 70, MU, 2.4) + T(390, 130, 'he, she, it → -s', C4, 14, 'middle', True)
    s += T(260, 180, 'Do you play? · I don’t play. · Does she play?', FG, 14, 'middle', True)
    return lienzo(520, 200, s, 'Presente simple')


def _t4():
    s = manzana(60, 80) + T(60, 140, 'apples (count)', C5, 13, 'middle', True)
    s += vaso(160, 50, 50, 70, .7, '#f8fafc') + T(185, 140, 'milk (uncount)', MU, 13, 'middle', True)
    s += bocadillo(260, 30, 240, 44, 'Can I have some tea, please?', C3, 13) + bocadillo(300, 90, 160, 40, 'Here you are!', C6, 13)
    s += T(260, 180, 'a / an / some / any', FG, 15, 'middle', True)
    return lienzo(520, 195, s, 'Contables e incontables')


def _t5():
    s = R(30, 70, 50, 40, C4, C4, .2, 4) + T(55, 130, 'box', MU, 12, 'middle', True)
    s += C(55, 56, 10, AC, AC, .6) + T(55, 30, 'on', AC, 14, 'middle', True)
    s += C(130, 90, 10, AC, AC, .6) + R(100, 70, 50, 40, C4, 'none', 1, 4) + T(125, 60, 'in', AC, 14, 'middle', True)
    s += R(180, 70, 50, 40, C4, C4, .2, 4) + C(205, 126, 10, AC, AC, .6) + T(205, 150, 'under', AC, 14, 'middle', True)
    s += R(250, 70, 50, 40, C4, C4, .2, 4) + C(320, 90, 10, AC, AC, .6) + T(300, 60, 'next to', AC, 14, 'middle', True)
    s += columna(380, 70, 70) + T(400, 180, 'Roman theatre', C3, 13, 'middle', True) + barco(440, 150, .7)
    return lienzo(520, 195, s, 'Preposiciones de lugar')


def _t6():
    s = P('M80 160c-30 -10 -20 -50 0 -60c-10 -30 10 -50 30 -40c10 20 -10 30 -6 50c4 30 -10 50 -24 50z', C2, 2.4, C2, .3) + T(90, 190, 'seahorse', C2, 14, 'middle', True)
    s += pajaro(220, 80, 3) + T(220, 130, 'can fly', C6, 14, 'middle', True) + pez(300, 80, 1) + T(340, 130, 'can swim', C6, 14, 'middle', True)
    s += T(400, 180, 'adjetivos sin -s: two big fish', MU, 13, 'middle', True)
    return lienzo(520, 200, s, 'Animales y can')


def _t7():
    s = sol(60, 60, 20) + T(60, 120, 'It’s hot', AMA, 14, 'middle', True) + nube(140, 70, .9, GR, True) + T(170, 130, 'It’s raining', C2, 14, 'middle', True)
    s += persona(300, 50, C4, 1) + bocadillo(340, 20, 170, 40, 'I’m wearing shorts', C4, 13)
    s += T(260, 175, 'present continuous: am / is / are + -ing (ahora)', FG, 14, 'middle', True)
    return lienzo(520, 190, s, 'Tiempo y presente continuo')


AMA = '#eab308'


def _t8():
    s = barco(40, 100, 1) + T(80, 140, 'go sailing', C2, 14, 'middle', True) + balon(200, 80, 22) + T(200, 140, 'play football', AC, 14, 'middle', True)
    s += persona(320, 40, C3, 1, 'arriba') + T(320, 140, 'do judo', C3, 14, 'middle', True)
    s += fraccion_barra(400, 60, 100, 20, 5, 5, C6) + T(520 - 10, 100, 'always', C6, 12, 'end') + fraccion_barra(400, 110, 100, 20, 5, 1, C4) + T(510, 150, 'sometimes', C4, 12, 'end')
    return lienzo(520, 165, s, 'Deportes y frecuencia')


def _t9():
    s = R(30, 40, 210, 60, C4, C4, .14, 10) + T(135, 78, 'play → played', C4, 20, 'middle', True)
    s += R(280, 40, 210, 60, AC, AC, .14, 10) + T(385, 78, 'is → was', AC, 20, 'middle', True)
    s += recta(80, 150, 400, -2, 0, 1, marcas=[], puntos=[(-2, C4, 'last weekend'), (-1, C4, 'yesterday'), (0, FG, 'today')])
    return lienzo(520, 190, s, 'Pasado simple')


def _t10():
    s = libro(30, 40, 160, 100, C3) + T(110, 30, 'Once upon a time…', C3, 15, 'middle', True)
    pares = [('go', 'went'), ('see', 'saw'), ('have', 'had'), ('eat', 'ate')]
    for k, (a, b) in enumerate(pares):
        s += T(290, 60 + k * 32, a, FG, 16, 'end', True) + L(300, 55 + k * 32, 360, 55 + k * 32, MU, 2, flecha=True) + T(370, 60 + k * 32, b, C4, 16, 'start', True)
    s += T(330, 196, 'irregulares: hay que aprenderlos', MU, 13, 'middle', True)
    return lienzo(520, 210, s, 'Verbos irregulares en un cuento')


def _t11():
    s = P('M30 60q80 -30 160 10t180 -10', '#2563eb', 6) + T(400, 56, 'Thames: longer', '#2563eb', 14, 'start', True)
    s += P('M30 120q60 -10 120 6', C2, 4) + T(160, 126, 'Segura', C2, 14, 'start', True)
    s += T(260, 175, 'long → longer than → the longest', FG, 15, 'middle', True)
    return lienzo(520, 195, s, 'Comparativos y superlativos')


def _t12():
    s = sol(60, 60, 20) + onda(20, 130, 200, 6, 3, C2, 2.6) + persona(140, 50, AC, .9, 'arriba')
    s += bocadillo(240, 30, 260, 44, 'I’m going to swim in the sea!', AC, 14)
    s += sobre(300, 110, 120, 70, C3) + T(360, 200, 'write a message', C3, 13, 'middle', True)
    return lienzo(520, 210, s, 'Planes con going to')


D = {
    1: ('Me and my family', _t1(), 'Be y have got son los dos verbos más útiles para presentarte.'),
    2: ('Dates and time', _t2(), 'Las fechas usan ordinales: the first of May.'),
    3: ('Present simple', _t3(), 'Con he, she e it el verbo lleva -s.'),
    4: ('Food', _t4(), 'Some en frases afirmativas; any en preguntas y negativas.'),
    5: ('Where is it?', _t5(), 'On = encima, in = dentro, under = debajo, next to = al lado.'),
    6: ('Animals', _t6(), 'Can para decir lo que un animal sabe hacer.'),
    7: ('Right now', _t7(), 'Lo que pasa ahora: I’m wearing…, It’s raining.'),
    8: ('Sports', _t8(), 'Always, usually, sometimes, never: lo a menudo que haces algo.'),
    9: ('The past', _t9(), 'Los verbos regulares añaden -ed; be pasa a was / were.'),
    10: ('Irregular verbs', _t10(), 'Go → went, see → saw: se aprenden de memoria.'),
    11: ('Comparing', _t11(), 'Comparativo con -er + than; superlativo con the + -est.'),
    12: ('Plans', _t12(), 'Para planes: I’m going to + verbo.'),
}
