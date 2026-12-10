from dib import *


def _t1():
    s = persona(70, 60, AC, 1.1, 'lado', pierna='corre') + corazon(70, 30, .7)
    s += grafico_barras(170, 30, 200, 130, [60, 20], ['moverte', 'pantallas'], [C6, C5], 60)
    s += T(270, 190, 'al menos 60 minutos de movimiento al día', FG, 14, 'middle', True)
    s += P('M420 160h80v-30h-70z', C3, 2.4, C3, .2) + T(460, 120, 'menos sofá', C3, 13, 'middle', True)
    return lienzo(520, 205, s, 'Moverse cada día')


def _t2():
    s = persona(60, 60, AC, 1, 'lado', pierna='corre') + T(60, 160, 'correr', AC, 13, 'middle', True)
    s += persona(160, 40, C6, 1, 'arriba') + P('M130 140q30 -50 60 0', C6, 2, dash='4 4') + T(160, 160, 'saltar', C6, 13, 'middle', True)
    s += P('M270 90a26 26 0 1 1 -1 0', C3, 3, flecha=True) + T(270, 160, 'girar', C3, 13, 'middle', True)
    s += persona(380, 60, C4, 1, 'arriba') + balon(420, 50, 10) + P('M430 50q40 -20 70 20', C4, 2, dash='4 4', flecha=True) + T(420, 160, 'lanzar', C4, 13, 'middle', True)
    return lienzo(520, 180, s, 'Habilidades motrices básicas')


def _t3():
    s = ''
    for k, (t, c, x) in enumerate((('resistencia', C6, 20), ('velocidad', C4, 145), ('fuerza', AC, 270), ('flexibilidad', C3, 395))):
        s += R(x, 30, 110, 40, c, c, .16, 10) + T(x + 55, 56, t, c, 13, 'middle', True)
    s += corazon(100, 140, 1.4) + T(100, 196, 'mano en el pecho: cuenta', C5, 12, 'middle', True)
    s += cronometro(250, 140, 30) + T(250, 196, '15 segundos × 4', FG, 12, 'middle', True)
    s += T(420, 140, '30 × 4 =', FG, 16, 'middle', True) + T(420, 164, '120 pulsaciones', C5, 15, 'middle', True)
    return lienzo(520, 210, s, 'Capacidades físicas y pulsaciones')


def _t4():
    s = cadena(20, 40, [('Calentamiento|trotar, mover', C4), ('Parte principal|el juego', AC), ('Vuelta a la calma|andar, estirar', C6)], None, 150, 60, 20, 13)
    s += P('M60 180q-10 -30 10 -40h30q20 10 10 40z', C2, 2.4, C2, .2) + T(80, 200, 'camiseta de recambio', MU, 12, 'middle', True)
    s += gota(260, 150, 1) + T(270, 200, 'ducha', MU, 12, 'middle', True)
    s += persona(420, 120, C3, .7, 'arriba') + T(420, 200, 'estirar sin rebotes', MU, 12, 'middle', True)
    return lienzo(520, 210, s, 'Partes de una sesión e higiene')


def _t5():
    s = P('M40 110q20 -60 60 -50q-30 10 -40 60z', AMA, 2.4, AMA, .5) + T(70, 140, 'plátano: energía', FG, 13, 'middle', True)
    s += vaso(180, 50, 50, 70, .8, C2) + T(205, 140, 'agua a menudo', C2, 13, 'middle', True)
    s += P('M300 60a30 30 0 1 0 30 40a24 24 0 1 1 -30 -40z', C3, 2.4, C3, .3) + T(330, 140, 'dormir 9-11 h', C3, 13, 'middle', True)
    s += termometro(450, 30, 80, .85, C4, '38 °C')
    return lienzo(520, 165, s, 'Alimentación, hidratación y descanso')


AMA = '#eab308'


def _t6():
    s = ''
    for k, (dx, dy) in enumerate(((0, 0), (0, 1), (1, 0), (0, 2), (1, 2), (0, 3), (0, 4))):
        s += R(40 + dx * 46 + (23 if dy in (1, 3) else 0) * 0, 170 - dy * 34, 46, 34, MU, 'none', 1, 0, 1.6) + T(63 + dx * 46, 192 - dy * 34, str(k + 1), MU, 13)
    s += P('M200 150q90 -110 180 0', C4, 3) + persona(290, 70, C6, .9, 'arriba')
    s += T(420, 80, 'rayuela, comba,', FG, 13, 'start', True) + T(420, 100, 'pañuelo…', FG, 13, 'start', True)
    return lienzo(520, 215, s, 'Juegos populares')


