from dib import *


def _linea(hitos, titulo):
    s = L(20, 100, 500, 100, FG, 3, flecha=True)
    n = len(hitos)
    for k, (fecha, texto, c) in enumerate(hitos):
        x = 50 + k * 430 / max(1, n - 1)
        s += C(x, 100, 7, c, c) + T(x, 80, fecha, c, 13, 'middle', True)
        s += lineas(x, 128, texto.split('|'), FG, 12, 'middle')
    return lienzo(520, 180, s, titulo)


def _t1():
    s = persona(60, 60, C4, 1.2, 'arriba') + cadena(130, 40, [('partida', C2), ('pruebas', C4), ('regreso', C6)], None, 100, 46, 22, 13)
    s += caja(130, 120, 370, 70, 'Épica', ['Gilgamesh · Ilíada · Odisea · Eneida: el viaje del héroe'], C3, 12)
    return lienzo(520, 205, s, 'El viaje del héroe')


def _t2():
    s = P('M40 180A220 140 0 0 1 480 180', MU, 2.4) + P('M100 180A160 95 0 0 1 420 180', MU, 1.6) + R(200, 150, 120, 30, AM, AM, .3, 2, 2)
    s += T(260, 170, 'escena', FG, 12, 'middle', True)
    s += cara(170, 90, 24, 'triste', C5) + cara(350, 90, 24, 'feliz', C6)
    s += T(170, 135, 'tragedia', C5, 13, 'middle', True) + T(350, 135, 'comedia', C6, 13, 'middle', True)
    return lienzo(520, 200, s, 'El teatro griego')


def _t3():
    s = castillo(40, 60, 120, 80, MU) + T(100, 170, 'amor cortés', C5, 13, 'middle', True)
    s += caja(200, 20, 300, 160, 'Edad Media', ['cantares de gesta', 'Dante: viaje por el más allá', 'relatos enmarcados:', 'historias dentro de una historia'], C3, 12)
    return lienzo(520, 200, s, 'La Edad Media')


def _t4():
    s = ''
    for k, (n, c) in enumerate([(4, C2), (4, C2), (3, C4), (3, C4)]):
        s += R(40, 30 + k * 40, 30 + n * 30, 30, c, c, .15, 4, 2) + T(50 + n * 15, 50 + k * 40, f'{n} versos', c, 12, 'middle', True)
    s += T(110, 200, 'soneto: 14 versos', AC, 13, 'middle', True)
    s += caja(240, 20, 260, 170, 'Renacimiento', ['vuelta a los clásicos', 'Petrarca: el soneto', 'Montaigne: el ensayo', 'el ser humano, en el centro'], C3, 12)
    return lienzo(520, 215, s, 'El soneto')


def _t5():
    s = PG([(30, 180), (230, 180), (210, 60), (50, 60)], MU, AM, .15, 2.4) + C(130, 120, 40, C4, 'none', 1, 2) + T(130, 125, 'escenario', C4, 12, 'middle', True)
    s += T(130, 205, 'el público rodea el escenario', MU, 12, 'middle', True)
    s += caja(270, 20, 230, 170, 'Shakespeare', ['tragedias: celos, poder', 'y ambición', 'comedias de enredo', 'mezcla de lo serio', 'y lo cómico'], C3, 12)
    return lienzo(520, 215, s, 'Teatro isabelino')


def _t6():
    s = bombilla(90, 60, 1.4, AM) + T(90, 180, 'la luz de la razón', AM, 13, 'middle', True)
    s += caja(200, 20, 300, 170, 'Clasicismo e Ilustración', ['tres unidades: acción,', 'tiempo y lugar', 'Molière: comedia', 'Voltaire: crítica con humor', 'la Enciclopedia'], C3, 12)
    return lienzo(520, 210, s, 'Razón y reglas')


