from dib import *


def _t1():
    s = PG([(130, 20), (40, 180), (220, 180)], MU, 'none', 1)
    s += L(100, 75, 160, 75, MU, 1.6) + L(72, 128, 188, 128, MU, 1.6)
    s += T(130, 62, 'rey', C4, 14, 'middle', True) + T(130, 108, 'nobles · clero', C3, 11, 'middle', True) + T(130, 162, 'tercer estado', C6, 13, 'middle', True)
    s += caja(270, 20, 230, 80, 'Ilustración', ['razón, crítica', 'división de poderes'], AC, 13)
    s += bombilla(310, 150, .7) + T(400, 156, 'luz de la razón', AM, 13, 'middle', True)
    return lienzo(520, 200, s, 'Sociedad estamental e Ilustración')


def _t2():
    s = cadena(20, 30, [('1776|EE. UU.', C2), ('1789|Francia', C5), ('1820-1848|oleadas', C3)], None, 140, 56, 30, 14)
    s += caja(60, 110, 400, 70, 'Liberalismo', ['soberanía nacional · constitución · igualdad ante la ley'], AC, 13)
    return lienzo(520, 195, s, 'Las revoluciones liberales')


def _t3():
    s = L(20, 100, 500, 100, FG, 3)
    for x, y, t, c in ((40, '1808', 'Guerra de la|Independencia', C4), (140, '1812', 'Constitución|de Cádiz', AC), (260, '1833-68', 'reinado de|Isabel II', C2), (400, '1873', 'Cantón de|Cartagena', C5)):
        s += C(x + 30, 100, 7, c, c) + T(x + 30, 80, y, c, 14, 'middle', True) + lineas(x + 30, 128, t.split('|'), MU, 12)
    return lienzo(520, 200, s, 'España de 1808 a 1874')


def _t4():
    s = engranaje(60, 70, 36, 10, MU) + engranaje(116, 90, 24, 8, GR)
    s += cadena(170, 40, [('máquina|de vapor', C4), ('fábrica', MU), ('ciudad|obrera', C2)], None, 96, 54, 14, 13)
    s += caja(20, 130, 480, 60, 'Movimiento obrero', ['sindicatos · huelgas · jornada de 8 horas · minas de La Unión'], C5, 13)
    return lienzo(520, 200, s, 'Revolución industrial')


def _t5():
    s = globo(100, 100, 70) + ''.join(C(70 + dx, 80 + dy, 6, C4, C4) for dx, dy in ((0, 0), (30, 30), (55, -10), (10, 50)))
    s += caja(200, 20, 300, 80, 'Causas', ['materias primas · mercados · prestigio'], C4, 13)
    s += caja(200, 110, 300, 70, 'Consecuencias', ['explotación, fronteras artificiales'], C5, 13)
    return lienzo(520, 195, s, 'El reparto del mundo')


def _t6():
    s = cadena(20, 30, [('1874|Restauración', C3), ('turno de|partidos', C2), ('1898|Desastre', C5), ('1923|Primo de Rivera', C4)], None, 110, 56, 14, 12)
    s += T(260, 140, 'conservadores ⇄ liberales', C2, 14, 'middle', True)
    s += T(260, 186, 'elecciones amañadas por el caciquismo', MU, 13, 'middle', True)
    return lienzo(520, 200, s, 'La Restauración')


def _t7():
    s = P('M20 150h480', 'var(--c4,#8a5a2b)', 6) + P('M40 150v-22h60v22M180 150v-22h60v22M330 150v-22h60v22', C4, 3) + T(260, 185, 'guerra de trincheras', MU, 13, 'middle', True)
    s += caja(270, 20, 230, 86, '1917 Rusia', ['caída del zar', 'revolución bolchevique'], C5, 13)
    s += caja(20, 20, 230, 86, '1914-1918', ['Aliados ↔ Imperios', 'Centrales'], MU, 13)
    return lienzo(520, 200, s, 'Primera Guerra Mundial')


