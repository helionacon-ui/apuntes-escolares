from dib import *


def _t1():
    s = persona(260, 40, AC, 2, 'lado')
    s += rotulo(260, 30, 360, 24, 'cabeza', C4) + rotulo(212, 80, 120, 70, 'brazo', C6) + rotulo(260, 110, 360, 110, 'tronco', AC) + rotulo(240, 170, 150, 180, 'pierna', C3)
    s += etiqueta(90, 120, 'izquierda', C2) + etiqueta(430, 160, 'derecha', C5)
    return lienzo(520, 210, s, 'Partes del cuerpo')


def _t2():
    s = persona(60, 70, AC, 1) + T(60, 170, 'andar', AC, 14, 'middle', True)
    s += persona(170, 70, C4, 1, 'lado', pierna='corre') + T(170, 170, 'correr', C4, 14, 'middle', True)
    s += persona(290, 100, C6, .8, 'abajo') + T(290, 170, 'reptar, gatear', C6, 14, 'middle', True)
    s += flecha(370, 80, 480, 80, C3, 2.4, 'adelante') + flecha(480, 120, 370, 120, C5, 2.4, 'atrás', lado=1)
    return lienzo(520, 190, s, 'Formas de desplazarse')


def _t3():
    s = ''
    for k, (dx, dy) in enumerate(((0, 0), (0, 1), (1, 0), (0, 2), (1, 2), (0, 3))):
        s += R(40 + dx * 50, 160 - dy * 40, 50, 40, MU, 'none', 1, 0, 1.8) + T(65 + dx * 50, 186 - dy * 40, str(k + 1), MU, 14)
    s += persona(260, 60, AC, 1, 'arriba') + P('M230 150q30 -60 60 0', C4, 2.4, dash='5 5', flecha=True) + T(260, 180, 'saltar', AC, 14, 'middle', True)
    s += P('M400 70a34 34 0 1 1 -1 0', C6, 3, flecha=True) + persona(400, 80, C6, .6) + T(400, 180, 'girar', C6, 14, 'middle', True)
    return lienzo(520, 200, s, 'Rayuela, saltar y girar')


def _t4():
    s = persona(70, 70, AC, 1.1, 'arriba') + balon(150, 60, 14) + P('M90 60q150 -60 300 30', C4, 2.4, dash='6 6', flecha=True)
    s += persona(430, 70, C6, 1.1, 'lado') + T(260, 180, 'mira la pelota · brazos preparados para atrapar', FG, 14, 'middle', True)
    return lienzo(520, 200, s, 'Lanzar y atrapar una pelota')


def _t5():
    s = R(40, 150, 220, 14, C4, C4, .3, 3) + persona(150, 60, AC, 1.1, 'lado') + T(150, 190, 'brazos abiertos, mirada al frente', FG, 13)
    s += persona(380, 60, C3, 1.1, 'arriba') + T(380, 190, '¡estatua!', C3, 15, 'middle', True)
    return lienzo(520, 205, s, 'Equilibrio sobre un banco y estatua')


def _t6():
    s = R(30, 110, 200, 30, FG, 'none', 1, 0, 1.4) + L(130, 110, 130, 140, FG, 1.4) + persona(70, 40, AC, .9) + persona(190, 40, C4, .9)
    s += P('M130 120v-10', C5, 3) + T(130, 170, 'el pañuelo', FG, 14, 'middle', True) + R(124, 96, 12, 14, C5, C5, .6, 1, 1)
    s += P('M280 130q90 -100 180 0', AM, 3) + persona(370, 60, C6, .9, 'arriba') + T(370, 170, 'la comba', FG, 14, 'middle', True)
    return lienzo(520, 190, s, 'Juegos de siempre: el pañuelo y la comba')


def _t7():
    s = persona(90, 50, AC, 1.1, 'saluda') + persona(170, 50, C4, 1.1, 'saluda') + L(108, 70, 152, 70, FG, 3)
    s += T(130, 180, 'nos damos la mano', FG, 14, 'middle', True)
    s += ''.join(persona(300 + k * 55, 60, C6, .8, 'lado', pierna='corre') for k in range(3)) + flecha(280, 160, 470, 160, C6, 2.4, 'relevo: todos juntos')
    return lienzo(520, 200, s, 'Jugar en equipo y con normas')


