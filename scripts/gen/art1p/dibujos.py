from dib import *

RO, AMA, AZ = '#e11d48', '#eab308', '#2563eb'


def _t1():
    s = marco(30, 40, 120, 100) + montana(50, 125, 80, 50) + sol(120, 70, 10) + T(90, 170, 'pintura', AM, 14, 'middle', True)
    s += columna(210, 60, 80) + T(230, 170, 'teatro romano', MU, 14, 'middle', True)
    s += nota(330, 110, C3, True) + nota(360, 100, C3) + T(350, 170, 'música', C3, 14, 'middle', True)
    s += persona(450, 60, C5, 1, 'arriba') + T(450, 170, 'danza', C5, 14, 'middle', True)
    return lienzo(520, 195, s, 'Tipos de arte')


def _t2():
    s = C(50, 60, 5, FG, FG) + T(50, 100, 'punto', FG, 13)
    s += L(100, 60, 180, 60, AC, 3) + T(140, 100, 'recta', AC, 13) + onda(200, 60, 80, 12, 1.5, C2, 3) + T(240, 100, 'curva', C2, 13)
    s += P('M300 76l15 -30 15 30 15 -30 15 30', C4, 3) + T(330, 100, 'zigzag', C4, 13)
    s += P('M400 60c0 -20 30 -20 30 0s-20 30 -30 10c-6 -10 20 -20 30 -6', C3, 3) + T(420, 100, 'espiral', C3, 13)
    s += poligono(80, 160, 28, 3, C4) + R(140, 135, 50, 50, AC, AC, .2) + C(250, 160, 26, C6, C6, .2)
    s += ''.join(L(320 + k * 8, 135, 316 + k * 8, 185, 'var(--c4,#8a5a2b)', 2) for k in range(14)) + T(375, 205, 'textura rugosa', MU, 13)
    return lienzo(520, 215, s, 'Punto, líneas, formas y textura')


def _t3():
    s = C(200, 80, 50, RO, RO, .45, 0) + C(260, 80, 50, AMA, AMA, .45, 0) + C(230, 130, 50, AZ, AZ, .45, 0)
    s += T(170, 60, 'rojo', RO, 13, 'middle', True) + T(290, 60, 'amarillo', AMA, 13, 'middle', True) + T(230, 170, 'azul', AZ, 13, 'middle', True)
    s += T(230, 85, 'naranja', FG, 11) + T(190, 120, 'morado', FG, 11) + T(270, 120, 'verde', FG, 11)
    s += etiqueta(410, 70, 'cálidos', C4) + C(390, 100, 10, RO, RO, .7, 1) + C(415, 100, 10, C4, C4, .7, 1) + C(440, 100, 10, AM, AM, .7, 1)
    s += etiqueta(410, 150, 'fríos', AZ) + C(390, 180, 10, AZ, AZ, .7, 1) + C(415, 180, 10, C2, C2, .7, 1) + C(440, 180, 10, C3, C3, .7, 1)
    return lienzo(520, 205, s, 'Mezcla de los colores primarios')


def _t4():
    s = lapiz(40, 70, 90, -20) + T(80, 120, 'dibujar', FG, 13)
    s += P('M180 50l50 50M180 100l50 -50', FG, 3) + C(176, 46, 8, C4) + C(176, 104, 8, C4) + T(210, 130, 'recortar', FG, 13)
    s += E(300, 80, 26, 20, C4, C4, .3) + PG([(300, 62), (304, 74), (316, 74), (306, 82), (310, 94), (300, 86), (290, 94), (294, 82), (284, 74), (296, 74)], AM, AM, .8, 1) + T(300, 130, 'estampar', FG, 13)
    s += P('M400 110c-20 0 -24 -40 -10 -50h40c14 10 10 50 -10 50z', 'var(--c4,#8a5a2b)', 2.4, 'var(--c4,#8a5a2b)', .35) + T(410, 130, 'modelar', FG, 13)
    s += paleta(200, 160)
    return lienzo(520, 225, s, 'Técnicas: dibujar, recortar, estampar y modelar')


def _t5():
    s = ''
    for k in range(3):
        s += R(20 + k * 165, 30, 150, 150, FG, 'var(--surface,#fff)', 1, 4, 2.4)
    s += persona(70, 100, AC, .8) + bocadillo(90, 42, 70, 34, '¡Hola!', AC, 13)
    s += persona(235, 100, AC, .8, 'saluda') + persona(300, 100, C4, .8) + bocadillo(250, 42, 80, 34, '¿Jugamos?', C4, 12)
    s += persona(400, 100, AC, .8, 'arriba') + persona(450, 100, C4, .8, 'arriba') + T(425, 62, '¡Sí!', C6, 18, 'middle', True)
    s += T(260, 205, 'viñetas en orden · bocadillos para hablar', MU, 13)
    return lienzo(520, 215, s, 'Un cómic de tres viñetas')


def _t6():
    s = ''
    for k in range(4):
        x = 20 + k * 125
        s += R(x, 40, 110, 110, MU, 'var(--surface,#fff)', 1, 4) + balon(x + 55, 130 - k * 25, 14)
        s += T(x + 55, 170, f'dibujo {k + 1}', MU, 12)
    s += flecha(20, 195, 500, 195, C4, 2.4)
    return lienzo(520, 205, s, 'Una pelota que bota: dibujos seguidos')


