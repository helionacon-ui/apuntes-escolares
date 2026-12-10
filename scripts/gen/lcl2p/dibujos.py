from dib import *


def _t1():
    s = persona(90, 60, AC, 1.1, 'saluda') + bocadillo(130, 20, 140, 44, '¡Buenos días!', AC, 15)
    s += persona(420, 60, C4, 1.1)
    s += bocadillo(270, 110, 120, 40, 'Te escucho', C4, 14)
    s += T(250, 200, 'Habla uno y escucha el otro: luego cambiamos', FG, 15, 'middle', True)
    return lienzo(520, 215, s, 'Dos personas conversan por turnos')


def _t2():
    s = ''
    letras = 'abcdefghijklmnñopqrstuvwxyz'
    for k, l in enumerate(letras):
        x, y = 20 + (k % 14) * 35, 40 + (k // 14) * 50
        voc = l in 'aeiou'
        s += R(x, y, 30, 38, C5 if voc else AC, C5 if voc else AC, .2 if voc else .08, 6, 1.6) + T(x + 15, y + 26, l, C5 if voc else FG, 20, 'middle', voc or l == 'ñ')
    s += etiqueta(130, 170, 'vocales: a e i o u', C5) + etiqueta(370, 170, 'las demás: consonantes', AC)
    return lienzo(520, 190, s, 'El abecedario con las vocales marcadas')


def _t3():
    s = ''
    for k, (sil, c) in enumerate((('Car', AC), ('ta', C4), ('ge', C6), ('na', C3))):
        s += R(30 + k * 110, 50, 100, 60, c, c, .18, 14, 2.4) + T(80 + k * 110, 92, sil, c, 30, 'middle', True)
        s += P(f'M{55 + k * 110} 130q25 22 50 0', MU, 2.4) + T(80 + k * 110, 160, '¡plas!', MU, 15, 'middle', True)
    s += T(250, 200, 'Car-ta-ge-na: 4 palmadas = 4 sílabas', FG, 16, 'middle', True)
    return lienzo(520, 215, s, 'Las sílabas de Cartagena con palmadas')


def _t4():
    s = libro(16, 50, 130, 90, C3) + cadena(160, 40, ['Antes|miro el dibujo', 'Mientras|leo despacio', 'Después|lo cuento'], None, 110, 60, 14, 13)
    s += T(260, 190, 'Leer bien es pensar antes, durante y después', FG, 15, 'middle', True)
    return lienzo(520, 210, s, 'Las tres fases de la lectura')


def _t5():
    s = R(30, 30, 200, 150, C4, 'var(--surface,#fff)', 1, 6) + T(130, 60, 'Lista de la compra', C4, 15, 'middle', True)
    s += ''.join(check(55, 88 + k * 28) + T(76, 94 + k * 28, t, FG, 15, 'start') for k, t in enumerate(('pan', 'leche', 'limones')))
    s += sobre(290, 60, 150, 90, C5) + T(365, 180, 'una invitación', C5, 14, 'middle', True)
    return lienzo(520, 200, s, 'Textos de cada día: una lista y una invitación')


def _t6():
    s = etiqueta(130, 40, 'nombres comunes', AC) + etiqueta(390, 40, 'nombres propios', C4)
    s += C(70, 100, 20, AC, AC, .2) + T(70, 140, 'gato', FG, 15) + casa(130, 90, 56, 42) + T(158, 150, 'casa', FG, 15)
    s += persona(350, 80, C4, .8) + T(350, 160, 'Lucía', C4, 16, 'middle', True) + T(440, 120, 'Cartagena', C4, 16, 'middle', True)
    s += T(260, 200, 'Los propios empiezan con MAYÚSCULA', FG, 15, 'middle', True)
    return lienzo(520, 215, s, 'Nombres comunes y propios')


def _t7():
    s = onda(20, 90, 200, 10, 3, C2, 3) + onda(20, 110, 200, 10, 3, C2, 3, 1) + T(120, 60, 'el mar azul', C2, 16, 'middle', True)
    s += T(120, 150, '«azul» dice cómo es', MU, 13)
    s += cadena(260, 60, ['ayer|nadé', 'hoy|nado', 'mañana|nadaré'], None, 74, 56, 14, 14)
    s += T(390, 150, 'la acción cambia con el tiempo', MU, 13)
    return lienzo(520, 175, s, 'Palabras que dicen cómo es y qué hacemos')


def _t8():
    s = bocadillo(20, 40, 140, 50, 'Llueve.', AC, 18) + T(90, 130, 'cuenta algo', AC, 13, 'middle', True)
    s += bocadillo(185, 40, 150, 50, '¿Vienes a jugar?', C4, 16) + T(260, 130, 'pregunta ¿?', C4, 13, 'middle', True)
    s += bocadillo(360, 40, 140, 50, '¡Qué gol!', C6, 18) + T(430, 130, 'exclamación ¡!', C6, 13, 'middle', True)
    s += T(260, 180, 'Toda frase empieza con mayúscula y termina con un signo', FG, 14)
    return lienzo(520, 200, s, 'Tres tipos de frase')


def _t9():
    s = cara(70, 80, 30, 'feliz') + T(70, 140, 'bonito', FG, 15) + T(130, 86, '=', FG, 26, 'middle', True) + cara(190, 80, 30, 'feliz', C5) + T(190, 140, 'precioso', FG, 15)
    s += T(130, 180, 'sinónimos', AC, 15, 'middle', True)
    s += sol(330, 80, 22) + T(330, 140, 'caliente', C4, 15) + T(395, 86, '≠', FG, 26, 'middle', True) + R(440, 60, 40, 40, C2, C2, .25, 6) + T(460, 140, 'frío', C2, 15)
    s += T(395, 180, 'antónimos', C4, 15, 'middle', True)
    return lienzo(520, 200, s, 'Sinónimos y antónimos')


def _t10():
    s = etiqueta(90, 40, 'qu', AC) + T(90, 80, 'queso', FG, 22) + etiqueta(260, 40, 'rr / r', C4) + T(260, 80, 'perro · pero', FG, 22)
    s += etiqueta(430, 40, 'mp · mb', C6) + T(430, 80, 'campo · hombre', FG, 20)
    s += R(40, 120, 440, 60, C5, C5, .08, 10) + T(260, 158, 'Mayúscula al empezar  ·  punto al terminar.', C5, 17, 'middle', True)
    return lienzo(520, 200, s, 'Reglas de ortografía')


def _t11():
    s = cadena(30, 60, [('Principio|¿quién y dónde?', AC), ('Problema|¿qué pasa?', C4), ('Final|¿cómo acaba?', C6)], None, 140, 70, 30, 15)
    s += libro(200, 150, 110, 50, C3)
    return lienzo(520, 210, s, 'Las tres partes de un cuento')


def _t12():
    s = bocadillo(30, 30, 210, 80, '', C3, 15, lineas_=['Blanca por dentro,', 'verde por fuera…', '¿qué es?'])
    s += P('M300 110c0 -40 40 -60 80 -60s80 20 80 60c0 30 -30 50 -80 50s-80 -20 -80 -50z', C6, 2.4, C6, .25) + P('M380 50q4 -16 14 -22', C6, 3) + T(380, 200, '¡la pera!', C6, 15, 'middle', True)
    s += nota(90, 180, C3, True) + nota(130, 170, C3) + T(200, 190, 'rima y ritmo', C3, 14, 'start', True)
    return lienzo(520, 215, s, 'Una adivinanza')


D = {
    1: ('Hablar y escuchar', _t1(), 'Para entenderse hace falta alguien que habla y alguien que escucha con atención.'),
    2: ('El abecedario', _t2(), 'Las vocales van en rosa. La ñ es una letra del español.'),
    3: ('Palmadas de sílabas', _t3(), 'Da una palmada por cada golpe de voz: eso es una sílaba.'),
    4: ('Antes, durante y después', _t4(), 'Mira el título y el dibujo, lee despacio y luego cuéntalo con tus palabras.'),
    5: ('Escribir para algo', _t5(), 'Cada texto sirve para algo: recordar, invitar, avisar…'),
    6: ('Comunes y propios', _t6(), 'Los nombres propios dicen cómo se llama una persona, un animal o un lugar.'),
    7: ('Cómo es y qué hace', _t7(), 'Unas palabras dicen cómo son las cosas y otras, lo que hacemos.'),
    8: ('Contar, preguntar, exclamar', _t8(), 'Fíjate en los signos: ¿? para preguntar y ¡! para exclamar.'),
    9: ('Igual y contrario', _t9(), 'Sinónimos: significan casi lo mismo. Antónimos: lo contrario.'),
    10: ('Sin faltas', _t10(), 'Sonidos con truco: qu, rr, m antes de p y b.'),
    11: ('Un cuento tiene 3 partes', _t11(), 'Principio, problema y final.'),
    12: ('Jugar con las palabras', _t12(), 'Las adivinanzas dan pistas; los poemas tienen ritmo y rima.'),
}
