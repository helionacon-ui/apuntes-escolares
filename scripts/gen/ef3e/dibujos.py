from dib import *


def _t1():
    s = grafico_barras(30, 30, 260, 130, [60, 45, 30, 60, 90, 120, 60], ['L', 'M', 'X', 'J', 'V', 'S', 'D'], [C6] * 7, 120)
    y60 = 30 + 130 - 130 * 60 / 120
    s += L(30, y60, 290, y60, C5, 2, '6 4') + T(296, y60 + 4, '60 min', C5, 12, 'start', True)
    s += caja(360, 30, 140, 140, 'Beneficios', ['corazón', 'huesos', 'ánimo', 'sueño'], AC, 12)
    return lienzo(520, 200, s, 'Actividad física semanal')


def _t2():
    s = ejes(50, 20, 280, 160, 'tiempo', 'forma')
    s += curva([(60, 120), (95, 150), (130, 110), (165, 100), (200, 130), (240, 90), (280, 80), (320, 60)], AC)
    s += T(95, 172, 'esfuerzo', C4, 12, 'middle', True) + T(165, 90, 'descanso', C6, 12, 'middle', True) + T(270, 66, 'supercompensación', C3, 12, 'middle', True)
    s += caja(360, 30, 140, 140, 'Principios', ['progresión', 'continuidad', 'individualidad', 'recuperación'], C3, 12)
    return lienzo(520, 210, s, 'Principio de supercompensación')


def _t3():
    s = corazon(60, 60, 1.5) + T(100, 120, 'FC máx ≈ 220 − edad', C5, 14, 'middle', True)
    zonas = [('suave', 50, C2), ('aeróbica', 70, C6), ('intensa', 85, AM), ('máxima', 100, C5)]
    for k, (t, p, c) in enumerate(zonas):
        s += R(240, 160 - k * 36, 260, 32, c, c, .2, 4) + T(250, 181 - k * 36, f'{t}', c, 13, 'start', True) + T(490, 181 - k * 36, f'< {p} %', MU, 12, 'end')
    s += T(100, 160, '15 s × 4 = pulsaciones/min', MU, 12, 'middle', True)
    return lienzo(520, 205, s, 'Zonas de frecuencia cardiaca')


def _t4():
    s = persona(70, 100, AC, .9, 'lado') + L(40, 150, 110, 150, MU, 2) + T(75, 180, 'sentadilla', AC, 12, 'middle', True)
    s += L(160, 130, 260, 116, C4, 3) + C(270, 112, 9, C4, C4, .2) + L(180, 130, 180, 148, C4, 3) + L(240, 120, 240, 148, C4, 3) + T(215, 180, 'flexión', C4, 12, 'middle', True)
    s += L(310, 140, 400, 140, C6, 3) + C(410, 134, 9, C6, C6, .2) + L(320, 140, 320, 150, C6, 3) + L(380, 140, 380, 150, C6, 3) + T(360, 180, 'plancha', C6, 12, 'middle', True)
    s += T(260, 40, 'tu propio peso como carga · técnica antes que cantidad', FG, 13, 'middle', True)
    return lienzo(520, 195, s, 'Autocargas')


def _t5():
    s = cadena(20, 40, [('Calentar|10-15 min', C4), ('Parte|principal', AC), ('Vuelta a la|calma', C6)], None, 140, 56, 30, 13)
    s += T(260, 140, 'estiramiento suave: 20-30 s, sin rebotes y sin dolor', FG, 13, 'middle', True)
    s += T(260, 168, 'calentar sube la temperatura y reduce lesiones', MU, 13, 'middle', True)
    return lienzo(520, 185, s, 'Estructura de una sesión')


def _t6():
    s = ''
    dias = ['L', 'M', 'X', 'J', 'V', 'S', 'D']
    act = [('correr', C6), ('fuerza', AC), ('descanso', MU), ('correr', C6), ('fuerza', AC), ('deporte', C4), ('descanso', MU)]
    for k, (d, (a, c)) in enumerate(zip(dias, act)):
        x = 20 + k * 69
        s += R(x, 30, 62, 30, MU, MU, .12, 4) + T(x + 31, 50, d, FG, 13, 'middle', True) + R(x, 66, 62, 50, c, c, .15, 4) + T(x + 31, 96, a, c, 11, 'middle', True)
    s += T(260, 150, 'FITT: frecuencia · intensidad · tiempo · tipo', FG, 13, 'middle', True)
    s += T(260, 176, 'empieza por algo que te guste', MU, 13, 'middle', True)
    return lienzo(520, 190, s, 'Plan semanal')