def _t7():
    s = barco(40, 120, 1.2) + ondas_sonido(150, 70, 3, C4) + T(100, 170, 'grave y largo', C4, 14, 'middle', True)
    s += pajaro(330, 80, 2.4, C3) + P('M360 70l8 -6 8 6 8 -6 8 6', C3, 2) + T(350, 170, 'agudo y corto', C3, 14, 'middle', True)
    s += T(470, 120, '🤫'.replace('🤫', 'shh…'), MU, 18, 'middle', True) + T(470, 170, 'silencio', MU, 14, 'middle', True)
    return lienzo(520, 195, s, 'Sonidos graves, agudos y el silencio')


def _t8():
    s = ''.join(corazon(50 + k * 60, 70, .8) for k in range(8))
    s += T(260, 120, 'pulso: siempre igual', C5, 14, 'middle', True)
    rit = [1, 1, .5, .5, 1, 1, .5, .5, 1]
    x = 40
    for r in rit:
        s += nota(x, 170, AC, r == .5)
        x += 50 * r + 10
    s += T(260, 205, 'ritmo: notas largas y cortas', AC, 14, 'middle', True)
    return lienzo(520, 215, s, 'El pulso y el ritmo')


def _t9():
    s = persona(70, 60, AC, 1) + persona(130, 60, C4, 1) + persona(190, 60, C6, 1) + pentagrama(230, 50, 260, 12)
    s += nota(270, 86, C3) + nota(320, 74, C3) + nota(370, 92, C3, True) + nota(420, 68, C3)
    s += T(260, 180, 'Cantamos juntos: escucho a los demás', FG, 14, 'middle', True)
    return lienzo(520, 200, s, 'Un coro canta')


def _t10():
    s = tambor(70, 110) + T(70, 180, 'tambor', C4, 13, 'middle', True)
    s += guitarra(190, 150, .9) + T(190, 190, 'guitarra', C4, 13, 'middle', True)
    s += flauta(250, 100, 120) + T(310, 140, 'flauta', AM, 13, 'middle', True)
    s += cilindro(440, 80, 20, 50, C6) + L(440, 70, 440, 40, FG, 3) + T(440, 180, 'maraca casera', C6, 13, 'middle', True)
    return lienzo(520, 200, s, 'Instrumentos de percusión, cuerda y viento')


def _t11():
    s = persona(100, 50, C6, 1.2, 'arriba') + persona(200, 50, C5, 1.2, 'arriba') + P('M60 150q90 30 180 0', C6, 2, dash='4 4')
    s += guitarra(320, 150, .8) + nota(400, 80, C3, True) + nota(430, 70, C3)
    s += T(260, 190, 'Bailes de la huerta, cuadrillas y fiestas', FG, 14, 'middle', True)
    return lienzo(520, 205, s, 'Fiestas y bailes de la Región')


def _t12():
    s = R(60, 30, 400, 130, C5, C5, .08, 4) + P('M60 30q60 40 0 130M460 30q-60 40 0 130', C5, 3, C5, .3)
    s += P('M200 150v-60c0 -30 50 -30 50 0v60z', AC, 2.4, AC, .25) + C(215, 80, 4, FG, FG) + C(235, 80, 4, FG, FG)
    s += P('M280 150v-60c0 -30 50 -30 50 0v60z', C4, 2.4, C4, .25) + C(295, 80, 4, FG, FG) + C(315, 80, 4, FG, FG)
    s += R(60, 150, 400, 16, 'var(--c4,#8a5a2b)', 'var(--c4,#8a5a2b)', .4, 2) + T(260, 195, 'Títeres de calcetín en el escenario', FG, 14, 'middle', True)
    return lienzo(520, 210, s, 'Teatro de títeres')


D = {
    1: ('Muchas artes', _t1(), 'Pintura, edificios, música y danza también son arte.'),
    2: ('Los trazos', _t2(), 'Con puntos y líneas se dibuja todo.'),
    3: ('Mezclar colores', _t3(), 'Rojo, amarillo y azul son los primarios: mezclándolos salen los demás.'),
    4: ('Manos a la obra', _t4(), 'Elige la técnica según lo que quieras hacer.'),
    5: ('Un cómic', _t5(), 'El cómic cuenta una historia en viñetas que se leen en orden.'),
    6: ('Dibujos que se mueven', _t6(), 'Si pasas los dibujos rápido, parece que la pelota se mueve.'),
    7: ('Cómo suena', _t7(), 'Grave o agudo, largo o corto, fuerte o suave… y el silencio.'),
    8: ('Pulso y ritmo', _t8(), 'El pulso es como el corazón: igual siempre. El ritmo juega con notas largas y cortas.'),
    9: ('Cantar juntos', _t9(), 'En un coro escuchamos a los demás para no gritar.'),
    10: ('Instrumentos', _t10(), 'Se golpean (percusión), se puntean (cuerda) o se soplan (viento).'),
    11: ('Fiestas de mi tierra', _t11(), 'La música y el baile se aprenden de los mayores.'),
    12: ('Títeres', _t12(), 'Con un calcetín y dos botones tienes un personaje.'),
}