def _t7():
    s = montana(30, 185, 180, 110, C3)
    s += C(190, 50, 20, AM, AM, .3) + T(120, 210, 'paisaje, noche, libertad', C3, 12, 'middle', True)
    s += caja(250, 20, 250, 170, 'Romanticismo', ['sentimiento > razón', 'el yo y la libertad', 'lo misterioso y lo lejano', 'Goethe, Poe, Mary Shelley'], C3, 12)
    return lienzo(520, 220, s, 'El Romanticismo')


def _t8():
    s = R(40, 40, 160, 120, FG, 'none', 1, 4, 2.4) + persona(90, 70, C4, .9) + casa(130, 100, 50, 40, MU)
    s += T(120, 185, 'la novela como un espejo', MU, 12, 'middle', True)
    s += caja(240, 20, 260, 170, 'Realismo', ['retrata la sociedad', 'narrador que lo sabe todo', 'Balzac, Flaubert, Tolstói,', 'Dickens', 'naturalismo: Zola'], C3, 12)
    return lienzo(520, 210, s, 'Realismo y naturalismo')


def _t9():
    s = cadena(20, 40, [('Baudelaire', C3), ('simbolismo', C2), ('vanguardias', C5)], None, 140, 50, 30, 13)
    s += T(260, 140, 'la poesía sugiere más de lo que dice', AC, 14, 'middle', True)
    s += T(260, 168, 'verso libre, imágenes sorprendentes', MU, 12, 'middle', True)
    return lienzo(520, 190, s, 'La poesía moderna')


def _t10():
    s = persona(70, 70, AC, 1.1) + bocadillo(110, 20, 160, 60, 'pienso, recuerdo…', C3, 12)
    s += caja(290, 20, 210, 170, 'Novela del XX', ['monólogo interior', 'el tiempo se rompe', 'Proust, Joyce, Woolf', 'Kafka'], C3, 12)
    return lienzo(520, 210, s, 'La novela se renueva')


def _t11():
    s = ordenador(40, 40, 140, 90, C5) + T(110, 170, 'distopía: un futuro vigilado', C5, 12, 'middle', True)
    s += caja(220, 20, 280, 170, 'Siglo XX', ['teatro del absurdo', 'existencialismo: ¿qué', 'sentido tiene la vida?', 'distopías: Huxley, Orwell', 'Bradbury'], C3, 12)
    return lienzo(520, 210, s, 'Teatro y distopías')


def _t12():
    s = libro(40, 40, 120, 80, AC) + flecha(180, 80, 240, 80, C2, 2.4) + T(330, 84, 'cine, cómic, series', C2, 14, 'middle', True)
    s += caja(40, 140, 460, 60, 'Tu itinerario lector', ['elige, lee, comparte y recomienda'], C6, 12)
    return lienzo(520, 215, s, 'Literatura y otras artes')


D = {1: ('Épica', _t1(), 'El héroe sale, supera pruebas y vuelve cambiado.'), 2: ('Teatro griego', _t2(), 'Las máscaras de la tragedia y la comedia.'),
     3: ('Edad Media', _t3(), 'Caballeros, damas y viajes al más allá.'), 4: ('Renacimiento', _t4(), 'El soneto: dos cuartetos y dos tercetos.'),
     5: ('Shakespeare', _t5(), 'El público rodeaba el escenario.'), 6: ('Ilustración', _t6(), 'Confianza en la razón y en las reglas.'),
     7: ('Romanticismo', _t7(), 'Sentimiento, naturaleza y libertad.'), 8: ('Realismo', _t8(), 'La novela retrata la sociedad.'),
     9: ('Poesía moderna', _t9(), 'De Baudelaire a las vanguardias.'), 10: ('Novela del XX', _t10(), 'La novela entra en la mente del personaje.'),
     11: ('Siglo XX', _t11(), 'Teatro nuevo y futuros inquietantes.'), 12: ('Hoy', _t12(), 'Las historias saltan a otras artes.')}
