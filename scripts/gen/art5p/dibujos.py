import math
from dib import *

RO, AMA, AZ, NA = '#e11d48', '#eab308', '#2563eb', '#f97316'


def _t1():
    s = marco(30, 30, 130, 110) + persona(95, 55, C4, .8) + T(95, 170, 'belén, cuadro…', MU, 12, 'middle', True)
    s += persona(220, 50, C6, 1) + P('M200 120h40', C6, 2) + T(220, 170, 'traje de huertano', MU, 12, 'middle', True)
    s += R(300, 40, 190, 100, C3, C3, .1, 4) + C(350, 90, 20, NA, NA, .5, 1) + P('M400 70l30 40 30 -30', C2, 4) + T(395, 170, 'mural del barrio', MU, 12, 'middle', True)
    return lienzo(520, 190, s, 'El arte está en muchos sitios')


def _t2():
    s = L(30, 70, 200, 70, C2, 3) + T(115, 100, 'horizontal: calma', C2, 13, 'middle', True)
    s += P('M250 90l20 -40 20 40 20 -40 20 40', C4, 3) + T(290, 120, 'quebrada: nervio', C4, 13, 'middle', True)
    s += P('M380 40l-20 40h24l-20 50', AMA, 3) + T(420, 120, 'rayo', AMA, 13, 'middle', True)
    s += ''.join(P(f'M{40 + k * 12} 140q4 20 0 40', 'var(--c4,#8a5a2b)', 2) for k in range(12)) + T(110, 200, 'textura de corteza', MU, 12, 'middle', True)
    return lienzo(520, 210, s, 'Líneas que transmiten emociones')


def _t3():
    s = ''
    cols = [(RO, 'rojo'), (NA, 'naranja'), (AMA, 'amarillo'), ('#16a34a', 'verde'), (AZ, 'azul'), ('#9333ea', 'morado')]
    for k, (c, t) in enumerate(cols):
        s += sector(130, 105, 85, k * 60, (k + 1) * 60, c, .55)
    s += L(130 + 85 * math.cos(math.radians(30 - 90)), 105 + 85 * math.sin(math.radians(30 - 90)), 130 + 85 * math.cos(math.radians(210 - 90)), 105 + 85 * math.sin(math.radians(210 - 90)), FG, 2, '5 4')
    s += T(130, 205, 'opuestos = complementarios', FG, 13, 'middle', True)
    s += R(300, 40, 190, 100, AZ, AZ, .4, 0) + P('M380 80h30v50h-30z', NA, 2, NA, 1) + T(395, 165, 'naranja sobre azul: destaca', FG, 13, 'middle', True)
    return lienzo(520, 215, s, 'Colores complementarios')


def _t4():
    s = R(30, 40, 200, 120, AZ, AZ, .25, 4) + ''.join(P(f'M{50 + k * 30} 60q10 30 0 80', 'var(--surface,#fff)', 6) for k in range(6)) + T(130, 190, 'cera + acuarela: la cera repele', FG, 12, 'middle', True)
    s += cilindro(300, 70, 20, 80, 'var(--c4,#8a5a2b)') + cilindro(350, 60, 20, 90, 'var(--c4,#8a5a2b)') + cilindro(400, 70, 20, 80, 'var(--c4,#8a5a2b)') + PG([(330, 60), (350, 30), (370, 60)], RO, RO, .4)
    s += T(350, 190, 'castillo con rollos', FG, 12, 'middle', True)
    return lienzo(520, 205, s, 'Técnica mixta y volumen')


def _t5():
    s = R(20, 30, 150, 120, FG, 'none', 1, 2, 3) + montana(30, 130, 60, 40) + onda(20, 136, 150, 3, 6, C2, 2) + sol(140, 60, 10) + T(95, 175, 'plano general', C2, 13, 'middle', True)
    s += R(185, 30, 150, 120, FG, 'none', 1, 2, 3) + E(260, 95, 50, 40, RO, RO, .5) + C(260, 55, 18, FG, FG, .8) + ''.join(C(260 + dx, 95 + dy, 8, FG, FG, 1, 0) for dx, dy in ((-20, -5), (20, -5), (-10, 20), (15, 22))) + T(260, 175, 'plano detalle', RO, 13, 'middle', True)
    s += PG([(430, 50), (450, 80), (490, 70), (465, 100), (495, 130), (455, 120), (440, 160), (425, 120), (385, 130), (410, 100), (380, 70), (420, 80)], C4, AMA, .5) + T(440, 110, '¡PLAF!', C4, 14, 'middle', True)
    return lienzo(520, 195, s, 'Planos fotográficos y onomatopeya')


def _t6():
    s = cadena(20, 30, ['Guion', 'Storyboard', 'Grabar|foto a foto', 'Montar|y sonido'], None, 112, 54, 14, 13)
    for k in range(6):
        s += R(30 + k * 78, 120, 70, 54, MU, 'var(--surface,#fff)', 1, 3) + balon(65 + k * 78, 165 - [0, 18, 30, 30, 18, 0][k], 8)
    s += T(260, 200, '24 fotos = 1 segundo de película', MU, 12, 'middle', True)
    return lienzo(520, 210, s, 'Fases de una película de animación')


def _t7():
    s = pajaro(60, 60, 2.6) + onda(20, 100, 100, 8, 6, C3, 2) + T(70, 140, 'agudo', C3, 13, 'middle', True)
    s += tambor(190, 80, 28) + onda(150, 130, 100, 16, 1.2, C4, 2.4) + T(200, 165, 'grave', C4, 13, 'middle', True)
    s += P('M330 60h40v50h-40zM370 70l30 -20v80l-30 -20', FG, 2.4, GR, .3) + ondas_sonido(400, 90, 3, RO) + T(380, 165, 'auriculares: ¡bajito!', RO, 13, 'middle', True)
    return lienzo(520, 185, s, 'Altura del sonido y cuidado del oído')


