from dib import *


def _t1():
    s = cadena(15, 30, ['Problema', 'Ideas', 'Diseño', 'Construir', 'Evaluar'], None, 88, 46, 14, 13)
    s += P('M470 80q0 50 -230 50t-210 -40', MU, 1.6, dash='5 4', flecha=True) + T(260, 150, 'si algo falla, se vuelve atrás y se mejora', MU, 13, 'middle', True)
    s += T(260, 182, 'trabajo en equipo: cada uno con su rol', C6, 13, 'middle', True)
    return lienzo(520, 200, s, 'Fases del proyecto tecnológico')


def _t2():
    s = cubo(60, 80, 70, AC) + T(100, 180, 'pieza', AC, 13, 'middle', True)
    s += R(230, 40, 70, 50, FG, 'none', 1, 0, 2) + T(265, 30, 'alzado', MU, 12, 'middle', True)
    s += R(230, 110, 70, 50, FG, 'none', 1, 0, 2) + T(265, 180, 'planta', MU, 12, 'middle', True)
    s += R(320, 40, 50, 50, FG, 'none', 1, 0, 2) + T(345, 30, 'perfil', MU, 12, 'middle', True)
    s += caja(400, 50, 100, 90, 'Escala', ['1:50', 'reduce', '2:1 amplía'], C4, 12)
    return lienzo(520, 195, s, 'Vistas de una pieza')


def _t3():
    s = caja(20, 20, 110, 80, 'Madera', ['ligera'], 'var(--c4,#8a5a2b)', 13) + caja(140, 20, 110, 80, 'Metal', ['resistente'], MU, 13) + caja(260, 20, 110, 80, 'Plástico', ['moldeable'], C2, 13)
    s += R(400, 40, 90, 80, FG, 'none', 1, 4) + L(420, 60, 470, 60, FG, 2) + P('M445 64l-6 10h12z', C4, 2, C4, .6) + R(425, 100, 40, 12, C4, C4, .5, 2) + T(445, 140, 'impresora 3D', C4, 12, 'middle', True)
    s += T(200, 140, 'cada objeto, el material que mejor cumple su función', FG, 13, 'middle', True)
    return lienzo(520, 160, s, 'Materiales y fabricación')


def _t4():
    s = L(30, 120, 250, 100, FG, 4) + PG([(130, 112), (118, 140), (142, 140)], MU, GR, .4)
    s += flecha(50, 70, 50, 112, C4, 2.4) + flecha(230, 145, 230, 108, C6, 2.4) + T(50, 60, 'resistencia', C4, 12, 'middle', True) + T(230, 162, 'fuerza', C6, 12, 'middle', True)
    s += T(140, 186, 'palanca: F·d = R·r', FG, 13, 'middle', True)
    s += engranaje(340, 90, 40, 12, C2) + engranaje(420, 90, 26, 8, C4) + T(380, 160, 'el pequeño gira más rápido', MU, 12, 'middle', True)
    return lienzo(520, 200, s, 'Palanca y engranajes')


def _t5():
    s = P('M40 50H220V150H40Z', FG, 2.4) + pila(90, 137, 60, 26) + bombilla(220, 100, .6) + T(130, 186, 'circuito en serie', MU, 12, 'middle', True)
    s += R(280, 40, 220, 120, C3, C3, .1, 12) + T(390, 92, 'V = I · R', C3, 26, 'middle', True)
    s += T(390, 132, 'voltios = amperios × ohmios', MU, 12, 'middle', True)
    return lienzo(520, 200, s, 'Ley de Ohm')


def _t6():
    s = ''
    comps = [('resistencia', lambda x: P(f'M{x - 30} 80h10l5 -10 10 20 10 -20 10 20 5 -10h10', FG, 2.2)),
             ('LED', lambda x: PG([(x - 12, 68), (x - 12, 92), (x + 10, 80)], C5, C5, .3) + L(x + 10, 66, x + 10, 94, FG, 2.4) + L(x - 30, 80, x - 12, 80, FG, 2) + L(x + 10, 80, x + 30, 80, FG, 2)),
             ('LDR (luz)', lambda x: R(x - 22, 70, 44, 20, FG, 'none', 1, 4, 2) + flecha(x - 20, 46, x - 6, 66, AM, 2) + flecha(x, 46, x + 14, 66, AM, 2)),
             ('transistor', lambda x: C(x, 80, 18, FG, 'none', 1, 2) + L(x - 6, 68, x - 6, 92, FG, 3) + L(x - 6, 76, x + 10, 64, FG, 2) + L(x - 6, 84, x + 10, 96, FG, 2))]
    for k, (t, f_) in enumerate(comps):
        x = 70 + k * 125
        s += f_(x) + T(x, 130, t, AC, 13, 'middle', True)
    s += T(260, 175, 'el sensor mide, el circuito decide, el actuador actúa', MU, 13, 'middle', True)
    return lienzo(520, 195, s, 'Componentes electrónicos')


