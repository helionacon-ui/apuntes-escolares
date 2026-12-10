from dib import *


def _t1():
    s = cadena(20, 30, [('latín', C4), ('latín vulgar', AC), ('castellano', C6)], None, 140, 46, 30, 14)
    s += T(260, 110, 'también: catalán, gallego, francés, italiano…', MU, 13, 'middle', True)
    s += R(60, 130, 400, 50, MU, 'var(--surface,#fff)', 1, 4) + T(260, 162, 'SPQR · CARTHAGO NOVA', FG, 20, 'middle', True)
    return lienzo(520, 195, s, 'Del latín a las lenguas romances')


def _t2():
    s = R(20, 30, 220, 44, AC, AC, .12, 8) + T(130, 58, 'puella poetam videt', AC, 16, 'middle', True)
    s += R(280, 30, 220, 44, C4, C4, .12, 8) + T(390, 58, 'poetam puella videt', C4, 16, 'middle', True)
    s += T(260, 104, 'mismo significado: la terminación manda', FG, 13, 'middle', True)
    s += etiqueta(110, 150, '-a: nominativo (sujeto)', C6, 13) + etiqueta(380, 150, '-am: acusativo (CD)', C3, 13)
    return lienzo(520, 175, s, 'Los casos de la primera declinación')


def _t3():
    s = caja(20, 20, 150, 100, '2.ª declinación', ['dominus, -i', 'templum, -i'], AC, 13)
    s += caja(185, 20, 150, 100, 'Adjetivos', ['bonus, -a, -um'], C4, 13)
    s += caja(350, 20, 150, 100, 'Concordancia', ['caso, género', 'y número'], C6, 13)
    s += T(260, 160, 'dominus bonus · puella bona · templum bonum', FG, 14, 'middle', True)
    return lienzo(520, 180, s, 'Segunda declinación y adjetivos')


