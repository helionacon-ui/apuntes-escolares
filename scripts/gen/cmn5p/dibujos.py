from dib import *


def _t1():
    s = cadena(15, 30, ['Pregunta', 'Hipótesis', 'Experimento', 'Datos', 'Conclusión'], None, 88, 46, 14, 12)
    s += R(40, 110, 200, 80, C2, C2, .08, 8) + T(140, 135, 'cambio: la luz', C4, 13, 'middle', True) + T(140, 158, 'mido: lo que crece', C6, 13, 'middle', True) + T(140, 181, 'igual: agua, tierra…', MU, 13, 'middle', True)
    s += grafico_barras(300, 100, 190, 80, [3, 8], ['oscuro', 'luz'], [MU, C6], 10)
    return lienzo(520, 210, s, 'Método científico y variables')


def _t2():
    s = celula(130, 100, 90, 60, C6, False) + T(130, 190, 'célula animal', C6, 13, 'middle', True) + rotulo(140, 96, 250, 22, 'núcleo', C3)
    s += celula(370, 100, 90, 60, C6, True) + T(370, 190, 'célula vegetal', C6, 13, 'middle', True) + rotulo(304, 104, 440, 22, 'cloroplasto', C6)
    return lienzo(520, 205, s, 'Célula animal y vegetal')


def _t3():
    s = persona(120, 26, MU, 2, 'abajo')
    s += P('M120 96v10q-14 14 0 26q-18 8 -8 20q16 6 24 -8', C4, 3) + rotulo(124, 120, 250, 124, 'aparato digestivo', C4)
    s += E(106, 78, 9, 15, C2, C2, .35) + E(134, 78, 9, 15, C2, C2, .35) + rotulo(140, 70, 250, 44, 'pulmones', C2)
    s += corazon(124, 86, .3) + rotulo(126, 88, 250, 84, 'corazón', C5)
    s += cadena(280, 155, ['comer', 'digerir', 'sangre', 'células'], None, 50, 34, 10, 11)
    return lienzo(520, 200, s, 'Aparatos de la nutrición')


def _t4():
    s = cadena(20, 40, [('Estímulo|¡quema!', C4), ('Nervios|médula', C3), ('Respuesta|retiro la mano', C6)], None, 140, 56, 30, 13)
    s += T(260, 130, 'acto reflejo: la médula responde antes de que pienses', FG, 14, 'middle', True)
    s += persona(80, 150, AC, .5) + P('M100 170l30 -10', C4, 3) + R(130, 150, 30, 20, C4, C4, .5, 3)
    return lienzo(520, 200, s, 'El acto reflejo')


def _t5():
    s = P('M30 160q60 -20 120 0t120 0t120 0t100 0', C2, 2.4) + R(30, 160, 460, 40, C2, C2, .12, 0, 0)
    s += pez(60, 180, .5) + pez(200, 185, .4) + T(330, 190, 'Mar Menor', C2, 14, 'middle', True)
    s += cadena(20, 30, [('alga', C6), ('pez|pequeño', C2), ('pez|grande', AC), ('gaviota', MU)], None, 100, 50, 22, 13)
    s += pajaro(450, 120, 2)
    return lienzo(520, 205, s, 'Cadena alimentaria del Mar Menor')


def _t6():
    s = vaso(30, 60, 70, 80, .8, C2) + ''.join(C(50 + k * 10, 100 + (k % 2) * 10, 2, FG, FG) for k in range(4)) + T(65, 170, 'agua salada:', C2, 12, 'middle', True) + T(65, 186, 'mezcla homogénea', C2, 12, 'middle', True)
    s += vaso(150, 60, 70, 80, .8, C2) + ''.join(C(165 + k * 12, 128, 5, 'var(--c4,#8a5a2b)', 'var(--c4,#8a5a2b)', .6) for k in range(4)) + T(185, 170, 'agua y arena:', C4, 12, 'middle', True) + T(185, 186, 'heterogénea', C4, 12, 'middle', True)
    s += L(290, 60, 290, 160, MU, 6) + P('M282 60h16', MU, 3) + ''.join(C(286 + (k % 2) * 8, 80 + k * 14, 4, C4, C4, .8, 0) for k in range(6))
    s += T(330, 120, 'el clavo se oxida:', C4, 13, 'start', True) + T(330, 140, 'cambio químico', C4, 13, 'start', True)
    return lienzo(520, 200, s, 'Mezclas y cambios químicos')


def _t7():
    s = bombilla(70, 90, 1.1) + T(90, 180, 'eléctrica: luz y calor', AMA, 12, 'middle', True)
    s += L(180, 120, 330, 120, FG, 3) + T(255, 110, 'mesa', MU, 12) + ondas_sonido(200, 130, 3, C3) + P('M340 110a14 14 0 1 1 0 28', FG, 2) + T(255, 180, 'el sonido viaja por sólidos', C3, 12, 'middle', True)
    s += sol(440, 60, 16) + L(440, 80, 420, 160, AMA, 2) + L(440, 80, 460, 160, AMA, 2) + R(400, 160, 80, 10, MU, GR, .5) + T(440, 196, 'luz: en línea recta', AMA, 12, 'middle', True)
    return lienzo(520, 210, s, 'Energía, luz y sonido')


