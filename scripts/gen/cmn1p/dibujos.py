from dib import *


def _t1():
    s = cadena(20, 40, [('Observo|👀'.replace('|👀', '|miro'), AC), ('Pregunto|¿por qué?', C4), ('Pruebo|experimento', C6), ('Cuento|lo que pasó', C3)], None, 112, 62, 14, 14)
    s += C(110, 160, 26, FG, 'none', 1, 3) + L(128, 178, 150, 200, FG, 5) + T(110, 166, '🐜'.replace('🐜', 'hormiga'), MU, 11)
    s += vaso(300, 130, 70, 70, .7, C2) + C(320, 150, 10, C4, C4, .6) + R(342, 178, 18, 14, MU, GR, .6, 2) + T(420, 160, 'flota / se hunde', MU, 13, 'start')
    return lienzo(520, 215, s, 'Los pasos de un pequeño científico')


def _t2():
    s = etiqueta(130, 34, 'seres vivos', C6) + etiqueta(390, 34, 'sin vida', MU)
    s += C(60, 100, 26, C4, C4, .2) + P('M40 82l-6 -18 16 8M80 82l6 -18 -16 8', C4, 2.4) + T(60, 150, 'gato', FG, 14)
    s += arbol(140, 110, .8) + T(140, 160, 'árbol', FG, 14) + P('M205 120c0 -24 40 -24 40 0zM225 120v20', C4, 2.4, C4, .3) + T(225, 160, 'seta', FG, 14)
    s += L(260, 50, 260, 170, LN, 2, '6 5')
    s += E(330, 120, 30, 18, MU, GR, .4) + T(330, 160, 'piedra', FG, 14) + R(400, 96, 60, 40, MU, GR, .2, 4) + T(430, 160, 'silla', FG, 14)
    s += T(260, 200, 'Los seres vivos nacen, se alimentan, crecen y se reproducen', FG, 13)
    return lienzo(520, 215, s, 'Seres vivos y cosas sin vida')


def _t3():
    s = C(80, 90, 28, C4, C4, .2) + P('M58 70l-6 -18 16 8M102 70l6 -18 -16 8', C4, 2.4) + T(80, 140, 'doméstico', C4, 13, 'middle', True)
    s += arbol(200, 110, .8) + E(262, 150, 30, 16, 'var(--c4,#8a5a2b)', 'var(--c4,#8a5a2b)', .35) + T(210, 180, 'jabalí: salvaje', C6, 13, 'middle', True)
    s += E(360, 100, 26, 20, AM, AM, .3) + C(382, 80, 12, AM, AM, .3) + PG([(394, 80), (404, 84), (394, 88)], C4, C4) + T(360, 140, 'gallina', AM, 13, 'middle', True)
    s += E(450, 110, 14, 18, FG, 'var(--surface,#fff)', 1) + E(480, 112, 14, 18, FG, 'var(--surface,#fff)', 1) + T(465, 150, 'huevos', MU, 13)
    return lienzo(520, 200, s, 'Animales domésticos y salvajes')


def _t4():
    s = flor(200, 40, 1.3) + P('M200 105q-30 30 -40 60M200 105q10 40 0 70M200 105q30 30 50 60', 'var(--c4,#8a5a2b)', 2.4)
    s += L(80, 105, 330, 105, 'var(--c4,#8a5a2b)', 2, '6 4')
    s += rotulo(212, 40, 300, 34, 'flor', C5) + rotulo(196, 90, 120, 74, 'hoja', C6) + rotulo(200, 70, 300, 78, 'tallo', C6) + rotulo(210, 150, 300, 160, 'raíz', 'var(--c4,#8a5a2b)')
    s += sol(440, 50, 18) + gota(440, 110, .9) + T(440, 190, 'luz y agua', MU, 13, 'middle', True)
    return lienzo(520, 205, s, 'Partes de una planta')


def _t5():
    items = [('vista', 'ojos', AC), ('oído', 'oídos', C4), ('olfato', 'nariz', C6), ('gusto', 'lengua', C5), ('tacto', 'piel', C3)]
    s = cara(260, 70, 44)
    for k, (n, o, c) in enumerate(items):
        x = 50 + k * 105
        s += etiqueta(x, 160, n, c, 14) + T(x, 186, o, MU, 13)
    s += L(244, 60, 50, 140, AC, 1, '3 3') + L(220, 80, 155, 140, C4, 1, '3 3') + L(260, 82, 260, 140, C6, 1, '3 3') + L(270, 96, 365, 140, C5, 1, '3 3') + L(300, 80, 470, 140, C3, 1, '3 3')
    return lienzo(520, 200, s, 'Los cinco sentidos')


def _t6():
    s = PG([(260, 20), (60, 190), (460, 190)], AM, AM, .08)
    s += L(140, 122, 380, 122, AM, 1.6) + L(195, 74, 325, 74, AM, 1.6)
    s += T(260, 175, 'frutas, verduras, pan, agua: cada día', C6, 14, 'middle', True)
    s += T(260, 112, 'pescado, huevos, legumbres', C4, 13, 'middle', True) + T(260, 50, 'dulces:', C5, 12, 'middle', True) + T(260, 66, 'poquito', C5, 12, 'middle', True)
    s += manzana(450, 90, .8) + C(70, 90, 18, AM, AM, .4)
    return lienzo(520, 205, s, 'Pirámide de los alimentos')