def _t8():
    s = pentagrama(30, 40, 460, 12)
    figs = [('redonda', 4), ('blanca', 2), ('negra', 1), ('corchea', .5)]
    x = 60
    for k, (n, d) in enumerate(figs):
        if n == 'redonda':
            s += E(x, 70, 9, 6, AC, 'none', 1, 2.2, -20)
        elif n == 'blanca':
            s += E(x, 70, 8, 6, AC, 'none', 1, 2, -20) + L(x + 7, 68, x + 7, 34, AC, 2.4)
        else:
            s += nota(x, 70, AC, n == 'corchea')
        s += T(x, 120, n, AC, 12, 'middle', True) + T(x, 140, ('1/2 tiempo' if d < 1 else f'{d:g} tiempo{"s" if d > 1 else ""}'), MU, 12)
        x += 110
    s += T(260, 180, '2 corcheas = 1 negra · 2 negras = 1 blanca · 2 blancas = 1 redonda', FG, 13, 'middle', True)
    return lienzo(520, 195, s, 'Figuras musicales y su duración')


def _t9():
    s = ''.join(L(40 + k * 45, 50, 40 + k * 45, 90, FG if k % 2 == 0 else LN, 3 if k % 2 == 0 else 2) for k in range(10)) + T(260, 36, '2/4: UN-dos (marcha)', C4, 13, 'middle', True)
    s += ''.join(L(40 + k * 45, 130, 40 + k * 45, 170, FG if k % 3 == 0 else LN, 3 if k % 3 == 0 else 2) for k in range(10)) + T(260, 196, '3/4: UN-dos-tres (vals, parranda)', C3, 13, 'middle', True)
    return lienzo(520, 210, s, 'Compases binario y ternario')


def _t10():
    s = flauta(30, 60, 110) + T(85, 100, 'viento madera', AMA, 12, 'middle', True)
    s += guitarra(210, 160, .8) + T(210, 190, 'cuerda pulsada', C4, 12, 'middle', True)
    s += P('M300 140q-20 -40 10 -60q-20 -30 10 -50q30 20 10 50q30 20 10 60z', C4, 2.4, C4, .3) + L(280, 50, 340, 150, FG, 2) + T(310, 190, 'cuerda frotada', C4, 12, 'middle', True)
    s += persona(400, 60, C3, .8) + persona(440, 60, C6, .8) + persona(480, 60, AC, .8) + T(440, 150, 'coro a varias voces', MU, 12, 'middle', True)
    return lienzo(520, 205, s, 'Familias de instrumentos y coro')


def _t11():
    s = persona(70, 50, C6, 1.1, 'arriba') + persona(140, 50, C5, 1.1, 'arriba') + T(105, 160, 'parranda: UN-dos-tres', C6, 13, 'middle', True)
    s += persona(300, 60, C3, 1) + bocadillo(230, 10, 120, 36, 'verso…', C3, 13) + persona(420, 60, C4, 1) + bocadillo(360, 110, 130, 36, '…y respuesta', C4, 13)
    s += T(360, 190, 'trovo: duelo de versos improvisados', MU, 13, 'middle', True)
    return lienzo(520, 205, s, 'Parranda y trovo')


def _t12():
    s = cara(70, 80, 30, 'triste', C2) + T(70, 140, 'triste: hombros caídos', MU, 12, 'middle', True)
    s += cadena(170, 40, ['Reparto|de tareas', 'Decorados|de cartón', 'Ensayo', 'Función'], None, 76, 52, 8, 11)
    s += R(170, 120, 330, 60, C5, C5, .1, 4) + P('M170 120q40 20 0 60M500 120q-40 20 0 60', C5, 2.4, C5, .3) + persona(330, 126, AC, .45, 'arriba')
    return lienzo(520, 195, s, 'Un proyecto artístico en grupo')


D = {
    1: ('El arte está cerca', _t1(), 'Un belén, un traje tradicional o un mural también son arte.'),
    2: ('Las líneas hablan', _t2(), 'La horizontal tranquiliza; la quebrada inquieta.'),
    3: ('Complementarios', _t3(), 'Los colores opuestos en el círculo se hacen destacar el uno al otro.'),
    4: ('Técnicas', _t4(), 'La cera rechaza el agua: así aparecen dibujos blancos bajo la acuarela.'),
    5: ('Planos', _t5(), 'Cuanto más cerca, más detalle; cuanto más lejos, más lugar.'),
    6: ('Hacer cine', _t6(), 'Cada fotograma cambia un poquito: al pasarlos rápido, hay movimiento.'),
    7: ('El sonido', _t7(), 'Agudo o grave según lo rápido que vibra. Y cuida tus oídos.'),
    8: ('Figuras', _t8(), 'Cada figura dura el doble que la siguiente.'),
    9: ('Compases', _t9(), 'El primer tiempo de cada compás es el fuerte.'),
    10: ('Instrumentos', _t10(), 'Viento, cuerda (pulsada o frotada), percusión… y la voz.'),
    11: ('Folclore murciano', _t11(), 'La parranda va en tres; el trovo es un duelo de versos.'),
    12: ('Un proyecto', _t12(), 'Repartir tareas, preparar, ensayar y representar.'),
}
