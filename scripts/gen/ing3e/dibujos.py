from dib import *


def _linea_tiempo(y=110, x0=30, x1=490, now=None):
    now = now or (x0 + x1) / 2
    return L(x0, y, x1, y, FG, 2.4, flecha=True) + L(now, y - 10, now, y + 10, C5, 3) + T(now, y + 28, 'now', C5, 13, 'middle', True)


def _t1():
    s = caja(20, 20, 230, 90, 'Present simple', ['I study every day', 'routines, facts'], AC, 13)
    s += caja(270, 20, 230, 90, 'Present continuous', ["I'm studying now", 'right now, temporary'], C4, 13)
    s += ''.join(C(40 + k * 30, 150, 6, AC, AC) for k in range(7)) + T(130, 185, 'always, usually, every…', AC, 12, 'middle', True)
    s += L(300, 150, 480, 150, MU, 2) + R(370, 138, 50, 24, C4, C4, .3, 6) + T(395, 185, 'now, at the moment', C4, 12, 'middle', True)
    return lienzo(520, 200, s, 'Rutina frente a ahora mismo')


def _t2():
    s = _linea_tiempo(110, 30, 490, 450)
    s += R(120, 96, 200, 28, C2, C2, .2, 4) + T(220, 90, 'I was reading… (long)', C2, 13, 'middle', True)
    s += L(230, 70, 230, 130, C4, 3) + PG([(230, 60), (222, 72), (238, 72)], C4, C4, 1) + T(230, 50, 'the phone rang (short)', C4, 13, 'middle', True)
    s += T(150, 170, 'used to: hábito pasado que ya no existe', C6, 13, 'middle', True)
    return lienzo(520, 190, s, 'Past continuous interrumpido')


def _t3():
    s = _linea_tiempo(90, 30, 490, 380)
    s += C(120, 90, 7, AC, AC) + T(120, 70, 'yesterday', AC, 13, 'middle', True) + T(120, 130, 'past simple', AC, 13, 'middle', True)
    s += P('M200 90Q290 30 376 86', C6, 3, flecha=True) + T(290, 40, 'up to now', C6, 13, 'middle', True) + T(290, 130, 'present perfect', C6, 13, 'middle', True)
    s += T(260, 170, 'I visited Cartagena in 2020 · I have visited it twice', FG, 13, 'middle', True)
    return lienzo(520, 185, s, 'Momento concreto o hasta ahora')


def _t4():
    s = caja(20, 20, 150, 110, 'will', ['decisión al', 'momento', 'predicción'], AC, 13)
    s += caja(185, 20, 150, 110, 'be going to', ['plan ya', 'decidido'], C4, 13)
    s += caja(350, 20, 150, 110, 'present cont.', ['cita', 'organizada'], C6, 13)
    s += T(95, 160, "I'll help you!", AC, 13, 'middle', True) + T(260, 160, "I'm going to study", C4, 13, 'middle', True) + T(425, 160, "I'm meeting Ana", C6, 13, 'middle', True)
    return lienzo(520, 180, s, 'Tres futuros')


def _t5():
    s = grafico_barras(30, 30, 230, 130, [3, 5, 8], ['tall', 'taller', 'the tallest'], [C2, AC, C4], 8)
    s += caja(300, 20, 200, 80, 'Long adjectives', ['more expensive', 'the most expensive'], C3, 13)
    s += caja(300, 110, 200, 70, 'Quantifiers', ['much / many / a lot of'], C6, 13)
    return lienzo(520, 200, s, 'Comparar y destacar')


def _t6():
    s = caja(20, 20, 150, 80, 'can', ['capacidad', 'permiso'], AC, 13) + caja(185, 20, 150, 80, 'must', ['obligación', '(la pongo yo)'], C4, 13) + caja(350, 20, 150, 80, 'should', ['consejo'], C6, 13)
    s += caja(20, 115, 230, 70, "mustn't", ['prohibido'], C5, 13) + caja(270, 115, 230, 70, "don't have to", ['no es necesario'], C2, 13)
    return lienzo(520, 200, s, 'Modales y sus matices')


def _t7():
    s = cadena(20, 30, [('If + present', AC), ('will + verb', C6)], None, 150, 44, 30, 14) + T(366, 58, '1st: posible', AC, 13, 'start', True)
    s += cadena(20, 100, [('If + past', C4), ('would + verb', C3)], None, 150, 44, 30, 14) + T(366, 128, '2nd: imaginario', C4, 13, 'start', True)
    s += T(260, 180, 'If I had a boat, I would sail the Mar Menor.', FG, 13, 'middle', True)
    return lienzo(520, 195, s, 'Condicionales')