AMA = '#eab308'


def _t8():
    s = P('M60 60H260V160H60Z', FG, 2.4) + pila(120, 147, 70, 26) + bombilla(260, 110, .6)
    s += L(60, 60, 60, 160, FG, 2.4) + C(160, 60, 4, FG, FG) + L(160, 60, 190, 44, C4, 3) + C(200, 60, 4, FG, FG)
    s += T(175, 30, 'interruptor', C4, 13, 'middle', True) + T(160, 196, 'circuito cerrado: la bombilla luce', FG, 12, 'middle', True)
    s += iman(360, 50, 1) + T(390, 150, 'polos N y S', C4, 13, 'middle', True) + T(390, 170, 'iguales se repelen', MU, 12, 'middle', True)
    return lienzo(520, 210, s, 'Circuito eléctrico e imán')


def _t9():
    s = ''
    blocks = [('al empezar', AM), ('repetir 4 veces', C2), ('avanzar 10 pasos', AC), ('girar 90°', AC)]
    for k, (t, c) in enumerate(blocks):
        x = 30 + (20 if k >= 2 else 0)
        s += R(x, 30 + k * 36, 180, 30, c, c, .3, 8) + T(x + 12, 50 + k * 36, t, FG, 14, 'start', True)
    s += P('M330 150h80v-80h-80z', C4, 3, dash='6 4') + persona(330, 130, C4, .3) + T(370, 190, '¡un cuadrado!', C4, 13, 'middle', True)
    return lienzo(520, 205, s, 'Programar con bloques')


def _t10():
    s = globo(100, 100, 60) + P('M100 40a60 60 0 0 1 0 120z', FG, 0, FG, .25) + sol(250, 100, 20) + T(100, 186, 'de día y de noche', MU, 12, 'middle', True)
    s += termometro(340, 30, 110, .8, C4, '') + T(370, 60, 'clima mediterráneo:', C4, 13, 'start', True) + T(370, 80, 'veranos calurosos,', MU, 12, 'start') + T(370, 98, 'poca lluvia', MU, 12, 'start')
    s += T(400, 196, 'reducir · reutilizar · reciclar', C6, 13, 'middle', True)
    return lienzo(520, 200, s, 'La Tierra y el clima')


def _t11():
    s = L(20, 130, 500, 130, FG, 3)
    for x, t, c, f in ((30, 'Edad Media', C3, castillo), (190, 'Edad Moderna', C4, None), (350, 'Edad Contemporánea', C6, None)):
        s += R(x, 98, 150, 24, c, c, .2, 6) + T(x + 75, 115, t, c, 13, 'middle', True)
    s += castillo(60, 40, 80, 50, C3) + barco(220, 80, .9) + ordenador(400, 30, 70, 50)
    s += T(105, 145, '476 – 1492', MU, 12) + T(265, 145, '1492 – 1789', MU, 12) + T(425, 145, '1789 – hoy', MU, 12)
    s += T(260, 190, 'catedral de Murcia: estilos de varias épocas', FG, 13, 'middle', True)
    return lienzo(520, 200, s, 'Edades de la historia')


def _t12():
    s = caja(20, 30, 150, 80, 'Legislativo', ['Cortes: leyes'], AC, 13) + caja(185, 30, 150, 80, 'Ejecutivo', ['Gobierno'], C4, 13) + caja(350, 30, 150, 80, 'Judicial', ['jueces'], C3, 13)
    s += cadena(30, 140, [('agricultor', C6), ('fábrica', MU), ('tienda', C4)], None, 120, 40, 40, 14)
    s += T(260, 200, 'sectores primario → secundario → terciario', FG, 13, 'middle', True)
    return lienzo(520, 210, s, 'Poderes del Estado y sectores')


D = {
    1: ('Investigar', _t1(), 'Solo cambias una variable y mides lo que pasa; lo demás se queda igual.'),
    2: ('La célula', _t2(), 'Todas tienen núcleo; las vegetales, además, pared y cloroplastos.'),
    3: ('Nutrirse', _t3(), 'Digestión, respiración y circulación trabajan juntas para llevar alimento y oxígeno a las células.'),
    4: ('Reaccionar', _t4(), 'En un reflejo la respuesta llega antes de pensar.'),
    5: ('Un ecosistema', _t5(), 'Si desaparece un eslabón, los demás lo notan.'),
    6: ('Mezclas y cambios', _t6(), 'En una mezcla las sustancias siguen siendo las mismas; en un cambio químico aparece otra.'),
    7: ('Energía, luz y sonido', _t7(), 'La energía se transforma; la luz va en línea recta y el sonido necesita un medio.'),
    8: ('Circuitos e imanes', _t8(), 'Si el circuito está cerrado, pasa la corriente.'),
    9: ('Programar', _t9(), 'Repetir 4 veces «avanzar y girar 90°» dibuja un cuadrado.'),
    10: ('La Tierra y el clima', _t10(), 'La Tierra gira: la mitad está de día y la otra de noche.'),
    11: ('De la Edad Media a hoy', _t11(), 'Cada edad empieza con un gran cambio.'),
    12: ('Vivir en sociedad', _t12(), 'El poder se reparte en tres; la economía une a quien produce, transforma y vende.'),
}
