from dib import *


def _t1():
    s = ''
    for k, (w, c) in enumerate([(60, C2), (90, C2), (120, C3), (130, C3), (110, C4), (70, C4), (30, C5)]):
        y = 170 - k * 22
        s += R(140 - w, y, w, 18, AC, AC, .35, 0, 1) + R(150, y, w * .96, 18, C5, C5, .35, 0, 1)
    s += T(145, 20, 'pirámide de población', MU, 12, 'middle', True) + T(60, 200, 'hombres', AC, 12, 'middle', True) + T(230, 200, 'mujeres', C5, 12, 'middle', True)
    s += caja(310, 30, 190, 140, 'Envejecimiento', ['pocos nacimientos', 'vida más larga', 'base estrecha', 'en España'], C3, 12)
    return lienzo(520, 210, s, 'Pirámide de población')


def _t2():
    s = mapa_esp(10, 30, .75, C2, False) + flecha(280, 130, 200, 112, C4, 2.4) + T(240, 152, 'inmigración', C4, 13, 'middle', True) + flecha(200, 70, 280, 52, C6, 2.4) + T(240, 40, 'emigración', C6, 13, 'middle', True)
    s += caja(290, 30, 210, 130, 'Causas', ['trabajo y estudios', 'huir de guerras', 'reunirse con la familia', 'el clima'], C3, 12)
    return lienzo(520, 185, s, 'Migraciones')


def _t3():
    s = ''.join(R(40 + k * 34, 160 - h, 28, h, MU, GR, .3, 1) for k, h in enumerate([50, 90, 120, 70, 100, 60]))
    s += L(20, 160, 260, 160, FG, 2) + T(140, 186, 'centro, ensanche y periferia', MU, 12, 'middle', True)
    s += caja(290, 30, 210, 130, 'Ciudades', ['industria y servicios', 'Murcia, Cartagena, Lorca', 'problemas: tráfico,', 'vivienda, contaminación'], C4, 12)
    return lienzo(520, 200, s, 'El espacio urbano')


def _t4():
    s = cadena(20, 40, [('primario|campo, mar', C6), ('secundario|industria', MU), ('terciario|servicios', C2)], None, 140, 56, 30, 13)
    s += T(260, 140, '¿qué se produce, cómo y para quién?', FG, 14, 'middle', True)
    s += T(260, 168, 'economía de mercado · planificada · mixta', MU, 13, 'middle', True)
    return lienzo(520, 185, s, 'Sectores y sistemas económicos')


def _t5():
    s = R(20, 120, 200, 50, C6, C6, .2, 0) + ''.join(P(f'M{30 + k * 20} 120v-20', C6, 2) + C(30 + k * 20, 96, 6, C6, C6, .5) for k in range(10)) + T(120, 190, 'regadío: Campo de Cartagena', C6, 12, 'middle', True)
    s += engranaje(290, 90, 34, 10, MU) + T(290, 150, 'industria', MU, 12, 'middle', True)
    s += sol(420, 60, 20) + R(390, 110, 70, 30, C2, C2, .3, 2) + T(425, 170, 'energía solar', AM, 12, 'middle', True)
    return lienzo(520, 205, s, 'Agricultura, industria y energía')


def _t6():
    s = globo(90, 100, 60) + P('M40 70q50 -40 100 0M30 120q60 40 120 0', C4, 2, dash='5 4')
    s += sol(220, 50, 16) + onda(190, 120, 80, 6, 3, C2, 2.4) + T(230, 160, 'turismo de sol y playa', C2, 12, 'middle', True)
    s += caja(310, 30, 190, 130, 'Globalización', ['comercio mundial', 'internet', 'empresas en muchos', 'países'], C3, 12)
    return lienzo(520, 190, s, 'Servicios y globalización')


def _t7():
    s = persona(110, 40, AC, 1.3, 'lado') + C(110, 98, 62, AC, 'none', 1, 1.6) + R(56, 44, 108, 108, AC, 'none', 1, 0, 1.4)
    s += T(110, 186, 'el ser humano, medida de todo', MU, 12, 'middle', True)
    s += caja(240, 30, 260, 130, 'Renacimiento', ['mirar a Grecia y Roma', 'perspectiva y proporción', 'imprenta (hacia 1450)', 'Italia, siglo XV'], C3, 12)
    return lienzo(520, 200, s, 'Humanismo y Renacimiento')