def _t7():
    s = R(40, 20, 120, 34, C6, C6, .2, 17) + T(100, 42, 'inicio', C6, 13, 'middle', True)
    s += L(100, 54, 100, 72, MU, 2, flecha=True) + PG([(100, 74), (170, 104), (100, 134), (30, 104)], C4, C4, .15) + T(100, 109, '¿nota ≥ 5?', C4, 12, 'middle', True)
    s += L(170, 104, 230, 104, MU, 2, flecha=True) + T(198, 96, 'sí', C6, 12) + R(232, 88, 100, 32, AC, AC, .15, 4) + T(282, 109, '«aprobado»', AC, 12, 'middle', True)
    s += L(100, 134, 100, 160, MU, 2, flecha=True) + T(112, 152, 'no', C5, 12, 'start') + R(50, 162, 100, 32, AC, AC, .15, 4) + T(100, 183, '«repasa»', AC, 12, 'middle', True)
    s += caja(360, 30, 140, 120, 'Estructuras', ['secuencia', 'condición', 'bucle', 'variables'], C3, 12)
    return lienzo(520, 205, s, 'Diagrama de flujo')


def _t8():
    s = cadena(20, 40, [('Sensor|mide', C2), ('Control|decide', AC), ('Actuador|actúa', C4)], None, 120, 56, 30, 14)
    s += P('M380 100q0 40 -150 40t-150 -40', MU, 1.6, dash='5 4', flecha=True) + T(230, 160, 'realimentación: lazo cerrado', MU, 12, 'middle', True)
    s += T(460, 70, 'robot', C3, 13, 'middle', True) + R(440, 80, 40, 30, C3, C3, .2, 4) + C(450, 116, 6, FG) + C(470, 116, 6, FG)
    return lienzo(520, 185, s, 'Sistema de control')


def _t9():
    s = casa(30, 70, 150, 110, C6) + bombilla(80, 120, .45) + T(150, 140, '21 °C', C4, 13, 'middle', True)
    s += movil(260, 60, 50, 90, AC) + P('M200 120q30 -40 56 -20', MU, 1.6, dash='4 4') + onda(320, 100, 40, 4, 2, C2, 2)
    s += caja(380, 40, 120, 120, 'IoT', ['sensores', 'conectados', 'a Internet'], C3, 12)
    return lienzo(520, 200, s, 'Domótica e Internet de las cosas')


def _t10():
    s = lineas(80, 60, ['01001000', '01101111', '01101100', '01100001'], AC, 15, 'middle', 24, True) + T(80, 170, '«Hola» en binario', MU, 12, 'middle', True)
    s += ordenador(190, 50, 80, 56, AC) + movil(330, 50, 36, 64, C4) + C(440, 80, 24, C6, C6, .15) + T(440, 85, 'router', C6, 11, 'middle', True)
    s += L(270, 78, 416, 78, MU, 1.6, '4 4') + L(366, 82, 416, 82, MU, 1.6, '4 4') + T(330, 160, '1 byte = 8 bits', FG, 13, 'middle', True)
    return lienzo(520, 190, s, 'Datos y redes')


def _t11():
    s = R(40, 60, 90, 70, AC, AC, .2, 8) + P('M60 60v-16a25 25 0 0 1 50 0v16', AC, 4) + C(85, 92, 7, FG, FG) + T(85, 160, 'contraseña larga', AC, 12, 'middle', True)
    s += caja(170, 20, 160, 120, '¡Ojo!', ['enlaces raros', 'prisas y premios', 'piden datos'], C5, 12)
    s += caja(350, 20, 150, 120, 'Bienestar', ['tiempo de', 'pantalla', 'desconectar'], C6, 12)
    s += T(260, 176, 'verificación en dos pasos', FG, 13, 'middle', True)
    return lienzo(520, 190, s, 'Seguridad y bienestar digital')


def _t12():
    s = sol(60, 60, 22) + T(60, 120, 'solar', AM, 12, 'middle', True) + L(150, 140, 150, 50, FG, 3) + ''.join(L(150, 50, 150 + dx, 50 + dy, C2, 3) for dx, dy in ((0, -36), (31, 18), (-31, 18))) + T(150, 166, 'eólica', C2, 12, 'middle', True)
    s += cadena(220, 50, ['Diseñar', 'Usar', 'Reparar', 'Reciclar'], None, 62, 46, 10, 11)
    s += P('M480 100q0 40 -130 40t-120 -40', C6, 1.6, dash='5 4', flecha=True) + T(350, 170, 'economía circular', C6, 13, 'middle', True)
    return lienzo(520, 190, s, 'Energía y economía circular')


D = {
    1: ('Proyecto', _t1(), 'Del problema a la solución, mejorando en cada vuelta.'),
    2: ('Expresión gráfica', _t2(), 'Alzado, planta y perfil describen una pieza sin ambigüedad.'),
    3: ('Materiales', _t3(), 'Elegir el material por sus propiedades; la impresora 3D fabrica capa a capa.'),
    4: ('Mecanismos', _t4(), 'Palancas y engranajes cambian la fuerza o la velocidad.'),
    5: ('Electricidad', _t5(), 'Con dos de las tres magnitudes se calcula la tercera.'),
    6: ('Electrónica', _t6(), 'Componentes pequeños que controlan la corriente.'),
    7: ('Programar', _t7(), 'Un algoritmo son pasos claros y ordenados; las condiciones bifurcan el camino.'),
    8: ('Control', _t8(), 'Medir, decidir y actuar, una y otra vez.'),
    9: ('IoT', _t9(), 'Objetos conectados que envían datos y se controlan a distancia.'),
    10: ('Datos', _t10(), 'Todo se guarda en ceros y unos y viaja por redes.'),
    11: ('Seguridad digital', _t11(), 'Contraseñas largas, dos pasos y desconfiar de las prisas.'),
    12: ('Sostenibilidad', _t12(), 'Energías renovables y productos pensados para durar y reciclarse.'),
}
