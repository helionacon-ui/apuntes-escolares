from dib import *

RO, AMA, AZ = '#e11d48', '#eab308', '#2563eb'


def _t1():
    s = marco(30, 30, 140, 110) + persona(100, 60, C4, .8) + T(100, 170, 'mirar con calma', FG, 13, 'middle', True)
    s += cadena(200, 40, ['¿Qué veo?', '¿Qué siento?', '¿Qué me|recuerda?'], None, 96, 54, 14, 13)
    s += T(355, 150, 'museo, teatro, concierto…', MU, 13, 'middle', True)
    return lienzo(520, 190, s, 'Cómo mirar una obra de arte')


def _t2():
    s = C(40, 50, 5, FG, FG) + L(70, 50, 150, 50, AC, 3) + onda(170, 50, 90, 10, 1.5, C2, 3) + P('M280 66l14 -30 14 30 14 -30 14 30', C4, 3)
    s += R(40, 100, 90, 60, AC, AC, .2) + T(85, 180, 'ventana: rectángulo', MU, 12)
    s += ''.join(L(180 + k * 8, 100, 176 + k * 8, 160, 'var(--c4,#8a5a2b)', 2) for k in range(12)) + T(225, 180, 'textura rugosa', MU, 12)
    s += R(320, 90, 180, 90, FG, 'none', 1, 2) + L(380, 90, 380, 180, LN, 1, '3 3') + L(440, 90, 440, 180, LN, 1, '3 3') + L(320, 120, 500, 120, LN, 1, '3 3') + L(320, 150, 500, 150, LN, 1, '3 3') + C(380, 120, 10, C5, C5, .6)
    s += T(410, 200, 'componer: punto de interés', MU, 12)
    return lienzo(520, 210, s, 'Elementos visuales y composición')


def _t3():
    s = ''
    for k, (c, t) in enumerate(((RO, 'rojo'), ('#f97316', 'naranja'), (AMA, 'amarillo'), ('#16a34a', 'verde'), (AZ, 'azul'), ('#9333ea', 'morado'))):
        s += sector(140, 105, 85, k * 60, (k + 1) * 60, c, .55)
        a = math.radians(k * 60 + 30 - 90)
        s += T(140 + 108 * math.cos(a), 105 + 102 * math.sin(a) + 4, t, FG, 12, 'middle', True)
    s += etiqueta(380, 40, 'cálidos', C4) + etiqueta(380, 100, 'fríos', AZ)
    s += fraccion_barra(300, 140, 200, 26, 5, 0) + ''.join(R(300 + k * 40, 140, 40, 26, FG, AZ, .2 + k * .18, 0, 1) for k in range(5)) + T(400, 190, 'añadir negro: más oscuro', MU, 12)
    return lienzo(520, 210, s, 'El círculo cromático')


def _t4():
    s = R(30, 60, 100, 18, C5, C5, .7, 6) + R(30, 90, 100, 18, AZ, AZ, .7, 6) + T(80, 140, 'ceras (seca)', FG, 13, 'middle', True)
    s += C(220, 80, 34, AZ, AZ, .15, 0) + C(240, 90, 30, RO, RO, .12, 0) + T(230, 140, 'acuarela (húmeda)', FG, 13, 'middle', True)
    s += cilindro(370, 60, 16, 60, 'var(--c4,#8a5a2b)') + cilindro(410, 50, 16, 70, 'var(--c4,#8a5a2b)') + cilindro(450, 60, 16, 60, 'var(--c4,#8a5a2b)') + T(410, 160, 'castillo de rollos', FG, 13, 'middle', True)
    return lienzo(520, 180, s, 'Técnicas secas, húmedas y volumen')


def _t5():
    s = R(30, 30, 150, 150, FG, 'none', 1, 2, 3) + cara(105, 105, 55, 'sorpresa', C5) + T(105, 200, 'primer plano', C5, 13, 'middle', True)
    s += R(200, 30, 150, 150, FG, 'none', 1, 2, 3) + montana(210, 150, 60, 40) + barco(270, 150, .6) + onda(200, 160, 150, 3, 6, C2, 2) + T(275, 200, 'plano general', C2, 13, 'middle', True)
    s += PG([(430, 50), (450, 80), (490, 70), (465, 100), (495, 130), (455, 120), (440, 160), (425, 120), (385, 130), (410, 100), (380, 70), (420, 80)], C4, AMA, .5) + T(440, 110, '¡PLAF!', C4, 15, 'middle', True)
    s += T(440, 200, 'onomatopeya', C4, 13, 'middle', True)
    return lienzo(520, 210, s, 'Planos y onomatopeyas')


def _t6():
    s = ''
    for k in range(5):
        x = 20 + k * 100
        s += R(x, 40, 90, 80, MU, 'var(--surface,#fff)', 1, 4) + persona(x + 45, 56, C4, .6, ['abajo', 'lado', 'arriba', 'lado', 'abajo'][k])
    s += flecha(20, 150, 500, 150, MU, 2.4, '12 dibujos por segundo = movimiento')
    s += T(260, 190, 'storyboard: el cómic de la película', AC, 14, 'middle', True)
    return lienzo(520, 205, s, 'Fotogramas de una animación')