def _t7():
    s = R(20, 20, 480, 180, C6, C6, .06, 8) + L(260, 20, 260, 200, C6, 2) + C(260, 110, 30, C6, 'none', 1, 2)
    s += persona(120, 70, AC, .8) + persona(200, 120, AC, .8) + persona(330, 90, C4, .8) + persona(420, 60, C4, .8)
    s += balon(140, 80, 8) + P('M140 80Q180 70 200 118', AC, 2.4, dash='5 4', flecha=True)
    s += T(120, 190, 'desmárcate y pide el balón', AC, 12, 'middle', True)
    return lienzo(520, 215, s, 'Pasar y desmarcarse')


def _t8():
    s = L(20, 160, 500, 160, FG, 2) + ''.join(L(20, 160 - k * 20, 500, 160 - k * 20, LN, 1) for k in range(1, 3))
    s += persona(80, 70, AC, 1, 'lado', pierna='corre') + persona(150, 70, C4, 1, 'lado', pierna='corre') + R(108, 88, 20, 6, AMA, AMA, 1, 2, 1) + T(118, 190, 'relevo: el testigo', MU, 12, 'middle', True)
    s += L(300, 160, 300, 120, C4, 3) + P('M300 140q40 -40 80 0', C6, 2, dash='4 4') + E(390, 162, 8, 4, FG) + flecha(300, 180, 382, 180, C6, 2, 'medimos')
    return lienzo(520, 200, s, 'Atletismo: relevos y salto de longitud')


def _t9():
    s = persona(80, 60, C4, 1, 'arriba') + T(80, 160, 'soy un árbol', MU, 12, 'middle', True)
    s += persona(220, 60, C5, 1, 'lado') + persona(270, 60, AC, 1, 'lado') + T(245, 160, 'parranda en parejas', MU, 12, 'middle', True)
    s += lineas(420, 60, ['1, 2, 3, 4,', '5, 6, 7, 8'], C3, 18, 'middle', 26, True) + T(420, 130, 'contamos en ochos', MU, 12, 'middle', True)
    return lienzo(520, 180, s, 'Expresión corporal y danza')


def _t10():
    s = montana(20, 170, 180, 120) + P('M40 170q40 -40 60 -60t50 -70', C4, 2.4, dash='6 6') + brujula(300, 90, 46)
    s += sol(440, 80, 18) + T(440, 140, 'sale por el este', AMA, 12, 'middle', True)
    s += T(300, 170, 'la aguja roja señala el norte', C4, 13, 'middle', True)
    return lienzo(520, 190, s, 'Orientarse en la naturaleza')


def _t11():
    s = cadena(30, 40, [('Proteger', C4), ('Avisar|112', C5), ('Socorrer', C6)], None, 130, 60, 30, 16)
    s += movil(60, 120, 40, 70) + T(80, 162, '112', C5, 14, 'middle', True) + T(260, 160, 'PAS: primero me protejo yo', FG, 15, 'middle', True)
    return lienzo(520, 200, s, 'La conducta PAS')


def _t12():
    s = persona(90, 50, AC, 1.1, 'saluda') + persona(170, 50, C4, 1.1, 'saluda') + T(130, 170, 'nos damos la mano', MU, 13, 'middle', True)
    s += cara(320, 90, 30, 'serio', C5) + flecha(360, 90, 410, 90, C6, 2.4, '10, 9, 8…') + cara(450, 90, 30, 'feliz')
    s += T(390, 170, 'si me enfado, cuento hasta diez', MU, 13, 'middle', True)
    return lienzo(520, 190, s, 'Juego limpio y emociones')


D = {
    1: ('Moverse es salud', _t1(), 'Mucho movimiento y poca pantalla.'),
    2: ('Las habilidades', _t2(), 'Correr, saltar, girar y lanzar: la base de todos los deportes.'),
    3: ('Capacidades y pulso', _t3(), 'Cuenta tus pulsaciones 15 segundos y multiplica por 4.'),
    4: ('Una sesión', _t4(), 'Calentar, jugar y volver a la calma. Luego, higiene.'),
    5: ('Energía, agua y sueño', _t5(), 'Come bien, bebe agua y duerme lo suficiente.'),
    6: ('Juegos de siempre', _t6(), 'Juegos que se aprenden en la calle y tienen sus reglas.'),
    7: ('Jugar en equipo', _t7(), 'Si un compañero está libre, pásale el balón.'),
    8: ('Atletismo', _t8(), 'En el salto se mide desde la tabla hasta la huella más cercana.'),
    9: ('Expresar y bailar', _t9(), 'El cuerpo cuenta cosas; la música marca los pasos.'),
    10: ('Orientarse', _t10(), 'La brújula y el Sol nos ayudan a saber dónde está el norte.'),
    11: ('Primeros auxilios', _t11(), 'Proteger, avisar al 112 y socorrer.'),
    12: ('Juego limpio', _t12(), 'Respetar al rival, controlar el enfado y jugar todos.'),
}