def _t8():
    s = cadena(20, 30, [('Somebody|built the bridge', AC), ('The bridge|was built', C4)], None, 190, 56, 60, 14)
    s += T(260, 120, 'be + participio', C4, 16, 'middle', True) + T(260, 150, '(by …) solo si importa quién lo hizo', MU, 13, 'middle', True)
    s += T(260, 180, 'The Roman Theatre was discovered in 1988.', FG, 13, 'middle', True)
    return lienzo(520, 195, s, 'De activa a pasiva')


def _t9():
    s = caja(20, 20, 150, 80, 'who', ['personas'], AC, 14) + caja(185, 20, 150, 80, 'which', ['cosas'], C4, 14) + caja(350, 20, 150, 80, 'where', ['lugares'], C6, 14)
    s += T(260, 140, 'The girl [who lives next door] is my cousin.', FG, 13, 'middle', True)
    s += T(260, 170, 'that sirve para personas y cosas', MU, 13, 'middle', True)
    return lienzo(520, 185, s, 'Pronombres relativos')


def _t10():
    s = persona(60, 40, AC, 1) + bocadillo(90, 10, 170, 40, '"I am hungry."', AC, 14)
    s += flecha(200, 100, 300, 100, MU, 2.4, 'un paso atrás')
    s += R(310, 80, 190, 44, C4, C4, .12, 8) + T(405, 107, 'She said she was hungry.', C4, 13, 'middle', True)
    s += lineas(260, 152, ['am → was · will → would · can → could'], FG, 13) + T(260, 178, 'today → that day · here → there', MU, 13, 'middle', True)
    return lienzo(520, 190, s, 'Estilo indirecto')


def _t11():
    s = cadena(20, 30, [('un', C4), ('help', AC), ('ful', C6)], None, 70, 44, 8, 16) + T(130, 100, 'unhelpful', FG, 14, 'middle', True)
    s += caja(270, 20, 230, 86, 'Phrasal verbs', ['look up · give up', 'turn off · find out'], C3, 13)
    s += T(130, 150, 'enjoy + -ing: I enjoy reading', C2, 13, 'middle', True) + T(390, 150, 'want + to: I want to go', C4, 13, 'middle', True)
    return lienzo(520, 175, s, 'Formar palabras y verbos con partícula')


def _t12():
    s = cadena(20, 30, ['Idea', 'Esquema', 'Borrador', 'Revisar'], None, 100, 44, 26, 14)
    s += sobre(30, 110, 80, 50, AC) + T(70, 182, 'email', AC, 12, 'middle', True)
    s += libro(160, 110, 80, 54, C4) + T(200, 182, 'story', C4, 12, 'middle', True)
    s += caja(290, 100, 210, 86, 'Opinion essay', ['intro · 2 reasons · conclusion', 'In my opinion…'], C6, 12)
    return lienzo(520, 200, s, 'Escribir con un plan')


D = {
    1: ('Present simple y continuous', _t1(), 'Rutinas con el simple; lo que pasa ahora con el continuous.'),
    2: ('Contar el pasado', _t2(), 'La acción larga (continuous) se ve interrumpida por la corta (simple).'),
    3: ('¿Cuándo?', _t3(), 'Si dices cuándo, past simple; si importa hasta ahora, present perfect.'),
    4: ('El futuro', _t4(), 'Decisión al momento, plan o cita: cada uno tiene su forma.'),
    5: ('Comparar', _t5(), 'Adjetivos cortos con -er/-est; largos con more/most.'),
    6: ('Modales', _t6(), "Ojo: mustn't prohíbe; don't have to solo dice que no hace falta."),
    7: ('Condicionales', _t7(), 'El tiempo verbal dice si la situación es posible o imaginaria.'),
    8: ('La pasiva', _t8(), 'Lo importante pasa a ser el sujeto.'),
    9: ('Relativas', _t9(), 'Who para personas, which para cosas, where para lugares.'),
    10: ('Reported speech', _t10(), 'Al contarlo después, los tiempos dan un paso atrás.'),
    11: ('Vocabulario', _t11(), 'Prefijos y sufijos cambian el significado; algunos verbos piden -ing y otros to.'),
    12: ('Leer y escribir', _t12(), 'Cada texto tiene su estructura: planifícala antes de escribir.'),
}