def _t8():
    s = ''.join(persona(80 + k * 70, 60, COLS[k], .9, 'lado') for k in range(5)) + L(56, 80, 384, 80, LN, 2)
    s += ''.join(corazon(430 + (k % 2) * 40, 60 + (k // 2) * 50, .6) for k in range(4))
    s += T(220, 180, 'un corro de la mano · seguimos el pulso', FG, 14, 'middle', True)
    return lienzo(520, 200, s, 'Un corro baila al ritmo')


def _t9():
    s = cara(80, 80, 30, 'feliz') + T(80, 140, 'alegre', AM, 14, 'middle', True)
    s += cara(190, 80, 30, 'triste', C2) + T(190, 140, 'triste', C2, 14, 'middle', True)
    s += cara(300, 80, 30, 'sorpresa', C3) + T(300, 140, 'sorpresa', C3, 14, 'middle', True)
    s += persona(430, 50, C4, 1, 'arriba') + T(430, 150, 'soy un árbol', C4, 14, 'middle', True)
    s += T(260, 190, 'El cuerpo habla sin palabras', FG, 15, 'middle', True)
    return lienzo(520, 205, s, 'Expresar con la cara y el cuerpo')


def _t10():
    s = cadena(20, 40, [('Calentar', C4), ('Jugar', AC), ('Volver|a la calma', C6)], None, 130, 56, 30, 15)
    s += vaso(60, 120, 50, 60, .7, C2) + T(85, 200, 'beber agua', C2, 13, 'middle', True)
    s += sol(250, 150, 18) + T(250, 200, 'gorra y sombra', AM, 13, 'middle', True)
    s += gota(400, 130, 1) + T(420, 200, 'lavarse', C2, 13, 'middle', True)
    return lienzo(520, 215, s, 'Hábitos sanos al hacer ejercicio')


def _t11():
    s = montana(20, 170, 200, 110) + arbol(260, 140, .8) + arbol(320, 150, .6) + sol(460, 50, 20)
    s += persona(400, 90, AC, .8) + brujula(60, 50, 22)
    s += T(260, 200, 'jugamos fuera · no dejamos basura', FG, 14, 'middle', True)
    return lienzo(520, 215, s, 'Jugar en la naturaleza')


def _t12():
    s = persona(80, 110, C4, .8) + T(80, 200, 'se ha caído', MU, 13)
    s += flecha(120, 130, 210, 100, AC, 2.4, 'aviso') + persona(250, 50, AC, 1.1) + T(250, 200, 'un adulto', MU, 13)
    s += movil(380, 60, 50, 90) + T(405, 115, '112', C5, 20, 'middle', True) + T(405, 200, 'emergencias', C5, 13, 'middle', True)
    return lienzo(520, 215, s, 'Pedir ayuda si alguien se hace daño')


D = {
    1: ('Mi cuerpo', _t1(), 'Conocer tu cuerpo te ayuda a moverte mejor.'),
    2: ('Moverse de sitio', _t2(), 'Andar, correr, gatear… hacia delante, atrás o a los lados.'),
    3: ('Saltar y girar', _t3(), 'Al saltar, cae con las piernas un poco dobladas.'),
    4: ('Lanzar y atrapar', _t4(), 'Mira siempre la pelota y prepara las manos.'),
    5: ('Equilibrio', _t5(), 'Brazos abiertos y mirada al frente para no caer.'),
    6: ('Juegos populares', _t6(), 'Juegos de siempre que se aprenden en el patio.'),
    7: ('En equipo', _t7(), 'Se juega con normas, se ayuda al equipo y se saluda al final.'),
    8: ('Bailar al ritmo', _t8(), 'Siente el pulso y muévete con él.'),
    9: ('Expresar', _t9(), 'Sin hablar también contamos cosas.'),
    10: ('Moverse sano', _t10(), 'Calentar, beber agua y lavarse después.'),
    11: ('En la naturaleza', _t11(), 'Siempre con un adulto y dejando todo limpio.'),
    12: ('Pedir ayuda', _t12(), 'Si alguien se hace daño, avisa a un adulto. El 112 es el teléfono de emergencias.'),
}