def _t7():
    s = R(30, 70, 70, 60, C2, C2, .3, 8) + T(65, 150, 'hielo', C2, 14, 'middle', True) + T(65, 170, 'sólido', MU, 12)
    s += flecha(110, 100, 180, 100, C4, 2.4, 'calor') + vaso(190, 60, 70, 80, .6, C2) + T(225, 170, 'líquido', MU, 12)
    s += flecha(270, 100, 340, 100, C4, 2.4, 'calor') + P('M370 130q-10 -20 0 -40t0 -40M400 130q-10 -20 0 -40t0 -40M430 130q-10 -20 0 -40t0 -40', GR, 3) + T(400, 170, 'vapor: gas', MU, 12)
    s += T(260, 200, 'El agua cambia de estado con el calor y el frío', FG, 14, 'middle', True)
    return lienzo(520, 210, s, 'Los estados del agua')


def _t8():
    s = R(40, 50, 90, 100, MU, GR, .2, 8) + C(85, 105, 28, MU, C2, .25) + T(85, 170, 'lavadora', FG, 13)
    s += P('M200 70l60 60M200 130l60 -60', FG, 3) + C(195, 65, 10, C4, C4, .2) + C(195, 135, 10, C4, C4, .2) + T(230, 170, 'tijeras', FG, 13)
    s += iman(320, 60, 1) + R(410, 120, 30, 8, MU, GR, .6, 2) + flecha(400, 110, 384, 96, C4, 2) + T(370, 170, 'el imán atrae el hierro', FG, 13)
    return lienzo(520, 190, s, 'Máquinas e imanes')


def _t9():
    s = ''
    for i in range(4):
        for j in range(6):
            s += R(30 + j * 50, 20 + i * 44, 50, 44, LN, 'none', 1, 0, 1.2)
    s += C(55, 42, 14, AC, AC, .3) + T(55, 47, '▶', AC, 13) + R(285, 152, 40, 36, C6, C6, .3, 4) + T(305, 176, 'meta', C6, 11, 'middle', True)
    s += P('M55 56V174H290', C4, 3, dash='8 5', flecha=True)
    s += lineas(420, 60, ['Programa:', '↓ 3 pasos', '→ 5 pasos'], FG, 15, bold=True)
    return lienzo(520, 205, s, 'Un robot en una cuadrícula')


def _t10():
    s = sol(70, 70, 26) + T(70, 140, 'día', AM, 15, 'middle', True)
    s += P('M200 50a30 30 0 1 0 30 50a24 24 0 1 1 -30 -50z', C3, 2.4, C3, .3) + T(210, 140, 'noche', C3, 15, 'middle', True)
    s += nube(290, 80, 1, GR, True) + T(330, 140, 'lluvia', C2, 15, 'middle', True)
    s += termometro(440, 30, 90, .8, C4, '30 °C')
    s += T(260, 195, 'Mira el cielo y elige la ropa', FG, 14, 'middle', True)
    return lienzo(520, 210, s, 'El cielo y el tiempo')


def _t11():
    s = casa(30, 110, 70, 56) + T(65, 190, 'mi casa', FG, 13)
    s += R(150, 80, 110, 86, AC, AC, .15, 4) + T(205, 124, 'cole', AC, 15, 'middle', True)
    s += castillo(300, 96, 90, 70, C4) + T(345, 190, 'ayuntamiento', C4, 13)
    s += barco(420, 150, .9) + T(455, 190, 'puerto', C4, 13)
    s += P('M100 175H440', MU, 3, dash='10 8')
    return lienzo(520, 205, s, 'Mi localidad: casa, cole, ayuntamiento y puerto')


def _t12():
    s = persona(60, 120, C3, .5) + T(60, 190, 'bebé', MU, 13) + persona(170, 80, C3, .8) + T(170, 190, 'ahora', MU, 13)
    s += persona(290, 50, C3, 1.1) + T(290, 190, 'mayor', MU, 13)
    s += flecha(30, 30, 330, 30, MU, 2.4, 'pasa el tiempo')
    s += R(380, 60, 120, 90, AM, AM, .15, 6) + T(440, 100, 'foto', AM, 15, 'middle', True) + T(440, 120, 'de antes', AM, 13, 'middle', True)
    return lienzo(520, 205, s, 'Crecemos con el paso del tiempo')


D = {
    1: ('Investigar como científicos', _t1(), 'Mira, pregunta, prueba y cuenta lo que ha pasado.'),
    2: ('¿Está vivo?', _t2(), 'Un ser vivo nace, se alimenta, crece, se reproduce y muere.'),
    3: ('Animales', _t3(), 'Los domésticos viven con las personas; los salvajes, en libertad.'),
    4: ('La planta por dentro y por fuera', _t4(), 'La raíz bebe agua, el tallo la sube y las hojas fabrican alimento con la luz.'),
    5: ('Los sentidos', _t5(), 'Cada sentido tiene su órgano: ojos, oídos, nariz, lengua y piel.'),
    6: ('Comer de todo', _t6(), 'Abajo lo que se come más; arriba, lo que se come poquito.'),
    7: ('El agua cambia', _t7(), 'Con calor el hielo se derrite y el agua se evapora.'),
    8: ('Máquinas e imanes', _t8(), 'Las máquinas nos ayudan; los imanes atraen el hierro.'),
    9: ('Programar es dar órdenes en orden', _t9(), 'Si cambias el orden de los pasos, el robot llega a otro sitio.'),
    10: ('Día, noche y tiempo', _t10(), 'El tiempo puede ser soleado, nublado o lluvioso.'),
    11: ('Mi localidad', _t11(), 'Cada lugar tiene personas que trabajan para todos.'),
    12: ('El paso del tiempo', _t12(), 'Las fotos y los abuelos nos cuentan cómo era antes.'),
}