def _t8():
    s = ejes(60, 20, 190, 160, 'años', 'bolsa')
    s += curva([(70, 160), (110, 130), (150, 80), (175, 40), (190, 160), (240, 170)], C5)
    s += T(195, 36, '1929', C5, 14, 'middle', True)
    s += caja(270, 20, 230, 80, 'Totalitarismos', ['fascismo · nazismo', 'estalinismo'], C4, 13)
    s += T(385, 140, 'partido único, líder,', MU, 13, 'middle', True) + T(385, 160, 'propaganda, sin libertades', MU, 13, 'middle', True)
    return lienzo(520, 200, s, 'Crac del 29 y totalitarismos')


def _t9():
    s = L(20, 90, 500, 90, FG, 3)
    for x, y, t, c in ((60, '1931', 'República', C3), (200, '1933-36', 'tensiones', C4), (340, '1936', 'golpe y guerra', C5), (460, '1939', 'fin', MU)):
        s += C(x, 90, 7, c, c) + T(x, 70, y, c, 14, 'middle', True) + T(x, 116, t, c, 13, 'middle', True)
    s += T(260, 160, 'reformas: voto femenino (1931), educación, reforma agraria', FG, 13, 'middle', True)
    return lienzo(520, 180, s, 'Segunda República y Guerra Civil')


def _t10():
    s = caja(20, 20, 230, 90, '1939-1945', ['Eje ↔ Aliados', 'más civiles que soldados'], MU, 13)
    s += caja(270, 20, 230, 90, 'Holocausto', ['asesinato de 6 millones', 'de judíos'], C5, 13)
    s += T(260, 150, 'consecuencia: nace la ONU (1945)', C2, 14, 'middle', True) + T(260, 176, 'y la Declaración de Derechos Humanos (1948)', C2, 13, 'middle', True)
    return lienzo(520, 190, s, 'Segunda Guerra Mundial')


def _t11():
    s = C(110, 90, 60, C2, C2, .15) + T(110, 95, 'EE. UU.', C2, 15, 'middle', True) + C(260, 90, 60, C5, C5, .15) + T(260, 95, 'URSS', C5, 15, 'middle', True)
    s += L(185, 40, 185, 140, FG, 3, '6 5') + T(185, 170, 'telón de acero', MU, 12, 'middle', True)
    s += caja(350, 20, 150, 150, 'España', ['franquismo', '1939-1975', 'dictadura', 'desarrollismo', 'y turismo'], C4, 12)
    return lienzo(520, 195, s, 'Guerra Fría y franquismo')


def _t12():
    s = cadena(20, 30, [('1975|muere Franco', MU), ('1978|Constitución', AC), ('1986|CEE', C2), ('2002|euro', AM)], None, 110, 56, 14, 13)
    s += R(20, 110, 480, 70, C6, C6, .1, 10) + T(260, 136, 'Retos', C6, 14, 'middle', True) + T(260, 162, 'cambio climático · igualdad · Mar Menor · despoblación', FG, 13, 'middle', True)
    return lienzo(520, 195, s, 'Democracia y Europa')


D = {
    1: ('Antiguo Régimen', _t1(), 'Una pirámide de estamentos con el rey arriba; la Ilustración la critica con la razón.'),
    2: ('Revoluciones', _t2(), 'De América a Europa: nace el Estado liberal.'),
    3: ('El Estado liberal en España', _t3(), 'Guerra, Constitución, reinados y Sexenio, con el Cantón de Cartagena.'),
    4: ('Industrialización', _t4(), 'Máquinas, fábricas y ciudades; y los obreros se organizan.'),
    5: ('Imperialismo', _t5(), 'Unos pocos países se reparten el mundo.'),
    6: ('La Restauración', _t6(), 'Dos partidos se turnan con elecciones manipuladas.'),
    7: ('La Gran Guerra', _t7(), 'Trincheras en Europa y revolución en Rusia.'),
    8: ('Entreguerras', _t8(), 'El crac del 29 abre paso a regímenes totalitarios.'),
    9: ('República y guerra', _t9(), 'Reformas, tensiones, golpe y tres años de guerra.'),
    10: ('La Segunda Guerra Mundial', _t10(), 'La guerra más mortífera y el Holocausto.'),
    11: ('Dos bloques', _t11(), 'El mundo dividido; España, en dictadura.'),
    12: ('La democracia', _t12(), 'Transición, Constitución, Europa y retos de hoy.'),
}
