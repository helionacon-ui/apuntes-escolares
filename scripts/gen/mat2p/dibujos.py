from dib import *


def _t1():
    b, w = bloques(30, 40, 243, 11)
    return lienzo(520, 230, b + T(30 + w / 2, 200, '243 = 2 centenas + 4 decenas + 3 unidades', FG, 15, 'middle', True)
                  + etiqueta(85, 30, '100 + 100', C3) + etiqueta(300, 30, '10 + 10 + 10 + 10', C2) + etiqueta(400, 30, '1+1+1', C6, anchor='start'), 'Bloques del número 243')


def _t2():
    s = bolas(30, 40, 45, AC, 7, 10, 3) + T(105, 150, 'Ana: 45', AC, 16, 'middle', True)
    s += bolas(290, 40, 54, C4, 7, 10, 3) + T(365, 150, 'Luis: 54', C4, 16, 'middle', True)
    s += T(240, 110, '<', FG, 46, 'middle', True) + T(260, 200, '45 < 54: la boca del cocodrilo se abre hacia el mayor', FG, 14)
    return lienzo(520, 220, s, 'Comparar 45 y 54 con fichas')


def _t3():
    s = bolas(20, 50, 5, AC, 12, 5) + T(182, 74, '+', FG, 34, 'middle', True) + bolas(200, 50, 3, C4, 12, 3)
    s += T(318, 74, '=', FG, 34, 'middle', True) + bolas(340, 50, 5, AC, 12, 5) + bolas(340, 80, 3, C4, 12, 3)
    s += lineas(260, 160, ['5 canicas y te dan 3: juntamos todo', '5 + 3 = 8'], FG, 16)
    return lienzo(520, 210, s, 'Sumar es juntar canicas')


def _t4():
    s = bolas(60, 50, 10, AC, 13, 5, 6, vacias=3)
    s += ''.join(P(f'M{x - 9} 86l18 18m0 -18l-18 18', C5, 3) for x in (137, 169, 201))
    s += flecha(222, 92, 340, 70, C5, 2.4, 'regalo 3', curva=-20)
    s += bolas(350, 50, 3, C5, 13, 3, 6) + lineas(260, 180, ['Tenías 10 y regalas 3: tacha 3', '10 − 3 = 7'], FG, 16)
    return lienzo(520, 220, s, 'Restar es quitar: tachamos 3 de 10')


def _t5():
    s = ''
    for k in range(4):
        s += R(20 + k * 120, 40, 104, 70, C2, C2, .1, 12, 2) + bolas(32 + k * 120, 56, 5, C2, 7, 5, 4)
        s += T(72 + k * 120, 100, '5', C2, 15, 'middle', True)
    s += T(260, 150, '5 + 5 + 5 + 5 = 20', FG, 17, 'middle', True) + T(260, 180, '4 grupos de 5 = 4 × 5 = 20', AC, 17, 'middle', True)
    return lienzo(520, 200, s, 'Multiplicar es sumar grupos iguales')


def _t6():
    s = C(110, 100, 60, AM, AM, .2, 2.4) + L(110, 40, 110, 160, FG, 2.4, '6 4') + T(80, 104, '½', FG, 22, 'middle', True) + T(140, 104, '½', FG, 22, 'middle', True)
    s += T(110, 196, 'la mitad de una pizza', FG, 14)
    s += persona(300, 40, AC, .9) + persona(440, 40, C4, .9)
    s += bolas(270, 130, 5, AC, 8, 5, 3) + bolas(410, 130, 5, C4, 8, 5, 3) + T(370, 196, '10 cartas entre 2: 5 para cada uno', FG, 14)
    return lienzo(520, 210, s, 'Mitad y repartir')


def _t7():
    s = moneda(40, 60, '1 c') + moneda(86, 60, '2 c') + moneda(132, 60, '5 c') + moneda(178, 60, '10c') + moneda(224, 60, '20c') + moneda(270, 60, '50c')
    s += moneda(330, 60, '1 €', 20) + moneda(382, 60, '2 €', 22)
    s += billete(40, 120, '5 €') + billete(130, 120, '10 €', c=C5) + billete(220, 120, '20 €', c=AC)
    s += T(400, 140, '100 céntimos', FG, 14, 'middle', True) + T(400, 160, '= 1 euro', AM, 15, 'middle', True)
    return lienzo(520, 190, s, 'Monedas y billetes de euro')


def _t8():
    s = regla(20, 150, 200) + lapiz(48, 130, 109, 0) + T(110, 108, 'el lápiz mide 7 cm', FG, 13)
    s += balanza(330, 70, '1 kg', '', 1, w=130) + T(330, 190, 'pesa más: baja', MU, 13)
    s += vaso(440, 80, 56, 90, .75, C2, '1 litro')
    return lienzo(520, 210, s, 'Medir longitud, peso y capacidad')