def _t4():
    s = ''
    for k, (p, t) in enumerate([('-o', 'yo'), ('-s', 'tú'), ('-t', 'él/ella'), ('-mus', 'nosotros'), ('-tis', 'vosotros'), ('-nt', 'ellos')]):
        x = 30 + (k % 3) * 160
        y = 30 + (k // 3) * 60
        s += R(x, y, 140, 46, COLS[k], COLS[k], .14, 8) + T(x + 70, y + 22, ['amo', 'amas', 'amat', 'amamus', 'amatis', 'amant'][k], COLS[k], 15, 'middle', True) + T(x + 70, y + 40, t, MU, 11, 'middle')
    s += T(260, 170, 'la terminación dice quién: el sujeto puede omitirse', FG, 13, 'middle', True)
    return lienzo(520, 185, s, 'Desinencias personales')


def _t5():
    s = R(30, 30, 200, 60, AC, AC, .14, 8) + T(130, 58, 'rex, regis', AC, 20, 'middle', True) + T(130, 80, 'nominativo, genitivo', MU, 11, 'middle')
    s += flecha(236, 60, 300, 60, MU, 2.4, 'tema') + R(310, 30, 180, 60, C4, C4, .14, 8) + T(400, 66, 'reg-', C4, 22, 'middle', True)
    s += T(260, 140, 'reg- + es = reges (los reyes)', FG, 15, 'middle', True) + T(260, 170, 'el enunciado completo es imprescindible', MU, 12, 'middle', True)
    return lienzo(520, 185, s, 'La tercera declinación')


def _t6():
    s = caja(20, 20, 230, 90, '+ acusativo', ['ad, in (hacia), per'], AC, 13) + caja(270, 20, 230, 90, '+ ablativo', ['cum, in (en), ex, a/ab'], C4, 13)
    s += T(260, 145, 'in urbe (en la ciudad) · in urbem (a la ciudad)', FG, 14, 'middle', True)
    s += T(260, 172, '4.ª: manus, -us · 5.ª: res, rei', MU, 13, 'middle', True)
    return lienzo(520, 185, s, 'Preposiciones y casos')


def _t7():
    s = L(30, 90, 490, 90, FG, 2.4, flecha=True)
    for x, t, m, c in ((90, 'amabam', 'imperfecto -ba-', C2), (260, 'amo', 'presente', AC), (420, 'amabo', 'futuro -b-', C6)):
        s += C(x, 90, 7, c, c) + T(x, 66, t, c, 16, 'middle', True) + T(x, 120, m, MU, 12, 'middle', True)
    s += T(150, 170, 'perfecto: amavi (amé)', C4, 14, 'middle', True) + T(380, 170, 'pronombres: ego, tu, is…', C3, 13, 'middle', True)
    return lienzo(520, 190, s, 'Tiempos verbales')


def _t8():
    s = cadena(20, 40, ['1. Verbo', '2. Sujeto|(nominativo)', '3. CD|(acusativo)', '4. Resto'], None, 106, 56, 16, 13)
    s += T(260, 140, 'después, escríbelo en buen castellano', FG, 14, 'middle', True)
    s += T(260, 168, 'coordinadas: et, sed, aut', MU, 13, 'middle', True)
    return lienzo(520, 185, s, 'Método para traducir')


def _t9():
    s = cadena(20, 30, [('FILIUM', C4), ('fijo', AC), ('hijo', C6)], None, 110, 46, 30, 16)
    s += T(105, 100, 'F- → h-', MU, 13, 'middle', True)
    s += cadena(20, 120, [('OCULUM', C4), ('oclo', AC), ('ojo', C6)], None, 110, 46, 30, 16)
    s += T(465, 80, 'latinismos:', C3, 13, 'middle', True) + lineas(465, 104, ['ad hoc', 'in situ', 'déficit'], FG, 13)
    return lienzo(520, 185, s, 'Del latín al castellano')


def _t10():
    s = L(20, 100, 500, 100, FG, 3)
    for x, f, t, c in ((40, '753 a. C.', 'Monarquía', C3), (200, '509 a. C.', 'República', C2), (360, '27 a. C.', 'Imperio', C4)):
        s += R(x, 70, 140, 30, c, c, .2, 6) + T(x + 70, 91, t, c, 14, 'middle', True) + T(x + 70, 124, f, MU, 12, 'middle', True)
    s += T(260, 170, 'de aldea junto al Tíber a dueña del Mediterráneo', FG, 13, 'middle', True)
    return lienzo(520, 185, s, 'Etapas de la historia de Roma')


def _t11():
    s = columna(40, 40, 120, 40) + columna(100, 40, 120, 40) + P('M30 40h130l-65 -24z', MU, 2, GR, .3) + T(95, 186, 'foro', MU, 12, 'middle', True)
    s += caja(200, 20, 140, 120, 'Dioses', ['Júpiter', 'Juno', 'Minerva', 'Neptuno'], C3, 12)
    s += caja(360, 20, 140, 120, 'Ocio', ['termas', 'teatro', 'circo'], C4, 12)
    return lienzo(520, 200, s, 'Vida cotidiana y mitos')


def _t12():
    s = arco(40, 60, 80, 100, MU) + arco(130, 60, 80, 100, MU) + arco(220, 60, 80, 100, MU) + P('M30 60h280', MU, 3)
    s += T(170, 190, 'Teatro Romano de Cartagena (s. I a. C.)', C4, 13, 'middle', True)
    s += caja(340, 20, 160, 140, 'Carthago Nova', ['fundada por', 'cartagineses', 'romana desde', '209 a. C.'], C2, 12)
    return lienzo(520, 205, s, 'Carthago Nova')


D = {
    1: ('Origen del latín', _t1(), 'El castellano es latín que ha ido cambiando.'),
    2: ('Los casos', _t2(), 'En latín la terminación dice quién hace qué, no el orden.'),
    3: ('Más declinaciones', _t3(), 'El adjetivo concuerda con el sustantivo en caso, género y número.'),
    4: ('El verbo', _t4(), 'Seis personas, seis terminaciones.'),
    5: ('Tercera declinación', _t5(), 'El genitivo descubre el tema.'),
    6: ('Preposiciones', _t6(), 'Con acusativo, movimiento hacia; con ablativo, lugar en donde.'),
    7: ('Tiempos', _t7(), 'Cada tiempo tiene una marca fácil de reconocer.'),
    8: ('Traducir', _t8(), 'Primero el verbo, luego el sujeto, después el resto.'),
    9: ('Evolución', _t9(), 'Los cambios siguen reglas.'),
    10: ('Historia de Roma', _t10(), 'Monarquía, República e Imperio.'),
    11: ('Vida romana', _t11(), 'Ciudades con foro, termas y teatro; muchos dioses.'),
    12: ('Hispania', _t12(), 'Cartagena conserva un gran teatro romano.'),
}