def _t8():
    s = barco(60, 130, 1.2) + P('M110 120q120 -60 240 0', C4, 2, dash='6 4', flecha=True) + T(220, 70, '1492', C4, 16, 'middle', True)
    s += T(60, 170, 'Europa', MU, 12, 'middle', True) + T(380, 170, 'América', MU, 12, 'middle', True)
    s += brujula(440, 80, 30) + T(440, 130, 'brújula, carabela', MU, 11, 'middle', True)
    return lienzo(520, 190, s, 'Los grandes descubrimientos')


def _t9():
    s = R(30, 40, 200, 70, C3, C3, .15, 8) + T(130, 70, 'Reforma', C3, 16, 'middle', True) + T(130, 94, 'Lutero, 1517', MU, 12, 'middle', True)
    s += R(290, 40, 200, 70, C4, C4, .15, 8) + T(390, 70, 'Contrarreforma', C4, 16, 'middle', True) + T(390, 94, 'Concilio de Trento', MU, 12, 'middle', True)
    s += T(260, 150, 'Europa dividida: católicos y protestantes', FG, 14, 'middle', True)
    return lienzo(520, 175, s, 'Las reformas religiosas')


def _t10():
    s = cadena(20, 40, [('Reyes Católicos|1474-1516', C3), ('Carlos I|1516-1556', C4), ('Felipe II|1556-1598', C2)], None, 140, 56, 30, 13)
    s += T(260, 140, 'unión dinástica, cada reino con sus leyes', FG, 13, 'middle', True)
    s += T(260, 168, 'un imperio «donde no se pone el sol»', MU, 13, 'middle', True)
    return lienzo(520, 185, s, 'Reyes Católicos y Austrias mayores')


def _t11():
    s = caja(20, 20, 150, 100, 'Crisis', ['guerras, pestes', 'malas cosechas'], C5, 12)
    s += caja(185, 20, 150, 100, 'Absolutismo', ['Luis XIV', '«el Estado soy yo»'], C4, 12)
    s += caja(350, 20, 150, 100, 'Ciencia', ['Galileo, Newton', 'experimentar'], C2, 12)
    s += T(260, 160, 'el siglo XVII: tiempos difíciles y nuevas ideas', FG, 13, 'middle', True)
    return lienzo(520, 180, s, 'El siglo XVII')


def _t12():
    s = P('M40 180V80q70 -70 140 0v100', C4, 3) + P('M60 180V100q50 -50 100 0v80', AM, 2)
    s += P('M80 120q30 -20 60 0', C4, 2) + T(110, 200, 'curvas, dorados, emoción', C4, 12, 'middle', True)
    s += caja(230, 30, 270, 140, 'Región de Murcia', ['fachada de la catedral', 'de Murcia (s. XVIII)', 'Salzillo: imaginería', 'huerta y regadío'], C3, 12)
    return lienzo(520, 210, s, 'El Barroco')


D = {
    1: ('Población', _t1(), 'Una pirámide de base estrecha indica una población envejecida.'),
    2: ('Migraciones', _t2(), 'España ha sido país de emigración y hoy recibe inmigrantes.'),
    3: ('Ciudades', _t3(), 'La ciudad crece del centro histórico al ensanche y la periferia.'),
    4: ('Economía', _t4(), 'Tres sectores y distintas formas de organizar la economía.'),
    5: ('Producir', _t5(), 'Agricultura de regadío, industria y energías renovables en la Región.'),
    6: ('Servicios', _t6(), 'El turismo y la globalización conectan lugares lejanos.'),
    7: ('Renacimiento', _t7(), 'El ser humano pasa al centro.'),
    8: ('Descubrimientos', _t8(), 'Nuevas técnicas de navegación llevaron a América.'),
    9: ('Reformas', _t9(), 'La cristiandad occidental se divide.'),
    10: ('La Monarquía Hispánica', _t10(), 'De la unión dinástica al gran imperio.'),
    11: ('Siglo XVII', _t11(), 'Crisis, reyes absolutos y revolución científica.'),
    12: ('Barroco', _t12(), 'Un arte que busca emocionar.'),
}