def _t9():
    s = reloj(90, 100, 70, 9, 0) + T(90, 200, 'las nueve en punto', AC, 15, 'middle', True)
    s += reloj(270, 100, 70, 11, 30) + T(270, 200, 'las once y media', C4, 15, 'middle', True)
    s += R(380, 70, 120, 56, FG, FG, .08, 8) + T(440, 108, '11:30', FG, 30, 'middle', True)
    s += T(440, 150, 'reloj digital', MU, 13)
    return lienzo(520, 215, s, 'Relojes de agujas y digital')


def _t10():
    s = R(110, 130, 180, 14, C4, C4, .3, 2) + L(130, 144, 130, 200, C4, 4) + L(270, 144, 270, 200, C4, 4)
    s += libro(155, 90, 80, 40) + rotulo(240, 100, 330, 70, 'encima', AC)
    s += balon(200, 182, 16) + rotulo(214, 186, 330, 190, 'debajo', C4)
    s += T(90, 50, 'izquierda', C2, 14, 'middle', True) + flecha(130, 64, 50, 64, C2) + T(420, 140, '', FG)
    s += P('M380 100q30 -40 60 0t60 0', C3, 3) + T(440, 130, 'curva', C3, 13) + L(380, 160, 500, 160, C6, 3) + T(440, 180, 'recta', C6, 13)
    return lienzo(520, 215, s, 'Encima, debajo, izquierda y tipos de línea')


def _t11():
    s = poligono(60, 80, 40, 3, C4) + T(60, 150, 'triángulo', C4, 13) + R(130, 50, 70, 70, AC, AC, .2) + T(165, 150, 'cuadrado', AC, 13)
    s += C(260, 85, 36, C6, C6, .2) + T(260, 150, 'círculo', C6, 13)
    s += esfera(350, 85, 32) + T(350, 150, 'esfera (balón)', C3, 13) + cilindro(450, 60, 26, 56) + T(450, 150, 'cilindro (lata)', C2, 13)
    s += T(260, 190, 'Las figuras planas son dibujos; los cuerpos ocupan espacio', FG, 14)
    return lienzo(520, 205, s, 'Figuras planas y cuerpos')


def _t12():
    s = grafico_barras(40, 30, 260, 140, [8, 5, 11], ['pilla-pilla', 'comba', 'fútbol'], [AC, C4, C6], 12)
    s += T(170, 205, 'Votos de la clase', MU, 13)
    s += R(340, 50, 60, 60, FG, 'var(--surface,#fff)', 1, 10) + ''.join(C(340 + a, 50 + b, 5, FG, FG) for a, b in ((15, 15), (30, 30), (45, 45), (45, 15), (15, 45)))
    s += lineas(430, 140, ['¿Sale un 7?', 'imposible'], C5, 14, bold=True)
    return lienzo(520, 215, s, 'Gráfico de barras y un dado')


D = {
    1: ('Centenas, decenas y unidades', _t1(), 'Cada placa es 100, cada barra es 10 y cada cubito es 1. Cuéntalos y sale el número.'),
    2: ('¿Quién tiene más?', _t2(), 'Si las decenas son distintas, gana quien tiene más decenas: 5 decenas es más que 4.'),
    3: ('Sumar es juntar', _t3(), 'Juntamos los dos grupos y contamos todo.'),
    4: ('Restar es quitar', _t4(), 'Tachamos lo que se va y contamos lo que queda.'),
    5: ('Grupos iguales', _t5(), 'Cuando sumas muchas veces el mismo número, puedes multiplicar.'),
    6: ('Mitad y repartir', _t6(), 'La mitad es partir en 2 partes iguales. Repartir es dar lo mismo a cada uno.'),
    7: ('Nuestro dinero', _t7(), 'Con 100 monedas de 1 céntimo tendrías 1 euro.'),
    8: ('¿Cuánto mide, pesa o cabe?', _t8(), 'Regla para medir (cm), balanza para pesar (kg) y jarra para el agua (litros).'),
    9: ('Leer la hora', _t9(), 'La aguja corta marca la hora y la larga, los minutos.'),
    10: ('¿Dónde está?', _t10(), 'Mira siempre desde dónde se describe: tu derecha puede ser la izquierda de quien está enfrente.'),
    11: ('Formas planas y cuerpos', _t11(), 'Busca estas formas en clase: la pizarra, el reloj, la papelera…'),
    12: ('Contar votos', _t12(), 'La barra más alta es lo que más se ha votado.'),
}