def _t7():
    s = C(110, 100, 80, MU, 'var(--surface,#fff)', 1, 2) + sector(110, 100, 78, 0, 180, C6, .3) + sector(110, 100, 78, 180, 270, C4, .3) + sector(110, 100, 78, 270, 360, C2, .3)
    s += T(150, 100, 'verdura y', C6, 12, 'middle', True) + T(150, 116, 'fruta', C6, 12, 'middle', True) + T(80, 140, 'proteína', C4, 12, 'middle', True) + T(78, 76, 'cereales', C2, 12, 'middle', True)
    s += vaso(240, 60, 50, 80, .8, C2) + T(265, 170, 'agua', C2, 13, 'middle', True)
    s += caja(330, 30, 170, 130, 'Descanso', ['8-10 horas', 'pantallas fuera', 'antes de dormir'], C3, 12)
    return lienzo(520, 195, s, 'Plato saludable, agua y sueño')


def _t8():
    s = cadena(20, 30, [('Proteger', C4), ('Avisar|112', C5), ('Socorrer', C6)], None, 140, 56, 30, 15)
    s += caja(20, 110, 230, 80, 'PLS', ['posición lateral', 'de seguridad'], AC, 13) + caja(270, 110, 230, 80, 'RCP', ['30 compresiones', '+ 2 ventilaciones'], C5, 13)
    return lienzo(520, 205, s, 'Conducta PAS y primeros auxilios')


def _t9():
    s = R(20, 20, 300, 170, C6, C6, .06, 6) + L(170, 20, 170, 190, C6, 2) + C(170, 105, 30, C6, 'none', 1, 2)
    s += persona(80, 50, AC, .6) + persona(120, 120, AC, .6) + persona(220, 70, C4, .6) + persona(260, 130, C4, .6)
    s += balon(94, 60, 6) + P('M98 64Q110 90 118 116', AC, 2, dash='4 4', flecha=True)
    s += caja(340, 20, 160, 170, 'Decidir', ['¿paso, bote', 'o tiro?', 'ocupar espacios', 'libres', 'ayudas'], C3, 12)
    return lienzo(520, 205, s, 'Táctica: tomar decisiones')


def _t10():
    s = lineas(80, 60, ['1 2 3 4', '5 6 7 8'], C4, 20, 'middle', 30, True) + T(80, 130, 'contar en ochos', MU, 12, 'middle', True)
    s += persona(220, 50, C3, 1, 'arriba') + persona(290, 50, C5, 1, 'lado') + persona(360, 50, C6, 1, 'saluda')
    s += T(290, 160, 'coreografía: pasos encadenados al ritmo', FG, 13, 'middle', True)
    return lienzo(520, 180, s, 'Ritmo y danza')


def _t11():
    s = R(30, 30, 200, 150, MU, 'var(--surface,#fff)', 1, 4) + P('M50 160q50 -80 100 -50t60 -60', C4, 2.4, dash='6 4')
    s += PG([(200, 40), (214, 64), (186, 64)], C5, C5, .5) + PG([(140, 100), (154, 124), (126, 124)], C5, C5, .5) + T(130, 200, 'mapa con balizas', MU, 12, 'middle', True)
    s += brujula(310, 100, 46) + caja(380, 40, 120, 120, 'Orientar', ['el norte del', 'mapa con el', 'de la brújula'], C2, 12)
    return lienzo(520, 210, s, 'Orientación')


def _t12():
    s = persona(70, 40, AC, 1, 'saluda') + persona(140, 40, C4, 1, 'saluda') + T(105, 150, 'respeto al rival', MU, 12, 'middle', True)
    s += caja(200, 20, 300, 130, 'El deporte enseña', ['cooperar y esforzarse', 'gestionar la derrota', 'mirar el deporte con', 'espíritu crítico'], C6, 12)
    return lienzo(520, 170, s, 'Deporte y valores')


D = {
    1: ('Moverse cada día', _t1(), 'La línea marca los 60 minutos diarios recomendados a tu edad.'),
    2: ('Entrenar', _t2(), 'Tras el esfuerzo y el descanso, el cuerpo queda un poco mejor que antes.'),
    3: ('Resistencia', _t3(), 'Controlando el pulso sabes en qué zona trabajas.'),
    4: ('Fuerza', _t4(), 'Ejercicios con tu propio peso, bien hechos.'),
    5: ('Calentar y estirar', _t5(), 'Toda sesión empieza calentando y acaba volviendo a la calma.'),
    6: ('Planificar', _t6(), 'Alternar tipos de actividad y descansos.'),
    7: ('Alimentación y descanso', _t7(), 'Medio plato de verdura y fruta, agua y dormir bien.'),
    8: ('Primeros auxilios', _t8(), 'Primero protegerse, luego avisar y después socorrer.'),
    9: ('Táctica', _t9(), 'Jugar bien es decidir bien.'),
    10: ('Expresión', _t10(), 'La música se cuenta en ochos; la coreografía se aprende por bloques.'),
    11: ('Medio natural', _t11(), 'Orienta el mapa antes de decidir el camino.'),
    12: ('Deporte y sociedad', _t12(), 'Ganar, perder y respetar.'),
}