def _t7():
    s = pajaro(60, 70, 2.6) + onda(30, 110, 100, 8, 5, C3, 2) + T(80, 150, 'agudo', C3, 14, 'middle', True)
    s += nube(170, 90, 1, GR) + P('M210 100l-10 24h14l-10 24', AMA, 3) + onda(170, 160, 100, 14, 1.2, C4, 2.4) + T(220, 190, 'grave', C4, 14, 'middle', True)
    s += ''.join(caja(300 + (k % 2) * 112, 30 + (k // 2) * 84, 104, 74, t, [d], c, 12) for k, (t, d, c) in enumerate((('altura', 'agudo / grave', C3), ('duración', 'largo / corto', C2), ('intensidad', 'fuerte / suave', C4), ('timbre', '¿quién suena?', C6))))
    return lienzo(520, 205, s, 'Cualidades del sonido')


def _t8():
    s = pentagrama(30, 40, 300, 12)
    notas = [('do', 100), ('re', 94), ('mi', 88), ('fa', 82), ('sol', 76), ('la', 70), ('si', 64)]
    for k, (n, y) in enumerate(notas):
        s += nota(60 + k * 38, y, AC) + T(60 + k * 38, 130, n, AC, 12, 'middle', True)
    s += L(52, 100, 70, 100, FG, 1.4)
    s += nota(380, 90, C4) + T(380, 120, 'negra: ta', C4, 12, 'middle', True)
    s += nota(440, 90, C6) + nota(470, 90, C6) + L(447, 54, 477, 54, C6, 4) + T(460, 120, 'corcheas: ti-ti', C6, 12, 'middle', True)
    s += T(260, 180, 'las notas suben como una escalera: línea, espacio, línea…', MU, 13)
    return lienzo(520, 195, s, 'Notas en el pentagrama y figuras')


def _t9():
    s = ''.join(L(40 + k * 50, 40, 40 + k * 50, 80, FG if k % 3 == 0 else LN, 3 if k % 3 == 0 else 2) for k in range(10))
    s += T(260, 30, '3/4 vals: UN-dos-tres', C3, 14, 'middle', True)
    s += ''.join(L(40 + k * 50, 120, 40 + k * 50, 160, FG if k % 2 == 0 else LN, 3 if k % 2 == 0 else 2) for k in range(10))
    s += T(260, 186, '2/4 marcha: UN-dos', C4, 14, 'middle', True)
    return lienzo(520, 200, s, 'Compases de dos y tres tiempos')


def _t10():
    s = guitarra(60, 160, .8) + T(60, 190, 'cuerda', C4, 13, 'middle', True)
    s += flauta(110, 80, 110) + T(165, 120, 'viento', AMA, 13, 'middle', True)
    s += tambor(280, 110, 24) + C(340, 120, 12, FG, 'var(--c4,#8a5a2b)', .5) + C(360, 120, 12, FG, 'var(--c4,#8a5a2b)', .5) + T(310, 190, 'percusión', C6, 13, 'middle', True)
    s += persona(450, 60, C3, 1) + bocadillo(400, 10, 100, 34, '¡la voz!', C3, 13)
    return lienzo(520, 205, s, 'Familias de instrumentos')


def _t11():
    s = persona(80, 50, C6, 1.2, 'arriba') + persona(160, 50, C5, 1.2, 'arriba') + P('M60 140q60 30 120 0', C6, 2, dash='4 4')
    s += guitarra(260, 160, .7) + tambor(330, 140, 18) + nota(390, 90, C3, True) + nota(420, 80, C3)
    s += T(260, 200, 'traje huertano · cuadrillas · aguilandos', FG, 14, 'middle', True)
    return lienzo(520, 210, s, 'Música y danza de la Región de Murcia')


def _t12():
    s = cadena(20, 40, ['Idea', 'Guion', 'Ensayo', 'Estreno'], None, 104, 50, 22, 15)
    s += cara(80, 150, 26, 'triste', C2) + cara(160, 150, 26, 'feliz') + T(120, 196, 'expresar sin palabras', MU, 13, 'middle', True)
    s += persona(360, 110, C3, .8, 'arriba') + persona(420, 110, C5, .8, 'lado') + T(390, 205, 'danza', C3, 13, 'middle', True)
    return lienzo(520, 215, s, 'Pasos de un proyecto artístico')


import math

D = {
    1: ('Mirar el arte', _t1(), 'Pregúntate qué ves, qué sientes y qué te recuerda.'),
    2: ('Con qué se dibuja', _t2(), 'Puntos, líneas, formas y texturas; y se colocan con intención.'),
    3: ('El círculo de colores', _t3(), 'Entre dos primarios sale su secundario. El negro oscurece; el blanco aclara.'),
    4: ('Técnicas', _t4(), 'Secas (ceras, lápices) y húmedas (acuarela, témpera). Y con volumen.'),
    5: ('Fotografía y cómic', _t5(), 'El primer plano muestra emociones; el plano general, el lugar.'),
    6: ('Animar', _t6(), 'Muchas imágenes seguidas, un poco distintas, parecen moverse.'),
    7: ('Cómo es un sonido', _t7(), 'Altura, duración, intensidad y timbre.'),
    8: ('Leer notas', _t8(), 'Cada línea y cada espacio es una nota.'),
    9: ('Contar el compás', _t9(), 'El primer tiempo de cada compás es el más fuerte.'),
    10: ('Instrumentos', _t10(), 'Cuerda, viento y percusión, y la voz, el primer instrumento.'),
    11: ('Nuestra música', _t11(), 'Música y bailes que han pasado de abuelos a nietos.'),
    12: ('Un proyecto', _t12(), 'Idea, guion, ensayos y… ¡estreno!'),
}
